from __future__ import annotations

import gzip
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from scripts import _gzip_packs as packs


class GzipPacksTests(unittest.TestCase):
    def test_gzip_bytes_is_deterministic_and_portable(self) -> None:
        raw = packs.canonical_json_bytes({"b": [1, 2, 3], "a": "æœ†"})
        first = packs.gzip_bytes(raw)
        second = packs.gzip_bytes(raw)
        self.assertEqual(first, second)
        self.assertTrue(packs.is_gzip(first))
        self.assertEqual(first[4:8], b"\x00\x00\x00\x00")
        self.assertEqual(first[9], 255)
        self.assertEqual(packs.gunzip_bytes(first), raw)
        self.assertEqual(packs.loads_json_or_gz(first), {"a": "æœ†", "b": [1, 2, 3]})
        self.assertEqual(packs.loads_json_or_gz(raw), {"a": "æœ†", "b": [1, 2, 3]})

    def test_write_and_read_gzip_json_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "pack.json.gz"
            data = {"records": {"k1": "Καθολικὴ Ἐκκλησία", "k2": 42}}
            payload = packs.write_gzip_json(target, data)
            self.assertEqual(payload, packs.gzip_bytes(packs.canonical_json_bytes(data)))
            self.assertEqual(target.read_bytes(), payload)
            self.assertEqual(packs.read_json_or_gz(target), data)

    def test_large_pack_is_portable_and_smaller_than_gzip_nine(self) -> None:
        # Span several deflate windows and blocks. Every producer must emit the
        # same bytes, including when Pages uses another Python version.
        raw = packs.canonical_json_bytes([
            {"chapter": i // 37, "verse": i % 37, "text": "Καθολικὴ Ἐκκλησία — æœ† בְּרֵאשִׁית"}
            for i in range(5000)
        ])
        packed = packs.gzip_bytes(raw)
        self.assertIsInstance(packed, bytes)
        self.assertLess(len(packed), len(gzip.compress(raw, compresslevel=9, mtime=0)))
        self.assertEqual(hashlib.sha256(packed).hexdigest(),
                         "1a7b49393ad21f2857c3c719c1e67c1975e5bfb8d1b24a8b4d9d18e18e8d56d6")
        self.assertEqual(gzip.decompress(packed), raw)
        script = (
            "const stream = new Blob([require('fs').readFileSync(0)]).stream()"
            ".pipeThrough(new DecompressionStream('gzip'));"
            "new Response(stream).arrayBuffer().then(b => process.stdout.write(Buffer.from(b)));"
        )
        self.assertEqual(subprocess.check_output(["node", "-e", script], input=packed), raw)

    def test_unavailable_or_wrong_encoder_only_blocks_writes(self) -> None:
        held = gzip.compress(b"already packed", mtime=0)
        for module in (None, Mock(__version__="0.0.0")):
            with self.subTest(module=module), patch.dict(sys.modules, deflate=module):
                packs._encoder.cache_clear()
                self.assertEqual(packs.gunzip_bytes(held), b"already packed")
                with self.assertRaisesRegex(RuntimeError, "requirements-public-alpha.txt"):
                    packs.gzip_bytes(b"must not use another encoder")

    def test_fnv1a32_matches_javascript_utf8_implementation(self) -> None:
        samples = [
            "",
            "passage.alcuin-of-york.interrogationes.19",
            "passage.john-chrysostom.homiliae-in-matthaeum.2026-sophia-scriptura-field-greek.01",
            "cic-dec-decons-d1-c1",
            "Καθολικὴ Ἐκκλησία — æœ† בְּרֵאשִׁית",
        ]
        js = (
            "const enc = new TextEncoder();"
            "function fnv1a32(s){"
            "let h = 0x811c9dc5;"
            "for (const b of enc.encode(s)) { h ^= b; h = Math.imul(h, 0x01000193) >>> 0; }"
            "return h >>> 0;"
            "}"
            f"const samples = {json.dumps(samples)};"
            "console.log(JSON.stringify(samples.map(fnv1a32)));"
        )
        run = subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True)
        js_hashes = json.loads(run.stdout)
        py_hashes = [packs.fnv1a32(s) for s in samples]
        self.assertEqual(py_hashes, js_hashes)
        self.assertEqual(packs.bucket_name(samples[1], 512), f"{py_hashes[1] % 512:03d}")
        self.assertEqual(packs.bucket_name(samples[3], 64), f"{py_hashes[3] % 64:02d}")


if __name__ == "__main__":
    unittest.main()
