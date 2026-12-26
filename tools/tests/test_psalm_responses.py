"""A psalm's response is cited, never worded, and read from the verse the Lectionary names."""

from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from importlib.machinery import SourceFileLoader
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _psalm_responses as responses  # noqa: E402

FILE = ROOT / "src/sources/inventories/postconciliar-psalm-responses-v1.toml"


def tool():
    loader = SourceFileLoader("mass_propers_for_responses", str(ROOT / "tools/mass-propers"))
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    sys.modules[loader.name] = module
    loader.exec_module(module)
    return module


class PsalmResponses(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.propers = tool()
        cls.canon = cls.propers._citations_tool()
        cls.document = cls.propers.load_calendar(ROOT / "src/sources/calendars", "postconciliar")
        cls.rows = responses.load(FILE, cls.document, cls.canon)
        cls.tokens = cls.propers.book_tokens()
        entries = [entry for _, mass in cls.propers.masses_of(cls.document)
                   for entry, _ in cls.propers.numbered_entries(mass, "hebrew")]
        cls.rulings = {
            target: cls.propers.Divergences(
                "postconciliar", cls.document, entries, cls.canon, target, numberings=("hebrew",))
            for target in cls.propers.SYSTEMS
        }

    def served(self, mass: str, psalm: str, cycle: str = "") -> dict:
        return self.propers.response_structure(
            self.rows[mass, cycle, psalm], "hebrew", self.tokens, self.rulings)

    def test_nearly_every_appointed_psalm_has_one(self) -> None:
        appointed = responses.psalm_slots(self.document)
        self.assertGreaterEqual(len(self.rows), 899)
        self.assertLessEqual(len(appointed) - len(self.rows), 11)

    def test_every_response_reaches_a_verse_in_the_latin_numbering(self) -> None:
        for key, row in self.rows.items():
            built = self.propers.response_structure(row, "hebrew", self.tokens, self.rulings)
            with self.subTest(key=key):
                self.assertIsNone(built["unresolved"])
                self.assertTrue(built["loci"].get("vulgate"))

    def test_no_wording_is_held(self) -> None:
        for row in self.rows.values():
            self.assertEqual(set(row), {"entry", "adapted", "counted", "targets", "number"})
        self.assertNotIn("text", FILE.read_text(encoding="utf-8").split("response = [", 1)[1])

    def test_later_memorials_have_the_response_their_decree_gives(self) -> None:
        for mass, psalm, ref in (
                ("saint-john-xxiii-pope", "Psalm 23:1-3, 4, 5, 6", "Psalm 23:1"),
                ("saint-john-paul-ii-pope", "Psalm 96:1-2a, 2b-3, 7-8a, 10", "Psalm 96:3"),
                ("blessed-virgin-mary-mother-church", "Psalm 87:1-2, 3, 5, 6-7", "Psalm 87:3")):
            with self.subTest(mass=mass):
                built = self.served(mass, psalm)
                self.assertEqual((built["ref"], built["adapted"]), (ref, False))

    def test_a_source_outside_the_book_is_named_and_used(self) -> None:
        text = FILE.read_text(encoding="utf-8")
        for broken in (text.replace('source = "paul-vi"', 'source = "nowhere"'),
                       text.replace(', source = "paul-vi"', ""),
                       text.replace('retrieved = "2026-12-23"\n', "")):
            self.assertNotEqual(broken, text)
            with self.subTest(size=len(broken)), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / FILE.name
                path.write_text(broken, encoding="utf-8")
                with self.assertRaises(ValueError):
                    responses.load(path, self.document, self.canon)

    def test_a_response_may_come_from_another_psalm_or_book(self) -> None:
        advent = self.served("advent-3", "Psalm 146:7, 8-9a, 9bc-10", "A")
        self.assertEqual((advent["ref"], advent["adapted"]), ("Isaiah 35:4", True))
        lent = self.served("lent-2-monday", "Psalm 79:8, 9, 11, 13")
        self.assertEqual(lent["loci"]["vulgate"], [{"chapter": 102, "first": 10, "last": 10}])

    def test_a_verse_counted_elsewhere_is_read_where_its_words_are(self) -> None:
        praise = self.served("our-lady-lourdes", "Judith 13:18bcde, 19")
        self.assertEqual(praise["loci"]["vulgate"], [{"chapter": 15, "first": 10, "last": 10}])
        self.assertEqual(praise["loci"]["hebrew"], [{"chapter": 15, "first": 9, "last": 9}])
        sight = self.served("easter-7-saturday", "Psalm 11:4, 5, 7")
        self.assertEqual(sight["loci"]["vulgate"], [{"chapter": 10, "first": 8, "last": 8}])

    def test_a_psalm_whose_verses_are_divided_otherwise_names_both(self) -> None:
        glory = self.served("easter-6-wednesday", "Psalm 148:1-2, 11-12ab, 12c-14a, 14bcd")
        self.assertEqual((glory["ref"], glory["adapted"]), ("Psalm 148:13c", True))
        self.assertEqual(glory["loci"]["vulgate"], [{"chapter": 148, "first": 14, "last": 14}])
        for key in ("hebrew", "hebrew-unnumbered-titles"):
            self.assertEqual(glory["loci"][key], [{"chapter": 148, "first": 13, "last": 13}])
        text = FILE.read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / FILE.name
            path.write_text(text.replace("vulgate = \"Psalm 148:14\"", "vulgate = \"Psalm 51:14\""), encoding="utf-8")
            with self.assertRaises(ValueError):
                responses.load(path, self.document, self.canon)

    def test_a_stale_or_missing_row_is_refused(self) -> None:
        text = FILE.read_text(encoding="utf-8")
        first = next(line for line in text.splitlines() if line.startswith('  { mass = "advent-1"'))
        for broken in (text.replace(first + "\n", ""), text.replace(first, first + "\n" + first),
                       text.replace(first, first.replace('psalm = "Psalm 122', 'psalm = "Psalm 121'))):
            with self.subTest(size=len(broken)), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / FILE.name
                path.write_text(broken, encoding="utf-8")
                with self.assertRaises(ValueError):
                    responses.load(path, self.document, self.canon)

    def test_a_psalm_the_lectionary_counts_otherwise(self) -> None:
        cited = self.canon.parse_citation("Psalm 11:4, 5, 7")
        built = self.propers.citation_structure(cited, "hebrew", self.tokens, self.rulings)
        self.assertEqual([row["first"] for row in built["loci"]["vulgate"]], [5, 6, 8])
        self.assertEqual([row["first"] for row in built["loci"]["hebrew-unnumbered-titles"]], [4, 5, 7])

    def test_a_book_outside_the_canon_says_so(self) -> None:
        cited = self.canon.parse_citation("4 Esdras 2:34-35")
        built = self.propers.citation_structure(cited, "hebrew", self.tokens, self.rulings)
        self.assertIsNone(built["unresolved"])
        self.assertEqual(built["token"], "2Esdras")
        self.assertEqual(set(built["edition_loci"]), {"king-james-version", "revised-version-1895"})
        self.assertIn("not part of the Catholic canon", built["refused"]["douay-rheims"])


if __name__ == "__main__":
    unittest.main()
