"""Regression tests for Missal Timeline UI elegance, SVG legibility, navigation clarity, and accessibility."""
from __future__ import annotations

import functools
import http.server
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools.tests._product_data import browser_data_root

NODE = shutil.which("node")
BROWSER = ROOT / "src/web/browser"
HISTORY_HTML = BROWSER / "history/index.html"
HISTORY_JS = BROWSER / "history/history.js"
HISTORY_CSS = BROWSER / "history/history.css"
MASS_JS = BROWSER / "history/mass.js"
MASS_CSS = BROWSER / "history/mass.css"


def run_node(script: str, payload: dict) -> dict:
    run = subprocess.run(
        [NODE, "-e", script],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        cwd=ROOT,
        timeout=30,
    )
    if run.returncode != 0:
        raise AssertionError(f"node failed ({run.returncode}):\nSTDOUT:\n{run.stdout}\nSTDERR:\n{run.stderr}")
    return json.loads(run.stdout)


class HistoryCssEleganceAndPrintTests(unittest.TestCase):
    def test_no_nonstandard_650_weight_or_px_width_media_queries(self):
        for path in (HISTORY_CSS, MASS_CSS):
            css = path.read_text(encoding="utf-8")
            with self.subTest(stylesheet=path.name):
                self.assertNotRegex(css, r"font-weight\s*:\s*650\b")
                self.assertNotRegex(css, r"@media[^{]*\((?:min|max)-width\s*:\s*\d+px\)")

    def test_contrast_and_inactive_track_polish(self):
        for path in (HISTORY_CSS, MASS_CSS, HISTORY_JS):
            text = path.read_text(encoding="utf-8")
            with self.subTest(file=path.name):
                self.assertNotIn("#7a6f63", text.lower())
        mass_css = MASS_CSS.read_text(encoding="utf-8")
        self.assertIn(".mass-where i {", mass_css)
        self.assertNotIn("background: #ddd4c5", mass_css)
        self.assertIn("pointer-events: auto", mass_css)

    def test_print_landscape_is_scoped_to_named_page_for_wide_views(self):
        for path in (HISTORY_CSS, MASS_CSS):
            css = path.read_text(encoding="utf-8")
            with self.subTest(stylesheet=path.name):
                self.assertNotRegex(css, r"@page\s*\{\s*size\s*:\s*A4\s+landscape")
                self.assertRegex(css, r"@page\s+landscape\s*\{\s*size\s*:\s*A4\s+landscape")
                self.assertIn("page: landscape;", css)

    def test_timeline_chart_removes_cramped_scroll_trap_and_raises_micro_controls(self):
        css = HISTORY_CSS.read_text(encoding="utf-8")
        self.assertNotIn("max-height: min(68vh, 620px)", css)
        # Verify overview narrow-screen fallback below 48rem
        self.assertRegex(
            css,
            r"@media\s*\(max-width:\s*48rem\)\s*\{\s*\.network-viewport\s*\{\s*display:\s*none;\s*\}\s*\.overview-network-fallback\s*\{\s*display:\s*block;\s*\}\s*\}",
        )
        # Study view bar present in markup with no hardcoded aria-current
        html = HISTORY_HTML.read_text(encoding="utf-8")
        self.assertIn('id="history-study-bar"', html)
        self.assertIn('id="timeline-controls-disclosure"', html)
        self.assertNotIn('aria-current="page"', html)


