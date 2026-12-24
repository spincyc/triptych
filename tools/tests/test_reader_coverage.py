#!/usr/bin/env python3
"""Typed coverage accounting and partial witness selection at both reader boundaries."""
from __future__ import annotations

import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root, read_json

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _gzip_packs
import _missal_coverage as coverage


def read_data(data_root: Path, rel: str):
    path = data_root / rel
    if not path.is_file() and rel.endswith(".json"):
        gz = data_root / (rel + ".gz")
        if gz.is_file():
            path = gz
    return _gzip_packs.read_json_or_gz(path)

NODE = r"""
const fs = require('fs');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
global.window = {location: {search: ''}};
require('./src/web/browser/shared/browser-core.js');
const T = window.Triptych;
const A = require('./src/web/browser/liturgy/reader-state-adapters.js');
const C = require('./src/web/browser/liturgy/reader-state.js');
let out;
if (input.op === 'summary') out = T.summarizeCoverage(input.units);
if (input.op === 'labels') out = {
  languages: T.orationLanguagesOf(input.structure).map(T.orationLanguageLabel),
  witnesses: T.coverageWitnesses(input.structure.coverage, 'en'),
  notice: T.coverageSummaryText(input.structure.coverage, input.language || 'en', input.witness)
};
if (input.op === 'label') out = input.entries.map(T.orationLanguageLabel);
if (input.op === 'oration') out = T.orationFor(input.proper, 'en', input.witness);
if (input.op === 'adapt' || input.op === 'choices') {
  const request = {
    schema: C.STATE_SCHEMA, entrance: 'propers', civilDate: null,
    edition: {id: input.structure.calendar},
    formulary: {id: input.structure.masses[0].key, type: 'contract'},
    bible: {id: 'douay-rheims', numbering: 'vulgate'},
    languages: {orations: input.language || 'en'}, requestedMode: 'read',
    options: {ordinary: false, legitimate: {}}, coverage: [], unresolvedChoices: [], sourceHooks: []
  };
  if (input.witness) request.languages.translationWitness = input.witness;
  if (input.cycle) request.cycle = input.cycle;
  const result = A.adaptPropers({request, structure: input.structure});
  const units = T.selectedCoverageUnits(result, input.structure);
  out = {result, units, report: T.summarizeCoverage(units)};
  if (input.op === 'choices') {
    const runtime = {normalized: null};
    const Adapters = A;
    const day = fs.readFileSync('src/web/browser/liturgy/day-reader.js', 'utf8');
    const propers = fs.readFileSync('src/web/browser/liturgy/propers-reader.js', 'utf8');
    eval(day.slice(day.indexOf('  function translationWitnessState('), day.indexOf('  function validateExplicitTranslationWitness(')));
    eval(propers.slice(propers.indexOf('  function formularyWitnessState('), propers.indexOf('  function selectedBrowseMass(')));
    out = {day: translationWitnessState(result, input.structure, 'en'),
      propers: formularyWitnessState(input.structure, input.structure.masses[0], 'en', request)};
  }
}
if (input.op === 'ordinary') out = T.summarizeCoverage(T.selectedOrdinaryCoverageUnits(input.result, input.ordinary));
if (input.op === 'ordinary-links') {
  const mass = input.structure.masses.find(row => row.key === input.key);
  const request = {
    schema: C.STATE_SCHEMA, entrance: 'propers', civilDate: null,
    edition: {id: input.structure.calendar}, formulary: {id: mass.key, type: mass.kind},
    bible: {id: 'douay-rheims', numbering: 'vulgate'}, languages: {ordinary: 'en', orations: 'en'},
    requestedMode: 'missal', options: {ordinary: true, legitimate: {'eucharistic-prayer': input.option}},
    coverage: [], unresolvedChoices: [], sourceHooks: []
  };
  const result = A.adaptPropers({request, structure: input.structure, ordinary: input.ordinary});
  out = {
    ordinary: T.ordinaryWitnessLinks(input.ordinary, result.events).map(link => link.url),
    proper: T.missalWitnessLinks(mass, result.resolved.form).map(link => link.url)
  };
}
process.stdout.write(JSON.stringify(out));
"""


def node(**args):
    result = subprocess.run(["node", "-e", NODE], input=json.dumps(args), text=True,
                            capture_output=True, cwd=ROOT)
    if result.returncode:
        raise AssertionError(result.stderr)
    return json.loads(result.stdout)


