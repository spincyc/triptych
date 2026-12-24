"""An Order of Mass without a calendar: its data, its texts and its two pages."""

from __future__ import annotations

import csv
import gzip
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LITURGY = ROOT / "src/web/browser/liturgy"
INVENTORIES = ROOT / "src/sources/inventories"
WORKS = ROOT / "src/sources/works"
NODE = shutil.which("node")
sys.path.insert(0, str(ROOT / "scripts"))

import _missal_designators  # noqa: E402

DATED = {"postconciliar", "roman-1962", "roman-pre-1955"}
# The dated books whose whole Order can also be read with no date.
UNDATED = {"roman-1962", "roman-pre-1955"}
ORDER_1712 = WORKS / "archdiocese-of-milan/missale-ambrosianum/editions/milan-de-sirturis-1712/artifacts"


def load_tool():
    loader = SourceFileLoader("_mass_ordinary_order_of_mass", str(ROOT / "tools/mass-ordinary"))
    spec = spec_from_loader(loader.name, loader)
    module = module_from_spec(spec)
    sys.modules[spec.name] = module
    loader.exec_module(module)
    return module


def rows_of(folder: Path, name: str) -> list[dict]:
    """The one tracked payload of a reader-rows artifact, held to its record."""
    (path,) = folder.glob(f"{name}-*/{name}.tsv")
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))


def inventory(key: str) -> dict:
    return tomllib.loads((INVENTORIES / f"{key}-ordo-missae-v1.toml").read_text(encoding="utf-8"))


def ordinary_only_rows() -> list[dict]:
    return [row for row in _missal_designators.rows(ROOT)
            if row.get("capability") == _missal_designators.ORDINARY_ONLY]


