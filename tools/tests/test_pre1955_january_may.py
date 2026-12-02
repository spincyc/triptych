"""The dated January octaves, Epiphany Vigil and May feasts in the Bonn missal."""
from pathlib import Path
import subprocess
import sys
import unittest

from tools.tests._product_data import browser_data_root

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _calendars as calendars
from _reader_publication_products import _tool


class JanuaryAndMay(unittest.TestCase):
    def test_native_dates_and_roles_keep_their_own_edition(self):
        root = ROOT / "src/sources/calendars"
        early = calendars.load_document(root, "roman-pre-1955")
        masses = calendars.mass_index(early)
        later = calendars.mass_index(calendars.load_document(root, "roman-1962"))
        expected = {"octave-saint-stephen": "01-02", "octave-saint-john": "01-03",
                    "octave-holy-innocents": "01-04", "vigil-epiphany": "01-05",
                    "ss-philippi-iacobi-apostolorum": "05-01",
                    "invention-holy-cross": "05-03", "apparition-saint-michael": "05-08"}
        resolved = {}
        for key, stamp in expected.items():
            self.assertEqual(masses[key]["date"], stamp)
            self.assertEqual(masses[key]["recension"]["calendar"], "roman-pre-1955")
            rows, errors = calendars.resolve_propers(early, masses[key], masses=masses)
            self.assertEqual(errors, [])
            self.assertFalse(any(getattr(row, "appointment_applicability", None) for _, row, _ in rows))
            resolved[key] = [row for _, row, _ in rows]
        self.assertEqual(set(expected) & set(later), {"ss-philippi-iacobi-apostolorum"})
        self.assertEqual(later["ss-philippi-iacobi-apostolorum"]["date"], "05-11")
        self.assertEqual([row["name"] for row in resolved["vigil-epiphany"]], [
            "Introit", "Collect", "Collect (S. Telesphori)", "Collect (De S. Maria)",
            "Epistle", "Gradual", "Alleluia", "Gospel", "Offertory", "Secret",
            "Secret (S. Telesphori)", "Secret (De S. Maria)", "Communion",
            "Postcommunion", "Postcommunion (S. Telesphori)", "Postcommunion (De S. Maria)",
        ])
        self.assertEqual(next(r for r in resolved["vigil-epiphany"] if r["name"] == "Gospel")["verses"][0]["ref"],
                         "Matthew 2:19-23")
        self.assertNotIn("Tract", [r["name"] for r in resolved["octave-saint-john"]])
        self.assertEqual([v["ref"] for v in resolved["octave-saint-john"][0]["verses"]],
                         ["Sirach 15:5", "Psalm 91:2"])
        self.assertEqual(next(r for r in resolved["octave-saint-stephen"] if r["name"] == "Collect")
                         ["consultation_page"], 131)
        self.assertEqual([r["name"] for r in resolved["ss-philippi-iacobi-apostolorum"]],
                         ["Introit", "Collect", "Lesson", "Alleluia", "Gospel", "Offertory",
                          "Secret", "Communion", "Postcommunion"])

    def test_annual_precedence_and_rogation_service_context(self):
        subprocess.run(["node", str(ROOT / "tools/tests/pre1955_january_may.cjs"),
                        str(browser_data_root())], cwd=ROOT, check=True)

    def test_the_1962_annual_source_keeps_its_january_and_may_appointments(self):
        days = _tool(ROOT, "calendar-days")
        index = days.load_calendar(ROOT / "src/sources/calendars", "roman-1962")
        index["fixed"] = {y: days.fixed_dates(index, y) for y in range(2027, 2037)}
        years = days.build_years(index, list(range(2027, 2038)))
        for year in range(2027, 2037):
            with self.subTest(year=year):
                data = days.year_document(index, year, years)
                keys = lambda stamp: {r["key"] for r in data["days"].get(f"{year}-{stamp}", [])}
                self.assertIn("s-ioseph-opificis-sponsi-beatae-mariae", keys("05-01"))
                self.assertIn("ss-philippi-iacobi-apostolorum", keys("05-11"))
                self.assertNotIn("invention-holy-cross", keys("05-03"))
                self.assertNotIn("apparition-saint-michael", keys("05-08"))
                for n, key in enumerate(["octave-saint-stephen", "octave-saint-john",
                                        "octave-holy-innocents", "vigil-epiphany"], 2):
                    self.assertNotIn(key, keys(f"01-0{n}"))
                self.assertFalse(any(r["key"] == "rogation-mass" for rows in
                                     data["ferial_formulary"].values() for r in rows))
