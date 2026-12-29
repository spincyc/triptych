#!/usr/bin/env python3
"""Chrome, brand-mark, preview-banner, legal/Spanish context, and CSS hygiene tests for Liturgy routes."""

from __future__ import annotations

import importlib.machinery
import importlib.util
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
LITURGY = ROOT / "src/web/browser/liturgy"
NODE = shutil.which("node")

PUBLISHED_LITURGY_PAGES = (
    "day.html",
    "day-reader.html",
    "index.html",
    "propers-reader.html",
    "editions.html",
    "order-of-mass.html",
)


def load_public_alpha():
    path = ROOT / "tools/public-alpha"
    loader = importlib.machinery.SourceFileLoader("liturgy_chrome_public_alpha", str(path))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    if spec is None:
        raise RuntimeError("could not load tools/public-alpha")
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def read(relative: str) -> str:
    return (LITURGY / relative).read_text(encoding="utf-8")


SHELL_CONTEXT_PROBE = r"""
const fs = require('node:fs');
const vm = require('node:vm');

class El {
  constructor(tag) {
    this.tagName = String(tag).toUpperCase();
    this.className = '';
    this.dataset = {};
    this.attrs = {};
    this.children = [];
    this.parentNode = null;
    this.textContent = '';
    this.listeners = {};
  }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return Object.prototype.hasOwnProperty.call(this.attrs, k) ? this.attrs[k] : null; }
  appendChild(child) {
    if (child.parentNode) {
      const i = child.parentNode.children.indexOf(child);
      if (i >= 0) child.parentNode.children.splice(i, 1);
    }
    child.parentNode = this;
    this.children.push(child);
    return child;
  }
  append(...nodes) { nodes.forEach(n => this.appendChild(n)); }
  replaceChild(next, old) {
    const i = this.children.indexOf(old);
    if (i < 0) return this.appendChild(next);
    old.parentNode = null;
    next.parentNode = this;
    this.children[i] = next;
    return old;
  }
  replaceChildren(...nodes) {
    this.children.forEach(c => { c.parentNode = null; });
    this.children = [];
    this.append(...nodes);
  }
  get lastElementChild() { return this.children[this.children.length - 1] || null; }
  addEventListener(name, fn) { (this.listeners[name] = this.listeners[name] || []).push(fn); }
  querySelector(sel) {
    if (sel === '.reader-masthead') return this._masthead || null;
    if (sel === '.reader-brand') return this._brand || null;
    if (sel === '[data-reader-details]') return this._details || null;
    return null;
  }
  querySelectorAll() { return []; }
}

function collectLinks(node, out = []) {
  if (!node) return out;
  if (node.tagName === 'A') {
    const planned = (node.children || []).some(c => c.className === 'planned-tag');
    out.push({ text: node.textContent, href: node.getAttribute('href'), hreflang: node.getAttribute('hreflang'), planned });
  }
  (node.children || []).forEach(c => collectLinks(c, out));
  return out;
}

function runScenario(cfg) {
  const winListeners = {};
  const location = {
    origin: 'https://mystago.gy',
    href: 'https://mystago.gy/liturgy/day.html' + (cfg.search || '') + (cfg.hash || ''),
    search: cfg.search || '',
    hash: cfg.hash || '',
    pathname: '/liturgy/day.html',
  };
  const brand = new El('a');
  brand.setAttribute('href', '../index.html');
  brand.setAttribute('aria-label', 'Triptych home');
  const masthead = new El('div');
  masthead._brand = brand;
  const details = new El('div');
  const existing = new El('section');
  existing.className = 'details-section';
  details.appendChild(existing);
  const shellRoot = new El('div');
  shellRoot._masthead = masthead;
  shellRoot._details = details;
  const reading = new El('main');
  const observers = [];
  class FakeMutationObserver {
    constructor(cb) { this.cb = cb; observers.push(this); }
    observe() {}
  }
  const window = {
    location,
    innerHeight: 900,
    scrollY: 0,
    addEventListener(ev, fn) { (winListeners[ev] = winListeners[ev] || []).push(fn); },
  };
  const document = {
    referrer: cfg.referrer || '',
    createElement: tag => new El(tag),
    addEventListener() {},
    documentElement: { scrollHeight: 1000 },
    body: { scrollHeight: 1000 },
  };
  const ctx = vm.createContext({
    window, document, URL, URLSearchParams, MutationObserver: FakeMutationObserver,
    requestAnimationFrame: fn => fn(), setTimeout, clearTimeout,
  });
  ctx.globalThis = ctx;
  vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), ctx);
  ctx.TriptychReaderShell.create({ root: shellRoot, reading });

  function snapshot() {
    const footer = details.lastElementChild;
    return {
      brandHref: brand.getAttribute('href'),
      brandLabel: brand.getAttribute('aria-label'),
      footerClass: footer && footer.className,
      footerLinks: collectLinks(footer),
      childCount: details.children.length,
    };
  }

  const out = { initial: snapshot() };
  if (cfg.nextHash !== undefined) {
    location.hash = cfg.nextHash;
    location.href = 'https://mystago.gy/liturgy/day.html' + (cfg.search || '') + cfg.nextHash;
    (winListeners.hashchange || []).forEach(fn => fn());
    out.afterHash = snapshot();
  }
  if (cfg.replaceDetails) {
    details.replaceChildren(new El('section'));
    observers.forEach(o => o.cb());
    out.afterReplace = snapshot();
  }
  return out;
}

const scenarios = JSON.parse(process.argv[2]);
process.stdout.write(JSON.stringify(scenarios.map(runScenario)));
"""


class LiturgyChromeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.public_alpha = load_public_alpha()

    def test_all_six_published_liturgy_pages_use_three_panel_brand_mark(self) -> None:
        for name in PUBLISHED_LITURGY_PAGES:
            with self.subTest(page=name):
                source = read(name)
                self.assertEqual(
                    source.count('<span class="reader-brand-mark" aria-hidden="true"><i></i><i></i><i></i></span>'),
                    1,
                )
                self.assertNotIn('<span class="reader-brand-mark" aria-hidden="true"></span>', source)

    def test_brand_mark_css_uses_canonical_three_hollow_panel_grid(self) -> None:
        instrument = read("reader-instrument.css")
        workspace = read("reader-workspace.css")
        self.assertIn("grid-template-columns: repeat(3, 0.34rem);", instrument)
        self.assertIn(".reader-instrument .reader-brand-mark i {", instrument)
        self.assertIn(".reader-instrument .reader-brand-mark i:nth-child(2) { height: 1.3rem; }", instrument)
        self.assertNotIn("linear-gradient(var(--instrument-ink)", instrument)
        self.assertNotIn("linear-gradient(CanvasText", instrument)
        self.assertIn("grid-template-columns: repeat(3, min(0.34rem, 5.5px));", workspace)
        self.assertNotIn("background-size:", workspace)

    def test_preview_release_banner_is_not_hidden_on_liturgy_routes(self) -> None:
        instrument = read("reader-instrument.css")
        self.assertNotIn("body:has(.reader-instrument) > .release-banner", instrument)
        for name in ("day.html", "index.html", "editions.html", "order-of-mass.html"):
            with self.subTest(page=name):
                built = self.public_alpha.render_browser_page(
                    LITURGY / name, f"liturgy/{name}", True, {}
                )
                self.assertIn('<aside class="release-banner preview"', built)

    def test_titles_are_never_double_branded_and_page_browser_is_never_duplicated(self) -> None:
        for name in PUBLISHED_LITURGY_PAGES:
            with self.subTest(page=name):
                source = read(name)
                title_match = re.search(r"<title>(.*?)</title>", source)
                self.assertIsNotNone(title_match)
                self.assertNotIn("Triptych", title_match.group(1))
                parts = self.public_alpha.browser_page_parts(LITURGY / name, f"liturgy/{name}")
                classes = parts["page_class"].split()
                self.assertEqual(classes.count("page-browser"), 1, parts["page_class"])
                built = self.public_alpha.render_browser_page(
                    LITURGY / name, f"liturgy/{name}", False, {}
                )
                built_title = re.search(r"<title>(.*?)</title>", built)
                self.assertIsNotNone(built_title)
                self.assertEqual(built_title.group(1).count("Triptych"), 1, built_title.group(1))

    def test_css_typography_and_media_query_hygiene(self) -> None:
        instrument = read("reader-instrument.css")
        shell = read("reader-shell.css")
        compare = read("reader-compare-view.css")
        self.assertIn("font: 9pt var(--instrument-serif);", instrument)
        self.assertNotIn("9pt Georgia, serif", instrument)
        self.assertIn("@media (max-width: 35rem)", instrument)
        self.assertNotIn("@media (max-width: 560px)", instrument)
        self.assertIn("font: 600 0.73rem/1.15 var(--sans);", shell)
        self.assertNotIn("font: 650 ", shell)
        self.assertNotIn("52.0625rem", compare)
        self.assertIn("@media screen and (width > 52rem)", compare)

    @unittest.skipIf(NODE is None, "node is not installed")
    def test_shell_respects_spanish_context_and_attaches_quiet_legal_links(self) -> None:
        scenarios = [
            {"hash": "#date=2026-08-02&orations=en", "replaceDetails": True},
            {"hash": "#bible=torres-amat&orations=es", "nextHash": "#date=2026-08-02&orations=en"},
            {"search": "?lang=es", "hash": ""},
            {"referrer": "https://mystago.gy/es/library/liturgy.html", "hash": ""},
            {"hash": "#lang=la-es"},
        ]
        run = subprocess.run(
            [NODE, "-e", SHELL_CONTEXT_PROBE, str(LITURGY / "reader-shell.js"), json.dumps(scenarios)],
            cwd=ROOT, text=True, capture_output=True, check=False,
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        results = json.loads(run.stdout)

        en_initial = results[0]["initial"]
        self.assertEqual(en_initial["brandHref"], "../index.html")
        self.assertEqual(en_initial["brandLabel"], "Triptych home")
        self.assertEqual(en_initial["footerClass"], "details-site-context")
        en_hrefs = [row["href"] for row in en_initial["footerLinks"]]
        self.assertEqual(
            en_hrefs,
            ["../index.html", "../es/index.html", "../about.html", "../license.html", "../third-party.html", "../contributing.html"],
        )
        self.assertEqual(
            [row["href"] for row in en_initial["footerLinks"] if row["planned"]],
            ["../es/index.html"],
        )
        # Re-attached cleanly after populateDetails() replaces children.
        self.assertEqual(results[0]["afterReplace"]["footerClass"], "details-site-context")
        self.assertEqual(results[0]["afterReplace"]["childCount"], 2)

        es_hash = results[1]
        self.assertEqual(es_hash["initial"]["brandHref"], "../es/index.html")
        self.assertEqual(es_hash["initial"]["brandLabel"], "Triptych — Inicio")
        es_hrefs = [row["href"] for row in es_hash["initial"]["footerLinks"]]
        self.assertEqual(
            es_hrefs,
            ["../es/index.html", "../index.html", "../es/about.html", "../license.html", "../third-party.html", "../es/contributing.html"],
        )
        self.assertEqual(
            [row["href"] for row in es_hash["initial"]["footerLinks"] if row["planned"]],
            ["../license.html", "../third-party.html"],
        )
        self.assertEqual(es_hash["afterHash"]["brandHref"], "../index.html")

        for idx in (2, 3, 4):
            self.assertEqual(results[idx]["initial"]["brandHref"], "../es/index.html", idx)


if __name__ == "__main__":
    unittest.main()
