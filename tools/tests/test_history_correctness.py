"""Regression tests for Missal Timeline correctness, routing, URL validation, races, and CSS isolation."""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import _eucharistic_history as history_mod

NODE = shutil.which("node")
BROWSER = ROOT / "src/web/browser"
HISTORY_HTML = BROWSER / "history/index.html"
HISTORY_JS = BROWSER / "history/history.js"
HISTORY_CSS = BROWSER / "history/history.css"
MASS_JS = BROWSER / "history/mass.js"
MASS_CSS = BROWSER / "history/mass.css"
CORE_JS = BROWSER / "shared/browser-core.js"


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


class HistoryMarkupAndCssTests(unittest.TestCase):
    def test_static_markup_removes_hardcoded_map_aria_current_and_mass_class_collision(self):
        html = HISTORY_HTML.read_text(encoding="utf-8")
        self.assertIn('<section id="mass" class="mass-pages"', html)
        self.assertNotIn('<section id="mass" class="mass"', html)
        self.assertNotRegex(html, r'id="history-map-link"[^>]*aria-current')
        self.assertNotIn('aria-current="page"', html)

    def test_mass_css_preserves_latin_font_feature_settings_and_syc_parallel_rule(self):
        css = MASS_CSS.read_text(encoding="utf-8")
        self.assertIn('.mass-text[lang|=la] { font-feature-settings: "kern" 1, "liga" 1, "pnum" 1, "locl" 0; }', css)
        self.assertIn('.mass-parallel .mass-text:is([lang|=syr], [lang|=syc])', css)
        self.assertNotRegex(css, r'(?<![A-Za-z0-9_-])\.mass(?![A-Za-z0-9_-])')

    def test_rtl_languages_are_harmonized_across_python_js_and_css(self):
        expected_rtl = {"ar", "arc", "he", "syc", "syr"}
        self.assertEqual(set(history_mod.RTL_LANGUAGES), expected_rtl)
        history_css = HISTORY_CSS.read_text(encoding="utf-8")
        self.assertIn(':is([lang|="syr"], [lang|="syc"])', history_css)
        self.assertIn('[lang|="ar"]', history_css)
        mass_js = MASS_JS.read_text(encoding="utf-8")
        self.assertIn("syc: ['Syriac'", mass_js)
        self.assertNotIn("value !== 'syriac-deacon'", mass_js)
        history_js = HISTORY_JS.read_text(encoding="utf-8")
        self.assertIn("const RTL_LANGS = ['ar', 'arc', 'he', 'syc', 'syr']", history_js)
        self.assertIn("['ar','arc','he','syc','syr']", history_js)


class StageRelationshipsProjectionTests(unittest.TestCase):
    def test_stage_history_projection_emits_compact_per_stage_relationships(self):
        payload = {
            "scope_ref": "fixture",
            "counts": {"entries": 2, "relationships": 2},
            "entries": [
                {"id": "western:w1", "title": "Missal One", "date_label": "1570", "act_ref": None},
                {"id": "eastern:w2", "title": "Liturgy Two", "date_label": "1600", "act_ref": None},
            ],
            "relationship_entities": [
                {"id": "eucharistic-books:entity:trad-a", "label": "Syriac Tradition A"},
            ],
            "relationships": [
                {
                    "id": "rel-1",
                    "kind": "borrowing",
                    "directed": True,
                    "certainty": "sourced",
                    "label": "Borrowing of prayer",
                    "from": "western:w1",
                    "to": "eucharistic-books:entity:trad-a",
                },
                {
                    "id": "rel-2",
                    "kind": "shared-text",
                    "directed": False,
                    "certainty": "attributed",
                    "label": "Shared wording",
                    "from": "eastern:w2",
                    "to": "western:w1",
                },
            ],
            "stage_history": {
                "schema": "triptych-eucharistic-stages/v1",
                "stages": [
                    {"id": "stage-1", "witness_ids": ["western:w1"]},
                    {"id": "stage-2", "witness_ids": ["eastern:w2"]},
                    {"id": "stage-none", "witness_ids": []},
                ],
                "traditions": [],
                "sources": [],
                "transitions": [],
                "gaps": [],
                "inputs": [],
            },
            "comparisons": [],
        }
        projected = history_mod.stage_history_projection(payload)
        self.assertIn("stage_relationships", projected)
        self.assertEqual([r["number"] for r in projected["stage_relationships"]["stage-1"]], [1, 2])
        self.assertEqual(projected["stage_relationships"]["stage-1"][0]["anchor"], "research-R01")
        self.assertEqual(projected["stage_relationships"]["stage-1"][0]["to_label"], "Syriac Tradition A")
        self.assertEqual([r["id"] for r in projected["stage_relationships"]["stage-2"]], ["rel-2"])
        self.assertNotIn("stage-none", projected["stage_relationships"])