class DeclaredLimitsTests(unittest.TestCase):
    """An edition without a calendar says what it leaves out, or is not built."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.tool = load_tool()

    def test_each_edition_states_its_extent_and_the_parts_that_change(self) -> None:
        self.assertTrue(ordinary_only_rows())
        for row in ordinary_only_rows():
            with self.subTest(key=row["key"]):
                table = self.tool.ordinary_only_table(inventory(row["key"]), row["key"])
                self.assertEqual((table["capability"], table["rite"]), ("ordinary-only", row["rite"]))
                self.assertIn("changes-by-day", {one["kind"] for one in table["not_included"]})

    def test_a_missing_limit_or_a_seat_for_a_proper_is_refused(self) -> None:
        good = inventory("roman-1604")
        by_day = [row for row in good["not_included"] if row["kind"] != "changes-by-day"]
        for change, words in (
            ({"extent": ""}, "short extent label"),
            ({"not_included": []}, "must state what is not_included"),
            ({"not_included": by_day or [{"kind": "not-prepared", "label": "x"}]}, "which parts change by day"),
            ({"not_included": [{"kind": "later", "label": "x"}]}, "needs a label and one kind"),
            *(({field: []}, "has no Propers to seat") for field in self.tool.CALENDAR_ONLY_FIELDS),
        ):
            with self.subTest(change=change), self.assertRaisesRegex(self.tool.SourceError, words):
                self.tool.ordinary_only_table(good | change, "demo")

    def test_a_calendar_edition_may_not_borrow_these_fields(self) -> None:
        for calendar in sorted(DATED):
            self.assertEqual(self.tool.ordinary_only_table({"calendar": calendar}, "demo"), {})
            with self.assertRaisesRegex(self.tool.SourceError, "only to an ordinary-only edition"):
                self.tool.ordinary_only_table({"calendar": calendar, "extent": "x"}, "demo")


class GeneratedDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        held = cls.enterClassContext(tempfile.TemporaryDirectory())
        subprocess.run([sys.executable, str(ROOT / "tools/mass-ordinary"), "structure", "--out", held],
                       cwd=ROOT, check=True, capture_output=True, text=True)
        cls.data = Path(held) / "structure/ordinary"
        for packed in sorted(cls.data.glob("*.json.gz")):  # unpacked for the scripts that open it themselves
            packed.with_suffix("").write_bytes(gzip.decompress(packed.read_bytes()))
        cls.editions = json.loads((cls.data / "editions.json").read_text(encoding="utf-8"))
        cls.listed = {row["id"]: row for rite in cls.editions["rites"] for row in rite["editions"]}

    def test_the_dated_index_lists_only_editions_with_a_calendar(self) -> None:
        index = json.loads((self.data / "index.json").read_text(encoding="utf-8"))
        self.assertEqual({row["calendar"] for row in index["calendars"]}, DATED)
        for calendar in DATED:
            file = json.loads((self.data / f"{calendar}.json").read_text(encoding="utf-8"))
            self.assertFalse({"capability", "rite", "extent", "not_included"} & set(file))

    def test_the_list_names_every_registry_book_once_and_in_its_own_rite(self) -> None:
        registry = _missal_designators.rows(ROOT)
        self.assertEqual(len(self.listed), len(registry))
        for row in registry:
            shown = self.listed[_missal_designators.reader_key(row) or row["key"]]
            self.assertEqual((shown["edition"], shown["rite"]), (row["designator"], row["rite"]))
            self.assertNotEqual("capability" in shown, "not_offered" in shown)
            if row["rite"] != "roman":
                self.assertFalse(shown["edition_short"][0].isdigit(), shown["edition_short"])

    def test_an_ordinary_only_edition_ships_its_words_and_no_seats(self) -> None:
        for row in ordinary_only_rows():
            with self.subTest(key=row["key"]):
                shown = self.listed[row["key"]]
                file = json.loads((self.data / f"{row['key']}.json").read_text(encoding="utf-8"))
                self.assertEqual(shown["file"], f"structure/ordinary/{row['key']}.json.gz")
                self.assertEqual(shown["languages"], ["la"])
                self.assertEqual((file["capability"], file["slots"]), ("ordinary-only", []))
                for section in file["sections"]:
                    for element in section["elements"]:
                        self.assertTrue(any(one["lang"] == "la" and one["text"]
                                            for one in element["translations"]), element["key"])
                        self.assertTrue(element["absent"]["english"], element["key"])


    def test_a_dated_book_names_a_file_only_when_it_can_be_read_without_a_date(self) -> None:
        for calendar in DATED:
            with self.subTest(calendar=calendar):
                file = json.loads((self.data / f"{calendar}.json").read_text(encoding="utf-8"))
                shown = self.listed[calendar]
                self.assertEqual("undated" in file, calendar in UNDATED)
                self.assertEqual(shown.get("file"), f"structure/ordinary/{calendar}.json.gz" if calendar in UNDATED else None)

    def undated(self, tool, calendar: str, **change: object) -> dict:
        """The compiled table, or the refusal, for one inventory's table with a change."""
        file = json.loads((self.data / f"{calendar}.json").read_text(encoding="utf-8"))
        source = inventory(calendar)
        source["undated"] = source["undated"] | change
        return tool.undated_table(source, file["sections"], file["slots"],
                                  {one["variable"]: one for one in file["appointments"]}, "demo")

    def test_the_undated_table_leaves_nothing_unsaid(self) -> None:
        tool = load_tool()
        self.assertEqual(tool.undated_table({}, [], [], {}, "demo"), {})
        table = inventory("roman-1962")["undated"]
        rules, places, choices = table["rules"], table["places"], table["choices"]
        recorded = next(one for one in rules if "elements" in one and "basis" not in one)
        inferred = next(one for one in rules if "basis" in one)
        note = next(one for one in rules if "praefatio/sanctus-post-praefationem" in one.get("elements", ()))
        preface = choices["preface"]
        without = lambda rule: [one for one in rules if one is not rule]  # noqa: E731
        for change, words in (
            ({"rules": [one for one in rules if one.get("predicate") != "1962-requiem"]}, "without a statement"),
            ({"rules": [*rules, {"predicate": "no-such-day", "text": "x"}]}, "of no part"),
            ({"rules": [*rules, recorded]}, "unknown or repeated"),
            ({"rules": [*without(recorded), recorded | {"basis": "x"}]}, "needs a basis exactly when"),
            ({"rules": [*without(inferred), {k: v for k, v in inferred.items() if k != "basis"}]},
             "needs a basis exactly when"),
            ({"rules": [*without(recorded), recorded | {"text": " "}]}, "needs its words"),
            ({"rules": [*without(note), {"elements": [*note["elements"], "praefatio/sanctus"], "text": "x"}]},
             "statements overlap"),
            ({"places": places[1:]}, "every slot once"),
            ({"places": [{"slot": places[0]["slot"]}, *places[1:]]}, "needs a slot with a label"),
            ({"choices": {k: v for k, v in choices.items() if k != "preface"}}, "every appointment variable"),
            ({"choices": choices | {"preface": preface | {"when": {"communis": "x"}}}}, "when each option stands"),
            ({"choices": choices | {"preface": preface | {"mass_by_name": {"text": "x"}}}}, "a Mass opened by its name"),
            ({"later": 1}, "missing or unknown fields"),
        ):
            with self.subTest(words=words, change=str(change)[:60]), \
                    self.assertRaisesRegex(tool.SourceError, words):
                self.undated(tool, "roman-1962", **change)

    def test_a_mass_opened_by_name_has_words_and_texts_for_what_its_day_decides(self) -> None:
        for calendar in sorted(UNDATED):
            table = json.loads((self.data / f"{calendar}.json").read_text(encoding="utf-8"))["undated"]
            stands = {row["element"]: row for row in table["stand_ins"]}
            with self.subTest(calendar=calendar):
                self.assertLessEqual(set(stands), set(table["not_shown"]))
                preface = next(row for row in stands.values() if "praefatio/praefatio-communis" in row["common_elements"])
                self.assertIn("praefatio/praefatio-de-ss-trinitate", preface["other_elements"])
                for row in stands.values():
                    self.assertTrue(row["text"] and row["others"] and row["common_elements"])
                    self.assertFalse(set(row["common_elements"]) & set(row["other_elements"]))

    @unittest.skipUnless(NODE, "node is not installed")
    def test_every_part_a_date_decides_carries_its_statement(self) -> None:
        for calendar in sorted(UNDATED):
            with self.subTest(calendar=calendar):
                ran = subprocess.run([NODE, "-e", """
const page = require(process.argv[1] + '/order-of-mass.js'), seating = require(process.argv[1] + '/ordinary-seating.js');
const file = require(process.argv[2]);
const flat = (tree, over) => tree.flatMap((one) => one.group ? flat(one.items, over.concat(one.group.text))
  : [{key: (one.element || one.section || one.proper).key || one.proper.slot, kind: one.kind, over}]);
const all = flat(page.eventsOf(file, seating, () => false), []);
const bare = flat(page.eventsOf(file, seating, (element) => element.kind !== 'prayer'), []);
process.stdout.write(JSON.stringify({all, bare,
  settled: seating.resolveElements(file, {}, {}).shown.map((one) => one.element.key)}));""",
                                      str(LITURGY), str(self.data / f"{calendar}.json")],
                                     capture_output=True, text=True, check=False)
                self.assertEqual(ran.returncode, 0, ran.stderr)
                shown = json.loads(ran.stdout)
                file = json.loads((self.data / f"{calendar}.json").read_text(encoding="utf-8"))
                table = file["undated"]
                # Each part once and in the book's order; only the stand-ins are left out.
                keys = [one["key"] for one in shown["all"] if one["kind"] == "ordinary_element"]
                order = [element["key"] for section in file["sections"] for element in section["elements"]]
                self.assertEqual(keys, [key for key in order if key not in table["not_shown"]])
                self.assertTrue(all("diei" in key for key in table["not_shown"]))
                over = {one["key"]: one["over"] for one in shown["all"]}
                # The close of the Canon's list of saints follows every form of it.
                self.assertEqual([key for key in keys if key not in shown["settled"] and not over[key]],
                                 ["canon/communicantes-continuatio"] if calendar == "roman-1962" else [])
                for group in table["groups"]:
                    self.assertTrue(all(group["text"] in over[key] for key in group["elements"]), group["text"])
                # A part left out moves no place for a text of the day.
                kept = {one["key"] for one in shown["bare"]}
                self.assertEqual([one["key"] for one in shown["bare"]],
                                 [one["key"] for one in shown["all"] if one["key"] in kept])
                self.assertEqual([one["key"] for one in shown["bare"] if one["kind"] == "proper"],
                                 [one["slot"] for one in table["places"]])