def proper(target, occurrence, translations=(), *, cycle="all", rights=None):
    row = {"name": "Collect", "form_id": "main", "source": "composed",
           "citations": [], "translations": list(translations)}
    if rights:
        row["unavailable_translations"] = [{"lang": "en", "state": "rights-restricted"}]
    row["coverage"] = coverage.unit(row, target_id=target, occurrence_id=occurrence,
        cycle=cycle, cycle_family="cycles" if cycle != "all" else None,
        witnesses={"edition.a": {"source_id": "edition.a", "artifact_id": "artifact.a", "label": "Witness A"},
                   "artifact.a": {"source_id": "edition.a", "artifact_id": "artifact.a", "label": "Witness A"}})
    return row


def translation(source="edition.a", text="Public study fixture", rights="public-domain"):
    return {"lang": "en", "source_id": source, "text": text, "rights": rights}


def structure(propers):
    units = [unit for row in propers for unit in coverage.proper_units({"propers": [row]})]
    mass = {"key": "fixture", "kind": "contract", "propers": propers,
            "coverage": coverage.summarize(units, "mass")}
    return {"calendar": "fixture-edition", "masses": [mass], "translations": [],
            "coverage": coverage.summarize(units, "calendar")}


# A minimal document for `renderProper`: enough to build a unit and read back
# each node's class, language, data attributes and text, without a browser.
RENDER = r"""
const fs = require('fs');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
function node(tag) {
  return {
    tagName: tag, className: '', children: [], attributes: {}, _text: '', lang: '',
    appendChild(child) { this.children.push(child); child.parentNode = this; return child; },
    setAttribute(name, value) { this.attributes[name] = String(value); },
    removeChild() {},
    querySelectorAll(selector) {
      const [, name, not] = /^\.([\w-]+)(?::not\(\.([\w-]+)\))?$/.exec(selector);
      const found = [];
      (function walk(one) { (one.children || []).forEach((child) => {
        const names = (child.className || '').split(' ');
        if (names.includes(name) && !names.includes(not)) found.push(child);
        walk(child);
      }); })(this);
      return found;
    },
    get firstChild() { return this.children[0] || null; },
    set textContent(value) { this._text = String(value); this.children = []; },
    get textContent() { return this._text + this.children.map((c) => c.textContent).join(''); }
  };
}
global.document = {
  createElement: (tag) => node(tag),
  createDocumentFragment: () => node('#fragment'),
  createTextNode: (text) => ({ textContent: String(text), children: [] })
};
global.window = {location: {search: ''}};
require('./src/web/browser/shared/browser-core.js');
const T = window.Triptych;
const rows = [];
function walk(one) {
  if (one.className !== undefined) rows.push({cls: one.className, lang: one.lang || '',
    attrs: one.attributes, text: one.textContent});
  (one.children || []).forEach(walk);
}
walk(T.renderProper(input.proper, {id: 'douay-rheims'}, new Map(), {
  orations: input.language, translationWitness: input.witness || null, cycle: input.cycle || null
}));
process.stdout.write(JSON.stringify(rows));
"""


def render(proper, language="en", witness=None):
    result = subprocess.run(["node", "-e", RENDER], text=True, capture_output=True, cwd=ROOT,
        input=json.dumps({"proper": proper, "language": language, "witness": witness}))
    if result.returncode:
        raise AssertionError(result.stderr)
    return json.loads(result.stdout)


def unit_record(component="proper-body", la=("available", "exact-target"),
                en=("unresolved", "unresolved"), scripture_component=None):
    """A hand-built unit record, independent of the generator's current typing."""
    record = {"schema": "triptych-missal-unit-coverage/v1", "target_id": "t", "occurrence_id": "o",
              "component": component, "cycle_family": None, "cycle": "all", "languages": [
                  {"lang": lang, "availability": state[0], "relationship": state[1],
                   "publication_basis": "unresolved", "collation": "unresolved", "witnesses": []}
                  for lang, state in (("la", la), ("en", en))]}
    if scripture_component:
        record["scripture_component"] = scripture_component
    return record


CITATION = {"ref": "Wisdom 1:7", "unresolved": "fixture citation"}


