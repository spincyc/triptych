"""The present Missal's own days, read from the built data."""
import os
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]


class PresentMissalDays(unittest.TestCase):
    def probe(self, part):
        done = subprocess.run(["node", str(ROOT / "tools/tests/present_missal_days.cjs"), str(ROOT), part],
                              cwd=ROOT, env=os.environ, capture_output=True, text=True, timeout=120)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_a_memorial_gives_a_greater_weekday_only_its_collect(self):
        self.probe("collects")


if __name__ == "__main__":
    unittest.main()
