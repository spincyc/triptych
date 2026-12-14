"""The site's languages: string tables, mirrored chrome pages, layout parity.

guidance/corpus-browser-implementation.md, "Site languages", owns the rules
these tests hold. The repository tests run the real record and the real
mirrors; the fixture tests build a two-language site in a temporary root.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _publication_reader as reader  # noqa: E402
import _site_chrome as chrome  # noqa: E402
import _site_languages as languages  # noqa: E402
import _site_parity as parity  # noqa: E402

ES_LEAF = ("liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/"
           "propers/temporal/pc-s01-first-sunday-of-advent-year-b")
EN_LEAF = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
           "propers/temporal/pc-s01-first-sunday-of-advent-year-b")


def english_chrome_sources(root: Path = ROOT) -> list[str]:
    return ["README.md", "ABOUT.md", "CONTRIBUTING.md"] + sorted(
        path.relative_to(root).as_posix() for path in (root / "library").glob("*.md"))


class RecordTest(unittest.TestCase):
    def test_every_language_has_the_default_table_keys(self):
        english = chrome.strings("en-US")
        spanish = chrome.strings("es-US")
        self.assertEqual(set(english), set(spanish))
        for key, value in english.items():
            if isinstance(value, dict):
                self.assertEqual(set(value), set(spanish[key]), key)
        self.assertEqual(spanish["planned"], "Previsto")
        self.assertEqual(spanish["language_name"], "Español")

    def test_reader_defaults_are_the_english_table(self):
        english = chrome.strings("en-US")
        for key, value in reader.ENGLISH.items():
            self.assertEqual(english[key], value, key)
        script = (ROOT / "src/web/browser/shared/publication-reader.js").read_text(encoding="utf-8")
        block = re.search(r"const ENGLISH = \{(.*?)\};", script, re.DOTALL).group(1)
        declared = dict(re.findall(r"(\w+): '([^']*)'", block))
        self.assertEqual(set(declared), set(reader.SCRIPT_STRINGS))
        for name, key in reader.SCRIPT_STRINGS.items():
            self.assertEqual(declared[name], english[key], name)

    def test_paths_and_catalogs(self):
        self.assertEqual(chrome.path_language("es/library/liturgy.md").tag, "es-US")
        self.assertEqual(chrome.path_language("library/liturgy.md").tag, "en-US")
        self.assertEqual(chrome.unprefixed("es/library/liturgy.md"), "library/liturgy.md")
        self.assertTrue(chrome.is_mirrored("library/liturgy.md"))
        self.assertFalse(chrome.is_mirrored("docs/printing.md"))
        self.assertEqual(
            chrome.mirrored_sources(["README.md", "LICENSE", "library/faith.md"]),
            {"es/README.md": ("README.md", "es-US"), "es/library/faith.md": ("library/faith.md", "es-US")})
        self.assertEqual(chrome.catalog_page(ES_LEAF + "-homily", "library/novus-ordo-liturgy.md"),
                         "es/library/novus-ordo-liturgy.md")
        self.assertEqual(chrome.catalog_page(EN_LEAF, "library/novus-ordo-liturgy.md"),
                         "library/novus-ordo-liturgy.md")
        self.assertEqual(chrome.catalog_page(ES_LEAF, "es/library/novus-ordo-liturgy.md"),
                         "es/library/novus-ordo-liturgy.md")
        self.assertEqual(languages.counterpart(EN_LEAF + "-synthesis", "es-US"), ES_LEAF + "-synthesis")
        self.assertEqual(languages.counterpart(ES_LEAF, "en-US"), EN_LEAF)

    def test_a_language_marker_keeps_the_unqualified_english_identity(self):
        for base, work in (
            ("liturgy/roman-rite/1962", "propers/temporal/01-first-sunday-of-advent-homily"),
            ("liturgy/roman-rite/1962", "seasons/christmas"),
            ("theology", "sacraments-at-a-glance"),
        ):
            english, spanish = f"{base}/{work}", f"{base}/es-us/{work}"
            self.assertEqual(languages.publication_language(spanish), "es-US")
            self.assertEqual(languages.counterpart(english, "es-US"), spanish)
            self.assertEqual(languages.counterpart(spanish, "en-US"), english)
            self.assertEqual(languages.collection_identity(spanish), english)
        self.assertEqual(languages.publication_language("articles/faith/es-us/example"), "en-US")
        self.assertEqual(languages.collection_identity(ES_LEAF), ES_LEAF)


class RecordValidationTest(unittest.TestCase):
    def record(self, mutate) -> Path:
        temporary = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, temporary)
        (temporary / "release").mkdir()
        text = (ROOT / languages.RECORD).read_text(encoding="utf-8")
        (temporary / languages.RECORD).write_text(mutate(text), encoding="utf-8")
        return temporary

    def test_a_missing_translation_is_refused(self):
        root = self.record(lambda text: text.replace('skip_link = "Saltar al contenido"\n', ""))
        with self.assertRaisesRegex(ValueError, "missing \\['skip_link'\\]"):
            chrome.load(root)

    def test_an_extra_key_is_refused(self):
        root = self.record(lambda text: text.replace(
            'skip_link = "Saltar al contenido"\n', 'skip_link = "Saltar al contenido"\nextra = "x"\n'))
        with self.assertRaisesRegex(ValueError, "extra \\['extra'\\]"):
            chrome.load(root)

    def test_a_missing_shelf_label_is_refused(self):
        root = self.record(lambda text: text.replace('"Heresies" = "Herejías"\n', ""))
        with self.assertRaisesRegex(ValueError, "shelves keys differ"):
            chrome.load(root)

    def test_placeholders_are_checked(self):
        root = self.record(lambda text: text.replace(
            'reader_subsections_of = "Subsecciones de {label}"', 'reader_subsections_of = "Subsecciones de {etiqueta}"'))
        with self.assertRaisesRegex(ValueError, "placeholder"):
            chrome.load(root)
        root = self.record(lambda text: text.replace(
            'reader_subsections_of = "Subsecciones de {label}"', 'reader_subsections_of = "Subsecciones"'))
        with self.assertRaisesRegex(ValueError, "required placeholder"):
            chrome.load(root)

    def test_language_name_must_match(self):
        root = self.record(lambda text: text.replace('language_name = "Español"', 'language_name = "Spanish"'))
        with self.assertRaisesRegex(ValueError, "language_name"):
            chrome.load(root)


class FixtureSite:
    """A two-language site with one catalog page, in a temporary root."""

    ENGLISH = """# Liturgy