HISTORY_HARNESS = r"""
const fs = require('node:fs');
const vm = require('node:vm');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const nodes = new Map();
class Element {
  constructor(tag, text = '') {
    this.tagName = tag; this.children = []; this.attrs = {}; this.events = {};
    this._text = text; this.hidden = false; this.disabled = false; this.value = '';
    this.open = false; this.style = { setProperty(k, v) { this[k] = v; } }; this.dataset = {};
    this.classList = {
      add: name => { this.className = ((this.className || '') + ' ' + name).trim(); },
      remove: name => { this.className = (this.className || '').split(/\s+/).filter(c => c && c !== name).join(' '); },
      contains: name => (this.className || '').split(/\s+/).includes(name),
    };
  }
  getBoundingClientRect() { return { left: 0, top: 0, right: 200, bottom: 40, width: 200, height: 104 }; }
  set id(id) { this._id = id; if (id) nodes.set(id, this); }
  get id() { return this._id; }
  set textContent(text) { this._text = String(text); this.children = []; }
  get textContent() { return this._text + this.children.map(n => n.textContent).join(''); }
  get childNodes() { return this.children; }
  get isConnected() {
    let node = this;
    while (node.parent) {
      if (!node.parent.children.includes(node)) return false;
      node = node.parent;
    }
    return nodes.get(node.id) === node;
  }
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
    if (k.startsWith('data-')) this.dataset[k.slice(5).replace(/-([a-z])/g, (_, c) => c.toUpperCase())] = String(v);
  }
  getAttribute(k) { return Object.hasOwn(this.attrs, k) ? this.attrs[k] : null; }
  removeAttribute(k) { delete this.attrs[k]; }
  addEventListener(k, fn) {
    const prev = this.events[k];
    this.events[k] = prev ? event => { prev(event); return fn(event); } : fn;
  }
  contains(other) {
    if (other === this) return true;
    return this.children.some(c => c.contains(other));
  }
  remove() { if (this.parent) this.parent.children = this.parent.children.filter(n => n !== this); }
  focus() { document.activeElement = this; }
  scrollIntoView() {}
  querySelector(sel) { return this.querySelectorAll(sel)[0] || null; }
  querySelectorAll(sel) {
    const out = [];
    const walk = n => {
      for (const c of n.children) {
        if ((sel === '[data-k]' && Object.hasOwn(c.attrs, 'data-k')) ||
            (sel === 'td > button' && c.tagName === 'button') ||
            (sel === 'td > button[tabindex="0"]' && c.tagName === 'button' && c.attrs.tabindex === '0') ||
            (sel === '.station' && c.classList.contains('station')) ||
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
  activeElement: null,
};
const location = {
  search: input.search || '',
  hash: input.hash || '',
  pathname: '/history/',
  href: 'http://127.0.0.1/history/' + (input.search || '') + (input.hash || ''),
  replace(url) { location.replaced = url; },
};
const calls = [];
const deferred = new Map();
const failCounts = Object.assign({}, input.failCounts || {});
function safeHref(url) {
  const value = String(url === null || url === undefined ? '' : url).trim();
  if (!value || /[\u0000-\u001f\u007f]/.test(value)) return null;
  if (/^https:\/\/[^/\\]/i.test(value)) return value;
  return /^[a-z][a-z0-9+.-]*:/i.test(value) || /^[/\\]{2}/.test(value) ? null : value;
}
const Triptych = {
  stationKind: { PROMULGATED: 'promulgated', PRINTED: 'printed', UNSTATED: 'unstated',
    stated: ss => ss.every(s => s.station_kind), of: s => s.station_kind || 'unstated' },
  dataRoot: '../browse',
  dataPath: p => '../browse/' + p,
  safeHref,
  el(tag, cls, text) { const e = new Element(tag, text || ''); if (cls) e.className = cls; return e; },
  clear(node) { node.textContent = ''; },
  fillSelect(select, items) {
    select.children = [];
    for (const item of items) {
      const opt = new Element('option', item.label); opt.value = item.value; select.appendChild(opt);
    }
  },
  statusLine(text) { Triptych._status = text; },
  setInlineNotice() {},
  doneBootstrapping() { Triptych._bootDone = true; },
  readHash: () => new URLSearchParams(location.hash.replace(/^#/, '')),
  writeHash(pairs) {
    const kept = pairs.filter(p => p[1] !== '' && p[1] !== null && p[1] !== undefined);
    location.hash = kept.length ? '#' + new URLSearchParams(kept).toString() : '';
  },
  replaceHash(pairs) {
    const kept = pairs.filter(p => p[1] !== '' && p[1] !== null && p[1] !== undefined);
    location.hash = kept.length ? '#' + new URLSearchParams(kept).toString() : '';
  },
  onHashChange(fn) { Triptych._hashHandler = fn; },
  loadJSON(path) {
    calls.push(path);
    if (failCounts[path] && failCounts[path] > 0) {
      failCounts[path] -= 1;
      const err = new Error(input.failMessage || 'HTTP 503 transient failure');
      if (input.failName) err.name = input.failName;
      return Promise.reject(err);
    }
    if (input.defer && input.defer.includes(path)) {
      return new Promise((resolve, reject) => {
        if (!deferred.has(path)) deferred.set(path, []);
        deferred.get(path).push({ resolve, reject });
      });
    }
    if (input.files && Object.hasOwn(input.files, path)) {
      const val = input.files[path];
      if (val && val.__error) {
        const err = new Error(val.__error);
        if (val.__name) err.name = val.__name;
        return Promise.reject(err);
      }
      return Promise.resolve(JSON.parse(JSON.stringify(val)));
    }
    const err = new Error(path + ' was not found (404)');
    err.name = 'NotFound';
    return Promise.reject(err);
  },
};
const windowObj = {
  Triptych, location, innerWidth: 1440, scrollX: 0, scrollY: 0,
  addEventListener() {},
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
  await flush(); await flush();
  const out = { calls, extra: {} };
  for (const act of input.actions || []) {
    if (act.do === 'resolve') {
      const q = deferred.get(act.path) || [];
      const item = q.shift();
      if (!item) throw new Error('no deferred for ' + act.path);
      if (act.error) item.reject(new Error(act.error));
      else item.resolve(act.value !== undefined ? act.value : input.files[act.path]);
      await flush(); await flush();
    } else if (act.do === 'open-details') {
      const host = nodes.get(act.host);
      const det = all(host).filter(n => n.tagName === 'details' && (!act.cls || (n.className || '').includes(act.cls)))[act.index || 0];
      det.open = true;
      if (det.events.toggle) det.events.toggle();
      await flush(); await flush();
    } else if (act.do === 'click-button') {
      const host = nodes.get(act.host);
      const matches = all(host).filter(n => n.tagName === 'button' && n.textContent.includes(act.text));
      const btn = matches[act.matchIndex || 0];
      if (!btn) throw new Error('button not found: ' + act.text);
      btn.events.click({ preventDefault() {} });
      await flush(); await flush();
    } else if (act.do === 'select-change') {
      const host = nodes.get(act.host);
      const sel = act.dataK
        ? all(host).find(n => n.tagName === 'select' && n.attrs['data-k'] === act.dataK)
        : nodes.get(act.id);
      sel.value = act.value;
      sel.events.change({ target: sel });
      await flush(); await flush();
    } else if (act.do === 'focus-and-open-details') {
      const host = nodes.get(act.host);
      const det = all(host).filter(n => n.tagName === 'details' && (n.className || '').includes(act.cls))[0];
      det.open = true;
      const focusTarget = all(host).find(n => n.tagName === 'button' && n.attrs['data-k']);
      if (focusTarget) focusTarget.focus();
      out.extra.beforeDetailsOpen = det.open;
      out.extra.beforeFocusRef = focusTarget;
    } else if (act.do === 'check-preserved') {
      const host = nodes.get(act.host);
      const det = all(host).filter(n => n.tagName === 'details' && (n.className || '').includes(act.cls))[0];
      out.extra.afterDetailsOpen = det.open;
      out.extra.focusPreserved = document.activeElement === out.extra.beforeFocusRef;
      delete out.extra.beforeFocusRef;
    } else if (act.do === 'mass-start') {
      out.extra.massStartResult = await windowObj.MassPages.start(act.name, { searchRank: () => 1 });
      await flush();
    } else if (act.do === 'mass-wanted') {
      out.extra.wanted = act.cases.map(c => windowObj.MassPages.wanted(c[0], new URLSearchParams(c[1] || '')));
    }
  }
  const snap = id => {
    const n = nodes.get(id);
    if (!n) return null;
    const flat = all(n);
    return {
      hidden: n.hidden,
      text: n.textContent,
      href: n.href || null,
      ariaCurrent: n.getAttribute('aria-current'),
      links: flat.filter(x => x.tagName === 'a').map(x => ({ text: x.textContent, href: x.href || x.attrs.href || null, rel: x.attrs.rel || null })),
      ids: flat.map(x => x.id).filter(Boolean),
    };
  };
  for (const id of ['mass', 'timeline', 'timeline-status', 'timeline-detail', 'historical-map', 'map', 'catalogue', 'catalogue-comparison-list', 'detail', 'unit-view', 'tally', 'banner', 'reading',
                    'history-changes-link', 'history-books-link', 'history-churches-link', 'history-connections-link',
                    'history-timeline-link', 'history-map-link', 'history-overview-link', 'history-catalogue-link']) {
    out[id] = snap(id);
  }
  process.stdout.write(JSON.stringify(out));
})();
"""


