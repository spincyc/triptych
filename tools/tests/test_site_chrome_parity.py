"""Regression tests for EN/ES chrome parity, Spanish native print, nav state, and CSS polish."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
NODE = shutil.which("node")


def load_public_alpha():
    from tools.tests.test_public_alpha import load_tool
    return load_tool()


class SiteChromeParityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tool = load_public_alpha()

    def test_spanish_home_and_liturgy_avoid_contradictory_menus_label_and_unify_terms(self) -> None:
        es_readme = (ROOT / "es/README.md").read_text(encoding="utf-8")
        es_liturgy = (ROOT / "es/library/liturgy.md").read_text(encoding="utf-8")
        self.assertNotIn("Menús en español", es_readme)
        self.assertNotIn("Menús en español", es_liturgy)
        self.assertIn("(Previsto · menús en inglés)", es_readme)
        self.assertIn("(Previsto · menús en inglés)", es_liturgy)
        self.assertIn("[Catálogo de libros eucarísticos](../../history/?view=catalogue)", es_liturgy)
        self.assertNotIn("[Catálogo de fuentes](../../history/?view=catalogue)", es_liturgy)

        for name in ("index.html", "track.html"):
            text = (ROOT / "src/web/browser/es/scripture" / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                self.assertNotIn("Encíclicas pontificias", text)
                self.assertIn("Encíclicas papales", text)
                self.assertIn('<span class="page-mark" aria-hidden="true">α</span>', text)

    def test_native_print_pages_localizes_spanish_publications_and_script_checks_lang(self) -> None:
        es_leaf = (
            "liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/"
            "propers/temporal/pc-s01-first-sunday-of-advent-year-b"
        )
        identity = f"publication:claude/{es_leaf}"
        reader = f"web/claude/{es_leaf}.html"
        doc_row = {
            "id": identity, "output_id": identity, "document": identity,
            "edition": "main", "title": "Primer Domingo de Adviento",
        }
        ctx = {
            "documents": {identity: doc_row},
            "source_revision": "a" * 40,
            "endpoint": "",
            "archives": {},
        }
        records = {("claude", es_leaf): ({"kind": "proper-postconciliar"}, {"role": "canonical"})}
        with (
            mock.patch.object(self.tool, "native_tex_declared", return_value=True),
            mock.patch.object(self.tool, "native_tex_context", return_value=ctx),
            mock.patch.object(self.tool, "load_manifest", return_value={}),
            mock.patch.object(self.tool, "publication_map", return_value={}),
            mock.patch.object(self.tool, "included_publications", return_value={("claude", es_leaf)}),
            mock.patch.object(self.tool, "included_document_pages", return_value={("claude", es_leaf): reader}),
            mock.patch.object(self.tool, "publication_source_records", return_value=records),
            mock.patch.object(self.tool, "source_print_pages", return_value={}),
            mock.patch.object(self.tool, "web_data_manifest_path", return_value=ROOT / "nonexistent.json"),
            mock.patch.object(self.tool, "web_browser_pages", return_value={}),
            self.tool.held_repository_inputs(),
        ):
            pages = self.tool.native_print_pages()["pages"]
        route = f"print/claude/{es_leaf}.html"
        self.assertIn(route, pages)
        body = pages[route]["html"]
        self.assertIn('lang="es-US"', body)
        self.assertIn("Edición de Claude · Estudio completo", body)
        self.assertIn(">Generar PDF</button>", body)
        self.assertIn(">Leer esta edición en línea</a>", body)
        self.assertNotIn("Generate PDF", body)
        self.assertNotIn("Read this edition online", body)

        native_js = (ROOT / "src/web/browser/shared/native-print.js").read_text(encoding="utf-8")
        self.assertIn("const es = document.documentElement?.lang === 'es-US';", native_js)
        self.assertNotIn("includes('/es/reading-plans/')", native_js)

    def test_header_triptych_mark_is_clickable_and_aria_current_underline_is_visible(self) -> None:
        layout = (ROOT / "release/public-alpha/layout.html").read_text(encoding="utf-8")
        self.assertIn(
            '<a class="triptych-mark" aria-hidden="true" tabindex="-1" href="{{HOME_PATH}}">',
            layout,
        )
        css = (ROOT / "release/public-alpha/assets/site.css").read_text(encoding="utf-8")
        self.assertRegex(
            css,
            r'\.site-header nav a\[aria-current="page"\]\s*\{[^}]*'
            r"text-decoration:\s*underline;[^}]*"
            r"text-decoration-thickness:\s*0\.16rem;[^}]*"
            r"text-underline-offset:\s*0\.35rem;",
        )

    def test_site_css_rem_breakpoints_heading_weight_and_ornament_clearance(self) -> None:
        css = (ROOT / "release/public-alpha/assets/site.css").read_text(encoding="utf-8")
        for px_query in ("760px", "761px", "900px"):
            self.assertNotIn(px_query, css)
        self.assertIn("@media (max-width: 47.5rem)", css)
        self.assertIn("@media (min-width: 47.5625rem)", css)
        self.assertIn("@media (min-width: 56.25rem)", css)
        self.assertRegex(css, r"h5\s*\{[^}]*font-style:\s*italic;[^}]*font-weight:\s*600;")
        self.assertIn(".page-catalog.section-toned {", css)

    def test_browser_core_css_and_encyclicals_scroll_fade(self) -> None:
        core_css = (ROOT / "src/web/browser/shared/browser-core.css").read_text(encoding="utf-8")
        self.assertIn('font-feature-settings: "smcp" 1, "locl" 0;', core_css)
        self.assertIn('font-feature-settings: "smcp" 0, "locl" 0;', core_css)
        site_css = (ROOT / "release/public-alpha/assets/site.css").read_text(encoding="utf-8")
        self.assertIn('font-feature-settings: "smcp" 0, "locl" 0;', site_css)
        enc_css = (ROOT / "src/web/browser/encyclicals/encyclicals.css").read_text(encoding="utf-8")
        self.assertIn("@supports (animation-timeline: scroll())", enc_css)
        self.assertIn("animation-timeline: scroll(self inline);", enc_css)
        self.assertIn("@keyframes enc-scroll-overflow", enc_css)

    def test_scripture_footer_nav_alignment_and_spanish_planned_tags(self) -> None:
        expected_core = [
            "../liturgy/day.html",
            "../liturgy/",
            "../catena/",
            "../history/?view=timeline",
            "../law/",
            "../texts/",
            "../sources/",
            "../encyclicals/",
        ]
        index_html = (ROOT / "src/web/browser/scripture/index.html").read_text(encoding="utf-8")
        nav_match = re.search(r'<nav class="page-footer-nav"[^>]*>(.*?)</nav>', index_html, re.DOTALL)
        self.assertIsNotNone(nav_match)
        hrefs = re.findall(r'href="([^"]+)"', nav_match.group(1))
        self.assertEqual(hrefs[:8], expected_core)
        self.assertEqual(
            hrefs[8:],
            ["../library/scripture.html", "calendars/index.html", "../liturgy/calendars/index.html"],
        )

        es_index = (ROOT / "src/web/browser/es/scripture/index.html").read_text(encoding="utf-8")
        es_nav = re.search(r'<nav class="page-footer-nav"[^>]*>(.*?)</nav>', es_index, re.DOTALL).group(1)
        anchors = re.findall(r'<a href="([^"]+)">(.*?)</a>', es_nav, re.DOTALL)
        for href, inner in anchors:
            if href.startswith("../../"):
                self.assertIn('class="planned-tag"', inner, href)
            else:
                self.assertNotIn('class="planned-tag"', inner, href)

    @unittest.skipIf(NODE is None, "node is required to evaluate browser-core.js")
    def test_language_name_respects_page_language_and_corpus_codes(self) -> None:
        script = r"""
        const fs = require('node:fs');
        const vm = require('node:vm');
        const source = fs.readFileSync('src/web/browser/shared/browser-core.js', 'utf8');
        function run(lang) {
          const ctx = vm.createContext({
            window: { location: { search: '', hash: '', pathname: '/', href: 'https://mystago.gy/' } },
            document: { documentElement: { lang }, currentScript: null, getElementById: () => null, querySelector: () => null },
            URL, URLSearchParams,
          });
          vm.runInContext(source, ctx);
          const T = ctx.window.Triptych;
          const codes = ['la', 'en', 'es', 'fr', 'de', 'it', 'pl', 'pt', 'nl', 'grc', 'el', 'he', 'syr', 'ar', 'hy', 'cop'];
          return Object.fromEntries(codes.map(c => [c, T.languageName(c)]));
        }
        process.stdout.write(JSON.stringify({ en: run('en-US'), es: run('es-US') }));
        """
        res = subprocess.run([NODE, "-e", script], cwd=ROOT, capture_output=True, text=True, check=True)
        got = json.loads(res.stdout)
        self.assertEqual(got["en"]["es"], "Spanish")
        self.assertEqual(got["es"]["es"], "Español")
        self.assertEqual(got["en"]["grc"], "Greek")
        self.assertEqual(got["es"]["grc"], "Griego")
        self.assertEqual(got["en"]["el"], "Greek")
        self.assertEqual(got["en"]["he"], "Hebrew")
        self.assertEqual(got["en"]["syr"], "Syriac")
        self.assertEqual(got["en"]["ar"], "Arabic")
        self.assertEqual(got["en"]["hy"], "Armenian")
        self.assertEqual(got["en"]["cop"], "Coptic")
        self.assertEqual(got["en"]["nl"], "Dutch")
        self.assertEqual(got["en"]["pt"], "Portuguese")
        self.assertEqual(got["es"]["la"], "Latín")
        self.assertEqual(got["es"]["en"], "Inglés")


if __name__ == "__main__":
    unittest.main()