REPLAY_HARNESS = r"""
const fs = require('node:fs');
const vm = require('node:vm');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const nodes = new Map();
const docListeners = {};
const winListeners = {};
class Element {
  constructor(tag, text = '') {
    this.tagName = tag; this.children = []; this.attrs = {}; this.events = {};
    this._text = text; this.hidden = false; this.disabled = false; this.value = '';
    this.open = false; this.tabIndex = undefined;
    this.style = { setProperty(k, v) { this[k] = v; } }; this.dataset = {};
    this.classList = {
      add: name => { this.className = ((this.className || '') + ' ' + name).trim(); },
      remove: name => { this.className = (this.className || '').split(/\s+/).filter(c => c && c !== name).join(' '); },
      contains: name => (this.className || '').split(/\s+/).includes(name),
    };
  }
  getBoundingClientRect() { return { left: 40, top: 40, right: 120, bottom: 70, width: 80, height: 30 }; }
  get offsetWidth() { return 180; }
  get offsetHeight() { return 40; }
  set id(id) { this._id = id; if (id) nodes.set(id, this); }
  get id() { return this._id; }
  set textContent(text) { this._text = String(text); this.children = []; }
  get textContent() { return this._text + this.children.map(n => n.textContent).join(''); }
  get childNodes() { return this.children; }
  appendChild(child) { child.parent = this; this.children.push(child); return child; }
  append(...kids) {
    for (const k of kids) {
      if (k === null || k === undefined || k === false || k === '') continue;
      if (typeof k === 'string') this.appendChild(new Element('#text', k));
      else this.appendChild(k);
    }
  }
  replaceChildren(...kids) { this.children = []; this._text = ''; this.append(...kids); }
  setAttribute(k, v) {
    this.attrs[k] = String(v);
    if (k === 'class') this.className = String(v);
    if (k === 'href') this.href = String(v);
    if (k === 'tabindex') this.tabIndex = Number(v);
    if (k.startsWith('data-')) this.dataset[k.slice(5).replace(/-([a-z])/g, (_, c) => c.toUpperCase())] = String(v);
  }
  getAttribute(k) { return Object.hasOwn(this.attrs, k) ? this.attrs[k] : null; }
  removeAttribute(k) { delete this.attrs[k]; }
  addEventListener(k, fn) {
    const prev = this.events[k];
    this.events[k] = prev ? event => { prev(event); return fn(event); } : fn;
  }
  contains(other) { return other === this || this.children.some(c => c.contains(other)); }
  remove() { if (this.parent) this.parent.children = this.parent.children.filter(n => n !== this); }
  focus() {
    document.activeElement = this;
    if (this.events.focus) this.events.focus({ currentTarget: this, target: this });
  }
  scrollIntoView() {}
  querySelector(sel) { return this.querySelectorAll(sel)[0] || null; }
  querySelectorAll(sel) {
    const out = [];
    const walk = n => {
      for (const c of n.children) {
        if ((sel === '[data-k]' && Object.hasOwn(c.attrs, 'data-k')) ||
            (sel === 'td > button' && c.tagName === 'button') ||
            (sel === 'td > button[tabindex="0"]' && c.tagName === 'button' && c.tabIndex === 0) ||
            (sel === 'a[data-continuation-bundle]' && c.tagName === 'a' && Object.hasOwn(c.attrs, 'data-continuation-bundle')) ||
            (sel === '[aria-current]' && Object.hasOwn(c.attrs, 'aria-current'))) out.push(c);
        walk(c);
      }
    };
    walk(this);
    return out;
  }
}
const html = fs.readFileSync(input.page, 'utf8');
for (const id of html.matchAll(/id="([^"]+)"/g)) { const e = new Element('div'); e.id = id[1]; }
const body = new Element('body'); body.id = 'body';
const document = {
  body,
  documentElement: { style: {} },
  title: 'How the Mass changed',
  getElementById: id => nodes.get(id) || null,
  createElement: tag => new Element(tag),
  createElementNS: (_, tag) => new Element(tag),
  createTextNode: text => new Element('#text', text),
  querySelectorAll: sel => body.querySelectorAll(sel),
  addEventListener(type, fn) { (docListeners[type] = docListeners[type] || []).push(fn); },
  activeElement: null,
};
const location = {
  search: input.search || '',
  hash: input.hash || '',
  pathname: '/history/',
  href: 'http://127.0.0.1/history/' + (input.search || '') + (input.hash || ''),
};
const Triptych = {
  stationKind: { PROMULGATED: 'promulgated', PRINTED: 'printed', UNSTATED: 'unstated',
    stated: ss => ss.every(s => s.station_kind), of: s => s.station_kind || 'unstated' },
  dataRoot: '../browse',
  dataPath: p => '../browse/' + p,
  safeHref: u => u,
  el(tag, cls, text) { const e = new Element(tag, text || ''); if (cls) e.className = cls; return e; },
  clear(node) { node.textContent = ''; },
  fillSelect(select, items) {
    select.children = [];
    for (const item of items) { const o = new Element('option', item.label); o.value = item.value; select.appendChild(o); }
  },
  statusLine() {}, setInlineNotice() {}, doneBootstrapping() {},
  readHash: () => new URLSearchParams(location.hash.replace(/^#/, '')),
  writeHash(pairs) {
    const kept = pairs.filter(p => p[1] !== '' && p[1] !== null && p[1] !== undefined);
    location.hash = kept.length ? '#' + new URLSearchParams(kept).toString() : '';
  },
  replaceHash(pairs) {
    const kept = pairs.filter(p => p[1] !== '' && p[1] !== null && p[1] !== undefined);
    location.hash = kept.length ? '#' + new URLSearchParams(kept).toString() : '';
  },
  onHashChange() {},
  loadJSON(path) {
    if (input.files && Object.hasOwn(input.files, path)) {
      return Promise.resolve(JSON.parse(JSON.stringify(input.files[path])));
    }
    const err = new Error(path + ' was not found (404)');
    err.name = 'NotFound';
    return Promise.reject(err);
  },
};
const windowObj = {
  Triptych, location, innerWidth: 1440, scrollX: 0, scrollY: 0,
  addEventListener(type, fn) { (winListeners[type] = winListeners[type] || []).push(fn); },
  matchMedia: () => ({ matches: false }),
  getComputedStyle: () => ({ fontSize: '16px', fontFamily: 'serif' }),
  console: { error() {}, warn() {}, log() {} },
};
const ctx = vm.createContext({
  window: windowObj, document, URL, URLSearchParams, console: windowObj.console,
  setTimeout, clearTimeout,
});
if (input.loadMass) vm.runInContext(fs.readFileSync(input.massScript, 'utf8'), ctx);
if (input.loadHistory) vm.runInContext(fs.readFileSync(input.historyScript, 'utf8'), ctx);
const all = n => n ? [n, ...n.children.flatMap(all)] : [];
const flush = () => new Promise(r => setImmediate(r));
(async () => {
  await flush(); await flush(); await flush();
  const extra = {};
  for (const act of input.actions || []) {
    if (act.do === 'click-bundle') {
      const chip = all(nodes.get('timeline-chart')).find(n => n.tagName === 'a' && Object.hasOwn(n.attrs, 'data-continuation-bundle'));
      extra.bundleId = chip ? chip.id : null;
      if (chip && chip.events.click) chip.events.click({ preventDefault() {} });
      await flush();
      extra.bundleDetailText = nodes.get('timeline-detail').textContent;
      extra.bundleItemCount = all(nodes.get('timeline-detail')).filter(n => (n.className || '').includes('bundle-continuation-item')).length;
    } else if (act.do === 'click-detail-back') {
      const btn = all(nodes.get('timeline-detail')).find(n => n.tagName === 'button');
      if (btn && btn.events.click) btn.events.click({ preventDefault() {} });
      await flush();
      extra.afterBackFocusId = document.activeElement ? document.activeElement.id : null;
    } else if (act.do === 'focus-mass-cell-and-escape') {
      const table = all(nodes.get('mass')).find(n => n.tagName === 'table');
      const partsRow = all(table).find(n => (n.className || '').includes('mass-parts'));
      const partBtns = all(partsRow).filter(n => n.tagName === 'button');
      extra.partBtnCount = partBtns.length;
      extra.unfocusablePartBtns = partBtns.filter(b => b.attrs.tabindex === '-1' || b.tabIndex === -1).length;
      const cellBtn = all(table).find(n => n.tagName === 'button' && Object.hasOwn(n.attrs, 'data-k') && n.attrs['data-k'].includes('.'));
      cellBtn.focus();
      const tipBefore = all(body).find(n => (n.className || '').includes('mass-tip'));
      extra.tipShownOnFocus = Boolean(tipBefore);
      extra.tipRole = tipBefore ? tipBefore.attrs.role : null;
      (docListeners.keydown || []).forEach(fn => fn({ key: 'Escape' }));
      extra.tipAfterEscape = Boolean(all(body).find(n => (n.className || '').includes('mass-tip')));
    } else if (act.do === 'select-comp-group') {
      const sel = nodes.get('catalogue-comparison-group');
      extra.hasSelect = Boolean(sel);
      extra.chipCount = all(nodes.get('catalogue-comparison-filter')).filter(n => (n.className || '').includes('cat-comp-chip')).length;
      if (sel) {
        sel.value = act.value;
        sel.events.change({ target: sel });
        await flush();
      }
      extra.visibleCompCount = all(nodes.get('catalogue-comparison-list')).filter(n => (n.className || '').includes('cat-comp-item') && !n.hidden).length;
      extra.hashAfterFilter = location.hash;
    }
  }
  const chartEls = all(nodes.get('timeline-chart'));
  const transitionAnchors = chartEls.filter(n => n.tagName === 'a' && (n.attrs.href || '').includes('transition='));
  const edgePaths = chartEls.filter(n => n.tagName === 'path' && Object.hasOwn(n.attrs, 'data-transition'));
  const bundleChips = chartEls.filter(n => n.tagName === 'a' && Object.hasOwn(n.attrs, 'data-continuation-bundle'));
  const studyBar = nodes.get('history-study-bar');
  const studyLinks = ['history-study-timeline-link', 'history-study-overview-link', 'history-study-catalogue-link', 'history-study-map-link'].map(id => {
    const n = nodes.get(id);
    return { id, href: n ? (n.href || null) : null, ariaCurrent: n ? n.getAttribute('aria-current') : null };
  });
  const overviewFallback = all(nodes.get('overview-network')).find(n => (n.className || '').includes('overview-network-fallback'));
  process.stdout.write(JSON.stringify({
    extra,
    studyBarHidden: studyBar ? studyBar.hidden : null,
    studyLinks,
    transitionAnchorCount: transitionAnchors.length,
    edgePathCount: edgePaths.length,
    bundleChips: bundleChips.map(c => ({ id: c.id, bundle: c.attrs['data-continuation-bundle'], text: c.textContent })),
    hasOverviewFallback: Boolean(overviewFallback),
    overviewFallbackText: overviewFallback ? overviewFallback.textContent : '',
  }));
})();
"""


