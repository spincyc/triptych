"""What the older Missal leaves out of the Order of Mass, from its own rubrics."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import unittest

from tools.tests._product_data import browser_data_root

ROOT = Path(__file__).resolve().parents[2]
SOURCES = ROOT / "src/sources"
INVENTORIES = SOURCES / "inventories"
sys.path.insert(0, str(ROOT / "scripts"))
from _reader_publication_products import _tool  # noqa: E402


def inventory(key: str) -> dict:
    return tomllib.loads((INVENTORIES / f"{key}-ordo-missae-v1.toml").read_text(encoding="utf-8"))


class OlderUsageRules(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tool = _tool(ROOT, "mass-ordinary")
        cls.source = inventory("roman-pre-1955")

    def table(self, source: dict) -> dict:
        return self.tool.pre_1955_usage_table(source, SOURCES, "demo").get("ordinary_usage", {})

    def test_the_rules_are_this_books_own(self) -> None:
        table = self.table(self.source)
        self.assertEqual(set(table), {"requiem", "passiontide", "no_agnus_dei", "last_gospel"})
        later = inventory("roman-1962")
        self.assertEqual(self.table(later), {})
        self.assertNotIn("pre-1955-", json.dumps(later["sections"]))
        self.assertNotIn("1962-", json.dumps(
            [one for section in self.source["sections"] for one in section.get("element_conditions", [])]))
        # Holy Thursday is inside the span, Holy Saturday and the feast are not.
        season = table["passiontide"]["masses"]
        self.assertIn("mass-of-the-lords-supper", season)
        self.assertTrue({"easter-vigil", "comm-septem-dolorum-beatae-mariae-virginis"}.isdisjoint(season))

    def test_every_requiem_of_the_calendar_is_one_here(self) -> None:
        masses = self.tool._calendars.mass_index(self.tool._calendars.load_document(
            SOURCES / "calendars", "roman-pre-1955", effective=True))
        requiem = self.table(self.source)["requiem"]["masses"]
        self.assertLessEqual({key for key, mass in masses.items() if mass.get("kind") == "requiem"}, set(requiem))
        # Those taken from the 1962 calendar name no kind; their section tells it.
        self.assertLessEqual({key for key in masses if key.startswith("requiem-")}, set(requiem))
        self.assertIn("commemoratione-omnium-fidelium-defunctorum", requiem)
        self.assertEqual(len(requiem), len(set(requiem)))

    def test_a_rule_without_its_place_or_with_an_unknown_mass_is_refused(self) -> None:
        def change(path: str, value: object) -> dict:
            source = deepcopy(self.source)
            *above, last = path.split(".")
            at = source["ordinary_usage"]
            for key in above:
                at = at[key]
            at[last] = value
            return source

        another = self.source["ordinary_usage"]["last_gospel"]["another"]
        for path, value, words in (
            ("requiem.locus", " ", "its place in the book"),
            ("passiontide.masses", ["no-such-mass"], "unknown or repeated Mass"),
            ("no_agnus_dei.masses", ["easter-vigil", "easter-vigil"], "unknown or repeated Mass"),
            ("later", {}, "lacks one of the older book's rules"),
            ("last_gospel.another", [{"mass": "trinity", "form": "main"}], "its place in the book"),
            ("last_gospel.another", [*another, another[0]], "unknown or repeated Mass"),
            ("last_gospel.another", [another[0] | {"form": "noon"}], "invalid last Gospel form"),
            ("last_gospel.commemorated", ["feast"], "unknown kind of day"),
            ("last_gospel.open_sundays", ["no-such-date"], "unknown kind of day or date"),
            ("last_gospel.note", " ", "lacks its note"),
            ("last_gospel.another", [another[0] | {"note": ""}], "needs its source and its note"),
            ("last_gospel.another", [another[0] | {"conditional": False}], "its place in the book"),
            ("last_gospel.another", [another[0] | {"gospel": {"day": "feria", "proper": "Gospel"}}], "needs its source"),
            ("last_gospel.another", [another[0] | {"gospel": {"mass": "no-such-mass", "proper": "Gospel"}}], "not one held Gospel"),
            ("last_gospel.another", [another[0] | {"gospel": {"mass": "epiphania-domini", "proper": "Collect"}}], "not one held Gospel"),
        ):
            with self.subTest(path=path, words=words), self.assertRaisesRegex(self.tool.SourceError, words):
                self.table(change(path, value))

    def test_masses_with_several_lessons_follow_this_book(self) -> None:
        frames = self.tool.lesson_frame_table(self.source, SOURCES, "demo")
        later = {(row["mass"], row["form_id"]): row for row in
                 self.tool.lesson_frame_table(inventory("roman-1962"), SOURCES, "demo")}
        self.assertNotIn("shorter", {row["form_id"] for row in frames})
        for row in frames:
            with self.subTest(mass=row["mass"]):
                self.assertTrue("Bonn PDF" in row["locus"] and "Tours 1922 PDF" in row["locus"])
                # The parts stand in one order in both books. The ceremonies are each book's own.
                other = later[row["mass"], row["form_id"]]
                for field in ("preliminary", "collect", "reading", "chants", "gloria", "preparation"):
                    self.assertEqual(row[field], other[field])
        cues = self.source["lesson_frame_cues"]
        self.assertIn("sine mora surgens", cues["editorial_note_la"])
        self.assertNotIn("silence", cues["editorial_note_en"])
        for change, words in (({"preliminary": frames[0]["preliminary"][:-1]}, "complete Proper order"),
                              ({"mass": "no-such-mass"}, "unknown lesson frame"),
                              ({"passion": {}}, "exact source fields")):
            with self.subTest(change=change), self.assertRaisesRegex(self.tool.SourceError, words):
                self.tool.lesson_frame_table({**self.source, "lesson_frames": [frames[0] | change]}, SOURCES, "demo")

    def test_the_passion_has_its_two_parts_and_this_books_ceremonies(self) -> None:
        sections = [{"elements": [{"key": "oblatio/dominus-sit-in-corde-meo"},
                                  {"key": "oblatio/dominus-vobiscum-ante-evangelium"}]}]
        read = lambda source: self.tool.passion_reading_table(source, SOURCES, sections, "demo")
        table = read(self.source)["passion_readings"]
        self.assertEqual([row["mass"] for row in table["masses"]], ["palm-sunday", "holy-tuesday", "holy-wednesday"])
        self.assertEqual(read(inventory("roman-1962")), {})
        first = table["masses"][0]
        for change, words in (({"locus": " "}, "exact source fields"), ({"omit": ["oblatio/no-such-part"]}, "does not hold"),
                              ({"masses": []}, "names no Mass"), ({"masses": [first, first]}, "repeated"),
                              ({"masses": [first | {"last": "Gospel"}]}, "two parts"),
                              ({"masses": [first | {"mass": "good-friday"}]}, "two parts")):
            with self.subTest(change=change), self.assertRaisesRegex(self.tool.SourceError, words):
                read({**self.source, "passion_readings": table | change})

    def test_a_note_in_a_reading_names_one_held_part(self) -> None:
        notes = self.tool.reading_note_table(self.source, SOURCES, "demo")["reading_notes"]
        self.assertEqual(self.tool.reading_note_table(inventory("roman-1962"), SOURCES, "demo"), {})
        for change, words in (({"proper": "No such part"}, "unheld Proper"), ({"occurrence": 2}, "unheld Proper"),
                              ({"note": " "}, "lacks its words"), ({"locus": ""}, "lacks its words"),
                              ({"form_id": "shorter-still"}, "unheld Proper"), ({"extra": 1}, "exact source fields")):
            with self.subTest(change=change), self.assertRaisesRegex(self.tool.SourceError, words):
                self.tool.reading_note_table({**self.source, "reading_notes": [notes[0] | change]}, SOURCES, "demo")
        with self.assertRaisesRegex(self.tool.SourceError, "repeated"):
            self.tool.reading_note_table({**self.source, "reading_notes": [notes[0], notes[0]]}, SOURCES, "demo")

    def day(self, change=None) -> dict:
        source = deepcopy(self.source)
        if change:
            change(source["day_ordinary"])
        options = [{"id": one} for one in (
            "communis", "trinitate", "nativitate", "epiphania", "quadragesima", "sancta-cruce", "paschalis", "ascensione",
            "spiritu-sancto", "beata-maria-virgine", "apostolis", "sacro-corde", "christo-rege", "sancto-ioseph", "defunctis")]
        return self.tool.day_ordinary_table(source, {"preface": {"options": options}}, SOURCES, "demo")["day_ordinary"]

    def test_the_creed_and_preface_come_from_this_books_directions(self) -> None:
        preface = self.day()["preface"]
        self.assertEqual(preface["masses"]["s-barnabae-apostoli"], "apostolis")
        self.assertEqual(preface["masses"]["solemnity-saint-joseph"], "sancto-ioseph")
        # Bonn makes these depend on the octave, and lends no Pope's Preface.
        self.assertTrue({"pentecost-2", "pentecost-3", "s-ioachim-patris-beatae-mariae-virginis", "s-damasi-i-papae-confessoris",
                         "requiem-daily"}.isdisjoint(preface["masses"]))
        self.assertEqual(preface["popes"]["s-damasi-i-papae-confessoris"], "apostolis")
        self.assertEqual(self.tool.day_ordinary_table(inventory("roman-1962"), {}, SOURCES, "demo"), {})

    def test_a_faulty_creed_or_preface_rule_is_refused(self) -> None:
        for part, key, value, words in (
            ("creed", "locus", " ", "its place in the book"),
            ("creed", "masses", ["trinity", "trinity"], "repeats a Mass"),
            ("creed", "masses", ["no-such-mass"], "unknown Mass"),
            ("creed", "simple", ["no-such-basis"], "unknown kind of day"),
            ("preface", "sunday", "no-such-preface", "unknown Preface"),
            ("preface", "octaves", {"no-such-mass": "communis"}, "unknown Mass"),
            ("preface", "running", [{"anchor": "advent", "from": 1, "to": 2, "option": "communis"}], "invalid span"),
            ("preface", "running", [{"from": "12-08", "option": "communis"}], "invalid span"),
        ):
            with self.subTest(part=part, key=key, value=value), self.assertRaisesRegex(self.tool.SourceError, words):
                self.day(lambda rule: rule[part].__setitem__(key, value))

    def test_the_dismissal_names_its_masses_and_both_answers(self) -> None:
        turns = [{"key": key, "text": key} for key in ("priest-1", "server-1", "priest-2", "server-2")]
        frame = [{"elements": [{"key": self.source["dismissal"]["element"],
                                "translations": [{"lang": "la", "turns": turns}]}]}]
        def table(sections: list = frame, **change: object) -> dict:
            source = {"calendar": "roman-pre-1955", "dismissal": self.source["dismissal"] | change}
            return self.tool.dismissal_table(source, SOURCES, sections, "demo")
        self.assertEqual(table()["dismissal"]["rule"], "gloria")
        self.assertIn("easter-sunday", table()["dismissal"]["alleluia"])
        self.assertEqual(self.tool.dismissal_table({"calendar": "roman-pre-1955"}, SOURCES, frame, "demo"), {})
        silent = deepcopy(frame)
        silent[0]["elements"][0]["translations"][0]["turns"].pop()
        for change, words in (
            ({"rule": "custom"}, "needs its element, rule"),
            ({"locus": " "}, "needs its element, rule"),
            ({"element": "conclusio/none"}, "names no element"),
            ({"alleluia": ["no-such-mass"]}, "must list Masses of this calendar"),
            ({"sections": silent}, "the answer apart in la"),
        ):
            with self.subTest(change=change), self.assertRaisesRegex(self.tool.SourceError, words):
                table(**change)

    def test_a_rubric_stands_where_the_missal_has_it(self) -> None:
        frame = [{"key": "one", "elements": [{"key": "one/a"}, {"key": "one/b"}]},
                 {"key": "two", "elements": [{"key": "two/c"}, {"key": "two/d"}]}]
        def move(**change: str) -> list:
            sections = deepcopy(frame)
            self.tool.move_elements({"moved": [{"element": "two/c", "after": "one/a", "basis": "Synthetic."} | change]},
                                    sections, "demo")
            return [[row["key"] for row in section["elements"]] for section in sections]
        self.assertEqual(move(), [["one/a", "two/c", "one/b"], ["two/d"]])
        for change in ({"element": "two/x"}, {"after": "one/x"}, {"after": "two/c"}, {"basis": " "}):
            with self.subTest(change=change), self.assertRaises(self.tool.SourceError):
                move(**change)

    def test_a_section_without_its_namesake_has_another_name(self) -> None:
        elements = [{"key": "end/gospel"}, {"key": "end/blessing"}]
        def name(rule: object) -> dict:
            return self.tool.section_name_without({"key": "end", "name_without": rule}, elements, "demo")
        self.assertEqual(name({"element": "gospel", "name": "The End"}),
                         {"name_without": {"element": "end/gospel", "name": "The End"}})
        self.assertEqual(self.tool.section_name_without({"key": "end"}, elements, "demo"), {})
        for rule in ({"element": "gospel"}, {"element": "none", "name": "The End"}, {"element": "gospel", "name": ""}):
            with self.subTest(rule=rule), self.assertRaisesRegex(self.tool.SourceError, "name_without"):
                name(rule)

    def test_each_rule_shows_and_leaves_out_its_parts(self) -> None:
        with tempfile.TemporaryDirectory() as held:
            subprocess.run([sys.executable, str(ROOT / "tools/mass-ordinary"), "structure", "--out", held],
                           cwd=ROOT, check=True, capture_output=True, text=True)
            ran = subprocess.run(["node", str(ROOT / "tools/tests/pre1955_ordinary_usage.cjs"),
                                  held, str(browser_data_root())],
                                 cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(ran.returncode, 0, ran.stderr)


if __name__ == "__main__":
    unittest.main()
