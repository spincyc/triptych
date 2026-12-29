#!/usr/bin/env python3
"""Regression tests for the Story of Salvation UI & Reader remediation (B1–B5, S1–S15, M1–M10).

Runs both headless Node replays over the real `shared/browser-core.js` and
`scripture/plan-model.js` modules against the generated reading-plan and
paragraph products, and live Chromium CDP scenarios over `scripture/index.html`
and `scripture/track.html` when Chromium is installed.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from tools.tests._product_data import browser_data_root

ROOT = Path(__file__).resolve().parents[2]
BROWSER = ROOT / "src/web/browser"
SCRIPTURE = BROWSER / "scripture"
SHARED = BROWSER / "shared"
SITE_CSS = ROOT / "release/public-alpha/assets/site.css"
BIBLES = ROOT / "src/sources/bibles"
DATA = browser_data_root(ROOT)
NODE = shutil.which("node")

sys.path.insert(0, str(ROOT / "scripts"))
import _canon  # noqa: E402
import _verse_titles  # noqa: E402


NODE_RUNNER = r"""
'use strict';
const fs = require('node:fs');
const vm = require('node:vm');

const input = JSON.parse(fs.readFileSync(0, 'utf8'));

function makeNode(tag) {
  return {
    nodeType: 1,
    tagName: String(tag).toUpperCase(),
    className: '',
    children: [],
    attributes: {},
    style: {},
    _text: '',
    lang: '',
    classList: {
      add(...cls) {
        const cur = new Set(this._owner.className.split(/\s+/).filter(Boolean));
        for (const c of cls) cur.add(c);
        this._owner.className = Array.from(cur).join(' ');
      },
      contains(c) {
        return this._owner.className.split(/\s+/).includes(c);
      }
    },
    appendChild(child) { this.children.push(child); return child; },
    removeChild(child) {
      const i = this.children.indexOf(child);
      if (i >= 0) this.children.splice(i, 1);
    },
    setAttribute(name, value) { this.attributes[name] = String(value); },
    getAttribute(name) { return this.attributes[name] || null; },
    get firstChild() { return this.children[0] || null; },
    set textContent(value) { this._text = String(value); this.children = []; },
    get textContent() {
      return this._text + this.children.map((c) => c.textContent).join('');
    }
  };
}

function attachClassList(node) {
  node.classList._owner = node;
  return node;
}

function loadModules(opts) {
  const storageMap = new Map();
  const storage = opts && opts.throwStorage ? {
    getItem() { throw new Error('blocked'); },
    setItem() { throw new Error('blocked'); }
  } : {
    getItem(k) { return storageMap.has(k) ? storageMap.get(k) : null; },
    setItem(k, v) { storageMap.set(k, String(v)); }
  };

  const body = attachClassList(makeNode('body'));
  const document = {
    body,
    createElement: (tag) => attachClassList(makeNode(tag)),
    createDocumentFragment: () => attachClassList(makeNode('#fragment')),
    createTextNode: (text) => ({ textContent: String(text) }),
    getElementById: () => null,
    querySelector: () => null,
    addEventListener() {}
  };
  const window = {
    location: { search: '', hash: '', pathname: '/scripture/track.html', origin: 'https://example.invalid' },
    history: { state: null, replaceState() {}, pushState() {} },
    localStorage: storage,
    addEventListener() {}
  };

  let fetchCalls = 0;
  const fetchMock = async (url) => {
    if (String(url).endsWith('/bibles.json') || String(url) === 'bibles.json') {
      return { status: 200, ok: true, async text() { return '{"bibles":[]}'; } };
    }
    fetchCalls += 1;
    if (opts && opts.fetchScript) {
      const step = opts.fetchScript[Math.min(fetchCalls - 1, opts.fetchScript.length - 1)];
      if (step.throw) throw new Error(step.throw);
      return {
        status: step.status,
        ok: step.status >= 200 && step.status < 300,
        async text() { return step.body; }
      };
    }
    throw new Error('offline');
  };

  const context = vm.createContext({
    window, document, console, URLSearchParams, URL,
    fetch: fetchMock,
    setTimeout, clearTimeout, Promise, JSON, Math, Date
  });
  context.globalThis = context;
  vm.runInContext(fs.readFileSync(input.core, 'utf8'), context, { filename: 'browser-core.js' });
  vm.runInContext(fs.readFileSync(input.model, 'utf8'), context, { filename: 'plan-model.js' });
  return {
    T: context.window.Triptych,
    P: context.window.ScripturePlan,
    getFetchCalls: () => fetchCalls,
    storageMap
  };
}

function findByClass(root, cls, out) {
  out = out || [];
  if (root && root.className && root.className.split(/\s+/).includes(cls)) out.push(root);
  for (const child of (root && root.children) || []) findByClass(child, cls, out);
  return out;
}

