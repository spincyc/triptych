#!/usr/bin/env python3
"""Focused static and isolation gates for the W3 Day reader candidate."""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import tomllib
import unittest
from pathlib import Path


import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root

ROOT = Path(__file__).resolve().parents[2]
LITURGY = ROOT / "src/web/browser/liturgy"
HTML = LITURGY / "day-reader.html"
SHELL_JS = LITURGY / "reader-shell.js"
SHELL_CSS = LITURGY / "reader-shell.css"
DAY_JS = LITURGY / "day-reader.js"
DATE_CONTROLS_JS = LITURGY / "source-choice-controls.js"
DAY_CSS = LITURGY / "day-reader.css"
STATE_JS = LITURGY / "reader-state.js"
ROBOTS = "noindex, nofollow, noarchive, nosnippet, noimageindex"

FROZEN_SOURCE_HASHES = {
    # 2026-12-31: the accepted sheet of 2026-08-04 (e7195cd8...) with the site's
    # shared fonts (2361a7d58e), the held page, its notices and the choice
    # buttons (ab61d00da7), the line for other missals (885c7a29b9) and the
    # lighter dock label (95a85e7709).
    "src/web/browser/liturgy/reader-shell.css":
        "86d51f34787a90aaf106655331f008c18de46272d69676ef10f07722876398ea",
    "src/web/browser/liturgy/reader-visual-reset-day.html":
        "9eaf989080af7458f8a028bdccc1ee8ab3af02501bb81917c24ca5d61dd3e290",
    "src/web/browser/liturgy/reader-visual-reset-propers.html":
        "e6f9afa33589068ba81585b15f288b154ad55e180f9ed2faa291e24cfc9c5ee3",
    "src/web/browser/liturgy/reader-visual-reset.css":
        "850e1acacb6f487a5c2f3118388b3fce7b96f9db667e783ba35cdef7d9918b48",
    "src/web/browser/liturgy/reader-visual-reset.js":
        "eb1c1dd5c0c9c7076b74f2187627dc56e39963429212c0a51872df0ea98a9679",
}

