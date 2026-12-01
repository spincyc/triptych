"""Regression checks for reviewed textual correspondences in the three editions."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from _septuagint import Catalogue


class SeptuagintCrosswalkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalogue = Catalogue(ROOT)

    def links(self, book, chapter, verse):
        return self.catalogue.exact.get(("canonical", book, str(chapter), str(verse)), [])

    def witnesses(self, book, chapter, verse):
        return {
            (self.catalogue.native[link["points"]["native"][0]]["title"], *link["points"]["native"][1:]):
            link["points"].get("brenton")
            for link in self.links(book, chapter, verse)
        }

    def test_every_old_testament_book_has_a_checked_verse(self):
        self.assertEqual({row["token"] for row in self.catalogue.map["ranges"]}, set(self.catalogue.canon))

    def test_constituent_part_overrides_its_parent_book(self):
        parts = {(part["member"], part["native_chapter"]): part for part in self.catalogue.map["parts"]}
        for row in self.catalogue.map["ranges"]:
            member = row["member"]
            with self.subTest(member=member, chapter=row["native_chapter"]):
                scope = parts.get((member, row["native_chapter"]), self.catalogue.native[member])
                self.assertIn(row["token"], scope["tokens"])
                if "brenton" in row:
                    self.assertIn(row["brenton"][0], scope["brenton_tokens"])
        psalms = self.catalogue.native_key("Psalms")
        self.assertFalse(parts[(psalms, "151")]["tokens"])
        self.assertFalse(self.catalogue.exact.get(("native", psalms, "151", "1")))

    def test_gaps_and_reordered_verses(self):
        self.assertEqual(self.witnesses("Mal", 4, 4), {("Malachi", "4", "6"): ("Mal", "3", "24")})
        self.assertEqual(self.witnesses("Mal", 4, 5), {("Malachi", "4", "4"): ("Mal", "3", "22")})
        self.assertEqual(self.witnesses("Ps", 115, 4), {("Psalms", "115", "4"): None})
        self.assertEqual(self.witnesses("Ps", 115, 6), {("Psalms", "115", "5"): ("Ps", "115", "6")})
        for book, chapter, verse in [("Ps", 115, 5), ("Gen", 2, 25), ("Gen", 3, 1), ("Ecclus", 18, 1)]:
            with self.subTest(book=book, chapter=chapter, verse=verse):
                self.assertEqual(self.links(book, chapter, verse), [])

    def test_separate_recensions_and_embedded_song(self):
        self.assertEqual(self.witnesses("Dan", 3, 26), {
            ("Daniel (Old Greek)", "3", "26"): None,
            ("Daniel (Theodotion)", "3", "26"): ("Dan", "3", "26"),
            ("Odes", "9", "26"): ("Dan", "3", "26"),
        })
        self.assertEqual(self.witnesses("Dan", 13, 65), {
            ("Bel and the Dragon (Theodotion)", "1", "1"): ("Bel", "1", "1"),
        })

    def test_throne_and_cherubim_change_order_in_parallel_versions(self):
        self.assertEqual(self.witnesses("Dan", 3, 54), {
            ("Daniel (Old Greek)", "3", "54"): None,
            ("Daniel (Theodotion)", "3", "55"): ("Dan", "3", "55"),
            ("Odes", "10", "55"): ("Dan", "3", "55"),
        })

    def test_repeated_brenton_esther_label_cannot_identify_one_verse(self):
        rows = self.catalogue.passage("brenton", "Esth", "1", "1")
        self.assertGreater(len(rows), 1)
        self.assertEqual(self.witnesses("Esth", 1, 1), {("Esther", "1", "1"): None})
        self.assertFalse(self.catalogue.exact.get(("brenton", "Esth", "1", "1")))

    def test_relocated_passages_and_song_title(self):
        examples = [
            ("Jer", 31, 31, "Jeremiah", "38", "31", ("Jer", "38", "31")),
            ("Jer", 50, 3, "Jeremiah", "27", "3", ("Jer", "27", "3")),
            ("2Esd", 1, 1, "Esdras B", "11", "1", ("1Esd", "11", "1")),
            ("Jdt", 16, 17, "Judith", "16", "14", ("Jdt", "16", "14")),
            ("Esth", 11, 2, "Esther", "prologue", "1", None),
            ("Cant", 1, 1, "Song of Songs", "1", "2", ("Cant", "1", "2")),
        ]
        for book, chapter, verse, title, native_ch, native_v, english in examples:
            with self.subTest(book=book):
                self.assertEqual(self.witnesses(book, chapter, verse), {(title, native_ch, native_v): english})