(async () => {
  const output = {};
  for (const [name, job] of Object.entries(input.jobs)) {
    if (job.op === 'plan_loci') {
      const { T, P } = loadModules();
      const citation = P.readingCitation(job.reading);
      const picked = T.editionLoci(citation, job.bible);
      const recast = T.recastLoci(citation, job.bible, 'vulgate', picked, {
        book: job.reading.book,
        ownerToken: job.reading.token
      });
      output[name] = { citation, picked, recast };
    } else if (job.op === 'render_citation') {
      const { T, P } = loadModules();
      const citation = P.readingCitation(job.reading);
      const fragments = new Map(Object.entries(job.fragments));
      const paragraphs = job.paragraphs ? new Map(Object.entries(job.paragraphs)) : null;
      const block = T.renderCitation(citation, job.bible, fragments, 'vulgate', {
        book: job.reading.book,
        ownerToken: job.reading.token,
        showRef: false,
        paragraphs
      });
      output[name] = {
        recast: findByClass(block, 'citation-ref-recast-only').map((n) => n.textContent),
        chapters: findByClass(block, 'chapter-mark').map((n) => n.textContent),
        passages: findByClass(block, 'passage').length,
        verses: findByClass(block, 'verse').length,
        notices: findByClass(block, 'notice').map((n) => n.textContent),
        superscriptions: findByClass(block, 'psalm-superscription').map((n) => n.textContent)
      };
    } else if (job.op === 'track_phrase') {
      const { P } = loadModules();
      output[name] = {
        lower: P.trackPhrase(job.label),
        cap: P.trackPhrase(job.label, { capitalize: true })
      };
    } else if (job.op === 'canon_paths') {
      const { P } = loadModules();
      const paths = {};
      for (const tok of job.tokens) paths[tok] = P.canonBookPath(tok);
      output[name] = paths;
    } else if (job.op === 'para_path') {
      const { P } = loadModules();
      output[name] = P.paragraphFilePath(job.index, job.bibleId, job.token, job.chapter);
    } else if (job.op === 'para_target') {
      const { P } = loadModules();
      output[name] = P.paragraphTarget(job.index, job.bibleId, job.token, job.chapter);
    } else if (job.op === 'catena_href') {
      const { P } = loadModules();
      output[name] = P.catenaChapterHref(job.token, job.chapter, job.bibleId);
    } else if (job.op === 'chapter_eviction') {
      const { T, getFetchCalls } = loadModules({ fetchScript: job.fetchScript });
      T.doneBootstrapping();
      const first = await T.loadChapter('douay-rheims', 'Gen', 1);
      const second = await T.loadChapter('douay-rheims', 'Gen', 1);
      output[name] = { first, second, calls: getFetchCalls() };
    } else if (job.op === 'storage') {
      const { P } = loadModules({ throwStorage: job.throwStorage });
      P.saveBible('web-catholic');
      P.saveLastPlace({
        tier: 'story', readingKey: '47', index: 12, total: 111,
        title: 'Test', reference: 'Ex 12', periodLabel: 'Egypt'
      });
      const toggledOn = P.toggleRead('47');
      const isReadAfterOn = P.isRead('47');
      const toggledOff = P.toggleRead('47');
      output[name] = {
        bible: P.savedBible(),
        last: P.lastPlace(),
        toggledOn,
        isReadAfterOn,
        toggledOff,
        isReadAfterOff: P.isRead('47')
      };
    } else if (job.op === 'bible_meta') {
      const { T } = loadModules();
      output[name] = {
        meta: T.bibleMeta(job.bible),
        numbering: T.numberingLabel(job.bible)
      };
    } else if (job.op === 'psalm_superscription') {
      const { T } = loadModules();
      const frag = T.renderLocus(
        { book: 'Ps', chapter: job.chapter, first: 1, last: 1 },
        { ok: true, verses: { 1: job.text } },
        job.lang,
        { verseTitles: job.titles }
      );
      output[name] = {
        superscriptions: findByClass(frag, 'psalm-superscription').map((n) => n.textContent),
        verseText: findByClass(frag, 'verse').map((n) => n.textContent.trim())
      };
    }
  }
  process.stdout.write(JSON.stringify(output));
})().catch((err) => {
  process.stderr.write(String(err && err.stack || err) + '\n');
  process.exit(1);
});
"""


def run_node(jobs: dict) -> dict:
    result = subprocess.run(
        ["node", "-e", NODE_RUNNER],
        input=json.dumps({
            "core": str(SHARED / "browser-core.js"),
            "model": str(SCRIPTURE / "plan-model.js"),
            "jobs": jobs,
        }),
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise AssertionError(result.stderr)
    return json.loads(result.stdout)


def load_plan() -> dict:
    return json.loads((DATA / "structure/readings/narrative-spine.json").read_text(encoding="utf-8"))


def load_bibles() -> dict[str, dict]:
    manifest = json.loads((DATA / "bibles.json").read_text(encoding="utf-8"))
    return {row["id"]: row for row in manifest["bibles"]}


def reading_by_order(plan: dict, order: int) -> dict:
    for period in plan["periods"]:
        for reading in period["readings"]:
            if int(reading["order"]) == order:
                return reading
    raise AssertionError(f"narrative-spine.json has no reading with order {order}")


def reading_by_token_chapter(plan: dict, token: str, chapter: int) -> dict:
    for period in plan["periods"]:
        for reading in period["readings"]:
            if reading.get("token") != token:
                continue
            for locus in (reading.get("loci") or {}).get("vulgate") or []:
                if int(locus["chapter"]) == chapter:
                    return reading
    raise AssertionError(f"narrative-spine.json has no reading for {token} {chapter}")


@unittest.skipIf(NODE is None, "node is required for browser model replay")
class PlanModelAndCoreFixesTest(unittest.TestCase):
    """Covers B1, B3, S1, S4, S8, S13, M1, M2 in Node against real data."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.plan = load_plan()
        cls.bibles = load_bibles()

    def test_b1_reading_citation_preserves_edition_loci_and_refused(self) -> None:
        susanna = reading_by_token_chapter(self.plan, "Dan", 13)
        dan4 = reading_by_token_chapter(self.plan, "Dan", 4)
        esther1 = reading_by_token_chapter(self.plan, "Esth", 1)
        ps8 = reading_by_token_chapter(self.plan, "Ps", 8)
        ps125 = reading_by_token_chapter(self.plan, "Ps", 125)

        sus_frag = json.loads((BIBLES / "king-james-version/chapters/Sus/1.json").read_text(encoding="utf-8"))
        bel_frag = json.loads((BIBLES / "king-james-version/chapters/Bel/1.json").read_text(encoding="utf-8"))

        jobs = {
            "cpdv_esther": {
                "op": "plan_loci", "reading": esther1,
                "bible": self.bibles["catholic-public-domain-version"],
            },
            "kjv_dan4": {
                "op": "plan_loci", "reading": dan4,
                "bible": self.bibles["king-james-version"],
            },
            "kjv_susanna": {
                "op": "plan_loci", "reading": susanna,
                "bible": self.bibles["king-james-version"],
            },
            "kjv_susanna_render": {
                "op": "render_citation", "reading": susanna,
                "bible": self.bibles["king-james-version"],
                "fragments": {
                    "Sus|1": {"ok": True, "verses": sus_frag["verses"]},
                    "Bel|1": {"ok": True, "verses": bel_frag["verses"]},
                },
            },
            "clem_ps125": {
                "op": "plan_loci", "reading": ps125,
                "bible": self.bibles["clementine-vulgate"],
            },
            "kjv_ps8": {
                "op": "plan_loci", "reading": ps8,
                "bible": self.bibles["king-james-version"],
            },
        }
        res = run_node(jobs)

        # CPDV Esther is refused truthfully (never serves Mordecai's dream silently).
        if esther1.get("refused", {}).get("catholic-public-domain-version"):
            self.assertNotIn("loci", res["cpdv_esther"]["picked"])
            self.assertIn("Septuagint", res["cpdv_esther"]["picked"]["problem"])

        # KJV Daniel 4 starts at verse 4 (not 4:1-3).
        if dan4.get("edition_loci", {}).get("king-james-version"):
            self.assertEqual(res["kjv_dan4"]["picked"]["loci"][0]["first"], 4)

        # KJV Susanna resolves to Sus 1 + Bel 1, formats cross-book names accurately,
        # and emits two separate chapter headings rather than concatenating them.
        if susanna.get("edition_loci", {}).get("king-james-version"):
            self.assertEqual(
                [row["book"] for row in res["kjv_susanna"]["picked"]["loci"]],
                ["Sus", "Bel"],
            )
            self.assertEqual(
                res["kjv_susanna"]["recast"],
                "Susanna 1:1-64, Bel and the Dragon 1:1 as this edition prints it",
            )
            self.assertEqual(
                res["kjv_susanna_render"]["chapters"],
                ["Susanna 1", "Bel and the Dragon 1"],
            )
            self.assertEqual(res["kjv_susanna_render"]["notices"], [])

        # Clementine Psalm 125 uses its edition_loci (125:1-6, no false verse 7 gap).
        if ps125.get("edition_loci", {}).get("clementine-vulgate"):
            self.assertEqual(res["clem_ps125"]["picked"]["loci"][0]["last"], 6)

        # KJV Psalm 8 shows human-readable refusal instead of raw schema key jargon.
        if ps8.get("refused", {}).get("hebrew-unnumbered-titles"):
            self.assertNotIn("loci", res["kjv_ps8"]["picked"])
            self.assertNotIn("hebrew-unnumbered-titles", res["kjv_ps8"]["picked"]["problem"])
            self.assertIn("inscription", res["kjv_ps8"]["picked"]["problem"].lower())

    def test_b3_track_phrase_never_doubles_article_and_no_stale_overview_tier(self) -> None:
        res = run_node({
            "landmarks": {"op": "track_phrase", "label": "Landmarks"},
            "story": {"op": "track_phrase", "label": "The Story"},
            "full": {"op": "track_phrase", "label": "The Full Account"},
        })
        self.assertEqual(res["landmarks"], {"lower": "the Landmarks track", "cap": "The Landmarks track"})
        self.assertEqual(res["story"], {"lower": "The Story track", "cap": "The Story track"})
        self.assertEqual(res["full"], {"lower": "The Full Account track", "cap": "The Full Account track"})

        plan_model = (SCRIPTURE / "plan-model.js").read_text(encoding="utf-8")
        track_js = (SCRIPTURE / "track.js").read_text(encoding="utf-8")
        self.assertNotIn("overview tier", plan_model)
        self.assertNotRegex(track_js, r"""['"]The ['"]\s*\+\s*view\.label""")
        self.assertNotRegex(track_js, r"""['"]the ['"]\s*\+\s*(?:view|held)\.label""")

    def test_s1_paragraph_breaks_and_canon_paths(self) -> None:
        expected_paths = _canon.path_forms(ROOT)
        gen1_reading = reading_by_token_chapter(self.plan, "Gen", 1)
        gen1_frag = json.loads((BIBLES / "douay-rheims/chapters/Gen/1.json").read_text(encoding="utf-8"))
        gen2_frag = json.loads((BIBLES / "douay-rheims/chapters/Gen/2.json").read_text(encoding="utf-8"))
        para_index = json.loads((DATA / "structure/paragraphs/index.json").read_text(encoding="utf-8"))
        if para_index.get("pack_mode") == "edition-gzip":
            import _gzip_packs
            gen1_pack = _gzip_packs.read_json_or_gz(DATA / "structure/paragraphs/douay-rheims.json.gz")
            gen1_para = gen1_pack["01-gen/001"]
        else:
            gen1_para = json.loads(
                (DATA / "structure/paragraphs/douay-rheims/01-gen/001.json").read_text(encoding="utf-8")
            )

        unpacked_index = {
            k: v for k, v in para_index.items()
            if k not in ("pack_mode", "pack_prefix", "pack_suffix")
        }
        res = run_node({
            "canon": {"op": "canon_paths", "tokens": list(expected_paths.keys())},
            "gen1_path": {
                "op": "para_path", "index": para_index,
                "bibleId": "douay-rheims", "token": "Gen", "chapter": 1,
            },
            "gen1_target": {
                "op": "para_target", "index": para_index,
                "bibleId": "douay-rheims", "token": "Gen", "chapter": 1,
            },
            "gen1_direct_target": {
                "op": "para_target", "index": unpacked_index,
                "bibleId": "douay-rheims", "token": "Gen", "chapter": 1,
            },
            "hostile_prefix_target": {
                "op": "para_target",
                "index": {**para_index, "pack_mode": "edition-gzip", "pack_prefix": "../secrets/", "pack_suffix": ".json.gz"},
                "bibleId": "douay-rheims", "token": "Gen", "chapter": 1,
            },
            "unknown_mode_target": {
                "op": "para_target",
                "index": {**para_index, "pack_mode": "unknown"},
                "bibleId": "douay-rheims", "token": "Gen", "chapter": 1,
            },
            "ps1_absent": {
                "op": "para_path", "index": para_index,
                "bibleId": "douay-rheims", "token": "Ps", "chapter": 1,
            },
            "without_para": {
                "op": "render_citation", "reading": gen1_reading,
                "bible": self.bibles["douay-rheims"],
                "fragments": {
                    "Gen|1": {"ok": True, "verses": gen1_frag["verses"]},
                    "Gen|2": {"ok": True, "verses": gen2_frag["verses"]},
                },
            },
            "with_para": {
                "op": "render_citation", "reading": gen1_reading,
                "bible": self.bibles["douay-rheims"],
                "fragments": {
                    "Gen|1": {"ok": True, "verses": gen1_frag["verses"]},
                    "Gen|2": {"ok": True, "verses": gen2_frag["verses"]},
                },
                "paragraphs": {"Gen|1": gen1_para["breaks"]},
            },
        })

        self.assertEqual(res["canon"], expected_paths)
        self.assertEqual(res["gen1_path"], "structure/paragraphs/douay-rheims/01-gen/001.json")
        if para_index.get("pack_mode") == "edition-gzip":
            self.assertEqual(res["gen1_target"], {
                "packed": True,
                "path": "structure/paragraphs/douay-rheims.json.gz",
                "key": "01-gen/001",
            })
        self.assertEqual(res["gen1_direct_target"], {
            "packed": False,
            "path": "structure/paragraphs/douay-rheims/01-gen/001.json",
            "key": "01-gen/001",
        })
        self.assertIsNone(res["hostile_prefix_target"])
        self.assertIsNone(res["unknown_mode_target"])
        self.assertIsNone(res["ps1_absent"])
        # Backwards-compatible default: 1 passage per chapter.
        self.assertEqual(res["without_para"]["passages"], 2)
        # With Genesis 1 paragraph breaks (7 breaks -> 8 paragraphs in ch. 1 + 1 in ch. 2 = 9).
        self.assertEqual(
            res["with_para"]["passages"],
            len(gen1_para["breaks"]) + 2,
        )
        self.assertEqual(res["with_para"]["verses"], res["without_para"]["verses"])

    def test_s8_load_chapter_evicts_transient_errors_but_caches_404(self) -> None:
        ok_body = json.dumps({"verses": {"1": "In the beginning"}})
        res = run_node({
            "transient_500": {
                "op": "chapter_eviction",
                "fetchScript": [
                    {"status": 500, "body": "server error"},
                    {"status": 200, "body": ok_body},
                ],
            },
            "network_err": {
                "op": "chapter_eviction",
                "fetchScript": [
                    {"throw": "connection reset"},
                    {"throw": "connection reset"},
                    {"status": 200, "body": ok_body},
                ],
            },
            "one_dropped_request": {
                "op": "chapter_eviction",
                "fetchScript": [
                    {"throw": "connection reset"},
                    {"status": 200, "body": ok_body},
                ],
            },
            "not_found_404": {
                "op": "chapter_eviction",
                "fetchScript": [
                    {"status": 404, "body": "missing"},
                    {"status": 200, "body": ok_body},
                ],
            },
        })
        self.assertFalse(res["transient_500"]["first"]["ok"])
        self.assertTrue(res["transient_500"]["first"]["transient"])
        self.assertTrue(res["transient_500"]["second"]["ok"])
        self.assertEqual(res["transient_500"]["calls"], 2)

        self.assertFalse(res["network_err"]["first"]["ok"])
        self.assertTrue(res["network_err"]["first"]["transient"])
        self.assertTrue(res["network_err"]["second"]["ok"])
        self.assertEqual(res["network_err"]["calls"], 3)

        # One dropped request is asked for again before anything is reported.
        self.assertTrue(res["one_dropped_request"]["first"]["ok"])
        self.assertEqual(res["one_dropped_request"]["calls"], 2)

        self.assertFalse(res["not_found_404"]["first"]["ok"])
        self.assertFalse(res["not_found_404"]["second"]["ok"])
        self.assertEqual(res["not_found_404"]["calls"], 1)

    def test_s4_storage_helpers_persist_and_fail_safely_when_blocked(self) -> None:
        res = run_node({
            "normal": {"op": "storage", "throwStorage": False},
            "blocked": {"op": "storage", "throwStorage": True},
        })
        self.assertEqual(res["normal"]["bible"], "web-catholic")
        self.assertEqual(res["normal"]["last"]["readingKey"], "47")
        self.assertTrue(res["normal"]["toggledOn"])
        self.assertTrue(res["normal"]["isReadAfterOn"])
        self.assertFalse(res["normal"]["toggledOff"])
        self.assertFalse(res["normal"]["isReadAfterOff"])

        self.assertIsNone(res["blocked"]["bible"])
        self.assertIsNone(res["blocked"]["last"])
        self.assertFalse(res["blocked"]["isReadAfterOn"])

    def test_s13_catena_cross_instrument_deep_link_contract(self) -> None:
        res = run_node({
            "link": {
                "op": "catena_href",
                "token": "Gen", "chapter": 1, "bibleId": "douay-rheims",
            }
        })
        href = res["link"]
        self.assertEqual(href, "../catena/#book=Gen&chapter=1&bible=douay-rheims")
        # Two-sided contract check: every key emitted is recognised by catena.js.
        catena_source = (BROWSER / "catena/catena.js").read_text(encoding="utf-8")
        for key in ("book", "chapter", "bible"):
            self.assertIn(f"take('{key}')", catena_source)

    def test_m1_psalm_superscriptions_match_titles_only(self) -> None:
        jobs = {}
        cases = [
            ("drb_ps8", "douay-rheims", 8, "en",
             "Unto the end, for the presses: a psalm for David."),
            ("drb_ps22", "douay-rheims", 22, "en",
             "A psalm for David."),
            ("drb_ps103", "douay-rheims", 103, "en",
             "For David himself."),
            ("cpdv_ps105", "catholic-public-domain-version", 105, "en",
             "Alleluia."),
            ("clem_ps125", "clementine-vulgate", 125, "la",
             "Canticum graduum."),
            ("drb_ps2", "douay-rheims", 2, "en", None),
        ]
        for key, edition, ch, lang, _expected in cases:
            v1 = json.loads((BIBLES / edition / f"chapters/Ps/{ch}.json").read_text(encoding="utf-8"))["verses"]["1"]
            jobs[key] = {"op": "psalm_superscription", "chapter": ch, "text": v1, "lang": lang,
                         "titles": _verse_titles.titles(edition)}
        res = run_node(jobs)
        for key, _edition, _ch, _lang, expected in cases:
            with self.subTest(case=key):
                if expected is None:
                    self.assertEqual(res[key]["superscriptions"], [])
                else:
                    self.assertEqual(res[key]["superscriptions"], [expected])

    def test_m2_psalter_capitalized_while_numbering_label_preserves_liturgy_contract(self) -> None:
        res = run_node({
            "web": {"op": "bible_meta", "bible": self.bibles["world-english-bible-catholic"]},
            "drb": {"op": "bible_meta", "bible": self.bibles["douay-rheims"]},
        })
        self.assertIn("Masoretic psalter", res["web"]["meta"])
        self.assertIn("Gallican psalter", res["drb"]["meta"])
        # Existing liturgy compare tests assert lowercase numberingLabel().
        self.assertEqual(res["drb"]["numbering"], "vulgate numbering")
        self.assertEqual(res["web"]["numbering"], "hebrew numbering, psalm titles unnumbered")