CHOICE_NODE = r"""
const fs = require('fs');
const source = fs.readFileSync('src/web/browser/liturgy/day-reader.js', 'utf8');
const start = source.indexOf('  function primaryDayChoice(result, branch)');
const end = source.indexOf('  function commitUnresolvedChoice(', start);
if (start < 0 || end < 0) throw new Error('Day choice functions are absent');

class Node {
  constructor(tag, className, ownText) {
    this.tagName = String(tag || '').toUpperCase();
    this.className = className || '';
    this.ownText = ownText || '';
    this.children = [];
    this.dataset = {};
    this.listeners = {};
    this.disabled = false;
    this.checked = false;
    this.name = '';
    this.value = '';
    this.id = '';
    this.tabIndex = 0;
  }
  appendChild(child) { this.children.push(child); return child; }
  addEventListener(name, callback) { this.listeners[name] = callback; }
  setAttribute() {}
  querySelector(selector) {
    const held = all(this).filter((node) => node.tagName === 'INPUT');
    if (selector.includes(':checked')) return held.find((node) => node.checked) || null;
    return held[0] || null;
  }
  set textContent(value) { this.ownText = value; this.children = []; }
  get textContent() {
    return this.ownText + this.children.map((child) => child.textContent || '').join('');
  }
}
function all(node) {
  return [node].concat(node.children.flatMap((child) => all(child)));
}
const document = {
  createElement(tag) { return new Node(tag); },
  createTextNode(value) { return new Node('#text', '', String(value)); }
};
const T = { el(tag, className, value) { return new Node(tag, className, value); },
  titleText(row) { return row.name || row; }, rulePlace(value) { return String(value || ""); }, plainNote(value) { return String(value || ""); },
  nameNode(name) { return new Node('#text', '', name); },
  titleNode(tag, row, className) { return new Node(tag, className, T.titleText(row)); } };
const window = {TriptychSourceChoiceControls: require('./src/web/browser/liturgy/source-choice-controls.js')};
const navigations = [];
const readerShell = { close(value) { this.closed = value; } };
function navigate(updates, removals, state) { navigations.push({updates, removals, state}); }
const runtime = {normalized: {state: {languages: {orations: 'en'}}}};
eval(source.slice(start, end));

function properResult(ids) {
  return {
    resolved: {formulary: 'authored-mass'},
    unresolvedChoices: [{
      id: 'proper-form:postconciliar/authored-mass', reason: 'source choice',
      options: ids.map((id) => ({id})), sourceHooks: []
    }]
  };
}
const structure = {masses: [{key: 'authored-mass', forms: [
  {id: 'night', name: 'At Night'}, {id: 'day', name: 'During the Day'}
]}]};
const proper = unresolvedChoiceDocument(properResult(['night', 'day']), {}, structure);
const properNodes = all(proper.node);
const choicesIn = (nodes) => nodes.filter((node) => node.tagName === 'BUTTON' && node.dataset.choiceOption);
const buttons = choicesIn(properNodes);
const navigatedBeforeChoice = navigations.length;
const preselected = properNodes.filter((node) => node.checked || node.tagName === 'INPUT').length;
buttons[1].listeners.click();
const navigatedByOnePress = navigations.length - navigatedBeforeChoice;

const calendar = unresolvedChoiceDocument({
  resolved: null,
  unresolvedChoices: [{id: 'calendar-formulary', reason: 'calendar choice', options: [
    {id: 'saint'}, {id: 'feria'}
  ], sourceHooks: [{kind: 'locus', id: 'GNLYC 14'}]}]
}, {readable: [
  {key: 'saint', label: 'Saint'}, {key: 'feria', label: 'Weekday'}
]}, {masses: []});
const calendarNodes = all(calendar.node);
const calendarButtons = choicesIn(calendarNodes);
calendarButtons[0].listeners.click();

function rejection(ids, forms) {
  try {
    unresolvedChoiceDocument(properResult(ids), {}, {
      masses: [{key: 'authored-mass', forms}]
    });
    return null;
  } catch (error) { return error.message; }
}
process.stdout.write(JSON.stringify({
  proper: {
    className: proper.node.className, tabIndex: proper.node.tabIndex,
    headingId: proper.id, text: proper.node.textContent,
    optionIds: buttons.map((node) => node.dataset.choiceOption),
    types: buttons.map((node) => node.type),
    navigatedBeforeChoice, preselected, navigatedByOnePress,
    navigation: navigations[0]
  },
  calendar: {
    headingId: calendar.id,
    optionIds: calendarButtons.map((node) => node.dataset.choiceOption),
    navigation: navigations[1]
  },
  mainError: rejection(['main', 'day'], [
    {id: 'main', name: 'Internal'}, {id: 'day', name: 'Day'}
  ]),
  mismatchError: rejection(['night', 'foreign'], structure.masses[0].forms)
}));
"""


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class DayReaderIntegrationTests(unittest.TestCase):
    def test_reader_is_source_noindex_route_neutral_unlinked_and_top_level(self) -> None:
        source = text(HTML)
        script = text(DAY_JS)
        self.assertEqual(
            source.count(f'<meta name="robots" content="{ROBOTS}">'), 1
        )
        self.assertNotIn("meta[name=\"robots\"]", script)
        self.assertNotIn("robots.content", script)
        self.assertIn("<title>Day</title>", source)
        for obsolete in (
            "Internal W3 candidate", "live Day page is unchanged",
            "Available and active in this candidate",
            "Not integrated in the W3 candidate",
        ):
            self.assertNotIn(obsolete, source)
        self.assertNotIn("Internal Day reader candidate", script)
        self.assertIn('data-reader-shell', source)
        self.assertNotIn("shell=persistent", source)
        self.assertNotIn("shell=reveal", source)
        self.assertNotIn("prototypes/reader-shell", source)
        for asset in (
            "reader-shell.js", "reader-shell.css", "day-reader.js", "day-reader.css",
            "reader-instrument.css", "reader-optional-runtime.js", "day.css", "day-missal.css",
        ):
            self.assertIn(asset, source)

        linked_from = []
        for page in LITURGY.glob("*.html"):
            if page == HTML:
                continue
            if "day-reader.html" in text(page):
                linked_from.append(page.relative_to(ROOT).as_posix())
        self.assertEqual(linked_from, [])

    def test_shared_shell_owns_only_persistent_interaction_concerns(self) -> None:
        source = text(SHELL_JS)
        for token in (
            "data-reader-action", "data-reader-surface", "showModal()",
            "aria-expanded", "scrollIntoView", "aria-current", "preventScroll"
        ):
            self.assertIn(token, source)
        ownership_source = source
        for name, arguments in (
            ("renderProperChoice", "input"),
            ("properChoiceRemovals", "state, updates, removals"),
        ):
            delegation = f"return root.TriptychSourceChoiceControls.{name}({arguments});"
            wrapper = f"{name}: function ({arguments}) {{\n      {delegation}\n    }}"
            self.assertEqual(source.count(delegation), 1)
            self.assertEqual(source.count(wrapper), 1)
            ownership_source = ownership_source.replace(wrapper, "", 1)
        for forbidden in (
            "MassAssembly", "renderProper", "fetchFragments", "calendar/",
            "reader-state", "shell-hidden", "scroll-reveal", "geolocation"
        ):
            self.assertNotIn(forbidden, ownership_source)
        self.assertNotRegex(
            ownership_source,
            r"\bfunction\s+(?:properChoiceRequest|properChoiceRemovals)\s*\(",
        )
        self.assertEqual(source.count("showModal()"), 1)

    def test_candidate_crosses_existing_state_assembly_and_renderer_boundaries(self) -> None:
        source = text(DAY_JS)
        for token in (
            "Contract.parseLegacy", "Contract.normalizeLegacy",
            "Contract.validateReaderState", "Adapters.validationContext",
            "Adapters.adaptDay", "Model.derive", "T.fetchFragments",
            "T.renderProper", "T.citationsOf"
        ):
            self.assertIn(token, source)
        self.assertNotIn("innerHTML", source)
        self.assertNotIn("navigator.geolocation", source)
        # Core choices now have a scoped, explicit-Apply preference path;
        # the real-browser preference test owns its write and fallback rules.
        self.assertNotIn("prototypes/reader-shell", source)
        self.assertNotIn("fixture", source.lower())

    def test_all_four_actions_and_bounded_modes_are_explicit(self) -> None:
        source = text(HTML)
        for action, label in (
            ("date", "Date"),
            ("contents", "Contents"),
            ("mode", "Mode"),
            ("study", "Study"),
        ):
            self.assertIn(f'data-reader-action="{action}"', source)
            self.assertIn(f'class="action-label">{label}</span>', source)
        self.assertIn('data-reader-secondary-actions', source)
        self.assertIn('data-reader-action="details"', source)
        self.assertIn('data-mode="read"', source)
        self.assertIn('data-mode="missal"', source)
        self.assertIn('data-mode="study"', source)
        self.assertEqual(source.count('aria-disabled="true" disabled'), 0)
        self.assertIn("The prayers and readings of the Mass.", source)
        self.assertIn("The whole Mass, with the day’s texts in their places.", source)
        self.assertIn("<strong>Study</strong><span>With notes on where each text comes from.</span>", source)
        self.assertIn("<strong>Compare</strong><span>Two missals side by side.</span>", source)
        self.assertIn('data-mode="compare"', source)
        self.assertIn('id="compare-setup"', source)

    def test_why_uses_source_derived_apparatus_without_a_self_link(self) -> None:
        source = text(DAY_JS)
        for key in ("ordinary", "ordinary-lang", "rubrics", "why"):
            self.assertIn(key, source)
        self.assertIn("parsed.variantKeys", source)
        self.assertIn("DayCompare.present", source)
        self.assertIn("DayStudy.attach(row)", source)
        self.assertNotIn("recognized.why === '1'", source)
        self.assertNotIn("recognized.rubrics === '1'", source)
        self.assertNotIn("const ordinaryActive = recognized.ordinary === '1'", source)
        self.assertIn("async function validateExplicitVariants", source)
        self.assertIn("structure.variants", source)
        for token in (
            "function reasoningApparatus(branch, rubrics)",
            "longDate(lost.destination, Model.weekdayOf(lost.destination))",
            "T.rulePlace(locus)",
            "winner.locus",
            "branch.candidates || []",
            "rubrics.mass_category",
            "Boolean(normalized.state.apparatus && normalized.state.apparatus.why)",
        ):
            self.assertIn(token, source)
        # The records of the project stay in the data, not in the explanation.
        for technical in ("slots_derived_from", "event.seat.locus", "ordinary.derived_from", "rowLabel"):
            self.assertNotIn(technical, source)
        self.assertNotIn("day.html", source)
        self.assertNotIn("Open this selection in the current Day reader", source)
        self.assertIn("window.dayReaderDebug.legacy = normalized.legacy", source)

    def test_read_shows_one_branch_and_compare_requires_explicit_territory(self) -> None:
        source = text(DAY_JS)
        for token in (
            "runtime.branch = Adapters.regionalBranch(normalized.state, assembled.derived.options)",
            "Adapters.dayPageRequest(normalized.state, branch, derived.options)",
            "runtime.branches = [{ branch: branch, result: result, prefix: prefix }]",
            "const heading = resultHeading(row, assembled.structure)",
        ):
            self.assertIn(token, source)
        self.assertNotIn("Regional Observances", source)
        self.assertNotIn("territorial-choice", source)
        self.assertIn("the place is never guessed.", text(HTML))

        day_keys = text(STATE_JS).split("const DAY_KEYS", 1)[1].split("]);", 1)[0]
        self.assertIn("'territory'", day_keys)
        self.assertNotIn("locality", day_keys)
        self.assertIn("if (state.requestedMode === 'compare')", text(STATE_JS))
        self.assertIn("'Compare requires an explicit ' + key + ' URL value'", text(STATE_JS))

    def test_each_render_clears_selection_state_before_validation(self) -> None:
        source = text(DAY_JS)
        self.assertIn("function clearSelectionState(outcome)", source)
        self.assertIn("clearSelectionState('loading')", source)
        self.assertIn("if (!held.preserveSelection) clearSelectionState(outcome)", source)
        self.assertIn("const pendingNavigation = takePendingNavigation()", source)
        self.assertIn("runtime.pendingFocus = null", source)
        self.assertIn("window.dayReaderDebug.pendingNavigation = null", source)
        for assignment in (
            "runtime.normalized = null", "runtime.result = null",
            "runtime.derived = null", "runtime.structure = null",
            "runtime.branch = null", "runtime.deferred = []",
            "window.dayReaderDebug.state = null",
            "window.dayReaderDebug.semantic = null",
        ):
            self.assertIn(assignment, source)
        self.assertIn("No validated selection is available for the current reader outcome", text(DATE_CONTROLS_JS))
        self.assertIn("runtime.branches = []", source)

    def test_canonical_mode_location_and_cold_read_are_first_class(self) -> None:
        source = text(DAY_JS)
        for token in (
            "const needsOrdinary = requestedMode === 'missal' ||",
            "requestedMode === 'study' && parsed.recognized.ordinary === '1'",
            "|| explicitOrdinary",
            "const variantErrors = await validateExplicitVariants(",
            "Contract.defaultBibleId(runtime.bibles)",
            "runtime.mode = normalized.state.requestedMode",
            "Contract.canonicalRoute('day', window.location.pathname)",
            "Contract.serializeLegacy(normalized)",
            "normalized.state.semanticLocation",
            "DayStudy.bindControls({ runtime: runtime, readerShell: readerShell, navigate: navigate",
            "(updates.mode || runtime.mode) === 'study' ? [] : ['ordinary']",
        ):
            self.assertIn(token, source)
        html = text(HTML)
        self.assertLess(html.index('src="day-study.js"'), html.index('src="day-reader.js"'))
        self.assertIn("bindControls: bindControls", text(LITURGY / "day-study.js"))
        self.assertNotIn("runtime.bibles[0]", source)
        self.assertNotIn("navigate({ ordinary: '1'", source)
        for token in (
            "function translationWitnessState",
            "validateExplicitTranslationWitness",
            "TriptychSourceChoiceControls.renderTranslationWitnessChoice",
        ):
            self.assertIn(token, source)
        workspace_source = text(LITURGY / "reader-workspace.js")
        for token in (
            "dataset.translationWitness",
            "workspace-formulary-popover",
            "workspace-witness-popover",
        ):
            self.assertIn(token, workspace_source)

    def test_authorized_day_and_proper_form_choices_have_one_accessible_control(self) -> None:
        source = text(DAY_JS)
        for token in (
            "one.id === 'calendar-formulary' || one.id === 'calendar-reading' || /^proper-form:/.test(one.id)",
            "window.TriptychSourceChoiceControls.dayChoiceSection(T,",
            "optionIds.indexOf('main') >= 0",
            "source choice options do not match the readable identities",
            "open(properForm ? mass.key : id, properForm ? id : null)",
            "readerShell.setContents([",
            "focus: { kind: 'day-choice-result' }",
            "(branch || reading).querySelector('[data-unresolved-choice], [data-semantic-event-id]')",
            "['Form', form && window.TriptychSourceChoiceControls.dayFormLabel(form)]",
        ):
            self.assertIn(token, source)
        self.assertIn(
            "if (readable.length > 1 && runtime.result && runtime.result.resolved &&",
            text(DATE_CONTROLS_JS),
        )
        for token in ("section.dataset.unresolvedChoice = choice.id", "section.tabIndex = -1",
                      "const fieldset = T.el('fieldset')", "fieldset.appendChild(dayChoiceOptions(T,",
                      "button.type = 'button'", "button.dataset.choiceOption = one.id",
                      "button.addEventListener('click', function () { choose(one.id); });"):
            self.assertIn(token, text(DATE_CONTROLS_JS))
        self.assertIn("'No default selected'", source)
        choice_gate = source.index("if (primaryDayChoice(result, branch))")
        render_gate = source.index("if (!result.resolved)", choice_gate)
        self.assertLess(choice_gate, render_gate)

    def test_choice_dom_uses_only_authored_ids_and_submits_explicit_state(self) -> None:
        run = subprocess.run(
            ["node", "-e", CHOICE_NODE], cwd=ROOT, text=True,
            capture_output=True, check=False,
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        value = json.loads(run.stdout)
        self.assertIn("proper-form-choice", value["proper"]["className"])
        self.assertEqual(value["proper"]["tabIndex"], -1)
        self.assertEqual(value["proper"]["headingId"], "proper-form-choice")
        self.assertEqual(value["proper"]["optionIds"], ["night", "day"])
        self.assertEqual(value["proper"]["types"], ["button", "button"])
        self.assertIn("At Night", value["proper"]["text"])
        self.assertIn("During the Day", value["proper"]["text"])
        self.assertEqual(value["proper"]["navigatedBeforeChoice"], 0)
        self.assertEqual(value["proper"]["preselected"], 0)
        self.assertEqual(value["proper"]["navigatedByOnePress"], 1)
        self.assertEqual(value["proper"]["navigation"]["updates"], {
            "mass": "authored-mass", "form": "day", "location": None,
        })
        self.assertCountEqual(value["proper"]["navigation"]["removals"], ["translation-witness", "location"])
        self.assertEqual(value["calendar"]["headingId"], "calendar-formulary-choice")
        self.assertEqual(value["calendar"]["optionIds"], ["saint", "feria"])
        self.assertEqual(value["calendar"]["navigation"]["updates"], {
            "mass": "saint", "form": None, "location": None,
        })
        self.assertIn("internal main form", value["mainError"])
        self.assertIn("do not match", value["mismatchError"])

    def test_day_history_coalesces_events_and_preserves_semantic_location(self) -> None:
        source = text(DAY_JS)
        for token in (
            "Object.assign({}, history.state || {}, { dayReaderLocation: currentLocation })",
            "updates.location = navigation.location && navigation.location.kind === 'event'",
            "dayReaderLocation: runtime.pendingLocation",
            "function scheduleHistoryRender()",
            "if (historyRenderTimer !== null) return",
            "window.addEventListener('popstate'",
            "window.addEventListener('hashchange'",
            "readerShell.restoreSemanticLocation(held.location)",
        ):
            self.assertIn(token, source)

    def test_superseded_async_renders_cannot_mutate_current_output(self) -> None:
        source = text(DAY_JS)
        self.assertIn(
            "async function buildResultDocument(result, structure, branch, renderContext, isCurrent)",
            source,
        )
        self.assertIn("if (!isCurrent()) return false", source)
        self.assertIn("function () { return serial === runtime.serial; }", source)
        self.assertIn("if (!row || serial !== runtime.serial) return", source)
        catch = source.index("} catch (error) {", source.index("async function renderCandidate"))
        failure = source.index("renderFailure([{ code: 'candidate-load'", catch)
        self.assertIn("if (serial !== runtime.serial) return", source[catch:failure])

    def test_weekday_and_details_are_human_facing_with_direct_links(self) -> None:
        source = text(DAY_JS)
        self.assertIn("sunday: 'Sunday'", source)
        self.assertIn("WEEKDAY_NAMES[weekday]", source)
        self.assertNotIn("WEEKDAYS[weekday]", source)
        self.assertNotIn("Available source identities", source)
        self.assertNotIn("hook.kind + ': '", source)
        self.assertNotIn("source-identifier', hook", source)
        self.assertIn("{ label: 'Browse the Propers', href: 'index.html' }", source)
        self.assertIn("detailsElsewhere(T,", source)
        shared = text(DATE_CONTROLS_JS)
        self.assertIn("detailsLinkSection(T, 'Elsewhere in Triptych'", shared)
        self.assertIn("{ label: 'The Code, Canon by Canon', href: '../law/' }", shared)
        self.assertIn("{ label: 'Every Document', href: '../texts/' }", shared)

    def test_held_weekday_readings_have_a_scoped_heading_without_settling_orations(self) -> None:
        script = r"""
const readProduct = file => require(require('path').join(root, 'tools/tests/_product_data.cjs')).readProductJSON(root, file);

const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=process.argv[1],source=fs.readFileSync(process.argv[2],'utf8');
const begin=source.indexOf('  function resultHeading('),end=source.indexOf('  function commitResultDocument(',begin);
assert(begin>=0&&end>begin,'readable-course heading owner is present');
const heading=eval('('+source.slice(begin,end).trim()+')');
const read=relative=>readProduct(relative);
const C=require(path.join(root,'src/web/browser/liturgy/reader-state.js'));
const A=require(path.join(root,'src/web/browser/liturgy/reader-state-adapters.js'));
const M=require(path.join(root,'src/web/browser/liturgy/assembly-model.js'));
const structure=read('src/web/data/structure/propers/postconciliar.json');
const year=read('src/web/data/structure/calendar/postconciliar/2026.json');
const rubrics=read('src/web/data/structure/rubrics/postconciliar.json');
let cases=0,negatives=0,settled=0;
for(const [date,key,name]of [
 ['2026-10-20','ot-29-tuesday','Tuesday of the Twenty-ninth Week in Ordinary Time'],
 ['2026-10-21','ot-29-wednesday','Wednesday of the Twenty-ninth Week in Ordinary Time']]){
 const derived=M.derive({date,year,rubrics}),branch=derived.options[0];
 assert.equal(derived.options.length,1);assert.equal(branch.winner,null);
 assert.deepEqual(branch.unsettled.map(row=>row.scope),['oration-owner']);
 const context=A.validationContext({entrance:'day',bibles:read('src/web/data/bibles.json'),
  properIndex:read('src/web/data/structure/propers/index.json'),rubricsIndex:read('src/web/data/structure/rubrics/index.json'),
  ordinaryIndex:{calendars:[]},structures:{postconciliar:structure},ordinaries:{},derived});
 const normalized=C.normalizeLegacy(C.parseLegacy('day','#'+new URLSearchParams({date,missal:'postconciliar',bible:'douay-rheims',orations:'en',mode:'read'})),{context});
 assert(normalized.ok,JSON.stringify(normalized.errors));
 const result=A.adaptDay({request:normalized.state,derived,structure,ordinary:null});
 assert.equal(result.resolved.formulary,key);assert.equal(result.resolved.standing,'unresolved');
 assert.equal(result.events.length,4);assert(result.events.every(event=>event.selected.kind==='scripture'));
 const row={result,branch},before=JSON.stringify({row,structure});
 const shown=heading(row,structure);assert.equal(shown.before+shown.name,'Readings for '+name);
 assert.equal(JSON.stringify({row,structure}),before,'heading cannot alter source/assembly/standing');cases++;
 for(const mutate of [
  r=>{r.result.resolved.formulary='not-held';},
  r=>{r.result.resolved.standing='said';},
  r=>{r.branch.readable[0].key='other-course';},
  r=>{r.branch.readable.push({...r.branch.readable[0]});},
  r=>{r.branch.readable[0].state='said';},
  r=>{r.branch.unsettled=[];},
  r=>{r.branch.unsettled.push({scope:'other-uncertainty'});},
  r=>{delete r.branch.winner;},
  r=>{r.branch.winner=false;},
  r=>{r.branch.settled=true;},
  r=>{delete r.branch.settled;},
  r=>{r.branch.choice={among:[{id:'other'}]};},
  r=>{r.branch.massChoices=[{id:'other'}];}
 ]){const candidate=structuredClone(row);mutate(candidate);assert.equal(heading(candidate,structure),'No day is settled here');negatives++;}
 const winner=structuredClone(row);winner.branch.winner={name:'Settled source celebration'};
 assert.equal(heading(winner,structure).name,'Settled source celebration');settled++;
}
console.log(JSON.stringify({cases,negatives,settled}));
"""
        run = subprocess.run(
            ["node", "-e", script, str(ROOT), str(DAY_JS)], cwd=ROOT,
            text=True, capture_output=True, check=False,
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        self.assertEqual(json.loads(run.stdout), {"cases": 2, "negatives": 26, "settled": 2})
        instrument = text(LITURGY / "reader-instrument.css")
        self.assertIn(
            ".reader-instrument .reader-document .cycle-name + .unit-claim {\n"
            "  margin-top: 0.35rem;\n}", instrument,
        )

    def test_complete_notice_and_machine_envelope_boundaries_are_encoded(self) -> None:
        source = text(DAY_JS)
        self.assertIn("row.completeness === 'complete'", source)
        self.assertIn("coverageNotice.hidden = !notice", source)
        self.assertNotIn("No blocking notices", source)
        self.assertNotIn("bound M1 state", source)
        self.assertNotIn("JSON.stringify(runtime", source)
        self.assertNotIn("JSON.stringify(normalized", source)

    def test_responsive_print_and_modal_rules_are_present(self) -> None:
        shell = text(SHELL_CSS)
        candidate = text(DAY_CSS)
        instrument = text(LITURGY / "reader-instrument.css")
        self.assertIn("--reader-shell-height: 3.65rem", shell)
        self.assertIn("env(safe-area-inset-bottom", shell)
        self.assertIn("@media (prefers-reduced-motion: reduce)", shell)
        self.assertIn("@media (forced-colors: active)", shell)
        self.assertIn("@media (max-width: 25rem)", shell)
        self.assertIn("overflow-x: hidden", shell)
        self.assertIn("@media print", shell)
        self.assertIn(".reader-actions, .reader-surface { display: none !important; }", shell)
        self.assertIn(".candidate-flag { display: none !important; }", candidate)
        self.assertIn("break-inside: avoid", candidate)
        self.assertIn("container: reader-shell / inline-size", instrument)
        self.assertIn("@container reader-shell (max-width: 18rem)", instrument)
        self.assertIn("grid-template-columns: repeat(2, minmax(0, 1fr))", instrument)

    def test_accepted_shell_and_visual_oracle_hashes_are_current(self) -> None:
        bindings = subprocess.run(
            [str(ROOT / "tools/tpt"), "release-bindings", "status"],
            cwd=ROOT,
            text=True,
            capture_output=True,
        )
        self.assertEqual(
            bindings.returncode,
            0,
            bindings.stdout + bindings.stderr,
        )
        for path, expected in FROZEN_SOURCE_HASHES.items():
            source = (ROOT / path).read_bytes()
            if Path(path).name in {"reader-visual-reset-day.html", "reader-visual-reset-propers.html"}:
                # The roadmap records this dependency-only source-choice repair.
                # Every original oracle byte remains pinned after its removal.
                dependency = b'<script src="source-choice-controls.js"></script>\n'
                self.assertEqual(source.count(dependency), 1, path)
                self.assertIn(dependency + b'<script src="reader-shell.js"></script>', source, path)
                source = source.replace(dependency, b"", 1)
                # 2026-11-13: the missal-reader branch (2927f34b6e, dc9e7e97b3)
                # adds two required adapter dependencies; subtract them the
                # same way so the original oracle bytes stay pinned.
                dependency = (
                    b'<script src="oration-conclusions.js"></script>\n'
                    b'<script src="source-local-actor-sequences.js"></script>\n'
                )
                self.assertEqual(source.count(dependency), 1, path)
                self.assertIn(dependency + b'<script src="reader-state-adapters.js"></script>', source, path)
                source = source.replace(dependency, b"", 1)
            if Path(path).name == "reader-visual-reset.css":
                # 2026-11-23: the oracle takes its three type families from the
                # site's shared sheet (2361a7d58e).
                for shared, own in (
                    (b"var(--serif)", b'Charter, "Bitstream Charter", "Iowan Old Style", Baskerville, Georgia, serif'),
                    (b"var(--sans)", b'Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif'),
                    (b"var(--mono)", b"ui-monospace, SFMono-Regular, Consolas, monospace"),
                ):
                    self.assertEqual(source.count(shared), 1, path)
                    source = source.replace(shared, own, 1)
            actual = hashlib.sha256(source).hexdigest()
            self.assertEqual(actual, expected, path)
        public_renderer = text(LITURGY / "day.js")
        self.assertIn("window.TriptychOrdinaryRenderer", public_renderer)
        self.assertIn("renderSemanticFrame", public_renderer)
        # It only presents: loading it starts no page of its own.
        for start in ("getElementById", "DOMContentLoaded", "window.location"):
            self.assertNotIn(start, public_renderer)

    def test_live_routes_expose_source_owned_locus_and_current_map_hooks(self) -> None:
        for page in (LITURGY / "day.html", HTML):
            self.assertEqual(text(page).count("data-reader-locus"), 3)
        shell = text(SHELL_JS)
        day = text(DAY_JS)
        self.assertIn("function currentLocus()", shell)
        self.assertIn("function centerCurrentContents(surface)", shell)
        self.assertIn("data-reader-locus-major", shell)
        self.assertIn("node.dataset.readerLocusMajor = major", day)
        self.assertIn("event.seat && event.seat.anchor", day)
        self.assertNotIn("aria-live", shell)

    def test_candidate_does_not_leak_fixture_or_discovery_records(self) -> None:
        sentinels = ("synthetic-cycle-order", "candidate-contract-only")
        for path in (browser_data_root(ROOT)).rglob("*.json"):
            payload = text(path)
            for sentinel in sentinels:
                self.assertNotIn(sentinel, payload, path.as_posix())
        # Pruned rather than filtered: `ROOT.rglob("*.html")` walks the whole
        # repository including `.git`, whose object store is most of the files
        # in it, and then discards those paths one at a time. Exclude build and
        # scratch output as well: neither is a published source, and a browser
        # profile or downloaded witness may contain binary or unrelated HTML.
        for directory, dirnames, filenames in os.walk(ROOT):
            dirnames[:] = [
                name for name in dirnames if name not in {".git", "build", ".scratch"}
            ]
            for filename in filenames:
                if not filename.endswith(".html"):
                    continue
                path = Path(directory) / filename
                if path == HTML:
                    continue
                self.assertNotIn("day-reader.html", text(path), path.as_posix())

    def test_promised_deliverable_records_the_accepted_m3_day_slice(self) -> None:
        with (ROOT / "promised-deliverables.toml").open("rb") as handle:
            ledger = tomllib.load(handle)
        rows = [
            row for row in ledger["deliverables"]
            if row["id"] == "liturgy-day-reader-shell-m3-candidate-2026-08-04"
        ]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["state"], "complete")
        self.assertEqual(rows[0]["owner"], "src/web/browser/liturgy/day-reader.html")
        self.assertEqual(
            {requirement["status"] for requirement in rows[0]["requirements"]},
            {"pass"},
        )
        candidate = [
            row for row in ledger["deliverables"]
            if row["id"] == "liturgy-day-missal-w3-candidate-2026-08-05"
        ]
        self.assertEqual(len(candidate), 1)
        self.assertEqual(candidate[0]["state"], "complete")

    def test_reader_size_remains_bounded_after_compatibility_closure(self) -> None:
        # The production shell has gained semantic Contents, focus restoration,
        # and print behavior since the frozen prototype. Its tracked 17,334 B
        # already exceeded the old quarter-prototype ratio before C6.
        # 2026-12-29: Spanish masthead return context and quiet Details legal
        # links (About, Licensing, Third-party material, Feedback) grew the
        # shell from 15,894 B to ~19.1 KB; keep a concrete 20 KiB ceiling.
        self.assertLess(SHELL_JS.stat().st_size, 20 * 1024)
        # Atomic Proper choices and honest non-full Missal frames add production
        # rendering contracts here. C2 claim-local truth (2026-10-19) adds the
        # recension caveat, the selected-outcome report and Contents locations;
        # C6 moved resolved Read loading into bounded helpers while preserving
        # this concrete 124 KiB controller budget.
        # 2026-11-13: the missal-reader branch (2927f34b6e, dc9e7e97b3) grew the
        # controller from 123,723 B to 134,016 B with new Day responsibilities:
        # the explicit weekday prayer-source choice (`oration-mass`) and the
        # Dedication-anniversary location attestation controls (~6.6 KB),
        # their load-time selection and scope-change clearing (~2.2 KB),
        # source-authored Day choice offers (~0.6 KB), and Roman 1962
        # proper-rite Ordinary loading, cross-owner Proper lookup, rubrics and
        # sourced-conclusion pass-through (~0.9 KB). Reconciled with main's
        # indexed Day loading the controller is 135,611 B. Keep a concrete
        # 136 KiB ceiling. The page that offers several Masses is drawn beside
        # the other choices in source-choice-controls.js.
        self.assertLess(DAY_JS.stat().st_size, 136 * 1024)

    def test_chromium_evidence_distinguishes_commit_from_visual_settlement(self) -> None:
        harness = text(ROOT / "tools/tests/day_reader_integration_browser.mjs")
        commit = harness.index("async function waitForCommittedRender")
        settlement = harness.index("return waitForVisualSettlement", commit)
        self.assertGreater(settlement, commit)
        self.assertIn("window.dayReaderDebug.committedRender.generation >", harness[commit:settlement])
        self.assertIn("semanticTargetRect", harness)
        self.assertIn("stableFramesObserved", harness)
        self.assertIn("expectedSemanticEventId", harness)


if __name__ == "__main__":
    unittest.main()