[Return to the library](../README.md)

## Sunday Propers Calendar

| Sunday | ChatGPT | Claude |
| --- | --- | --- |
| **First Sunday of Advent** | Year B: [Read](../web/gpt/{en}.html) | Year B: [Read](../web/claude/{en}.html) |
| **Second Sunday of Advent** | Planned | Planned |
"""

    def __init__(self, test: unittest.TestCase):
        self.root = Path(tempfile.mkdtemp())
        test.addCleanup(shutil.rmtree, self.root)
        (self.root / "release").mkdir()
        shutil.copy(ROOT / languages.RECORD, self.root / languages.RECORD)
        shutil.copy(ROOT / "requirements-public-alpha.txt", self.root / "requirements-public-alpha.txt")
        (self.root / "library").mkdir()
        (self.root / "es/library").mkdir(parents=True)
        self.write("library/liturgy.md", self.ENGLISH.format(en=EN_LEAF))

    def write(self, relative: str, text: str) -> None:
        (self.root / relative).write_text(text, encoding="utf-8")

    def spanish(self, claude_cell: str, *, extra: str = "", rows: int = 2) -> None:
        second = "| **Segundo Domingo de Adviento** | Previsto | Previsto |\n" if rows == 2 else ""
        self.write("es/library/liturgy.md", f"""# Liturgia {{#liturgy}}

[Volver a la biblioteca](../README.md)

## Calendario de los propios dominicales {{#sunday-propers-calendar}}