class CanonTests(unittest.TestCase):
    """The reader rows are a held, reviewed transcription, cut at its own lines."""

    # Edition: (its record, printed crosses, red headings, red rubric lines)
    CANONS = {
        "roman-1570": ("roman-1570-canon-missae", 25, 3, 34),
        "roman-1604": ("roman-1604-canon-missae", 25, 3, 37),
        "roman-1634": ("roman-1635-canon-missae", 25, 3, 37),
        "praedicatorum-1553": ("dominican-1553-canon", 26, 0, 0),
        "praedicatorum-1604": ("dominican-1604-canon", 26, 0, 0),
    }

    @classmethod
    def setUpClass(cls) -> None:
        cls.held = {}
        for key in cls.CANONS:
            witness = inventory(key)["witnesses"][0]
            house, work, edition = witness["id"].split(".")[1:]
            folder = WORKS / house / work / "editions" / edition
            (name,) = (one.rsplit(".", 1)[1] for one in witness["artifacts"])
            record = tomllib.loads((folder / "artifacts" / name / "artifact.toml").read_text(encoding="utf-8"))
            parent = record["derived_from"].rsplit(".", 1)[1]
            cls.held[key] = {
                "folder": folder, "rows": rows_of(folder / "artifacts", "canon-reader-rows"), "record": record,
                "parent": tomllib.loads((folder / "artifacts" / parent / "artifact.toml").read_text(encoding="utf-8")),
            }

    def record(self, key: str, kind: str = "") -> dict:
        name = self.CANONS[key][0]
        path = f"support/{name}-{kind}.json" if kind else f"{name}.json"
        return json.loads((INVENTORIES / "eucharistic-books" / path).read_text(encoding="utf-8"))

    def test_every_canon_offered_is_held_to_these_rules(self) -> None:
        canons = {row["key"] for row in ordinary_only_rows()
                  if inventory(row["key"])["extent"].startswith("Canon only")}
        self.assertEqual(canons, set(self.CANONS))

    def test_the_rows_rejoin_to_the_transcription(self) -> None:
        for key, held in self.held.items():
            with self.subTest(key=key):
                data = (ROOT / held["record"]["path"]).read_bytes()
                self.assertEqual(hashlib.sha256(data).hexdigest(), held["record"]["sha256"])
                source = (ROOT / held["parent"]["path"]).read_bytes()
                self.assertEqual(hashlib.sha256(source).hexdigest(), held["parent"]["sha256"])
                joined: dict[int, list[str]] = {}
                for row in held["rows"]:
                    joined.setdefault(int(row["line"]), []).append(row["latin"])
                self.assertEqual(list(joined), list(range(1, len(joined) + 1)))
                self.assertEqual("".join(" ".join(parts) + "\n" for parts in joined.values()), source.decode("utf-8"))

    def test_the_transcription_is_public_domain_and_its_review_is_complete(self) -> None:
        for key, held in self.held.items():
            with self.subTest(key=key):
                self.assertEqual(held["parent"]["rights_status"], "public-domain")
                review = self.record(key, "review")
                book = (INVENTORIES / "eucharistic-books" / f"{self.CANONS[key][0]}.json").read_bytes()
                self.assertEqual(review["binding_sha256"], hashlib.sha256(book).hexdigest())
                self.assertEqual((review["status"], review["independent"], review["complete_extent_verified"]),
                                 ("verified", True, True))
                self.assertFalse(review.get("unresolved"))
                passages = [tomllib.loads(path.read_text(encoding="utf-8"))
                            for path in (held["folder"] / "passages").glob("*.toml")]
                read = {one["id"]: one.get("artifact_id") for one in passages}
                self.assertEqual({read[unit["passage_id"]] for unit in json.loads(book)["units"]},
                                 {held["parent"]["id"]})

    def test_colour_and_crosses_agree_with_the_record(self) -> None:
        for key, held in self.held.items():
            with self.subTest(key=key):
                _, crosses, headings, rubrics = self.CANONS[key]
                ink = [row["ink"] for row in held["rows"]]
                self.assertEqual(
                    (sum(row["latin"].count("✠") for row in held["rows"]), ink.count("red-heading"),
                     ink.count("red-rubric")), (crosses, headings, rubrics))
                extent = self.record(key, "extent")
                classes = {line["line"]: line["type"] for unit in extent.get("serialization_line_classes", [])
                           for line in unit.get("physical_lines", [])}
                if classes:
                    self.assertEqual({int(row["line"]): row["ink"] for row in held["rows"]}, classes)
                    self.assertEqual(crosses, extent["source_boundary_audit"]["printed_crosses"])
                else:
                    for words in (f"{headings} red headings", f"{rubrics} red rubric lines",
                                  f"{crosses} printed crosses"):
                        self.assertIn(words, self.record(key, "review")["scope"])

    def test_every_row_is_shown_once_with_its_rubrics_marked(self) -> None:
        for key, held in self.held.items():
            with self.subTest(key=key):
                elements = [one for section in inventory(key)["sections"] for one in section["elements"]]
                self.assertEqual([one["latin"]["element"] for one in elements],
                                 list(dict.fromkeys(row["element_key"] for row in held["rows"])))
                ink = {int(row["seq"]): row["ink"] for row in held["rows"]}
                for one in elements:
                    for turn in one.get("latin_turns", []):
                        for seq in turn["seq"]:
                            self.assertEqual(ink[seq] == "red-rubric", turn.get("action", False), (one["key"], seq))

    def test_a_canon_printed_without_rubrics_or_its_ending_says_so(self) -> None:
        for key, held in self.held.items():
            with self.subTest(key=key):
                source = inventory(key)
                missing = " ".join(one["label"] for one in source["not_included"])
                self.assertEqual("without rubrics" in source["extent"], not self.CANONS[key][3])
                ends = any(row["latin"].startswith("Per omnia s") for row in held["rows"])
                self.assertEqual("“Per omnia s" in missing, not ends)
                self.assertIn("Preface", missing)

    def test_the_1634_text_names_the_printing_it_comes_from(self) -> None:
        source = inventory("roman-1634")
        for words in (source["extent"], source["advisory"], source["witnesses"][0]["label"]):
            self.assertIn("1635", words)


