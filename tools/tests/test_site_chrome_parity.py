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

    def test_landing_tables_and_rite_links_in_both_languages(self) -> None:
        site = self.tool
        # Use the real browser routes without provisioning the reading data.
        with mock.patch.object(site, "web_data_manifest_path", return_value=Path(__file__)), \
                mock.patch.object(site, "browser_products_declared", return_value=False):
            for prefix in ("", "es/"):
                home = site.render_source_page(prefix + "README.md", prefix + "index.html", set(), False, {})
                self.assertEqual(home.count("catalogue-two-column"), 2)
                source = prefix + "library/liturgy.md"
                page = site.render_source_page(source, site.PAGE_MAP[source], set(), False, {})
                self.assertEqual(page.count("catalogue-two-column"), 1)
                positions = [page.index(href) for href in (
                    'liturgy/day.html', 'href="traditional-latin-mass.html"',
                    'href="novus-ordo-liturgy.html"', 'id="liturgical-history"', 'history/index.html?view=timeline')]
                self.assertEqual(positions, sorted(positions))
                if prefix:
                    self.assertIn('Todos los documentos<span class="catalogue-language"> (en inglés)</span></a>', home)
                    for rendered in (home, page):
                        self.assertIn('Misal de hoy</a>', rendered)
                        self.assertIn('menús en inglés', rendered)
                        self.assertIn('class="planned-tag">Previsto', rendered)
                    self.assertIn('El rito romano de 1962</a>', page)
                else:
                    self.assertNotIn("catalogue-language", home + page)

    def test_catalogue_language_marker_respects_existing_labels_and_local_links(self) -> None:
        content = (
            '<a href="../../web/claude/example.html"><strong>Guía</strong></a>'
            '<a href="../../print/gpt/example.html?print=1">en inglés<span class="catalogue-format"> PDF</span></a>'
            '<a href="faith.html">Fe</a><a href="#top">Inicio</a><a href="https://example.org/">Otro</a>'
        )
        mark = self.tool.mark_cross_language_links
        args = ("es/library/liturgy.html", "es-US")
        result = mark(content, *args, catalogue=True)
        self.assertIn('<strong>Guía</strong><span class="catalogue-language"> (en inglés)</span></a>', result)
        self.assertEqual(result.count("catalogue-language"), 1)
        self.assertEqual(result.count('hreflang="en-US"'), 2)
        self.assertEqual(mark(result, *args, catalogue=True), result)
        self.assertNotIn("catalogue-language", mark(content, *args))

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
            mock.patch.object(self.tool, "browser_products_declared", return_value=False),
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

    def test_planned_tags_are_consistent_across_english_spanish_catalogs_calendars_and_scripts(self) -> None:
        # 1. Both EN and ES catalogue tables wrap every Planned/Previsto absent cell
        #    in `.planned-tag` (without cross-language note), while cross-language
        #    links in ES carry `.planned-tag` WITH `.planned-tag__note` and uniform
        #    `.catalogue-sep` middle dots.
        import markdown
        for rel, tag in (
            ("library/novus-ordo-liturgy.md", "en-US"),
            ("es/library/novus-ordo-liturgy.md", "es-US"),
            ("library/traditional-latin-mass.md", "en-US"),
            ("es/library/traditional-latin-mass.md", "es-US"),
            ("es/library/faith.md", "es-US"),
            ("es/README.md", "es-US"),
        ):
            with self.subTest(page=rel):
                md_text = (ROOT / rel).read_text(encoding="utf-8")
                rendered = markdown.markdown(
                    md_text, extensions=self.tool.MARKDOWN_EXTENSIONS, output_format="html5"
                )
                marked = self.tool.mark_catalogue_tables(rendered, tag, rel)
                if tag != "en-US":
                    marked = self.tool.mark_planned_tags(marked, tag)
                token = self.tool.site_strings(tag)["planned"]
                tds = re.findall(r"<td\b[^>]*>.*?</td>", marked, re.DOTALL)
                for td in tds:
                    stripped = re.sub(
                        r'<span class="planned-tag">.*?</span>(?:</span>)?',
                        "",
                        td,
                        flags=re.DOTALL,
                    )
                    self.assertIsNone(
                        re.search(r"(?<![\w-])" + re.escape(token) + r"(?![\w-])", stripped),
                        f"bare {token!r} left outside .planned-tag in {rel}: {td}",
                    )
                    if "catalogue-absent" in td:
                        self.assertNotIn("planned-tag__note", td)
                if rel == "es/library/faith.md":
                    self.assertIn('</span><span class="catalogue-sep"> · </span><a', marked)

        # 2. 1962 Spanish catalog does not repeat Previsto on sibling links in one cell/line.
        tlm_es = (ROOT / "es/library/traditional-latin-mass.md").read_text(encoding="utf-8")
        self.assertNotIn("· Previsto · [Manual del instructor]", tlm_es)
        self.assertNotIn("· Previsto · [Tarjetas de indicaciones]", tlm_es)
        self.assertNotIn("· Previsto · [El juicio]", tlm_es)

        # 3. Spanish calendar hubs use the uniform `Previsto · <a ...>` legal link pattern.
        years = range(2026, 2037)
        cal_payloads = {
            prof.route(year): {"events": 100, "bytes": b"ics"}
            for prof in self.tool._calendar_ics.profiles_for("es-US")
            for year in years
        }
        plan_payloads = {
            feed.route(year): {"events": 100, "bytes": b"ics"}
            for feed in self.tool._reading_plan_ics.feeds_by_id("es-US").values()
            for year in years
        }
        with mock.patch.object(self.tool, "native_print_pages", return_value={"readers": {}}):
            cal_html = self.tool.render_calendar_ics_page(False, {}, cal_payloads, "es-US")
            plan_html = self.tool.render_reading_plan_ics_page(False, {}, plan_payloads, "es-US")
        for name, page in (("liturgy-ics", cal_html), ("scripture-ics", plan_html)):
            with self.subTest(page=name):
                self.assertIn(
                    f'{self.tool.planned_tag("es-US")} · <a href="../../../license.html" hreflang="en-US">licencia de Triptych</a> (CC BY 4.0).',
                    page,
                )
                self.assertIn(
                    f'{self.tool.planned_tag("es-US")} · <a href="../../../third-party.html" hreflang="en-US">aviso sobre materiales de terceros</a>. Ambos documentos están en inglés.',
                    page,
                )
                self.assertNotIn("(CC BY 4.0; <span", page)

        # 4. propers-table.js renders cycle-filter fallback cells with `.planned-tag`.
        propers_js = (ROOT / "release/public-alpha/assets/propers-table.js").read_text(encoding="utf-8")
        self.assertIn('plannedTag.className = "planned-tag";', propers_js)
        self.assertNotIn('absentText.className = "catalogue-absent-text";', propers_js)

        # 5. Spanish Scripture track renders `.planned-tag` on Catena Omnia cross-links.
        track_js = (ROOT / "src/web/browser/scripture/track.js").read_text(encoding="utf-8")
        self.assertIn("T.el('span', 'planned-tag', 'Previsto')", track_js)
        self.assertNotIn("Catena Omnia (en inglés)", track_js)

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
