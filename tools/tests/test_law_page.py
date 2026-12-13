"""The law page's model: what it reads, and what it refuses to guess.

The page that serves the Code is the one place in this repository where a wrong
answer is a citation to the wrong law, so the tests here are about refusals
rather than about rendering. Three of them exist because the obvious
implementation is wrong:

  * a canon's number is never the last run of digits in an identifier. The
    generator writes `cic17-c-1012-1`, and the lazy reading of that is canon 1.
  * a lookup is exact. A citation this record does not carry is answered by
    saying so, not by offering the canon next to it.
  * two Codes number independently, so one number in two bodies of law is two
    canons and must never be gathered into one.

The model lives in the browser, so this replays it there, exactly as the catena
and the rubrics do.
"""
from __future__ import annotations

import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "src/web/browser/law"
MODEL = PAGE / "code-model.js"
LAW_MODEL = PAGE / "law-model.js"
SCRIPT = PAGE / "law.js"
MARKUP = PAGE / "index.html"
FIXTURE = ROOT / "src/web/browser/fixture/structure/act-history/code-of-canon-law"

# The model asks the shared machinery for the station-kind rule and for nothing
# else, so the harness supplies that and no more: a shim that also supplied a
# DOM would let a model that had grown a DOM dependency pass.
HARNESS = """
const fs = require('fs');
global.window = { Triptych: { stationKind: {
  PROMULGATED: 'promulgated', PRINTED: 'printed', UNSTATED: 'unstated',
  stated: (rows) => (rows || []).some((row) => row && row.station_kind),
  of: (row, stated) => (row && row.station_kind) || (stated ? 'unstated' : 'promulgated')
} } };
new Function('window', fs.readFileSync(process.argv[1], 'utf8'))(global.window);
new Function('window', fs.readFileSync(process.argv[2], 'utf8'))(global.window);
const C = global.window.TriptychCode;
const M = global.window.TriptychLawModel;
const answer = (%s);
process.stdout.write(JSON.stringify(answer));
"""


