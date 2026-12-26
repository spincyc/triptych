"""A memorial keeps the weekday's readings, except those the Lectionary marks proper."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _calendars  # noqa: E402
import _memorial_readings as readings  # noqa: E402

FILE = ROOT / "src/sources/inventories/postconciliar-memorial-readings-v1.toml"
PASSAGE = "passage.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981.praenotanda-82-84"
SCAN = ("artifact.catholic-church.ordo-lectionum-missae.latin-editio-typica-altera-1981."
        "internet-archive-scan-pdf-ed4bc14e")
RECORDS = {PASSAGE: {"record_type": "passage"}, SCAN: {"record_type": "artifact"}}
MODULE = ROOT / "src/web/browser/liturgy/memorial-readings.js"

FIRST, PSALM, VERSE, GOSPEL = readings.SLOTS


def slot(*names: str) -> list[dict]:
    return [{"name": name} for name in names]


class MarkedReadings(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.document = _calendars.read_yaml(ROOT / "src/sources/calendars/postconciliar/propers.yaml")
        cls.rulings = readings.load(FILE, cls.document, RECORDS)

    def test_every_memorial_has_a_ruling(self) -> None:
        self.assertEqual(set(self.rulings), set(readings.memorials(self.document)))

    def test_the_marked_readings_are_the_printed_ones(self) -> None:
        self.assertEqual({key: row["proper"] for key, row in self.rulings.items() if row["proper"]}, {
            "saints-timothy-titus-bishops": [FIRST],
            "saint-barnabas-apostle": [FIRST],
            "saint-joseph-worker": [GOSPEL],
            "immaculate-heart-blessed-virgin-mary": [GOSPEL],
            "saints-martha-mary-lazarus": [GOSPEL],
            "passion-saint-john-baptist": [GOSPEL],
            "our-lady-sorrows": [GOSPEL],
            "holy-guardian-angels": [GOSPEL],
            "dedication-basilicas-saints-peter-paul-apostles": [FIRST, PSALM, VERSE, GOSPEL],
            "blessed-virgin-mary-mother-church": [FIRST, PSALM, VERSE, GOSPEL],
        })

    def test_the_psalm_and_the_acclamation_go_with_their_reading(self) -> None:
        self.assertEqual(self.rulings["saint-barnabas-apostle"]["keep"], [FIRST, PSALM])
        self.assertEqual(self.rulings["holy-guardian-angels"]["keep"], [VERSE, GOSPEL])

    def test_an_unlisted_memorial_or_an_absent_slot_is_refused(self) -> None:
        text = FILE.read_text(encoding="utf-8")
        for broken in (text.replace('  "saint-ambrose-bishop-doctor-church",\n', ""),
                       text.replace('slots = ["Gospel"]', 'slots = ["Second Reading"]', 1),
                       text.replace(SCAN, "artifact.nobody", 1)):
            with self.subTest(change=len(broken)), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / FILE.name
                path.write_text(broken, encoding="utf-8")
                with self.assertRaises(ValueError):
                    readings.load(path, self.document, RECORDS)


class JoinedReadings(unittest.TestCase):
    def join(self, keep: list[str], choice: str | None = None, weekday: list[dict] | None = None,
             own: list[dict] | None = None):
        given = {
            "mass": {"key": "saint", "memorial_readings": {"keep": keep, "locus": "n. 1"},
                     "propers": slot("Collect", FIRST, PSALM, VERSE, GOSPEL) if own is None else own},
            "weekday": {"key": "feria", "propers": slot(FIRST, PSALM, VERSE, GOSPEL) if weekday is None else weekday},
            "choice": choice,
        }
        script = ("const m=require(process.argv[1]);const r=m.join(JSON.parse(process.argv[2]));"
                  "console.log(JSON.stringify(r&&{a:r.alternative,rows:r.rows.map(x=>[x.proper.name,x.owner])}))")
        done = subprocess.run(["node", "-e", script, str(MODULE), json.dumps(given)],
                              check=True, capture_output=True, text=True)
        return json.loads(done.stdout)

    def test_the_weekday_is_the_default_and_the_saint_the_alternative(self) -> None:
        self.assertEqual(self.join([]), {"a": True, "rows": [[n, "feria"] for n in readings.SLOTS]})
        self.assertEqual(self.join([], "memorial"), {"a": True, "rows": [[n, "saint"] for n in readings.SLOTS]})

    def test_a_proper_gospel_stays_whatever_is_chosen(self) -> None:
        self.assertEqual(self.join([VERSE, GOSPEL])["rows"],
                         [[FIRST, "feria"], [PSALM, "feria"], [VERSE, "saint"], [GOSPEL, "saint"]])

    def test_wholly_proper_readings_offer_no_choice(self) -> None:
        self.assertEqual(self.join(list(readings.SLOTS)), {"a": False, "rows": [[n, "saint"] for n in readings.SLOTS]})

    def test_the_view_puts_the_weekday_readings_in_the_memorial_mass(self) -> None:
        given = {"mass": {"key": "saint", "memorial_readings": {"keep": [], "locus": "n. 1"},
                          "propers": slot("Entrance Antiphon", "Collect", "Prayer over the Offerings")},
                 "weekday": {"key": "feria", "propers": slot("Collect", FIRST, PSALM, VERSE, GOSPEL)}}
        script = ("const m=require(process.argv[1]);const v=m.view(JSON.parse(process.argv[2]));"
                  "console.log(JSON.stringify(v.propers.map(x=>[x.name,x.reading_of||null])))")
        done = subprocess.run(["node", "-e", script, str(MODULE), json.dumps(given)],
                              check=True, capture_output=True, text=True)
        self.assertEqual(json.loads(done.stdout), [
            ["Entrance Antiphon", None], ["Collect", None], [FIRST, "feria"], [PSALM, "feria"],
            [VERSE, "feria"], [GOSPEL, "feria"], ["Prayer over the Offerings", None]])

    def test_a_rule_of_the_weekday_goes_with_the_readings_it_governs(self) -> None:
        def at(name: str, mass: str = "feria") -> dict:
            return {"mass": mass, "form_id": "main", "proper": name, "occurrence": 1}

        def member(name: str, mass: str = "feria") -> dict:
            return {"appointment": at(name, mass), "material_cycle": {"family": None, "cycle": "all"}}

        rows = slot(FIRST, PSALM, VERSE, GOSPEL)
        for row, group in ((rows[0], "first"), (rows[3], "gospel")):
            row.update(source_path_relation="year-a", appointment_identity=at(row["name"]),
                       ordinary_disposition={"kind": "alternative", "group": group, "option": "one"})
        rule = {"id": "year-a", "form_id": "main", "basis": "n. 1", "source_edition": "demo", "paths": [
            {"id": "one", "standing": "principal", "calendar_cycles": {"family": "sunday", "in": ["A"]},
             "choices": {"first": "one", "gospel": "one"}, "members": [member(FIRST), member(GOSPEL)]}]}
        script = ("const m=require(process.argv[1]);const g=JSON.parse(process.argv[2]);const v=m.view(g);"
                  "console.log(JSON.stringify([v.proper_source_paths||null,"
                  "v.propers.filter(x=>x.source_path_relation).map(x=>x.appointment_identity),g]))")
        for keep, names, choices in (([], [FIRST, GOSPEL], {"first": "one", "gospel": "one"}),
                                     ([VERSE, GOSPEL], [FIRST], {"first": "one"}),
                                     (list(readings.SLOTS), [], None)):
            given = {"mass": {"key": "saint", "memorial_readings": {"keep": keep, "locus": "n. 1"},
                              "propers": slot("Collect", FIRST, PSALM, VERSE, GOSPEL)},
                     "weekday": {"key": "feria", "propers": rows, "proper_source_paths": [rule]}}
            with self.subTest(keep=keep):
                done = subprocess.run(["node", "-e", script, str(MODULE), json.dumps(given)],
                                      check=True, capture_output=True, text=True)
                paths, identities, after = json.loads(done.stdout)
                self.assertEqual(identities, [at(name, "saint") for name in names])
                self.assertEqual(paths, None if choices is None else [{**rule, "paths": [{
                    **rule["paths"][0], "choices": choices, "members": [member(name, "saint") for name in names]}]}])
                self.assertEqual(after, given)

    def test_a_weekday_reading_offered_ad_libitum_is_kept_beside_the_principal_one(self) -> None:
        script = "console.log(JSON.stringify(process.argv.slice(2).map(require(process.argv[1]).groupOf)))"
        done = subprocess.run(["node", "-e", script, str(MODULE), "First Reading (ad libitum)",
                               "Gospel (ad libitum)", "Gospel (shorter form)", "Second Reading", "Collect"],
                              check=True, capture_output=True, text=True)
        self.assertEqual(json.loads(done.stdout), [0, 1, 1, -1, -1])

    def test_a_day_loads_its_displaced_weekday_and_leaves_the_shared_structure_alone(self) -> None:
        script = """
