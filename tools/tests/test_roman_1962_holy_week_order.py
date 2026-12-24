"""What is said on Good Friday and at the Easter Vigil of 1962, in its order."""
from __future__ import annotations

from pathlib import Path
import re
import sys
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _calendars  # noqa: E402

LEDGER = ROOT / "src/sources/inventories/roman-1962-proper-translations-v1.toml"
COMMUNION = ["Lord's Prayer", "Libera Nos", "Prayer before Communion", "Communion of the Priest",
             "Confession and Absolution", "Communion of the People"]


class HolyWeekOrderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.masses = _calendars.mass_index(_calendars.load_document(ROOT / "src/sources/calendars", "roman-1962"))
        cls.english = [row for row in tomllib.loads(LEDGER.read_text(encoding="utf-8"))["entries"]
                       if row["mass"] in ("good-friday", "easter-vigil")]

    def test_good_friday_has_its_communion_rite_in_the_order_of_the_book(self) -> None:
        propers = self.masses["good-friday"]["propers"]
        names = [one["name"] for one in propers]
        at = names.index(COMMUNION[0])
        self.assertEqual(names[at:at + 6], COMMUNION)
        self.assertEqual((names[at - 1], names[at + 6]),
                         ("Antiphons at the Translation of the Blessed Sacrament", "Psalm at the Communion"))
        translated = {row["proper"] for row in self.english if row["mass"] == "good-friday"}
        for one in propers[at:at + 6]:
            with self.subTest(proper=one["name"]):
                # The page of the book brings its directions onto the page of the day.
                self.assertTrue(one["text"] and one["notes"] and one["consultation_page"] in (261, 262))
                self.assertIn(one["name"], translated)
        texts = " ".join(one["text"] for one in propers[at:at + 6])
        # The book has neither the kiss of peace nor the breaking of the host here.
        self.assertNotRegex(texts, r"Pax Domini|qui tollis peccata mundi: miserere")

    def test_priest_and_people_alternate_in_the_baptismal_promises(self) -> None:
        latin = next(one for one in self.masses["easter-vigil"]["propers"] if one["name"] == "Renewal of Baptismal Promises")
        english = next(row for row in self.english if row["proper"] == "Renewal of Baptismal Promises")
        for side, priest, people in ((latin, "Celebrans", "Omnes"), (english["translations"][0], "Celebrant", "All")):
            with self.subTest(priest=priest):
                openings = [row["opens"] for row in side["text_structure"]["stanzas"]]
                turns = [found[1] for found in (re.match(rf"({priest}|{people}):", one) for one in openings) if found]
                self.assertEqual(turns, [priest, people] * 8)


if __name__ == "__main__":
    unittest.main()
