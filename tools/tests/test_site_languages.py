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
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _document_schema as schema  # noqa: E402
import _native_print as native  # noqa: E402
import _publication_reader as reader  # noqa: E402
import _site_chrome as chrome  # noqa: E402
import _site_languages as languages  # noqa: E402
import _site_parity as parity  # noqa: E402

ES_LEAF = ("liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/"
           "propers/temporal/pc-s01-first-sunday-of-advent-year-b")
EN_LEAF = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
           "propers/temporal/pc-s01-first-sunday-of-advent-year-b")
ES_THEOLOGY_LEAF = "theology/es-us/sacraments"
EN_THEOLOGY_LEAF = "theology/sacraments"
ES_1962_LEAF = "liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent"
EN_1962_LEAF = "liturgy/roman-rite/1962/propers/temporal/01-first-sunday-of-advent"


def english_chrome_sources(root: Path = ROOT) -> list[str]:
    return ["README.md", "ABOUT.md", "CHANGES.md", "CONTRIBUTING.md"] + sorted(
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
            ("liturgy/roman-rite/1962", "propers/ritual/m01-nuptial-mass"),
            ("liturgy/roman-rite/1962", "seasons/christmas"),
            ("theology", "sacraments-at-a-glance"),
            ("articles", "faith/catholic-doctrinal-authority"),
            ("articles", "scripture/john-6-bread-from-heaven"),
            ("devotions", "novenas/00-ascension-to-pentecost-daily-prayer"),
            ("biographies", "saint-peter"),
            ("history", "biblical-translations/02-vulgate"),
            ("liturgy/roman-rite/comparative", "two-missals-one-sacrifice"),
        ):
            english, spanish = f"{base}/{work}", f"{base}/es-us/{work}"
            self.assertEqual(languages.edition_locale(spanish), "es-us")
            self.assertEqual(languages.publication_language(spanish), "es-US")
            self.assertEqual(languages.publication_language(f"/{spanish}/"), "es-US")
            self.assertEqual(languages.counterpart(english, "es-US"), spanish)
            self.assertEqual(languages.counterpart(spanish, "en-US"), english)
            self.assertEqual(languages.counterpart(spanish, "es-US"), spanish)
            self.assertEqual(languages.collection_identity(spanish), english)
            self.assertEqual(languages.collection_identity(f"/{spanish}/"), english)
        self.assertEqual(chrome.catalog_page(ES_THEOLOGY_LEAF, "library/faith.md"), "es/library/faith.md")
        self.assertEqual(chrome.catalog_page(ES_1962_LEAF, "library/traditional-latin-mass.md"),
                         "es/library/traditional-latin-mass.md")
        self.assertEqual(languages.publication_language("articles/faith/es-us/example"), "en-US")
        self.assertIsNone(languages.counterpart("curriculums/example", "es-US"))
        self.assertEqual(languages.collection_identity(ES_LEAF), ES_LEAF)
        with self.assertRaises(KeyError):
            languages.counterpart(EN_THEOLOGY_LEAF, "xx-XX")

    def test_ordinary_keeps_the_bilingual_edition_path_in_both_directions(self):
        english = "liturgy/roman-rite/postconciliar/2008-latin-2011-us-english/ordinary/00-order-of-mass"
        spanish = english.replace("2011-us-english", "2018-us-spanish")
        self.assertEqual(languages.counterpart(english, "es-US"), spanish)
        self.assertEqual(languages.counterpart(spanish, "en-US"), english)

    def test_double_marked_and_stray_site_prefix_identities_are_refused(self):
        for bad in (
            "es/theology/sacraments",
            "es/theology/es-us/sacraments",
            "es/" + ES_LEAF,
            "theology/es-us/es-us/sacraments",
            "theology/es-us/sub/es-us/sacraments",
            "liturgy/roman-rite/1962/es-us/" + ES_LEAF,
        ):
            with self.subTest(identity=bad):
                for fn in (languages.edition_locale, languages.publication_language, languages.collection_identity):
                    with self.assertRaises(ValueError):
                        fn(bad)
                with self.assertRaises(ValueError):
                    languages.counterpart(bad, "en-US")

    def test_document_schema_classifies_all_unqualified_spanish_genres_and_owners(self):
        for leaf, expected_kind in (
            ("liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent", "proper-1962"),
            ("liturgy/roman-rite/1962/es-us/propers/ritual/m01-nuptial-mass", "proper-1962"),
            ("liturgy/roman-rite/1962/es-us/seasons/advent", "seasonal-handbook-1962"),
            ("liturgy/roman-rite/1962/es-us/ordinary/00-ordinary-of-the-mass", "mass-ordinary"),
            ("liturgy/roman-rite/1962/es-us/reference/assembling-the-mass", "assembly-reference"),
            ("theology/es-us/sacraments", "sacraments"),
            ("theology/es-us/sacraments-at-a-glance", "sacraments-summary"),
            ("theology/es-us/virtues", "virtues"),
            ("theology/es-us/mariology/rosary", "marian-rosary"),
            ("articles/es-us/faith/four-last-things-01-death", "article-faith"),
            ("articles/es-us/scripture/john-6-bread-from-heaven", "article-scripture"),
            ("biographies/es-us/saint-peter", "biography"),
            ("history/es-us/biblical-translations/02-vulgate", "history-translation"),
            ("history/es-us/catholic-parish-histories/02-st-anthony-willits", "history-parish"),
            ("history/es-us/traditional-priestly-institutes/02-fssp", "history-account"),
            ("history/es-us/catholic-exorcism/01-history-and-current-practice", "history-account"),
            ("liturgy/roman-rite/comparative/es-us/two-missals-one-sacrifice", "mass-comparison"),
            ("devotions/es-us/novenas/10-our-lady-of-mount-carmel", "novena"),
            ("devotions/es-us/novenas/10-our-lady-of-mount-carmel-daily-prayer", "novena-companion"),
        ):
            with self.subTest(leaf=leaf):
                self.assertEqual(schema.classify(ROOT, ROOT / "src/gpt" / leaf), expected_kind)
        self.assertEqual(
            schema._owner(ROOT, "gpt", "devotions/es-us/novenas/10-our-lady-of-mount-carmel-daily-prayer"),
            ROOT / "src/gpt/devotions/es-us/novenas/10-our-lady-of-mount-carmel",
        )
        self.assertEqual(
            schema._owner(ROOT, "gpt", "theology/es-us/sacraments-at-a-glance"),
            ROOT / "src/gpt/theology/es-us/sacraments",
        )
        self.assertEqual(
            schema._owner(ROOT, "gpt", "theology/foo/sacraments-at-a-glance"),
            ROOT / "src/gpt/theology/foo/sacraments-at-a-glance",
        )
        with self.assertRaises(schema.SchemaError):
            schema.classify(ROOT, ROOT / "src/gpt/es/theology/sacraments")

    def test_three_language_counterpart_equivalence_group(self):
        temporary = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, temporary)
        (temporary / "release").mkdir()
        (temporary / languages.RECORD).write_text("""
schema_version = 1
record_type = "site-languages"

[[languages]]
tag = "en-US"
name = "English"
default = true
prefix = ""

[[languages]]
tag = "es-US"
name = "Español"
default = false
prefix = "es/"

[[languages]]
tag = "fr-FR"
name = "Français"
default = false
prefix = "fr/"

[[edition_locales]]
id = "roman-missal-en-us"
language = "en-US"

[[edition_locales]]
id = "misal-romano-es-us"
language = "es-US"
counterpart = "roman-missal-en-us"

[[edition_locales]]
id = "missel-romain-fr-fr"
language = "fr-FR"
counterpart = "roman-missal-en-us"

[[edition_locales]]
id = "es-us"
language = "es-US"
unqualified_collections = ["liturgy/roman-rite/1962", "theology"]

[[edition_locales]]
id = "fr-fr"
language = "fr-FR"
unqualified_collections = ["liturgy/roman-rite/1962", "theology"]
""", encoding="utf-8")
        en_p = "liturgy/roman-rite/postconciliar/roman-missal-en-us/propers/temporal/advent-1"
        es_p = "liturgy/roman-rite/postconciliar/misal-romano-es-us/propers/temporal/advent-1"
        fr_p = "liturgy/roman-rite/postconciliar/missel-romain-fr-fr/propers/temporal/advent-1"
        self.assertEqual(languages.counterpart(es_p, "fr-FR", temporary), fr_p)
        self.assertEqual(languages.counterpart(fr_p, "es-US", temporary), es_p)
        self.assertEqual(languages.counterpart(en_p, "fr-FR", temporary), fr_p)
        self.assertEqual(languages.counterpart(fr_p, "en-US", temporary), en_p)
        self.assertEqual(languages.counterpart("theology/es-us/sacraments", "fr-FR", temporary),
                         "theology/fr-fr/sacraments")
        self.assertEqual(languages.counterpart("theology/fr-fr/sacraments", "es-US", temporary),
                         "theology/es-us/sacraments")
        self.assertEqual(languages.counterpart("theology/fr-fr/sacraments", "en-US", temporary),
                         "theology/sacraments")
        self.assertEqual(languages.counterpart("liturgy/roman-rite/1962/es-us/seasons/advent", "fr-FR", temporary),
                         "liturgy/roman-rite/1962/fr-fr/seasons/advent")
        with self.assertRaises(ValueError):
            languages.publication_language("theology/es-us/fr-fr/sacraments", temporary)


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

    def test_overlapping_and_duplicate_unqualified_collections_are_refused(self):
        root = self.record(lambda text: text.replace(
            'unqualified_collections = [', 'unqualified_collections = ["theology/sacraments", ', 1))
        with self.assertRaisesRegex(ValueError, "overlapping unqualified collection"):
            languages.load(root)
        root2 = self.record(lambda text: text +
            '\n[[edition_locales]]\nid = "es-us-dup"\nlanguage = "es-US"\n'
            'unqualified_collections = ["theology"]\n')
        with self.assertRaisesRegex(ValueError, "overlapping unqualified collection"):
            languages.load(root2)
        root3 = self.record(lambda text: text.replace(
            'counterpart = "roman-missal-third-edition-en-us-2011"',
            'counterpart = "es-us"',
        ))
        with self.assertRaisesRegex(ValueError, "unqualified-collections marker"):
            languages.load(root3)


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

    def test_an_unlisted_prefixed_record_catalog_fails(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: Previsto · [en inglés](../../web/claude/{EN_LEAF}.html)")
        publications = {("claude", ES_LEAF): {"catalog": "es/library/liturgy.md"}}
        errors = site.errors(publications)
        self.assertEqual(len(errors), 1)
        self.assertIn("not listed on its catalog es/library/liturgy.md", errors[0])

    def test_all_three_outputs_of_a_spanish_proper_are_checked_individually(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: [Estudio completo](../../web/claude/{ES_LEAF}.html) · "
                     f"[Síntesis](../../web/claude/{ES_LEAF}-synthesis.html) · "
                     f"[Homilía](../../web/claude/{ES_LEAF}-homily.html)")
        publications = {
            ("claude", ES_LEAF): {"catalog": "es/library/liturgy.md"},
            ("claude", ES_LEAF + "-synthesis"): {"catalog": "es/library/liturgy.md"},
            ("claude", ES_LEAF + "-homily"): {"catalog": "es/library/liturgy.md"},
        }
        self.assertEqual(site.errors(publications), [])
        site.spanish(f"Año B: [Estudio completo](../../web/claude/{ES_LEAF}.html)")
        errors = site.errors(publications)
        self.assertEqual(len(errors), 2)
        self.assertTrue(any(ES_LEAF + "-synthesis" in error for error in errors), errors)
        self.assertTrue(any(ES_LEAF + "-homily" in error for error in errors), errors)

    def test_bare_planned_without_fallback_link_fails_when_english_links_an_edition(self):
        site = FixtureSite(self)
        site.spanish("Previsto")
        errors = site.errors()
        self.assertTrue(any("row 1, column 3" in error for error in errors), errors)

    def test_wrong_relative_depth_publication_link_fails(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: Previsto · [en inglés](../web/claude/{EN_LEAF}.html)")
        errors = site.errors()
        self.assertTrue(any("wrong relative depth" in error for error in errors), errors)

    def test_code_span_planned_token_does_not_satisfy_planned_check(self):
        site = FixtureSite(self)
        site.spanish(f"Año B: `Previsto` · [en inglés](../../web/claude/{EN_LEAF}.html)")
        errors = site.errors()
        self.assertTrue(any("without the planned tag" in error for error in errors), errors)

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
        # Recent changes can link to an English-only page, including docs/.
        from tools.tests.test_public_alpha import load_tool
        self.assertEqual(parity.parity_errors(ROOT, load_tool().PAGE_MAP), [])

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

    def test_browse_collection_separates_languages_and_groups_spanish_collections(self):
        records, products, routes = {}, {}, set()

        def add(leaf, kind, *, provider="claude"):
            key = (provider, leaf)
            records[key] = ({"id": f"{provider}/{leaf}", "kind": kind}, {"id": f"{provider}/{leaf}", "role": "canonical"})
            routes.add(f"web/{provider}/{leaf}.html")
            products[f"publication:{provider}/{leaf}"] = {"title": leaf.rsplit("/", 1)[-1]}

        en_pc_ord = "liturgy/roman-rite/postconciliar/2008-latin-2011-us-english/ordinary/00-order-of-mass"
        en_pc_cal = "liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/reference/liturgical-calendar"
        es_pc_ord = "liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/ordinary/00-order-of-mass"
        es_pc_cal = "liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/reference/liturgical-calendar"
        add(en_pc_ord, "mass-ordinary")
        add(en_pc_cal, "calendar-reference")
        add(es_pc_ord, "mass-ordinary")
        add(es_pc_cal, "calendar-reference")

        en_1962_ord = "liturgy/roman-rite/1962/ordinary/00-ordinary-of-the-mass"
        es_1962_ord = "liturgy/roman-rite/1962/es-us/ordinary/00-ordinary-of-the-mass"
        es_1962_cal = "liturgy/roman-rite/1962/es-us/reference/liturgical-calendar"
        add(en_1962_ord, "mass-ordinary")
        add(es_1962_ord, "mass-ordinary")
        add(es_1962_cal, "calendar-reference")

        es_1962_p1 = "liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent"
        es_1962_p2 = "liturgy/roman-rite/1962/es-us/propers/temporal/02-second-sunday-of-advent"
        en_1962_p1 = "liturgy/roman-rite/1962/propers/temporal/01-first-sunday-of-advent"
        add(es_1962_p1, "proper-1962")
        add(es_1962_p2, "proper-1962")
        add(en_1962_p1, "proper-1962")

        for slug in ("lent", "christmas", "advent", "ordinary-time"):
            add(f"liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/seasons/{slug}",
                "seasonal-handbook-postconciliar")

        ctxs = reader.contexts(records, set(records), products, routes)
        self.assertEqual([row["owner"] for row in ctxs[("claude", en_pc_ord)]["choices"]],
                         [f"claude/{en_pc_ord}", f"claude/{en_pc_cal}"])
        self.assertEqual([row["owner"] for row in ctxs[("claude", es_pc_ord)]["choices"]],
                         [f"claude/{es_pc_ord}", f"claude/{es_pc_cal}"])
        self.assertEqual([row["owner"] for row in ctxs[("claude", en_1962_ord)]["choices"]],
                         [f"claude/{en_1962_ord}"])
        self.assertEqual([row["owner"] for row in ctxs[("claude", es_1962_ord)]["choices"]],
                         [f"claude/{es_1962_ord}", f"claude/{es_1962_cal}"])
        self.assertEqual([row["owner"] for row in ctxs[("claude", es_1962_p1)]["choices"]],
                         [f"claude/{es_1962_p1}", f"claude/{es_1962_p2}"])
        self.assertEqual(
            [row["owner"].rsplit("/", 1)[-1] for row in ctxs[(
                "claude", "liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/seasons/advent"
            )]["choices"]],
            ["advent", "christmas", "ordinary-time", "lent"],
        )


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

    def test_scripture_switches_preserve_the_level_period_and_page(self):
        for route in ("scripture/index.html", "scripture/track.html", "scripture/calendars/index.html",
                      "reading-plans/narrative-spine-landmarks-douay-rheims.html",
                      "reading-plans/narrative-spine-story-douay-rheims/period-patriarchs.html",
                      "print/reading-plans/narrative-spine-full-account-douay-rheims.html"):
            prefix = "print/" if route.startswith("print/") else ""
            spanish = prefix + "es/" + route.removeprefix(prefix).replace("douay-rheims", "torres-amat")
            with self.subTest(route=route):
                self.assertEqual(self.tool.page_language("", spanish), "es-US")
                for source, target in ((route, spanish), (spanish, route)):
                    switch = self.switch(source, source)
                    self.assertNotIn("planned-tag", switch)
                    self.assertIn('href="' + self.tool.relative_link(source, target) + '"', switch)

    def test_liturgical_calendar_links_resolve_in_each_language(self):
        from unittest import mock
        site = self.tool
        # Generated hubs and feeds are independent of the browser's data manifest.
        with mock.patch.object(site, "web_data_manifest_path", return_value=ROOT / "absent.json"):
            for language, prefix in (("en-US", ""), ("es-US", "es/")):
                route = prefix + "liturgy/calendars/index.html"
                self.assertEqual(site.CALENDAR_ICS_PAGES[language], route)
                self.assertEqual(site.language_page("liturgy/calendars/index.html", language), route)
                for catalog in ("README.md", "library/liturgy.md", "library/traditional-latin-mass.md",
                                "library/novus-ordo-liturgy.md"):
                    source = prefix + catalog
                    output = site.PAGE_MAP[source]
                    link = site.relative_link(output, route)
                    line, = (row for row in (ROOT / source).read_text().splitlines()
                             if "liturgy/calendars/index.html" in row)
                    with self.subTest(source=source):
                        self.assertIn(f"]({link})", site.rewrite_links(source, output, line, set()))
                        self.assertNotRegex(line, r"Previsto · \[[Cc]alendarios litúrgicos")
                source = prefix + "README.md"
                self.assertEqual(site.source_to_output(source, site.PAGE_MAP[source],
                                                       "liturgy/calendars/#year=2032", set()),
                                 "liturgy/calendars/index.html#year=2032")
                feed = "liturgy/calendars/roman-1962-2026.ics"
                self.assertEqual(site.source_to_output(source, site.PAGE_MAP[source], feed, set()), feed)

    def test_liturgical_calendar_hubs_switch_and_subscribe_to_localized_feeds(self):
        from unittest import mock
        site = self.tool
        years = range(2026, 2037)
        profiles = ("roman-1962", "postconciliar-universal", "postconciliar-sunday-transfers")
        with mock.patch.object(site, "native_print_pages", return_value={"readers": {}}):
            for lang, prefix, other in (("en-US", "", "es-US"), ("es-US", "es/", "en-US")):
                routes = {f"{prefix}liturgy/calendars/{profile}-{year}.ics"
                          for year in years for profile in profiles}
                feeds = {route: {"events": 489, "bytes": b"x" * 2048} for route in routes}
                page = site.render_calendar_ics_page(False, {}, feeds, lang)
                preview = site.render_calendar_ics_page(True, {}, feeds, lang)
                switch = site.relative_link(site.CALENDAR_ICS_PAGES[lang], site.CALENDAR_ICS_PAGES[other])
                with self.subTest(language=lang):
                    for html in (page, preview):
                        parser = site.LinkParser()
                        parser.feed(html)
                        self.assertFalse(parser.duplicate_ids)
                        self.assertIn(f'<html lang="{lang}">', html)
                        self.assertIn(f'href="{switch}" hreflang="{other}" lang="{other}"', html)
                        self.assertIn('href="../../scripture/calendars/index.html"', html)
                        self.assertIn('href="../../library/liturgy.html"', html)
                        self.assertIn("data-ics-toolbar hidden", html)
                        self.assertEqual(html.count('class="ics-year-panel"'), len(years))
                        self.assertCountEqual(
                            (url for url in parser.links if url.endswith(".ics") and not urlsplit(url).scheme),
                            (Path(path).name for path in routes),
                        )
                    self.assertNotIn('href="webcal://', preview)
                    self.assertNotIn('href="https://calendar.google.com/', preview)
                    self.assertNotIn('class="ics-actions"', preview)
                    self.assertNotIn('rel="alternate"', preview)
                    self.assertIn(f'rel="alternate" hreflang="{other}"', page)
                    live = site.LinkParser()
                    live.feed(page)
                    expected = [site.SITE_ORIGIN.replace("https://", "webcal://") + "/" + path for path in routes]
                    self.assertCountEqual((u for u in live.links if u.startswith("webcal://")), expected)
                    self.assertCountEqual(
                        (parse_qs(urlsplit(u).query)["cid"][0] for u in live.links
                         if u.startswith("https://calendar.google.com/")), expected)
                    if lang == "es-US":
                        for text in ("Calendarios litúrgicos", "Año siguiente", "Todos los años", "489 eventos",
                                     "Misal Romano de 1962", "Misal Romano posconciliar", "menús en inglés",
                                     "La ciudad de Dios", "Libro de la vida", "De los nombres de Cristo",
                                     'href="../../../license.html" hreflang="en-US"',
                                     'href="../../../third-party.html" hreflang="en-US"',
                                     'class="planned-tag"',
                                     'src="../../../assets/calendar-ics.js" defer'):
                            self.assertIn(text, page)
                        self.assertNotIn("Roman Missal", page)
            data = {feed.route(year): {"events": 120, "bytes": b"ics"}
                    for feed in site._reading_plan_ics.feeds_by_id("es-US").values() for year in years}
            plan = site.render_reading_plan_ics_page(False, {}, data, "es-US")
            self.assertIn('href="../../liturgy/calendars/index.html"', plan)
            self.assertIn('class="page-shell page-catalog section-toned section-gold"', plan)
            self.assertIn('href="../../../license.html" hreflang="en-US"', plan)
            self.assertIn('href="../../../third-party.html" hreflang="en-US"', plan)
            self.assertIn('class="planned-tag"', plan)
            self.assertNotIn("calendarios litúrgicos en inglés", plan)

    def test_spanish_scripture_pages_share_controls_assets_and_static_fallbacks(self):
        for name in ("index.html", "track.html"):
            route = "es/scripture/" + name
            source = ROOT / "src/web/browser" / route
            original = (ROOT / "src/web/browser/scripture" / name).read_text()
            template = source.read_text()
            self.assertEqual(template.count("</html>"), 1)
            self.assertEqual(template.count('class="page-footer"'), 1)
            page = self.tool.render_browser_page(source, route, False, {}, pdf_aliases={},
                available_data={"browse/structure/readings/narrative-spine.json"})
            self.assertIn('<html lang="es-US">', page)
            self.assertIn('href="../../browse/structure/readings/narrative-spine.json"', page)
            self.assertIn('src="../../scripture/plan-model.js" defer', page)
            self.assertIn('href="../library/scripture.html"', page)
            self.assertIn('href="calendars/index.html"', page)
            self.assertIn('href="../liturgy/calendars/index.html"', page)
            self.assertIn("section-gold", page)
            self.assertEqual(page.count("<main"), 1)
            self.assertEqual(set(re.findall(r' id="([^"]+)"', original)),
                             set(re.findall(r' id="([^"]+)"', template)))
            for tier in ("landmarks", "story", "full-account"):
                self.assertIn(f'href="../reading-plans/narrative-spine-{tier}-torres-amat.html"', page)
        self.assertEqual(self.tool.breadcrumb_trail("src/web/browser/es/scripture/track.html",
                                                    "es/scripture/track.html")[-1],
                         ("La historia de la salvación", "es/scripture/index.html"))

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

    def test_reader_footnote_backlinks_use_the_publication_language(self):
        from unittest import mock
        markdown = "A[^a] B[^b] C[^a]\n\n[^a]: A\n[^b]: B\n"
        original = self.tool.render_markdown(markdown, ROOT)
        spanish, count = re.subn(r'title="Jump back to footnote (\d+) in the text"',
                                 r'title="Volver a la llamada de la nota \1 en el texto"', original)
        self.assertEqual(count, 3)
        cases = {EN_1962_LEAF: original, ES_1962_LEAF: spanish, ES_LEAF + "-homily": spanish}

        def check():
            for leaf, expected in cases.items():
                self.assertEqual(self.tool._page_markdown_html(f"web/gpt/{leaf}.md", markdown), expected)

        check()
        with (mock.patch.object(self.tool, "browser_products_declared", return_value=False),
              self.tool.held_repository_inputs(),
              mock.patch("_native_print.admitted_documents", return_value={"publication:gpt/" + k for k in cases}),
              mock.patch.object(self.tool, "web_edition_products", return_value={("gpt", k) for k in cases}),
              mock.patch.object(self.tool, "web_edition_record", return_value={"markdown": markdown})):
            self.tool.prefetch_reader_markdown()
            with mock.patch.object(self.tool, "render_markdown", side_effect=AssertionError("prefetch missed")):
                check()

    def test_page_language(self):
        self.assertEqual(self.tool.page_language("", f"web/claude/{ES_LEAF}-homily.html"), "es-US")
        self.assertEqual(self.tool.page_language("", f"print/claude/{ES_LEAF}.html"), "es-US")
        self.assertEqual(self.tool.page_language("", f"web/claude/{EN_LEAF}.html"), "en-US")
        self.assertEqual(self.tool.page_language("es/ABOUT.md", "es/about.html"), "es-US")
        self.assertEqual(self.tool.english_source("es/library/faith.md"), "library/faith.md")

    def test_planned_tokens_become_tags_in_text_only(self):
        marked = self.tool.mark_planned_tags(
            '<p>Previsto · <a href="x" title="Previsto">a</a> <code>Previsto</code> Previstos</p>'
            '<table><tbody><tr><td data-label="Claude" class="catalogue-absent">'
            '<span class="planned-tag">Previsto</span></td>'
            '<td data-label="Gemini">Previsto · <a href="../../web/gemini/x.html">en inglés</a></td></tr></tbody></table>',
            "es-US",
        )
        self.assertEqual(marked.count('class="planned-tag"'), 3)
        self.assertEqual(marked.count('class="planned-tag__note"'), 2)
        self.assertIn(
            '<td data-label="Claude" class="catalogue-absent"><span class="planned-tag">Previsto</span></td>',
            marked,
        )
        self.assertIn('title="Previsto"', marked)
        self.assertIn("<code>Previsto</code>", marked)
        # Re-running mark_planned_tags is idempotent (no double-wrapped pills).
        self.assertEqual(self.tool.mark_planned_tags(marked, "es-US"), marked)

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

    def test_unqualified_collection_spanish_switch_and_breadcrumbs(self):
        en_route = f"web/claude/{EN_THEOLOGY_LEAF}.html"
        es_route = f"web/claude/{ES_THEOLOGY_LEAF}.html"
        planned = self.switch(f"web/claude/{EN_THEOLOGY_LEAF}.md", en_route, self.contexts(EN_THEOLOGY_LEAF))
        self.assertIn('es/library/faith.html" hreflang="es-US"', planned)
        self.assertIn('<span class="planned-tag">Previsto', planned)
        installed = self.switch(f"web/claude/{EN_THEOLOGY_LEAF}.md", en_route,
                                self.contexts(EN_THEOLOGY_LEAF, ES_THEOLOGY_LEAF))
        self.assertIn('href="es-us/sacraments.html" hreflang="es-US"', installed)
        self.assertNotIn("planned-tag", installed)
        reverse = self.switch(f"web/claude/{ES_THEOLOGY_LEAF}.md", es_route,
                              self.contexts(EN_THEOLOGY_LEAF, ES_THEOLOGY_LEAF))
        self.assertIn('aria-current="true">Español</a>', reverse)
        self.assertIn('href="../sacraments.html" hreflang="en-US"', reverse)
        self.assertEqual(self.tool.page_language("", es_route), "es-US")
        self.assertEqual(
            self.tool.breadcrumb_trail(f"web/claude/{ES_1962_LEAF}.md", f"web/claude/{ES_1962_LEAF}.html"),
            (("Biblioteca", "es/index.html"), ("El rito romano de 1962", "es/library/traditional-latin-mass.html")),
        )

    def test_localized_readers_keep_their_specific_shelf_and_color(self):
        for leaf, shelf, color in (
            ("theology/es-us/mariology/rosary", "mariology", "rose"),
            ("history/es-us/biblical-translations/02-vulgate", "historical-accounts", "gold"),
            ("history/es-us/catholic-exorcism/01-history-and-current-practice", "catholic-exorcism", "green"),
            ("liturgy/roman-rite/comparative/es-us/two-missals-one-sacrifice", "faith", "white"),
            ("articles/es-us/scripture/john-6-bread-from-heaven", "scripture", "gold"),
            ("articles/es-us/faith/catholic-doctrinal-authority", "faith", "white"),
        ):
            for surface in ("web", "print"):
                with self.subTest(leaf=leaf, surface=surface):
                    source = f"{surface}/gpt/{leaf}.md"
                    output = f"{surface}/gpt/{leaf}.html"
                    self.assertEqual(self.tool.liturgical_section(source), color)
                    trail = self.tool.breadcrumb_trail(source, output)
                    self.assertEqual(trail[-1][1], f"es/library/{shelf}.html")

    def test_depth_two_links_in_spanish_catalogs_are_discovered_and_filtered(self):
        line = (f"| **Primer Domingo** | Previsto · [en inglés](../../web/claude/{EN_LEAF}.html) | "
                f"[Estudio](../../web/claude/{ES_LEAF}.html) · "
                f"[Imprimir](../../print/claude/{ES_THEOLOGY_LEAF}.html) |")
        self.assertEqual(
            self.tool.source_catalog_ids(line),
            [("claude", EN_LEAF), ("claude", ES_LEAF), ("claude", ES_THEOLOGY_LEAF)],
        )
        self.assertEqual(
            self.tool.PDF_LINK_RE.findall(f"[PDF](../../pdf/claude/{ES_THEOLOGY_LEAF}.pdf)"),
            [("claude", ES_THEOLOGY_LEAF)],
        )
        self.assertEqual(
            self.tool.WEB_LINK_RE.findall(f"[Leer](../../web/claude/{ES_THEOLOGY_LEAF}.html)"),
            [("claude", ES_THEOLOGY_LEAF)],
        )

        # catalog_occurrences() sees depth-2 links on es/library/*.md for own-language editions only.
        from unittest import mock
        temporary = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, temporary)
        (temporary / "library").mkdir()
        (temporary / "es/library").mkdir(parents=True)
        (temporary / "library/faith.md").write_text(
            f"# Faith\n\n| W | C |\n| --- | --- |\n| S | [Read](../web/claude/{EN_THEOLOGY_LEAF}.html) |\n",
            encoding="utf-8",
        )
        (temporary / "es/library/faith.md").write_text(
            f"# Fe {{#faith}}\n\n| W | C |\n| --- | --- |\n"
            f"| S | [Leer](../../web/claude/{ES_THEOLOGY_LEAF}.html) · "
            f"Previsto · [en inglés](../../web/claude/{EN_THEOLOGY_LEAF}.html) |\n",
            encoding="utf-8",
        )
        with mock.patch.object(self.tool, "ROOT", temporary):
            occurrences, _, _, _, _ = self.tool.catalog_occurrences("gpt", ["gpt", "claude"])
        self.assertEqual(occurrences[("claude", EN_THEOLOGY_LEAF)], ["library/faith.md"])
        self.assertEqual(occurrences[("claude", ES_THEOLOGY_LEAF)], ["es/library/faith.md"])

        # filter_catalog() handles depth-2 links and collapses adjacent Previsto tokens.
        catalog = (
            "# Fe {#faith}\n\n"
            "[Volver a la biblioteca](../README.md)\n\n"
            "| Obra | ChatGPT | Claude |\n"
            "| --- | --- | --- |\n"
            f"| **A** | Previsto · [Tratado](../../pdf/gpt/{EN_THEOLOGY_LEAF}.pdf) · "
            f"Previsto · [en inglés](../../web/gpt/{EN_THEOLOGY_LEAF}.html) | "
            f"[Leer](../../web/claude/{ES_THEOLOGY_LEAF}.html) |\n"
            f"| **B** | Previsto · [en inglés](../../web/gpt/held.html) | — |\n"
        )
        filtered = self.tool.filter_catalog("es/library/faith.md", catalog, {("claude", ES_THEOLOGY_LEAF)})
        self.assertNotIn("**B**", filtered)
        self.assertIn("| **A** | Previsto |", filtered)
        self.assertNotIn("Previsto · Previsto", filtered)
        empty = self.tool.filter_catalog("es/library/faith.md", catalog, set())
        self.assertIn(chrome.strings("es-US")["empty_shelf"], empty)

    def test_collapse_catalogue_cell_strips_orphaned_planned_tokens(self):
        from unittest import mock
        dup = self.tool.CATALOGUE_DUPLICATE
        self.assertEqual(
            self.tool.collapse_catalogue_cell(f"Previsto · [Título](a.html) · Previsto · {dup}", "es-US"),
            "Previsto · [Título](a.html)",
        )
        self.assertEqual(
            self.tool.collapse_catalogue_cell(
                f"Previsto · [Tratado](a.html) · Previsto · {dup} · Previsto · [En síntesis](b.html)", "es-US"
            ),
            "Previsto · [Tratado](a.html) · Previsto · [En síntesis](b.html)",
        )
        self.assertEqual(
            self.tool.collapse_catalogue_cell("Previsto · Previsto", "es-US"),
            "Previsto",
        )
        row = (
            f"| **La muerte** | Previsto · [Título](../../web/gpt/{EN_THEOLOGY_LEAF}.html) · "
            f"Previsto · [en inglés](../../pdf/gpt/{EN_THEOLOGY_LEAF}.pdf) |"
        )
        with mock.patch.object(
            self.tool, "source_to_output", return_value=f"../../web/gpt/{EN_THEOLOGY_LEAF}.html"
        ):
            rewritten = self.tool.rewrite_links(
                "es/library/faith.md", "es/library/faith.html", row, {("gpt", EN_THEOLOGY_LEAF)}
            )
        self.assertEqual(
            rewritten,
            f"| **La muerte** | Previsto · [Título](../../web/gpt/{EN_THEOLOGY_LEAF}.html) |",
        )

    def test_social_description_uses_language_fallback_and_strips_planned_notes(self):
        marked = self.tool.mark_planned_tags(
            "<p>Previsto · <a href='../../encyclicals/'>Encíclicas papales</a> "
            "incluye resúmenes generados con IA y ediciones históricas en latín y en inglés.</p>",
            "es-US",
        )
        description = self.tool.social_description(marked, "", tag="es-US")
        self.assertNotIn("aún no disponible", description)
        self.assertNotIn("Previsto", description)
        self.assertTrue(description.startswith("Encíclicas papales incluye"))
        self.assertEqual(
            self.tool.social_description('<p class="lede">Cargando…</p>', "", tag="es-US"),
            chrome.strings("es-US")["site_description"],
        )

    def test_social_meta_emits_og_locale_and_layout_emits_reciprocal_hreflang(self):
        from unittest import mock
        en_social = self.tool.social_meta("index.html", "Triptych", "Desc")
        es_social = self.tool.social_meta("es/index.html", "Triptych", "Desc")
        self.assertIn('<meta property="og:locale" content="en_US">', en_social)
        self.assertIn('<meta property="og:locale" content="es_US">', es_social)

        en_page = self.tool.wrap_in_layout(
            "library/faith.md", "library/faith.html", "page-shell page-catalog",
            "Faith", "", "<p>Faith catalog description long enough for social card testing here.</p>",
            False, {},
        )
        es_page = self.tool.wrap_in_layout(
            "es/library/faith.md", "es/library/faith.html", "page-shell page-catalog",
            "Fe", "", "<p>Descripción del catálogo de fe suficientemente larga para las pruebas sociales.</p>",
            False, {},
        )
        for page in (en_page, es_page):
            self.assertIn('<link rel="alternate" hreflang="en-US" href="https://mystago.gy/library/faith.html">', page)
            self.assertIn('<link rel="alternate" hreflang="es-US" href="https://mystago.gy/es/library/faith.html">', page)
            self.assertIn('<link rel="alternate" hreflang="x-default" href="https://mystago.gy/library/faith.html">', page)

        preview_page = self.tool.wrap_in_layout(
            "library/faith.md", "library/faith.html", "page-shell page-catalog",
            "Faith", "", "<p>Preview copy.</p>", True, {},
        )
        self.assertNotIn('rel="alternate"', preview_page)
        self.assertNotIn(self.tool.SITE_ORIGIN, preview_page)

        with mock.patch.object(self.tool, "publication_reader_contexts",
                               return_value=self.contexts(EN_THEOLOGY_LEAF, ES_THEOLOGY_LEAF)), \
                mock.patch.object(self.tool, "_reader_providers", return_value={"gpt", "claude", "gemini"}):
            en_alt = self.tool.language_alternates(
                f"web/claude/{EN_THEOLOGY_LEAF}.md", f"web/claude/{EN_THEOLOGY_LEAF}.html", "en-US", ()
            )
            es_alt = self.tool.language_alternates(
                f"web/claude/{ES_THEOLOGY_LEAF}.md", f"web/claude/{ES_THEOLOGY_LEAF}.html", "es-US", ()
            )
            print_alt = self.tool.language_alternates(
                f"print/claude/{EN_THEOLOGY_LEAF}.html", f"print/claude/{EN_THEOLOGY_LEAF}.html", "en-US", ()
            )
        self.assertEqual(en_alt, es_alt)
        self.assertIn(f'hreflang="es-US" href="https://mystago.gy/web/claude/{ES_THEOLOGY_LEAF}.html"', en_alt)
        self.assertIn(f'hreflang="x-default" href="https://mystago.gy/web/claude/{EN_THEOLOGY_LEAF}.html"', en_alt)
        self.assertEqual(print_alt, "")

    def test_catalogue_document_link_discloses_pdf_on_cross_language_print_only_links(self):
        direct = self.tool.catalogue_document_link(
            "en inglés",
            f"../../pdf/gpt/{EN_THEOLOGY_LEAF}.pdf",
            f"../../print/gpt/{EN_THEOLOGY_LEAF}.html?print=1",
            "es-US",
        )
        self.assertEqual(
            direct,
            f'[en inglés<span class="catalogue-format"> PDF</span>](../../print/gpt/{EN_THEOLOGY_LEAF}.html?print=1)',
        )
        print_view = self.tool.catalogue_document_link(
            "Guía",
            f"../../pdf/gpt/{EN_THEOLOGY_LEAF}.pdf",
            f"../../print/gpt/{EN_THEOLOGY_LEAF}.html",
            "es-US",
        )
        self.assertEqual(
            print_view,
            f'[Guía<span class="catalogue-format"> edición impresa</span>](../../print/gpt/{EN_THEOLOGY_LEAF}.html)',
        )
        web = self.tool.catalogue_document_link(
            "en inglés",
            f"../../web/gpt/{EN_THEOLOGY_LEAF}.html",
            f"../../web/gpt/{EN_THEOLOGY_LEAF}.html",
            "es-US",
        )
        self.assertEqual(web, f"[en inglés](../../web/gpt/{EN_THEOLOGY_LEAF}.html)")

    def test_native_print_spanish_landing_and_download_names(self):
        identity = f"publication:claude/{ES_LEAF}"
        row = {"id": identity, "output_id": identity, "document": identity, "edition": "main",
               "title": "Primer Domingo de Adviento"}
        ctx = {"documents": {identity: row}, "source_revision": "a" * 40, "endpoint": "", "archives": {}}
        page = native.landing(identity, f"print/claude/{ES_LEAF}.html", ctx,
                              label="Edición de Claude · Estudio completo", lang="es-US")
        self.assertIn('<article class="native-print-landing" lang="es-US" data-print-edition=', page["html"])
        self.assertIn("Edición de Claude · Estudio completo", page["html"])
        self.assertIn(">Generar PDF</button>", page["html"])
        self.assertIn(">Cancelar</button>", page["html"])
        self.assertIn(">Descargar PDF</a>", page["html"])
        self.assertNotIn("Generate PDF", page["html"])
        self.assertIn(
            ">Generar PDF</a>",
            native.reader_action(f"web/claude/{ES_LEAF}.html", f"print/claude/{ES_LEAF}.html", "Generar PDF"),
        )
        self.assertEqual(
            native.download_name(f"publication:claude/{ES_LEAF}", row),
            "pc-s01-first-sunday-of-advent-year-b-claude-es-us.pdf",
        )
        self.assertEqual(
            native.download_name(f"publication:claude/{ES_LEAF}-homily", row),
            "pc-s01-first-sunday-of-advent-year-b-homily-claude-es-us.pdf",
        )
        self.assertEqual(
            native.download_name(f"publication:claude/{EN_LEAF}", row),
            "pc-s01-first-sunday-of-advent-year-b-claude.pdf",
        )
        self.assertEqual(
            native.download_name(f"publication:claude/{ES_THEOLOGY_LEAF}", row),
            "sacraments-claude-es-us.pdf",
        )
        self.assertEqual(
            native.download_name(f"publication:claude/{ES_1962_LEAF}", row),
            "1962-01-first-sunday-of-advent-claude-es-us.pdf",
        )
        from unittest import mock
        route = f"web/claude/{ES_THEOLOGY_LEAF}.html"
        print_route = f"print/claude/{ES_THEOLOGY_LEAF}.html"
        with mock.patch.object(self.tool, "native_print_pages", return_value={"readers": {route: print_route}}), \
                mock.patch.object(self.tool, "publication_reader_shell", side_effect=lambda c, *a, **k: (c, "", "")), \
                mock.patch.object(self.tool, "publication_reader_contexts", return_value={}), \
                mock.patch.object(self.tool, "_reader_providers", return_value={"gpt", "claude", "gemini"}):
            rendered = self.tool.render_page(
                f"web/claude/{ES_THEOLOGY_LEAF}.md", "# Los siete sacramentos\n\nTexto.\n", route, False, {}
            )
        self.assertIn(">Generar PDF</a>", rendered)
        self.assertNotIn(">Generate PDF</a>", rendered)

    def test_site_css_and_catalogue_navigation_support_spanish_ui(self):
        css = (ROOT / "release/public-alpha/assets/site.css").read_text(encoding="utf-8")
        self.assertIn(".site-header nav { display: flex; align-items: center;", css)
        self.assertIn("z-index: 60;", css)
        self.assertIn("font-size: max(0.75rem, 0.75em);", css)
        self.assertIn(':root:lang(es) .page-shell.reading .toc::before { content: "Contenido"; }', css)
        self.assertIn(".language-switch > summary { border-color: ButtonText; }", css)
        js = (ROOT / "src/web/browser/shared/catalogue-navigation.js").read_text(encoding="utf-8")
        self.assertIn("new URL('es/', siteRoot)", js)
        self.assertIn("new URL('es/library/', siteRoot)", js)

    def test_document_library_preserves_rite_shelf_anchors_for_spanish_catalogs(self):
        import importlib.machinery
        import importlib.util
        loader = importlib.machinery.SourceFileLoader("triptych_document_library_test",
                                                      str(ROOT / "tools/document-library"))
        spec = importlib.util.spec_from_loader(loader.name, loader)
        doc_lib = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = doc_lib
        spec.loader.exec_module(doc_lib)
        self.assertEqual(
            doc_lib.catalog_page_href("es/library/novus-ordo-liturgy.md", "proper-postconciliar", ES_LEAF),
            "es/library/novus-ordo-liturgy.html#sunday-propers-calendar",
        )
        self.assertEqual(
            doc_lib.catalog_page_href("es/library/novus-ordo-liturgy.md", "seasonal-handbook-postconciliar", ES_LEAF),
            "es/library/novus-ordo-liturgy.html#seasonal-handbooks",
        )
        self.assertEqual(
            doc_lib.catalog_page_href("es/library/traditional-latin-mass.md", "proper-1962", ES_1962_LEAF),
            "es/library/traditional-latin-mass.html#sunday-propers-calendar",
        )
        self.assertEqual(
            doc_lib.catalog_page_href(
                "es/library/traditional-latin-mass.md", "proper-1962",
                "liturgy/roman-rite/1962/es-us/propers/ritual/nuptial-mass",
            ),
            "es/library/traditional-latin-mass.html#other-masses",
        )
        self.assertEqual(
            doc_lib.catalog_page_href("es/library/faith.md", "sacraments", ES_THEOLOGY_LEAF),
            "es/library/faith.html",
        )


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
