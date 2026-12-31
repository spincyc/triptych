"""What a page tells a reader about a translation: the book, plainly, and no record keeping."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tomllib
import unittest
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INVENTORIES = ROOT / "src/sources/inventories"
RECORD_WORDS = re.compile(
    r"sha-?256|\bretained\b|source row|\binterval|rights-unresolved|overlay|target wording|antecedent|"
    r"projection|witness|artifact|\bOCR\b|_", re.IGNORECASE)


def mass_propers():
    loader = SourceFileLoader("mass_propers_public_notes", str(ROOT / "tools/mass-propers"))
    module = module_from_spec(spec_from_loader(loader.name, loader))
    loader.exec_module(module)
    return module


class PublicSourceNotes(unittest.TestCase):
    def test_every_book_a_page_may_print_has_a_plain_name_and_note(self) -> None:
        for calendar in ("roman-1962", "postconciliar"):
            ledger = tomllib.loads((INVENTORIES / f"{calendar}-proper-translations-v1.toml").read_text(encoding="utf-8"))
            for row in ledger["sources"]:
                # A rightsholder's text carries its own required notice.
                if row.get("rights") == "permission":
                    continue
                with self.subTest(calendar=calendar, source=row.get("source_id")):
                    self.assertTrue(row.get("caution"), "the full record stays")
                    for field in ("public_label", "public_note"):
                        self.assertTrue(row.get(field), field)
                        self.assertNotRegex(row[field], RECORD_WORDS)
                    self.assertRegex(row["public_note"], r"[Nn]ot (?:an )?approved|not the approved|No es una traducción oficial")

    def test_a_chant_entry_publishes_only_its_remark_about_the_words(self) -> None:
        tool = mass_propers()
        head = ("The facing Latin is the chant of the 1962 Missal; accents, spelling, pointing and "
                "printed citations are not counted as differences.")
        tail = " Retained Latin UTF-8 SHA-256 " + "a" * 64 + "."
        self.assertEqual(tool.public_wording_note(head + " The English has the whole verse." + tail),
                         "The English has the whole verse.")
        self.assertIsNone(tool.public_wording_note(head + tail))
        self.assertIsNone(tool.public_wording_note("Any other note."))
        self.assertIsNone(tool.public_wording_note(None))
        self.assertEqual(tool.public_source_notes({"public_label": "A book (1900)", "caution": "Long."}),
                         {"public_label": "A book (1900)"})

    def test_the_terminal_prints_the_same_note_as_the_page(self) -> None:
        tool = mass_propers()
        row = {"lang": "en", "text": "Stir up.", "caution": "Retained Latin UTF-8 SHA-256 " + "a" * 64,
               "public_note": "Not approved for liturgical use.", "wording_note": "One word differs."}
        whole = "Not approved for liturgical use.\n\nOne word differs."
        for select in (tool.select_texts, tool._calendars.texts_of):
            self.assertEqual(select({"text": "Excita.", "translations": [row]}, "en")[0][2], whole)
            # Without a short note the full record still says what it must.
            bare = {"lang": "en", "text": "Stir up.", "caution": "The full record."}
            self.assertEqual(select({"text": "Excita.", "translations": [bare]}, "en")[0][2], "The full record.")

    @unittest.skipUnless(shutil.which("node"), "node is required")
    def test_a_part_s_note_is_told_apart_into_direction_remark_and_page(self) -> None:
        source = (ROOT / "src/web/browser/shared/browser-core.js").read_text(encoding="utf-8")
        cut = source[source.index("  const PAGE_SENTENCE ="):source.index("  /**\n   * One proper, with its text.")]
        said = ("The priest says this at the Epistle side. He does not sign the book. Bonn PDF 275, printed p. 171. "
                "The books differ in one word.")
        run = subprocess.run(["node", "-e", cut + f"console.log(JSON.stringify(noteParts({json.dumps(said)})));"],
                             capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(run.stdout), {
            "direction": "The priest says this at the Epistle side. He does not sign the book.",
            "page": "Bonn PDF 275, printed p. 171.",
            "remark": "The books differ in one word.",
        })


if __name__ == "__main__":
    unittest.main()
