#!/usr/bin/env python3
"""The Ordinary variables a day appoints, seated over the real generated data.

C2 gaps G5-G8 (2026-10-19). Missal mode seats exactly the appointed Preface,
Communicantes and Hanc igitur, a typed stand-in where the appointed text is not
held or the appointment is not established, and never the common form in a
proper seat; the 1962 frame excludes the second-Postcommunion regime and Et
famulos; the postconciliar frame seats the Sequence; and on Pentecost Sunday
the postconciliar Day takes the Day form, the Vigil being appointed for the
evening before.
"""

from __future__ import annotations

import json
import subprocess
import unittest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root, read_json

ROOT = Path(__file__).resolve().parents[2]

NODE = r"""
const readProductJSON = file => require(require('path').join(process.cwd(), 'tools/tests/_product_data.cjs')).readProductJSON(process.cwd(), file);

const fs = require('fs');
const root = process.cwd() + '/src/web/browser/liturgy/';
const C = require(root + 'reader-state.js');
const A = require(root + 'reader-state-adapters.js');
const M = require(root + 'assembly-model.js');
const read = (p) => readProductJSON(p);
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
function request(entrance, calendar, date, form, choices) {
  const held = {
    schema: C.STATE_SCHEMA, entrance: entrance, civilDate: date,
    edition: { id: calendar }, calendar: { id: calendar },
    bible: { id: 'douay-rheims', numbering: 'vulgate' },
    languages: { orations: 'la', ordinary: 'en' }, requestedMode: 'missal',
    options: { ordinary: true, legitimate: {} },
    coverage: [], unresolvedChoices: [], sourceHooks: []
  };
  if (choices) held.properChoices = choices;
  if (form) {
    held.form = form;
    held.selectedReadableFormulary = { id: 'pentecost' };
  }
  return held;
}
function project(result) {
  return {
    resolved: result.resolved || null,
    choices: (result.unresolvedChoices || []).map((one) => one.id),
    ordinary: (result.events || []).filter((one) => one.kind === 'ordinary-element')
      .map((one) => one.id.replace('ordinary-element/', '')),
    propers: (result.events || []).filter((one) => one.kind === 'proper')
      .map((one) => [one.editionSlotLabel, one.seat && one.seat.id]),
    unresolved: (result.ordinaryUnresolved || []).map((one) => one.element)
  };
}
const out = {};
for (const row of input.days) {
  const year = read('src/web/data/structure/calendar/' + row.calendar + '/' +
    row.date.slice(0, 4) + '.json');
  const rubrics = read('src/web/data/structure/rubrics/' + row.calendar + '.json');
  const structure = read('src/web/data/structure/propers/' + row.calendar + '.json');
  out[row.id] = project(A.adaptDay({
    request: request('day', row.calendar, row.date, row.form, row.choices),
    derived: M.derive({ year: year, rubrics: rubrics, date: row.date }),
    structure,
    ordinary: read('src/web/data/structure/ordinary/' + row.calendar + '.json')
  }));
  const selected = structure.masses.find(mass => mass.key === out[row.id].resolved.formulary);
  out[row.id].sourceAppointments = selected.ordinary_appointments || null;
  out[row.id].frame = selected.ordinary_frame || null;
}
const propersRequest = {
  schema: C.STATE_SCHEMA, entrance: 'propers', civilDate: null,
  edition: { id: 'postconciliar' }, formulary: { id: 'pentecost' },
  bible: { id: 'douay-rheims', numbering: 'vulgate' },
  languages: { orations: 'la' }, requestedMode: 'read',
  options: { ordinary: false, legitimate: {} },
  coverage: [], unresolvedChoices: [], sourceHooks: []
};
out.propersPentecost = project(A.adaptPropers({
  request: propersRequest,
  structure: read('src/web/data/structure/propers/postconciliar.json')
}));
out.propersPentecost1962 = project(A.adaptPropers({
  request: {
    ...propersRequest,
    edition: { id: 'roman-1962' }, formulary: { id: 'pentecost' }
  },
  structure: read('src/web/data/structure/propers/roman-1962.json')
}));
process.stdout.write(JSON.stringify(out));
"""