def minimal_stage_doc(provisional_count=1, include_stage_rels=True, include_bad_xref=False):
    stages = [
        {
            "id": "s1", "tradition_id": "t1", "label": "State 1", "date_label": "1570",
            "start_year": 1570, "end_year": 1570, "date_kind": "publication", "status": "documented",
            "scope": "Scope.", "components": ["canon"], "witness_ids": ["w1"],
            "witness_label": "W1", "summary": "Summary.", "text_coverage": "not-transcribed",
            "evidence": [{"source_id": "src1", "locus": "p. 1", "claim": "Claim."}],
            "limitations": "Limits.", "reception": "Reception.",
        }
    ]
    for i in range(provisional_count):
        stages.append({
            "id": f"p{i+1}", "tradition_id": "t1", "label": f"Lead {i+1}", "date_label": str(1580 + i),
            "start_year": 1580 + i, "end_year": 1580 + i, "date_kind": "attestation", "status": "provisional",
            "scope": "Lead.", "components": ["canon"], "witness_ids": ["w1"],
            "witness_label": "W1", "summary": "Lead.", "text_coverage": "not-transcribed",
            "evidence": [{"source_id": "src1", "locus": "p. 2", "claim": "Lead."}],
            "limitations": "Lead.", "reception": "Lead.",
        })
    doc = {
        "schema": "triptych-eucharistic-stage-history/v1",
        "scope_ref": "fixture",
        "counts": {"entries": 1, "relationships": 1},
        "entries": [{"id": "w1", "title": "Missal 1570", "date_label": "1570", "act_ref": None}],
        "comparisons": [],
        "stage_history": {
            "schema": "triptych-eucharistic-stages/v1",
            "default_tradition_id": "t1",
            "traditions": [{"id": "t1", "label": "Roman", "scope": "Roman.", "coverage_note": "Note."}],
            "sources": [{"id": "src1", "title": "Book", "url": "https://example.org/book",
                         "kind": "primary-book", "inspection": "Read.", "status": "inspected", "limitations": "L."}],
            "stages": stages,
            "transitions": [],
            "gaps": [],
        },
    }
    if include_stage_rels:
        doc["stage_relationships"] = {
            "s1": [{
                "id": "rel-1", "number": 1, "kind": "borrowing", "directed": True,
                "certainty": "sourced", "label": "Borrowed prayer",
                "from_id": "w1", "from_label": "Missal 1570",
                "to_id": "eucharistic-books:entity:donor", "to_label": "Donor Tradition",
                "anchor": "research-R01",
            }]
        }
    if include_bad_xref:
        doc["cross_references"] = {
            "by_stage_id": {
                "s1": {
                    "source_library_editions": [
                        {"edition_id": "edition.good", "record_id": "w1", "title": "Safe Ed", "url": "../sources/#edition=edition.good"},
                        {"edition_id": "edition.bad", "record_id": "w1", "title": "Evil Ed", "url": "javascript:alert(1)"},
                    ],
                    "related_routes": [
                        {"kind": "liturgy", "label": "Safe Route", "href": "../liturgy/#missal=roman-1962"},
                        {"kind": "law", "label": "Evil Route", "href": "data:text/html,<script>alert(1)</script>"},
                    ],
                }
            }
        }
    return doc


