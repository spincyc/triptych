from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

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
            self.assertEqual(target.read_bytes(), payload)
            self.assertEqual(packs.read_json_or_gz(target), data)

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