DAYS = [
    {"id": "pentecost1962", "calendar": "roman-1962", "date": "2026-05-24"},
    {"id": "pentecostPre1955", "calendar": "roman-pre-1955", "date": "2026-05-24"},
    {"id": "pentecostX1962", "calendar": "roman-1962", "date": "2026-08-02"},
    {"id": "epiphanyFeria1962", "calendar": "roman-1962", "date": "2026-01-08"},
    {"id": "epiphany1962", "calendar": "roman-1962", "date": "2026-01-06"},
    {"id": "holyFamilyPre1955", "calendar": "roman-pre-1955", "date": "2026-01-11"},
    {"id": "pentecostPost", "calendar": "postconciliar", "date": "2026-05-24"},
    {"id": "pentecostPostVigil", "calendar": "postconciliar", "date": "2026-05-24",
     "form": "vigil"},
    # Explicit source choices keep this seating test independent of coequal
    # Easter readings; no option is supplied by source order.
    {"id": "easterPost", "calendar": "postconciliar", "date": "2026-04-05",
     "choices": {
         "proper-choice/postconciliar/easter-sunday/main/easter-day-second-reading": "colossians-3",
         "proper-choice/postconciliar/easter-sunday/main/second-reading": "colossians-3",
         "proper-choice/postconciliar/easter-sunday/main/easter-day-gospel": "john-20",
         "proper-choice/postconciliar/easter-sunday/main/gospel": "john-20",
     }},
    {"id": "adventPost", "calendar": "postconciliar", "date": "2026-11-29"},
    # Preface appointments from the printed directions and RGMR 482-498
    # (2026-10-19): a Lenten feria, a feast with a proper Preface, a saint in a
    # de Tempore span, an Advent feria borrowing its Sunday, the Vigil of the
    # Nativity on a weekday and on a Sunday, and pre-1955 days the Bonn witness
    # does and does not settle.
    {"id": "lentFeria1962", "calendar": "roman-1962", "date": "2026-03-04"},
    {"id": "annunciation1962", "calendar": "roman-1962", "date": "2026-03-25"},
    {"id": "petrusPaulus1962", "calendar": "roman-1962", "date": "2026-06-29"},
    {"id": "paschalSaint1962", "calendar": "roman-1962", "date": "2026-04-14"},
    {"id": "ascensionSaint1962", "calendar": "roman-1962", "date": "2026-05-15"},
    {"id": "adventFeria1962", "calendar": "roman-1962", "date": "2026-12-01"},
    {"id": "saturdayOurLady1962", "calendar": "roman-1962", "date": "2026-01-10"},
    {"id": "christmasVigil1962", "calendar": "roman-1962", "date": "2026-12-24"},
    {"id": "christmasVigilSunday1962", "calendar": "roman-1962", "date": "2028-12-24"},
    {"id": "allSaintsSunday1962", "calendar": "roman-1962", "date": "2026-11-01"},
    {"id": "transfigurationPre1955", "calendar": "roman-pre-1955", "date": "2026-08-06"},
    {"id": "transfiguration1962", "calendar": "roman-1962", "date": "2026-08-06"},
    {"id": "saintPre1955", "calendar": "roman-pre-1955", "date": "2026-01-15"},
    {"id": "lentFeriaPre1955", "calendar": "roman-pre-1955", "date": "2026-03-05"},
    # The proper Canon forms across their spans (C3, 2026-10-19): the vigil
    # and the octave of Pentecost and a day of the Easter octave.
    {"id": "pentecostVigil1962", "calendar": "roman-1962", "date": "2026-05-23"},
    # (The Ember days of the octave print more lessons than the frame seats,
    # so the Day withholds its Ordinary frame there; Monday and Tuesday do not.)
    {"id": "pentecostMonday1962", "calendar": "roman-1962", "date": "2026-05-25"},
    {"id": "pentecostTuesday1962", "calendar": "roman-1962", "date": "2026-05-26"},
    {"id": "easterWednesday1962", "calendar": "roman-1962", "date": "2026-04-08"},
    {"id": "borrowedChristmasFeria", "calendar": "roman-1962", "date": "2027-01-05"},
    {"id": "borrowedEasterFeria", "calendar": "roman-1962", "date": "2027-05-14"},
    {"id": "lentenSunday", "calendar": "roman-1962", "date": "2027-03-07"},
]


def run() -> dict:
    finished = subprocess.run(
        ["node", "-e", NODE], input=json.dumps({"days": DAYS}), cwd=ROOT,
        capture_output=True, text=True, check=False,
    )
    if finished.returncode:
        raise AssertionError(finished.stderr[-4000:])
    return json.loads(finished.stdout)


PREFACE_ROWS = (
    "praefatio/praefatio-communis", "praefatio/praefatio-communis-heading",
)


