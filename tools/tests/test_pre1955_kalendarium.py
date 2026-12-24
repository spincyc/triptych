#!/usr/bin/env python3
"""The pre-1955 Kalendarium record, its placements, and the audit's regressions.

Expected days for 1943 to 1952 are those printed in the Catholic Directory for
Scotland of the year. Precedence follows Divino afflatu (AAS 3, 1911, pp.
641-648) and its implementing decree (AAS 5, 1913, pp. 457-464).
"""
from __future__ import annotations

import copy
import json
import shutil
import sys
import unittest
from datetime import date, timedelta
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
CALENDARS = ROOT / "src/sources/calendars"
OLDER = "roman-pre-1955"


def load_tool(name):
    loader = SourceFileLoader("kalendarium_" + name.replace("-", "_"), str(ROOT / "tools" / name))
    module = module_from_spec(spec_from_loader(loader.name, loader))
    sys.modules[loader.name] = module
    loader.exec_module(module)
    return module


days = load_tool("calendar-days")
rubrics = load_tool("calendar-rubrics")


class Resolver:
    def __init__(self, calendar):
        self.index = days.load_calendar(CALENDARS, calendar)
        built, problems, _ = rubrics.build(CALENDARS, calendar)
        if problems:
            raise AssertionError("; ".join(problems))
        self.rubrics, self.years = built[0], {}

    def year(self, civil_year):
        if civil_year not in self.years:
            built = days.build_years(self.index, [civil_year, civil_year + 1])
            days.with_fixed(self.index, [civil_year])
            self.years[civil_year] = days.year_document(self.index, civil_year, built)
        return self.years[civil_year]

    def derive(self, dates):
        answered = rubrics.run_model({"cases": [
            {"id": day, "date": day, "year": self.year(int(day[:4])), "rubrics": self.rubrics}
            for day in dates]})["results"]
        for row in answered:
            if not row.get("ok"):
                raise AssertionError(f"{row['id']}: {row.get('error')}")
        return {row["id"]: row["result"]["options"] for row in answered}


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class ResolvedDays(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.older = Resolver(OLDER)

    def assert_winners(self, expected, resolver=None):
        found = (resolver or self.older).derive(expected)
        for day, key in expected.items():
            with self.subTest(date=day):
                branch = found[day][0]
                self.assertTrue(branch["settled"], branch["unsettled"])
                self.assertEqual(branch["winner"]["key"] or branch["winner"]["id"], key)

    def test_days_printed_in_the_directories(self):
        self.assert_winners({
            "1943-11-20": "pentecost-23",
            "1946-01-12": "holy-family",
            "1951-01-07": "holy-family",
            "1951-01-08": "within-octave-epiphany",
            "1952-01-12": "holy-family",
            "1952-01-13": "commemoratione-baptismatis-domini-nostri-iesu-christi",
            "1951-01-18": "cathedrae-s-petri-apostoli-romae",
            "1946-04-29": "litania-maior",
            "1946-06-26": "within-octave-corpus-christi",
            "1946-08-01": "s-petri-apostoli-ad-vincula",
            "1946-10-26": "vigil-saints-simon-jude",
            "1946-11-08": "octave-day-all-saints",
            "1952-09-14": "exaltatione-s-crucis",
        })

    def test_an_ordinary_sunday_yields_only_to_the_classes_the_act_names(self):
        self.assert_winners({
            "2026-08-23": "pentecost-13",  # over the Vigil of Bartholomew and a double
            "2027-10-31": "christ-the-king",  # double of the first class
            "2025-09-14": "exaltatione-s-crucis",  # greater double of the Lord
            "2025-11-09": "dedicatione-archibasilicae-mi-salvatoris",  # second class, of the Lord
            "2027-01-24": "septuagesima",  # second-class Sunday, over a greater double
        })

    def test_no_day_is_refused_in_a_run_of_years(self):
        for civil_year in (1920, 1955, 2024, 2027, 2035, 2038):
            first = date(civil_year, 1, 1)
            span = [(first + timedelta(days=n)).isoformat() for n in range(365)]
            for day, options in self.older.derive(span).items():
                for branch in options:
                    self.assertTrue(branch["settled"], (day, branch["unsettled"]))

    def test_a_double_in_lent_offers_the_feast_or_the_feria_at_private_mass(self):
        # Divino afflatu, Titulus X.2.
        branch, = self.older.derive(["2026-03-12"])["2026-03-12"]
        choice, = branch["massChoices"]
        self.assertEqual({row["key"] for row in choice["among"]},
                         {"s-gregorii-i-papae-confessoris-ecclesiae", "lent-3-thursday"})

    def test_rogation_monday_is_a_greater_feria_with_the_rogation_mass(self):
        # Bonn PDF 37 and 477-478: the feria yields to a feast and is commemorated,
        # and the Mass of the Litanies stays available beside the feast.
        found = self.older.derive(["2028-05-22", "2027-05-03"])
        free, = found["2028-05-22"]
        self.assertEqual(free["winner"]["id"], "implied:rogation-monday")
        self.assertEqual(free["winner"]["formulary"]["key"], "rogation-mass")
        feast, = found["2027-05-03"]
        self.assertEqual(feast["winner"]["key"], "invention-holy-cross")
        self.assertIn(("rogation-mass", "additional"),
                      {(row["key"], row["state"]) for row in feast["readable"]})
        self.assertIn(("implied:rogation-monday", "commemorated"),
                      {(row["id"], row["disposition"]) for row in feast["losers"]})

    def prayers(self, stamps, kind="low_mass"):
        return {day: [row["source_key"] for row in branch["orations"][kind]]
                for day, (branch,) in self.older.derive(list(stamps)).items()}

    def test_every_litany_day_commemorates_the_rogations(self):
        # Bonn PDF 477-478, 692 and 694; Additions V.1, PDF 55. The vigil and the
        # feria add the prayers of the season to make three: PDF 478, 480 and 481.
        expected = {
            "2026-04-25": ["litania-maior", "rogation-mass"],
            "2027-04-25": ["litania-maior", "easter-4", "rogation-mass"],
            "2025-04-25": ["easter-friday", "rogation-mass"],
            "2038-04-27": ["easter-tuesday", "rogation-mass"],
            "2095-04-25": ["easter-monday", "rogation-mass"],
            "2027-05-03": ["invention-holy-cross", "rogation-mass", "comm-ss-alexandri-eventii-theoduli-martyrum"],
            "2025-05-27": ["s-bedae-venerabilis-confessoris-ecclesiae-doctoris", "rogation-mass",
                           "comm-s-ioannis-i-papae-martyris"],
            "2027-05-05": ["s-pii-v-papae-confessoris", "vigil-of-the-ascension", "rogation-mass"],
            "2028-05-24": ["vigil-of-the-ascension", "rogation-mass", "commune-festorum-bmv"],
            "2026-05-11": ["rogation-mass", "commune-festorum-bmv", "prayers-church-freedom"],
        }
        self.assertEqual(self.prayers(expected), expected)
        # 3 May, "in Missis privatis tantum": the sung Mass leaves out the martyrs.
        expected["2027-05-03"].pop()
        self.assertEqual(self.prayers(expected, "sung_non_conventual"), expected)

    def test_easter_monday_keeps_its_litanies_only_in_the_older_book(self):
        # Bonn PDF 477 and 692 move them from Easter Sunday alone; RG 80 from both.
        self.assertEqual(days.Anchors(2095, True).greater_litanies, date(2095, 4, 25))
        self.assertEqual(days.Anchors(2095).greater_litanies, date(2095, 4, 26))
        self.assertEqual(days.Anchors(2038, True).greater_litanies, date(2038, 4, 27))

    def test_christmas_eve_on_a_sunday_commemorates_the_sunday(self):
        # Bonn PDF 120-121, printed pp. 16-17.
        for kind in ("low_mass", "sung_non_conventual"):
            found = self.prayers(["2023-12-24", "2028-12-24", "2027-12-24"], kind)
            for day in ("2023-12-24", "2028-12-24"):
                self.assertEqual(found[day], ["vigil-nativity-lord", "advent-4"])
            self.assertEqual(found["2027-12-24"], ["vigil-nativity-lord"])

    def test_a_commemorated_advent_feria_has_its_sundays_prayers(self):
        # Bonn PDF 108, printed p. 4: "similiter sumuntur Orationes de Dominica".
        self.assertEqual(self.prayers(["2027-11-30", "2027-12-13", "2027-12-21"]), {
            "2027-11-30": ["s-andreae-apostoli", "advent-1"],
            "2027-12-13": ["s-luciae-virginis-martyris", "within-octave-immaculate-conception", "advent-3"],
            "2027-12-21": ["s-thomae-apostoli", "advent-4"],
        })

    def test_september_ember_days_follow_the_exaltation(self):
        for civil_year in range(2020, 2037):
            wednesday = date(civil_year, 9, 15)
            while wednesday.weekday() != 2:
                wednesday += timedelta(days=1)
            for offset, name in ((0, "wednesday"), (2, "friday"), (3, "saturday")):
                stamp = (wednesday + timedelta(days=offset)).isoformat()
                self.assertIn(f"september-ember-{name}",
                              [row["key"] for row in self.older.year(civil_year)["days"][stamp]])

    def test_a_weekday_without_a_mass_cites_a_rubric_of_the_older_missal(self):
        year = self.older.year(2026)
        rule = year["rules"][year["ferial_formulary"]["2026-10-22"][0]["rule"]]["rule"]
        self.assertTrue(rule.startswith("the rubric at the end of the First Sunday of Advent:"))
        # RGMR is the code of 1960.
        self.assertNotIn("RGMR", str(year))

    def test_postconciliar_ash_wednesday_and_lateran_dedication(self):
        # Universal Norms 16 a, 59 table 2; 5, 59 table 5.
        self.assert_winners({
            "2023-02-22": "ash-wednesday", "2034-02-22": "ash-wednesday",
            "2045-02-22": "ash-wednesday", "2102-02-22": "ash-wednesday",
            "2024-02-22": "chair-saint-peter-apostle",
            "2025-11-09": "dedication-lateran-basilica", "2031-11-09": "dedication-lateran-basilica",
            "2036-11-09": "dedication-lateran-basilica",
        }, Resolver("postconciliar"))


class SourceRecord(unittest.TestCase):
    def problems(self, change):
        document = rubrics.load_source(CALENDARS, OLDER)
        masses = copy.deepcopy(rubrics.load_masses(CALENDARS, OLDER))
        change(document, masses)
        return rubrics.kalendarium_rules(CALENDARS, OLDER, document, masses, OLDER)[1]

    def test_the_record_and_the_mass_index_agree_both_ways(self):
        self.assertEqual(self.problems(lambda document, masses: None), [])
        key = "s-iosaphat-episcopi-martyris"

        def undated(_, masses):
            masses[key]["date"] = None

        def moved(_, masses):
            masses[key]["date"] = "11-15"

        def extra(_, masses):
            masses["another-feast"] = {**masses[key], "key": "another-feast"}

        for change, text in ((undated, "carries no date"), (moved, "recorded on 11-14"),
                             (extra, "does not name it"), (lambda _, m: m.pop(key), "does not hold")):
            with self.subTest(text=text):
                self.assertTrue(any(text in row for row in self.problems(change)), text)


class PublishedFields(unittest.TestCase):
    def test_every_celebration_has_a_colour_with_its_rule(self):
        built, problems, _ = rubrics.build(CALENDARS, None)
        self.assertEqual(problems, [])
        for payload in built:
            with self.subTest(calendar=payload["calendar"]):
                rows = [*(row["colour"] for row in payload["keys"].values()), *payload["colours"]["days"].values()]
                self.assertEqual({row["id"] for row in payload["implied"]} - set(payload["colours"]["days"]), set())
                for row in rows:
                    self.assertTrue(row["rule"])
                    self.assertTrue(any(not use.get("optional") for use in row["uses"]))
                    self.assertTrue({use["colour"] for use in row["uses"]} <= set(rubrics.COLOURS))

    def test_days_of_two_colours_and_rose(self):
        built, _, _ = rubrics.build(CALENDARS, None)
        colour = {row["calendar"]: (lambda key, row=row: [
            use["colour"] for use in row["keys"][key]["colour"]["uses"]]) for row in built}
        self.assertEqual(colour["roman-1962"]("palm-sunday"), ["red", "violet"])
        self.assertEqual(colour["roman-1962"]("good-friday"), ["black", "violet"])
        self.assertEqual(colour["roman-1962"]("advent-3"), ["violet", "rose"])
        self.assertEqual(colour["postconciliar"]("good-friday"), ["red"])
        self.assertEqual(colour["postconciliar"]("lent-4"), ["violet", "rose"])
        self.assertEqual(colour[OLDER]("purificatione-beatae-mariae-virginis"), ["violet", "white"])

    def test_each_calendar_publishes_the_years_it_writes(self):
        built, _, _ = rubrics.build(CALENDARS, None)
        published = {row["calendar"]: row["civil_years"] for row in rubrics.index_document(built)["calendars"]}
        self.assertEqual({name: row["first"] for name, row in published.items()},
                         {"roman-1962": 1962, "postconciliar": 2002, OLDER: 1920})
        indexes = {name: days.load_calendar(CALENDARS, name) for name in published}
        written = days.index_document(indexes)
        self.assertEqual({row["calendar"]: row["civil_years"] for row in written["calendars"]}, published)
        self.assertEqual(written["span"], {"first": 2002, "last": 2120})

    def test_every_consulted_page_is_registered_once_with_a_note(self):
        """`mass-propers structure` refuses a consultation page with no registered facsimile."""
        inventory = days._calendars.read_toml(
            ROOT / "src/sources/inventories/roman-pre-1955-missal-witness-links-v1.toml")
        registered = [(page["mass"], page["page"]) for source in inventory["facsimiles"]
                      for page in source["pages"] if source["language"] == "la"]
        registered += [(row["mass"], int(row["url"].split("#page=")[1])) for row in inventory["entries"]
                       if row.get("language", "la") == "la" and "passage_id" not in row and "#page=" in row["url"]]
        document = days._calendars.read_yaml(CALENDARS / OLDER / "propers.yaml")
        masses = {mass["key"]: mass for section in document["sections"].values()
                  for mass in section.get("masses") or []}
        # A day that takes a whole formulary carries its consultation pages too.
        consulted = [(key, proper) for key, mass in masses.items()
                     for proper in mass.get("propers") or masses.get(
                         (mass.get("takes_from") or {}).get("mass"), {}).get("propers") or []
                     if "consultation_page" in proper]
        self.assertIn("vigil-saint-james", {key for key, _ in consulted})
        for key, proper in consulted:
            with self.subTest(mass=key, proper=proper["name"]):
                self.assertEqual(registered.count((key, proper["consultation_page"])), 1)
                self.assertTrue(proper.get("notes"))


if __name__ == "__main__":
    unittest.main()