@unittest.skipIf(NODE is None, "node is not installed")
class HistoryCorrectnessReplayTests(unittest.TestCase):
    def drive(self, **options):
        payload = {
            "page": str(HISTORY_HTML),
            "historyScript": str(HISTORY_JS),
            "massScript": str(MASS_JS),
            "loadHistory": True,
            "loadMass": False,
        }
        payload.update(options)
        return run_node(HISTORY_HARNESS, payload)

    def test_stage_dossier_renders_projected_relationships_and_blocks_unsafe_xref_urls(self):
        stage_doc = minimal_stage_doc(provisional_count=1, include_stage_rels=True, include_bad_xref=True)
        got = self.drive(
            search="?view=timeline&data=fixture",
            hash="#stage=s1",
            files={
                "structure/act-history/index.json": {"stage_history_path": "stage-history.json", "catalogue_path": "catalogue.json"},
                "structure/act-history/stage-history.json": stage_doc,
            },
        )
        # No extra fetch to catalogue.json when stage_relationships is projected.
        self.assertEqual(got["calls"], ["structure/act-history/index.json", "structure/act-history/stage-history.json"])
        detail = got["timeline-detail"]
        self.assertIn("Cross-tradition research connections (1)", detail["text"])
        self.assertIn("R01 · Borrowing · sourced", detail["text"])
        self.assertIn("Missal 1570 → Donor Tradition", detail["text"])
        self.assertTrue(any("view=overview" in (l["href"] or "") and "#research-R01" in (l["href"] or "") for l in detail["links"]))
        # Safe xrefs render as <a>; unsafe schemes stay plain text!
        hrefs = [l["href"] for l in detail["links"]]
        self.assertIn("../sources/#edition=edition.good", hrefs)
        self.assertIn("../liturgy/#missal=roman-1962", hrefs)
        self.assertFalse(any(h and (h.startswith("javascript:") or h.startswith("data:")) for h in hrefs))
        self.assertIn("Evil Ed", detail["text"])
        self.assertIn("Evil Route", detail["text"])
        # Pluralization for 1 provisional entry (and 1 documented book/act).
        self.assertIn("1 entry not yet confirmed.", got["tally"]["text"])
        self.assertNotIn("1 entries not yet confirmed", got["tally"]["text"])

    def test_stage_dossier_lazy_loads_catalogue_relationships_for_preexisting_shard(self):
        stage_doc = minimal_stage_doc(provisional_count=2, include_stage_rels=False)
        full_cat = {
            "schema": "triptych-eucharistic-history/v1",
            "entries": [{
                "id": "w1", "family": "roman", "title": "Missal 1570", "date_label": "1570",
                "record_kind": "printed-witness", "evidence_status": "candidate", "act_ref": None,
                "presentation_group": {"id": "roman", "label": "Roman"},
            }],
            "relationship_entities": [{
                "id": "eucharistic-books:entity:donor", "kind": "textual-tradition", "family": "syriac",
                "label": "Donor Tradition", "presentation_group": {"id": "syriac", "label": "Syriac"},
                "scope": "S.", "basis": "B.", "limitations": "L.", "evidence": [],
            }],
            "relationships": [{
                "id": "rel-1", "kind": "borrowing", "directed": True, "certainty": "sourced",
                "label": "Borrowed prayer", "from": "w1", "to": "eucharistic-books:entity:donor",
                "scope": "S.", "basis": "B.", "limitations": "L.", "evidence": [], "comparison_links": [],
            }],
            "presentation_groups": [
                {"id": "roman", "label": "Roman"}, {"id": "syriac", "label": "Syriac"},
            ],
            "comparisons": [],
        }
        closed = self.drive(
            search="?view=timeline",
            hash="#stage=s1",
            files={
                "structure/act-history/index.json": {"stage_history_path": "stage-history.json", "catalogue_path": "catalogue.json"},
                "structure/act-history/stage-history.json": stage_doc,
                "structure/act-history/catalogue.json": full_cat,
            },
        )
        # Does NOT eagerly fetch catalogue.json before fold is opened.
        self.assertEqual(closed["calls"], ["structure/act-history/index.json", "structure/act-history/stage-history.json"])
        self.assertIn("2 entries not yet confirmed.", closed["tally"]["text"])
        opened = self.drive(
            search="?view=timeline",
            hash="#stage=s1",
            files={
                "structure/act-history/index.json": {"stage_history_path": "stage-history.json", "catalogue_path": "catalogue.json"},
                "structure/act-history/stage-history.json": stage_doc,
                "structure/act-history/catalogue.json": full_cat,
            },
            actions=[{"do": "open-details", "host": "timeline-detail", "index": 0}],
        )
        self.assertIn("structure/act-history/catalogue.json", opened["calls"])
        self.assertIn("R01 · Borrowing · sourced", opened["timeline-detail"]["text"])

    def test_open_unit_race_and_lazy_block_retry_after_transient_error(self):
        spine = {
            "schema": "triptych-act-map/v1", "slice": "test-slice", "extent": "Test.",
            "lines": [{"id": "main", "label": "Main"}],
            "stations": [{
                "id": "st1", "title": "Station 1", "date": "1570", "line": "main", "parents": [],
                "station_kind": "promulgated", "act_citation": "cited-in-corpus",
                "station_path": "test-slice/station/st1.json",
                "state_path": "test-slice/state/st1.json",
                "changed": {"standing": 2, "units_entered": 2, "units_changed": 0, "units_gone": 0},
            }],
            "commonality": [],
        }
        station_diff = {"act": "st1", "totals": {"standing": 2, "units_entered": 2}, "edges": {}, "units": [], "divisions": [], "unestablished": []}
        state_payload = {
            "title": "Station 1", "station_kind": "promulgated",
            "totals": {"units": 2, "masses": 1},
            "masses": [{
                "title": "Mass 1",
                "units": [
                    {"unit": "u-slow", "name": "Slow Prayer", "slot": "collect", "incipit": "Slow..."},
                    {"unit": "u-fast", "name": "Fast Prayer", "slot": "secret", "incipit": "Fast..."},
                ],
            }],
        }
        unit_slow = {"unit": "u-slow", "name": "Slow Prayer", "mass": "Mass 1", "slot": "collect",
                     "entered_at": "1570", "standing": True, "stations": []}
        unit_fast = {"unit": "u-fast", "name": "Fast Prayer", "mass": "Mass 1", "slot": "secret",
                     "entered_at": "1570", "standing": True, "stations": []}
        files = {
            "structure/act-history/index.json": {"default": "test-slice", "slices": [{"id": "test-slice"}]},
            "structure/act-history/test-slice.json": spine,
            "structure/act-history/test-slice/station/st1.json": station_diff,
            "structure/act-history/test-slice/state/st1.json": state_payload,
            "structure/act-history/test-slice/unit/u-slow.json": unit_slow,
            "structure/act-history/test-slice/unit/u-fast.json": unit_fast,
        }
        # 1) Fail state fold once, verify Retry button recovers after fragment cache eviction.
        retried = self.drive(
            search="?view=map&slice=test-slice",
            hash="#station=st1",
            files=files,
            failCounts={"structure/act-history/test-slice/state/st1.json": 1},
            actions=[
                {"do": "open-details", "host": "detail", "index": 0},
                {"do": "click-button", "host": "detail", "text": "Retry"},
            ],
        )
        self.assertEqual(retried["calls"].count("structure/act-history/test-slice/state/st1.json"), 2)
        self.assertIn("Slow Prayer", retried["detail"]["text"])
        self.assertIn("Fast Prayer", retried["detail"]["text"])
        # 2) Open u-slow then u-fast; resolve u-fast FIRST, then resolve u-slow LATER -> u-fast must remain rendered!
        raced = self.drive(
            search="?view=map&slice=test-slice",
            hash="#station=st1",
            files=files,
            defer=[
                "structure/act-history/test-slice/unit/u-slow.json",
                "structure/act-history/test-slice/unit/u-fast.json",
            ],
            actions=[
                {"do": "open-details", "host": "detail", "index": 0},
                {"do": "click-button", "host": "detail", "text": "Follow this", "matchIndex": 0},
                {"do": "click-button", "host": "detail", "text": "Follow this", "matchIndex": 1},
                {"do": "resolve", "path": "structure/act-history/test-slice/unit/u-fast.json"},
                {"do": "resolve", "path": "structure/act-history/test-slice/unit/u-slow.json"},
            ],
        )
        self.assertIn("Fast Prayer", raced["unit-view"]["text"])
        self.assertNotIn("Slow Prayer", raced["unit-view"]["text"])

    def test_routing_nav_data_preservation_view_time_and_unknown_view_notice(self):
        from urllib.parse import parse_qsl, urlsplit
        stage_doc = minimal_stage_doc()
        # 1) Unknown ?view=bogus renders an honest notice and never loads map slices!
        unknown = self.drive(
            search="?view=bogus&data=fixture&slice=latin-missal",
            files={"structure/act-history/index.json": {"default": "latin-missal"}},
        )
        self.assertEqual(unknown["calls"], [])
        self.assertTrue(unknown["historical-map"]["hidden"])
        self.assertIn("Unknown view", unknown["banner"]["text"])
        self.assertIn("bogus", unknown["reading"]["text"])
        for nav_id in ("history-changes-link", "history-books-link", "history-churches-link",
                       "history-connections-link", "history-timeline-link", "history-map-link",
                       "history-overview-link", "history-catalogue-link"):
            self.assertIsNone(unknown[nav_id]["ariaCurrent"], f"{nav_id} should not have aria-current on unknown view")
        # Top-nav links preserve ?data=fixture and strip slice!
        q = lambda href: dict(parse_qsl(urlsplit(href).query))
        self.assertEqual(q(unknown["history-changes-link"]["href"]), {"data": "fixture"})
        self.assertEqual(q(unknown["history-books-link"]["href"]), {"data": "fixture", "view": "books"})
        self.assertEqual(q(unknown["history-churches-link"]["href"]), {"data": "fixture", "view": "churches"})
        self.assertEqual(q(unknown["history-connections-link"]["href"]), {"data": "fixture", "view": "connections"})

        # 2) ?view=books&slice=latin-missal is NOT hijacked by legacyMapAddress!
        books_with_slice = self.drive(
            loadMass=True,
            search="?view=books&slice=latin-missal&data=fixture",
            files={
                "structure/act-history/index.json": {
                    "mass_parts_path": "mass-parts.json",
                    "stage_history_path": "stage-history.json",
                },
                "structure/act-history/stage-history.json": stage_doc,
            },
        )
        # mass_texts_path is absent -> MassPages.start returns false cleanly (no fetch of undefined) -> falls back to timeline, NOT map!
        self.assertFalse(any("undefined" in c for c in books_with_slice["calls"]))
        self.assertTrue(books_with_slice["historical-map"]["hidden"])
        self.assertFalse(books_with_slice["timeline"]["hidden"])
        self.assertEqual(books_with_slice["history-timeline-link"]["ariaCurrent"], "page")
        self.assertIsNone(books_with_slice["history-map-link"]["ariaCurrent"])

        # 3) ?view=time is accepted by MassPages.wanted!
        wanted = self.drive(
            loadHistory=False, loadMass=True,
            actions=[{"do": "mass-wanted", "cases": [["time", ""], ["books", ""], ["churches", ""], ["connections", ""], ["bogus", ""], ["toString", ""]]}],
        )
        self.assertEqual(wanted["extra"]["wanted"], ["time", "books", "churches", "connections", None, None])

    def test_mass_manifest_guards_and_transport_error_vs_404(self):
        # Missing mass_churches_path returns false cleanly without fetching undefined.
        missing_churches = self.drive(
            loadHistory=False, loadMass=True,
            files={"structure/act-history/index.json": {"mass_parts_path": "mass-parts.json"}},
            actions=[{"do": "mass-start", "name": "churches"}],
        )
        self.assertIs(missing_churches["extra"]["massStartResult"], False)
        self.assertFalse(any("undefined" in c for c in missing_churches["calls"]))

        # 404 on index.json returns false (legacy dataset without manifest).
        missing_manifest = self.drive(
            loadHistory=False, loadMass=True,
            files={},
            actions=[{"do": "mass-start", "name": "time"}],
        )
        self.assertIs(missing_manifest["extra"]["massStartResult"], False)

        # HTTP 500 / transport failure on index.json returns true and displays alert in #mass.
        transport_fail = self.drive(
            loadHistory=False, loadMass=True,
            files={"structure/act-history/index.json": {"__error": "HTTP 503 service unavailable"}},
            actions=[{"do": "mass-start", "name": "time"}],
        )
        self.assertIs(transport_fail["extra"]["massStartResult"], True)
        self.assertFalse(transport_fail["mass"]["hidden"])
        self.assertIn("This page could not load its data.", transport_fail["mass"]["text"])

    def test_mass_links_hydrate_in_place_without_wiping_open_details_or_focus_and_block_unsafe_urls(self):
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
            "parts": [{"id": "creed", "name": "Creed", "group": "Word"}],
            "events": [{
                "id": "e1", "date": "1014", "when": "1014", "title": "Creed added",
                "changes": [{
                    "part": "creed", "state": "added", "says": "The Creed is sung.",
                    "basis": "act", "key": "act:roman/e1",
                    "sources": [
                        {"title": "Good Source", "url": "https://example.org/good", "at": "p. 1"},
                        {"title": "Evil Source", "url": "javascript:alert(1)", "at": "p. 2"},
                    ],
                }],
            }],
            "unplaced": [], "life": [], "gaps": [],
        }
        mass_links = {
            "themes": [{"id": "creed-theme", "title": "The Creed", "parts": ["creed"]}],
            "stories": [], "chains": [], "texts": [], "families": [],
            "links": {
                "l1": {
                    "kind": "borrowing", "label": "Shared Creed", "certainty": "sourced",
                    "from": {"label": "A", "at": [["roman", "e1"]]},
                    "to": {"label": "B", "at": []},
                    "basis": "Basis.", "sources": [],
                }
            },
            "parts": {"roman/creed": ["l1"]},
        }
        got = self.drive(
            loadMass=True,
            search="?view=time",
            files={
                "structure/act-history/index.json": {
                    "mass_parts_path": "mass-parts.json",
                    "mass_links_path": "mass-links.json",
                },
                "structure/act-history/mass-parts.json": mass_parts_index,
                "structure/act-history/mass-parts/roman.json": roman_use,
                "structure/act-history/mass-links.json": mass_links,
            },
            defer=["structure/act-history/mass-links.json"],
            actions=[
                {"do": "focus-and-open-details", "host": "mass", "cls": "mass-how"},
                {"do": "resolve", "path": "structure/act-history/mass-links.json"},
                {"do": "check-preserved", "host": "mass", "cls": "mass-how"},
            ],
        )
        self.assertTrue(got["extra"]["beforeDetailsOpen"])
        self.assertTrue(got["extra"]["afterDetailsOpen"], "mass-links hydration wiped open <details>!")
        self.assertTrue(got["extra"]["focusPreserved"], "mass-links hydration stole keyboard focus!")
        self.assertIn("Shared with another book", got["mass"]["text"])
        self.assertIn("In every rite: The Creed", got["mass"]["text"])
        # URL scheme check in mass.js sources()
        hrefs = [l["href"] for l in got["mass"]["links"]]
        self.assertIn("https://example.org/good", hrefs)
        self.assertFalse(any(h and h.startswith("javascript:") for h in hrefs))
        self.assertIn("Evil Source", got["mass"]["text"])

    def test_duplicate_comparison_renders_produce_unique_dom_ids(self):
        comp_decl = {
            "id": "pair-1", "title": "A and B", "projection_path": "comparisons/pair-1.json",
            "apparatus_caveat": "Caveat.",
            "left": {"text_set": "a", "unit_ids": ["u1"]},
            "right": {"text_set": "b", "unit_ids": ["u2"]},
        }
        comp_payload = {
            "schema": "triptych-eucharistic-witness-comparison/v1", "id": "pair-1",
            "kind": "same-prayer-witness-comparison", "membership_status": "established",
            "basis": "Aligned.", "apparatus_caveat": "Caveat.",
            "historical_ancestry_claimed": False, "historical_act_claimed": False, "introduction_date_inferred": False,
            "sources": [], "limitations": ["Limit."], "unified_diff": "--- a\n+++ b\n-One\n+Two\n",
            "left": {"text_set": "a", "title": "Left", "target_date": "1500", "witness_date": "1500",
                     "join_rule": "insert-one-space-between-exact-source-bodies", "joined_source_text": "One",
                     "members": [{"unit_id": "u1", "source_id": "s1", "source_artifact_id": "a1", "text_edition_id": "e1",
                                  "source_text": "One", "language": "syc", "publication": {"status": "permitted", "basis": "public-domain"}}]},
            "right": {"text_set": "b", "title": "Right", "target_date": "1600", "witness_date": "1600",
                      "join_rule": "insert-one-space-between-exact-source-bodies", "joined_source_text": "Two",
                      "members": [{"unit_id": "u2", "source_id": "s2", "source_artifact_id": "a2", "text_edition_id": "e2",
                                   "source_text": "Two", "language": "syc", "publication": {"status": "permitted", "basis": "public-domain"}}]},
        }
        cat = {
            "schema": "triptych-eucharistic-history/v1",
            "entries": [{
                "id": "e1", "family": "f", "title": "Book", "date_label": "1500", "chronology": None,
                "record_kind": "printed-witness", "evidence_status": "candidate",
                "text_status": "not-transcribed", "acquisition_status": "scan-held",
                "substantive_status": "unestablished", "origin": {"inventory": "i", "table": "t", "id": "e1"},
                "sources": [], "links": [], "source_record": {}, "act_ref": None,
            }],
            "text_sets": [], "limitations": ["L."],
            "comparisons": [comp_decl, comp_decl],
        }
        got = self.drive(
            search="?view=catalogue",
            files={
                "structure/act-history/index.json": {"catalogue_path": "catalogue.json"},
                "structure/act-history/catalogue.json": cat,
                "structure/act-history/comparisons/pair-1.json": comp_payload,
            },
            actions=[
                {"do": "open-details", "host": "catalogue-comparison-list", "cls": "comparison-fold", "index": 0},
                {"do": "open-details", "host": "catalogue-comparison-list", "cls": "comparison-fold", "index": 1},
            ],
        )
        ids = got["catalogue-comparison-list"]["ids"]
        comp_ids = [i for i in ids if i.startswith("comparison-pair-1-")]
        self.assertGreaterEqual(len(comp_ids), 20)
        self.assertEqual(len(comp_ids), len(set(comp_ids)), f"duplicate comparison DOM IDs found: {comp_ids}")

    def test_mass_books_shelf_switch_error_handling_and_parallel_words_url_validation(self):
        # 1) Parallel words view validates book.source.url through safeHref.
        mass_parts_index = {
            "default_use": "roman",
            "states": [{"id": "added", "label": "Added"}],
            "uses": [{"id": "roman", "title": "Roman", "called": "the Roman Mass", "group": "Roman",
                      "about": "About.", "path": "mass-parts/roman.json", "shelves": ["roman"], "reads": ["roman"]}],
        }
        mass_links = {
            "themes": [], "stories": [], "chains": [], "families": [], "parts": {}, "links": {},
            "texts": [{
                "id": "p1", "title": "Sanctus", "relationship_ids": [], "note": "",
                "books": [
                    {"key": "a", "label": "Book A", "language": "la", "locus": "p. 1",
                     "source": {"title": "Good Book", "url": "https://example.org/a"}},
                    {"key": "b", "label": "Book B", "language": "syc", "locus": "p. 2",
                     "source": {"title": "Evil Book", "url": "javascript:alert(1)"}},
                ],
                "rows": [{"english": "Holy", "text": {"a": [["Sanctus", 1]], "b": [["Qaddish", 1]]}}],
            }],
        }
        got_words = self.drive(
            loadMass=True,
            search="?view=connections",
            hash="#text=p1",
            files={
                "structure/act-history/index.json": {
                    "mass_parts_path": "mass-parts.json",
                    "mass_links_path": "mass-links.json",
                },
                "structure/act-history/mass-parts.json": mass_parts_index,
                "structure/act-history/mass-links.json": mass_links,
            },
        )
        hrefs = [l["href"] for l in got_words["mass"]["links"]]
        self.assertIn("https://example.org/a", hrefs)
        self.assertFalse(any(h and h.startswith("javascript:") for h in hrefs))
        self.assertIn("Evil Book", got_words["mass"]["text"])

        # 2) Books shelf switcher handles failed target shelf load gracefully via failed() instead of unhandled rejection.
        shelves_index = {
            "shelves": [
                {"id": "roman", "path": "mass-texts/roman.json", "title": "Latin Order", "uses": ["roman"], "books": 2, "default_use": "roman"},
                {"id": "extra", "path": "mass-texts/extra.json", "title": "Extra Shelf", "uses": ["extra"], "books": 2},
            ]
        }
        roman_shelf = {
            "id": "roman", "title": "Latin Order", "about": "About.", "base": "roman/1570", "lang": "la", "marked": False,
            "parts": [{"id": "canon/a", "group": "Canon", "name": "Te igitur"}],
            "books": [
                {"id": "roman/1570", "use": "roman", "name": "Rome 1570", "title": "Rome 1570", "order": ["canon/a"]},
                {"id": "roman/1604", "use": "roman", "name": "Rome 1604", "title": "Rome 1604", "order": ["canon/a"]},
            ],
            "texts": {
                "roman/1570": {"canon/a": [["p", "Te", "igitur"]]},
                "roman/1604": {"canon/a": [["p", "Te", "igitur"]]},
            },
            "pairs": {"roman/1570|roman/1604": {"canon/a": [0, 0]}},
        }
        failed_switch = self.drive(
            loadMass=True,
            search="?view=books",
            files={
                "structure/act-history/index.json": {
                    "mass_parts_path": "mass-parts.json",
                    "mass_texts_path": "mass-texts.json",
                },
                "structure/act-history/mass-parts.json": mass_parts_index,
                "structure/act-history/mass-texts.json": shelves_index,
                "structure/act-history/mass-texts/roman.json": roman_shelf,
                "structure/act-history/mass-texts/extra.json": {"__error": "HTTP 503 shelf broken"},
            },
            actions=[{"do": "select-change", "host": "mass", "dataK": "shelf", "value": "extra"}],
        )
        self.assertIn("This page could not load its data.", failed_switch["mass"]["text"])