class Order1712Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.rows = rows_of(ORDER_1712, "ordinarium-reader-rows")
        cls.source = inventory("ambrosianum-1712")
        cls.elements = [element for section in cls.source["sections"] for element in section["elements"]]

    def test_every_row_is_shown_once_except_words_repeated_for_the_notes(self) -> None:
        shown = [element["latin"]["element"] for element in self.elements]
        self.assertEqual(len(shown), len(set(shown)))
        order = list(dict.fromkeys(row["element_key"] for row in self.rows
                                   if row["element_key"] != "repeated-under-notes"))
        self.assertEqual(shown, order)
        spoken = " ".join(row["latin"] for row in self.rows if row["element_key"] != "repeated-under-notes")
        for row in self.rows:
            if row["element_key"] == "repeated-under-notes":
                self.assertIn(re.split(r"[.,:] ", row["latin"].removeprefix("Diac. "))[0], spoken)

    def test_the_letter_forms_are_the_declared_ones(self) -> None:
        for row in self.rows:
            with self.subTest(seq=row["seq"]):
                self.assertNotRegex(row["latin"], r"[ſæœęÆŒ&ꝰ℣℟{}~]|[A-Za-z]j|\bj|  |-$")
                self.assertEqual(row["latin"], row["latin"].strip())
                self.assertEqual(int(row["ia_leaf"]) - int(row["printed_page"]), 37)
        self.assertEqual([row["latin"][:7] for row in self.rows if "[" in row["latin"]], ["[L]ibera"[:7]])

    def test_printed_signs_and_turns_agree(self) -> None:
        marks = {int(row["seq"]): row["mark"] for row in self.rows}
        ink = {int(row["seq"]): row["ink"] for row in self.rows}
        unmarked = []
        for element in self.elements:
            for turn in element.get("latin_turns", []):
                for seq in turn["seq"]:
                    role = {"versicle": "V", "response": "R"}.get(turn.get("dialogue_role"), "")
                    self.assertEqual(ink[seq] == "rubric", turn.get("action", False), (element["key"], seq))
                    if role != marks[seq]:
                        unmarked.append((element["key"], role, marks[seq]))
        # The rubric before this answer, not a sign, says that it is one.
        self.assertEqual(unmarked, [("super-populum", "R", "")])

    def test_the_covered_letter_is_said_beside_the_prayer(self) -> None:
        (prayer,) = [one for one in self.elements if one["key"] == "libera-nos"]
        self.assertIn("hidden in the scan", prayer["latin"]["reading_note"])


