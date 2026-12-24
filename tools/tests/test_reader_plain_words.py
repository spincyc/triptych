"""The reader's own words stay plain: no terms, files or dates of the project's records."""
import json
from pathlib import Path
import subprocess
import unittest

from tools.tests._product_data import browser_data_root

ROOT = Path(__file__).resolve().parents[2]


class ReaderPlainWords(unittest.TestCase):
    def test_why_this_mass_is_short_and_plain_all_year(self):
        done = subprocess.run(["node", str(ROOT / "tools/tests/reader_plain_words.mjs"),
                               str(ROOT), str(browser_data_root(ROOT))],
                              capture_output=True, text=True, timeout=120)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertGreater(json.loads(done.stdout)["days"], 1000)


if __name__ == "__main__":
    unittest.main()
