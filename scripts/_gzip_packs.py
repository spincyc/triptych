"""Deterministic gzip and hash-bucketed pack helpers for generated site data.

Every packed artifact uses mtime=0, portable gzip OS byte 255, and canonical
compact JSON so independent cold builds on any host reproduce exact bytes.
"""
from __future__ import annotations

from collections.abc import Callable
from functools import cache
import gzip
import json
from pathlib import Path

GZIP_MAGIC = b"\x1f\x8b"
_PACK_LEVEL = 10
_FNV1A_OFFSET = 0x811C9DC5
_FNV1A_PRIME = 0x01000193


def is_gzip(raw: bytes) -> bool:
    return len(raw) >= 2 and raw[:2] == GZIP_MAGIC


@cache
def _encoder() -> Callable[[bytes, int], bytearray]:
    """Only producers need libdeflate. A different encoder changes the pack hashes."""
    lock = Path(__file__).resolve().parents[1] / "requirements-public-alpha.txt"
    try:
        import deflate
    except ImportError as error:
        raise RuntimeError(f"Generating gzip packs requires deflate. Install the packages in {lock.name}.") from error
    pins = [line.strip() for line in lock.read_text(encoding="utf-8").splitlines()
            if line.strip().startswith("deflate==")]
    if pins != [f"deflate=={deflate.__version__}"]:
        raise RuntimeError(f"Installed deflate {deflate.__version__} does not match the exact pin in {lock.name}.")
    return deflate.gzip_compress


def gzip_bytes(raw: bytes, *, compresslevel: int = _PACK_LEVEL) -> bytes:
    """libdeflate writes mtime 0 and OS 255. Freeze its mutable result before sharing."""
    return bytes(_encoder()(raw, compresslevel))


def gunzip_bytes(raw: bytes) -> bytes:
    """Decompress gzip bytes, returning non-gzip input unchanged."""
    return gzip.decompress(raw) if is_gzip(raw) else raw


def canonical_json_bytes(value) -> bytes:
    return (
        json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        )
        + "\n"
    ).encode("utf-8")


def loads_json_or_gz(raw: bytes):
    return json.loads(gunzip_bytes(raw).decode("utf-8"))


def read_json_or_gz(path: Path):
    return loads_json_or_gz(path.read_bytes())


def write_gzip_json(path: Path, value, *, compresslevel: int = _PACK_LEVEL) -> bytes:
    payload = gzip_bytes(canonical_json_bytes(value), compresslevel=compresslevel)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    return payload


def fnv1a32(text: str) -> int:
    """Deterministic UTF-8 FNV-1a 32-bit hash matching browser-core.js."""
    h = _FNV1A_OFFSET
    for byte in text.encode("utf-8"):
        h ^= byte
        h = (h * _FNV1A_PRIME) & 0xFFFFFFFF
    return h


# One Mass is about 9 KB; a pack is what a reader downloads to open it.
MASS_PACKS_BUCKETS = 128


def bucket_width(buckets: int) -> int:
    if buckets < 1:
        raise ValueError(f"bucket count must be positive: {buckets}")
    return max(2, len(str(buckets - 1)))


def bucket_name(key: str, buckets: int) -> str:
    return bucket_name_at(fnv1a32(key) % buckets, buckets)


def bucket_name_at(index: int, buckets: int) -> str:
    return f"{index:0{bucket_width(buckets)}d}"