const m = require(process.argv[1]);
const [first, psalm, verse, gospel] = JSON.parse(process.argv[2]);
const rows = (...names) => names.map((name) => ({ name }));
const structure = { reader_index: true, masses: [
  { key: 'saint', memorial_readings: { keep: [], locus: 'n. 1' }, propers: rows('Collect') },
  { key: 'feria', payload: 'x' }, { key: 'other', payload: 'y' } ] };
const derived = { options: [{
  candidates: [{ key: 'saint', nature: 'sanctoral', certain: true }, { key: 'feria', nature: 'weekday', certain: true }],
  readable: [{ key: 'saint', state: 'said' }, { key: 'feria', state: 'displaced' }] }] };
const asked = [];
m.prepare({ structure, derived, load: null, hydrate: async (input) => {
  asked.push(...input.roots);
  input.structure.masses[1] = { key: 'feria', propers: rows(first, psalm, verse, gospel) };
} }).then((day) => console.log(JSON.stringify({ asked,
  day: day.masses[0].propers.map((one) => one.name),
  shared: structure.masses[0].propers.map((one) => one.name) })));
"""
        done = subprocess.run(["node", "-e", script, str(MODULE), json.dumps([FIRST, PSALM, VERSE, GOSPEL])],
                              check=True, capture_output=True, text=True)
        self.assertEqual(json.loads(done.stdout), {
            "asked": ["feria"], "day": ["Collect", FIRST, PSALM, VERSE, GOSPEL], "shared": ["Collect"]})

    def test_missing_rows_never_empty_the_page(self) -> None:
        self.assertIsNone(self.join([], weekday=slot(FIRST, PSALM)))
        self.assertEqual(self.join([], own=slot("Collect")), {"a": False, "rows": [[n, "feria"] for n in readings.SLOTS]})

    def test_lent_and_shorter_forms_keep_their_place(self) -> None:
        lent = slot(FIRST, PSALM, "Verse Before the Gospel", GOSPEL, "Gospel (shorter form)")
        self.assertEqual([name for name, _ in self.join([], weekday=lent)["rows"]], [row["name"] for row in lent])


if __name__ == "__main__":
    unittest.main()
