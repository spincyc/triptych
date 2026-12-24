"""The appointed words, whichever Bible is open."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _citation_numbering as numbering  # noqa: E402
import _loci  # noqa: E402

DR, DRA = "douay-rheims", "douay-rheims-american-1899"
CLEM, TA, CPDV = "clementine-vulgate", "torres-amat", "catholic-public-domain-version"
KJV, RV, WEB = "king-james-version", "revised-version-1895", "world-english-bible-catholic"
VULGATE, ENGLISH = (DR, DRA, CLEM, TA, CPDV), (KJV, RV, WEB)

# (citation, Bibles, [(chapter, first, last)...]). Each was read in the Bibles
# named, and each was once served as other words.
SERVED = (
    ("Judith 13:18-19", (DR, DRA), [(13, 23, 25)]),
    ("Judith 13:18bcde, 19", (DR, DRA), [(13, 23, 25)]),
    ("Nahum 2:1, 3; 3:1-3, 6-7", (DR, WEB, KJV), [(1, 15, 15), (2, 2, 2), (3, 1, 3), (3, 6, 7)]),
    ("Job 38:1, 12-21; 40:3-5", (DR,), [(38, 1, 1), (38, 12, 21), (39, 33, 35)]),
    ("Job 38:1, 12-21; 40:3-5", ENGLISH, [(38, 1, 1), (38, 12, 21), (40, 3, 5)]),
    ("Numbers 13:1-2, 25-14:1, 26-29, 34-35", (DR,), None),
    ("Luke 9:43b-45", (DR,), [(9, 44, 45)]),
    ("Luke 9:43b-45", (WEB,), [(9, 43, 45)]),
    ("2 Corinthians 13:11-13", (DR,), [(13, 11, 13)]),
    ("2 Corinthians 13:11-13", ENGLISH, [(13, 11, 14)]),
    ("Isaiah 45:6b-8, 18, 21b-25", (DR, DRA, TA, CPDV), [(45, 6, 8), (45, 18, 18), (45, 21, 26)]),
    ("Isaiah 45:6b-8, 18, 21b-25", (CLEM, *ENGLISH), [(45, 6, 8), (45, 18, 18), (45, 21, 25)]),
    ("Song of Songs 8:6-7", (CPDV,), [(8, 7, 8)]),
    ("Song of Songs 2:8-14", (CPDV,), [(2, 8, 16)]),
    ("Luke 4:18", (DR,), [(4, 18, 19)]),
    ("Luke 4:18", (WEB,), [(4, 18, 18)]),
)
# The older missals cite by the Vulgate's number throughout. (citation, what the
# Douay serves, what the Bibles in the other numbering serve).
VULGATE_CITED = (
    ("2 Corinthians 13:11,13", [(13, 11, 11), (13, 13, 13)], [(13, 11, 11), (13, 14, 14)]),
    ("Tobit 7:15", [(7, 15, 15)], [(7, 13, 13)]),
    ("Tobit 8:19", [(8, 19, 19)], [(8, 17, 17)]),
    ("Job 16:20", [(16, 20, 20)], [(16, 19, 19)]),
    ("John 6:1-15", [(6, 1, 15)], [(6, 1, 15)]),
    ("John 6:37-40", [(6, 37, 40)], [(6, 37, 40)]),
    ("John 6:44-52", [(6, 44, 52)], [(6, 44, 51)]),
    ("John 6:51-55", [(6, 51, 55)], [(6, 51, 54)]),
    ("John 6:52", [(6, 52, 52)], [(6, 51, 51)]),
    ("John 6:56-57", [(6, 56, 57)], [(6, 55, 56)]),
    ("John 6:56-59", [(6, 56, 59)], [(6, 55, 58)]),
    ("John 6:57", [(6, 57, 57)], [(6, 56, 56)]),
    ("John 6:64", [(6, 64, 64)], [(6, 63, 63)]),
    ("Mark 9:16-28", [(9, 16, 28)], [(9, 17, 29)]),
    ("Song of Songs 6:2", [(6, 2, 2)], [(6, 3, 3)]),
    ("Wisdom 5:1-5", [(5, 1, 5)], [(5, 1, 5)]),
    ("Wisdom 5:16-20", [(5, 16, 20)], [(5, 15, 19)]),
    ("Wisdom 11:24-25, 27", [(11, 24, 25), (11, 27, 27)], [(11, 23, 24), (11, 26, 26)]),
)
# The Vigil of the Immaculate Conception, which only the older missal has.
VIGIL_CITED = (("Song of Songs 6:9", [(6, 9, 9)], [(6, 10, 10)]),)
# Bibles and the words a passage must end or begin with.
WORDS = (
    ("2 Corinthians 13:11-13", WEB, "grace of the Lord Jesus Christ"),
    ("Nahum 2:1, 3; 3:1-3, 6-7", DR, "Behold upon the mountains the feet of him"),
    ("Isaiah 45:6b-8, 18, 21b-25", DR, "all the seed of Israel be justified"),
    ("Luke 9:43b-45", DR, "Lay you up in your hearts these words"),
)


class AppointedWordsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.resolved = {name: numbering.structures(name) for name in numbering.CALENDARS}
        cls.readers = {reader.id: reader for reader in _loci.edition_readers()}
        cls.by_ref = {ref: found for (ref, _), found in cls.resolved["postconciliar"].items()}
        cls.review = numbering.review()

    def served(self, ref, edition):
        self.assertIn(ref, self.by_ref, "the calendar no longer makes this citation")
        return numbering.edition_loci(self.by_ref[ref], self.readers[edition]) or []

    def test_every_corrected_passage_stays_corrected(self):
        for ref, editions, expected in SERVED:
            for edition in editions:
                with self.subTest(ref=ref, edition=edition):
                    loci = self.served(ref, edition)
                    if expected is None:
                        self.assertEqual((loci[0]["chapter"], loci[0]["first"], loci[0]["last"]), (13, 2, 3))
                        self.assertEqual((loci[1]["chapter"], loci[1]["first"]), (13, 26))
                        continue
                    self.assertEqual([(row["chapter"], row["first"], row["last"]) for row in loci], expected)

    def test_the_older_missals_reach_the_same_words_in_every_bible(self):
        for calendar, cited in (
            ("roman-1962", VULGATE_CITED),
            ("roman-pre-1955", VULGATE_CITED + VIGIL_CITED),
        ):
            by_ref = {ref: found for (ref, _), found in self.resolved[calendar].items()}
            for ref, douay, others in cited:
                self.assertIn(ref, by_ref, "the calendar no longer makes this citation")
                for edition in (DR, *ENGLISH):
                    with self.subTest(calendar=calendar, ref=ref, edition=edition):
                        loci = numbering.edition_loci(by_ref[ref], self.readers[edition]) or []
                        self.assertEqual(
                            [(row["chapter"], row["first"], row["last"]) for row in loci],
                            douay if edition == DR else others,
                        )

    def test_the_words_themselves(self):
        for ref, edition, words in WORDS:
            with self.subTest(ref=ref, edition=edition):
                bible = _loci._edition_bible(edition)
                token = self.by_ref[ref]["token"]
                text = " ".join(
                    bible.verses[(row.get("book") or token, row["chapter"], verse)]
                    for row in self.served(ref, edition)
                    for verse in range(row["first"], row["last"] + 1)
                )
                self.assertIn(words, " ".join(text.split()))

    def test_tobit_is_labelled_and_not_forced(self):
        found = self.by_ref["Tobit 12:6-13"]
        self.assertEqual(set(found["recension"]), {"vulgate"})
        self.assertEqual(found["loci"]["vulgate"], [{"chapter": 12, "first": 6, "last": 13}])
        self.assertNotIn("recension", self.by_ref["Judith 13:18-19"])

    def test_a_malformed_recension_is_refused(self):
        good = {"book": "Tobit", "numbering": "vulgate", "note": "Another text."}
        self.assertEqual(
            _loci.recensions("x", {"citation_recensions": [good]}), {"Tobit": {"vulgate": "Another text."}}
        )
        for bad in ([good, good], [{**good, "note": ""}], [{**good, "numbering": "greek"}],
                    [{"book": "Tobit"}], {"Tobit": "x"}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                _loci.recensions("x", {"citation_recensions": bad})

    def test_every_difference_between_bibles_has_been_read(self):
        drift, met = {}, set()
        for calendar, resolved in self.resolved.items():
            found = numbering.findings(calendar, resolved)
            answers = numbering.answered(self.review, calendar)
            with self.subTest(calendar=calendar):
                self.assertEqual({key: text for key, text in found.items() if key not in answers}, {})
            met |= set(found)
            drift.update(numbering.chapter_drift(resolved))
        rows = set().union(*(numbering.answered(self.review, name) for name in numbering.CALENDARS))
        self.assertEqual(sorted(rows - met), [], "a row answers nothing")
        answers = numbering.answered_drift(self.review)
        self.assertEqual({key: text for key, text in drift.items() if key not in answers}, {})
        self.assertEqual(sorted(set(answers) - set(drift)), [], "a row answers nothing")

    def test_every_citation_at_a_moved_lectionary_number_has_been_read(self):
        self.assertEqual(numbering.unreviewed_seams(self.review), [])

    def test_the_comparison_sees_a_displaced_verse(self):
        # What the Douay served before Our Lady of Lourdes was corrected.
        structure = {**self.by_ref["Judith 13:18-19"], "edition_loci": {}}
        structure["loci"] = {**structure["loci"], "vulgate": [{"chapter": 13, "first": 18, "last": 19}]}
        found = numbering.findings("postconciliar", {("Judith 13:18-19", ""): structure})
        self.assertIn(("Judith 13:18-19", KJV), found)


if __name__ == "__main__":
    unittest.main()