| Domingo | ChatGPT | Claude |
| --- | --- | --- |
| **Primer Domingo de Adviento** | Año B: Previsto · [en inglés](../../web/gpt/{EN_LEAF}.html) | {claude_cell} |
{second}{extra}""")

    def errors(self, publications=None) -> list[str]:
        return parity.parity_errors(self.root, {"library/liturgy.md": "library/liturgy.html",
                                                "es/library/liturgy.md": "es/library/liturgy.html"}, publications)


class ParityTest(unittest.TestCase):
    def test_the_planned_state_passes(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: Previsto · [en inglés](../../web/claude/{EN_LEAF}.html)")
        self.assertEqual(site.errors(), [])

    def test_the_installed_state_passes(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: [Estudio completo](../../web/claude/{ES_LEAF}.html) · "
                     f"[Síntesis](../../web/claude/{ES_LEAF}-synthesis.html) · "
                     f"[Homilía](../../web/claude/{ES_LEAF}-homily.html)")
        publications = {("claude", ES_LEAF): {"catalog": "library/liturgy.md"}}
        self.assertEqual(site.errors(publications), [])

    def test_a_prefixed_record_catalog_is_accepted(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: [Estudio completo](../../web/claude/{ES_LEAF}.html)")
        publications = {("claude", ES_LEAF): {"catalog": "es/library/liturgy.md"}}
        self.assertEqual(site.errors(publications), [])

    def test_each_treatment_on_a_prefixed_record_needs_its_own_link(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: [Síntesis](../../web/claude/{ES_LEAF}-synthesis.html)")
        publications = {("claude", ES_LEAF + suffix): {"catalog": "es/library/liturgy.md"}
                        for suffix in ("", "-synthesis", "-homily")}
        self.assertEqual(site.errors(publications), [
            f"claude:{ES_LEAF}: not listed on its catalog es/library/liturgy.md",
            f"claude:{ES_LEAF}-homily: not listed on its catalog es/library/liturgy.md",
        ])

    def test_an_unlisted_spanish_publication_fails(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: Previsto · [en inglés](../../web/claude/{EN_LEAF}.html)")
        publications = {("claude", ES_LEAF): {"catalog": "library/liturgy.md"}}
        self.assertEqual(len(site.errors(publications)), 1)
        self.assertIn("not listed on its catalog es/library/liturgy.md", site.errors(publications)[0])

    def test_a_marked_spanish_publication_is_listed(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: Previsto · [en inglés](../../web/claude/{EN_LEAF}.html)",
                     extra=f"\n<!-- triptych-publication-id: claude:{ES_LEAF} -->\n")
        publications = {("claude", ES_LEAF): {"catalog": "library/liturgy.md"}}
        self.assertEqual(site.errors(publications), [])

    def test_an_english_edition_without_the_planned_tag_fails(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: [en inglés](../../web/claude/{EN_LEAF}.html)")
        errors = site.errors()
        self.assertTrue(any("row 1, column 3" in error for error in errors), errors)
        self.assertTrue(any("without the planned tag" in error for error in errors), errors)

    def test_a_missing_row_fails(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: Previsto · [en inglés](../../web/claude/{EN_LEAF}.html)", rows=1)
        self.assertTrue(any("table 1 has 1 rows" in error for error in site.errors()))

    def test_a_drifted_heading_fails(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: Previsto · [en inglés](../../web/claude/{EN_LEAF}.html)")
        text = (site.root / "es/library/liturgy.md").read_text(encoding="utf-8")
        site.write("es/library/liturgy.md", text.replace("{#sunday-propers-calendar}", ""))
        self.assertTrue(any("headings differ" in error for error in site.errors()))

    def test_a_missing_mirror_fails(self):
        site = FixtureSite(self)
        self.assertEqual(site.errors(), ["es/library/liturgy.md: missing es-US mirror of library/liturgy.md"])


class RepositoryParityTest(unittest.TestCase):
    def test_every_mirror_matches_its_english_page(self):
        sources = english_chrome_sources()
        page_map = {source: source for source in [*sources, *chrome.mirrored_sources(sources)]}
        self.assertEqual(parity.parity_errors(ROOT, page_map), [])

    def test_a_page_map_without_mirrors_checks_nothing(self):
        # A fixture site that publishes no mirror (tools/tests/test_public_alpha.py) is not refused.
        self.assertEqual(parity.parity_errors(ROOT, {"README.md": "index.html"}), [])

    def test_every_mirror_exists(self):
        for mirror in chrome.mirrored_sources(english_chrome_sources()):
            self.assertTrue((ROOT / mirror).is_file(), mirror)

    def test_mirrors_carry_no_english_publication_markers(self):
        # A mirror owns only its own language's publications.
        for mirror in chrome.mirrored_sources(english_chrome_sources()):
            text = (ROOT / mirror).read_text(encoding="utf-8")
            for provider, leaf in parity.PUBLICATION_ID_MARKER_RE.findall(text):
                self.assertEqual(languages.publication_language(leaf), "es-US", (mirror, leaf))

    def test_spanish_sunday_calendar_lists_the_advent_studies(self):
        text = (ROOT / "es/library/novus-ordo-liturgy.md").read_text(encoding="utf-8")
        self.assertIn("{#sunday-propers-calendar}", text)
        for ordinal, leaf in (("Primer", ES_LEAF), ("Segundo", ES_LEAF.replace(
                "pc-s01-first-sunday", "pc-s02-second-sunday"))):
            row = next(line for line in text.splitlines()
                       if line.startswith(f"| **{ordinal} Domingo de Adviento**"))
            claude = row.split("|")[3]
            installed = f"(../../web/claude/{leaf}.html)" in claude
            self.assertTrue(installed or "Previsto" in claude, row)


def reader_context(leaf):
    """The reader context of a two-output proper (study and homily) under `leaf`."""
    records = {("claude", leaf): ({"id": "claude/" + leaf, "kind": "proper-postconciliar"},
                                  {"id": "claude/" + leaf, "role": "canonical"}),
               ("claude", leaf + "-homily"): ({"id": "claude/" + leaf, "kind": "proper-postconciliar"},
                                              {"id": "claude/" + leaf + "-homily", "role": "homily"})}
    routes = {f"web/claude/{key[1]}.html" for key in records}
    return reader.contexts(records, set(records), {}, routes)[("claude", leaf)]


class ReaderStringsTest(unittest.TestCase):
    def test_a_spanish_reader_speaks_spanish(self):
        strings = chrome.strings("es-US")
        context = reader_context(ES_LEAF)
        self.assertEqual([output["label"] for output in context["outputs"]], ["Estudio completo", "Homilía"])
        page = reader.wrap('<h2 id="a">A</h2><p>x</p>', context, f"web/claude/{ES_LEAF}.html", strings=strings)
        self.assertIn('aria-label="Progreso de lectura"', page)
        self.assertIn("<summary>Contenido</summary>", page)
        self.assertIn('aria-label="Tratamientos"', page)
        declared = re.search(r'data-reader-strings="([^"]*)"', page).group(1)
        words = json.loads(declared.replace("&quot;", '"').replace("&amp;", "&"))
        self.assertEqual(words["copied"], "Enlace de la sección copiado.")

    def test_an_english_reader_is_unchanged(self):
        context = reader_context(EN_LEAF)
        self.assertEqual([output["label"] for output in context["outputs"]], ["Full Study Guide", "Homily"])
        page = reader.wrap('<h2 id="a">A</h2><p>x</p>', context, f"web/claude/{EN_LEAF}.html")
        self.assertNotIn("data-reader-strings", page)
        self.assertIn("<summary>Contents</summary>", page)


class PublisherTest(unittest.TestCase):
    """The site generator's language handling, on the real page map."""

    @classmethod
    def setUpClass(cls):
        from tools.tests.test_public_alpha import load_tool
        cls.tool = load_tool()

    def contexts(self, *leaves):
        contexts = {}
        for leaf in leaves:
            route = f"web/claude/{leaf}.html"
            contexts[("claude", leaf)] = {"current": {"href": route}}
        return contexts

    def switch(self, source, output, contexts=None):
        from unittest import mock
        with mock.patch.object(self.tool, "publication_reader_contexts", return_value=contexts or {}), \
                mock.patch.object(self.tool, "_reader_providers", return_value={"gpt", "claude", "gemini"}):
            tag = self.tool.page_language(source, output)
            return self.tool.language_switch(source, output, tag, self.tool.breadcrumb_trail(source, output))

    def test_a_language_catalog_names_its_editions_from_two_levels_down(self):
        found = self.tool.source_catalog_ids(
            f"[Estudio completo](../../web/claude/{ES_LEAF}.html) · "
            f"[Homilía](../../web/claude/{ES_LEAF}-homily.html)")
        self.assertEqual(found, [("claude", ES_LEAF), ("claude", f"{ES_LEAF}-homily")])
        self.assertEqual(self.tool.source_catalog_ids(f"[Study](../web/claude/{EN_LEAF}.html)"),
                         [("claude", EN_LEAF)])

    def test_mirrors_are_published_pages(self):
        self.assertEqual(self.tool.PAGE_MAP["es/README.md"], "es/index.html")
        self.assertEqual(self.tool.PAGE_MAP["es/library/novus-ordo-liturgy.md"], "es/library/novus-ordo-liturgy.html")
        self.assertEqual([language.tag for language in self.tool.published_languages()], ["en-US", "es-US"])

    def test_a_prefixed_catalog_owns_and_filters_each_spanish_treatment(self):
        from unittest import mock
        site = FixtureSite(self)
        page = "es/library/liturgy.md"
        keys = [("claude", ES_LEAF + suffix) for suffix in ("", "-synthesis", "-homily")]
        site.spanish(" · ".join(f"[Leer](../../web/{p}/{leaf}.html)" for p, leaf in keys))
        with mock.patch.object(self.tool, "ROOT", site.root):
            homes, *_ = self.tool.catalog_occurrences("gpt", ["gpt", "claude"])
        for key in keys:
            self.assertEqual(homes[key], [page])
        self.assertEqual(homes["gpt", EN_LEAF], ["library/liturgy.md"])
        text = (site.root / page).read_text()
        filtered = self.tool.filter_catalog(page, text, set(keys[:2]))
        self.assertIn(ES_LEAF + "-synthesis.html", filtered)
        self.assertNotIn(ES_LEAF + "-homily.html", filtered)
        self.assertEqual(self.tool.source_catalog_ids("[PDF](../../print/gpt/theology/es-us/sacraments.html)"),
                         [("gpt", "theology/es-us/sacraments")])

    def test_a_duplicate_fallback_does_not_leave_a_second_planned_badge(self):
        first = "Previsto · [Tratado](../../web/gemini/theology/sacraments.html)"
        cell = first + " · Previsto · " + self.tool.CATALOGUE_DUPLICATE
        self.assertEqual(self.tool.collapse_catalogue_cell(cell, "es-US"), first)

    def test_chrome_pages_switch_to_their_mirrors(self):
        english = self.switch("README.md", "index.html")
        self.assertIn('<a href="index.html" hreflang="en-US" lang="en-US" aria-current="true">English</a>', english)
        self.assertIn('<a href="es/index.html" hreflang="es-US" lang="es-US">Español</a>', english)
        self.assertNotIn("planned-tag", english)
        spanish = self.switch("es/library/liturgy.md", "es/library/liturgy.html")
        self.assertIn('<a href="../../library/liturgy.html" hreflang="en-US" lang="en-US">English</a>', spanish)
        self.assertIn('aria-current="true">Español</a>', spanish)
        self.assertIn("Idioma: ", spanish)

    def test_a_reader_switches_to_its_counterpart_or_is_planned(self):
        english_route = f"web/claude/{EN_LEAF}.html"
        planned = self.switch(f"web/claude/{EN_LEAF}.md", english_route, self.contexts(EN_LEAF))
        self.assertIn('href="../../../../../../../../es/library/novus-ordo-liturgy.html" hreflang="es-US"', planned)
        self.assertIn('<span class="planned-tag">Previsto', planned)
        installed = self.switch(f"web/claude/{EN_LEAF}.md", english_route, self.contexts(EN_LEAF, ES_LEAF))
        self.assertIn(f'href="../../../misal-romano-tercera-edicion-es-us-2018/propers/temporal/'
                      f'pc-s01-first-sunday-of-advent-year-b.html" hreflang="es-US"', installed)
        self.assertNotIn("planned-tag", installed)
        spanish = self.switch(f"web/claude/{ES_LEAF}.md", f"web/claude/{ES_LEAF}.html", self.contexts(EN_LEAF, ES_LEAF))
        self.assertIn('aria-current="true">Español</a>', spanish)
        self.assertIn("roman-missal-third-edition-en-us-2011/propers/temporal/"
                      'pc-s01-first-sunday-of-advent-year-b.html" hreflang="en-US"', spanish)

    def test_a_spanish_reader_shell_speaks_spanish(self):
        from unittest import mock
        context = reader_context(ES_LEAF)
        route = f"web/claude/{ES_LEAF}.html"
        action = '<a class="native-print-action page-action page-action--pdf" href="x.html?print=1">Generate PDF</a>'
        with mock.patch.object(self.tool, "load_manifest", return_value={"provider": "gpt", "providers": ["gpt", "claude"]}), \
                mock.patch.object(self.tool, "publication_reader_contexts", return_value={("claude", ES_LEAF): context}):
            shell, _head, _tail = self.tool.publication_reader_shell(
                '<h2 id="a">A</h2>', route, f"publication:claude/{ES_LEAF}", action=action)
        self.assertIn(">Generar PDF</a>", shell)
        self.assertIn("data-reader-strings=", shell)
        self.assertIn("Copiar enlace de la sección", shell)

    def test_release_records_may_name_the_language_catalog(self):
        key = ("claude", ES_LEAF)
        for catalog in ("es/library/novus-ordo-liturgy.md", "library/novus-ordo-liturgy.md"):
            self.assertEqual(self.tool.publication_catalog(key, {"catalog": catalog}),
                             "es/library/novus-ordo-liturgy.md")
        self.assertEqual(self.tool.PAGE_MAP[self.tool.publication_catalog(key, {"catalog": "es/library/novus-ordo-liturgy.md"})],
                         "es/library/novus-ordo-liturgy.html")
        self.assertEqual(self.tool.publication_catalog(("claude", EN_LEAF), {"catalog": "library/novus-ordo-liturgy.md"}),
                         "library/novus-ordo-liturgy.md")

    def test_page_language(self):
        self.assertEqual(self.tool.page_language("", f"web/claude/{ES_LEAF}-homily.html"), "es-US")
        self.assertEqual(self.tool.page_language("", f"print/claude/{ES_LEAF}.html"), "es-US")
        self.assertEqual(self.tool.page_language("", f"web/claude/{EN_LEAF}.html"), "en-US")
        self.assertEqual(self.tool.page_language("es/ABOUT.md", "es/about.html"), "es-US")
        self.assertEqual(self.tool.english_source("es/library/faith.md"), "library/faith.md")

    def test_planned_tokens_become_tags_in_text_only(self):
        marked = self.tool.mark_planned_tags(
            '<p>Previsto · <a href="x" title="Previsto">a</a> <code>Previsto</code> Previstos</p>', "es-US")
        self.assertEqual(marked.count('class="planned-tag"'), 1)
        self.assertIn('title="Previsto"', marked)
        self.assertIn("<code>Previsto</code>", marked)

    def test_cross_language_links_get_hreflang(self):
        marked = self.tool.mark_cross_language_links(
            '<a href="../../web/claude/x.html">a</a> <a href="faith.html">b</a>', "es/library/liturgy.html", "es-US")
        self.assertIn('href="../../web/claude/x.html" hreflang="en-US"', marked)
        self.assertIn('<a href="faith.html">b</a>', marked)

    def test_spanish_breadcrumbs_lead_to_spanish_catalogs(self):
        trail = self.tool.breadcrumb_trail("es/library/novus-ordo-liturgy.md", "es/library/novus-ordo-liturgy.html")
        self.assertEqual(trail, (("Biblioteca", "es/index.html"), ("Liturgia", "es/library/liturgy.html")))
        english = self.tool.breadcrumb_trail("library/novus-ordo-liturgy.md", "library/novus-ordo-liturgy.html")
        self.assertEqual(english, (("Library", "index.html"), ("Liturgy", "library/liturgy.html")))