class ReaderCoverageTests(unittest.TestCase):
    def test_report_parity_deduplicates_targets_occurrences_and_witness_aliases(self):
        rows = [proper("shared", "one", [translation(), translation("artifact.a")]),
                proper("shared", "two", [translation()]),
                proper("other", "three", [translation("", rights="project-created")]),
                proper("missing", "four", rights=True)]
        scripture = coverage.unit({"source": "scripture"}, target_id="reading", occurrence_id="five")
        units = [row["coverage"] for row in rows] + [scripture, rows[0]["coverage"]]
        self.assertEqual(node(op="summary", units=units), coverage.summarize(units, "selection"))
        data = structure(rows)
        labels = node(op="labels", structure=data)
        self.assertIn("0 of 3 texts", labels["languages"][0])
        self.assertIn("2 of 3 texts", labels["languages"][1])
        self.assertEqual({row["id"] for row in labels["witnesses"]}, {"edition.a", "project-created"})
        self.assertNotIn("as printed", json.dumps(labels))

    def test_zero_denominator_label_is_plain_rather_than_a_ratio(self):
        labels = node(op="label", entries=[
            {"lang": "la", "targets": 0, "available_targets": 0},
            {"lang": "la", "targets": 1487, "available_targets": 1487},
            {"lang": "en", "targets": 3, "available_targets": 0},
            {"lang": "en"}])
        self.assertEqual(labels, [
            "Latin — no texts",
            "Latin",
            "English — 0 of 3 texts",
            "English — texts not counted"])

    def test_partial_explicit_witness_keeps_other_units_absent(self):
        data = structure([proper("one", "one", [translation()]),
                          proper("two", "two", [translation("edition.b", "Other witness")])])
        result = node(op="adapt", structure=data, witness="edition.a")
        selected = [event["selected"] for event in result["result"]["events"]]
        self.assertEqual(selected[0]["text"], "Public study fixture")
        self.assertIsNone(selected[1]["text"])
        self.assertEqual(selected[1]["reason"], "absent-in-witness")
        rendered = node(op="oration", proper=data["masses"][0]["propers"][1], witness="edition.a")
        self.assertIsNone(rendered["text"])
        self.assertEqual(rendered["reason"], "absent-in-witness")

    def test_project_witness_can_be_selected_without_a_source_id(self):
        row = proper("one", "one", [translation("", "Project study words", "project-created"), translation()])
        result = node(op="adapt", structure=structure([row]), witness="project-created")
        self.assertEqual(result["result"]["events"][0]["selected"]["text"], "Project study words")
        self.assertEqual(node(op="oration", proper=row, witness="project-created")["text"], "Project study words")

    def test_all_souls_witness_gap_does_not_deny_another_held_english_body(self):
        data = read_json("structure/propers/roman-1962.json", ROOT)
        mass = next(row for row in data["masses"]
                    if row["key"] == "commemoratione-omnium-fidelium-defunctorum")
        caswall = "edition.edward-caswall.lyra-catholica.london-1849"
        cummiskey = "edition.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861"
        prayers = [row for row in mass["propers"] if row["form_id"] == "first"
                   and row["name"] in {"Collect", "Secret", "Postcommunion"}]
        self.assertEqual(len(prayers), 3)
        for row in prayers:
            with self.subTest(proper=row["name"]):
                # A held Latin body and a different held English witness no
                # longer leave this entire proper in an unavailable state.
                self.assertIsNone(row["text_status"])
                self.assertTrue(row["text"].strip())
                missing = node(op="oration", proper=row, witness=caswall)
                self.assertIsNone(missing["text"])
                self.assertEqual(missing["reason"], "absent-in-witness")
                held = node(op="oration", proper=row, witness=cummiskey)
                self.assertTrue(held["text"])
                self.assertFalse(held["missing"])
                self.assertEqual(held["lang"], "en")

    def test_aliases_collapse_only_identical_bodies(self):
        row = proper("one", "one", [translation(), translation("artifact.a")])
        result = node(op="adapt", structure=structure([row]))
        self.assertEqual(result["result"]["events"][0]["selected"]["availability"], "held")
        self.assertEqual(node(op="oration", proper=row)["text"], "Public study fixture")
        row["translations"][1]["text"] = "Conflicting public fixture"
        result = node(op="adapt", structure=structure([row]))
        self.assertEqual(result["result"]["events"][0]["selected"]["reason"], "conflicting-witness")
        self.assertEqual(node(op="oration", proper=row)["reason"], "conflicting-witness")

    def test_restricted_absence_is_not_relabelled_as_witness_gap(self):
        row = proper("one", "one", rights=True)
        self.assertEqual(node(op="oration", proper=row, witness="edition.a")["reason"], "rights-restricted")
        data = structure([proper("other", "other", [translation()]), row])
        result = node(op="adapt", structure=data, witness="edition.a")
        self.assertEqual(result["result"]["events"][1]["selected"]["reason"], "rights-restricted")

    def test_published_body_survives_a_distinct_restricted_alternative(self):
        row = proper("one", "one", [translation()], rights=True)
        # Private absence evidence must neither become a public witness choice
        # nor escape through the selected semantic result.
        row["unavailable_translations"][0].update({
            "source_id": "protected-private-witness", "note": "private permission evidence"})
        data = structure([row])
        choices = node(op="choices", structure=data)
        self.assertEqual(choices["propers"]["deterministic"], "edition.a")
        self.assertNotIn("protected-private-witness", json.dumps(choices))
        for witness in (None, "edition.a"):
            selected = node(op="adapt", structure=data, witness=witness)["result"]["events"][0]["selected"]
            rendered = node(op="oration", proper=row, witness=witness)
            self.assertEqual(selected["text"], rendered["text"])
            self.assertEqual(selected["availability"], "held")
            self.assertEqual(selected["rights"], "public-domain")
            self.assertNotIn("private", json.dumps(selected))
        with self.assertRaisesRegex(AssertionError, "selected no appointed text"):
            node(op="adapt", structure=data, witness="protected-private-witness")
        rendered = node(op="oration", proper=row, witness="protected-private-witness")
        self.assertIsNone(rendered["text"])
        self.assertEqual(rendered["reason"], "absent-in-witness")

    def test_selected_cycle_uses_only_its_report_units(self):
        cycles = {key: proper(key, key, [translation()], cycle=key) for key in ["A", "B", "C"]}
        parent = {"name": "Collect", "source": "composed", "form_id": "main", "cycles": cycles}
        result = node(op="adapt", structure=structure([parent]), cycle="B")
        self.assertEqual([row["occurrence_id"] for row in result["units"]], ["B"])
        self.assertEqual(result["report"], coverage.summarize([cycles["B"]["coverage"]], "selection"))

    def test_selected_ordinary_uses_event_identity_and_same_report(self):
        rows = [proper("one", "one", [translation()]), proper("two", "two")]
        for index, row in enumerate(rows):
            row["key"] = str(index)
            row["coverage"]["component"] = "ordinary-body"
        actual = node(op="ordinary", ordinary={"sections": [{"elements": rows}]},
                      result={"events": [{"kind": "ordinary-element", "id": "ordinary-element/0"}]})
        self.assertEqual(actual, coverage.summarize([rows[0]["coverage"]], "selection"))

    def test_selected_ordinary_witnesses_respect_the_mass_frame_and_preserve_proper_links(self):
        root = Path(os.environ["TRIPTYCH_COVERAGE_DATA"]) if os.environ.get("TRIPTYCH_COVERAGE_DATA") else browser_data_root(ROOT)
        ordinary = read_data(root, "structure/ordinary/postconciliar.json")
        structure = read_data(root, "structure/propers/postconciliar.json")
        structure["masses"] = [m for m in structure["masses"] if m["key"] in {"advent-1", "good-friday"}]
        for choice, expected in (("ep-ii", "EP2-A4.pdf"), ("ep-iii", "EP3-A4.pdf")):
            actual = node(op="ordinary-links", structure=structure, ordinary=ordinary,
                          key="advent-1", option=choice)
            self.assertEqual([url.split("/")[-1] for url in actual["ordinary"] if "/EP" in url],
                             [expected + "#page=1"])
            self.assertTrue(any("Compare-3-Peoples.pdf" in url for url in actual["ordinary"]))
            self.assertTrue(any("gk5.htm#ec" in url for url in actual["proper"]))
        friday = node(op="ordinary-links", structure=structure, ordinary=ordinary,
                      key="good-friday", option="ep-ii")
        # Good Friday has an order of its own, and no Eucharistic Prayer in it.
        self.assertTrue(friday["ordinary"])
        self.assertFalse([url for url in friday["ordinary"] if "/EP" in url])
        self.assertTrue(any("gle.htm#hk" in url for url in friday["proper"]))

    def test_both_entrances_offer_union_of_disjoint_partial_witnesses(self):
        data = structure([proper("one", "one", [translation()]),
                          proper("two", "two", [translation("", "Project", "project-created")])])
        result = node(op="choices", structure=data)
        for entrance in ("day", "propers"):
            self.assertEqual({row["id"] for row in result[entrance]["choices"]},
                             {"edition.a", "project-created"})
            self.assertTrue(all("1 of 2 texts" in row["label"] for row in result[entrance]["choices"]))

    def test_mixed_scripture_and_available_exact_witness_do_not_inflate_counts(self):
        first = translation()
        first["coverage_relationship"] = "exact-target"
        other = translation("edition.b")
        other["coverage_relationship"] = "historical-antecedent"
        unit = proper("mixed", "mixed", [first, other])["coverage"]
        unit["scripture_component"] = {"target_id": "mixed-scripture", "occurrence_id": "mixed-scripture",
            "relationship": "bible-reconstruction", "availability": "unresolved", "publication_basis": "unresolved"}
        actual = node(op="summary", units=[unit])
        self.assertEqual(actual, coverage.summarize([unit], "selection"))
        english = actual["languages"][1]
        self.assertEqual(english["exact_target"], 1)
        self.assertEqual(english["mixed_occurrences"], 1)
        self.assertEqual(actual["counts"]["occurrences"], 1)

    def test_generated_corpus_reports_match_browser_aggregation(self):
        data_root = Path(os.environ["TRIPTYCH_COVERAGE_DATA"]) if os.environ.get("TRIPTYCH_COVERAGE_DATA") else browser_data_root(ROOT)
        for family in ("propers", "ordinary"):
            for calendar in ("roman-1962", "postconciliar", "roman-pre-1955"):
                with self.subTest(family=family, calendar=calendar):
                    data = read_data(data_root, f"structure/{family}/{calendar}.json")
                    self.assertEqual(data["coverage"]["schema"], coverage.SCHEMA)
                    units = ([unit for mass in data["masses"] for unit in coverage.proper_units(mass)]
                             if family == "propers" else
                             [element["coverage"] for section in data["sections"] for element in section["elements"]])
                    expected = coverage.summarize(units, "selection")
                    self.assertEqual(node(op="summary", units=units), expected)
                    published = {key: value for key, value in data["coverage"].items()
                                 if key != "expected_inventory"}
                    published["scope"] = "selection"
                    self.assertEqual(published, expected)

    def test_real_easter_sequence_aliases_leave_one_readable_witness(self):
        data_root = Path(os.environ["TRIPTYCH_COVERAGE_DATA"]) if os.environ.get("TRIPTYCH_COVERAGE_DATA") else browser_data_root(ROOT)
        data = read_data(data_root, "structure/propers/roman-1962.json")
        data["masses"] = [mass for mass in data["masses"] if mass["key"] == "easter-sunday"]
        data["masses"][0]["kind"] = "contract"
        result = node(op="adapt", structure=data)
        sequence = next(event["selected"] for event in result["result"]["events"]
                        if event.get("editionSlotLabel") == "Sequence")
        self.assertEqual(sequence["availability"], "held")
        self.assertTrue(sequence["text"])

    def test_real_mixed_only_proper_accepts_its_body_witness(self):
        data_root = Path(os.environ["TRIPTYCH_COVERAGE_DATA"]) if os.environ.get("TRIPTYCH_COVERAGE_DATA") else browser_data_root(ROOT)
        data = read_data(data_root, "structure/propers/roman-1962.json")
        mass = next(mass for mass in data["masses"] if mass["key"] == "pentecost-19")
        mixed = next(row for row in mass["propers"] if row["name"] == "Introit")
        self.assertIn("scripture_component", mixed["coverage"])
        english = next(row for row in mixed["coverage"]["languages"] if row["lang"] == "en")
        witness = english["witnesses"][0]["id"]
        data["masses"] = [{"key": mass["key"], "kind": "contract", "propers": [mixed]}]
        result = node(op="adapt", structure=data, witness=witness)
        selected = result["result"]["events"][0]["selected"]
        self.assertEqual(selected["kind"], "composed")
        self.assertEqual(selected["availability"], "held")
        printed = node(op="oration", proper=mixed, witness=witness)["text"]
        # The reader writes out what the book shortens: its "Ps." and "Glory".
        opening, psalm = printed.split(" Ps. ")
        self.assertTrue(selected["text"].startswith(opening), selected["text"])
        self.assertIn(psalm.split(" V. ")[0].rsplit(". ", 1)[0], selected["text"])
        self.assertEqual(selected["scriptureComponents"]["references"],
                         [row["ref"] for row in mixed["citations"]])
        self.assertEqual(result["report"]["languages"][1]["available"], 1)
        self.assertEqual(result["report"]["languages"][1]["scripture_occurrences"], 1)

    def test_missing_report_and_zero_units_make_no_completion_claim(self):
        labels = node(op="labels", structure={"translations": [{"lang": "en"}]})
        self.assertTrue(all("texts not counted" in row for row in labels["languages"]))
        empty = {"coverage": coverage.summarize([], "calendar")}
        self.assertEqual(node(op="labels", structure=empty)["notice"], "")


    # C2 claim-local truth (G9, G10, G12): each rendered unit says what it is.
    def by_class(self, rows, name):
        return [row for row in rows if name in row["cls"].split()]

    def test_bible_reconstruction_carries_one_quiet_unit_claim(self):
        scripture = {"name": "Introit", "source": "scripture", "citations": [CITATION, CITATION],
                     "coverage": unit_record("scripture", ("unresolved", "bible-reconstruction"),
                                             ("unresolved", "bible-reconstruction"))}
        claims = self.by_class(render(scripture, "la"), "unit-claim")
        self.assertEqual(len(claims), 1)
        self.assertEqual(claims[0]["attrs"]["data-unit-claim"], "bible-reconstruction")
        self.assertIn("the Missal’s own wording may differ", claims[0]["text"])
        mixed = {"name": "Alleluia", "source": "mixed", "text": "Fixture Latin body",
                 "latin": {"withheld": False}, "citations": [CITATION],
                 "coverage": unit_record(scripture_component={
                     "relationship": "bible-reconstruction", "availability": "unresolved"})}
        rows = render(mixed, "la")
        self.assertEqual(len(self.by_class(rows, "unit-claim")), 1)
        self.assertLess(rows.index(self.by_class(rows, "composed")[0]),
                        rows.index(self.by_class(rows, "unit-claim")[0]))
        exact = dict(scripture, coverage=unit_record("scripture", ("available", "exact-target"),
                                                     ("unresolved", "exact-target")))
        self.assertEqual(self.by_class(render(exact, "la"), "unit-claim"), [])
        composed = {"name": "Collect", "source": "composed", "text": "Fixture Latin body",
                    "latin": {"withheld": False}, "citations": [], "coverage": unit_record()}
        self.assertEqual(self.by_class(render(composed, "la"), "unit-claim"), [])

    def test_missing_translation_keeps_the_held_original_with_its_typed_absence(self):
        restricted = {"name": "Collect", "source": "composed", "text": "Fixture Latin body",
                      "latin": {"withheld": False}, "citations": [], "translations": [],
                      "unavailable_translations": [{"lang": "en", "state": "rights-restricted"}],
                      "coverage": unit_record(en=("not-publishable", "unresolved"))}
        rows = render(restricted)
        composed = self.by_class(rows, "composed")
        self.assertEqual([row["lang"] for row in composed], ["la"])
        self.assertEqual(composed[0]["attrs"]["data-unit-original"], "la")
        self.assertIn("Fixture Latin body", composed[0]["text"])
        note = self.by_class(rows, "unit-absence")[0]
        self.assertEqual(note["attrs"]["data-unit-absence"], "en:not-publishable")
        self.assertEqual(note["text"], "The English text may not be published here. The Latin original is shown.")
        witness = dict(restricted, unavailable_translations=[],
                       translations=[translation("edition.b", "Other witness words")],
                       coverage=unit_record(en=("available", "historical-antecedent")))
        rows = render(witness, witness="edition.a")
        self.assertEqual([row["lang"] for row in self.by_class(rows, "composed")], ["la"])
        self.assertNotIn("Other witness words", json.dumps(rows))
        self.assertEqual(self.by_class(rows, "unit-absence")[0]["attrs"]["data-unit-absence"],
                         "en:absent-in-witness")

    def test_mixed_body_gap_keeps_absence_beside_cited_bible_reconstruction(self):
        mixed = {"name": "Alleluia", "source": "mixed", "text": None,
                 "text_status": {"state": "unavailable", "scope": "proper-body"},
                 "citations": [CITATION], "translations": [],
                 "untranslated": [{"lang": "en", "state": "unavailable"}],
                 "coverage": unit_record(la=("not-sourced", "unresolved"),
                     en=("not-sourced", "unresolved"), scripture_component={
                         "relationship": "bible-reconstruction", "availability": "unresolved"})}
        for language in ("la", "en"):
            with self.subTest(language=language):
                rows = render(mixed, language)
                self.assertEqual(self.by_class(rows, "composed"), [])
                self.assertTrue(self.by_class(rows, "unit-absence"))
                claim = self.by_class(rows, "unit-claim")
                self.assertEqual(len(claim), 1)
                self.assertEqual(claim[0]["attrs"]["data-unit-claim"], "bible-reconstruction")
                self.assertIn("the Missal’s own wording may differ", claim[0]["text"])

    def test_spanish_mixed_unit_keeps_latin_gap_and_citation_separate(self):
        mixed = {"name": "Alleluia", "source": "mixed", "text": "Fixture Latin body",
                 "latin": {"withheld": False}, "citations": [CITATION],
                 "translations": [translation(text="English witness only")]}
        mixed["coverage"] = coverage.unit(mixed, target_id="mixed", occurrence_id="first")
        summary = node(op="summary", units=[mixed["coverage"]])
        self.assertEqual(summary, coverage.summarize([mixed["coverage"]], "selection"))
        spanish = next(row for row in summary["languages"] if row["lang"] == "es")
        self.assertEqual((spanish["available"], spanish["scripture_occurrences"]), (0, 1))
        rows = render(mixed, "es")
        self.assertNotIn("English witness only", json.dumps(rows))
        self.assertEqual([row["lang"] for row in self.by_class(rows, "composed")], ["la"])
        gap, = self.by_class(rows, "unit-absence")
        self.assertEqual((gap["lang"], gap["attrs"]["data-unit-absence"]), ("es", "es:not-sourced"))
        self.assertIn("original en latín", gap["text"])
        claim, = self.by_class(rows, "unit-claim")
        self.assertEqual((claim["lang"], claim["attrs"]["data-unit-claim"]), ("es", "bible-text"))

    def test_withheld_original_is_never_shown_as_a_fallback(self):
        withheld = {"name": "Collect", "source": "composed", "text": "protected Latin words",
                    "latin": {"withheld": True, "state": "rights-restricted", "held": False,
                              "available": False},
                    "citations": [], "translations": [],
                    "unavailable_translations": [{"lang": "en", "state": "rights-restricted"}]}
        rows = render(withheld)
        self.assertNotIn("protected Latin words", json.dumps(rows))
        self.assertEqual(self.by_class(rows, "composed"), [])
        self.assertEqual(self.by_class(rows, "unit-absence")[0]["attrs"]["data-unit-absence"],
                         "en:not-publishable la:not-publishable")

    def test_every_absence_states_its_typed_reason(self):
        for en, la in (("not-sourced", "unresolved"), ("inapplicable", "not-sourced"),
                       ("absent-in-witness", "not-publishable")):
            with self.subTest(en=en, la=la):
                body = {"name": "Prayer over the Offerings", "source": "composed", "text": None,
                        "text_status": {"state": "unavailable", "scope": "proper-body"},
                        "latin": {"withheld": True, "state": "unavailable", "held": False,
                                  "available": False},
                        "citations": [], "translations": [],
                        "untranslated": [{"lang": "en", "state": "unavailable"}],
                        "coverage": unit_record(la=(la, "unresolved"), en=(en, "unresolved"))}
                for language in ("en", "la"):
                    note = self.by_class(render(body, language), "unit-absence")[0]
                    self.assertNotIn("No English or Latin body is held here", note["text"])
                    self.assertIn({"unresolved": "The Latin is not given here yet.",
                                   "not-sourced": "The Latin is not given here yet.",
                                   "not-publishable": "The Latin text may not be published here."}[la], note["text"])
                    if language == "en":
                        self.assertEqual(note["attrs"]["data-unit-absence"], f"en:{en} la:{la}")
                    else:
                        self.assertEqual(note["attrs"]["data-unit-absence"], f"la:{la}")


if __name__ == "__main__":
    unittest.main()