@unittest.skipUnless(NODE, "node is not installed")
class PageModuleTests(unittest.TestCase):
    def run_node(self, module: str, code: str, *arguments: object) -> object:
        ran = subprocess.run([NODE, "-e", f"const M = require(process.argv[1]);\n{code}",
                              str(LITURGY / module), *(json.dumps(one) for one in arguments)],
                             capture_output=True, text=True, check=False)
        self.assertEqual(ran.returncode, 0, ran.stderr)
        return json.loads(ran.stdout)

    LIST = {"rites": [
        {"key": "a", "name": "A Rite", "editions": [
            {"id": "one", "capability": "dated", "languages": ["en", "la"]},
            {"id": "two", "capability": "ordinary-only", "file": "two.json", "languages": ["la"], "title": "The Canon"}]},
        {"key": "b", "name": "B Rite", "editions": [
            {"id": "three", "capability": "ordinary-only", "file": "three.json", "languages": ["en", "la"]},
            {"id": "four", "not_offered": "no-copy"}]},
    ]}

    def test_the_address_opens_one_edition_language_and_place(self) -> None:
        shown = self.run_node("order-of-mass.js", """
const orders = M.ordersIn(JSON.parse(process.argv[2]));
const read = (hash) => { const s = M.readState(hash, orders, {missal: 'three', saved: {}});
  return [s.row && s.row.id, s.lang, s.rubrics, s.location, s.row ? M.hashOf(s) : null]; };
process.stdout.write(JSON.stringify(['', '#missal=three', '#missal=three&lang=both&rubrics=0&location=ordinary-section/x',
  '#missal=two&lang=en', '#missal=one'].map(read)));""", self.LIST)
        self.assertEqual(shown, [
            ["three", "en", True, None, "#missal=three&lang=en"],
            ["three", "en", True, None, "#missal=three&lang=en"],
            ["three", "both", False, "ordinary-section/x",
             "#missal=three&lang=both&rubrics=0&location=ordinary-section%2Fx"],
            ["two", "la", True, None, "#missal=two&lang=la"],
            [None, None, True, None, None],
        ])

    def test_the_first_edition_and_language_follow_the_readers_own(self) -> None:
        shown = self.run_node("order-of-mass.js", """
const orders = M.ordersIn(JSON.parse(process.argv[2]));
const all = ['la', 'en', 'es', 'both', 'both-es'];
process.stdout.write(JSON.stringify([
  [undefined, {}, {missal: 'gone'}].map((first) => M.readState('', orders, first).row.id),
  [{}, {orations: 'es'}, {orations: 'la'}, {'ordinary-lang': 'la'}, {'ordinary-lang': 'es', 'text-display': 'latin-and-selected'},
   {'text-display': 'latin-and-selected'}, {'ordinary-lang': 'la', 'text-display': 'latin-and-selected'}]
    .map((saved) => M.preferredLanguage(saved, all)),
  M.preferredLanguage({'ordinary-lang': 'es'}, ['la', 'en', 'both']), M.preferredLanguage({}, ['la']),
  M.hashOf(M.readState('#missal=three&source-notes=1', orders))]));""", self.LIST)
        self.assertEqual(shown, [
            ["two", "two", "two"], ["en", "es", "en", "la", "both-es", "both", "la"], "en", "la",
            "#missal=three&lang=en&source-notes=1"])

    def test_the_chooser_groups_the_books_by_rite(self) -> None:
        shown = self.run_node("order-of-mass.js", """
process.stdout.write(JSON.stringify(M.editionChoices(M.ordersIn(JSON.parse(process.argv[2])))
  .map((one) => [one.group, one.value])));""", self.LIST)
        self.assertEqual(shown, [["A Rite", "two"], ["B Rite", "three"]])

    def test_both_needs_latin_and_another_language(self) -> None:
        shown = self.run_node("order-of-mass.js", """
process.stdout.write(JSON.stringify([[['la'], ['la','en'], ['en'], ['en','es'], []].map(M.languageChoices),
  M.rendererLanguage('both', ['la','en','both']), M.rendererLanguage('la', ['la']),
  M.languageChoices(['es','en','la']), M.rendererLanguage('both-es', ['la','en','es','both','both-es'])]));""")
        self.assertEqual(shown, [
            [["la"], ["la", "en", "both"], ["en"], ["en", "es"], []],
            {"ordinaryLang": "en", "textDisplay": "latin-and-selected"},
            {"ordinaryLang": "la", "textDisplay": None},
            ["la", "en", "es", "both", "both-es"],
            {"ordinaryLang": "es", "textDisplay": "latin-and-selected"},
        ])

    def test_a_part_without_a_name_takes_only_a_printed_heading(self) -> None:
        shown = self.run_node("order-of-mass.js", """
const text = [{lang: 'la', text: 'CANON.\\nmore'}];
process.stdout.write(JSON.stringify([M.partName({kind: 'heading', translations: text}, 'la'),
  M.partName({kind: 'rubric', translations: text}, 'la'), M.partName({kind: 'prayer', name: 'Te igitur'}, 'la'),
  M.partName({kind: 'heading', translations: [{lang: 'la', text: 'Commemor. pro vivis:'}]}, 'la')]));""")
        self.assertEqual(shown, ["CANON", "", "Te igitur", "Commemor. pro vivis"])

    def test_every_registry_code_has_plain_words(self) -> None:
        shown = self.run_node("editions.js",
                              "process.stdout.write(JSON.stringify([M.NOT_OFFERED, M.LEADS]));")
        self.assertEqual(set(shown[0]), set(_missal_designators.NOT_OFFERED))
        self.assertEqual(set(shown[1]), set(_missal_designators.LEAD_STATUSES))

    def test_a_link_stands_only_where_the_entrance_offers_the_edition(self) -> None:
        shown = self.run_node("editions.js", """
const rows = JSON.parse(process.argv[2]).rites.flatMap((rite) => rite.editions);
rows.push({id: 'five', capability: 'formulary'}, {id: 'six', capability: 'dated', file: 'six.json'});
process.stdout.write(JSON.stringify([['one', 'five', 'six'], []].map((offered) =>
  rows.map((row) => M.waysToRead(row, offered).map((way) => way.href)))));""", self.LIST)
        orders = [["order-of-mass.html#missal=two"], ["order-of-mass.html#missal=three"], []]
        self.assertEqual(shown, [
            [["day.html#missal=one", "index.html#missal=one"], *orders, ["index.html#missal=five"],
             ["day.html#missal=six", "index.html#missal=six", "order-of-mass.html#missal=six"]],
            [[], *orders, [], ["order-of-mass.html#missal=six"]],
        ])