class OrdinaryAppointments(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report = run()

    def test_1962_pentecost_day_and_propers_have_the_same_ten_units(self) -> None:
        day = self.report["pentecost1962"]
        formulary = self.report["propersPentecost1962"]
        self.assertEqual(formulary["resolved"]["formulary"], "pentecost")
        # Date-independent Propers has no ritual seats; Day supplies them.
        self.assertEqual([row[0] for row in day["propers"]],
                         [row[0] for row in formulary["propers"]])
        self.assertEqual([row[0] for row in day["propers"]], [
            "Introit", "Collect", "Lesson", "Alleluia", "Sequence",
            "Gospel", "Offertory", "Secret", "Communion", "Postcommunion",
        ])

    def prefaces(self, key: str) -> list[str]:
        return [
            one for one in self.report[key]["ordinary"]
            if one.startswith("praefatio/praefatio")
        ]

    def test_1962_pentecost_seats_one_preface_and_no_common_canon_form(self) -> None:
        for key in ("pentecost1962", "pentecostPre1955"):
            day = self.report[key]
            # The Preface of the Holy Spirit carries the common opening as far
            # as the words that join its own part, in both books.
            opening = ["praefatio/praefatio-de-spiritu-sancto-initium"]
            self.assertEqual(
                self.prefaces(key),
                [
                    "praefatio/praefatio-de-spiritu-sancto-heading",
                    *opening,
                    "praefatio/praefatio-de-spiritu-sancto",
                ],
                key,
            )
            ordinary = day["ordinary"]
            # The Sanctus follows the proper Preface, never before it.
            self.assertLess(
                ordinary.index("praefatio/praefatio-de-spiritu-sancto"),
                ordinary.index("praefatio/sanctus-post-praefationem"), key,
            )
            self.assertNotIn("praefatio/sanctus", ordinary, key)
            # Proper Canon forms: typed absences in the appointed place, and
            # never the common Communicantes or Hanc igitur.
            self.assertIn("canon/communicantes-pentecoste", ordinary, key)
            self.assertIn("canon/hanc-igitur-pascha-pentecoste", ordinary, key)
            self.assertNotIn("canon/communicantes", ordinary, key)
            self.assertNotIn("canon/hanc-igitur", ordinary, key)
            self.assertLess(
                ordinary.index("canon/et-omnium-circumstantium"),
                ordinary.index("canon/communicantes-pentecoste"), key,
            )
            self.assertLess(
                ordinary.index("canon/communicantes-pentecoste"),
                ordinary.index("canon/quam-oblationem"), key,
            )
            self.assertEqual(day["unresolved"], [], key)

    def test_gloria_and_creed_follow_the_celebrated_office_and_octaves(self) -> None:
        for day, gloria, creed in (
            ("adventFeria1962", False, False), ("lentFeria1962", False, False),
            ("lentenSunday", False, True), ("saturdayOurLady1962", True, False),
            ("borrowedChristmasFeria", True, False), ("borrowedEasterFeria", True, False),
            ("easterWednesday1962", True, True), ("pentecostVigil1962", True, False),
            ("pentecostMonday1962", True, True), ("petrusPaulus1962", True, True),
            ("annunciation1962", True, True), ("pentecostX1962", True, True),
        ):
            with self.subTest(day=day):
                ordinary = self.report[day]["ordinary"]
                for item, present in (("praeparatio/gloria-in-excelsis-heading", gloria),
                                      ("praeparatio/gloria-in-excelsis", gloria),
                                      ("oblatio/credo-heading", creed), ("oblatio/rubrica-credo", creed),
                                      ("oblatio/credo-in-unum-deum", creed),
                                      ("oblatio/et-in-unum-dominum", creed),
                                      ("oblatio/et-in-spiritum-sanctum", creed)):
                    self.assertEqual(item in ordinary, present, item)

    def test_ordinary_green_sunday_keeps_the_common_canon_forms(self) -> None:
        ordinary = self.report["pentecostX1962"]["ordinary"]
        self.assertIn("canon/communicantes", ordinary)
        # 2026-10-19 (C3): the common form, cut at its junction, is followed
        # by the 1962 continuation that names Saint Joseph.
        self.assertEqual(
            ordinary.index("canon/communicantes") + 1,
            ordinary.index("canon/communicantes-continuatio"),
        )
        self.assertIn("canon/hanc-igitur", ordinary)
        self.assertNotIn("canon/communicantes-pentecoste", ordinary)
        # The Sunday formulary prints "Praefatio de Ssma Trinitate" (RGMR 494 b).
        self.assertEqual(self.prefaces("pentecostX1962"), [
            "praefatio/praefatio-de-ss-trinitate-heading",
            "praefatio/praefatio-de-ss-trinitate",
        ])
        self.assertNotIn("praefatio/praefatio-diei", ordinary)
        self.assertIn("praefatio/sanctus-post-praefationem", ordinary)

    def preface_of(self, key: str) -> str:
        found = [
            one for one in self.prefaces(key)
            if not one.endswith("-heading") and not one.endswith("-initium")
        ]
        self.assertEqual(len(found), 1, (key, found))
        return found[0].removeprefix("praefatio/")

    def test_1962_prefaces_follow_the_printed_direction_then_the_season(self) -> None:
        expected = {
            # the formulary's own printed direction
            "annunciation1962": "praefatio-de-beata-maria-virgine",
            "petrusPaulus1962": "praefatio-de-apostolis",
            "saturdayOurLady1962": "praefatio-de-beata-maria-virgine",
            # RGMR 489 b) and 490 b): de Tempore in a Mass printing none
            "paschalSaint1962": "praefatio-paschalis",
            "ascensionSaint1962": "praefatio-de-ascensione",
            # RGMR 482 and 498: a borrowed Advent feria and a feast with no
            # proper Preface take the common Preface; 494 b) reaches the Mass
            # of the Sunday, not a feast said on one
            "adventFeria1962": "praefatio-communis",
            "allSaintsSunday1962": "praefatio-communis",
            "transfiguration1962": "praefatio-communis",
            # the Vigil of the Nativity: common, Trinity on a Sunday (p. 16)
            "christmasVigil1962": "praefatio-communis",
            "christmasVigilSunday1962": "praefatio-de-ss-trinitate",
        }
        for key, preface in expected.items():
            with self.subTest(key=key):
                self.assertEqual(self.preface_of(key), preface)
                self.assertEqual(self.report[key]["unresolved"], [])

    def test_proper_canon_forms_hold_their_bodies_across_their_spans(self) -> None:
        """C3, 2026-10-19: the proper bodies, never the common forms."""
        structure = read_json('structure/ordinary/roman-1962.json', ROOT)
        by_key = {
            element["key"]: element
            for section in structure["sections"] for element in section["elements"]
        }
        for key, head in (
            ("pentecost1962", "canon/communicantes-pentecoste"),
            ("pentecostVigil1962", "canon/communicantes-pentecoste"),
            ("pentecostMonday1962", "canon/communicantes-pentecoste"),
            ("pentecostTuesday1962", "canon/communicantes-pentecoste"),
            ("easterWednesday1962", "canon/communicantes-pascha"),
        ):
            with self.subTest(key=key):
                ordinary = self.report[key]["ordinary"]
                self.assertNotIn("canon/communicantes", ordinary)
                self.assertNotIn("canon/hanc-igitur", ordinary)
                self.assertEqual(ordinary.index(head) + 1,
                                 ordinary.index("canon/communicantes-continuatio"))
                self.assertIn("canon/hanc-igitur-pascha-pentecoste", ordinary)
                self.assertEqual(self.report[key]["unresolved"], [])
        # Held text, not a typed absence, for the Pentecost head, the
        # continuation and the Hanc igitur; the rubric is an inline action.
        for key in ("canon/communicantes-pentecoste", "canon/communicantes-continuatio",
                    "canon/hanc-igitur-pascha-pentecoste"):
            latin = [row for row in by_key[key]["translations"] if row["lang"] == "la"]
            self.assertEqual(len(latin), 1, key)
            self.assertIsNone(by_key[key]["absent"]["latin"], key)
            self.assertEqual(latin[0]["coverage_relationship"], "exact-target", key)
        hanc = by_key["canon/hanc-igitur-pascha-pentecoste"]
        self.assertIsNone(hanc["absent"]["english"])
        self.assertEqual(
            [row["source_id"] for row in hanc["translations"] if row["lang"] == "en"],
            ["edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945"],
        )
        for key in ("canon/communicantes-continuatio", "canon/hanc-igitur-pascha-pentecoste"):
            turns = next(row for row in by_key[key]["translations"] if row["lang"] == "la")["turns"]
            self.assertEqual([turn["action"] for turn in turns], [None, True, None], key)
        # The held 1925 Pentecost head is distinct from the common form;
        # the continuation has a separately identified English study rendering.
        head = by_key["canon/communicantes-pentecoste"]
        self.assertIsNone(head["absent"]["english"])
        english_head = [row for row in head["translations"] if row["lang"] == "en"]
        self.assertEqual(len(english_head), 1)
        self.assertEqual(english_head[0]["source_id"],
                         "edition.gaspar-lefebvre.daily-missal-with-vespers.saint-andre-lohmann-1925")
        self.assertTrue(english_head[0]["text"].startswith(
            "Communicating, and keeping the most holy day of Pentecost,"))
        continuation = by_key["canon/communicantes-continuatio"]
        self.assertIsNone(continuation["absent"]["english"])
        self.assertEqual([row["source_id"] for row in continuation["translations"] if row["lang"] == "en"],
                         ["edition.triptych.english-completion-20261029-ordinary-joseph.study-english-20261029"])

    def test_1962_holy_spirit_preface_is_whole_with_its_conditional_words(self) -> None:
        """C3, 2026-10-19: the opening up to the junction, then the clause."""
        structure = read_json('structure/ordinary/roman-1962.json', ROOT)
        by_key = {
            element["key"]: element
            for section in structure["sections"] for element in section["elements"]
        }
        opening = by_key["praefatio/praefatio-de-spiritu-sancto-initium"]
        common = by_key["praefatio/praefatio-communis"]
        clause = by_key["praefatio/praefatio-de-spiritu-sancto"]
        self.assertEqual(opening["occurrence_of"], "praefatio/praefatio-communis")
        for lang in ("en", "la"):
            cut = next(row for row in opening["translations"] if row["lang"] == lang)
            whole = next(row for row in common["translations"] if row["lang"] == lang)
            # The opening stops where the proper part begins: "through Christ".
            # The Latin is an exact prefix of the common Preface; the English
            # keeps the words of the book that gives this Preface.
            joined = {"la": "per Christum Dominum nostrum", "en": "Through Christ our Lord"}[lang]
            self.assertNotIn("*", cut["text"], lang)
            self.assertTrue(cut["text"].endswith({"la": "æterne Deus:", "en": "eternal God:"}[lang]), lang)
            if lang == "la":
                self.assertTrue(whole["text"].startswith(cut["text"]), lang)
                self.assertTrue(whole["text"][len(cut["text"]):].lstrip().startswith(joined), lang)
            held = next(row for row in clause["translations"] if row["lang"] == lang)
            self.assertTrue(held["text"].startswith(joined), lang)
            spans = held["conditional_spans"]
            self.assertEqual(len(spans), 1, lang)
            self.assertEqual(spans[0]["said"], {"anchor": "pentecost", "from": -1, "to": 6})
            self.assertEqual(held["text"].count(spans[0]["text"]), 1)
        for element in (opening, clause):
            latin = next(row for row in element["translations"] if row["lang"] == "la")
            self.assertEqual((latin["collation"], latin["target_wording"]),
                             ("collated", "word-exact"), element["key"])

    def test_the_short_phrase_basis_reaches_the_joseph_clause_only(self) -> None:
        """C3, 2026-10-19: one clause beyond the public-domain words, no more."""
        import csv
        import re
        import tomllib
        import unicodedata

        rights = tomllib.loads((ROOT / "src/sources/inventories/"
                                "missale-romanum-1962-facsimile-rights-v1.toml").read_text())
        clause = rights["the_joseph_clause"]
        self.assertEqual(clause["basis"], "37 CFR 202.1(a)")
        self.assertIn("THAT CLAUSE AND NOTHING ELSE", clause["reach"])
        self.assertNotIn("NOT ADJUDICATED", rights["the_1920_substitution"]["where_it_cannot"]["items"])

        same = {"eumdem": "eundem", "thadaei": "thaddaei", "inprimis": "in primis"}

        def words(text: str) -> list[str]:
            text = unicodedata.normalize("NFD", text)
            text = "".join(c for c in text if unicodedata.category(c) != "Mn")
            text = text.replace("æ", "ae").replace("œ", "oe").lower().replace("j", "i")
            return " ".join(same.get(w, w) for w in re.findall(r"[a-z]+", text)).split()

        def rows(path: str, column: str) -> dict[str, list[str]]:
            held: dict[str, list[str]] = {}
            with (ROOT / path).open(encoding="utf-8") as handle:
                for row in csv.DictReader(handle, delimiter="\t"):
                    held.setdefault(row["element_key"], []).append(row[column])
            return held

        projection = rows(
            "src/sources/works/triptych/roman-1962-ordinary-editorial-projection/editions/"
            "2026-10-19-editorial-projection/artifacts/canon-proper-forms-651e3482/"
            "canon-proper-forms-651e3482.tsv", "latin")
        canon_1861 = rows(
            "src/sources/works/eugene-cummiskey/roman-missal-english-laity/editions/"
            "philadelphia-1861/artifacts/canon-missae-la/canon-missae-la.tsv", "latin")
        clause_words = words(clause["clause"])
        common = words(canon_1861["communicantes"][0])
        head_end = common.index("christi") + 1
        public = common[head_end:]
        projected = words(" ".join(projection["communicantes-continuatio"]))
        # The 1962 continuation is the public-domain continuation with the
        # clause after its own opening 'sed et', joined by 'et', and the inline
        # rubric before the conclusion; nothing else differs.
        self.assertEqual(public[:2], clause_words[:2])
        rubric = projected.index("iungit")
        self.assertEqual(
            projected[:rubric] + projected[rubric + 2:],
            public[:2] + clause_words[2:] + ["et"] + public[2:],
        )
        # No other projected text carries the clause's words.
        for key, texts in projection.items():
            if key != "communicantes-continuatio":
                self.assertNotIn("ioseph", words(" ".join(texts)), key)
        # In the served frame only the continuation carries them, and only its
        # provenance cites the basis.
        structure = read_json('structure/ordinary/roman-1962.json', ROOT)
        carriers, citers = set(), set()
        for section in structure["sections"]:
            for element in section["elements"]:
                for row in element["translations"] or []:
                    if "ioseph" in words(row["text"]):
                        carriers.add((element["key"], row["lang"]))
                    if "the_joseph_clause" in (row.get("note") or ""):
                        citers.add((element["key"], row["lang"]))
        self.assertEqual(carriers, {(key, lang) for key in
                         ("canon/communicantes-continuatio", "praefatio/praefatio-sancto-ioseph",
                          "preces-post-missam/deus-refugium")
                         for lang in ("la", "en")})
        self.assertEqual(citers, {("canon/communicantes-continuatio", "la")})
        # Maundy Thursday prints its own Communicantes. Its ledger and artifact
        # trace the Joseph clause to this same approved continuation.
        maundy_inventory = "src/sources/inventories/roman-1962-proper-latin-provenance-v1.toml"
        maundy_manifest = (
            "src/sources/works/triptych/roman-1962-latin-proper-editorial-projection/editions/"
            "2026-11-24-maundy-evening/artifacts/maundy-evening-a33042a7/artifact.toml"
        )
        maundy = tomllib.loads((ROOT / maundy_manifest).read_text())
        ledger = tomllib.loads((ROOT / maundy_inventory).read_text())
        referenced = [row for row in ledger["entries"]
                      if "the_joseph_clause" in row.get("publication_evidence", "")]
        self.assertEqual([(row["mass"], row["proper"], row["occurrence"]) for row in referenced],
                         [("mass-of-the-lords-supper", "Communicantes", 1)])
        self.assertIn(maundy["id"], referenced[0]["publication_source_ids"])
        continuation = ("artifact.triptych.roman-1962-ordinary-editorial-projection."
                        "editorial-projection-2026-10-19.canon-proper-forms-651e3482")
        self.assertIn(continuation, maundy["projected_from"])
        self.assertIn(continuation, referenced[0]["publication_source_ids"])
        with (ROOT / maundy["path"]).open(encoding="utf-8") as handle:
            latin = {key: words(body) for key, body in csv.reader(handle, delimiter="\t")}
        self.assertEqual([key for key, body in latin.items() if "ioseph" in body], ["communicantes"])
        self.assertIn(" ".join(clause_words), " ".join(latin["communicantes"]))
        # The later English studies explicitly qualify their own treatment of
        # the name. Keep all references to this narrow legal basis accounted for.
        cited = sorted(
            str(path.relative_to(ROOT)) for path in (ROOT / "src/sources").rglob("*")
            if path.is_file() and path.suffix in {".toml", ".tsv", ".yaml"}
            and "the_joseph_clause" in path.read_text(encoding="utf-8", errors="replace")
        )
        # Since 2026-12-23 (37686d9844) the history of the acts quotes the whole
        # Communicantes of the decree: the 1861 words and the clause, no more.
        acts_inventory = "src/sources/inventories/latin-missal-acts-v1.toml"
        acts = tomllib.loads((ROOT / acts_inventory).read_text())
        quoting = [row for row in acts["departures"] if "the_joseph_clause" in row.get("basis", "")]
        self.assertEqual([(row["act"], row["unit"]) for row in quoting],
                         [("sancti-ioseph-canoni-1962", "ordo.canon.communicantes")])
        quoted = words(quoting[0]["text"])
        self.assertEqual(quoted, common[:head_end] + public[:2] + clause_words[2:] + ["et"] + public[2:])
        self.assertEqual(cited, [
            acts_inventory,
            "src/sources/inventories/missale-romanum-1962-facsimile-rights-v1.toml",
            "src/sources/inventories/roman-1962-ordo-missae-v1.toml",
            maundy_inventory,
            "src/sources/works/triptych/english-completion-20261029-ordinary-joseph/editions/"
            "2026-10-29-study-english/artifacts/continuation-study-en-b83d0df3/artifact.toml",
            "src/sources/works/triptych/postconciliar-canon-proper-forms-20261224/editions/"
            "2026-12-24-communicantes-la/artifacts/communicantes-la-305c4a52/artifact.toml",
            "src/sources/works/triptych/postconciliar-common-communicantes-study-english-20261030/editions/"
            "2026-10-30-study-english/artifacts/common-full-names-conclusion-omitted-study-en/artifact.toml",
            "src/sources/works/triptych/postconciliar-common-communicantes-study-english-20261030/work.toml",
            maundy_manifest,
            "src/sources/works/triptych/roman-1962-ordinary-editorial-projection/editions/"
            "2026-10-19-editorial-projection/artifacts/canon-proper-forms-651e3482/"
            "artifact.toml",
            "src/sources/works/triptych/roman-1962-ordinary-editorial-projection/editions/"
            "2026-10-19-editorial-projection/artifacts/canon-proper-forms-651e3482/"
            "canon-proper-forms-651e3482.tsv",
            "src/sources/works/triptych/roman-1962-ordinary-editorial-projection/editions/"
            "2026-10-19-editorial-projection/edition.toml",
        ])

    def test_pre_1955_takes_only_the_bonn_witness_direction(self) -> None:
        # The Bonn witness prints the Nativity Preface for the Transfiguration,
        # where 1962 says the common Preface: an inherited formulary does not
        # carry the 1962 book's direction into this recension.
        self.assertEqual(self.preface_of("transfigurationPre1955"), "praefatio-de-nativitate")
        # The Lenten ferial prayer has its own source row. Since 2026-11-12 the
        # 1962 Ordinary seats it through its finite source-declared proper
        # rite (roman-1962-ordo-missae-v1.toml proper_rites, RGMR 506; Ritus
        # servandus XI.2-3), with the Oremus/Humiliate cue element after the
        # last Postcommunion's greeting and before the final one.
        day = self.report["lentFeria1962"]
        self.assertEqual(day["sourceAppointments"]["preface"]["option"], "quadragesima")
        self.assertIsNone(day["frame"])
        ordinary = day["ordinary"]
        cue = ordinary.index("conclusio/oratio-super-populum-cues")
        self.assertEqual(ordinary[cue - 1:cue + 2], [
            "conclusio/dominus-vobiscum-ante-postcommunionem",
            "conclusio/oratio-super-populum-cues",
            "conclusio/dominus-vobiscum-ite-missa-est",
        ])
        self.assertEqual(day["propers"][-2:], [
            ["Postcommunion", "postcommunio"], ["Oratio super populum", "oratio-super-populum"]])
        self.assertNotIn("conclusio/oratio-super-populum-cues", self.report["adventFeria1962"]["ordinary"])
        # The pre-1955 Ordinary seats it by its own rubrics since 2026-12-24.
        day = self.report["lentFeriaPre1955"]
        self.assertEqual(day["sourceAppointments"]["preface"]["option"], "quadragesima")
        self.assertIsNone(day["frame"])
        cue = day["ordinary"].index("conclusio/oratio-super-populum-cues")
        self.assertEqual(day["ordinary"][cue + 1], "conclusio/dominus-vobiscum-ite-missa-est")
        self.assertEqual(day["propers"][-1], ["Oratio super populum", "oratio-super-populum"])
        # A saint's day the Bonn formulary gives no direction for. Its general
        # rubrics find no Preface in the day it commemorates, in an octave or
        # in the season, so the common one is said, and no Creed.
        self.assertEqual(self.prefaces("saintPre1955"), [
            "praefatio/praefatio-communis-heading", "praefatio/praefatio-communis"])
        self.assertNotIn("oblatio/credo-in-unum-deum", self.report["saintPre1955"]["ordinary"])

    def test_feast_only_canon_forms_do_not_follow_a_borrowed_formulary(self) -> None:
        feast = self.report["epiphany1962"]
        feria = self.report["epiphanyFeria1962"]
        self.assertEqual(feast["resolved"]["formulary"], "epiphania-domini")
        self.assertEqual(feria["resolved"]["formulary"], "epiphania-domini")
        self.assertIn("canon/communicantes-epiphania", feast["ordinary"])
        self.assertIn("canon/communicantes", feria["ordinary"])
        self.assertNotIn("canon/communicantes-epiphania", feria["ordinary"])
        # The pre-1955 witness says the Epiphany form through its octave.
        self.assertIn(
            "canon/communicantes-epiphania", self.report["holyFamilyPre1955"]["ordinary"]
        )

    def test_1962_frame_excludes_second_postcommunion_regime_and_et_famulos(self) -> None:
        ordinary = self.report["pentecost1962"]["ordinary"]
        for key in (
            "conclusio/rubrica-postcommunio-secunda", "conclusio/postcommunio-mundet",
            "conclusio/rubrica-postcommunio-paschalis", "conclusio/rubrica-oratio-addita",
            "conclusio/oratio-et-famulos-heading", "conclusio/et-famulos",
        ):
            self.assertNotIn(key, ordinary)
        self.assertIn(["Postcommunion", "postcommunio"], self.report["pentecost1962"]["propers"])

    def test_pre_1955_masses_are_without_what_the_lay_book_adds(self) -> None:
        for day in ("pentecostPre1955", "saintPre1955", "holyFamilyPre1955"):
            ordinary = self.report[day]["ordinary"]
            self.assertIn("conclusio/dominus-vobiscum-ite-missa-est", ordinary)
            for key in ("rubrica-oratio-addita", "oratio-et-famulos-heading", "et-famulos"):
                self.assertNotIn("conclusio/" + key, ordinary, day)

    def test_pre_1955_seasonal_orations_are_not_said_on_pentecost(self) -> None:
        ordinary = self.report["pentecostPre1955"]["ordinary"]
        for key in (
            "oblatio/rubrica-post-collectam",
            "oblatio/a-cunctis", "oblatio/secreta-ii", "conclusio/postcommunio-mundet",
            "oblatio/rubrica-secreta", "conclusio/rubrica-postcommunio-secunda",
            "oblatio/rubrica-collecta-concede", "oblatio/rubrica-secreta-concede",
            "conclusio/rubrica-postcommunio-paschalis",
        ):
            self.assertNotIn(key, ordinary)
        propers = self.report["pentecostPre1955"]["propers"]
        self.assertIn(["Secret", "secreta"], propers)
        self.assertIn(["Postcommunion", "postcommunio"], propers)

    def test_postconciliar_sequence_is_seated_and_frame_is_full(self) -> None:
        for key in ("pentecostPost", "easterPost"):
            day = self.report[key]
            self.assertIn(["Sequence", "sequentia"], day["propers"], key)
            ordinary = day["ordinary"]
            self.assertIn("liturgia-verbi/acclamatio-ante-evangelium", ordinary, key)
            labels = [one[0] for one in day["propers"]]
            self.assertLess(labels.index("Second Reading"), labels.index("Sequence"), key)
            self.assertLess(labels.index("Sequence"), labels.index("Gospel Acclamation"), key)

    def test_postconciliar_pentecost_appoints_its_preface_and_dismissal(self) -> None:
        ordinary = self.report["pentecostPost"]["ordinary"]
        self.assertIn("prex-eucharistica/praefatio-appointed", ordinary)
        self.assertNotIn("prex-eucharistica/praefatio", ordinary)
        self.assertIn("ritus-conclusionis/dimissio-appointed", ordinary)
        self.assertNotIn("ritus-conclusionis/dimissio", ordinary)
        advent = self.report["adventPost"]["ordinary"]
        self.assertIn("prex-eucharistica/praefatio", advent)
        self.assertIn("ritus-conclusionis/dimissio", advent)
        self.assertNotIn("prex-eucharistica/praefatio-appointed", advent)

    def test_pentecost_day_takes_the_day_form_and_vigil_stays_explicit(self) -> None:
        day = self.report["pentecostPost"]
        self.assertEqual(day["resolved"]["form"], "day")
        self.assertNotIn("proper-form:postconciliar/pentecost", day["choices"])
        vigil = self.report["pentecostPostVigil"]
        self.assertEqual(vigil["resolved"]["form"], "vigil")
        # The date-independent Propers entrance still offers both forms.
        self.assertIn(
            "proper-form:postconciliar/pentecost", self.report["propersPentecost"]["choices"]
        )

    def test_cli_selects_the_day_form_and_seats_the_same_appointments(self) -> None:
        finished = subprocess.run(
            ["python3", "tools/mass-today", "--date", "2026-05-24", "--calendar",
             "postconciliar", "--expanded", "--plain"],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(finished.returncode, 0, finished.stderr[-2000:])
        self.assertIn("The Preface of the Mystery of Pentecost", finished.stdout)
        self.assertIn("The paschal Dismissal, with a double Alleluia", finished.stdout)
        self.assertNotIn("choose one with --form", finished.stdout)
        finished = subprocess.run(
            ["python3", "tools/mass-today", "--date", "2026-05-24", "--calendar",
             "roman-1962", "--expanded", "--plain"],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(finished.returncode, 0, finished.stderr[-2000:])
        self.assertIn("Communicantes -- the proper form of Pentecost", finished.stdout)
        self.assertNotIn("Communicantes, et memoriam venerantes", finished.stdout)
        self.assertNotIn("The PREFACE on Festivals", finished.stdout)


    def test_cli_seats_the_same_preface_as_the_browser(self) -> None:
        finished = subprocess.run(
            ["python3", "tools/mass-today", "--date", "2026-08-02", "--calendar",
             "roman-1962", "--expanded", "--plain"],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(finished.returncode, 0, finished.stderr[-2000:])
        # 2026-11-14: the 1962 Missal's own Preface heading (study English of
        # the qualified Latin) replaces the 1861 lay missal's.
        self.assertIn("THE PREFACE OF THE MOST HOLY TRINITY", finished.stdout)
        self.assertNotIn("appointment not established", finished.stdout)
        finished = subprocess.run(
            ["python3", "tools/mass-today", "--date", "2026-01-15", "--calendar",
             "roman-pre-1955", "--expanded", "--plain"],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        # The commemorated abbot's Common carries the older book's own seasonal
        # rule, so the day is read whole. A rule that is only the later book's
        # still stops: test_proper_appointment_foreign_applicability owns that.
        self.assertEqual(finished.returncode, 0, finished.stderr[-2000:])
        self.assertNotIn("unsupported foreign-source Proper applicability", finished.stderr)
        # After the octave of the Epiphany the common Preface is said.
        self.assertIn("The PREFACE on Festivals and other Days that have none proper", finished.stdout)
        self.assertNotIn("appointment not established", finished.stdout)


if __name__ == "__main__":
    unittest.main()