def hub_stage_doc():
    ev = [{"source_id": "src1", "locus": "p. 1", "claim": "Claim."}]
    make_stage = lambda sid, tid, label, yr: {
        "id": sid, "tradition_id": tid, "label": label, "date_label": str(yr),
        "start_year": yr, "end_year": yr, "date_kind": "publication", "status": "documented",
        "scope": "Scope.", "components": ["canon"], "witness_ids": [], "witness_label": label,
        "summary": label, "text_coverage": "not-transcribed", "evidence": ev,
        "limitations": "Limits.", "reception": "Reception.",
    }
    make_tr = lambda tid, fr, to, summary: {
        "id": tid, "from_stage": fr, "to_stage": to, "kind": "revision", "status": "documented",
        "evidence_level": "primary-description", "historical_parentage": "established",
        "git_ancestry": False, "text_inheritance": False, "summary": summary,
        "limitations": "Limits.", "components": ["canon"], "comparison_ids": [],
        "evidence": ev, "changes": [],
    }
    return {
        "schema": "triptych-eucharistic-stage-history/v1",
        "scope_ref": "fixture",
        "counts": {"entries": 0, "relationships": 0},
        "entries": [],
        "comparisons": [],
        "stage_history": {
            "schema": "triptych-eucharistic-stages/v1",
            "default_tradition_id": "roman",
            "traditions": [
                {"id": "roman", "label": "Roman Missal", "scope": "Roman.", "coverage_note": "Note."},
                {"id": "ext-a", "label": "External Use A", "scope": "Ext A.", "coverage_note": "Note."},
                {"id": "ext-b", "label": "External Use B", "scope": "Ext B.", "coverage_note": "Note."},
            ],
            "sources": [{"id": "src1", "title": "Book", "url": "https://example.org/b",
                         "kind": "primary-book", "inspection": "Read.", "status": "inspected", "limitations": "L."}],
            "stages": [
                make_stage("hub-1570", "roman", "Pius V 1570", 1570),
                make_stage("rom-1604", "roman", "Clement VIII 1604", 1604),
                make_stage("ext-1580", "ext-a", "Use A 1580", 1580),
                make_stage("ext-1590", "ext-a", "Use A 1590", 1590),
                make_stage("ext-1610", "ext-b", "Use B 1610", 1610),
                make_stage("ext-1620", "ext-b", "Use B 1620", 1620),
            ],
            "transitions": [
                make_tr("tr-in-window", "hub-1570", "rom-1604", "In-window Roman revision"),
                make_tr("tr-out-1", "hub-1570", "ext-1580", "Ext revision 1"),
                make_tr("tr-out-2", "hub-1570", "ext-1590", "Ext revision 2"),
                make_tr("tr-out-3", "hub-1570", "ext-1610", "Ext revision 3"),
                make_tr("tr-out-4", "hub-1570", "ext-1620", "Ext revision 4"),
            ],
            "gaps": [],
        },
    }