class PageTests(unittest.TestCase):
    def test_every_reader_entrance_links_both_pages(self) -> None:
        for name in ("day.html", "day-reader.html", "index.html", "propers-reader.html"):
            with self.subTest(page=name):
                source = (LITURGY / name).read_text(encoding="utf-8")
                self.assertEqual(source.count('<a href="editions.html">Rites and editions</a>'), 1)
                self.assertEqual(source.count('<a href="order-of-mass.html">Order of Mass without a date</a>'), 1)

    def test_the_pages_load_only_files_that_exist(self) -> None:
        for name in ("order-of-mass.html", "editions.html"):
            source = (LITURGY / name).read_text(encoding="utf-8")
            self.assertEqual(source.count("<main"), 1)
            for link in re.findall(r'(?:src|href)="([^"#]+)"', source):
                # The site build writes the home page.
                with self.subTest(page=name, link=link):
                    self.assertTrue(link == "../index.html" or (LITURGY / link).is_file())

    def test_the_order_of_mass_draws_with_the_shared_renderer(self) -> None:
        source = (LITURGY / "order-of-mass.js").read_text(encoding="utf-8")
        self.assertIn("window.TriptychOrdinaryRenderer", source)
        self.assertIn("loadOrdinary()", source)
        self.assertNotRegex(source, r"\broman-|\bambrosianum")
        # Which edition opens first is the readers' own default, not this page's.
        self.assertIn("structure/propers/index.json", source)


if __name__ == "__main__":
    unittest.main()
