"""A psalm's title is a heading, and the data says which words it is."""

from __future__ import annotations

import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _bible_reader  # noqa: E402
import _verse_titles as titles  # noqa: E402
from _bible_editions import EDITIONS  # noqa: E402

NUMBERED = tuple(
    name for name, edition in EDITIONS.items()
    if edition["publishable"] and edition["psalm_titles"] == "numbered"
)
# Openings no psalm's own words have. A verse 1 that starts so and is not
# recorded is a title nobody wrote down.
TITLE = re.compile(
    r"^(?:Unto the end|To the end|In finem|Para el fin|Al fin|A [Pp]salm |The psalm of|Psalmus |Salmo |"
    r"Allelu[ij]a|Aleluya|Canticum |A [Cc]anticle|Cántico |Intellectus|Oratio |Oracion )"
)


class VerseTitleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = titles.load()
        cls.psalms = {
            name: titles._book_verses(_bible_reader.SOURCE_ROOT / str(EDITIONS[name]["artifacts"]), {"Ps"})
            for name in NUMBERED
        }

    def test_every_bible_that_numbers_titles_is_recorded(self):
        self.assertEqual(set(self.rows), set(NUMBERED))

    def test_every_row_stands_in_its_edition(self):
        for name in NUMBERED:
            with self.subTest(edition=name):
                self.assertTrue(titles.titles(name)["Ps"])

    def test_no_title_is_left_unrecorded(self):
        for name, verses in self.psalms.items():
            opens = {}
            for _, chapter, verse in verses:
                opens[chapter] = min(verse, opens.get(chapter, verse))
            for chapter, verse in opens.items():
                token, text = "Ps", verses[("Ps", chapter, verse)]
                if TITLE.match(text) and (token, chapter, verse) not in self.rows[name]:
                    self.fail(f"{name} {token} {chapter}:{verse} opens with a title: {text[:60]!r}")

    def test_the_verse_proper_never_opens_with_a_title(self):
        for name, verses in self.psalms.items():
            for chapter, rows in titles.titles(name)["Ps"].items():
                for verse, at in rows.items():
                    if at is not True:
                        rest = verses[("Ps", int(chapter), int(verse))][at:]
                        self.assertFalse(TITLE.match(rest), f"{name} Ps {chapter}:{verse}: {rest[:50]!r}")

    def test_known_titles(self):
        douay = titles.titles("douay-rheims")["Ps"]
        self.assertIs(douay["4"]["1"], True)
        self.assertEqual(douay["50"], {"1": True, "2": True})
        self.assertNotIn("1", douay)
        self.assertNotIn("36", douay)
        text = self.psalms["douay-rheims"][("Ps", 22, 1)]
        self.assertEqual(text[:douay["22"]["1"]].strip(), "A psalm for David.")
        self.assertTrue(text[douay["22"]["1"]:].startswith("The Lord ruleth me"))
        self.assertTrue(
            self.psalms["douay-rheims"][("Ps", 70, 1)][douay["70"]["1"]:].startswith("In thee, O Lord")
        )

    def test_the_clementine_prologue_of_sirach_is_not_the_reading(self):
        self.assertGreater(titles.titles("clementine-vulgate")["Ecclus"]["1"]["1"], 1000)

    def test_the_manifest_carries_the_titles_and_only_where_there_are_some(self):
        offered = {row["id"]: row for row in _bible_reader.manifest_document(set(EDITIONS))["bibles"]}
        self.assertEqual(offered["douay-rheims"]["verse_titles"], titles.titles("douay-rheims"))
        self.assertNotIn("verse_titles", offered["king-james-version"])

    def test_the_position_counts_as_javascript_counts(self):
        self.assertEqual(titles.position("\U0001d11e A psalm. Hear me", "Hear me", "x"), 12)

    def test_a_wrong_row_is_refused(self):
        for text, opening in (("A psalm. Hear me", "Absent"), ("Hear me", "Hear me"), ("a b a", "a")):
            with self.subTest(text=text), self.assertRaises(ValueError):
                titles.position(text, opening, "x")
        for body in ('schema = 2\neditions = []\n',
                     'schema = 1\n[[editions]]\nid = "x"\nwhole = ["Psalm 1"]\n[editions.begins]\n',
                     'schema = 1\n[[editions]]\nid = "x"\nwhole = ["Ps 1:1"]\n[editions.begins]\n"Ps 1:1" = "A"\n'):
            with self.subTest(body=body), tempfile.TemporaryDirectory() as held:
                path = Path(held) / "t.toml"
                path.write_text(body, encoding="utf-8")
                with self.assertRaises(ValueError):
                    titles.load(path)


if __name__ == "__main__":
    unittest.main()
