"""The terminal reads "Why this Mass" and Compare out of the pages; a renamed function must not close it."""
import json
from pathlib import Path
import subprocess
import unittest

from tools.tests._product_data import browser_data_root

ROOT = Path(__file__).resolve().parents[2]
CALLS = [("day", "roman-1962", "2026-10-11", {}), ("day", "postconciliar", "2026-05-14", {}),
         ("compare", "roman-1962", "roman-pre-1955", "2026-10-11", {}),
         ("studyPropers", "roman-1962", "pentecost-20", {})]


def words(blocks):
    return " ".join("".join(run["text"] for run in block["runs"]) for block in blocks)


class ReaderBridge(unittest.TestCase):
    def test_day_compare_and_study_answer(self):
        asked = "".join(json.dumps({"id": at, "adapter": "liturgy", "fn": call[0], "args": call[1:]}) + "\n"
                        for at, call in enumerate(CALLS))
        done = subprocess.run(["node", str(ROOT / "scripts/lectern/bridge.js"), str(browser_data_root(ROOT))],
                              input=asked, capture_output=True, text=True, timeout=180)
        answers = [json.loads(line) for line in done.stdout.splitlines()]
        self.assertEqual([row.get("error") for row in answers], [None] * len(CALLS), done.stderr)
        maternity, ascension, compared, _ = (row["value"] for row in answers)
        self.assertEqual(maternity["title"], "Twentieth Sunday after Pentecost")
        self.assertIn("ranks lower, and is commemorated", words(maternity["rows"][0]["reasoning"]))
        self.assertEqual([row["heading"] for row in ascension["rows"]], [
            {"label": "Where the Ascension is kept on Thursday", "title": "The Ascension of the Lord"},
            {"label": "Where the Ascension is kept on Sunday", "title": "Saint Matthias, Apostle"}])
        self.assertNotIn("refused", compared)


if __name__ == "__main__":
    unittest.main()
