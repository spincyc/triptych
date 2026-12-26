"""The shared browser script reads only this site's data, and recovers when a request drops."""
from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]


@unittest.skipUnless(shutil.which("node"), "Node is required")
class BrowserCoreDataTests(unittest.TestCase):
    def run_suite(self, name: str) -> None:
        result = subprocess.run(["node", "--test", str(ROOT / "tools/tests" / name)],
                                cwd=ROOT, text=True, capture_output=True, timeout=90)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_data_root_and_recovery(self) -> None:
        self.run_suite("browser_core_data_root.mjs")

    def test_gzip_packs(self) -> None:
        self.run_suite("browser_core_gzip_packs.mjs")

    def test_part_titles(self) -> None:
        self.run_suite("browser_core_part_titles.mjs")


if __name__ == "__main__":
    unittest.main()