class MapMassCssIsolationBrowserTests(unittest.TestCase):
    def test_opening_map_state_fold_section_mass_does_not_trigger_mass_css_rules(self):
        if not shutil.which("chromedriver") or not shutil.which("chromium"):
            self.skipTest("Chromium and chromedriver are required")
        import importlib.util
        import urllib.parse
        spec = importlib.util.spec_from_file_location("history_browser", ROOT / "scripts/_history_browser_acceptance.py")
        owner = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(owner)
        scratch = owner.inside(ROOT, Path(os.environ.get("HISTORY_CORRECTNESS_SCRATCH", ".scratch/history-correctness-tests")))
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as tmp:
            directory = Path(tmp)
            doc = directory / "map-mass-isolation.html"
            doc.write_text("""<!doctype html><html lang="en"><meta charset="utf-8">
<link rel="stylesheet" href="/release/public-alpha/assets/site.css">
<link rel="stylesheet" href="/src/web/browser/shared/browser-core.css">
<link rel="stylesheet" href="/src/web/browser/history/history.css">
<link rel="stylesheet" href="/src/web/browser/history/mass.css">
<body class="history-page">
<div class="page-header">
  <h1><span class="page-mark" aria-hidden="true">❦</span><span id="history-title">How the Mass changed</span></h1>
  <p class="lede" id="history-lede">Lede text.</p>
  <p class="tally" id="tally">59 stations</p>
</div>
<main id="reading">
  <section id="mass" class="mass-pages" hidden></section>
  <section id="historical-map">
    <aside id="detail" class="detail">
      <details class="fold" open><summary>State</summary><div class="fold-body">
        <section class="mass"><h4 class="mass-title">Dominica I</h4></section>
      </div></details>
    </aside>
  </section>
</main></body></html>""", encoding="utf-8")
            output = directory / "browser"
            output.mkdir()
            browser = owner.Browser(ROOT, output, "http://127.0.0.1:0/history/", ROOT, data_root=ROOT)
            self.addCleanup(browser.close)
            browser.start()
            url = urllib.parse.urljoin(browser.url, "/" + doc.relative_to(ROOT).as_posix())
            browser.call("POST", "/url", {"url": url})
            before = browser.js("""return (() => {
              const t = getComputedStyle(document.getElementById('tally'));
              const h1 = getComputedStyle(document.querySelector('.page-header h1'));
              return { tallyDisplay: t.display, h1Size: h1.fontSize };
            })()""")
            self.assertNotEqual(before["tallyDisplay"], "none", "Map state fold section.mass must NOT hide .page-header .tally!")
            # Verify unhiding #mass DOES activate the mass-page header rule!
            after = browser.js("""return (() => {
              document.getElementById('mass').hidden = false;
              const t = getComputedStyle(document.getElementById('tally'));
              return { tallyDisplay: t.display };
            })()""")
            self.assertEqual(after["tallyDisplay"], "none")


if __name__ == "__main__":
    unittest.main()