@unittest.skipIf(NODE is None, "node is not installed")
class HistoryEleganceReplayTests(unittest.TestCase):
    def drive(self, **options):
        payload = {
            "page": str(HISTORY_HTML),
            "historyScript": str(HISTORY_JS),
            "massScript": str(MASS_JS),
            "loadHistory": True,
            "loadMass": False,
        }
        payload.update(options)
        return run_node(REPLAY_HARNESS, payload)

    def test_hub_continuations_bundle_cleanly_with_single_tab_stop_per_transition(self):
        doc = hub_stage_doc()
        got = self.drive(
            search="?view=timeline&data=fixture",
            files={
                "structure/act-history/index.json": {"stage_history_path": "stage-history.json"},
                "structure/act-history/stage-history.json": doc,
            },
            actions=[{"do": "click-bundle"}, {"do": "click-detail-back"}],
        )
        # 4 outgoing external transitions bundled into 1 chip; only 1 in-window edge drawn!
        self.assertEqual(got["edgePathCount"], 1)
        self.assertEqual(got["transitionAnchorCount"], 1, "expected exactly 1 focusable <a> per transition")
        self.assertEqual(len(got["bundleChips"]), 1)
        self.assertIn("+4 outside view", got["bundleChips"][0]["text"])
        self.assertEqual(got["extra"]["bundleItemCount"], 4)
        self.assertIn("Ext revision 1", got["extra"]["bundleDetailText"])
        self.assertIn("Ext revision 4", got["extra"]["bundleDetailText"])
        self.assertEqual(got["extra"]["afterBackFocusId"], got["extra"]["bundleId"])
        # Active study-view indicator bar visible with exact aria-current and ?data=fixture preserved
        self.assertFalse(got["studyBarHidden"])
        active = [l for l in got["studyLinks"] if l["ariaCurrent"] == "page"]
        self.assertEqual([l["id"] for l in active], ["history-study-timeline-link"])
        self.assertIn("data=fixture", active[0]["href"])

    def test_deep_linked_external_transition_stays_individually_focusable(self):
        doc = hub_stage_doc()
        got = self.drive(
            search="?view=timeline",
            hash="#tradition=roman&transition=tr-out-2",
            files={
                "structure/act-history/index.json": {"stage_history_path": "stage-history.json"},
                "structure/act-history/stage-history.json": doc,
            },
        )
        # 1 in-window + 1 deep-linked external edge drawn; remaining 3 external edges stay bundled!
        self.assertEqual(got["edgePathCount"], 2)
        self.assertEqual(got["transitionAnchorCount"], 2)
        self.assertEqual(len(got["bundleChips"]), 1)
        self.assertIn("+3 outside view", got["bundleChips"][0]["text"])

    def test_catalogue_comparison_filter_uses_compact_select_and_overview_emits_fallback(self):
        cat = {
            "schema": "triptych-eucharistic-history/v1",
            "entries": [
                {"id": "r1", "family": "roman", "title": "Roman 1570", "date_label": "1570", "chronology": None,
                 "record_kind": "printed-witness", "evidence_status": "candidate", "text_status": "not-transcribed",
                 "acquisition_status": "scan-held", "substantive_status": "unestablished",
                 "origin": {"inventory": "i", "table": "t", "id": "r1"}, "sources": [], "links": [],
                 "source_record": {}, "act_ref": None, "presentation_group": {"id": "roman", "label": "Roman Missal"}},
                {"id": "d1", "family": "dom", "title": "Dominican 1500", "date_label": "1500", "chronology": None,
                 "record_kind": "printed-witness", "evidence_status": "candidate", "text_status": "not-transcribed",
                 "acquisition_status": "scan-held", "substantive_status": "unestablished",
                 "origin": {"inventory": "i", "table": "t", "id": "d1"}, "sources": [], "links": [],
                 "source_record": {}, "act_ref": None, "presentation_group": {"id": "dom", "label": "Dominican Rite"}},
            ],
            "presentation_groups": [
                {"id": "roman", "label": "Roman Missal"},
                {"id": "dom", "label": "Dominican Rite"},
            ],
            "relationship_entities": [],
            "relationships": [{
                "id": "rel-1", "kind": "borrowing", "directed": True, "certainty": "sourced",
                "git_ancestry": False, "text_inheritance": False,
                "label": "Shared prayer", "from": "r1", "to": "d1",
                "scope": "Scope.", "basis": "Basis.", "limitations": "Limits.",
                "evidence": [{"source_id": "s1", "locus": "p. 1",
                              "source": {"title": "Study", "inspection_status": "inspected", "url": "https://example.org/s"}}],
                "comparison_links": [],
            }],
            "text_sets": [],
            "limitations": ["Limits."],
            "comparisons": [
                {"id": f"comp-{i}", "title": f"Comparison {i}", "projection_path": f"comparisons/comp-{i}.json",
                 "apparatus_caveat": "Caveat.",
                 "left": {"record_id": "r1" if i < 2 else "d1", "text_set": "a", "unit_ids": ["u1"]},
                 "right": {"record_id": "r1" if i < 2 else "d1", "text_set": "b", "unit_ids": ["u2"]}}
                for i in range(4)
            ],
        }
        got_cat = self.drive(
            search="?view=catalogue",
            files={
                "structure/act-history/index.json": {"catalogue_path": "catalogue.json"},
                "structure/act-history/catalogue.json": cat,
            },
            actions=[{"do": "select-comp-group", "value": "dom"}],
        )
        self.assertTrue(got_cat["extra"]["hasSelect"])
        self.assertEqual(got_cat["extra"]["chipCount"], 0)
        self.assertEqual(got_cat["extra"]["visibleCompCount"], 2)
        self.assertIn("group=dom", got_cat["extra"]["hashAfterFilter"])
        self.assertFalse(got_cat["studyBarHidden"])
        self.assertEqual([l["id"] for l in got_cat["studyLinks"] if l["ariaCurrent"] == "page"],
                         ["history-study-catalogue-link"])

        got_over = self.drive(
            search="?view=overview",
            files={
                "structure/act-history/index.json": {"catalogue_path": "catalogue.json"},
                "structure/act-history/catalogue.json": cat,
            },
        )
        self.assertTrue(got_over["hasOverviewFallback"])
        self.assertIn("Roman Missal", got_over["overviewFallbackText"])
        self.assertIn("Dominican Rite", got_over["overviewFallbackText"])
        self.assertIn("R01", got_over["overviewFallbackText"])
        self.assertEqual([l["id"] for l in got_over["studyLinks"] if l["ariaCurrent"] == "page"],
                         ["history-study-overview-link"])

    def test_mass_parts_buttons_are_focusable_and_mass_tip_responds_to_focus_and_escape(self):
        mass_parts_index = {
            "default_use": "roman",
            "states": [{"id": "added", "label": "Added"}],
            "uses": [{
                "id": "roman", "title": "Roman", "called": "the Roman Mass", "group": "Roman",
                "about": "About.", "open": "e1.creed", "path": "mass-parts/roman.json", "shelves": [],
            }],
        }
        roman_use = {
            "id": "roman", "title": "Roman", "called": "the Roman Mass",
            "parts": [
                {"id": "creed", "name": "Creed", "group": "Word"},
                {"id": "canon", "name": "Canon", "group": "Eucharist"},
            ],
            "events": [{
                "id": "e1", "date": "1014", "when": "1014", "title": "Creed added",
                "changes": [{"part": "creed", "state": "added", "says": "The Creed is sung.",
                             "basis": "act", "key": "act:roman/e1", "sources": []}],
            }],
            "unplaced": [], "life": [], "gaps": [],
        }
        got = self.drive(
            loadMass=True,
            search="?",
            files={
                "structure/act-history/index.json": {"mass_parts_path": "mass-parts.json"},
                "structure/act-history/mass-parts.json": mass_parts_index,
                "structure/act-history/mass-parts/roman.json": roman_use,
            },
            actions=[{"do": "focus-mass-cell-and-escape"}],
        )
        self.assertTrue(got["studyBarHidden"])
        self.assertEqual(got["extra"]["partBtnCount"], 2)
        self.assertEqual(got["extra"]["unfocusablePartBtns"], 0)
        self.assertTrue(got["extra"]["tipShownOnFocus"])
        self.assertEqual(got["extra"]["tipRole"], "tooltip")
        self.assertFalse(got["extra"]["tipAfterEscape"])


class HistoryBrowserEleganceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which("chromedriver") or not shutil.which("chromium"):
            raise unittest.SkipTest("Chromium and chromedriver are required")
        cls.data_root = browser_data_root(ROOT)
        if not (cls.data_root / "structure/act-history/index.json").is_file():
            raise unittest.SkipTest("Generated act-history browser data is required")
        scratch = ROOT / ".scratch/history-elegance-tests"
        scratch.mkdir(parents=True, exist_ok=True)
        cls._temp = tempfile.TemporaryDirectory(dir=scratch)
        cls.addClassCleanup(cls._temp.cleanup)
        out = Path(cls._temp.name)

        data_root = cls.data_root

        class Handler(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def translate_path(self, path):
                parsed = urllib.parse.urlsplit(path).path
                if parsed.startswith("/browse/"):
                    return str(data_root / parsed[len("/browse/"):])
                if parsed.startswith("/assets/"):
                    return str(ROOT / "release/public-alpha/assets" / parsed[len("/assets/"):])
                if parsed.startswith("/shared/"):
                    return str(BROWSER / "shared" / parsed[len("/shared/"):])
                if parsed.startswith("/history/"):
                    rel = parsed[len("/history/"):]
                    return str(BROWSER / "history" / ("index.html" if rel in ("", "index.html") else rel))
                return str(ROOT / parsed.lstrip("/"))

        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.addClassCleanup(cls.server.server_close)
        cls.addClassCleanup(cls.server.shutdown)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}/history/"

        tmp = out / "tmp"
        tmp.mkdir()
        cls.fd = os.open(tmp, os.O_RDONLY | os.O_DIRECTORY)
        cls.addClassCleanup(os.close, cls.fd)
        xdg = out / "xdg"
        xdg.mkdir()
        env = dict(os.environ, TMPDIR=f"/proc/{os.getpid()}/fd/{cls.fd}",
                   XDG_CONFIG_HOME=str(xdg), XDG_CACHE_HOME=str(xdg))
        cls.log = (out / "chromedriver.log").open("w")
        cls.addClassCleanup(cls.log.close)
        cls.driver = subprocess.Popen(
            ["/usr/bin/chromedriver", "--port=0"],
            stdout=cls.log, stderr=subprocess.STDOUT, env=env,
        )
        cls.addClassCleanup(cls._stop_driver)
        for _ in range(100):
            m = re.search(r"started successfully on port (\d+)", (out / "chromedriver.log").read_text())
            if m:
                cls.driver_url = f"http://127.0.0.1:{m.group(1)}"
                break
            time.sleep(0.05)
        else:
            raise RuntimeError("chromedriver did not report port")
        sess = cls._req("POST", "/session", {
            "capabilities": {
                "alwaysMatch": {
                    "browserName": "chrome",
                    "goog:chromeOptions": {
                        "binary": "/usr/bin/chromium",
                        "args": [
                            "--headless=new", "--no-sandbox", "--disable-dev-shm-usage",
                            "--disable-gpu", "--disable-crash-reporter",
                            "--window-size=1440,900", f"--user-data-dir={out / 'profile'}",
                        ],
                    },
                    "goog:loggingPrefs": {"browser": "ALL"},
                }
            }
        })
        cls.session = sess["sessionId"]
        cls.addClassCleanup(cls._close_session)
        cls.cdp("Emulation.setFocusEmulationEnabled", {"enabled": True})

    @classmethod
    def _stop_driver(cls):
        cls.driver.terminate()
        try:
            cls.driver.wait(timeout=10)
        except subprocess.TimeoutExpired:
            cls.driver.kill()

    @classmethod
    def _close_session(cls):
        try:
            cls._req("DELETE", f"/session/{cls.session}")
        except Exception:
            pass

    @classmethod
    def _req(cls, method, path, data=None):
        req = urllib.request.Request(
            cls.driver_url + path, method=method,
            data=None if data is None else json.dumps(data).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=45) as resp:
            val = json.load(resp)["value"]
        if isinstance(val, dict) and "error" in val:
            raise RuntimeError(val.get("message", val["error"]))
        return val

    @classmethod
    def js(cls, script, *args):
        return cls._req("POST", f"/session/{cls.session}/execute/sync", {"script": script, "args": list(args)})

    @classmethod
    def cdp(cls, method, params):
        return cls._req("POST", f"/session/{cls.session}/goog/cdp/execute", {"cmd": method, "params": params})

    def open_page(self, suffix, w, h, ready_js, mobile=False):
        self.cdp("Emulation.setDeviceMetricsOverride", {
            "width": w, "height": h, "deviceScaleFactor": 1, "mobile": mobile,
        })
        self._req("POST", f"/session/{self.session}/url", {"url": self.base_url + suffix})
        deadline = time.time() + 20.0
        while time.time() < deadline:
            if self.js(ready_js):
                return
            time.sleep(0.05)
        raise AssertionError(f"timed out waiting for {suffix}")

    def test_roman_1570_timeline_has_zero_svg_overlaps_and_single_tab_stop_per_transition(self):
        self.open_page(
            "?view=timeline#tradition=roman-stages-pian&start=1550&end=1970",
            1440, 900,
            "return document.querySelector('#timeline-chart')?.getAttribute('aria-busy')==='false'",
        )
        measured = self.js(r"""
          const svg = document.querySelector('#timeline-chart svg');
          const r = svg.getBoundingClientRect();
          const box = el => { const b = el.getBoundingClientRect(); return { x1: b.left - r.left, y1: b.top - r.top, x2: b.right - r.left, y2: b.bottom - r.top, w: b.width, h: b.height }; };
          const hit = (a, b) => a.w > 0 && a.h > 0 && b.w > 0 && b.h > 0 && (a.x1 + 0.5) < b.x2 && (b.x1 + 0.5) < a.x2 && (a.y1 + 0.5) < b.y2 && (b.y1 + 0.5) < a.y2;
          const pills = [...svg.querySelectorAll('g[data-layer="transition-keys"] a, g[data-layer="continuation-bundles"] a')].map(a => ({ label: a.textContent.trim(), box: box(a.querySelector('rect') || a) }));
          const extTexts = [...svg.querySelectorAll('text[data-continuation-label]')].map(t => ({ label: t.textContent.trim(), box: box(t) }));
          const allPills = pills.concat(extTexts);
          const obstacles = [];
          svg.querySelectorAll('a[data-stage]').forEach(a => {
            const card = a.querySelector('rect.stage-card-box');
            if (card) obstacles.push({ id: a.dataset.stage + ':card', box: box(card) });
            a.querySelectorAll('circle, rect:not(.stage-card-box)').forEach((el, i) => obstacles.push({ id: a.dataset.stage + ':s' + i, box: box(el) }));
            const k = a.querySelector('text');
            if (k) obstacles.push({ id: a.dataset.stage + ':key', box: box(k) });
          });
          svg.querySelectorAll('circle[data-continuation]').forEach((c, i) => obstacles.push({ id: 'cont:' + i, box: box(c) }));
          let pp = 0, pn = 0, gutter = 0;
          for (let i = 0; i < allPills.length; i++) {
            if (allPills[i].box.x1 < 236) gutter++;
            for (let j = i + 1; j < allPills.length; j++) if (hit(allPills[i].box, allPills[j].box)) pp++;
            for (const o of obstacles) if (hit(allPills[i].box, o.box)) pn++;
          }
          const focusLinks = [...svg.querySelectorAll('a')].filter(a => a.getAttribute('href') && a.getAttribute('tabindex') !== '-1' && (a.querySelector('[data-transition], [data-transition-key]') || a.id.startsWith('timeline-chart-transition-'))).length;
          const uniqTr = new Set([...svg.querySelectorAll('[data-transition], [data-transition-key]')].map(n => n.getAttribute('data-transition') || n.getAttribute('data-transition-key'))).size;
          return {
            pp, pn, gutter, focusLinks, uniqTr,
            bundles: svg.querySelectorAll('a[data-continuation-bundle]').length,
            chartTopY: Math.round(document.getElementById('timeline-chart').getBoundingClientRect().top),
            overflow: document.documentElement.scrollWidth > document.documentElement.clientWidth,
            studyBarVisible: !document.getElementById('history-study-bar').hidden,
          };
        """)
        self.assertEqual(measured["pp"], 0, "SVG pills overlapped each other")
        self.assertEqual(measured["pn"], 0, "SVG pills overlapped stage nodes or cards")
        self.assertEqual(measured["gutter"], 0, "SVG pills overflowed into left lane header gutter")
        self.assertEqual(measured["focusLinks"], measured["uniqTr"], "expected 1 focusable <a> tab stop per SVG transition")
        self.assertGreaterEqual(measured["bundles"], 2, "expected hub stages S1505/S1506 to bundle off-window continuations")
        self.assertLess(measured["chartTopY"], 420, "timeline chart should start comfortably above the fold")
        self.assertFalse(measured["overflow"])
        self.assertTrue(measured["studyBarVisible"])

    def test_mobile_timeline_and_overview_fallback_have_zero_overflow(self):
        self.open_page(
            "?view=timeline", 390, 844,
            "return document.querySelector('#timeline-chart')?.getAttribute('aria-busy')==='false'",
            mobile=True,
        )
        tl = self.js("""
          const list = document.getElementById('timeline-list');
          return {
            listTopY: Math.round(list.getBoundingClientRect().top),
            overflow: document.documentElement.scrollWidth > document.documentElement.clientWidth,
          };
        """)
        self.assertLess(tl["listTopY"], 844, "mobile timeline content must begin above the 844px fold")
        self.assertFalse(tl["overflow"])

        self.open_page(
            "?view=overview", 390, 844,
            "return document.querySelector('#catalogue-results')?.getAttribute('aria-busy')==='false'",
            mobile=True,
        )
        ov = self.js("""
          const vp = document.querySelector('#overview-network .network-viewport');
          const fb = document.querySelector('#overview-network .overview-network-fallback');
          return {
            svgHidden: vp ? getComputedStyle(vp).display === 'none' : false,
            fallbackShown: fb ? getComputedStyle(fb).display !== 'none' : false,
            overflow: document.documentElement.scrollWidth > document.documentElement.clientWidth,
          };
        """)
        self.assertTrue(ov["svgHidden"])
        self.assertTrue(ov["fallbackShown"])
        self.assertFalse(ov["overflow"])

    def test_mass_parts_keyboard_focus_and_tooltip_focus_escape_in_chromium(self):
        self.open_page(
            "?", 1440, 900,
            "return document.querySelector('#mass')?.getAttribute('aria-busy')==='false'",
        )
        got = self.js("""
          const unfocusable = document.querySelectorAll('.mass-parts button[tabindex="-1"]').length;
          const btn = document.querySelector('.mass-grid td > button');
          btn.focus();
          const shown = Boolean(document.querySelector('.mass-tip'));
          const role = document.querySelector('.mass-tip')?.getAttribute('role') || null;
          document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
          const afterEsc = Boolean(document.querySelector('.mass-tip'));
          return { unfocusable, shown, role, afterEsc, stillFocused: document.activeElement === btn };
        """)
        self.assertEqual(got["unfocusable"], 0)
        self.assertTrue(got["shown"], "tooltip should open when a cell button receives keyboard focus")
        self.assertEqual(got["role"], "tooltip")
        self.assertFalse(got["afterEsc"], "Escape must dismiss the tooltip")
        self.assertTrue(got["stillFocused"], "Escape must not steal focus from the trigger button")


if __name__ == "__main__":
    unittest.main()
