"""Masses for the dead, votive Masses and occasional prayers are chosen, never appointed."""
from __future__ import annotations

from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
import gzip
import json
from pathlib import Path
import sys
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "scripts"), str(Path(__file__).resolve().parent)]
import _calendars as C
from _product_data import browser_data_root

CALENDARS = ROOT / "src/sources/calendars"
NAMES = ("roman-1962", "roman-pre-1955")


def tool(name):
    loader = SourceFileLoader("_chosen_" + name.replace("-", "_"), str(ROOT / "tools" / name))
    module = module_from_spec(spec_from_loader(loader.name, loader))
    sys.modules[loader.name] = module
    loader.exec_module(module)
    return module


def chosen(name):
    document = C.load_document(CALENDARS, name, effective=True)
    return {
        mass["key"]: mass
        for section, body in document["sections"].items() if section in C.CHOSEN_KINDS
        for mass in body["masses"]
    }


class ChosenMassTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.checker = tool("check-calendar-masses")
        cls.masses = {name: chosen(name) for name in NAMES}

    def problems(self, kind, **fields):
        found: list[str] = []
        mass = {"key": "a-chosen-mass", "name": "Missa electa", "registry": "1",
                "propers": [{"name": "Gospel", "refs": ["John 11:21-27"]}], **fields}
        self.checker.check_entry(mass, 0, found, section_kind=kind, calendar="roman-1962")
        return [problem for problem in found if "season" in problem or "date" in problem]

    def test_checker_accepts_a_chosen_mass_without_a_day(self):
        for kind in C.CHOSEN_KINDS:
            with self.subTest(kind=kind):
                self.assertEqual(self.problems(kind), [])

    def test_checker_refuses_a_day_on_a_chosen_mass(self):
        for kind in C.CHOSEN_KINDS:
            for fields in ({"season": "advent"}, {"date": "11-02", "rank": "III classis"}):
                with self.subTest(kind=kind, fields=fields):
                    self.assertTrue(any("no day appoints this Mass" in p for p in self.problems(kind, **fields)))

    def test_every_chosen_mass_stands_alone(self):
        for name, masses in self.masses.items():
            self.assertTrue(masses)
            for key, mass in masses.items():
                with self.subTest(calendar=name, mass=key):
                    self.assertFalse({"season", "date", "forms"} & set(mass))

    def test_day_and_rubric_tables_never_read_them(self):
        days, rubrics = tool("calendar-days"), tool("calendar-rubrics")
        for name, masses in self.masses.items():
            with self.subTest(calendar=name):
                self.assertFalse(set(masses) & set(rubrics.load_masses(CALENDARS, name)))
                self.assertFalse(set(masses) & set(days.load_calendar(CALENDARS, name)["masses"]))

    def test_no_day_is_given_one(self):
        for name, masses in self.masses.items():
            folder = browser_data_root(ROOT) / "structure/calendar" / name
            files = sorted(folder.glob("*.json.gz"))
            self.assertTrue(files, folder)
            for path in files:
                text = gzip.decompress(path.read_bytes()).decode("utf-8")
                with self.subTest(file=path.name):
                    self.assertEqual([key for key in masses if json.dumps(key) in text], [])

    def test_the_absolution_is_not_a_mass_with_missing_parts(self):
        for name, masses in self.masses.items():
            rites = {key: mass for key, mass in masses.items() if key.startswith("absolution-")}
            self.assertTrue(rites)
            for key, mass in rites.items():
                with self.subTest(calendar=name, mass=key):
                    self.assertEqual(mass["ordinary_frame"]["applicability"], "none")

    def test_the_nuptial_blessing_has_its_seat_in_both_missals(self):
        wanted = {"benedictio-nuptialis": ["Prayer over the Spouses", "Nuptial Blessing"],
                  "benedictio-sponsorum": ["Blessing of the Spouses"]}
        for name, masses in self.masses.items():
            source = tomllib.loads((ROOT / f"src/sources/inventories/{name}-ordo-missae-v1.toml").read_text(encoding="utf-8"))
            seats = {slot["key"]: slot.get("propers") for slot in source["slots"]}
            names = [proper["name"] for proper in masses["votive-spouses"]["propers"]]
            with self.subTest(calendar=name):
                self.assertEqual({key: seats.get(key) for key in wanted}, wanted)
                self.assertLess(names.index("Secret"), names.index("Nuptial Blessing"))
                self.assertLess(names.index("Nuptial Blessing"), names.index("Communion"))
                self.assertEqual(names[-1], "Blessing of the Spouses")

    def test_the_votive_masses_of_the_week(self):
        week = {"votive-" + key for key in (
            "trinity", "angels", "joseph", "peter-paul", "apostles", "apostle", "holy-spirit",
            "holy-spirit-grace", "eucharist", "high-priest", "cross", "passion")}
        self.assertLessEqual(week | {"votive-sacred-heart"}, set(self.masses["roman-1962"]))
        self.assertLessEqual(week, set(self.masses["roman-pre-1955"]))
        self.assertNotIn("votive-sacred-heart", self.masses["roman-pre-1955"])

    def test_the_votive_masses_for_various_needs(self):
        both = {"votive-" + key for key in (
            "pope-election", "pope-coronation", "bishop-anniversary", "propagation-faith", "defense-church",
            "unity-church", "war", "peace", "mortality", "remission-sins", "travellers", "sick", "sick-one",
            "sick-dying", "good-death", "any-necessity")}
        later = {"votive-" + key for key in (
            "religious-profession-men", "religious-profession-women", "ecclesiastical-vocations",
            "ecclesiastical-perseverance", "religious-vocations", "sick-dying-several")}
        self.assertLessEqual(both | later, set(self.masses["roman-1962"]))
        self.assertLessEqual(both, set(self.masses["roman-pre-1955"]))
        self.assertFalse(later & set(self.masses["roman-pre-1955"]))
        self.assertEqual(self.masses["roman-pre-1955"]["votive-defense-church"]["name"], "Missa contra paganos")
        self.assertEqual(self.masses["roman-pre-1955"]["votive-unity-church"]["name"], "Missa ad tollendum schisma")

    def test_the_occasional_prayers_are_sets_of_prayers_and_not_masses(self):
        slots = {"Collect", "Secret", "Hanc igitur", "Postcommunion"}
        for name, masses in self.masses.items():
            sets = {key: mass for key, mass in masses.items() if key.startswith("prayers-")}
            self.assertGreater(len(sets), 35)
            for key, mass in sets.items():
                with self.subTest(calendar=name, mass=key):
                    self.assertEqual(mass["ordinary_frame"]["applicability"], "none")
                    self.assertFalse({"season", "date", "forms"} & set(mass))
                    names = {proper["name"].split(" (")[0] for proper in mass.get("propers") or []}
                    self.assertLessEqual(names, slots)

    def test_each_calendar_has_its_own_occasional_prayers(self):
        older, newer = self.masses["roman-pre-1955"], self.masses["roman-1962"]
        for key in ("prayers-emperor", "prayers-public-penitents"):
            self.assertIn(key, older)
            self.assertNotIn(key, newer)
        for key in ("prayers-rulers", "prayers-bishop", "prayers-captives", "prayers-abbot-blessing",
                    "prayers-abbess-blessing", "prayers-virgins-blessing", "prayers-virgin-blessing",
                    "prayers-cemetery-blessing", "prayers-reconciliation"):
            self.assertIn(key, newer)
            self.assertNotIn(key, older)
        self.assertEqual(older["prayers-church-freedom"]["name"], "Contra persecutores Ecclesiae")

    def test_season_chants_of_a_votive_mass_are_offered_one_at_a_time(self):
        for name, masses in self.masses.items():
            for key, mass in masses.items():
                groups: dict[str, list[str]] = {}
                for proper in mass.get("propers") or []:
                    choice = proper.get("ordinary_disposition")
                    if choice:
                        groups.setdefault(choice["group"], []).append(choice["option"])
                for group, options in groups.items():
                    with self.subTest(calendar=name, mass=key, group=group):
                        self.assertGreater(len(options), 1)
                        self.assertEqual(len(options), len(set(options)))


if __name__ == "__main__":
    unittest.main()