class ScriptureStaticHtmlCssContractTest(unittest.TestCase):
    """Covers S3, S7, S9, S10, S11, S13, S14, S15, M3–M8 in HTML/CSS/JS sources."""

    def test_html_landmarks_meta_noscript_and_accessibility(self) -> None:
        for name in ("index.html", "track.html"):
            html = (SCRIPTURE / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                self.assertIn('<meta name="description"', html)
                self.assertIn('<span class="page-mark" aria-hidden="true">α</span>', html)
                self.assertNotIn("<header", html)
                self.assertNotIn("<footer", html)
                self.assertEqual(html.count("<main"), 1)
                self.assertIn('<nav class="page-footer-nav" aria-label="Other readers">', html)
                self.assertIn("<noscript>", html)
                self.assertIn("../catena/", html)
                self.assertIn("calendars/index.html", html)
                self.assertIn("../library/scripture.html", html)
                self.assertIn("../liturgy/day.html", html)
                self.assertIn("../liturgy/calendars/index.html", html)
                self.assertNotIn("Loading", html)

        index_html = (SCRIPTURE / "index.html").read_text(encoding="utf-8")
        # S7: downloads section sits inside <main>.
        self.assertLess(index_html.index('class="downloads"'), index_html.index("</main>"))
        # S9: all 6 track volume links carry distinct aria-labels.
        labels = re.findall(r'aria-label="([^"]+HTML volume[^"]*)"', index_html)
        self.assertEqual(len(labels), 6)
        self.assertEqual(len(set(labels)), 6)

    def test_css_fixes_contrast_grid_print_and_reading_plan_typography(self) -> None:
        scripture_css = (SCRIPTURE / "scripture.css").read_text(encoding="utf-8")
        core_css = (SHARED / "browser-core.css").read_text(encoding="utf-8")
        site_css = SITE_CSS.read_text(encoding="utf-8")

        # S3: period rail uses CSS Grid, >= 0.75rem font, no hidden mobile labels.
        self.assertIn("grid-template-columns: repeat(6, minmax(0, 1fr))", scripture_css)
        self.assertNotIn("font-size: 0.72rem", scripture_css)
        self.assertNotIn("font-size: 0.68rem", scripture_css)
        # S11: hover contrast & darkened progress fill.
        self.assertNotIn("background: var(--section-pale);", scripture_css)
        self.assertIn(".progress-fill {\n  display: block;\n  height: 100%;\n  background: var(--section-ink);", scripture_css)
        # M5: wider .download-track & left-aligned .tracks last column.
        self.assertIn("flex: 0 0 10.5rem", scripture_css)
        self.assertIn(".tracks td:last-child { text-align: left; }", scripture_css)

        # M1, M6, S11, S15 in browser-core.css.
        self.assertIn(".psalm-superscription {", core_css)
        self.assertIn(".passage .elision {", core_css)
        self.assertIn(".steps { display: flex; flex-wrap: wrap;", core_css)
        self.assertIn(".browser-print-enabled .progress,", core_css)
        self.assertIn(".browser-print-enabled .crumbs,", core_css)
        self.assertIn(".browser-print-enabled .continuity,", core_css)
        self.assertIn(".browser-print-enabled .period-steps,", core_css)

        # S9: static reading-plans typography in site.css.
        for cls in (".reading-plan .bible-paragraph", ".reading-plan .verse-number",
                    ".reading-plan .scripture-reference", ".reading-plan .reading-refusal",
                    ".reading-plan .period-nav"):
            self.assertIn(cls, site_css)

    def test_plan_and_track_js_cleanup_invariants(self) -> None:
        plan_js = (SCRIPTURE / "plan.js").read_text(encoding="utf-8")
        track_js = (SCRIPTURE / "track.js").read_text(encoding="utf-8")
        # S10: dead precedents blocks removed.
        self.assertNotIn("precedents", plan_js)
        self.assertNotIn("precedents", track_js)
        # M7: unused loadBibles removed from plan.js.
        self.assertNotIn("T.loadBibles()", plan_js)
        self.assertIn("T.doneBootstrapping()", plan_js)
        # M8: consistent middot delimiter.
        self.assertIn("The Story of Salvation · Triptych", plan_js)
        self.assertNotIn("— Triptych", plan_js)
        self.assertNotIn("— Triptych", track_js)
        # S7: no nested <p> inside <p>.
        self.assertIn("T.el('div', 'begin')", track_js)
        # M3: breadcrumb separator hidden from AT.
        self.assertIn("sep.setAttribute('aria-hidden', 'true')", track_js)


RUNTIME_RUNNER = r"""
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const req = JSON.parse(fs.readFileSync(0, 'utf8'));

function makeNode(tag, id) {
  const listeners = new Map();
  const node = {
    nodeType: 1,
    tagName: String(tag).toUpperCase(),
    id: id || '',
    className: '',
    children: [],
    parentNode: null,
    attributes: {},
    style: {},
    hidden: false,
    disabled: false,
    open: true,
    value: '',
    href: '',
    type: '',
    start: 1,
    _text: '',
    _focused: false,
    isConnected: true,
    lang: '',
    classList: null,
    appendChild(child) {
      if (!child) return child;
      if (child.tagName === '#FRAGMENT') {
        const list = child.children.slice();
        child.children = [];
        for (const c of list) this.appendChild(c);
        return child;
      }
      child.parentNode = this;
      this.children.push(child);
      return child;
    },
    insertBefore(child, ref) {
      if (!ref) return this.appendChild(child);
      const idx = this.children.indexOf(ref);
      if (idx < 0) return this.appendChild(child);
      child.parentNode = this;
      this.children.splice(idx, 0, child);
      return child;
    },
    removeChild(child) {
      const i = this.children.indexOf(child);
      if (i >= 0) {
        this.children.splice(i, 1);
        child.parentNode = null;
      }
      return child;
    },
    setAttribute(name, value) {
      this.attributes[name] = String(value);
      if (name === 'id') this.id = String(value);
      if (name === 'href') this.href = String(value);
    },
    getAttribute(name) {
      return Object.prototype.hasOwnProperty.call(this.attributes, name) ? this.attributes[name] : null;
    },
    removeAttribute(name) { delete this.attributes[name]; },
    addEventListener(type, fn) {
      if (!listeners.has(type)) listeners.set(type, []);
      listeners.get(type).push(fn);
    },
    dispatch(type, event) {
      const ev = Object.assign({ type, target: this, preventDefault() {} }, event || {});
      for (const fn of listeners.get(type) || []) fn(ev);
    },
    focus() { this._focused = true; },
    getBoundingClientRect() { return { top: this._rectTop !== undefined ? this._rectTop : 0, left: 0, width: 320, height: 100 }; },
    get firstChild() { return this.children[0] || null; },
    get options() {
      const out = [];
      (function walk(n) {
        if (n.tagName === 'OPTION') out.push(n);
        for (const c of n.children || []) walk(c);
      }(this));
      return out;
    },
    set textContent(value) { this._text = String(value); this.children = []; },
    get textContent() {
      return this._text + this.children.map((c) => c.textContent).join('');
    },
    querySelector(sel) { return this.querySelectorAll(sel)[0] || null; },
    querySelectorAll(sel) {
      const parts = sel.split(',').map((s) => s.trim()).filter(Boolean);
      const found = [];
      function matchesOne(el, token) {
        if (token.startsWith('.')) return (el.className || '').split(/\s+/).includes(token.slice(1));
        if (token.startsWith('#')) return el.id === token.slice(1);
        return el.tagName === token.toUpperCase();
      }
      function matchesChain(el, chain) {
        const tokens = chain.split(/\s+/).filter(Boolean);
        if (!matchesOne(el, tokens[tokens.length - 1])) return false;
        let cur = el.parentNode;
        for (let i = tokens.length - 2; i >= 0; i -= 1) {
          while (cur && !matchesOne(cur, tokens[i])) cur = cur.parentNode;
          if (!cur) return false;
          cur = cur.parentNode;
        }
        return true;
      }
      (function walk(n) {
        for (const c of n.children || []) {
          if (c.nodeType === 1) {
            if (parts.some((p) => matchesChain(c, p))) found.push(c);
            walk(c);
          }
        }
      }(this));
      return found;
    }
  };
  node.classList = {
    add(...cls) {
      const cur = new Set(node.className.split(/\s+/).filter(Boolean));
      for (const c of cls) cur.add(c);
      node.className = Array.from(cur).join(' ');
    },
    remove(...cls) {
      const cur = new Set(node.className.split(/\s+/).filter(Boolean));
      for (const c of cls) cur.delete(c);
      node.className = Array.from(cur).join(' ');
    },
    toggle(c, force) {
      const has = this.contains(c);
      const want = force === undefined ? !has : Boolean(force);
      if (want) this.add(c); else this.remove(c);
      return want;
    },
    contains(c) { return node.className.split(/\s+/).includes(c); }
  };
  return node;
}

async function flush(h) {
  // A fixed delay can expire while Node is still inflating the paragraph
  // pack. Wait on the reader's own completion signal after startup runs.
  const until = Date.now() + 5000;
  do {
    await new Promise((resolve) => setTimeout(resolve, 1));
    if (h.byId.get('reading').getAttribute('aria-busy') !== 'true') return;
  } while (Date.now() < until);
  throw new Error('Reader stayed busy at ' + h.location.href);
}

function createHarness(opts) {
  const lang = opts.lang || 'en-US';
  const spanish = lang === 'es-US';
  const scriptSrc = (spanish ? '../../' : '../') + 'shared/browser-core.js';
  const pathname = (spanish ? '/es' : '') + '/scripture/' + opts.page + '.html';
  const storageMap = opts.storageMap || new Map();
  const root = makeNode('body');
  const byId = new Map();
  function reg(tag, id, cls) {
    const el = makeNode(tag, id);
    if (cls) el.className = cls;
    if (id) byId.set(id, el);
    return el;
  }

  const pageHeader = reg('div', '', 'page-header');
  if (opts.page === 'track') {
    pageHeader.appendChild(reg('a', 'plan-link'));
    pageHeader.appendChild(reg('span', 'track-name'));
    pageHeader.appendChild(reg('p', 'track-lede', 'lede'));
    root.appendChild(pageHeader);
    root.appendChild(reg('div', 'banner', 'banner'));
    const chrome = reg('details', 'track-chrome', 'track-chrome');
    const controls = reg('form', 'controls', 'controls');
    controls.appendChild(reg('select', 'track-select'));
    controls.appendChild(reg('select', 'reading-select'));
    controls.appendChild(reg('select', 'bible-select'));
    controls.appendChild(reg('button', 'prev-button'));
    controls.appendChild(reg('button', 'next-button'));
    chrome.appendChild(controls);
    const rail = reg('nav', 'rail', 'rail');
    rail.appendChild(reg('ol', 'rail-list', 'rail-list'));
    chrome.appendChild(rail);
    root.appendChild(chrome);
    const mbar = reg('div', 'mobile-bar', 'mobile-reading-bar');
    mbar.appendChild(reg('button', 'mobile-prev', 'mobile-step'));
    mbar.appendChild(reg('span', 'mobile-position', 'mobile-position'));
    mbar.appendChild(reg('button', 'mobile-next', 'mobile-step'));
    mbar.appendChild(reg('button', 'mobile-options-toggle', 'mobile-options-toggle'));
    root.appendChild(mbar);
    root.appendChild(reg('main', 'reading', 'reading'));
  } else {
    pageHeader.appendChild(reg('p', 'plan-lede', 'lede'));
    root.appendChild(pageHeader);
    root.appendChild(reg('div', 'banner', 'banner'));
    const main = reg('main', 'reading', 'reading');
    main.appendChild(reg('div', 'plan-body'));
    root.appendChild(main);
  }

  const winListeners = new Map();
  const docListeners = new Map();
  const scrollCalls = [];
  let hashWrites = 0;
  let hashReplaces = 0;
  const historyStack = [opts.initialUrl || (pathname + (opts.search || '') + (opts.hash || ''))];
  let historyIndex = 0;
  let currentHash = opts.hash || '';
  let replacedUrl = null;

  const location = {
    origin: 'https://example.invalid',
    pathname,
    search: opts.search || '',
    get hash() { return currentHash; },
    set hash(v) {
      const next = v ? (v.startsWith('#') ? v : '#' + v) : '';
      if (next === currentHash) return;
      currentHash = next;
      hashWrites += 1;
      historyStack.splice(historyIndex + 1);
      historyStack.push(location.pathname + location.search + currentHash);
      historyIndex = historyStack.length - 1;
      for (const fn of winListeners.get('hashchange') || []) fn({ type: 'hashchange' });
    },
    get href() { return location.origin + location.pathname + location.search + currentHash; },
    replace(url) { replacedUrl = url; }
  };

  const history = {
    state: null,
    get length() { return historyStack.length; },
    replaceState(_s, _t, url) {
      hashReplaces += 1;
      const hashAt = String(url).indexOf('#');
      currentHash = hashAt >= 0 ? String(url).slice(hashAt) : '';
      historyStack[historyIndex] = String(url);
    },
    back() {
      if (historyIndex <= 0) return false;
      historyIndex -= 1;
      const target = historyStack[historyIndex];
      const hashAt = target.indexOf('#');
      currentHash = hashAt >= 0 ? target.slice(hashAt) : '';
      for (const fn of winListeners.get('hashchange') || []) fn({ type: 'hashchange' });
      return true;
    }
  };

  const counterpart = reg('a', 'counterpart');
  counterpart.href = spanish ? '../../scripture/track.html' : '../es/scripture/track.html';
  counterpart.setAttribute('hreflang', spanish ? 'en-US' : 'es-US');
  const document = {
    title: '',
    body: root,
    documentElement: { lang },
    currentScript: { src: new URL(scriptSrc, location.href).href, getAttribute: () => scriptSrc },
    getElementById(id) { return byId.get(id) || root.querySelector('#' + id); },
    querySelector(sel) { return root.querySelector(sel); },
    querySelectorAll(sel) { return sel === '.language-switch a[hreflang]' ? [counterpart] : root.querySelectorAll(sel); },
    createElement(tag) { return makeNode(tag); },
    createDocumentFragment() { return makeNode('#fragment'); },
    createTextNode(text) { return { nodeType: 3, textContent: String(text) }; },
    addEventListener(type, fn) {
      if (!docListeners.has(type)) docListeners.set(type, []);
      docListeners.get(type).push(fn);
    }
  };

  const window = {
    location,
    history,
    scrollY: 0,
    innerHeight: 800,
    scrollTo(arg) { scrollCalls.push(arg); if (arg && typeof arg.top === 'number') window.scrollY = arg.top; },
    matchMedia(query) {
      if (query.includes('max-width: 47.5rem')) return { matches: Boolean(opts.narrow) };
      if (query.includes('prefers-reduced-motion')) return { matches: false };
      return { matches: false, addEventListener() {} };
    },
    localStorage: {
      getItem(k) { return storageMap.has(k) ? storageMap.get(k) : null; },
      setItem(k, v) { storageMap.set(k, String(v)); }
    },
    navigator: { clipboard: { async writeText(v) { window.__copied = v; } } },
    addEventListener(type, fn) {
      if (!winListeners.has(type)) winListeners.set(type, []);
      winListeners.get(type).push(fn);
    }
  };

  const fetchLog = [];
  async function fetch(url) {
    fetchLog.push(url);
    const rel = String(url).replace(/^(?:\.\.\/)+browse\//, '');
    if (opts.blockAll) {
      return { status: 404, ok: false, async text() { return 'not found'; } };
    }
    const candidates = [
      path.join(req.dataRoot, rel),
      path.join(req.biblesRoot, rel)
    ];
    for (const candidate of candidates) {
      if (fs.existsSync(candidate) && fs.statSync(candidate).isFile()) {
        if (candidate.endsWith('.gz')) {
          const buf = fs.readFileSync(candidate);
          return {
            status: 200,
            ok: true,
            async arrayBuffer() {
              return buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength);
            },
            async text() { return buf.toString('utf8'); }
          };
        }
        let body = fs.readFileSync(candidate, 'utf8');
        if (opts.partial && rel.includes('narrative-spine')) {
          const plan = JSON.parse(body);
          delete plan.translations['es-US'].readings['1'];
          body = JSON.stringify(plan);
        }
        return { status: 200, ok: true, async text() { return body; } };
      }
    }
    return { status: 404, ok: false, async text() { return 'not found'; } };
  }

  const context = vm.createContext({
    window, document, navigator: window.navigator, console, URLSearchParams, URL,
    fetch, setTimeout, clearTimeout, Promise, JSON, Math, Date,
    Uint8Array, ArrayBuffer, TextDecoder, TextEncoder, ReadableStream, DecompressionStream
  });
  context.globalThis = context;
  vm.runInContext(fs.readFileSync(req.core, 'utf8'), context, { filename: 'browser-core.js' });
  vm.runInContext(fs.readFileSync(req.model, 'utf8'), context, { filename: 'plan-model.js' });
  vm.runInContext(fs.readFileSync(opts.page === 'track' ? req.track : req.plan, 'utf8'), context, {
    filename: opts.page + '.js'
  });

  return {
    window, document, byId, location, history, storageMap,
    getScrollCalls: () => scrollCalls.slice(),
    getHashStats: () => ({ writes: hashWrites, replaces: hashReplaces, stack: historyStack.slice(), index: historyIndex }),
    getFetchLog: () => fetchLog.slice(),
    getReplacedUrl: () => replacedUrl,
    fireHashChange(newHash) {
      currentHash = newHash;
      for (const fn of winListeners.get('hashchange') || []) fn({ type: 'hashchange' });
    }
  };
}

(async () => {
  const out = {};

  // 1. B2 + B3 + B5 + M10 + S3 + S7 on arrival at #tier=story (no &bible=)
  {
    const h = createHarness({ page: 'track', hash: '#tier=story' });
    await flush(h);
    const rs = h.byId.get('reading-select');
    const railFirst = h.byId.get('rail-list').children[0];
    out.story_orient = {
      h1: h.byId.get('track-name').textContent,
      title: h.document.title,
      hash: h.location.hash,
      hashStats: h.getHashStats(),
      readingSelectVal: rs.value,
      placeholderVal: rs.options[0].value,
      firstReadingText: rs.options[1].textContent,
      railFirstText: railFirst.textContent,
      nestedP: h.document.querySelectorAll('p p').length,
      hasPrintLink: h.document.querySelectorAll('a').some((a) => (a.href || '').includes('../reading-plans/narrative-spine-story-douay-rheims.html')),
      hasCalLink: h.document.querySelectorAll('a').some((a) => (a.href || '').includes('calendars/index.html'))
    };
    // B5: Select Reading 1 from Orientation -> opens Creation with real paragraphs (S1) and Catena link (S13)!
    rs.value = '1';
    rs.dispatch('change');
    await flush(h);
    out.reading_one = {
      languageLink: h.byId.get('counterpart').href,
      title: (h.document.querySelector('.entry-title') || {}).textContent || '',
      meta: (h.document.querySelector('.entry-meta') || {}).textContent || '',
      passages: h.document.querySelectorAll('.passage').length,
      catenaHrefs: h.document.querySelectorAll('.catena-link').map((a) => a.href),
      readBtnBefore: (h.document.querySelector('.reading-action-read') || {}).getAttribute('aria-pressed')
    };
    // S4: toggle read + change bible -> saved to localStorage
    h.document.querySelector('.reading-action-read').dispatch('click');
    const bs = h.byId.get('bible-select');
    bs.value = 'clementine-vulgate';
    bs.dispatch('change');
    await flush(h);
    out.after_toggle_and_bible = {
      readBtnAfter: (h.document.querySelector('.reading-action-read') || {}).getAttribute('aria-pressed'),
      hash: h.location.hash,
      scrollCalls: h.getScrollCalls().length
    };
    // S6: stepping to reading 2 when scrolled down calls scrollTo!
    h.byId.get('reading')._rectTop = -400;
    h.window.scrollY = 400;
    h.byId.get('next-button').dispatch('click');
    await flush(h);
    out.after_step_scroll = {
      title: (h.document.querySelector('.entry-title') || {}).textContent || '',
      scrollCalls: h.getScrollCalls().length
    };

    // S4: New visit omitting &bible= restores saved clementine-vulgate!
    const h2 = createHarness({ page: 'track', hash: '#tier=landmarks&reading=1', storageMap: h.storageMap });
    await flush(h2);
    out.restored_bible = {
      bible: h2.byId.get('bible-select').value,
      hash: h2.location.hash,
      hashStats: h2.getHashStats()
    };

    // S4 + M4 + M7 + M8: plan.js renders resume card, strips redundant lede, does not fetch bibles.json
    const hp = createHarness({ page: 'index', storageMap: h.storageMap });
    await flush(hp);
    out.plan_front = {
      lists: hp.document.querySelectorAll('.omissions-fold ul').map((list) => list.children.length),
      lede: hp.byId.get('plan-lede').textContent,
      title: hp.document.title,
      hasResume: Boolean(hp.document.querySelector('.resume-card')),
      fetchedBibles: hp.getFetchLog().some((u) => u.includes('bibles.json'))
    };
  }

  // 2. S2: Narrow phone arriving on #reading=1 collapses #track-chrome and reveals #mobile-bar
  {
    const h = createHarness({ page: 'track', hash: '#tier=landmarks&reading=1', narrow: true });
    await flush(h);
    out.mobile_arrival = {
      chromeOpen: h.byId.get('track-chrome').open,
      mobileBarHidden: h.byId.get('mobile-bar').hidden,
      mobilePos: h.byId.get('mobile-position').textContent
    };
  }

  // 3. S5: Period view uses track-local start numbering
  {
    const h = createHarness({ page: 'track', hash: '#tier=landmarks&period=patriarchs&bible=douay-rheims' });
    await flush(h);
    const list = h.document.querySelector('.entry-list');
    out.period_numbering = {
      start: list.start,
      firstItemVal: list.children[0].value,
      meta: (h.document.querySelector('.entry-meta') || {}).textContent || ''
    };
  }

  // 4. B4: All fail-closed refusal scenarios + preserved legacy TrackTierTests contract
  {
    const h999 = createHarness({ page: 'track', hash: '#tier=landmarks&reading=999&bible=douay-rheims' });
    await flush(h999);
    out.refusal_999 = {
      hash: h999.location.hash,
      text: (h999.document.querySelector('.refusal-block') || {}).textContent || '',
      hashStats: h999.getHashStats()
    };

    const habc = createHarness({ page: 'track', hash: '#tier=landmarks&reading=abc' });
    await flush(habc);
    out.refusal_abc = {
      hash: habc.location.hash,
      text: (habc.document.querySelector('.refusal-block') || {}).textContent || ''
    };

    // Same-tier hashchange to out-of-tier reading (reading in full-account, not landmarks)
    const hout = createHarness({ page: 'track', hash: '#tier=landmarks&reading=1&bible=douay-rheims' });
    await flush(hout);
    hout.fireHashChange('#tier=landmarks&reading=' + req.fullOnlyOrder + '&bible=douay-rheims');
    await flush(hout);
    out.refusal_out_of_tier = {
      hash: hout.location.hash,
      text: (hout.document.querySelector('.refusal-block') || {}).textContent || '',
      links: hout.document.querySelectorAll('.refusal-link').map((a) => a.href),
      hashStats: hout.getHashStats()
    };

    const hper = createHarness({ page: 'track', hash: '#tier=landmarks&period=no-such' });
    await flush(hper);
    out.refusal_period = {
      hash: hper.location.hash,
      text: (hper.document.querySelector('.refusal-block') || {}).textContent || ''
    };

    const hbib = createHarness({ page: 'track', hash: '#tier=landmarks&reading=1&bible=nabre' });
    await flush(hbib);
    out.refusal_bible = {
      hash: hbib.location.hash,
      text: (hbib.document.querySelector('.refusal-block') || {}).textContent || '',
      passages: hbib.document.querySelectorAll('.passage').length
    };

    // Cold-review regression 2a: track switch out of refusal restores orient & printReady
    const hrec1 = createHarness({ page: 'track', hash: '#tier=landmarks&reading=999&bible=douay-rheims' });
    await flush(hrec1);
    const tsRec1 = hrec1.byId.get('track-select');
    tsRec1.value = 'story';
    tsRec1.dispatch('change');
    await flush(hrec1);
    const printBtnRec1 = hrec1.document.querySelectorAll('button').find((b) => (b.className || '').includes('print-action'));
    out.recovery_track_switch = {
      hasRefusal: Boolean(hrec1.document.querySelector('.refusal-block')),
      h1: hrec1.byId.get('track-name').textContent,
      printDisabled: printBtnRec1 ? Boolean(printBtnRec1.disabled) : null,
      hash: hrec1.location.hash
    };

    // Cold-review regression 2b: bible switch after compound invalid-reading + invalid-bible clears refusal
    const hrec2 = createHarness({ page: 'track', hash: '#tier=landmarks&reading=999&bible=nabre' });
    await flush(hrec2);
    const bsRec2 = hrec2.byId.get('bible-select');
    bsRec2.value = 'douay-rheims';
    bsRec2.dispatch('change');
    await flush(hrec2);
    out.recovery_compound_bible = {
      hasRefusal: Boolean(hrec2.document.querySelector('.refusal-block')),
      bible: bsRec2.value,
      hash: hrec2.location.hash
    };

    // Preserved TrackTierTests contract: unknown #tier=narrative&reading=47
    const hnar = createHarness({ page: 'track', hash: '#tier=narrative&reading=47&bible=douay-rheims' });
    await flush(hnar);
    out.legacy_narrative = {
      track: hnar.byId.get('track-select').value,
      hash: hnar.location.hash,
      notice: (hnar.document.querySelector('.diverted') || {}).textContent || '',
      hashStats: hnar.getHashStats()
    };

    // Preserved TrackTierTests contract: narrowing full-account reading 47 -> landmarks
    const hnarrow = createHarness({ page: 'track', hash: '#tier=full-account&reading=47&bible=douay-rheims' });
    await flush(hnarrow);
    const ts = hnarrow.byId.get('track-select');
    ts.value = 'landmarks';
    ts.dispatch('change');
    await flush(hnarrow);
    out.narrowed_47 = {
      track: ts.value,
      notice: (hnarrow.document.querySelector('.diverted') || {}).textContent || ''
    };
  }

  // 5. S8: Boot failure replaces Loading text and disables all selects
  {
    const hfail = createHarness({ page: 'track', search: '?plan=no-such-plan' });
    await flush(hfail);
    out.boot_failure = {
      h1: hfail.byId.get('track-name').textContent,
      error: (hfail.document.querySelector('.error') || {}).textContent || '',
      selects: ['track-select', 'reading-select', 'bible-select'].map((id) => ({
        id,
        disabled: hfail.byId.get(id).disabled,
        text: hfail.byId.get(id).textContent
      }))
    };
  }

  // Same plan identities and Bible files on the nested Spanish route.
  {
    const es = { lang: 'es-US', page: 'track' };
    const h = createHarness({ ...es, hash: '#tier=story&reading=1', narrow: true });
    await flush(h);
    const doc = h.document;
    const bible = h.byId.get('bible-select');
    out.spanish = {
      title: doc.title,
      reference: doc.querySelector('.entry-ref').textContent,
      note: doc.querySelector('.reading-note-body').textContent,
      heading: doc.querySelector('.chapter-mark').textContent,
      languages: doc.querySelectorAll('.passage').map((p) => p.lang),
      verse: doc.querySelector('.verse').textContent,
      bible: bible.value,
      meta: doc.querySelector('.entry-meta').textContent,
      hash: h.location.hash,
      counterpart: h.byId.get('counterpart').href,
      mobile: h.byId.get('mobile-position').textContent,
      next: h.byId.get('mobile-next').getAttribute('aria-label'),
      catena: doc.querySelector('.catena-link').href,
      copy: doc.querySelector('.page-action--copy').textContent,
      print: doc.querySelector('.page-action--print').textContent,
      fetches: h.getFetchLog()
    };
    doc.querySelector('.reading-action-read').dispatch('click');
    bible.value = 'clementine-vulgate';
    bible.dispatch('change');
    await flush(h);
    out.spanish.latin = {
      counterpart: h.byId.get('counterpart').href,
      meta: doc.querySelector('.entry-meta').textContent,
      language: doc.querySelector('.passage').lang
    };
    h.fireHashChange('#tier=story&period=patriarchs&bible=torres-amat');
    await flush(h);
    out.spanish.period = {
      title: doc.querySelector('.entry-title').textContent,
      counterpart: h.byId.get('counterpart').href,
      mobile: h.byId.get('mobile-position').textContent
    };
    h.fireHashChange('#tier=story');
    await flush(h);
    out.spanish.links = doc.querySelectorAll('a').map((a) => a.href);
    h.fireHashChange('#tier=story&reading=1&bible=unknown');
    await flush(h);
    out.spanish.refusal = doc.querySelector('.refusal-block').textContent;
    out.spanish.refusedHash = h.location.hash;
    out.spanish.refusedCounterpart = h.byId.get('counterpart').href;
    const hp = createHarness({ ...es, page: 'index', storageMap: h.storageMap });
    await flush(hp);
    out.spanish.overview = {
      title: hp.document.title,
      resume: hp.document.querySelector('.resume-card').textContent,
      labels: hp.document.querySelectorAll('.track-link').map((a) => a.textContent),
      paragraphs: hp.document.querySelectorAll('.omissions-fold p').length
    };
    const en = createHarness({ page: 'track', hash: '#tier=story&reading=1', storageMap: h.storageMap });
    await flush(en);
    out.spanish.englishBible = en.byId.get('bible-select').value;
    out.spanish.englishRead = en.document.querySelector('.reading-action-read').getAttribute('aria-pressed');
    const incomplete = createHarness({ ...es, partial: true, hash: '#tier=story&reading=1' });
    await flush(incomplete);
    out.spanish.incomplete = incomplete.document.querySelector('.error').textContent;
  }

  process.stdout.write(JSON.stringify(out));
})().catch((err) => {
  process.stderr.write(String(err && err.stack || err) + '\n');
  process.exit(1);
});
"""


@unittest.skipIf(NODE is None, "node is required for track/plan runtime replay")
class ScriptureTrackAndPlanRuntimeTest(unittest.TestCase):
    """End-to-end headless DOM replay of real track.js and plan.js over real corpus JSON."""

    @classmethod
    def setUpClass(cls) -> None:
        plan = load_plan()
        full_only = next(
            r for p in plan["periods"] for r in p["readings"]
            if r["tier"] == "full-account" and int(r["order"]) < 20
        )
        result = subprocess.run(
            ["node", "-e", RUNTIME_RUNNER],
            input=json.dumps({
                "core": str(SHARED / "browser-core.js"),
                "model": str(SCRIPTURE / "plan-model.js"),
                "track": str(SCRIPTURE / "track.js"),
                "plan": str(SCRIPTURE / "plan.js"),
                "dataRoot": str(DATA),
                "biblesRoot": str(BIBLES),
                "fullOnlyOrder": str(full_only["order"]),
            }),
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            raise AssertionError(result.stderr)
        cls.seen = json.loads(result.stdout)
        cls.full_only = full_only

    def test_navigation_back_button_refusals_paragraphs_mobile_and_persistence(self) -> None:
        seen, full_only = self.seen, self.full_only

        # B2: Arrival at #tier=story canonicalizes with replaceHash (ZERO pushed history entries!)
        self.assertEqual(seen["story_orient"]["hashStats"]["writes"], 0)
        self.assertGreaterEqual(seen["story_orient"]["hashStats"]["replaces"], 1)
        self.assertEqual(len(seen["story_orient"]["hashStats"]["stack"]), 1)

        # B3: No doubled article in H1 or title!
        self.assertEqual(seen["story_orient"]["h1"], "The Story track")
        self.assertNotIn("The The ", seen["story_orient"]["h1"])
        self.assertEqual(seen["story_orient"]["title"], "The Story track — The Story of Salvation · Triptych")

        # B5 + M10 + S3 + S7 + S9
        self.assertEqual(seen["story_orient"]["readingSelectVal"], "")
        self.assertEqual(seen["story_orient"]["placeholderVal"], "")
        self.assertIn("Genesis", seen["story_orient"]["firstReadingText"])
        self.assertTrue(seen["story_orient"]["railFirstText"].startswith("1. "))
        self.assertEqual(seen["story_orient"]["nestedP"], 0)
        self.assertTrue(seen["story_orient"]["hasPrintLink"])
        self.assertTrue(seen["story_orient"]["hasCalLink"])

        # B5 + S1 + S13: Selecting Reading 1 renders paragraphs & Catena links
        self.assertEqual(seen["reading_one"]["title"], "Creation and the seventh day")
        self.assertNotIn("the The ", seen["reading_one"]["meta"])
        self.assertGreater(seen["reading_one"]["passages"], 2)
        self.assertIn("../catena/#book=Gen&chapter=1&bible=douay-rheims", seen["reading_one"]["catenaHrefs"])
        self.assertEqual(seen["reading_one"]["readBtnBefore"], "false")

        # S4 + S6: Toggle read, switch bible (no scroll jump), then step next (scrolls to top!)
        self.assertEqual(seen["after_toggle_and_bible"]["readBtnAfter"], "true")
        self.assertIn("bible=clementine-vulgate", seen["after_toggle_and_bible"]["hash"])
        self.assertEqual(seen["after_toggle_and_bible"]["scrollCalls"], 0)
        self.assertGreaterEqual(seen["after_step_scroll"]["scrollCalls"], 1)

        # S4: Saved translation restored when #bible= omitted, using replaceHash (no history trap)
        self.assertEqual(seen["restored_bible"]["bible"], "clementine-vulgate")
        self.assertEqual(seen["restored_bible"]["hashStats"]["writes"], 0)

        # S4 + M4 + M7 + M8: plan.js front door
        self.assertFalse(seen["plan_front"]["lede"].startswith("The Story of Salvation:"))
        self.assertEqual(seen["plan_front"]["title"], "The Story of Salvation · Triptych")
        self.assertTrue(seen["plan_front"]["hasResume"])
        self.assertFalse(seen["plan_front"]["fetchedBibles"])
        self.assertEqual(seen["plan_front"]["lists"], [5])

        # S2: Mobile arrival on #reading=1 collapses chrome & shows compact mobile bar
        self.assertFalse(seen["mobile_arrival"]["chromeOpen"])
        self.assertFalse(seen["mobile_arrival"]["mobileBarHidden"])
        self.assertIn("1 /", seen["mobile_arrival"]["mobilePos"])

        # S5: Period 2 uses track-local start numbering (> 1)
        self.assertGreater(seen["period_numbering"]["start"], 1)
        self.assertEqual(seen["period_numbering"]["firstItemVal"], seen["period_numbering"]["start"])
        self.assertIn("in the Landmarks track", seen["period_numbering"]["meta"])

        # B4: Fail-closed invalid deep links preserve hashes and never push history
        self.assertIn("reading=999", seen["refusal_999"]["hash"])
        self.assertIn("999", seen["refusal_999"]["text"])
        self.assertEqual(seen["refusal_999"]["hashStats"]["writes"], 0)

        self.assertIn("reading=abc", seen["refusal_abc"]["hash"])
        self.assertIn("abc", seen["refusal_abc"]["text"])

        self.assertIn(f"reading={full_only['order']}", seen["refusal_out_of_tier"]["hash"])
        self.assertIn("The Full Account track", seen["refusal_out_of_tier"]["text"])
        self.assertTrue(any("tier=full-account" in h for h in seen["refusal_out_of_tier"]["links"]))
        self.assertEqual(seen["refusal_out_of_tier"]["hashStats"]["writes"], 0)

        self.assertIn("period=no-such", seen["refusal_period"]["hash"])
        self.assertIn("no-such", seen["refusal_period"]["text"])

        self.assertIn("bible=nabre", seen["refusal_bible"]["hash"])
        self.assertIn("nabre", seen["refusal_bible"]["text"])
        self.assertEqual(seen["refusal_bible"]["passages"], 0)

        # Post-remediation cold-review refusal-recovery regressions
        self.assertFalse(seen["recovery_track_switch"]["hasRefusal"])
        self.assertEqual(seen["recovery_track_switch"]["h1"], "The Story track")
        self.assertIn("tier=story", seen["recovery_track_switch"]["hash"])
        self.assertFalse(seen["recovery_compound_bible"]["hasRefusal"])
        self.assertEqual(seen["recovery_compound_bible"]["bible"], "douay-rheims")
        self.assertIn("bible=douay-rheims", seen["recovery_compound_bible"]["hash"])

        # B4 + TrackTierTests preserved contract
        self.assertEqual(seen["legacy_narrative"]["track"], "landmarks")
        self.assertIn("tier=landmarks", seen["legacy_narrative"]["hash"])
        self.assertIn("no “narrative” track", seen["legacy_narrative"]["notice"])
        self.assertIn("Landmarks track is shown", seen["legacy_narrative"]["notice"])
        self.assertNotIn("smaller selection", seen["legacy_narrative"]["notice"])
        self.assertEqual(seen["legacy_narrative"]["hashStats"]["writes"], 0)

        self.assertEqual(seen["narrowed_47"]["track"], "landmarks")
        self.assertIn("not in the Landmarks track, which is the smaller selection", seen["narrowed_47"]["notice"])
        self.assertIn("nearest reading before it", seen["narrowed_47"]["notice"])

        # S8: Boot failure replaces Loading text and disables all 3 selects
        self.assertNotIn("Loading", seen["boot_failure"]["h1"])
        self.assertIn("no-such-plan", seen["boot_failure"]["error"])
        for sel in seen["boot_failure"]["selects"]:
            self.assertTrue(sel["disabled"], sel["id"])
            self.assertNotIn("Loading", sel["text"])

    def test_spanish_reader_and_language_switch(self) -> None:
        es = self.seen["spanish"]
        self.assertIn("La creación y el séptimo día", es["title"])
        self.assertEqual(es["reference"], "Génesis 1, 1-2, 3")
        self.assertIn("Vigilia Pascual", es["note"])
        self.assertEqual(es["heading"], "Capítulo 1")
        self.assertEqual(set(es["languages"]), {"es"})
        self.assertIn("En el principio crió Dios", es["verse"])
        self.assertEqual(es["bible"], "torres-amat")
        self.assertIn("numeración de la Vulgata", es["meta"])
        self.assertEqual(es["hash"], "#tier=story&reading=1&bible=torres-amat")
        self.assertTrue(self.seen["reading_one"]["languageLink"].endswith("/es/scripture/track.html" + es["hash"]))
        self.assertTrue(es["counterpart"].endswith("/scripture/track.html#tier=story&reading=1&bible=douay-rheims"))
        self.assertEqual(es["mobile"], "Lectura 1 / 120")
        self.assertEqual(es["next"], "Lectura siguiente")
        self.assertEqual(es["catena"], "../../catena/#book=Gen&chapter=1&bible=torres-amat")
        self.assertEqual(es["copy"], "Copiar enlace a la lectura")
        self.assertIn("Imprimir", es["print"])
        self.assertIn("../../browse/torres-amat/chapters/Gen/1.json", es["fetches"])
        self.assertIn("bible=clementine-vulgate", es["latin"]["counterpart"])
        self.assertIn("Vulgata clementina", es["latin"]["meta"])
        self.assertEqual(es["latin"]["language"], "la")
        self.assertEqual(es["period"]["title"], "Los patriarcas")
        self.assertIn("period=patriarchs", es["period"]["counterpart"])
        self.assertEqual(es["period"]["mobile"], "Período 2 / 12")
        self.assertIn("../reading-plans/narrative-spine-story-torres-amat.html", es["links"])
        self.assertIn("calendars/index.html", es["links"])
        self.assertIn("Traducción no disponible", es["refusal"])
        self.assertIn("bible=unknown", es["refusedHash"])
        self.assertTrue(es["refusedCounterpart"].endswith(es["refusedHash"]))
        self.assertEqual(es["englishBible"], "douay-rheims")
        self.assertEqual(es["englishRead"], "true")
        self.assertIn("no está disponible", es["incomplete"].lower())
        self.assertEqual(es["overview"]["labels"], ["Hitos", "La historia", "El relato completo"])
        self.assertEqual(es["overview"]["title"], "La historia de la salvación · Triptych")
        self.assertIn("La creación y el séptimo día", es["overview"]["resume"])
        self.assertGreater(es["overview"]["paragraphs"], 10)


if __name__ == "__main__":
    unittest.main()
