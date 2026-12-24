"""Reader defects found by the cold review of 23 December 2026.

Each test names what a reader saw: a skip link that opened Genesis 1, a verse
box that refused its own placeholder, and "By verse" headings that repeated.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CATENA = ROOT / "src/web/browser/catena"
NODE = shutil.which("node")


def model(expression: str):
    script = (
        f"const M = require({json.dumps(str(CATENA / 'catena-model.js'))});"
        f"process.stdout.write(JSON.stringify({expression}));"
    )
    run = subprocess.run([NODE, "-e", script], capture_output=True, text=True, check=True)
    return json.loads(run.stdout)


@unittest.skipUnless(NODE, "node is required")
class VerseEntryTests(unittest.TestCase):
    def test_typed_forms_reach_the_address_form(self) -> None:
        cases = {
            "vv. 3": "3", "v. 3": "3", "v3": "3", "3\u20138": "3-8", "3 - 8": "3-8",
            "verses 3-8": "3-8", "8:28": "28", "8:28-30": "28-30", "03": "3", "10": "10", "": "",
            "7:28": None, "8-3": None, "x": None, "0": None, "3-8-9": None, "vv.": None,
            # Refused by its length: matched, a long run of spaces took seconds.
            "1" + " " * 40_000 + "x": None,
        }
        found = model(f"{json.dumps(list(cases))}.map((t) => (M.readVerseEntry(t, 8) || {{key: null}}).key)")
        self.assertEqual(dict(zip(cases, found)), cases)

    def test_the_address_form_itself_stays_strict(self) -> None:
        self.assertEqual(model("['vv. 3', '3\u20138', '8:28'].map(M.parseVerses)"), [None, None, None])


@unittest.skipUnless(NODE, "node is required")
class InPageLinkTests(unittest.TestCase):
    def test_an_in_page_link_is_not_a_chapter_address(self) -> None:
        hashes = ["#main-content", "#reading", "#book=Gen&chapter=1", "#Jn%203:16", "#", ""]
        self.assertEqual(model(f"{json.dumps(hashes)}.map(M.pageAnchor)"),
                         [True, True, False, False, False, False])

    def test_the_hash_handler_asks_before_reading_an_address(self) -> None:
        source = (CATENA / "catena.js").read_text(encoding="utf-8")
        self.assertIn("addEventListener('hashchange', arrive)", source)
        handler = source[source.index("function arrive() {"):]
        self.assertLess(handler.index("M.pageAnchor("), handler.index("T.readHash()"))


@unittest.skipUnless(NODE, "node is required")
class ByVerseOrderTests(unittest.TestCase):
    def test_carried_over_passages_stand_together_before_verse_one(self) -> None:
        def row(name: str, first: tuple[int, int], last: tuple[int, int]) -> dict:
            return {"id": f"passage.{name}", "extent": {
                "token": "Gen", "first_chapter": first[0], "first_verse": first[1],
                "last_chapter": last[0], "last_verse": last[1]}}
        rows = [row("a", (8, 1), (8, 1)), row("b", (7, 9), (8, 2)), row("c", (8, 1), (8, 4)),
                row("d", (7, 1), (8, 1)), row("e", (8, 2), (8, 2))]
        found = model(f"M.commentaryByVerse({json.dumps(rows)}, 8).map((r) => r.id.slice(8))")
        self.assertEqual(found, ["d", "b", "a", "c", "e"])


if __name__ == "__main__":
    unittest.main()