def load_web_edition():
    import importlib.machinery
    import importlib.util
    loader = importlib.machinery.SourceFileLoader("triptych_web_edition_languages", str(ROOT / "tools/web-edition"))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class WebEditionNoticeTest(unittest.TestCase):
    """A reader edition in another language states its notices in that language."""

    @classmethod
    def setUpClass(cls):
        cls.edition = load_web_edition()

    def test_the_preamble_selects_the_notice_language(self):
        self.assertIsNone(self.edition.notice_language("\\usepackage{x}\n% \\TriptychSetLanguage{es-US}\n"))
        self.assertEqual(self.edition.notice_language("\\TriptychSetLanguage{es-US}\n"), "es-US")
        with self.assertRaises(self.edition.ConversionError):
            self.edition.notice_language("\\TriptychSetLanguage{es-US}\\TriptychSetLanguage{fr}")

    def test_default_language_editions_keep_the_shim(self):
        self.assertEqual(self.edition.notice_overrides(None), "")
        self.assertEqual(self.edition.notice_labels(None), ("Reuse and rights.", "Last revised (UTC):"))

    def test_spanish_notices_come_from_the_print_preamble(self):
        rights, revised = self.edition.language_notices("es-US")
        self.assertTrue(rights.startswith("\\textbf{Reutilización y derechos.}"))
        self.assertIn("deed.es", rights)
        # The rendered-PDF revision check finds the stamp by the English phrase.
        self.assertTrue(revised.endswith("Last revised (UTC):"))
        overrides = self.edition.notice_overrides("es-US")
        self.assertIn("\\renewcommand{\\TriptychRightsNotice}", overrides)
        self.assertIn("\\renewcommand{\\AIDocumentRevisionTimestamp}[1]", overrides)
        self.assertEqual(self.edition.notice_labels("es-US")[0], "Reutilización y derechos.")
        with self.assertRaises(self.edition.ConversionError):
            self.edition.language_notices("xx-XX")

    def test_the_audit_asks_for_the_edition_language_label(self):
        english = "Reuse and rights. Last revised (UTC): 2026"
        spanish = "Reutilización y derechos. Última revisión · Last revised (UTC): 2026"
        def notices(markdown, tag):
            return [failure for failure in self.edition.audit_output("", markdown, notice_tag=tag)
                    if "colophon" in failure or "revision timestamp" in failure]
        self.assertEqual(notices(english, None), [])
        self.assertEqual(notices(spanish, "es-US"), [])
        self.assertEqual(notices(english, "es-US"), ["rights colophon missing from output",
                                                     "revision timestamp missing from output"])

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc is not installed")
    def test_pandoc_renders_the_spanish_notices(self):
        import subprocess
        shim = (ROOT / "scripts/web-shim.tex").read_text(encoding="utf-8")
        document = (shim + "\n" + self.edition.notice_overrides("es-US")
                    + "\\begin{document}\n\\AIDocumentRevisionTimestamp{2026-12-12}\n"
                    "\\TriptychRightsNotice\n\\end{document}\n")
        with tempfile.NamedTemporaryFile("w", suffix=".tex", encoding="utf-8") as handle:
            handle.write(document)
            handle.flush()
            markdown = subprocess.run(["pandoc", "-f", "latex", "-t", "gfm", handle.name],
                                      capture_output=True, text=True, check=True).stdout
        self.assertIn("**Última revisión · Last revised (UTC):** 2026-12-12", markdown)
        self.assertIn("**Reutilización y derechos.**", markdown)
        self.assertNotIn("Reuse and rights", markdown)


class RecordShapeTest(unittest.TestCase):
    def test_mirrored_pages_is_a_top_level_key(self):
        data = tomllib.loads((ROOT / languages.RECORD).read_text(encoding="utf-8"))
        self.assertIn("mirrored_pages", data)


if __name__ == "__main__":
    unittest.main()
