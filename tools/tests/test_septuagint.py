"""Hold source identities and edition-specific boundaries at the lookup entry point."""

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from _septuagint import Catalogue


class SeptuagintTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = Catalogue(ROOT)

    def lookup(self, side, term, ch=None, v=None, ordinal=None):
        return self.cat.lookup(side, term, ch, v, ordinal)

    def test_genesis_in_all_three_directions(self):
        greek = self.cat.native_key("Genesis")
        for side, term in [("canonical", "Genesis"), ("native", greek), ("brenton", "Gen")]:
            result = self.lookup(side, term, "1", "1")
            (link,) = result["verse_links"]
            self.assertEqual(link["points"]["native"]["key"], greek)
            self.assertIn("principio", link["points"]["canonical"]["rows"][0]["text"])
            self.assertIn("heaven", link["points"]["brenton"]["rows"][0]["text"])
            self.assertTrue(result["canonical_commentary"]["Gen"]["passage_ids"])

    def test_chapterless_letter_uses_three_different_addresses(self):
        for side, key, ch, v in [
            ("native", "Letter of Jeremiah", "", "1"),
            ("brenton", "EpJer", "1", "2"),
            ("canonical", "Bar", "6", "1"),
        ]:
            result = self.lookup(side, key, ch, v)
            (link,) = result["verse_links"]
            self.assertEqual(link["points"]["native"]["chapter"], "")
            self.assertEqual(link["points"]["brenton"]["verse"], "2")

    def test_separate_english_nehemiah_is_only_the_second_constituent(self):
        self.assertEqual(set(self.lookup("brenton", "2Esd")["canonical_commentary"]), {"2Esd"})
        self.assertEqual(set(self.lookup("brenton", "1Esd")["canonical_commentary"]), {"1Esd", "2Esd"})

    def test_chapter_correspondence_does_not_assert_a_verse_link(self):
        result = self.lookup("canonical", "Nehemiah", "1")
        self.assertIn("11", [x["chapter"] for x in result["chapter_links"]])
        self.assertEqual(result["verse_links"], [])

    def test_appendix_separation_and_blank_labels(self):
        self.assertEqual(self.lookup("native", "Esdras A")["canonical_commentary"], {})
        ode = self.lookup("native", "Odes", "8")
        self.assertEqual([p["brenton_tokens"] for p in ode["parts"]], [["PrMan"]])
        letter = self.lookup("native", "Letter of Jeremiah", "", "")
        self.assertGreater(len(letter["rows"]), 1)
        row = letter["rows"][-1]
        selected = self.lookup("native", "Letter of Jeremiah", ordinal=int(row["ordinal"]))
        self.assertEqual(selected["rows"], [row])
        self.assertEqual(selected["verse_links"], [])
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            self.lookup("native", "Daniel")

    def test_indexed_rows_include_empty_marker_and_lettered_verse(self):
        marker = self.lookup("native", "First Kingdoms", "13", "1")
        self.assertEqual([r["text"] for r in marker["rows"]], [""])
        self.assertEqual(marker["verse_links"], [])
        self.assertTrue(self.lookup("native", "Joshua", "15", "59a")["rows"][0]["text"])
        with self.assertRaises(KeyError):
            self.lookup("native", "Joshua", "15", "900")

    def test_enoch_pages_are_independent_of_scripture_verse_numbers(self):
        result = self.cat.notes("Fragments of Enoch", "791")
        self.assertTrue(result["page_notes"])
        self.assertTrue(all(r["preceding_tei_page_marker"] == "791" for r in result["page_notes"]))
        self.assertNotIn("verse", result["page_notes"][0])
        with self.assertRaises(KeyError):
            self.cat.notes("Genesis", "791")

    def test_every_canonical_book_appears_in_fragment_counts(self):
        result = self.cat.coverage()
        self.assertEqual(len(result["fragment_coverage"]), 73)
        self.assertEqual(sum(r["testament"] == "old" for r in result["fragment_coverage"]), 46)
        self.assertTrue(any(r["held_fragments"] == 0 for r in result["fragment_coverage"]))
        self.assertGreaterEqual(
            sum(r["held_fragments"] for r in result["fragment_coverage"]), result["distinct_fragments"]
        )