def ask(expression: str) -> object:
    """Evaluate one expression against the browser's own model."""
    try:
        result = subprocess.run(
            ["node", "-e", HARNESS % expression, str(MODEL), str(LAW_MODEL)],
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError:  # pragma: no cover - environment without node
        raise unittest.SkipTest("node is not installed") from None
    if result.returncode != 0:
        raise AssertionError(result.stderr)
    return json.loads(result.stdout)


def rows(*units: dict) -> str:
    return json.dumps(list(units))


class CitationTests(unittest.TestCase):
    """A canon lawyer arrives with a citation, in whichever form he writes it."""

    def test_every_written_form_of_one_citation_is_the_same_place(self) -> None:
        forms = ["1095", "c. 1095", "c 1095", "can. 1095", "canon 1095", "  1095  "]
        self.assertEqual(
            ask(f"{json.dumps(forms)}.map((form) => C.parseCitation(form))"),
            [{"canon": "1095", "paragraph": None}] * len(forms),
        )

    def test_a_cited_paragraph_survives_the_reading(self) -> None:
        forms = ["c. 1095 §2", "can. 1095, § 2", "1095.2", "1095 par. 2"]
        self.assertEqual(
            ask(f"{json.dumps(forms)}.map((form) => C.parseCitation(form))"),
            [{"canon": "1095", "paragraph": "2"}] * len(forms),
        )

    def test_what_is_not_a_citation_is_refused_rather_than_coerced(self) -> None:
        self.assertEqual(
            ask("['matrimonio', '', 'c. ', 'Liber VI'].map((f) => C.parseCitation(f))"),
            [None, None, None, None],
        )


class NumberTests(unittest.TestCase):
    """The number is read from the forms the generator writes, and no others."""

    def test_an_identifier_is_not_read_as_its_last_digits(self) -> None:
        # `cic17-c-1012-1` is canon 1012 §1. Read as a trailing number it is
        # canon 1, which is a citation to the wrong law.
        unit = {"unit": "cic17-c-1012-1", "slot": "can-1012-01", "name": "can. 1012 §1"}
        self.assertEqual(ask(f"C.numberOf({json.dumps(unit)})"),
                         {"canon": "1012", "paragraph": "1"})

    def test_each_written_form_alone_carries_the_number(self) -> None:
        self.assertEqual(
            ask("[C.numberOf({name: 'can. 1012 §1'}),"
                " C.numberOf({slot: 'can-1012-01'}),"
                " C.numberOf({unit: 'cic17-c-1012-1'}),"
                " C.numberOf({name: 'can. 6'})]"),
            [
                {"canon": "1012", "paragraph": "1"},
                {"canon": "1012", "paragraph": "1"},
                {"canon": "1012", "paragraph": "1"},
                {"canon": "6", "paragraph": None},
            ],
        )

    def test_a_row_that_is_not_a_canon_yields_no_number(self) -> None:
        # A liturgical slice drawn on this page must not have its prayers
        # reported as canons because a slug happens to end in a digit.
        unit = {"unit": "ordo.offertorium.lavabo", "slot": "psalmus-lavabo",
                "name": "Psalmus 50, 4"}
        self.assertEqual(ask(f"C.numberOf({json.dumps(unit)})"),
                         {"canon": None, "paragraph": None})


class GroupingTests(unittest.TestCase):
    """A canon is its paragraphs, and only its own."""

    PARAGRAPHS = (
        {"unit": "cic83-c-1095-1", "name": "can. 1095 §1", "mass": "cic83-lib-iv",
         "line": "johanno-pauline"},
        {"unit": "cic83-c-1095-2", "name": "can. 1095 §2", "mass": "cic83-lib-iv",
         "line": "johanno-pauline"},
        {"unit": "cic17-c-1095", "name": "can. 1095", "mass": "cic17-lib-iii",
         "line": "pio-benedictine"},
    )

    def test_the_paragraphs_of_one_canon_are_one_canon(self) -> None:
        found = ask(f"C.canons({rows(*self.PARAGRAPHS)})"
                    ".map((entry) => [entry.canon, entry.line, entry.rows.length])")
        self.assertIn(["1095", "johanno-pauline", 2], found)

    def test_two_codes_sharing_a_number_are_never_one_canon(self) -> None:
        found = ask(f"C.canons({rows(*self.PARAGRAPHS)}).length")
        self.assertEqual(found, 2)

    def test_a_lookup_is_exact_and_offers_no_neighbour(self) -> None:
        self.assertEqual(
            ask(f"C.find({rows(*self.PARAGRAPHS)}, {{canon: '1096', paragraph: null}}).length"),
            0,
        )

    def test_citing_a_paragraph_marks_it_and_drops_none_of_the_others(self) -> None:
        found = ask(f"C.find({rows(*self.PARAGRAPHS)}, {{canon: '1095', paragraph: '2'}})"
                    ".map((entry) => [entry.asked, entry.rows.length])")
        self.assertIn(["2", 2], found)


class VocabularyTests(unittest.TestCase):
    """The slice says what it is a history of; the page never assumes."""

    def test_a_law_slice_keeps_its_containers_under_its_own_key(self) -> None:
        self.assertEqual(
            ask("[C.readVocabulary({vocabulary: 'law', group_key: 'divisions',"
                " group_word: 'division', unit_word: 'canon'}).unit_word,"
                " C.groupsIn({divisions: [{division: 'cic83-lib-vi'}]}).length,"
                " C.groupOf({division: 'cic83-lib-vi'}),"
                " C.groupOf({mass: 'cic83-lib-vi'})]"),
            ["canon", 1, "cic83-lib-vi", "cic83-lib-vi"],
        )

    def test_a_slice_that_declares_nothing_is_read_as_the_missal_it_is(self) -> None:
        self.assertEqual(
            ask("[C.readVocabulary({}).unit_word, C.groupsIn({masses: [{mass: 'a'}]}).length]"),
            ["unit", 1],
        )


class SilenceTests(unittest.TestCase):
    """Three states, never two."""

    def test_words_withheld_and_words_never_read_are_different_states(self) -> None:
        self.assertEqual(
            ask("[C.bodyOf({text: 'Canon...'}).state,"
                " C.bodyOf({text: '', withheld: 'under copyright'}).state,"
                " C.bodyOf({text: ''}).state,"
                " C.bodyOf(null).state]"),
            ["present", "withheld", "unread", "unread"],
        )

    def test_the_establishing_act_survives_a_withholding(self) -> None:
        self.assertEqual(
            ask("C.bodyOf({text: '', withheld: 'x', established_at: 'mitis-iudex-2015'})"
                ".established"),
            "mitis-iudex-2015",
        )


class InterpretationTests(unittest.TestCase):
    """An interpretation settles a meaning and changes no word."""

    def test_an_interpretation_is_not_a_change(self) -> None:
        self.assertEqual(
            ask("[C.isInterpretation({state: 'interpreted'}),"
                " C.isInterpretation({state: 'changed'}),"
                " C.forceWords('declarative').indexOf('retroactive') !== -1,"
                " C.forceWords('restrictive').indexOf('not retroactive') !== -1]"),
            [True, False, True, True],
        )


class PageTests(unittest.TestCase):
    """The markup and the script have to agree about the page's controls."""

    def test_every_control_the_script_asks_for_is_in_the_markup(self) -> None:
        script = SCRIPT.read_text(encoding="utf-8")
        markup = MARKUP.read_text(encoding="utf-8")
        wanted = set(re.findall(r"getElementById\('([^']+)'\)", script))
        held = set(re.findall(r'\sid="([^"]+)"', markup))
        self.assertEqual(sorted(wanted - held), [])

    def test_the_page_makes_no_request_outside_the_data_root(self) -> None:
        for name in ("index.html", "law.js", "code-model.js", "law-model.js", "law.css"):
            text = (PAGE / name).read_text(encoding="utf-8")
            self.assertNotIn("http://", text, name)
            self.assertNotIn("https://", text, name)

    def test_page_has_single_banner_and_contentinfo_and_noscript(self) -> None:
        markup = MARKUP.read_text(encoding="utf-8")
        # Shell injects <header role="banner"> and <footer role="contentinfo">;
        # main content uses <div class="page-head"> rather than a duplicate top-level banner.
        self.assertNotIn("<header class=", markup)
        self.assertIn("<noscript>", markup)
        self.assertIn('src="law-model.js"', markup)

    def test_the_development_fixture_is_not_a_record_of_canon_law(self) -> None:
        # It is read by the page during development and must never be mistaken
        # for the slice the act-history lane writes, so it says what it is in
        # the one field the page prints whole.
        spine = json.loads((FIXTURE.parent / "code-of-canon-law.json").read_text("utf-8"))
        self.assertIn("DEVELOPMENT FIXTURE", spine["extent"])
        self.assertEqual(spine["vocabulary"], "law")


class MultiGrammarCitationTests(unittest.TestCase):
    """Multi-grammar strict citations for modern Codes and Corpus Iuris Canonici."""

    def test_code_prefixes_suffixes_items_ranges_and_zero_stripping(self) -> None:
        cases = ask(
            "['CIC 1983 c. 750 §2', 'CIC 1917 c. 1081 §1', 'CCEO c. 1', "
            "'c. 1095 CIC', 'c. 2319 §1, 1°', 'c. 2319 §1 n. 1', 'cc. 1671-1691', "
            "'c. 0087.', 'c. 0'].map((q) => C.parseCitation(q))"
        )
        self.assertEqual(cases[0], {"canon": "750", "paragraph": "2", "line": "johanno-pauline", "code": "cic83"})
        self.assertEqual(cases[1], {"canon": "1081", "paragraph": "1", "line": "pio-benedictine", "code": "cic17"})
        self.assertEqual(cases[2], {"canon": "1", "paragraph": None, "line": "orientale", "code": "cceo"})
        self.assertEqual(cases[3], {"canon": "1095", "paragraph": None, "line": "johanno-pauline", "code": "cic83"})
        self.assertEqual(cases[4], {"canon": "2319", "paragraph": "1", "item": "1"})
        self.assertEqual(cases[5], {"canon": "2319", "paragraph": "1", "item": "1"})
        self.assertEqual(cases[6], {"canon": "1671", "paragraph": None, "endCanon": "1691"})
        self.assertEqual(cases[7], {"canon": "87", "paragraph": None})
        self.assertIsNone(cases[8])

    def test_classical_corpus_iuris_canonici_grammars(self) -> None:
        cases = ask(
            "['D. 1 c. 1', 'Dist. 1, c. 1', 'C. 27 q. 2 c. 1', "
            "'De pen. D. 1 c. 1', 'De cons. D. 2 c. 1', 'X 1.2.1', "
            "'VI 5.12.3', 'Clem. 1.1.1', 'Extrav. Ioann. XXII 14.3', 'Extrav. comm. 1.8.1']"
            ".map((q) => C.parseCitation(q))"
        )
        self.assertEqual(cases[0]["grammar"], "decretum-dist")
        self.assertEqual((cases[0]["dist"], cases[0]["canon"]), ("1", "1"))
        self.assertEqual(cases[1]["grammar"], "decretum-dist")
        self.assertEqual(cases[2]["grammar"], "decretum-causa")
        self.assertEqual((cases[2]["causa"], cases[2]["quaestio"], cases[2]["canon"]), ("27", "2", "1"))
        self.assertEqual(cases[3]["grammar"], "decretum-depen")
        self.assertEqual(cases[4]["grammar"], "decretum-decons")
        self.assertEqual((cases[5]["grammar"], cases[5]["code"], cases[5]["book"], cases[5]["title"], cases[5]["chapter"]),
                         ("decretales", "extra", "1", "2", "1"))
        self.assertEqual(cases[6]["code"], "sextus")
        self.assertEqual(cases[7]["code"], "clementinae")
        self.assertEqual((cases[8]["code"], cases[8]["title"], cases[8]["chapter"]), ("extrav-ioann-xxii", "14", "3"))
        self.assertEqual((cases[9]["code"], cases[9]["book"], cases[9]["title"], cases[9]["chapter"]),
                         ("extrav-comm", "1", "8", "1"))

    def test_strict_lookup_never_falls_back_to_substring_on_parsed_citations(self) -> None:
        units = [
            {"unit": "cic83-c-1008", "name": "can. 1008", "line": "johanno-pauline", "division": "cic83-lib-iv", "standing": True},
            {"unit": "cic83-c-1009", "name": "can. 1009", "line": "johanno-pauline", "division": "cic83-lib-iv", "standing": True},
        ]
        res = ask(f"M.resolveLookup('100', {{units: {json.dumps(units)}, shards: [], stations: [], divisions: []}})")
        self.assertEqual(res["kind"], "citation-missing")
        self.assertIn("100", res["reason"])
        res_oob = ask(f"M.resolveLookup('CIC 1983 c. 9999', {{units: {json.dumps(units)}, shards: [], stations: [], divisions: []}})")
        self.assertEqual(res_oob["kind"], "citation-missing")
        self.assertIn("does not exist", res_oob["reason"])

    def test_asked_missing_respects_paragraphs_array_on_whole_canon(self) -> None:
        units = [
            {"unit": "cic83-c-87", "name": "can. 87", "line": "johanno-pauline", "division": "cic83-lib-i", "paragraphs": [1, 2]},
        ]
        ok = ask(f"C.find({json.dumps(units)}, C.parseCitation('c. 87 §1'))[0]")
        bad = ask(f"C.find({json.dumps(units)}, C.parseCitation('c. 87 §9'))[0]")
        self.assertFalse(bool(ok.get("asked_missing")))
        self.assertTrue(bool(bad.get("asked_missing")))


class LegalAccuracyAndSearchTests(unittest.TestCase):
    """1983 CIC c. 16 §2 accuracy and bilingual Latin + English search."""

    def test_1983_c16_par2_never_claims_promulgation_exemption(self) -> None:
        txt = ask("C.forceWords('declarative')")
        self.assertIn("1983", txt)
        self.assertIn("must still be promulgated", txt)
        self.assertNotIn("needs no promulgation", txt)

    def test_bilingual_search_folds_diacritics_and_ligatures(self) -> None:
        shards = [{
            "line": "johanno-pauline",
            "units": [
                {"u": "cic83-c-1398", "n": "can. 1398", "la": "Qui abortum procurat, effectu secuto, in excommunicationem latae sententiae incurrit.", "en": "One who procures a completed abortion incurs automatic excommunication.", "r": "De delictis contra vitam"},
                {"u": "cic83-c-295", "n": "can. 295", "la": "Praelatura personalis regitur statutis.", "en": "A personal prelature is governed by statutes.", "r": "De praelaturis personalibus"},
            ],
        }]
        hit_lig = ask(f"C.searchLaw('prælaturis', {{shards: {json.dumps(shards)}}}).canons.map(c => c.unit)")
        hit_en = ask(f"C.searchLaw('abortion', {{shards: {json.dumps(shards)}, lang: 'en'}}).canons.map(c => c.unit)")
        hit_la_only = ask(f"C.searchLaw('abortion', {{shards: {json.dumps(shards)}, lang: 'la'}}).canons.map(c => c.unit)")
        self.assertEqual(hit_lig, ["cic83-c-295"])
        self.assertEqual(hit_en, ["cic83-c-1398"])
        self.assertEqual(hit_la_only, [])

    def test_chain_reconstructs_from_learned_within_groups(self) -> None:
        out = ask(
            "(C.learnGroups({divisions: ["
            "{division: 'cic83-lib-i', designation: 'Liber I', title: 'General norms', latin_title: 'De normis generalibus', order: 1},"
            "{division: 'cic83-lib-i-tit-iv', within: 'cic83-lib-i', designation: 'Titulus IV', title: 'Administrative acts', order: 4}"
            "]}), C.chainOf({division: 'cic83-lib-i-tit-iv'}).map(s => s.id))"
        )
        self.assertEqual(out, ["cic83-lib-i", "cic83-lib-i-tit-iv"])


class PackedAndFallbackAdapterTests(unittest.TestCase):
    """Lectern law and history adapters read both hash-packed .json.gz and plain .json fallbacks."""

    def run_node(self, script: str, payload: dict) -> dict:
        try:
            result = subprocess.run(
                ["node", "-e", script, str(ROOT)],
                input=json.dumps(payload),
                capture_output=True,
                text=True,
                check=False,
                timeout=30,
            )
        except FileNotFoundError:  # pragma: no cover
            raise unittest.SkipTest("node is not installed") from None
        if result.returncode != 0:
            raise AssertionError(result.stderr or result.stdout)
        return json.loads(result.stdout)

    def test_law_adapter_reads_packed_units_and_legacy_fixture_fallback(self) -> None:
        script = r"""
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const ROOT = process.argv[1];
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const BROWSER = path.join(ROOT, 'src', 'web', 'browser');

function makeAdapter(files) {
  const reads = [];
  const loaded = new Set();
  globalThis.window = globalThis;
  globalThis.self = globalThis;
  globalThis.location = { search: '', hash: '', pathname: '/' };
  globalThis.document = { getElementById: () => null, querySelector: () => null, currentScript: null };
  const realm = {
    ROOT,
    script(rel) {
      if (loaded.has(rel)) return;
      vm.runInThisContext(fs.readFileSync(path.join(BROWSER, rel), 'utf8'), { filename: rel });
      loaded.add(rel);
    },
    read(rel) {
      reads.push(rel);
      return Object.prototype.hasOwnProperty.call(files, rel) ? files[rel] : undefined;
    },
  };
  delete require.cache[require.resolve(path.join(ROOT, 'scripts/lectern/adapters/law.js'))];
  return { api: require(path.join(ROOT, 'scripts/lectern/adapters/law.js'))(realm), reads };
}

// 1. Packed mode: units_path -> units.json.gz, unit_packs -> 64 buckets, search/station/state .json.gz
const unitId = 'cic83-c-1095-1';
const filesPacked = {};
const tmp = makeAdapter({});
const T = globalThis.Triptych;
const bucket = T.bucketName(unitId, 64);
const packPath = 'code-of-canon-law/unit-packs/' + bucket + '.json.gz';
filesPacked['structure/act-history/code-of-canon-law.json'] = {
  schema: 'triptych-act-map/v1', slice: 'code-of-canon-law', vocabulary: 'law',
  group_key: 'divisions', group_word: 'division', unit_word: 'canon',
  units_path: 'code-of-canon-law/units.json.gz',
  search_index: 'code-of-canon-law/search.json',
  lines: [{ id: 'johanno-pauline', label: '1983 CIC' }],
  stations: [{
    id: 'sacrae-disciplinae-leges-1983', line: 'johanno-pauline', date: '1983-01-25',
    title: 'Sacrae Disciplinae Leges', station_kind: 'promulgated', parents: [],
    station_path: 'code-of-canon-law/station/1983-01-25-sacrae-disciplinae-leges-1983.json.gz',
    state_path: 'code-of-canon-law/state/1983-01-25-sacrae-disciplinae-leges-1983.json.gz',
    changed: { units_entered: 1 },
  }],
  commonality: [],
};
filesPacked['structure/act-history/code-of-canon-law/units.json.gz'] = {
  slice: 'code-of-canon-law',
  unit_packs: { schema: 'triptych-hash-packs/v1', buckets: 64, prefix: 'code-of-canon-law/unit-packs/', suffix: '.json.gz' },
  units: [{ unit: unitId, name: 'can. 1095 §1', mass: 'cic83-lib-iv', division: 'cic83-lib-iv', slot: 'can-1095-01', line: 'johanno-pauline', standing: true, entered_at: 'sacrae-disciplinae-leges-1983', left_at: null, order: 1, has_text: true, has_translation: false }],
  divisions: [{ division: 'cic83-lib-iv', designation: 'Liber IV', title: 'Sanctifying Office' }],
};
filesPacked['structure/act-history/' + packPath] = {
  [unitId]: {
    unit: unitId, name: 'can. 1095 §1', mass: 'cic83-lib-iv', slot: 'can-1095-01',
    standing: true, entered_at: 'sacrae-disciplinae-leges-1983', left_at: null,
    stations: [{ act: 'sacrae-disciplinae-leges-1983', date: '1983-01-25', line: 'johanno-pauline', state: 'entered', after: { text: 'Sunt incapaces matrimonii contrahendi.' } }],
  },
};
filesPacked['structure/act-history/code-of-canon-law/search.json'] = {
  schema: 'triptych-law-search/v1', slice: 'code-of-canon-law',
  shards: [{ line: 'johanno-pauline', path: 'code-of-canon-law/search/johanno-pauline.json.gz', units: 1, with_latin: 1, with_english: 0 }],
};
filesPacked['structure/act-history/code-of-canon-law/search/johanno-pauline.json.gz'] = {
  slice: 'code-of-canon-law', line: 'johanno-pauline',
  units: [{ u: unitId, n: 'can. 1095 §1', d: 'cic83-lib-iv', o: 1, s: 1, la: 'Sunt incapaces matrimonii contrahendi.', en: '', r: 'Liber IV' }],
};
filesPacked['structure/act-history/code-of-canon-law/station/1983-01-25-sacrae-disciplinae-leges-1983.json.gz'] = {
  act: 'sacrae-disciplinae-leges-1983', units: [], divisions: [], edges: {}, totals: { units_entered: 1 },
};
filesPacked['structure/act-history/code-of-canon-law/state/1983-01-25-sacrae-disciplinae-leges-1983.json.gz'] = {
  act: 'sacrae-disciplinae-leges-1983', divisions: [{ division: 'cic83-lib-iv', title: 'Sanctifying Office', units: [{ unit: unitId, name: 'can. 1095 §1', text: 'Sunt incapaces matrimonii contrahendi.' }] }], totals: { divisions: 1, units: 1 },
};

const packed = makeAdapter(filesPacked);
const packedCanon = packed.api.lookup('c. 1095', '', 'latin');
const packedSearch = packed.api.search('incapaces', '', 'all');
const packedAct = packed.api.act('sacrae-disciplinae-leges-1983', 'latin');
const packedState = packed.api.state('sacrae-disciplinae-leges-1983');

// 2. Fallback mode: real plain .json development fixture (no units_path, no unit_packs)
const fixtureRoot = path.join(ROOT, 'src/web/browser/fixture');
const fixtureFiles = {};
function loadFixtureTree(dir) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) loadFixtureTree(full);
    else if (entry.name.endsWith('.json')) {
      fixtureFiles[path.relative(fixtureRoot, full).split(path.sep).join('/')] = JSON.parse(fs.readFileSync(full, 'utf8'));
    }
  }
}
loadFixtureTree(path.join(fixtureRoot, 'structure/act-history'));
const fallback = makeAdapter(fixtureFiles);
const fallbackCanon = fallback.api.lookup('c. 1095', '', 'bilingual');

process.stdout.write(JSON.stringify({
  packedView: packedCanon.view,
  packedText: packedCanon.paragraphs[0].now.body.text,
  packedSearchCount: packedSearch.total_canons,
  packedActId: packedAct.id,
  packedStateUnits: packedState.divisions[0].units.length,
  packedReads: packed.reads,
  fallbackView: fallbackCanon.view,
  fallbackUnits: fallbackCanon.paragraphs.map((p) => p.unit),
  fallbackReads: fallback.reads,
}));
"""
        got = self.run_node(script, {})
        self.assertEqual(got["packedView"], "canon")
        self.assertIn("Sunt incapaces", got["packedText"])
        self.assertEqual(got["packedSearchCount"], 1)
        self.assertEqual(got["packedActId"], "sacrae-disciplinae-leges-1983")
        self.assertEqual(got["packedStateUnits"], 1)
        self.assertIn("structure/act-history/code-of-canon-law/units.json.gz", got["packedReads"])
        self.assertTrue(any("/unit-packs/" in p and p.endswith(".json.gz") for p in got["packedReads"]))
        self.assertFalse(any("/unit/" in p for p in got["packedReads"]))
        self.assertEqual(got["fallbackView"], "canon")
        self.assertIn("cic83-c-1095-1", got["fallbackUnits"])
        self.assertIn("structure/act-history/code-of-canon-law/units.json", got["fallbackReads"])
        self.assertIn("structure/act-history/code-of-canon-law/unit/cic83-c-1095-1.json", got["fallbackReads"])

    def test_history_adapter_reads_packed_units_and_gz_catalogue_with_json_fallback(self) -> None:
        script = r"""
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const ROOT = process.argv[1];
const BROWSER = path.join(ROOT, 'src', 'web', 'browser');

function makeHistory(files) {
  const reads = [];
  const loaded = new Set();
  globalThis.window = globalThis;
  globalThis.self = globalThis;
  globalThis.location = { search: '', hash: '', pathname: '/' };
  globalThis.document = { getElementById: () => null, querySelector: () => null, currentScript: null };
  const realm = {
    ROOT,
    script(rel) {
      if (loaded.has(rel)) return;
      vm.runInThisContext(fs.readFileSync(path.join(BROWSER, rel), 'utf8'), { filename: rel });
      loaded.add(rel);
    },
    read(rel) {
      reads.push(rel);
      return Object.prototype.hasOwnProperty.call(files, rel) ? files[rel] : undefined;
    },
  };
  delete require.cache[require.resolve(path.join(ROOT, 'scripts/lectern/adapters/history.js'))];
  return { api: require(path.join(ROOT, 'scripts/lectern/adapters/history.js'))(realm), reads };
}

const baseCatalogue = (suffix) => ({
  schema: 'triptych-eucharistic-history/v1',
  entries: [],
  limitations: ['Test only.'],
  text_sets: [],
  comparisons: [{
    id: 'pair-a', kind: 'same-prayer-witness-comparison',
    left: { text_set: 'left', unit_ids: ['u1'] },
    right: { text_set: 'right', unit_ids: ['u2'] },
    apparatus_caveat: 'Test caveat.',
    projection_path: 'comparisons/pair-a' + suffix,
  }],
  stage_history: {
    schema: 'triptych-eucharistic-stages/v1',
    traditions: [{ id: 'tr', label: 'Tradition', scope: 'Scope.' }],
    sources: [{ id: 'src', title: 'Source', inspection: 'Inspected', status: 'inspected' }],
    stages: [{
      id: 'st1', tradition_id: 'tr', status: 'documented', date_kind: 'attestation',
      text_coverage: 'not-transcribed', label: 'Stage 1', date_label: '1570',
      scope: 'Scope', summary: 'Summary', witness_label: 'Witness', limitations: 'Limits',
      reception: 'Reception', components: ['ordinary'], witness_ids: [],
      evidence: [{ source_id: 'src', locus: 'p. 1', claim: 'Claim' }],
      start_year: 1570, end_year: 1570,
    }],
    transitions: [],
    gaps: [],
    limitations: [],
  },
});

const packedFiles = {
  'structure/act-history/index.json': {
    default: 'roman-holy-week',
    slices: [{ id: 'roman-holy-week', vocabulary: 'missal', stations: 1, lines: 1 }],
    catalogue_path: 'catalogue.json.gz',
    stage_history_path: 'stage-history.json.gz',
  },
  'structure/act-history/catalogue.json.gz': baseCatalogue('.json.gz'),
  'structure/act-history/roman-holy-week.json': {
    schema: 'triptych-act-map/v1', slice: 'roman-holy-week', vocabulary: 'missal',
    group_key: 'masses', group_word: 'mass', unit_word: 'unit',
    units_path: 'roman-holy-week/units.json.gz',
    lines: [{ id: 'typica', label: 'Typica' }],
    stations: [{ id: 'quo-primum-1570', line: 'typica', date: '1570-07-14', title: 'Quo primum', parents: [], station_kind: 'promulgated', changed: {} }],
  },
  'structure/act-history/roman-holy-week/units.json.gz': {
    slice: 'roman-holy-week',
    unit_packs: { schema: 'triptych-hash-packs/v1', buckets: 1, prefix: 'roman-holy-week/unit-packs/', suffix: '.json.gz' },
    units: [{ unit: 'hw.oratio', name: 'Collect', mass: 'palms', slot: 'oratio', standing: true, entered_at: 'quo-primum-1570', left_at: null }],
  },
  'structure/act-history/roman-holy-week/unit-packs/00.json.gz': {
    'hw.oratio': {
      unit: 'hw.oratio', name: 'Collect', standing: true, entered_at: 'quo-primum-1570', left_at: null,
      stations: [{ act: 'quo-primum-1570', date: '1570-07-14', title: 'Quo primum', state: 'entered', after: { incipit: 'Omnipotens' } }],
    },
  },
};

const plainFiles = {
  'structure/act-history/index.json': {
    default: 'roman-holy-week',
    slices: [{ id: 'roman-holy-week', vocabulary: 'missal', stations: 1, lines: 1 }],
  },
  'structure/act-history/catalogue.json': baseCatalogue('.json'),
  'structure/act-history/roman-holy-week.json': {
    schema: 'triptych-act-map/v1', slice: 'roman-holy-week', vocabulary: 'missal',
    group_key: 'masses', group_word: 'mass', unit_word: 'unit',
    lines: [{ id: 'typica', label: 'Typica' }],
    stations: [{ id: 'quo-primum-1570', line: 'typica', date: '1570-07-14', title: 'Quo primum', parents: [], station_kind: 'promulgated', changed: {} }],
  },
  'structure/act-history/roman-holy-week/units.json': {
    slice: 'roman-holy-week',
    units: [{ unit: 'hw.oratio', name: 'Collect', mass: 'palms', slot: 'oratio', standing: true, entered_at: 'quo-primum-1570', left_at: null, path: 'roman-holy-week/unit/hw.oratio.json' }],
  },
  'structure/act-history/roman-holy-week/unit/hw.oratio.json': {
    unit: 'hw.oratio', name: 'Collect', standing: true, entered_at: 'quo-primum-1570', left_at: null,
    stations: [{ act: 'quo-primum-1570', date: '1570-07-14', title: 'Quo primum', state: 'entered', after: { incipit: 'Omnipotens' } }],
  },
};

const packed = makeHistory(packedFiles);
const packedOpening = packed.api.opening();
const packedUnit = packed.api.unit('roman-holy-week', 'hw.oratio');

const plain = makeHistory(plainFiles);
const plainOpening = plain.api.opening();
const plainUnit = plain.api.unit('roman-holy-week', 'hw.oratio');

process.stdout.write(JSON.stringify({
  packedRouted: packedOpening.comparisons[0].routed,
  packedUnitTitle: packedUnit.title,
  packedReads: packed.reads,
  plainRouted: plainOpening.comparisons[0].routed,
  plainUnitTitle: plainUnit.title,
  plainReads: plain.reads,
}));
"""
        got = self.run_node(script, {})
        self.assertTrue(got["packedRouted"])
        self.assertEqual(got["packedUnitTitle"], "Collect")
        self.assertIn("structure/act-history/catalogue.json.gz", got["packedReads"])
        self.assertIn("structure/act-history/roman-holy-week/unit-packs/00.json.gz", got["packedReads"])
        self.assertTrue(got["plainRouted"])
        self.assertEqual(got["plainUnitTitle"], "Collect")
        self.assertIn("structure/act-history/catalogue.json", got["plainReads"])
        self.assertIn("structure/act-history/roman-holy-week/unit/hw.oratio.json", got["plainReads"])


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
