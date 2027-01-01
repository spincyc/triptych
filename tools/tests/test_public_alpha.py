from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
import gzip
import hashlib
import html
import importlib.machinery
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import unittest
from unittest import mock

try:
    from .test_public_alpha_quarantine import install_test_quarantine
    from ._product_data import browser_data_root as prepared_browser_data_root, read_json as read_product_json
except ImportError:
    from test_public_alpha_quarantine import install_test_quarantine
    from _product_data import browser_data_root as prepared_browser_data_root, read_json as read_product_json


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
TOOL_PATH = REPOSITORY_ROOT / "tools/public-alpha"


def load_tool():
    loader = importlib.machinery.SourceFileLoader("test_public_alpha_tool", str(TOOL_PATH))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    if spec is None:
        raise RuntimeError("could not load tools/public-alpha")
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class PublicAlphaTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.root = Path(self.temporary_directory.name)
        self.tool = load_tool()
        self.tool.ROOT = self.root
        self.tool.MANIFEST_PATH = self.root / "release/public-alpha.json"
        self.tool.TEMPLATE_ROOT = self.root / "release/public-alpha"
        self.tool.OUTPUT_ROOT = self.root / "build/public-alpha"
        self.quarantine_marker = "PROJECT-CREATED PUBLIC-ALPHA QUARANTINE MUTATION"
        install_test_quarantine(self.tool, self.root, self.quarantine_marker)
        self.tool.PAGE_MAP = {
            "README.md": "index.html",
            "library/curriculums.md": "library/curriculums.html",
            "library/ecclesiastical-latin.md": "library/ecclesiastical-latin.html",
            "library/test.md": "library/test.html",
        }
        self.tool.SITE_SOURCE_PATHS = set(self.tool.PAGE_MAP) | {
            "LICENSES/MIT.txt",
            "release/public-alpha/layout.html",
            "release/public-alpha/assets/site.css",
            "release/public-alpha/assets/social-card.png",
            "release/public-alpha/assets/icon.png",
            "requirements-public-alpha.txt",
            "tools/public-alpha",
            "scripts/_markdown_render.py",
        }
        self.write("README.md", b"# Test\n")
        self.write(
            "library/test.md",
            b"# Test shelf\n\n[Work](../pdf/gpt/work.pdf)\n",
        )
        self.write(
            "library/curriculums.md",
            b"# Curriculums\n\n[Ecclesiastical Latin](ecclesiastical-latin.md)\n",
        )
        self.write(
            "library/ecclesiastical-latin.md",
            b"# Ecclesiastical Latin\n\n[Return to Curriculums](curriculums.md)\n",
        )
        # The stub carries the head markers as well as the content, because the
        # link-preview metadata is verified in the built artifact: a layout that
        # renders no head would let every page pass for want of a place to fail.
        self.write(
            "release/public-alpha/layout.html",
            b'{{ROBOTS}}<link rel="apple-touch-icon" href="{{ICON_PATH}}">'
            b"{{SOCIAL}}{{CONTENT}}\n",
        )
        self.write("release/public-alpha/assets/site.css", b"body {}\n")
        # The real card and icon, because the link-preview metadata reads their
        # own dimensions out of them rather than restating a size beside them.
        for asset in ("assets/social-card.png", "assets/icon.png"):
            self.write(
                f"release/public-alpha/{asset}",
                (REPOSITORY_ROOT / "release/public-alpha" / asset).read_bytes(),
            )
        self.write(
            "requirements-public-alpha.txt",
            (REPOSITORY_ROOT / "requirements-public-alpha.txt").read_bytes(),
        )
        self.write("tools/public-alpha", b"test generator\n")
        self.write("scripts/_markdown_render.py", b"test renderer\n")
        self.write("release/rights/approval.md", b"stale approval record\n")
        self.write("src/gpt/work/main.tex", b"source\n")
        self.write(
            "src/common/document-schemas/registry.toml",
            b'schema_version = 1\nrecord_type = "document-schema-registry"\n'
            b'manifest_name = "publication.toml"\ndescription = "Test document kinds"\n'
            b'[[types]]\nkind = "fixture"\npatterns = ["*"]\n'
            b'profile = "guidance/editorial.md"\nrequired_roles = []\nrequirements = []\n',
        )
        self.ensure_source_manifests()
        self.write("pdf/gpt/work.pdf", b"current pdf bytes\n")
        self.write("LICENSES/MIT.txt", b"test license\n")
        self.manifest = self.make_manifest()
        self.write_manifest()

    def test_source_validation_and_identities_share_only_the_current_operation(self) -> None:
        from _document_types import Assembly
        with mock.patch("_document_types.Assembly", wraps=Assembly) as make_assembly:
            with self.tool.held_repository_inputs():
                first = self.tool.publication_source_identity("gpt", "work")
                self.tool.publication_source_records()
                self.assertEqual(make_assembly.call_count, 1)
                held = self.tool.document_assembly()
                self.assertIs(held, self.tool.document_assembly())
            self.write("src/gpt/work/main.tex", b"Revised source.\n")
            with self.tool.held_repository_inputs():
                second = self.tool.publication_source_identity("gpt", "work")
                self.assertIsNot(held, self.tool.document_assembly())
                self.assertEqual(make_assembly.call_count, 2)
        self.assertNotEqual(first["content"]["sha256"], second["content"]["sha256"])

    def write(self, relative: str, data: bytes) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        if (re.fullmatch(r"src/(gpt|claude|gemini)/.+/main\.tex", relative)
                and (self.root / "src/common/document-schemas/registry.toml").is_file()):
            self.ensure_source_manifests()

    def ensure_source_manifests(self) -> None:
        from _document_schema import adapter_manifest, dumps_manifest
        for provider in ("gpt", "claude", "gemini"):
            for main in (self.root / "src" / provider).rglob("main.tex"):
                path = main.parent / "publication.toml"
                if not path.exists():
                    path.write_text(dumps_manifest(adapter_manifest(self.root, main.parent)))

    def make_propers_read_fixture(
        self, *, rights: str = "public-domain", current_appointments: bool = False,
    ) -> dict:
        """Bind a tiny projection, optionally using a real appointed Mass."""
        prefix = "src/web/data/structure/propers/"
        masses = [
            {
                "key": key, "name": name, "kind": "temporal", "season": "easter",
                "date": None, "coverage": {"available": 1},
                "common_from": None, "common_sets": [], "registry": [],
                "takes_from": None, "text_status": "available",
                "forms": [{"id": "mass", "name": "Mass", "ordinal": 1}],
                "propers": [{"name": "Introit", "text": name, "rights": rights}],
            }
            for key, name in (("pentecost-sunday", "Pentecost"),
                              ("trinity-sunday", "Trinity"))
        ]
        structure = {
            "schema": "triptych-propers-structure/v1", "calendar": "roman-1962",
            "edition": "1962 Missal", "edition_short": "1962",
            "numbering": {}, "translations": [], "languages": [],
            "coverage": {}, "masses": masses,
        }
        if current_appointments:
            # Reuse generated source-owned facts and an anchored choice rather
            # than creating a second opinion about their semantic contract.
            generated = read_product_json("structure/propers/roman-1962.json")
            masses[:] = [next(
                mass for mass in generated["masses"]
                if any(isinstance(proper.get("ordinary_disposition"), dict)
                       and "anchor" in proper["ordinary_disposition"]
                       for proper in mass["propers"])
            )]
            structure["proper_appointment_facts"] = generated["proper_appointment_facts"]
        raw = (json.dumps(structure, sort_keys=True) + "\n").encode()
        self.write(prefix + "roman-1962.json", raw)
        generation = digest(raw)
        index = {
            "default": "roman-1962",
            "missals": [{
                "id": "roman-1962", "edition": "1962 Missal",
                "edition_short": "1962",
                "read_payload": {
                    "catalog": "structure/propers/catalog/roman-1962.json",
                    "mass_prefix": "structure/propers/mass/roman-1962/",
                },
            }],
        }
        self.write(prefix + "index.json", (json.dumps(index) + "\n").encode())
        catalog = {
            "schema": "triptych-propers-read-catalog/v1",
            "calendar": "roman-1962", "generation": generation,
            "structure": {key: value for key, value in structure.items()
                          if key != "masses"},
            "masses": [{
                **{field: mass[field] for field in
                   ("key", "name", "kind", "season", "date", "coverage")},
                # The producer writes `listing` on every descriptor, null
                # where the Mass carries no formulary-list presentation.
                "listing": mass.get("listing"),
                "titles": mass.get("titles"),
                "forms": [{field: form.get(field) for field in ("id", "name", "ordinal")}
                          for form in mass.get("forms") or []],
            } for mass in masses],
        }
        self.write(prefix + "catalog/roman-1962.json",
                   (json.dumps(catalog) + "\n").encode())
        for mass in masses:
            envelope = {
                "schema": "triptych-propers-read-mass/v1",
                "calendar": "roman-1962", "generation": generation,
                "mass": mass,
            }
            self.write(prefix + f"mass/roman-1962/{mass['key']}.json",
                       (json.dumps(envelope) + "\n").encode())
        return {"index": index, "catalog": catalog, "structure": structure}

    def write_json(self, relative: str, payload: object) -> None:
        self.write(relative, (json.dumps(payload) + "\n").encode())

    def add_propers_reader_fixture(self, structure: dict) -> str:
        """Use the actual producer's thin metadata and Mass serialization."""
        from _reader_publication_products import _tool
        owner = _tool(REPOSITORY_ROOT, "mass-propers")
        calendar = structure["calendar"]
        prefix = "src/web/data/structure/propers/"
        self.write(prefix + calendar + ".json", owner._serialise_structure(structure).encode())
        reader = owner.reader_structure(structure)
        generation = digest((owner._compact(reader) + "\n").encode())
        relative = f"structure/propers/reader/{calendar}.json"
        self.write_json("src/web/data/" + relative, dict(reader, generation=generation))
        catalog, masses = owner.read_payloads(structure, generation)
        self.write_json(prefix + f"catalog/{calendar}.json", catalog)
        for key, mass in masses.items():
            self.write_json(prefix + f"mass/{calendar}/{key}.json", mass)
        index_path = self.root / prefix / "index.json"
        index = json.loads(index_path.read_text()) if index_path.exists() else {"default": calendar, "missals": []}
        index["missals"] = [row for row in index["missals"] if row["id"] != calendar]
        index["missals"].append({
            "id": calendar, "edition": structure["edition"], "edition_short": structure["edition_short"],
            "reader_index": True, "reader_file": relative,
            "read_payload": {"catalog": f"structure/propers/catalog/{calendar}.json",
                             "mass_prefix": f"structure/propers/mass/{calendar}/"}})
        self.write_json(prefix + "index.json", index)
        return relative

    def test_reader_split_validates_all_calendars_against_exact_public_bytes(self) -> None:
        structure = self.make_propers_read_fixture()["structure"]
        for calendar in ("roman-1962", "roman-pre-1955", "postconciliar"):
            self.add_propers_reader_fixture(dict(structure, calendar=calendar))
        data_root = self.root / "src/web/data"
        validated = {}
        # The synthetic "postconciliar" structure is a relabelled 1962 fixture;
        # the real calendar's finite actor descriptors are not part of it.
        import _source_local_actor_sequences
        with mock.patch.object(_source_local_actor_sequences, "load_sources", return_value={}):
            for path in data_root.rglob("*.json"):
                relative = path.relative_to(data_root).as_posix()
                if "/reader/" not in relative:
                    validated[relative] = self.tool.validate_liturgical_public_data(path)
        proofs = self.tool.validate_propers_read_payload_sources(data_root, validated_sources=validated)
        self.assertEqual(len(proofs), 3)
        for relative, proof in proofs.items():
            self.tool.validate_liturgical_public_data(data_root / relative, proper_reader_binding=proof)
        missing = dict(validated)
        del missing["structure/propers/postconciliar.json"]
        with self.assertRaisesRegex(self.tool.ReleaseError, "lack current public validation"):
            self.tool.validate_propers_read_payload_sources(data_root, validated_sources=missing)
        source = data_root / "structure/propers/postconciliar.json"
        source.write_bytes(source.read_bytes() + b"\n")
        with self.assertRaisesRegex(self.tool.ReleaseError, "lack current public validation"):
            self.tool.validate_propers_read_payload_sources(data_root, validated_sources=validated)

    def test_reader_split_rejects_forged_metadata_generations_and_foreign_mass_paths(self) -> None:
        prefix = "src/web/data/structure/propers/"
        cases = (
            ("reader/roman-1962.json", lambda value: value.update(edition="Forged")),
            ("reader/roman-1962.json", lambda value: value.update(generation="0" * 64)),
            ("reader/roman-1962.json", lambda value: value.update(source_sha256="0" * 64)),
            ("reader/roman-1962.json", lambda value: value.update(name_execution_source_coverage={"sources": 2})),
            ("reader/roman-1962.json", lambda value: value["masses"][0].update(payload="structure/propers/mass/other/pentecost-sunday.json")),
            ("reader/roman-1962.json", lambda value: value["masses"].append(value["masses"][0])),
            ("mass/roman-1962/pentecost-sunday.json", lambda value: value.update(generation="0" * 64)),
            ("mass/roman-1962/pentecost-sunday.json", lambda value: value.update(calendar="postconciliar")),
            ("index.json", lambda value: value["missals"].append(value["missals"][0])),
        )
        for relative, mutate in cases:
            with self.subTest(relative=relative, mutation=mutate):
                self.add_propers_reader_fixture(self.make_propers_read_fixture()["structure"])
                value = json.loads((self.root / prefix / relative).read_text())
                mutate(value)
                self.write_json(prefix + relative, value)
                with self.assertRaises(self.tool.ReleaseError):
                    self.tool.validate_propers_read_payload_sources(self.root / "src/web/data")
        self.add_propers_reader_fixture(self.make_propers_read_fixture()["structure"])
        (self.root / prefix / "mass/roman-1962/pentecost-sunday.json").unlink()
        with self.assertRaisesRegex(self.tool.ReleaseError, "missing or unsafe"):
            self.tool.validate_propers_read_payload_sources(self.root / "src/web/data")
        self.add_propers_reader_fixture(self.make_propers_read_fixture()["structure"])
        self.write_json(prefix + "mass/foreign/pentecost-sunday.json", {})
        with self.assertRaisesRegex(self.tool.ReleaseError, "orphaned"):
            self.tool.validate_propers_read_payload_sources(self.root / "src/web/data")

    def test_reader_metadata_requires_join_and_still_rejects_quarantine_and_rights(self) -> None:
        structure = self.make_propers_read_fixture()["structure"]
        relative = self.add_propers_reader_fixture(structure)
        data_root = self.root / "src/web/data"
        path = data_root / relative
        with self.assertRaisesRegex(self.tool.ReleaseError, "validated source join"):
            self.tool.validate_liturgical_public_data(path)
        for field, value, message in (("edition", self.quarantine_marker, "quarantined English body"),
                                      ("coverage", {"rights": "permission"}, "permission-scoped rights")):
            with self.subTest(field=field):
                self.add_propers_reader_fixture(dict(structure, **{field: value}))
                proofs = self.tool.validate_propers_read_payload_sources(data_root)
                with self.assertRaisesRegex(self.tool.ReleaseError, message):
                    self.tool.validate_liturgical_public_data(path, proper_reader_binding=proofs[relative])
        self.add_propers_reader_fixture(structure)
        proofs = self.tool.validate_propers_read_payload_sources(data_root)
        path.write_bytes(path.read_bytes() + b"\n")
        with self.assertRaisesRegex(self.tool.ReleaseError, "validated source join"):
            self.tool.validate_liturgical_public_data(path, proper_reader_binding=proofs[relative])

    def test_reader_metadata_cannot_hide_incomplete_finite_source_domain(self) -> None:
        structure = self.make_propers_read_fixture()["structure"]
        structure["name_execution_source_coverage"] = {
            "schema": "triptych-name-source-coverage/v1", "sources": 2,
            "historical_named_translations_added": 0, "count_basis": "distinct-exact-recipient-occurrences"}
        self.add_propers_reader_fixture(structure)
        self.write_json("src/web/data/bibles.json", {"bibles": [{"id": "offered", "numbering": "vulgate"}]})
        self.write("src/sources/bibles/offered/chapters/Ps/1.json", b"{}\n")
        self.write("src/web/browser/shared/browser-core.js", b"// fixture\n")
        for entrance in self.tool.WEB_BROWSER_ENTRANCES:
            self.write(f"src/web/browser/{entrance}/index.html", b"<main>fixture</main>\n")
        with self.assertRaisesRegex(self.tool.ReleaseError, "finite name coverage disagrees"):
            self.tool.web_data_files()

    def test_page_classes_are_semantic_and_stable(self) -> None:
        self.assertEqual(
            self.tool.page_classes("README.md", "index.html"),
            "page-shell page-home",
        )
        self.assertEqual(
            self.tool.page_classes("ABOUT.md", "about.html"),
            "page-shell page-utility",
        )
        self.assertEqual(
            self.tool.page_classes("library/test.md", "library/test.html"),
            "page-shell page-catalog",
        )
        self.assertEqual(
            self.tool.page_classes("web/gpt/work.md", "web/gpt/work.html"),
            "page-shell page-reader reading",
        )
        self.assertEqual(
            self.tool.page_classes("CONTRIBUTING.md", "contributing.html"),
            "page-shell page-utility",
        )
        # A source reader wears the colour and shelf of the instrument that
        # lists it (guidance/corpus-browser-vision.md, 2026-11-16).
        papal = "papal-documents/1751-02-20--example--en.html"
        self.assertEqual(
            self.tool.page_classes(papal, papal),
            "page-shell page-reader reading section-toned section-white",
        )
        self.assertIn("Papal Encyclicals", self.tool.breadcrumb(papal, papal))
        self.assertIn('href="../encyclicals/index.html"', self.tool.breadcrumb(papal, papal))
        printed = "print/gpt/liturgy/roman-rite/1962/reference/guide.html"
        self.assertEqual(
            self.tool.page_classes(printed, printed),
            "page-shell page-reader reading section-toned section-red",
        )
        printed_papal = "print/" + papal
        self.assertIn("section-white", self.tool.page_classes(printed_papal, printed_papal))
        self.assertIn('href="../../encyclicals/index.html"', self.tool.breadcrumb(printed_papal, printed_papal))
        printed_bible = "print/bibles/douay-rheims.html"
        self.assertEqual(
            self.tool.page_classes(printed_bible, printed_bible),
            "page-shell page-reader reading section-toned section-white",
        )
        self.assertIn('href="../../index.html"', self.tool.breadcrumb(printed_bible, printed_bible))
        calendar_src = self.tool.CALENDAR_ICS_SOURCE_RELATIVE.as_posix()
        self.assertEqual(
            self.tool.page_classes(calendar_src, self.tool.CALENDAR_ICS_PAGE_OUTPUT),
            "page-shell page-catalog section-toned section-red",
        )
        reading_plan_src = self.tool.READING_PLAN_ICS_SOURCE_RELATIVE.as_posix()
        self.assertEqual(
            self.tool.page_classes(reading_plan_src, "scripture/calendars/index.html"),
            "page-shell page-catalog section-toned section-gold",
        )
        self.assertEqual(
            self.tool.page_classes(reading_plan_src, "es/scripture/calendars/index.html"),
            "page-shell page-catalog section-toned section-gold",
        )
        self.assertIn(
            'href="../index.html"',
            self.tool.breadcrumb("library/faith.md", "library/faith.html"),
        )
        latin_crumb = self.tool.breadcrumb(
            "library/ecclesiastical-latin.md", "library/ecclesiastical-latin.html"
        )
        self.assertIn(">Formation</a>", latin_crumb)
        self.assertIn(">Curriculums</a>", latin_crumb)
        self.assertIn(
            'href="../index.html"',
            self.tool.breadcrumb("docs/printing.md", "docs/printing.html"),
        )
        self.assertIn(
            'href="index.html"',
            self.tool.breadcrumb("src/web/browser/scripture/track.html", "scripture/track.html"),
        )
        self.assertEqual(
            self.tool.breadcrumb("src/web/browser/liturgy/day.html", "liturgy/day.html"),
            "",
        )
        plan = "reading-plans/narrative-spine-story-douay-rheims.html"
        self.assertEqual(
            self.tool.page_classes(plan, plan),
            "page-shell page-reader reading section-toned section-gold",
        )

    def test_catalog_render_rejects_internal_reader_labels(self) -> None:
        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.reject_internal_reader_labels(
                "library/test.md", "<p>PC-ANN-001</p>"
            )
        self.assertIn(
            "internal postconciliar registry identifier", str(failure.exception)
        )

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.reject_internal_reader_labels(
                "library/test.md", "<!-- triptych-publication-id: work -->"
            )
        self.assertIn("internal publication marker", str(failure.exception))

    def test_public_layout_uses_accessible_restrained_ornament_and_stable_nav(
        self,
    ) -> None:
        layout = (
            REPOSITORY_ROOT / "release/public-alpha/layout.html"
        ).read_text(encoding="utf-8")
        self.assertIn('class="triptych-mark" aria-hidden="true"', layout)
        self.assertIn('class="triptych-divider" aria-hidden="true"', layout)
        self.assertNotIn("℣", layout)
        self.assertNotIn("℟", layout)
        # The chrome's words are the site's language tables
        # (release/site-languages.toml); the layout names them by role.
        english = load_tool().site_strings("en-US")
        self.assertIn(">{{NAV_ABOUT}}</a>", layout)
        self.assertIn(">{{NAV_FEEDBACK}}</a>", layout)
        self.assertEqual((english["nav_about"], english["nav_feedback"]), ("About", "Feedback"))
        # The library is the landing page now; a separate Library entry would be a
        # second name for Home.
        self.assertNotIn(">Library</a>", layout)
        self.assertEqual(english["nav_home"], "Home")
        self.assertIn("<span>{{TAGLINE}}</span>", layout)
        self.assertEqual(english["tagline"], "AI Driven Studies in Catholic Faith, Worship, and Law")
        self.assertNotIn("Faith · Worship · Law", layout)
        self.assertNotIn("Browse the library", layout)
        self.assertNotIn("Give feedback", layout)
        self.assertIn("{{HOME_CURRENT}}", layout)
        self.assertIn("{{BREADCRUMB}}", layout)

    def render_browser_head(self, output_relative: str) -> str:
        source = REPOSITORY_ROOT / "src/web/browser" / output_relative
        tool = load_tool()
        page = tool.render_browser_page(source, output_relative, False, {})
        return page.split("</head>")[0]

    def test_canonical_public_origin_and_relative_artifact_routes_are_distinct(self) -> None:
        tool = load_tool()
        self.assertEqual(tool.SITE_ORIGIN, "https://mystago.gy")
        self.assertEqual(
            tool.public_site_url("liturgy/day.html"),
            "https://mystago.gy/liturgy/day.html",
        )
        self.assertEqual(
            tool.public_site_url(tool.SOCIAL_CARD_RELATIVE),
            "https://mystago.gy/assets/social-card.png",
        )
        for unsafe in ("", "/liturgy/day.html", "../liturgy/day.html"):
            with self.subTest(unsafe=unsafe):
                with self.assertRaises(tool.ReleaseError):
                    tool.public_site_url(unsafe)

        # Canonical metadata is absolute, but artifact navigation stays
        # relative so the same output works at the custom-domain root and in a
        # GitHub Pages project-path preview.
        self.assertEqual(
            tool.relative_link("liturgy/day.html", "index.html"),
            "../index.html",
        )

    def test_every_browser_page_carries_its_own_link_preview(self) -> None:
        """A shared preview is barely better than none, so each page states itself."""
        tool = load_tool()
        seen: dict[str, set[str]] = {"og:title": set(), "og:url": set()}
        indexed = 0
        for output_relative, source in sorted(tool.web_browser_pages().items()):
            head = tool.render_browser_page(source, output_relative, False, {}).split(
                "</head>"
            )[0]
            if f'<meta name="robots" content="{tool.ROBOTS_DIRECTIVES}">' in head:
                self.assertNotIn("og:url", head)
                self.assertNotIn(tool.SITE_ORIGIN, head)
                continue
            indexed += 1
            properties = dict(tool.SOCIAL_PROPERTY_RE.findall(head))
            names = dict(tool.SOCIAL_NAME_RE.findall(head))
            for required in ("og:type", "og:site_name", "og:title", "og:description",
                             "og:url", "og:image", "og:image:width", "og:image:height"):
                self.assertIn(required, properties, f"{output_relative} lacks {required}")
            self.assertEqual(names["twitter:card"], "summary_large_image")
            self.assertEqual(names["description"], properties["og:description"])
            # Apple's TN3156: the site name belongs in og:site_name, not in the
            # title, or the preview reads as the site repeated.
            self.assertEqual(properties["og:site_name"], tool.SITE_NAME)
            self.assertNotIn(f"· {tool.SITE_NAME}", properties["og:title"])
            self.assertEqual(
                properties["og:url"], tool.public_site_url(output_relative)
            )
            self.assertEqual(
                properties["og:image"],
                tool.public_site_url(tool.SOCIAL_CARD_RELATIVE),
            )
            seen["og:title"].add(properties["og:title"])
            seen["og:url"].add(properties["og:url"])
        self.assertEqual(len(seen["og:title"]), indexed)
        self.assertEqual(len(seen["og:url"]), indexed)

    def test_link_preview_description_matches_declared_browser_description(self) -> None:
        head = self.render_browser_head("liturgy/index.html")
        source = (
            REPOSITORY_ROOT / "src/web/browser/liturgy/index.html"
        ).read_text(encoding="utf-8")
        declared = re.search(
            r'<meta name="description" content="([^"]+)"', source
        )
        self.assertIsNotNone(declared)
        expected = html.escape(html.unescape(declared.group(1)), quote=True)
        tool = load_tool()
        properties = dict(tool.SOCIAL_PROPERTY_RE.findall(head))
        names = dict(tool.SOCIAL_NAME_RE.findall(head))
        self.assertEqual(names["description"], expected)
        self.assertEqual(properties["og:description"], expected)
        self.assertEqual(names["twitter:description"], expected)

    def test_link_preview_prefers_a_declared_description_over_a_placeholder(
        self,
    ) -> None:
        tool = load_tool()
        placeholder = '<p class="lede">Loading the plan…</p>'
        self.assertEqual(
            tool.social_description(placeholder, ""), tool.SITE_DESCRIPTION
        )
        self.assertEqual(
            tool.social_description(placeholder, "What this page is."),
            "What this page is.",
        )
        # A lede that says something is used verbatim; a later paragraph on a
        # page that already has a lede never stands in for it.
        stated = (
            '<p class="lede">The full text of any Mass in either missal, in the '
            "translations this site can publish.</p><p>Something else entirely "
            "that is quite long enough to pass the floor on its own.</p>"
        )
        self.assertTrue(tool.social_description(stated, "").startswith("The full text"))

    def test_link_preview_image_meets_apples_stated_minimums(self) -> None:
        tool = load_tool()
        width, height = tool.png_dimensions(
            REPOSITORY_ROOT / "release/public-alpha" / tool.SOCIAL_CARD_RELATIVE
        )
        self.assertGreaterEqual(width, tool.PREVIEW_IMAGE_MINIMUM_WIDTH)
        self.assertGreater(height, 0)
        side, other = tool.png_dimensions(
            REPOSITORY_ROOT / "release/public-alpha" / tool.SITE_ICON_RELATIVE
        )
        self.assertEqual(side, other)
        self.assertGreaterEqual(side, tool.PREVIEW_ICON_MINIMUM_SIDE)

    def test_link_preview_verifier_rejects_the_retired_pages_origin(self) -> None:
        output_relative = "build/link-preview-origin-test"
        output = self.root / output_relative
        for relative in (
            self.tool.SOCIAL_CARD_RELATIVE,
            self.tool.SITE_ICON_RELATIVE,
        ):
            self.write(
                f"{output_relative}/{relative}",
                (self.tool.TEMPLATE_ROOT / relative).read_bytes(),
            )
        page = (
            '<meta name="description" content="Canonical origin test">\n'
            '<link rel="apple-touch-icon" href="assets/icon.png">\n'
            + self.tool.social_meta(
                "index.html", "Canonical origin test", "Canonical origin test"
            )
        )
        self.write(f"{output_relative}/index.html", page.encode())

        self.assertEqual(self.tool.verify_link_previews(output, False, {}), [])

        stale = page.replace(
            "https://mystago.gy/", "https://spincyc.github.io/triptych/"
        )
        self.write(f"{output_relative}/index.html", stale.encode())
        errors = self.tool.verify_link_previews(output, False, {})
        self.assertTrue(
            any("og:url is not https://mystago.gy/" in error for error in errors)
        )
        self.assertTrue(
            any("og:image is not https://mystago.gy/" in error for error in errors)
        )

    def test_no_index_artifact_does_not_advertise_the_public_site(self) -> None:
        tool = load_tool()
        source = REPOSITORY_ROOT / "src/web/browser/liturgy/propers-reader.html"
        page = tool.render_browser_page(
            source, "liturgy/propers-reader.html", True, {}
        )
        self.assertNotIn("og:url", page)
        self.assertNotIn(tool.SITE_ORIGIN, page)
        # It still describes itself, for a reader and for the tab.
        self.assertIn('<meta name="description"', page)

    def test_layout_carries_the_preview_icon_and_social_markers(self) -> None:
        layout = (REPOSITORY_ROOT / "release/public-alpha/layout.html").read_text(
            encoding="utf-8"
        )
        self.assertIn("{{SOCIAL}}", layout)
        self.assertIn('rel="apple-touch-icon"', layout)
        self.assertIn("{{ICON_PATH}}", layout)

    def test_home_browser_title_is_not_duplicated(self) -> None:
        self.assertEqual(self.tool.document_title("Triptych"), "Triptych")
        self.assertEqual(self.tool.document_title("Library"), "Library · Triptych")

    def test_home_can_render_without_the_publication_print_inventory(self) -> None:
        with mock.patch.object(self.tool, "native_print_pages", side_effect=AssertionError):
            page = self.tool.render_source_page("README.md", "index.html", set(), False, {})
        self.assertIn(">Test</h1>", page)

    def test_home_identity_moves_to_header_and_opening_section_becomes_h1(self) -> None:
        source = (
            "# Triptych\n\n"
            "*AI Driven Studies in Catholic Faith, Worship, and Law*\n\n"
            "## Don’t Panic!\n\n"
            "Opening.\n\n"
            "## Library\n"
        )
        body = self.tool.page_body_markdown("README.md", source)
        self.assertTrue(body.startswith("# Don’t Panic!\n"))
        self.assertNotIn("# Triptych", body)
        self.assertNotIn("AI Driven Studies", body)
        self.assertIn("## Library", body)
        self.assertEqual(
            self.tool.page_body_markdown("library/test.md", source),
            source,
        )
        library_with_return = (
            "# Faith\n\n"
            "<!-- triptych-publication-id: articles/faith/example -->\n\n"
            "[Return to the library](../README.md)\n\n"
            "Opening prose.\n"
        )
        stripped = self.tool.page_body_markdown("library/faith.md", library_with_return)
        self.assertNotIn("Return to the library", stripped)
        self.assertIn("Opening prose.", stripped)

    def test_primary_navigation_marks_the_contextual_destination(self) -> None:
        self.assertEqual(
            self.tool.navigation_state("README.md"),
            (' aria-current="page"', "", ""),
        )
        self.assertEqual(
            self.tool.navigation_state("ABOUT.md"),
            ("", ' aria-current="page"', ""),
        )
        # A shelf and a reading page are both reached from the landing page,
        # which is where the library lives.
        self.assertEqual(
            self.tool.navigation_state("library/test.md"),
            (' aria-current="page"', "", ""),
        )
        self.assertEqual(
            self.tool.navigation_state("web/gpt/work.md"),
            (' aria-current="page"', "", ""),
        )
        self.assertEqual(
            self.tool.navigation_state("print/gpt/work.html"),
            (' aria-current="page"', "", ""),
        )
        self.assertEqual(
            self.tool.navigation_state("papal-documents/1751-02-20--example--en.html"),
            (' aria-current="page"', "", ""),
        )
        self.assertEqual(
            self.tool.navigation_state("reading-plans/narrative-spine-story-douay-rheims.html"),
            (' aria-current="page"', "", ""),
        )
        self.assertEqual(
            self.tool.navigation_state("docs/printing.md"),
            (' aria-current="page"', "", ""),
        )
        for entrance in self.tool.WEB_BROWSER_ENTRANCES:
            self.assertEqual(
                self.tool.navigation_state(f"src/web/browser/{entrance}/index.html"),
                (' aria-current="page"', "", ""),
                entrance,
            )
        self.assertEqual(
            self.tool.navigation_state("src/web/browser/es/scripture/track.html"),
            (' aria-current="page"', "", ""),
        )
        for utility in ("LICENSE", "THIRD_PARTY.md", "release/public-alpha/404.md"):
            self.assertEqual(self.tool.navigation_state(utility), ("", "", ""), utility)

    def test_reader_breadcrumb_uses_owning_subject_shelf(self) -> None:
        crumb = self.tool.breadcrumb(
            "web/gpt/history/catholic-exorcism/01-history-and-current-practice.md",
            "web/gpt/history/catholic-exorcism/01-history-and-current-practice.html",
        )
        self.assertIn('aria-label="Breadcrumb"', crumb)
        self.assertIn(">Library</a>", crumb)
        self.assertIn(">Catholic Exorcism</a>", crumb)
        self.assertIn("../../../../library/catholic-exorcism.html", crumb)
        self.assertIn("../../../../index.html", crumb)

    def test_markdown_table_headers_receive_column_scope(self) -> None:
        self.assertEqual(
            self.tool.add_table_header_scopes(
                "<table><thead><tr><th>Name</th><th>Focus</th></tr></thead></table>"
            ),
            '<table><thead><tr><th scope="col">Name</th>'
            '<th scope="col">Focus</th></tr></thead></table>',
        )

    def test_empty_table_head_is_dropped_but_a_head_with_text_is_kept(self) -> None:
        empty = (
            "<table>\n<thead>\n<tr>\n<th style=\"text-align: left;\"></th>\n<th>&nbsp;</th>\n"
            "</tr>\n</thead>\n<tbody>\n<tr>\n<td>a</td>\n<td>b</td>\n</tr>\n</tbody>\n</table>"
        )
        self.assertEqual(
            self.tool.drop_empty_table_heads(empty),
            "<table>\n<tbody>\n<tr>\n<td>a</td>\n<td>b</td>\n</tr>\n</tbody>\n</table>",
        )
        for head in ("<th>Name</th><th></th>", "<th></th><th><strong>Focus</strong></th>"):
            with self.subTest(head=head):
                html = f"<table><thead><tr>{head}</tr></thead><tbody><tr><td>a</td><td>b</td></tr></tbody></table>"
                self.assertEqual(self.tool.drop_empty_table_heads(html), html)
        page = self.tool.render_page(
            "web/test/studies/subject.md",
            "# Subject\n\n|  |  |\n|:--|:--|\n| a | b |\n\n| **Date** | **Event** |\n|:--|:--|\n| 1873 | x |\n",
            "web/test/studies/subject.html", True, {},
        )
        self.assertEqual(page.count("<thead>"), 1)
        self.assertIn("<strong>Date</strong>", page)

    def test_fenced_block_becomes_preformatted_text(self) -> None:
        import markdown

        rendered = markdown.markdown(
            "Create an experimental branch:\n\n```sh\ngit switch -c work\n```\n",
            extensions=self.tool.MARKDOWN_EXTENSIONS,
            output_format="html5",
        )
        self.assertIn('<pre><code class="language-sh">git switch -c work', rendered)
        self.tool.reject_unrendered_code_fences("CONTRIBUTING.md", rendered)

    def test_unrendered_fence_is_refused_with_its_language_named(self) -> None:
        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.reject_unrendered_code_fences(
                "CONTRIBUTING.md", "<p><code>sh\ngit switch -c work</code></p>"
            )
        message = str(failure.exception)
        self.assertIn("tagged 'sh'", message)
        self.assertIn("fenced_code", message)

    def test_untagged_unrendered_fence_is_refused(self) -> None:
        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.reject_unrendered_code_fences(
                "docs/bibles.md", "<li><code>Psalm 100:1-2\nPsalm 102:1</code></li>"
            )
        self.assertIn("fenced code block rendered", str(failure.exception))

    def test_a_wrapped_inline_code_span_is_not_a_fence(self) -> None:
        # Two live pages carry a code span whose source wraps mid-prose. Neither
        # is a fence, and a check that refused them would be unusable.
        self.tool.reject_unrendered_code_fences(
            "docs/bibles.md",
            '<p>records <code>rights_jurisdiction = "United\nStates"</code> beside it</p>',
        )

    def test_no_site_page_renders_a_fence_as_running_prose(self) -> None:
        # Nothing in the ordinary editing workflow renders these pages, which is
        # how a paragraph reading "yaml" followed by four run-together lines
        # reached readers unnoticed. This renders every one of them.
        import markdown

        tool = load_tool()
        with tool.held_repository_inputs():
            included = tool.included_publications(tool.publication_map(tool.load_manifest()), False)
            # A web reader's Markdown is its verified product, not a file.
            texts = {source: tool.source_markdown(source) for source in sorted(
                {**tool.PAGE_MAP, **tool.included_document_pages(set(included))})}
        for source_relative, text in texts.items():
            with self.subTest(source=source_relative):
                tool.reject_unrendered_code_fences(
                    source_relative,
                    markdown.markdown(
                        tool.page_body_markdown(source_relative, text),
                        extensions=tool.MARKDOWN_EXTENSIONS,
                        output_format="html5",
                    ),
                )

    def make_manifest(self) -> dict:
        stale_hash = "0" * 64
        return {
            "schema_version": 2,
            "release_id": "public-alpha",
            "provider": "gpt",
            "authorizations": {
                "test-authorization": {
                    "basis": "user-attested",
                    "authority_role": "test release authority",
                    "authority_scope": sorted(self.tool.REQUIRED_AUTHORITY_SCOPE),
                    "rights_record": "release/rights/approval.md",
                    "rights_record_sha256": stale_hash,
                    "approved_on": "2020-01-01",
                    "duration": "perpetual",
                    "effective_at": "2020-01-01T00:00:00+00:00",
                    "expires_at": None,
                    "timezone": "UTC",
                    "conditions": ["no-project-initiated-promotion"],
                }
            },
            "publications": [
                {
                    "id": "work",
                    "status": "release",
                    "catalog": "library/test.md",
                    "gates": [],
                    "approval": {
                        "authorization": "test-authorization",
                        "pdf_sha256": stale_hash,
                    },
                }
            ],
        }

    def write_manifest(self) -> None:
        self.write(
            "release/public-alpha.json",
            (json.dumps(self.manifest, indent=2) + "\n").encode(),
        )

    def prepare_scoped_proper(self) -> set[tuple[str, str]]:
        from tools.tests.test_proper_components_v2 import fixture, save

        data, path, _ = fixture(self.root)
        save(data, path)
        rows = (self.root / "library/test.md").read_text()
        for leaf in ("proper", "proper-synthesis", "proper-homily"):
            self.write(f"pdf/gpt/{leaf}.pdf", b"%PDF-1.7\nselected artifact\n")
            self.manifest["publications"].append({
                "id": leaf, "status": "release", "catalog": "library/test.md", "gates": [],
                "approval": {"authorization": "test-authorization", "pdf_sha256": "0" * 64},
            })
            rows += f"\n[{leaf}](../pdf/gpt/{leaf}.pdf)\n"
        self.write("library/test.md", rows.encode())
        self.authorize_current_inputs()
        (self.root / "pdf/gpt/work.pdf").unlink()
        self.write_manifest()
        return self.tool.selected_proper_scope("gpt", "proper")

    def test_selected_proper_requires_three_outputs_without_unrelated_pdf(self) -> None:
        scope = self.prepare_scoped_proper()
        self.assertEqual(scope, {("gpt", leaf) for leaf in ("proper", "proper-synthesis", "proper-homily")})
        publications = self.tool.validate_manifest(self.manifest, installed_scope=scope)
        self.assertEqual(len(publications), 4)
        self.assertEqual(len(self.tool.validate_manifest(self.manifest)), 4)

    def test_source_first_proper_owns_reader_and_print_options_without_pdfs(self) -> None:
        scope = self.prepare_scoped_proper()
        catalog = self.root / "library/test.md"
        text = catalog.read_text()
        for leaf in ("proper", "proper-synthesis", "proper-homily"):
            text = text.replace(f"../pdf/gpt/{leaf}.pdf", f"../web/gpt/{leaf}.html?view=print#edition")
        catalog.write_text(text)
        shutil.rmtree(self.root / "pdf")
        self.authorize_current_inputs()
        publications = self.tool.validate_manifest(self.manifest, installed_scope=scope)
        self.assertTrue(scope <= publications.keys())
        filtered = self.tool.filter_catalog("library/test.md", text, scope)
        for _provider, leaf in scope:
            self.assertIn(f"../web/gpt/{leaf}.html?view=print#edition", filtered)

    def test_source_first_catalogue_rejects_duplicate_html_ownership(self) -> None:
        self.write("library/test.md", b"# Shelf\n\n[Read](../web/gpt/work.html)\n[Again](../print/gpt/work.html)\n")
        self.authorize_current_inputs()
        with self.assertRaisesRegex(self.tool.ReleaseError, "expected one catalog link, found 2"):
            self.tool.validate_manifest(self.manifest)

    def prepare_related_source_catalogue(self):
        scope = self.prepare_scoped_proper()
        catalog = self.root / "library/test.md"
        text = catalog.read_text()
        references = []
        for leaf in ("proper", "proper-synthesis", "proper-homily"):
            text = text.replace(f"../pdf/gpt/{leaf}.pdf", f"../web/gpt/{leaf}.html")
            references.append(
                f"[Related {leaf}](../web/gpt/{leaf}.html) "
                f"<!-- triptych-publication-reference: {leaf} -->"
            )
        text += "\n| Related setting | " + " · ".join(references) + " |\n"
        catalog.write_text(text)
        shutil.rmtree(self.root / "pdf")
        self.authorize_current_inputs()
        return scope, text

    def test_related_source_outputs_retain_one_canonical_owner(self) -> None:
        scope, text = self.prepare_related_source_catalogue()
        publications = self.tool.validate_manifest(self.manifest, installed_scope=scope)
        occurrences, _, _, _, _ = self.tool.catalog_occurrences("gpt", ["gpt"], publications)
        for key in scope:
            self.assertEqual(occurrences[key], ["library/test.md"])
            self.assertEqual(text.count(f"../web/gpt/{key[1]}.html"), 2)
        self.assertNotIn(("gpt", "related-setting"), publications)

    def test_related_source_link_cannot_replace_its_owner(self) -> None:
        scope, text = self.prepare_related_source_catalogue()
        self.write("library/test.md", text.replace("[proper](../web/gpt/proper.html)", "").encode())
        self.authorize_current_inputs()
        with self.assertRaisesRegex(self.tool.ReleaseError, "expected one catalog link, found 0"):
            self.tool.validate_manifest(self.manifest, installed_scope=scope)

    def test_related_source_reference_requires_registry(self) -> None:
        self.prepare_related_source_catalogue()
        with self.assertRaisesRegex(self.tool.ReleaseError, "undeclared output"):
            self.tool.catalog_occurrences("gpt", ["gpt"])

    def test_related_source_reference_rejects_invalid_declarations(self) -> None:
        scope, text = self.prepare_related_source_catalogue()
        marker = "<!-- triptych-publication-reference: proper -->"
        cases = (
            (text.replace(marker, "<!-- triptych-publication-reference: missing -->"), "undeclared output"),
            (text.replace(marker, "<!-- triptych-publication-reference: other:proper -->"), "undeclared provider"),
            (text.replace(marker, "<!-- triptych-publication-reference: INVALID -->"), "malformed"),
            (text.replace(marker, marker + " " + marker), "duplicate publication reference"),
            (text.replace("[Related proper](../web/gpt/proper.html)", "Related proper"), "visible HTML link on the same row"),
            (text.replace(marker, marker + " <!-- triptych-publication-id: proper -->"), "conflicts with ownership"),
            (text.replace(marker, marker + " [Own](../pdf/gpt/proper.pdf)"), "conflicts with ownership"),
        )
        for changed, message in cases:
            with self.subTest(message=message):
                self.write("library/test.md", changed.encode())
                self.authorize_current_inputs()
                with self.assertRaisesRegex(self.tool.ReleaseError, message):
                    self.tool.validate_manifest(self.manifest, installed_scope=scope)

    def test_related_source_reference_cannot_move_to_another_catalogue(self) -> None:
        scope, _ = self.prepare_related_source_catalogue()
        self.write("library/other.md", b"# Other\n\n[Related](../web/gpt/proper.html) <!-- triptych-publication-reference: proper -->\n")
        self.authorize_current_inputs()
        with self.assertRaisesRegex(self.tool.ReleaseError, "must stay in its owning catalog"):
            self.tool.validate_manifest(self.manifest, installed_scope=scope)

    def test_related_source_reference_rejects_rendered_nonlinks(self) -> None:
        scope, text = self.prepare_related_source_catalogue()
        related = "[Related proper](../web/gpt/proper.html)"
        related_row = next(line for line in text.splitlines() if line.startswith("| Related setting"))
        cases = (
            text.replace(related, "\\" + related),
            text.replace(related, "`" + related + "`"),
            text.replace(related_row, "```markdown\n" + related_row + "\n```"),
            text.replace(related_row, "<pre>\n" + related_row + "\n</pre>"),
            text.replace(related, "[Related proper](../web/gpt/proper.html invalid-title)"),
        )
        for index, changed in enumerate(cases):
            with self.subTest(case=index):
                self.write("library/test.md", changed.encode())
                self.authorize_current_inputs()
                with self.assertRaisesRegex(self.tool.ReleaseError, "visible HTML link on the same row"):
                    self.tool.validate_manifest(self.manifest, installed_scope=scope)

    def test_related_sources_filter_held_links_and_strip_metadata(self) -> None:
        scope, text = self.prepare_related_source_catalogue()
        included = scope - {("gpt", "proper-synthesis")}
        filtered = self.tool.filter_catalog("library/test.md", text, included)
        self.assertIn("[Related proper](../web/gpt/proper.html)", filtered)
        self.assertIn("[Related proper-homily](../web/gpt/proper-homily.html)", filtered)
        self.assertNotIn("proper-synthesis.html", filtered)
        self.assertNotIn("triptych-publication-reference", filtered)
        self.assertNotIn("triptych-publication-reference", self.tool.filter_catalog("library/test.md", text, set()))

    def test_related_source_can_share_row_with_a_different_owner(self) -> None:
        scope, _ = self.prepare_related_source_catalogue()
        text = "# Shelf\n\n[Work](../pdf/gpt/work.pdf) <!-- triptych-publication-id: work --> "
        text += "[Related](../web/gpt/proper.html) <!-- triptych-publication-reference: proper -->\n"
        text += "\n".join(f"[{leaf}](../web/gpt/{leaf}.html)" for _, leaf in sorted(scope)) + "\n"
        self.write("library/test.md", text.encode())
        self.authorize_current_inputs()
        self.assertTrue(scope <= self.tool.validate_manifest(self.manifest, installed_scope=scope).keys())

    def test_source_first_catalogue_rejects_undeclared_html_provider(self) -> None:
        self.write("library/test.md", b"# Shelf\n\n[Read](../web/gpt/work.html)\n[Other](../print/other/work.html)\n")
        self.authorize_current_inputs()
        with self.assertRaisesRegex(self.tool.ReleaseError, "undeclared provider edition"):
            self.tool.validate_manifest(self.manifest)

    def test_source_first_catalogue_ignores_comments_and_external_reader_urls(self) -> None:
        self.write("library/test.md", b"# Shelf\n\n[Read](../web/gpt/work.html)\n"
            b"<!-- [Hidden](../print/gpt/work.html) -->\n"
            b"[External](https://example.test/web/gpt/work.html)\n")
        self.authorize_current_inputs()
        self.assertIn(("gpt", "work"), self.tool.validate_manifest(self.manifest))

    def test_source_first_catalogue_filters_held_provider_and_empty_rows(self) -> None:
        text = ("# Shelf\n\n| Work | ChatGPT | Claude |\n| --- | --- | --- |\n"
                "| Work | [Read](../web/gpt/work.html) | [Print options](../print/claude/work.html) |\n")
        filtered = self.tool.filter_catalog("library/test.md", text, {("gpt", "work")})
        self.assertIn("../web/gpt/work.html", filtered)
        self.assertNotIn("../print/claude/work.html", filtered)
        self.assertIn("| — |", filtered)
        empty = self.tool.filter_catalog("library/test.md", text, set())
        self.assertNotIn("../web/", empty)
        self.assertNotIn("../print/", empty)
        self.assertIn("No publications from this section", empty)

    def test_source_first_print_link_remains_actionable_after_rewriting(self) -> None:
        # A catalogue names the page it opens; a format label such as
        # `Print options` becomes `Print edition` (guidance/repository.md,
        # "Catalog links name documents, not formats", 2026-11-16).
        link = "[Print options](../print/gpt/work.html?view=print#edition)\n"
        rewritten = self.tool.rewrite_links("library/test.md", "library/test.html", link, {("gpt", "work")})
        self.assertEqual(rewritten, "[Print edition](../print/gpt/work.html?view=print#edition)\n")

    def test_source_first_mixed_pdf_html_row_accepts_both_provider_markers(self) -> None:
        self.add_claude_publication("work", "release")
        self.write("library/test.md", b"# Shelf\n\n"
            b"[Work](../pdf/gpt/work.pdf) [Read](../web/claude/work.html) "
            b"<!-- triptych-publication-id: work --> "
            b"<!-- triptych-publication-id: claude:work -->\n")
        self.authorize_current_inputs()
        self.assertIn(("claude", "work"), self.tool.validate_manifest(self.manifest))

    def test_source_first_encoded_held_link_degrades_but_external_link_remains(self) -> None:
        source = ("# Shelf\n\n[Read](../web/gpt/work.html) · "
                  "[Held](../%70rint/%63laude/work.html) · "
                  "[External](https://example.test/print/claude/work.html)\n")
        filtered = self.tool.filter_catalog("library/test.md", source, {("gpt", "work")})
        self.assertNotIn("%63laude", filtered)
        self.assertNotIn("[Held]", filtered)
        self.assertIn("· — ·", filtered)
        self.assertIn("[External](https://example.test/print/claude/work.html)", filtered)

    def test_selected_proper_rejects_each_missing_target_pdf(self) -> None:
        scope = self.prepare_scoped_proper()
        for provider, leaf in sorted(scope):
            path = self.root / "pdf" / provider / f"{leaf}.pdf"
            contents = path.read_bytes()
            path.unlink()
            with self.subTest(leaf=leaf):
                self.assertIn((provider, leaf), self.tool.validate_manifest(self.manifest, installed_scope=scope))
            path.write_bytes(contents)

    def test_selected_proper_still_checks_global_source_inventory(self) -> None:
        scope = self.prepare_scoped_proper()
        self.write("src/gpt/unregistered/main.tex", b"Unregistered source.\n")
        with self.assertRaisesRegex(self.tool.ReleaseError, "manifest/source mismatch"):
            self.tool.validate_manifest(self.manifest, installed_scope=scope)

    def test_selected_proper_still_checks_unrelated_release_record(self) -> None:
        scope = self.prepare_scoped_proper()
        self.manifest["publications"][0]["approval"]["authorization"] = "nonexistent"
        with self.assertRaisesRegex(self.tool.ReleaseError, "work: alpha binding references unknown authorization"):
            self.tool.validate_manifest(self.manifest, installed_scope=scope)

    def test_selected_proper_still_checks_authorization_record_hash(self) -> None:
        scope = self.prepare_scoped_proper()
        self.write("release/rights/approval.md", b"changed authorization record\n")
        with self.assertRaisesRegex(self.tool.ReleaseError, "SHA-256"):
            self.tool.validate_manifest(self.manifest, installed_scope=scope)

    def test_selected_proper_rejects_hold_even_with_an_installed_pdf(self) -> None:
        scope = self.prepare_scoped_proper()
        selected = next(p for p in self.manifest["publications"] if p["id"] == "proper-homily")
        selected.update(status="hold", approval=None)
        with self.assertRaisesRegex(self.tool.ReleaseError, "selected output is held"):
            self.tool.validate_manifest(self.manifest, installed_scope=scope)

    def test_selected_proper_cli_reports_its_exact_scope(self) -> None:
        self.prepare_scoped_proper()
        result, stdout, stderr = self.run_main("check", "--provider", "gpt", "--document", "proper")
        self.assertEqual((result, stderr), (0, ""))
        self.assertIn("scoped policy valid: gpt:proper", stdout)
        self.assertIn("proper-homily", stdout)
        self.assertIn("not a deployment verification", stdout)

    def test_selected_proper_cli_cannot_scope_build_prepare_or_verify(self) -> None:
        self.prepare_scoped_proper()
        for command in ("build", "prepare", "verify"):
            with self.subTest(command=command):
                result, stdout, stderr = self.run_main(command, "--provider", "gpt", "--document", "proper")
                self.assertEqual(result, 1)
                self.assertEqual(stdout, "")
                self.assertIn("only with check", stderr)

    def test_selected_proper_rejects_derived_identity_and_empty_scope(self) -> None:
        self.prepare_scoped_proper()
        with self.assertRaisesRegex(self.tool.ReleaseError, "invalid selected proper scope"):
            self.tool.selected_proper_scope("gpt", "proper-homily")
        with self.assertRaisesRegex(self.tool.ReleaseError, "scope must not be empty"):
            self.tool.validate_manifest(self.manifest, installed_scope=set())

    def add_unapproved_publication(
        self,
        publication_id: str,
        status: str,
        *,
        catalog: str = "library/test.md",
        install_pdf: bool = False,
        link_catalog: str | None = None,
    ) -> None:
        if status not in {"hold", "review"}:
            raise ValueError(f"unsupported unapproved status: {status}")
        self.write(f"src/gpt/{publication_id}/main.tex", b"source\n")
        if install_pdf:
            self.write(f"pdf/gpt/{publication_id}.pdf", b"publication pdf bytes\n")
        if link_catalog is not None:
            catalog_path = self.root / link_catalog
            existing = catalog_path.read_bytes() if catalog_path.is_file() else b""
            self.write(
                link_catalog,
                existing
                + f"\n[{publication_id}](../pdf/gpt/{publication_id}.pdf)\n".encode(),
            )
        if not install_pdf:
            catalog_path = self.root / catalog
            if catalog_path.is_file():
                existing = catalog_path.read_bytes()
                self.write(
                    catalog,
                    existing
                    + (
                        f"\n{publication_id} private row "
                        f"<!-- triptych-publication-id: {publication_id} -->\n"
                    ).encode(),
                )
        self.manifest["publications"].append(
            {
                "id": publication_id,
                "status": status,
                "catalog": catalog,
                "gates": [],
                "approval": None,
            }
        )

    def publication_provider_and_leaf(self, publication_id: str) -> tuple[str, str]:
        if ":" in publication_id:
            provider, leaf = publication_id.split(":", 1)
            return provider, leaf
        return self.manifest["provider"], publication_id

    def add_claude_publication(
        self,
        leaf: str,
        status: str,
        *,
        install_pdf: bool = True,
        link_catalog: str | None = None,
        link_line: str | None = None,
    ) -> None:
        self.manifest["providers"] = ["gpt", "claude"]
        self.write(f"src/claude/{leaf}/main.tex", b"claude source\n")
        if install_pdf:
            self.write(f"pdf/claude/{leaf}.pdf", b"claude pdf bytes\n")
        if link_catalog is not None:
            catalog_path = self.root / link_catalog
            existing = catalog_path.read_bytes() if catalog_path.is_file() else b""
            addition = link_line or f"[{leaf} claude](../pdf/claude/{leaf}.pdf)"
            self.write(link_catalog, existing + f"\n{addition}\n".encode())
        if status == "release":
            gates: list[str] = []
            approval = {
                "authorization": "test-authorization",
                "pdf_sha256": "0" * 64,
            }
        else:
            gates = []
            approval = None
            if link_catalog is None:
                catalog_path = self.root / "library/test.md"
                self.write("library/test.md", catalog_path.read_bytes() + f"\n<!-- triptych-publication-id: claude:{leaf} -->\n".encode())
        self.manifest["publications"].append(
            {
                "id": f"claude:{leaf}",
                "status": status,
                "catalog": "library/test.md",
                "gates": gates,
                "approval": approval,
            }
        )


    def authorize_current_inputs(self) -> None:
        """Make the synthetic authorization exactly match the fixture files."""
        self.ensure_source_manifests()
        authorization = self.manifest["authorizations"]["test-authorization"]
        authorization.pop("site_sources", None)
        publication_rows = []
        for publication in self.manifest["publications"]:
            if publication["status"] not in {"release", "review"}:
                continue
            provider, leaf = self.publication_provider_and_leaf(publication["id"])
            pdf_path = self.root / "pdf" / provider / f"{leaf}.pdf"
            if not pdf_path.is_file():
                if publication["status"] == "review":
                    publication["review_distribution"] = {"authorization": "test-authorization"}
                continue
            pdf_hash = digest(pdf_path.read_bytes())
            if publication["status"] == "release":
                publication["approval"]["pdf_sha256"] = pdf_hash
            else:
                publication["review_distribution"] = {
                    "authorization": "test-authorization",
                    "pdf_sha256": pdf_hash,
                }
            publication_rows.append((publication["id"], pdf_hash))
        record_lines = ["# Approval", "", "## Exact approved snapshots", ""]
        record_lines.extend(
            f"| `{publication_id}` | `{pdf_hash}` |"
            for publication_id, pdf_hash in sorted(publication_rows)
        )
        record_lines.extend(
            ["", "## Exact approved reader-facing site sources", "", "Verified directly from canonical repository sources."]
        )
        record = ("\n".join(record_lines) + "\n").encode()
        self.write("release/rights/approval.md", record)
        authorization["rights_record_sha256"] = digest(record)
        self.write_manifest()

    def tracked_bytes(self) -> dict[str, bytes]:
        return {
            path.relative_to(self.root).as_posix(): path.read_bytes()
            for path in self.root.rglob("*")
            if path.is_file()
        }

    def run_main(self, *arguments: str) -> tuple[int, str, str]:
        stdout = io.StringIO()
        stderr = io.StringIO()
        with mock.patch.object(sys, "argv", [str(TOOL_PATH), *arguments]):
            with redirect_stdout(stdout), redirect_stderr(stderr):
                result = self.tool.main()
        return result, stdout.getvalue(), stderr.getvalue()

    def test_prepare_emits_deterministic_read_only_inventory_despite_stale_bindings(
        self,
    ) -> None:
        with self.assertRaises(self.tool.ReleaseError):
            self.tool.validate_manifest(self.manifest)

        before = self.tracked_bytes()
        first_result, first_stdout, first_stderr = self.run_main("prepare")
        second_result, second_stdout, second_stderr = self.run_main("prepare")

        self.assertEqual(first_result, 0)
        self.assertEqual(second_result, 0)
        self.assertEqual(first_stderr, "")
        self.assertEqual(second_stderr, "")
        self.assertEqual(first_stdout, second_stdout)
        self.assertEqual(before, self.tracked_bytes())

        inventory = json.loads(first_stdout)
        self.assertFalse(inventory["approval_conferred"])
        self.assertIn("NOT AN APPROVAL OR AUTHORIZATION", inventory["notice"])
        self.assertIn("do not attest rights", inventory["notice"])
        self.assertEqual([entry["id"] for entry in inventory["publications"]], ["work"])
        self.assertEqual(inventory["publications"][0]["source"], "src/gpt/work/main.tex")
        self.assertEqual(inventory["publications"][0]["manifest"], "src/gpt/work/publication.toml")
        self.assertEqual(
            [entry["path"] for entry in inventory["site_sources"]],
            sorted(self.tool.site_source_paths(self.manifest)),
        )
        self.assertNotEqual(
            inventory["publications"][0]["content"]["sha256"],
            self.manifest["publications"][0]["approval"]["pdf_sha256"],
        )

    def test_prepare_fails_closed_on_nonexhaustive_scope(self) -> None:
        self.write("src/gpt/unregistered/main.tex", b"unregistered\n")

        result, stdout, stderr = self.run_main("prepare")

        self.assertEqual(result, 1)
        self.assertEqual(stdout, "")
        self.assertIn("manifest/source mismatch", stderr)
        self.assertIn("unregistered", stderr)

    def test_source_only_hold_is_valid_and_omitted_from_candidate_pdfs(self) -> None:
        self.add_unapproved_publication("held-work", "hold")
        self.authorize_current_inputs()

        publications = self.tool.validate_manifest(self.manifest)
        inventory = self.tool.prepare_candidate_inventory(self.manifest)

        self.assertEqual(publications[("gpt", "held-work")]["status"], "hold")
        self.assertEqual([entry["id"] for entry in inventory["publications"]], ["work"])

    def test_source_only_hold_catalog_entry_is_filtered_from_every_build(self) -> None:
        self.add_unapproved_publication("held-work", "hold")
        catalog = (self.root / "library/test.md").read_text(encoding="utf-8")

        public_catalog = self.tool.filter_catalog(
            "library/test.md", catalog, {("gpt", "work")}
        )
        empty_catalog = self.tool.filter_catalog("library/test.md", catalog, set())

        self.assertIn("../pdf/gpt/work.pdf", public_catalog)
        self.assertNotIn("held-work", public_catalog)
        self.assertNotIn("held-work", empty_catalog)
        self.assertIn("No publications from this section are included", empty_catalog)

        with mock.patch.object(
            self.tool,
            "render_page",
            side_effect=lambda source, markdown, output, preview, authorization: markdown,
        ):
            public_page = self.tool.render_source_page(
                "library/test.md",
                "library/test.html",
                {("gpt", "work")},
                False,
                {},
            )
            preview_page = self.tool.render_source_page(
                "library/test.md",
                "library/test.html",
                {("gpt", "work")},
                True,
                {},
            )
        for page in (public_page, preview_page):
            self.assertIn("Work", page)
            self.assertNotIn("held-work", page)
            self.assertNotIn("triptych-publication-id", page)

    def test_source_only_hold_requires_catalog_identity(self) -> None:
        self.add_unapproved_publication("held-work", "hold")
        catalog_path = self.root / "library/test.md"
        catalog_path.write_text(
            catalog_path.read_text(encoding="utf-8").replace(
                "\nheld-work private row "
                "<!-- triptych-publication-id: held-work -->\n",
                "\n",
            ),
            encoding="utf-8",
        )
        self.authorize_current_inputs()

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)

        self.assertIn(
            "held-work: source-only hold entries require exactly one "
            "marked catalog identity, found 0",
            str(failure.exception),
        )

    def test_source_only_hold_rejects_duplicate_catalog_identity(self) -> None:
        self.add_unapproved_publication("held-work", "hold")
        catalog_path = self.root / "library/test.md"
        with catalog_path.open("a", encoding="utf-8") as stream:
            stream.write(
                "held-work duplicate private row "
                "<!-- triptych-publication-id: held-work -->\n"
            )
        self.authorize_current_inputs()

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)

        self.assertIn(
            "held-work: expected at most one marked catalog identity, found 2",
            str(failure.exception),
        )

    def test_source_only_hold_rejects_wrong_catalog_identity(self) -> None:
        self.write("library/other.md", b"# Other shelf\n")
        self.add_unapproved_publication(
            "held-work", "hold", catalog="library/other.md"
        )
        other = self.root / "library/other.md"
        marker = (
            "held-work private row "
            "<!-- triptych-publication-id: held-work -->\n"
        )
        other.write_text(
            other.read_text(encoding="utf-8").replace("\n" + marker, "\n"),
            encoding="utf-8",
        )
        with (self.root / "library/test.md").open("a", encoding="utf-8") as stream:
            stream.write("\n" + marker)
        self.authorize_current_inputs()

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)

        self.assertIn(
            "held-work: manifest catalog 'library/other.md' does not match "
            "marked identity 'library/test.md'",
            str(failure.exception),
        )

    def test_catalog_rejects_unmanifested_marked_identity(self) -> None:
        with (self.root / "library/test.md").open("a", encoding="utf-8") as stream:
            stream.write(
                "\nghost private row "
                "<!-- triptych-publication-id: ghost-work -->\n"
            )
        self.authorize_current_inputs()

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)

        self.assertIn(
            "marked catalog identities absent from manifest: ['ghost-work']",
            str(failure.exception),
        )

    def test_render_removes_private_supporting_records_column(self) -> None:
        self.write(
            "library/test.md",
            (
                "# Test shelf\n\n"
                "| Publication | Supporting records |\n"
                "| --- | --- |\n"
                "| [Work](../pdf/gpt/work.pdf) | "
                "[Source map](../src/gpt/work/research/module-map.md) |\n"
            ).encode(),
        )
        with mock.patch.object(
            self.tool,
            "render_page",
            side_effect=lambda source, markdown, output, preview, authorization: markdown,
        ):
            rendered = self.tool.render_source_page(
                "library/test.md",
                "library/test.html",
                {("gpt", "work")},
                False,
                {},
            )

        self.assertIn("Publication", rendered)
        self.assertIn("Work", rendered)
        self.assertNotIn("Supporting records", rendered)
        self.assertNotIn("Source map", rendered)

    def test_curriculum_landing_and_child_catalog_links_are_rewritten(self) -> None:
        with mock.patch.object(
            self.tool,
            "render_page",
            side_effect=lambda source, markdown, output, preview, authorization: markdown,
        ):
            landing = self.tool.render_source_page(
                "library/curriculums.md",
                "library/curriculums.html",
                {("gpt", "work")},
                False,
                {},
            )
            child = self.tool.render_source_page(
                "library/ecclesiastical-latin.md",
                "library/ecclesiastical-latin.html",
                {("gpt", "work")},
                False,
                {},
            )

        self.assertIn("[Ecclesiastical Latin](ecclesiastical-latin.html)", landing)
        self.assertIn("[Return to Curriculums](curriculums.html)", child)

    def test_empty_child_catalog_preserves_its_parent_backlink(self) -> None:
        self.write(
            "library/ecclesiastical-latin.md",
            (
                "# Ecclesiastical Latin\n\n"
                "[Return to Curriculums](curriculums.md)\n\n"
                "[Held](../pdf/gpt/held.pdf)\n"
            ).encode(),
        )
        with mock.patch.object(
            self.tool,
            "render_page",
            side_effect=lambda source, markdown, output, preview, authorization: markdown,
        ):
            child = self.tool.render_source_page(
                "library/ecclesiastical-latin.md",
                "library/ecclesiastical-latin.html",
                set(),
                False,
                {},
            )
        self.assertIn("[Return to Curriculums](curriculums.html)", child)
        self.assertNotIn("Return to the Library", child)

    def test_repository_page_map_includes_curriculum_child_catalog(self) -> None:
        repository_tool = load_tool()

        self.assertEqual(
            repository_tool.PAGE_MAP.get("library/ecclesiastical-latin.md"),
            "library/ecclesiastical-latin.html",
        )

    def test_unmanifested_installed_pdf_is_never_a_publication_input(self) -> None:
        self.authorize_current_inputs()
        self.write("pdf/gpt/unmanifested.pdf", b"unmanifested pdf bytes\n")

        publications = self.tool.validate_manifest(self.manifest)
        output = self.tool.build_site(self.manifest, publications, preview=False)
        self.assertFalse(list(output.rglob("*.pdf")))

    def test_release_entry_requires_no_installed_pdf(self) -> None:
        self.authorize_current_inputs()
        (self.root / "pdf/gpt/work.pdf").unlink()

        self.assertIn(("gpt", "work"), self.tool.validate_manifest(self.manifest))

    def test_review_entry_requires_no_installed_pdf(self) -> None:
        self.add_unapproved_publication("review-work", "review", link_catalog="library/test.md")
        self.authorize_current_inputs()

        self.assertIn(("gpt", "review-work"), self.tool.validate_manifest(self.manifest))

    def test_held_legacy_catalog_ownership_is_filtered_from_the_public_site(self) -> None:
        self.add_unapproved_publication(
            "held-work",
            "hold",
            link_catalog="library/test.md",
        )
        self.authorize_current_inputs()

        publications = self.tool.validate_manifest(self.manifest)
        included = self.tool.included_publications(publications, False)
        self.assertNotIn(("gpt", "held-work"), included)
        catalog = self.tool.render_source_page("library/test.md", "library/test.html", set(included), False, {})
        self.assertNotIn("held-work", catalog)

    def test_source_only_hold_requires_existing_catalog(self) -> None:
        self.add_unapproved_publication(
            "held-work",
            "hold",
            catalog="library/missing.md",
        )
        self.authorize_current_inputs()

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)

        self.assertIn(
            "held-work: missing catalog library/missing.md",
            str(failure.exception),
        )

    def test_installed_pdf_requires_catalog_link(self) -> None:
        self.add_unapproved_publication("held-work", "hold", install_pdf=True)
        self.authorize_current_inputs()

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)

        self.assertIn(
            "held-work: source-only hold entries require exactly one marked catalog identity, found 0",
            str(failure.exception),
        )

    def test_installed_pdf_may_be_owned_by_stable_catalog_marker(self) -> None:
        self.add_unapproved_publication("held-work", "hold", install_pdf=True)
        catalog = self.root / "library/test.md"
        catalog.write_bytes(
            catalog.read_bytes()
            + b"\n<!-- triptych-publication-id: held-work -->\n"
            + b"\n| Other work |\n| --- |\n| Planned |\n"
        )
        self.authorize_current_inputs()

        publications = self.tool.validate_manifest(self.manifest)

        self.assertIn(("gpt", "held-work"), publications)

    def test_installed_pdf_link_must_match_manifest_catalog(self) -> None:
        self.write("library/other.md", b"# Other shelf\n")
        self.add_unapproved_publication(
            "held-work",
            "hold",
            catalog="library/other.md",
            install_pdf=True,
            link_catalog="library/test.md",
        )
        self.authorize_current_inputs()

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)

        self.assertIn(
            "held-work: manifest catalog 'library/other.md' does not match "
            "'library/test.md'",
            str(failure.exception),
        )

    def test_installed_pdf_rejects_multiple_catalog_links(self) -> None:
        catalog = self.root / "library/test.md"
        catalog.write_bytes(
            catalog.read_bytes() + b"\n[Work again](../pdf/gpt/work.pdf)\n"
        )
        self.authorize_current_inputs()

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)

        self.assertIn(
            "work: expected one catalog link, found 2",
            str(failure.exception),
        )

    def test_candidate_inventory_discovers_inputs_without_tracked_hash_binding(
        self,
    ) -> None:
        self.authorize_current_inputs()
        self.write_manifest()

        self.tool.validate_manifest(self.manifest)

        result, stdout, stderr = self.run_main("prepare")
        self.assertEqual(result, 0)
        self.assertEqual(stderr, "")
        inventory = json.loads(stdout)
        candidate_paths = {entry["path"] for entry in inventory["site_sources"]}
        self.assertTrue(
            {
                "tools/public-alpha",
                "scripts/_markdown_render.py",
                "requirements-public-alpha.txt",
                "LICENSES/MIT.txt",
            }.issubset(candidate_paths)
        )
        self.assertFalse(inventory["approval_conferred"])

    def test_changed_artifact_inputs_do_not_require_shared_rebinding(self) -> None:
        for source_path in (
            "tools/public-alpha",
            "scripts/_markdown_render.py",
            "requirements-public-alpha.txt",
            "LICENSES/MIT.txt",
        ):
            with self.subTest(source_path=source_path):
                original = (self.root / source_path).read_bytes()
                self.authorize_current_inputs()
                self.write(source_path, original + b"changed\n")
                self.tool.validate_manifest(self.manifest)
                self.write(source_path, original)

    def test_shared_renderer_is_an_exact_artifact_input(self) -> None:
        helper = "scripts/_markdown_render.py"
        self.assertIn(helper, load_tool().FIXED_ARTIFACT_INPUT_PATHS)
        self.authorize_current_inputs()
        self.assertIn(helper, self.tool.site_source_paths(self.manifest))

    def test_shared_renderer_uses_callers_lock_and_preserves_site_markup(self) -> None:
        article = (
            "# Article\n\n## Próper collect\n\n## Repeated\n\n## Repeated\n\n"
            "Text.[^1]\n\n| Name | Value |\n| --- | --- |\n| One | Two |\n\n"
            "```text\nline one\nline two\n```\n\n[^1]: Endnote.\n"
        )
        from _web_reader_markup import expand
        page = self.tool.render_page("web/gpt/work.md", article, "web/gpt/work.html", True, {})
        content = expand(
            self.tool.add_table_header_scopes(self.tool.render_markdown(article, self.root)),
            "web/gpt/work.html",
        )
        self.assertIn(content, page)
        for fragment in ('id="proper-collect"', 'id="repeated_1"', 'class="footnote"',
                         '<table aria-label="Name, Value">', '<th scope="col">Name</th>',
                         '<pre><code class="language-text">'):
            self.assertIn(fragment, page)
        self.write("requirements-public-alpha.txt", b"Markdown>=3\n")
        with self.assertRaisesRegex(self.tool.ReleaseError, "exactly one exact Markdown pin"):
            self.tool.render_page("web/gpt/work.md", article, "work.html", True, {})

    def test_renderer_must_match_bound_dependency_lock(self) -> None:
        with mock.patch.object(
            sys.modules["_markdown_render"], "distribution_version", return_value="0.0-test-mismatch"
        ):
            with self.assertRaises(self.tool.ReleaseError) as failure:
                self.tool.require_locked_markdown_dependency()
        self.assertIn("does not match the bound dependency lock", str(failure.exception))

    def test_writer_reuses_only_its_exact_reader_markdown_and_expands_figures_at_the_route(self):
        figure = "0" * 64
        raw = f'# Test\n\n[ref](#test)\n\n<img src="web-figures/{figure}.svg">\n'
        keys = [("gpt", name) for name in ("exact", "changed", "linked", "held", "bad-pin")]
        records = {key: {"markdown": raw if key[1] != "linked" else "[reader](../other.md)"} for key in keys}
        declared = {"publication:gpt/" + name: {} for name in ("exact", "changed", "linked", "bad-pin")}
        authorization = self.manifest["authorizations"]["test-authorization"]

        def render(name, markdown):
            return self.tool.render_page(f"web/gpt/{name}.md", markdown, f"web/gpt/{name}.html", False, authorization)

        expected = render("exact", raw)
        changed = render("changed", raw + "Different.\n")
        linked = render("linked", "[reader](reader.html)")
        with (self.tool.held_repository_inputs(), mock.patch("_native_print.admitted_documents", return_value=declared),
              mock.patch.object(self.tool, "web_edition_products", return_value=dict.fromkeys(keys)),
              mock.patch.object(self.tool, "web_edition_record", side_effect=lambda *k: records[k]) as load,
              mock.patch.object(self.tool, "render_markdown", wraps=self.tool.render_markdown) as convert):
            self.tool.prefetch_reader_markdown()
            self.tool.prefetch_reader_markdown()
            spool = self.tool._prefetched_readers()
            for (provider, name), record in records.items():
                if "publication:" + provider + "/" + name in declared:
                    self.assertEqual(self.tool.source_markdown(f"web/{provider}/{name}.md"), record["markdown"])
            self.assertEqual(load.call_count, len(declared))
            self.assertEqual(convert.call_count, 3)
            self.assertEqual(render("exact", raw), expected)
            self.assertIn(f'../../web-figures/{figure}.svg', expected)
            self.assertEqual(convert.call_count, 3)
            self.assertEqual(render("changed", raw + "Different.\n"), changed)
            self.assertEqual(render("linked", "[reader](reader.html)"), linked)
            self.assertEqual(convert.call_count, 5)
            self.write("requirements-public-alpha.txt", b"Markdown==0.0.0\n")
            with self.assertRaisesRegex(self.tool.ReleaseError, "dependency lock"):
                render("bad-pin", raw)
            spool.file.truncate(0)
            with self.assertRaisesRegex(self.tool.ReleaseError, "prefetched reader bytes"):
                self.tool.source_markdown("web/gpt/exact.md")
        self.assertTrue(spool.file.closed)
        self.assertIsNone(self.tool._prefetched_readers())

    def test_long_form_contents_marker_renders_linked_unique_anchors(self) -> None:
        headings = "\n\n".join(
            f"## Part {number}\n\n### Detail {number}\n\nText {number}."
            for number in range(1, 121)
        )
        page = self.tool.render_page(
            "web/gpt/work.md",
            f"# Work\n\n[TOC]\n\n{headings}\n",
            "web/gpt/work.html",
            False,
            self.manifest["authorizations"]["test-authorization"],
        )
        self.assertIn('<div class="toc">', page)
        self.assertEqual(page.count("<h2 id="), 120)
        self.assertEqual(page.count('<a href="#part-'), 120)
        self.assertNotIn('<a href="#work">', page)
        self.assertNotIn('<a href="#detail-', page)
        self.assertEqual(
            len(
                {
                    fragment.split('"', 1)[0]
                    for fragment in page.split('<h2 id="')[1:]
                }
            ),
            120,
        )

    def test_reader_styles_preserve_contents_labels_and_upright_cues(self) -> None:
        css = (
            REPOSITORY_ROOT / "release/public-alpha/assets/site.css"
        ).read_text(encoding="utf-8")
        self.assertRegex(css, r"\.nodecor\s*\{[^}]*font-style:\s*normal;")
        self.assertIn(".page-shell.reading .toc", css)
        self.assertIn(".page-shell.reading dt", css)
        self.assertRegex(
            css,
            r"\.page-shell\.reading dt\s*\{[^}]*font-weight:\s*700;",
        )

    def test_overflowing_reading_table_fades_the_edge_it_scrolls_toward(self) -> None:
        """Keep a sideways-scrolling reading table's cue where it is first met.

        WEB-002 (2026-10-16): a reading table wider than the column scrolled
        with no cue but a scrollbar at its foot. The cue is a mask driven by
        the table's own inline scroll timeline, which is inactive when the
        table has nothing to scroll, so a table that fits is untouched. It is
        screen-only, so print is untouched too, and it fades no more than one
        cell padding, so a table clipped only in its padding keeps its words.
        """
        css = (
            REPOSITORY_ROOT / "release/public-alpha/assets/site.css"
        ).read_text(encoding="utf-8")
        self.assertRegex(
            css,
            r"@supports \(animation-timeline: scroll\(\)\) \{\s*@media screen \{\s*"
            r"\.page-shell\.reading table \{\s*animation: reading-table-overflow linear both;\s*"
            r"animation-timeline: scroll\(self inline\);\s*\}",
        )
        keyframes = re.search(r"@keyframes reading-table-overflow \{(.*?)\n\}", css, flags=re.S)
        self.assertIsNotNone(keyframes)
        body = keyframes.group(1)
        self.assertEqual(body.count("mask-image:"), 3)
        padding = re.search(r"^th, td \{[^}]*padding: [\d.]+rem ([\d.]+rem);", css, flags=re.M)
        self.assertIsNotNone(padding)
        self.assertEqual(set(re.findall(r"#000 ([\d.]+rem)", body)), {padding.group(1)})
        self.assertNotIn("mask-image", css[css.index("@media print"):])

    def test_every_dossier_heading_has_an_id_the_narrow_dossier_rule_names(self) -> None:
        """Keep each proper dossier within reach of its phone-width layout.

        The maintainer decided on 2026-09-23 that no column of a Scriptural
        Date and Location dossier may go behind a sideways scroll at phone
        width. site.css sets the dossier's rows as two lines of two for that,
        and finds the dossier by the id of the h2 that opens its section,
        because a Markdown table cannot carry a class. A dossier heading
        rendered with any other id, or at another level, would fall back to
        the scrolling table without a word, so this refuses one.

        GPT editions open the section as a historical appendix and give the
        heading the explicit id `historical-appendix`, which their page
        references cite, so the rule names that id too. A three-column
        dossier (Passage, Occurrence and place, Date) shares the grid; its
        date spans the second line rather than sitting beside an empty cell.
        """
        css = (
            REPOSITORY_ROOT / "release/public-alpha/assets/site.css"
        ).read_text(encoding="utf-8")
        ids = {
            "sec:date-location",
            "scriptural-date-and-location",
            "appendix-scriptural-date-and-location",
            "historical-appendix",
        }
        # Every dossier rule needs both its opening heading and its next-h2
        # boundary; adding an id to just one rule leaves part of the layout out.
        selectors = re.findall(r"^[ \t]*\.page-shell\.reading :is\(h2.*?\{", css, flags=re.M)
        self.assertEqual(len(selectors), 12)
        for selector in selectors:
            with self.subTest(selector=selector):
                opening, ending = selector.split(" ~ table:not(", 1)
                self.assertEqual(set(re.findall(r'h2\[id="([^"]+)"\]', opening)), ids)
                self.assertEqual(set(re.findall(r'h2\[id="([^"]+)"\]', ending)), ids)
                self.assertIn(" ~ h2 ~ table)", ending)
        narrow = css[css.rindex("@media (max-width: 47.5rem)"):]
        self.assertRegex(narrow, r"~ h2 ~ table\) tr \{[^}]*display: grid;")
        self.assertRegex(
            narrow,
            r"~ h2 ~ table\):not\(:has\(tr > :nth-child\(4\)\)\) :is\(th, td\):nth-child\(3\) \{"
            r"[^}]*grid-column: 1 / -1;",
        )
        heading_text = r"(?:(?:Historical\s+)?Appendix:\s+)?Scriptural Date and Location"
        rendered_heading = (
            r"<(h\d)\b[^>]*?(?:\sid=\"([^\"]*)\")?[^>]*>\s*"
            + heading_text + r"\s*</\1>"
        )
        for title, expected_id in (
            ("Scriptural Date and Location {#sec:date-location}", "sec:date-location"),
            ("Scriptural Date and Location", "scriptural-date-and-location"),
            ("Appendix: Scriptural Date and Location", "appendix-scriptural-date-and-location"),
            (
                "Historical appendix: Scriptural Date and Location {#historical-appendix}",
                "historical-appendix",
            ),
        ):
            with self.subTest(title=title):
                rendered = self.tool.render_markdown(f"## {title}\n", REPOSITORY_ROOT)
                self.assertEqual(
                    re.findall(rendered_heading, rendered, flags=re.I),
                    [("h2", expected_id)],
                )
        headings = 0
        # Every web reader, converted from its TeX into the verified product.
        tool = load_tool()
        with tool.held_repository_inputs():
            editions = {
                f"web/{provider}/{output}.md": tool.web_edition_record(provider, output)["markdown"]
                for provider, output in sorted(tool.web_edition_products())
            }
        for source, text in editions.items():
            if not re.search(r"^#+\s+" + heading_text + r"\b", text, flags=re.M | re.I):
                continue
            rendered = self.tool.render_markdown(text, REPOSITORY_ROOT)
            found = re.findall(
                rendered_heading,
                rendered,
                flags=re.I,
            )
            with self.subTest(edition=source):
                self.assertEqual(len(found), 1)
                level, heading_id = found[0]
                self.assertEqual(level, "h2")
                self.assertIn(heading_id, ids)
            headings += 1
        self.assertGreater(headings, 0)

    def test_temporary_release_requires_request_time_controls(self) -> None:
        self.authorize_current_inputs()
        authorization = self.manifest["authorizations"]["test-authorization"]
        authorization["duration"] = "temporary"
        authorization["expires_at"] = "2099-01-02T00:00:00+00:00"
        authorization["conditions"] = ["no-project-initiated-promotion"]

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)
        self.assertIn(
            "temporary releases require 'unadvertised-public-hosting'",
            str(failure.exception),
        )

    def test_pages_rejects_artifacts_that_need_request_time_controls(self) -> None:
        self.authorize_current_inputs()
        authorization = self.manifest["authorizations"]["test-authorization"]
        authorization["duration"] = "temporary"
        authorization["expires_at"] = "2099-01-02T00:00:00+00:00"
        authorization["conditions"] = [
            "no-project-initiated-promotion",
            "unadvertised-public-hosting",
        ]
        publications = self.tool.validate_manifest(self.manifest)
        aggregate = self.tool.artifact_authorization(
            self.manifest,
            self.tool.included_publications(publications, False),
        )
        expected = self.tool.expected_artifact_files(
            self.manifest,
            publications,
            False,
            aggregate,
        )
        self.assertIn("_worker.js", expected)
        self.assertIn("_headers", expected)
        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_deployment_target(aggregate, "github-pages")
        self.assertIn("cannot enforce", str(failure.exception))

    def test_pages_accepts_current_perpetual_indexable_profile(self) -> None:
        self.authorize_current_inputs()
        publications = self.tool.validate_manifest(self.manifest)
        aggregate = self.tool.artifact_authorization(
            self.manifest,
            self.tool.included_publications(publications, False),
        )
        self.tool.validate_deployment_target(aggregate, "github-pages")

    def test_pages_workflow_requests_target_compatibility_verification(self) -> None:
        workflow = (REPOSITORY_ROOT / ".github/workflows/pages.yml").read_text(
            encoding="utf-8"
        )
        makefile = (REPOSITORY_ROOT / "Makefile").read_text(encoding="utf-8")
        self.assertIn("public-site: check-deployment-sources", makefile)
        verify = "run: make -f make/pages.mk pages-verify-site"
        self.assertEqual(workflow.count(verify), 1)
        self.assertLess(workflow.index(verify), workflow.index("actions/upload-pages-artifact"))
        self.assertIn("pages-site-members: public-site-artifact deployment-source-gates", makefile)

    def test_root_landings_use_the_exact_section_hierarchy(self) -> None:
        expected = [
            ("Faith", "library/faith.md"),
            ("Scripture", "library/scripture.md"),
            ("Liturgy", "library/liturgy.md"),
            ("History", "library/history.md"),
            ("Formation", "library/formation.md"),
            ("Mary", "library/mariology.md"),
            ("Law", "library/law-and-church-discipline.md"),
        ]
        for landing in ("README.md",):
            text = (REPOSITORY_ROOT / landing).read_text(encoding="utf-8")
            text = text.split("## Library", 1)[1].split("## Read in the browser", 1)[0]
            section_links = [
                (label, target)
                for label, target in self.tool.MARKDOWN_LINK_RE.findall(text)
                if target.startswith("library/")
            ]
            self.assertEqual(
                section_links,
                expected,
                f"{landing} must expose only the ordered top-level sections",
            )
            self.assertFalse(
                any("#" in target for _, target in section_links),
                f"{landing} must not promote a child section through a fragment link",
            )

    def test_root_landings_do_not_promote_pictorial_dictionary_child_anchor(self) -> None:
        for landing in ("README.md", "ABOUT.md"):
            text = (REPOSITORY_ROOT / landing).read_text(encoding="utf-8")
            self.assertNotIn("sanctuary-pictorial-dictionaries", text)

    def test_root_landings_use_the_approved_section_descriptions(self) -> None:
        descriptions = (
            "Doctrine, theology, sacraments, virtues, and apologetics.",
            "Biblical studies, translations, textual history, and reception.",
            "The 1962 and postconciliar Roman rites, propers, and calendars.",
            "Biographies, parishes, institutes, and exorcism.",
            "Prayer, novenas, devotions, and curricula.",
            "Dogmas, prayer, apparitions, and history.",
            "Canon law, Church discipline, and heresies.",
        )
        for landing in ("README.md",):
            text = (REPOSITORY_ROOT / landing).read_text(encoding="utf-8")
            for description in descriptions:
                self.assertEqual(text.count(description), 1)

    def test_section_ornaments_are_distinct_and_vr_are_liturgy_only(self) -> None:
        css = (
            REPOSITORY_ROOT / "release/public-alpha/assets/site.css"
        ).read_text(encoding="utf-8")
        expected = {
            "white": ("☧", "✠"),
            "gold": ("α", "ω"),
            "red": ("℣", "℟"),
            "green": ("❦", "✣"),
            "violet": ("✦", "❖"),
            "rose": ("✷", "✥"),
            "black": ("§", "¶"),
        }
        for color, symbols in expected.items():
            block = re.search(
                rf"\.section-{color}\s*\{{(?P<body>.*?)\n\}}",
                css,
                flags=re.DOTALL,
            )
            self.assertIsNotNone(block)
            body = block.group("body")
            self.assertIn(f'--section-symbol-primary: "{symbols[0]}"', body)
            self.assertIn(f'--section-symbol-secondary: "{symbols[1]}"', body)
        self.assertEqual(css.count("℣"), 2)
        self.assertEqual(css.count("℟"), 1)

    def test_public_palette_is_light_and_section_color_reaches_reading_pages(self) -> None:
        css = (
            REPOSITORY_ROOT / "release/public-alpha/assets/site.css"
        ).read_text(encoding="utf-8")
        self.assertIn("color-scheme: only light", css)
        self.assertNotIn("prefers-color-scheme: dark", css)
        self.assertIn("--paper: #ece7de", css)
        self.assertIn("--surface: #f8f5ef", css)
        accents = {
            color: re.search(
                rf"\.section-{color}\s*\{{.*?--section-accent:\s*(#[0-9a-f]{{6}})",
                css,
                flags=re.DOTALL,
            ).group(1)
            for color in ("white", "gold", "red", "green", "violet", "rose", "black")
        }
        self.assertEqual(len(set(accents.values())), 7)
        for token in (
            "--section-pale:",
            "--section-row:",
            "--section-line:",
            ".section-toned h2",
            ".section-toned blockquote",
            # Tables carry the section colour in their head and hover row
            # (corpus-browser-vision.md, "Tables", 2026-11-16), not zebra rows.
            ".section-toned table {",
            "--table-head-ink: var(--section-ink);",
            ".section-toned > h2::before",
        ):
            self.assertIn(token, css)

    def test_landing_page_headings_do_not_skip_levels(self) -> None:
        for relative in sorted(self.tool.PAGE_MAP):
            if relative.startswith("release/") or relative in {"LICENSE", "THIRD_PARTY.md"}:
                continue
            path = REPOSITORY_ROOT / relative
            if not path.is_file():
                continue
            previous = None
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                match = re.match(r"^(#{1,6})\s", line)
                if match is None:
                    continue
                level = len(match.group(1))
                if previous is not None:
                    self.assertLessEqual(
                        level,
                        previous + 1,
                        f"{relative}:{number} skips from h{previous} to h{level}",
                    )
                previous = level

    def test_child_catalogs_link_only_through_their_parent_sections(self) -> None:
        relationships = (
            (
                "library/history.md",
                "catholic-exorcism.md",
                "library/catholic-exorcism.md",
                "history.md",
            ),
            (
                "library/curriculums.md",
                "ecclesiastical-latin.md#chatgpt-edition",
                "library/ecclesiastical-latin.md",
                "curriculums.md",
            ),
        )
        for parent_path, child_target, child_path, return_target in relationships:
            parent = (REPOSITORY_ROOT / parent_path).read_text(encoding="utf-8")
            child = (REPOSITORY_ROOT / child_path).read_text(encoding="utf-8")
            parent_targets = [
                target for _, target in self.tool.MARKDOWN_LINK_RE.findall(parent)
            ]
            child_targets = [
                target for _, target in self.tool.MARKDOWN_LINK_RE.findall(child)
            ]
            self.assertEqual(parent_targets.count(child_target), 1)
            self.assertEqual(child_targets.count(return_target), 1)

    def test_verify_cli_enforces_named_deployment_target(self) -> None:
        publications = self.tool.publication_map(self.manifest)
        with mock.patch.object(self.tool, "load_manifest", return_value=self.manifest):
            with mock.patch.object(
                self.tool, "validate_manifest", return_value=publications
            ):
                with mock.patch.object(self.tool, "verify_output") as verify_output:
                    with mock.patch.object(
                        self.tool, "validate_deployment_target"
                    ) as validate_target:
                        result, stdout, stderr = self.run_main(
                            "verify", "--deployment-target", "github-pages"
                        )
        self.assertEqual(result, 0)
        self.assertEqual(stderr, "")
        self.assertIn("verified build/public-alpha/site", stdout)
        verify_output.assert_called_once()
        validate_target.assert_called_once()
        self.assertEqual(validate_target.call_args.args[1], "github-pages")

    def test_public_site_records_and_reaches_legacy_review_as_alpha(self) -> None:
        self.write("src/gpt/review-work/main.tex", b"review source\n")
        self.write("pdf/gpt/review-work.pdf", b"review pdf bytes\n")
        self.write(
            "library/test.md",
            (
                "# Test shelf\n\n"
                "[Work](../pdf/gpt/work.pdf)\n\n"
                "[Review copy](../pdf/gpt/review-work.pdf)\n"
            ).encode(),
        )
        self.manifest["publications"].append(
            {
                "id": "review-work",
                "status": "review",
                "catalog": "library/test.md",
                "gates": [],
                "approval": None,
            }
        )
        self.authorize_current_inputs()
        publications = self.tool.validate_manifest(
            self.manifest, require_active_release=False
        )

        output = self.tool.build_site(self.manifest, publications, preview=False)
        self.tool.verify_output(self.manifest, publications, output, preview=False)

        artifact_manifest = json.loads(
            (output / "PUBLICATION-MANIFEST.json").read_text(encoding="utf-8")
        )
        review_entry = next(
            entry
            for entry in artifact_manifest["publications"]
            if entry["id"] == "review-work"
        )
        self.assertEqual(review_entry["authorization"], "test-authorization")
        self.assertEqual(review_entry["status"], "alpha")
        self.assertNotIn("gates", review_entry)
        self.assertIn("source_identity", review_entry)
        self.assertFalse((output / "pdf/gpt/review-work.pdf").exists())
        self.assertTrue((output / review_entry["reader"]).is_file())
        catalog = (output / "library/test.html").read_text(encoding="utf-8")
        self.assertIn(f'href="../{review_entry["reader"]}"', catalog)

    def test_alpha_catalog_link_may_use_terse_reader_label(self) -> None:
        self.add_unapproved_publication(
            "review-work",
            "review",
            install_pdf=True,
            link_catalog="library/test.md",
        )
        catalog_path = self.root / "library/test.md"
        catalog_path.write_text(
            catalog_path.read_text(encoding="utf-8").replace(
                "[review-work]", "[Draft]"
            ),
            encoding="utf-8",
        )
        self.authorize_current_inputs()

        publications = self.tool.validate_manifest(self.manifest)
        self.assertIn(("gpt", "review-work"), publications)

    def build_verified_artifact(self) -> tuple[dict, Path]:
        """A settled tree, built and proven to verify, for a test to then break."""
        self.authorize_current_inputs()
        publications = self.tool.validate_manifest(self.manifest)
        output = self.tool.build_site(self.manifest, publications, preview=False)
        self.tool.verify_output(self.manifest, publications, output, preview=False)
        return publications, output

    def test_prepared_html_is_independent_of_the_artifact_and_still_checked(self) -> None:
        publications, output = self.build_verified_artifact()
        with self.tool.held_repository_inputs(), mock.patch.object(
            self.tool, "render_source_page", wraps=self.tool.render_source_page
        ) as render:
            self.tool.prepare_verification_source_pages(self.manifest, publications, False)
            prepared = render.call_count
            self.assertGreater(prepared, 0)
            self.tool.verify_output(self.manifest, publications, output, False)
            self.assertEqual(render.call_count, prepared)
            index = output / "index.html"
            index.write_text(index.read_text() + "changed")
            self.tool.write_checksums(output)
            with self.assertRaisesRegex(self.tool.ReleaseError, "rendered page does not match"):
                self.tool.verify_output(self.manifest, publications, output, False)
            self.assertEqual(render.call_count, prepared)

    def test_verified_snapshot_consumer_runs_only_after_verification_and_before_recheck(self):
        publications, output = self.build_verified_artifact()
        seen = []

        def consume(snapshot, topology):
            self.assertNotEqual(output.resolve(), snapshot.resolve())
            self.assertEqual((output / "index.html").read_bytes(), (snapshot / "index.html").read_bytes())
            self.assertIn("index.html", topology)
            seen.append(snapshot)
            (output / "index.html").write_bytes(b"changed")
            topology.clear()

        with self.assertRaisesRegex(self.tool.ReleaseError, "changed during verification"):
            self.tool.verify_output(self.manifest, publications, output, False, verified_snapshot=consume)
        self.assertEqual(len(seen), 1)
        with self.assertRaisesRegex(self.tool.ReleaseError, "rendered page does not match"):
            self.tool.verify_output(self.manifest, publications, output, False, verified_snapshot=consume)
        self.assertEqual(len(seen), 1)

    def test_source_expectations_reject_changed_line_endings(self):
        publications, output = self.build_verified_artifact()
        index = output / "index.html"
        index.write_bytes(index.read_bytes().replace(b"\n", b"\r\n"))
        self.tool.write_checksums(output)
        with self.assertRaisesRegex(self.tool.ReleaseError, "rendered page does not match"):
            self.tool.verify_output(self.manifest, publications, output, False)

    def test_prepared_html_is_scoped_to_policy_admissions_routes_and_operation(self) -> None:
        scope = {("gpt", "work")}
        with mock.patch.object(self.tool, "render_source_page", return_value="fresh") as render:
            with self.tool.held_repository_inputs():
                self.tool._verification_source_page_renderer(scope, False, {"x": 1}, prepare=True)
                render.reset_mock()
                def get(ids=scope, preview=False, auth=None, route="index.html"):
                    render_page = self.tool._verification_source_page_renderer(
                        ids, preview, {"x": 1} if auth is None else auth
                    )
                    return render_page("README.md", route)
                self.assertEqual(get(), digest(b"fresh"))
                render.assert_not_called()
                for args in ((set(), False, None, "index.html"), (scope, True, None, "index.html"),
                             (scope, False, {"x": 2}, "index.html"), (scope, False, None, "moved.html")):
                    self.assertEqual(get(*args), digest(b"fresh"))
                self.assertEqual(render.call_count, 4)
            with self.tool.held_repository_inputs():
                self.assertEqual(get(), digest(b"fresh"))
            self.assertEqual(render.call_count, 5)

    def test_verifier_passes_when_every_site_source_matches_its_approved_hash(
        self,
    ) -> None:
        publications, output = self.build_verified_artifact()
        self.tool.verify_output(self.manifest, publications, output, preview=False)

    def test_validate_manifest_rejects_retired_site_sources_field(self) -> None:
        self.authorize_current_inputs()
        self.manifest["authorizations"]["test-authorization"]["site_sources"] = {
            "tools/public-alpha": digest((self.root / "tools/public-alpha").read_bytes())
        }
        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)
        self.assertIn("has unsupported fields ['site_sources']", str(failure.exception))

    def test_eligible_held_web_edition_is_not_an_approved_site_input(self) -> None:
        self.add_unapproved_publication("held-work", "hold")
        with mock.patch.object(self.tool, "eligible_document_ids", return_value={("gpt", "held-work")}):
            self.assertNotIn("web/gpt/held-work.md", self.tool.site_source_paths(self.manifest))
            self.authorize_current_inputs()
            self.tool.candidate_inventory_data(self.manifest, self.tool.publication_map(self.manifest))

    def test_missing_included_web_edition_remains_a_required_site_input(self) -> None:
        with mock.patch.object(self.tool, "eligible_document_ids", return_value={("gpt", "work")}):
            self.assertIn("web/gpt/work.md", self.tool.site_source_paths(self.manifest))
            with self.assertRaisesRegex(self.tool.ReleaseError, "unsafe or missing candidate site source: web/gpt/work.md"):
                self.tool.candidate_inventory_data(self.manifest, self.tool.publication_map(self.manifest))

    def test_site_source_graph_tracks_new_make_fragments(self):
        self.authorize_current_inputs()
        self.write("make/new-stage.mk", b"new-stage:\n")
        self.write("make/notes.txt", b"scratch\n")
        recognized = self.tool.site_source_paths(self.manifest)
        self.assertIn("make/new-stage.mk", recognized)
        self.assertNotIn("make/notes.txt", recognized)

    def test_site_source_graph_keeps_every_copied_browser_and_data_input(self) -> None:
        bible_manifest = {
            "bibles": [
                {
                    "id": "offered",
                    "label": "Offered",
                    "language": "la",
                    "numbering": "vulgate",
                    "psalter": "gallican",
                    "rights": "public-domain",
                }
            ]
        }
        self.write(
            "src/web/data/bibles.json",
            (json.dumps(bible_manifest) + "\n").encode(),
        )
        self.write("src/sources/bibles/offered/chapters/Ps/1.json", b"{}\n")

        browser_inputs = {"src/web/browser/shared/browser-core.js"}
        self.write("src/web/browser/shared/browser-core.js", b"// shared\n")
        for entrance in self.tool.WEB_BROWSER_ENTRANCES:
            relative = f"src/web/browser/{entrance}/index.html"
            browser_inputs.add(relative)
            self.write(relative, b"<!doctype html><main>fixture</main>\n")
        for relative in (
            "src/web/browser/liturgy/liturgy.css",
            "src/web/browser/sources/sources.js",
        ):
            browser_inputs.add(relative)
            self.write(relative, b"/* fixture */\n")

        source_projection = "src/web/data/structure/sources/index.json"
        catena_projection = "src/web/data/structure/catena/index.json"
        self.write(source_projection, b'{"works": []}\n')
        self.write(catena_projection, b'{"sources": []}\n')

        recognized = self.tool.site_source_paths()
        copied_inputs = {
            source.relative_to(self.root).as_posix()
            for source in self.tool.web_data_files().values()
        }

        self.assertEqual(
            browser_inputs,
            {
                relative
                for relative in recognized
                if relative.startswith("src/web/browser/")
            },
        )
        self.assertLessEqual(copied_inputs, recognized)
        self.assertIn(source_projection, recognized)
        self.assertIn(catena_projection, recognized)
        self.assertIn(
            "src/sources/bibles/offered/chapters/Ps/1.json", recognized
        )
        self.assertTrue(
            self.tool.is_bound_web_data_source(self.root / source_projection)
        )
        self.assertTrue(
            self.tool.is_bound_web_data_source(self.root / catena_projection)
        )

    def test_qualified_public_domain_words_are_public_only_with_their_notice(self) -> None:
        qualified = self.tool._qualified_public_domain
        envelope = self.root / "src/web/data/structure/propers/mass/roman-1962/pentecost-sunday.json"
        cases = (
            ("translation", {"rights": qualified.BASIS},
             {"notice": qualified.notice("english_carried")}),
            ("latin", {"latin": {"withheld": False, "publication": {
                "status": "permitted", "basis": qualified.BASIS}}},
             {"latin": {"withheld": False, "publication": {
                 "status": "permitted", "basis": qualified.BASIS,
                 "notice": qualified.notice("latin")}}}),
        )
        for label, unmarked, marked in cases:
            for changes, refused in ((unmarked, True), (dict(unmarked, **marked), False)):
                with self.subTest(label=label, refused=refused):
                    structure = self.make_propers_read_fixture()["structure"]
                    structure["masses"][0]["propers"][0].update(changes)
                    self.add_propers_reader_fixture(structure)
                    if refused:
                        with self.assertRaisesRegex(self.tool.ReleaseError, "verbatim notice"):
                            self.tool.validate_liturgical_public_data(envelope)
                    else:
                        self.tool.validate_liturgical_public_data(envelope)

    def test_1962_read_split_is_copied_only_when_exact_and_public_safe(self) -> None:
        self.make_propers_read_fixture()
        self.write_json("src/web/data/bibles.json", {
            "bibles": [{"id": "offered", "numbering": "vulgate"}],
        })
        self.write("src/sources/bibles/offered/chapters/Ps/1.json", b"{}\n")
        self.write("src/web/browser/shared/browser-core.js", b"// fixture\n")
        for entrance in self.tool.WEB_BROWSER_ENTRANCES:
            self.write(f"src/web/browser/{entrance}/index.html", b"<main>fixture</main>\n")

        copied = self.tool.web_data_files()
        for relative in (
            "structure/propers/catalog/roman-1962.json",
            "structure/propers/mass/roman-1962/pentecost-sunday.json",
            "structure/propers/mass/roman-1962/trinity-sunday.json",
        ):
            self.assertIn((self.tool.SITE_DATA_ROOT / relative).as_posix(), copied)

        envelope_path = "src/web/data/structure/propers/mass/roman-1962/pentecost-sunday.json"
        envelope = json.loads((self.root / envelope_path).read_text())
        envelope["mass"]["propers"][0]["rights"] = "permission"
        self.write_json(envelope_path, envelope)
        with self.assertRaisesRegex(self.tool.ReleaseError, "permission-scoped rights"):
            self.tool.web_data_files()

        self.make_propers_read_fixture()
        envelope = json.loads((self.root / envelope_path).read_text())
        envelope["mass"]["propers"][0]["text"] = self.quarantine_marker
        self.write_json(envelope_path, envelope)
        with self.assertRaisesRegex(self.tool.ReleaseError, "quarantined English body"):
            self.tool.web_data_files()

    def test_1962_read_split_rejects_unsafe_paths_drift_and_orphans(self) -> None:
        prefix = "src/web/data/structure/propers/"
        data_root = self.root / "src/web/data"
        cases = (
            ("traversal", "index.json", lambda value: value["missals"][0]["read_payload"].update(
                {"mass_prefix": "../private/"}), "paths must name"),
            ("unsafe-index-field", "index.json", lambda value: value["missals"][0].update(
                {"private_source": "secret"}), "unexpected fields"),
            ("catalog-schema", "catalog/roman-1962.json", lambda value: value.update(
                {"schema": "private-catalog/v1"}), "catalog schema"),
            ("catalog-extra", "catalog/roman-1962.json", lambda value: value.update(
                {"source_rights_note": "secret"}), "catalog envelope"),
            ("descriptor-text", "catalog/roman-1962.json", lambda value: value["masses"][0].update(
                {"body": "unbound text"}), "catalog descriptor"),
            ("descriptor-order", "catalog/roman-1962.json", lambda value: value["masses"].reverse(),
             "catalog descriptor"),
            ("wrong-generation", "mass/roman-1962/pentecost-sunday.json",
             lambda value: value.update({"generation": "0" * 64}), "envelope differs"),
            ("mass-extra", "mass/roman-1962/pentecost-sunday.json",
             lambda value: value.update({"source_private": "secret"}), "envelope has unexpected"),
            ("mass-drift", "mass/roman-1962/pentecost-sunday.json",
             lambda value: value["mass"].update({"name": "Changed"}), "envelope differs"),
        )
        for label, relative, change, expected in cases:
            with self.subTest(label=label):
                self.make_propers_read_fixture()
                path = prefix + relative
                payload = json.loads((self.root / path).read_text())
                change(payload)
                self.write_json(path, payload)
                with self.assertRaisesRegex(self.tool.ReleaseError, expected):
                    self.tool.validate_propers_read_payload_sources(data_root)

        self.make_propers_read_fixture()
        (self.root / (prefix + "mass/roman-1962/trinity-sunday.json")).unlink()
        with self.assertRaisesRegex(self.tool.ReleaseError, "missing or unsafe file"):
            self.tool.validate_propers_read_payload_sources(data_root)

        self.make_propers_read_fixture()
        self.write(prefix + "mass/roman-1962/private-extra.json", b"{}\n")
        with self.assertRaisesRegex(self.tool.ReleaseError, "orphaned"):
            self.tool.validate_propers_read_payload_sources(data_root)

        self.make_propers_read_fixture()
        self.write(prefix + "catalog/other-calendar.json", b"{}\n")
        with self.assertRaisesRegex(self.tool.ReleaseError, "orphaned"):
            self.tool.validate_propers_read_payload_sources(data_root)

        self.make_propers_read_fixture()
        mass_path = self.root / (prefix + "mass/roman-1962/pentecost-sunday.json")
        mass_path.unlink()
        mass_path.symlink_to(self.root / (prefix + "roman-1962.json"))
        with self.assertRaisesRegex(self.tool.ReleaseError, "symlink in split source"):
            self.tool.validate_propers_read_payload_sources(data_root)

    def test_1962_read_split_accepts_current_generated_source(self) -> None:
        # Real data is held against the real source calendars.
        with mock.patch.object(self.tool, "ROOT", REPOSITORY_ROOT):
            self.tool.validate_propers_read_payload_sources(
                prepared_browser_data_root()
            )

    def test_pre1955_read_split_binds_the_attested_alleluia_appointments(self) -> None:
        import yaml
        calendar = "roman-pre-1955"
        relative = f"structure/propers/{calendar}.json"
        product = read_product_json(relative)
        source = yaml.safe_load((REPOSITORY_ROOT / "src/sources/calendars" / calendar / "propers.yaml").read_bytes())
        facts = source["proper_appointment_facts"]
        self.assertEqual(product["proper_appointment_facts"], facts)
        targets = {(a["appointment"]["mass"], a["appointment"]["form_id"], a["appointment"]["proper"]):
                   a["disposition"] for a in source["attested_proper_conditions"]}
        direct_facts = {rule["when"]["fact"] for rule in targets.values()}
        advent = {(key, "main", "Alleluia") for key in
                  ("advent-1", "advent-2", "advent-3", "advent-4", "vigil-nativity-lord")}
        joseph = {("s-ioseph-sponsi-beatae-mariae-virginis", "main", role)
                  for role in ("Gradual", "Tract", "Alleluia (Tempore paschali)")}
        self.assertEqual(set(targets), advent | joseph)
        projected = [(mass["key"], proper) for mass in product["masses"] for proper in mass["propers"]
                     if ((proper.get("ordinary_disposition") or {}).get("when") or {}).get("fact") in direct_facts]
        self.assertEqual(len(projected), len(targets))
        self.assertEqual({(key, proper["form_id"], proper["name"]): proper["ordinary_disposition"]
                          for key, proper in projected}, targets)

        mass_keys = {key for key, _, _ in targets}
        self.add_propers_reader_fixture(product | {"masses": [m for m in product["masses"] if m["key"] in mass_keys]})
        data = self.root / "src/web/data"
        self.tool.validate_propers_read_payload_sources(data)
        catalog = f"structure/propers/catalog/{calendar}.json"
        forged = json.loads((data / catalog).read_bytes())
        forged["structure"]["proper_appointment_facts"][next(iter(facts))]["edition"] = "roman-1962"
        self.write_json("src/web/data/" + catalog, forged)
        with self.assertRaisesRegex(self.tool.ReleaseError, "catalog structure differs"):
            self.tool.validate_propers_read_payload_sources(data)

    def test_palm_preceding_service_is_bound_to_its_source_and_distinct_reader_target(self) -> None:
        calendar = "roman-pre-1955"
        source = f"src/sources/calendars/{calendar}/propers.yaml"
        # The older book is a recension of the later one, so both are read.
        for held in (source, "src/sources/calendars/roman-1962/propers.yaml"):
            self.write(held, (REPOSITORY_ROOT / held).read_bytes())
        product = read_product_json(f"structure/propers/{calendar}.json")
        pair = {m["key"]: m for m in product["masses"] if m["key"] in {"palm-sunday", "blessing-of-palms"}}
        palm, blessing = pair["palm-sunday"], pair["blessing-of-palms"]
        self.assertEqual(palm["preceding_service"]["mass"], blessing["key"])
        data = self.root / "src/web/data"
        self.add_propers_reader_fixture(product | {"masses": [palm, blessing]})
        self.tool.validate_propers_read_payload_sources(data)
        for forged in [dict(palm, preceding_service=palm["preceding_service"] | {"basis": "unregistered"}),
                       {k: v for k, v in palm.items() if k != "preceding_service"}]:
            self.add_propers_reader_fixture(product | {"masses": [forged, blessing]})
            with self.assertRaisesRegex(self.tool.ReleaseError, "unbound preceding-service"):
                self.tool.validate_propers_read_payload_sources(data)
        self.add_propers_reader_fixture(product | {"masses": [palm]})
        with self.assertRaisesRegex(self.tool.ReleaseError, "unbound preceding-service"):
            self.tool.validate_propers_read_payload_sources(data)

    def test_1962_read_split_binds_execution_source_coverage(self) -> None:
        # The transport binds the exact source-owned value; the separate
        # per-file public gate validates its semantic and privacy contract.
        prefix = "src/web/data/structure/propers/"
        fixture = self.make_propers_read_fixture()
        generated = read_product_json("structure/propers/roman-1962.json")
        coverage = generated["execution_source_coverage"]
        fixture["structure"]["execution_source_coverage"] = coverage
        fixture["catalog"]["structure"]["execution_source_coverage"] = json.loads(json.dumps(coverage))
        self.write_json(prefix + "roman-1962.json", fixture["structure"])
        generation = digest((self.root / prefix / "roman-1962.json").read_bytes())
        fixture["catalog"]["generation"] = generation
        self.write_json(prefix + "catalog/roman-1962.json", fixture["catalog"])
        for mass in fixture["structure"]["masses"]:
            relative = prefix + f"mass/roman-1962/{mass['key']}.json"
            envelope = json.loads((self.root / relative).read_bytes())
            envelope["generation"] = generation
            self.write_json(relative, envelope)
        self.tool.validate_propers_read_payload_sources(self.root / "src/web/data")
        fixture["catalog"]["structure"]["execution_source_coverage"]["unbound"] = True
        self.write_json(prefix + "catalog/roman-1962.json", fixture["catalog"])
        with self.assertRaisesRegex(self.tool.ReleaseError, "catalog structure differs"):
            self.tool.validate_propers_read_payload_sources(self.root / "src/web/data")

    def test_1962_read_split_binds_appointment_facts_and_choice_anchors(self) -> None:
        prefix = "src/web/data/structure/propers/"
        data_root = self.root / "src/web/data"
        cases = ("missing-catalog-facts", "forged-catalog-facts",
                 "dropped-source-facts", "changed-choice-anchor", "dropped-choice-anchor")
        for label in cases:
            with self.subTest(label=label):
                fixture = self.make_propers_read_fixture(current_appointments=True)
                self.tool.validate_propers_read_payload_sources(data_root)
                if label == "missing-catalog-facts":
                    del fixture["catalog"]["structure"]["proper_appointment_facts"]
                    self.write_json(prefix + "catalog/roman-1962.json", fixture["catalog"])
                elif label == "forged-catalog-facts":
                    facts = fixture["catalog"]["structure"]["proper_appointment_facts"]
                    facts[next(iter(facts))]["edition"] = "forged-edition"
                    self.write_json(prefix + "catalog/roman-1962.json", fixture["catalog"])
                elif label == "dropped-source-facts":
                    del fixture["structure"]["proper_appointment_facts"]
                    self.write_json(prefix + "roman-1962.json", fixture["structure"])
                    # Even a matching replacement generation cannot hide a
                    # catalog retaining facts absent from its public source.
                    generation = digest((self.root / (prefix + "roman-1962.json")).read_bytes())
                    fixture["catalog"]["generation"] = generation
                    self.write_json(prefix + "catalog/roman-1962.json", fixture["catalog"])
                else:
                    key = fixture["structure"]["masses"][0]["key"]
                    relative = prefix + f"mass/roman-1962/{key}.json"
                    envelope = json.loads((self.root / relative).read_bytes())
                    proper = next(proper for proper in envelope["mass"]["propers"]
                                  if "anchor" in (proper.get("ordinary_disposition") or {}))
                    disposition = proper["ordinary_disposition"]
                    if label == "changed-choice-anchor":
                        disposition["anchor"]["occurrence"] += 1
                    else:
                        del disposition["anchor"]
                    self.write_json(relative, envelope)
                expected = "envelope differs" if "choice-anchor" in label else "catalog structure differs"
                with self.assertRaisesRegex(self.tool.ReleaseError, expected):
                    self.tool.validate_propers_read_payload_sources(data_root)

    def test_1962_read_split_rejects_unbound_source_fields(self) -> None:
        prefix = "src/web/data/structure/propers/"
        for label in ("unknown-top-level", "missing-required", "unknown-mass-field"):
            with self.subTest(label=label):
                fixture = self.make_propers_read_fixture()
                structure = fixture["structure"]
                if label == "unknown-top-level":
                    structure["private_source"] = "unbound"
                elif label == "missing-required":
                    del structure["translations"]
                else:
                    # This field is not emitted by the current generator. A
                    # matching payload/generation must not license it either.
                    structure["masses"][0]["proper_choice_overrides"] = {}
                self.write_json(prefix + "roman-1962.json", structure)
                if label == "unknown-mass-field":
                    generation = digest((self.root / (prefix + "roman-1962.json")).read_bytes())
                    fixture["catalog"]["generation"] = generation
                    self.write_json(prefix + "catalog/roman-1962.json", fixture["catalog"])
                    for mass in structure["masses"]:
                        relative = prefix + f"mass/roman-1962/{mass['key']}.json"
                        envelope = json.loads((self.root / relative).read_bytes())
                        envelope.update(generation=generation, mass=mass)
                        self.write_json(relative, envelope)
                expected = "unbound fields" if label == "unknown-mass-field" else "invalid schema"
                with self.assertRaisesRegex(self.tool.ReleaseError, expected):
                    self.tool.validate_propers_read_payload_sources(self.root / "src/web/data")

    def test_1962_read_split_requires_index_binding(self) -> None:
        fixture = self.make_propers_read_fixture()
        del fixture["index"]["missals"][0]["read_payload"]
        self.write_json("src/web/data/structure/propers/index.json", fixture["index"])
        with self.assertRaisesRegex(self.tool.ReleaseError, "orphan"):
            self.tool.validate_propers_read_payload_sources(self.root / "src/web/data")

    def test_verifier_rejects_tampered_copied_browser_asset_with_fresh_checksums(
        self,
    ) -> None:
        bible_manifest = {
            "bibles": [
                {
                    "id": "offered",
                    "label": "Offered",
                    "language": "la",
                    "numbering": "vulgate",
                    "psalter": "gallican",
                    "rights": "public-domain",
                }
            ]
        }
        self.write(
            "src/web/data/bibles.json",
            (json.dumps(bible_manifest) + "\n").encode(),
        )
        self.write("src/sources/bibles/offered/chapters/Ps/1.json", b"{}\n")
        self.write("src/web/data/structure/sources/index.json", b'{"works": []}\n')
        self.write("src/web/browser/shared/browser-core.js", b"// approved\n")
        self.write("src/web/browser/shared/browser-core.css", b"/* approved */\n")
        for entrance in self.tool.WEB_BROWSER_ENTRANCES:
            self.write(
                f"src/web/browser/{entrance}/index.html",
                b"<!doctype html><main>fixture</main>\n",
            )

        output = self.tool.OUTPUT_ROOT / "site"
        for destination, source in self.tool.web_data_files().items():
            self.write(
                (output.relative_to(self.root) / destination).as_posix(),
                source.read_bytes(),
            )
        for relative, tampered in (
            ("shared/browser-core.js", b"// tampered\n"),
            ("shared/browser-core.css", b"/* tampered */\n"),
        ):
            with self.subTest(relative=relative):
                copied = output / relative
                approved = copied.read_bytes()
                copied.write_bytes(tampered)
                self.tool.write_checksums(output)

                errors = self.tool.verify_web_data(output)

                self.assertTrue(
                    any(
                        relative in error
                        and "does not match its repository source" in error
                        for error in errors
                    ),
                    errors,
                )
                copied.write_bytes(approved)

    def test_public_disposition_withholds_study_basis_without_weakening_release_guard(self) -> None:
        loader = importlib.machinery.SourceFileLoader(
            "_public_basis_mass_propers", str(REPOSITORY_ROOT / "tools/mass-propers")
        )
        spec = importlib.util.spec_from_loader(loader.name, loader)
        producer = importlib.util.module_from_spec(spec)
        loader.exec_module(producer)
        source = {"kind": "alternative", "group": "entrance-antiphon", "option": "source-first",
                  "basis": "ICEL source-study evidence remains in the source record."}
        projected = producer.public_ordinary_disposition(source)
        relative = "src/web/data/structure/propers/test.json"
        def validate(value):
            self.write(relative, (json.dumps(value) + "\n").encode())
            self.tool.validate_liturgical_public_data(self.root / relative)
        validate({"ordinary_disposition": projected})
        self.assertEqual({**projected, "basis": source["basis"]}, source)
        # Neither a nested basis nor any other string position is exempt.
        for value in (
            {"ordinary_disposition": source},
            {"forms": [{"propers": [{"ordinary_disposition": source}]}]},
            {"notes": "ELLC study metadata"},
            {"notes": "international-commission-on-english-in-the-liturgy"},
        ):
            with self.subTest(value=value):
                with self.assertRaisesRegex(self.tool.ReleaseError, "restricted-authority metadata"):
                    validate(value)

    def test_liturgy_quarantine_rejects_generic_licensed_source_identity(
        self,
    ) -> None:
        self.write(
            "src/sources/works/example/licensed/editions/fixture/"
            "artifacts/text/artifact.toml",
            (
                'id = "artifact.example.licensed.fixture.text"\n'
                'edition_id = "edition.example.licensed.fixture"\n'
                'rights_status = "licensed"\n'
            ).encode(),
        )
        structure = "src/web/data/structure/propers/test.json"
        for rights in (None, "public-domain"):
            with self.subTest(rights=rights):
                row = {
                    "lang": "en",
                    "source_id": "artifact.example.licensed.fixture.text",
                    "text": "not authorized for every liturgy surface",
                }
                if rights is not None:
                    row["rights"] = rights
                self.write(
                    structure,
                    (json.dumps({"translations": [row]}) + "\n").encode(),
                )

                with self.assertRaises(self.tool.ReleaseError) as failure:
                    self.tool.validate_liturgical_public_data(self.root / structure)

                self.assertIn("protected source identity", str(failure.exception))
                self.assertIn(
                    "artifact.example.licensed.fixture.text",
                    str(failure.exception),
                )

    def test_missal_consultation_matches_ordinary_owner_and_preserves_quarantine(self):
        for name in ("postconciliar.json", "postconciliar.json.gz"):
            with self.subTest(name=name):
                self.check_ordinary_consultation("src/web/data/structure/ordinary/" + name)

    def check_ordinary_consultation(self, relative):
        link = {"source_id": "artifact.fixture.icel", "edition_label": "ICEL fixture edition",
                "locus": "The introductory rites, p. 2", "url": "https://example.org/book.pdf#page=2",
                "language": "en", "languages": ["en"], "scope": "ordinary", "rights_status": "restricted"}
        def verify(candidate, owner="introitus/signum"):
            doc = {"schema": "triptych-ordinary-structure/v1", "calendar": "postconciliar",
                   "sections": [{"elements": [{"key": owner, "missal_witness_links": [candidate]}]}]}
            self.write_json(relative, doc)
            if relative.endswith(".gz"):
                packed = self.root / relative
                packed.write_bytes(gzip.compress(packed.read_bytes(), mtime=0))
            self.tool.validate_liturgical_public_data(self.root / relative)

        table = {"introitus/signum": [link]}
        with mock.patch.object(self.tool._MissalBibliography, "sources", return_value=table):
            verify(link)
            for change in ({"text": "undeclared words"}, {"rights": "public-domain"},
                           {"edition_label": "unregistered wording"}, {"url": "https://example.org/other"},
                           {"source_id": "artifact.fixture.unregistered"}, {"rights_status": "public-domain"}):
                with self.subTest(change=change), self.assertRaisesRegex(self.tool.ReleaseError, "consultation"):
                    verify(link | change)
            with self.assertRaisesRegex(self.tool.ReleaseError, "consultation"):
                verify(link, owner="another/element")
            quarantined = link | {"locus": self.quarantine_marker}
            table["introitus/signum"] = [quarantined]
            with self.assertRaisesRegex(self.tool.ReleaseError, "quarantined English body"):
                verify(quarantined)

    def test_proper_link_does_not_authorize_a_body_or_another_place(self):
        relative = "src/web/data/structure/propers/roman-1962.json"
        artifact = "artifact.example.licensed.fixture.text"
        self.write("src/sources/works/test/id/editions/test/artifacts/data/artifact.toml",
                   f'id = "{artifact}"\nedition_id = "edition.id"\nrights_status = "restricted"\n'.encode())
        link = {"source_id": artifact, "url": "https://example.org/missal#abc", "locus": "Collect",
                "edition_label": "English Missal", "scope": "form", "language": "en", "rights_status": "restricted"}
        source = {("test-mass", "main"): [link]}
        def verify(proper):
            mass = {"key": "test-mass", "propers": [proper], "missal_witness_links": [link]}
            self.write_json(relative, {"schema": "triptych-propers-structure/v1", "calendar": "roman-1962",
                                       "masses": [mass]})
            self.tool.validate_liturgical_public_data(self.root / relative)
        proper = {"name": "Collect", "published_english_source": link}
        with mock.patch.object(self.tool._MissalBibliography, "sources",
                               return_value=(source, {}, {}, {}, {}, None)):
            verify(proper)
            for changed in (proper | {"latin": {"publication": {"source_ids": [artifact]}}},
                            proper | {"translations": [{"text": "body", "rights_status": "restricted"}]},
                            {"name": "Collect", "irrelevant_field": link},
                            {"name": "Collect", "published_latin_source": link},
                            {"name": "Collect", "published_english_source": link | {"text": "body"}}):
                with self.subTest(changed=changed), self.assertRaises(self.tool.ReleaseError):
                    verify(changed)

    def test_advent_collect_witness_readings_remain_bound_to_their_source_occurrence(self):
        calendar = "roman-pre-1955"
        key = "advent-4"
        with mock.patch.object(self.tool, "ROOT", REPOSITORY_ROOT):
            tables = self.tool._MissalBibliography().sources("propers", calendar)
        readings = tables[0][key, "main"]
        self.assertEqual([row["url"].split("#")[-1] for row in readings], ["page=119", "page=130"])
        self.assertEqual([row["reading"] for row in readings],
                         ["indulgéntiæ tuæ · Qui vivis et regnas.", "indulgéntia tuæ · Qui vivis."])
        collect = {"name": "Collect", "form_id": "main", "witness_readings": readings}
        mass = {"key": key, "date": None, "missal_witness_links": readings, "propers": [collect]}

        def verify(candidate, filename=key):
            relative = f"src/web/data/structure/propers/mass/{calendar}/{filename}.json"
            self.write_json(relative, {"schema": "triptych-propers-read-mass/v1", "calendar": calendar,
                                       "mass": candidate})
            self.tool.validate_liturgical_public_data(self.root / relative)

        first, second = readings
        with mock.patch.object(self.tool._MissalBibliography, "sources", return_value=tables):
            verify(mass)
            verify({"key": key, "propers": [collect]})
            for label, changed in (
                ("reworded", [first | {"reading": second["reading"]}, second]),
                ("relocated", [first | {"url": second["url"]}, second]),
                ("right", [first | {"rights_status": "public-domain"}, second]),
                ("untargeted", [first | {"proper_targets": []}, second]),
                ("boolean ordinal", [first | {"proper_targets": [{"role": "Collect", "occurrence": True}]}, second]),
                ("repeated witness", [second, second]),
                ("omitted witness", [second]),
                ("whole prayer", [first | {"text": "Unsourced prayer"}, second]),
            ):
                with self.subTest(label=label), self.assertRaisesRegex(self.tool.ReleaseError, "consultation"):
                    verify(mass | {"propers": [collect | {"witness_readings": changed}]})
            for label, changed in (
                ("date", mass | {"date": "12-24"}),
                ("owner", mass | {"key": "vigil-nativity-lord"}),
                ("form", mass | {"propers": [collect | {"form_id": "other"}]}),
                ("slot", mass | {"propers": [collect | {"name": "Secret"}]}),
                ("occurrence", mass | {"propers": [{"name": "Collect"}, collect]}),
                ("donor", mass | {"propers": [collect | {"taken_from": {"mass": "advent-3"}}]}),
                ("displaced", mass | {"witness_readings": [second]}),
                ("mislabelled body source", mass | {"propers": [collect | {"published_latin_source": second}]}),
            ):
                with self.subTest(label=label), self.assertRaises(self.tool.ReleaseError):
                    verify(changed)
            with self.assertRaises(self.tool.ReleaseError):
                verify(mass, filename="vigil-nativity-lord")

    def test_historical_latin_text_is_bound_to_its_passage_and_proper(self):
        calendar = "roman-pre-1955"
        key = "vigil-epiphany"
        with mock.patch.object(self.tool, "ROOT", REPOSITORY_ROOT):
            tables = self.tool._MissalBibliography().sources("propers", calendar)
        mary, = (row for row in tables[0][key, "main"] if row.get("text")
                 and row["proper_targets"][0]["role"] == "Postcommunion (De S. Maria)")
        name = mary["proper_targets"][0]["role"]
        proper = {"name": name, "form_id": "main", "historical_sources": [mary]}
        mass = {"key": key, "date": "01-05", "propers": [proper]}
        relative = f"src/web/data/structure/propers/mass/{calendar}/{key}.json"

        def verify(candidate):
            self.write_json(relative, {"schema": "triptych-propers-read-mass/v1",
                                       "calendar": calendar, "mass": candidate})
            self.tool.validate_liturgical_public_data(self.root / relative)

        with mock.patch.object(self.tool._MissalBibliography, "sources", return_value=tables):
            verify(mass)
            for field, value in (("proper_targets", [{"role": name, "occurrence": True}]),
                                 ("text", mary["text"] + " nostrum."), ("passage_id", "passage.other"),
                                 ("url", mary["url"].replace("150", "151")),
                                 ("edition_label", "Bonn 2004"), ("language", "en")):
                with self.subTest(field=field), self.assertRaises(self.tool.ReleaseError):
                    verify(mass | {"propers": [proper | {"historical_sources": [mary | {field: value}]}]})
            for owner in (mass | {"date": "01-06"}, mass | {"key": "pentecost"}, mass | {"propers": [{"name": name}, proper]},
                          mass | {"propers": [proper | {"name": "Collect"}]},
                          mass | {"propers": [], "historical_sources": [mary]}):
                with self.subTest(owner=owner.get("key")), self.assertRaises(self.tool.ReleaseError):
                    verify(owner)

    def test_auxiliary_missal_links_are_bound_to_the_source_appointment(self):
        import copy
        link = {"source_id": "artifact.example.missal", "url": "https://example.org/missal#p1",
                "locus": "p. 1", "rights_status": "restricted"}
        full = link | {"scope": "form", "edition_label": "Missal", "language": "la",
                       "url": "https://example.org/missal#page=1"}
        phase = link | {"prayer_roles": ["Collect"]}
        weekday = {"weekday": 1, "latin_source_id": link["source_id"], "latin_url": link["url"],
                   "english_source_id": link["source_id"], "english_url": link["url"], "english_locus": "p. 1",
                   "prayers": [{"body": "A separately validated body"}], "english_prayer_sources": {"after-epiphany": phase}}
        january = {"weekdays": [weekday]}
        memorial = {key: link[key] for key in ("url", "source_id", "locus")}
        memorial.update(roles=["Prayer over the Offerings"], groups=[], current_feria=True, rule_source_id="passage.rule")
        chant = {"id": "votive-chant", "source": full}
        role = "Preface"
        targeted = full | {"proper_targets": [{"role": role, "occurrence": 1}]}
        second = full | {"proper_targets": [{"role": role, "occurrence": 2}]}
        source = {"propers": [{"name": role, "consultation_page": 1, "notes": "Consult the source."}]}
        tables = ({("example", "main"): [full, targeted, second]}, {"example": memorial}, {"example": january},
                  {"example": [chant]}, {"example": source}, None)
        bibliography = self.tool._MissalBibliography()

        def check(mass):
            payload = {"schema": "triptych-propers-structure/v1", "calendar": "roman-1962",
                       "masses": [mass | {"key": "example"}]}
            return bibliography.metadata(("structure", "propers", "roman-1962.json"), payload)

        with mock.patch.object(bibliography, "sources", return_value=tables):
            for mass in ({"memorial_prayer_sources": memorial}, {"january_prayer_sources": january},
                         {"off_date_chants": [chant]},
                         {"propers": [{"name": role, "source_consultation": full | {"note": "Consult the source."}}]}):
                self.assertTrue(check(mass))
            fields = check({"january_prayer_sources": january})
            self.assertNotIn(id(weekday["prayers"][0]), fields)
            bad_day = copy.deepcopy(weekday)
            bad_day["english_prayer_sources"]["after-epiphany"]["url"] = "https://example.org/other"
            for mass in ({"memorial_prayer_sources": memorial | {"source_id": "artifact.another"}},
                         {"january_prayer_sources": {"weekdays": [weekday | {"weekday": 2}]}},
                         {"january_prayer_sources": {"weekdays": [bad_day]}},
                         {"off_date_chants": [chant | {"id": "different-chant"}]},
                         {"propers": [{"name": role, "source_consultation": full | {"note": "Injected body"}}]},
                         {"propers": [{"name": role, "published_latin_source": second}]},
                         {"propers": [{"name": "Introit", "published_latin_source": targeted}]}):
                with self.subTest(mass=mass), self.assertRaisesRegex(ValueError, "unregistered"):
                    check(mass)

    def test_rights_index_compiles_only_unusual_ids_and_respects_shared_editions(self):
        def manifest(name, identity, rights):
            self.write(f"src/sources/works/test/{name}/artifact.toml", (
                f'id = "{identity}"\nedition_id = "edition.shared"\nrights_status = "{rights}"\n'
            ).encode())
        manifest("one", "artifact.restricted", "licensed")
        manifest("two", "artifact.public", "public-domain")
        scan = self.tool._ConclusionSources()
        with mock.patch.object(self.tool, "protected_source_identity_markers",
                               wraps=self.tool.protected_source_identity_markers) as inventory:
            _, _, ids, unusual = scan.protected_identities
            self.assertEqual(ids, {"artifact.restricted"})
            self.assertIsNone(unusual)
            self.assertIs(scan.protected_identities[2], ids)
            self.assertEqual(inventory.call_count, 1)
        manifest("three", "artifact.Restricted+new", "licensed")
        _, _, current_ids, fallback = self.tool._ConclusionSources().protected_identities
        self.assertEqual(current_ids, ids)
        self.assertIsNotNone(fallback.search("(artifact.Restricted+new)"))
        self.assertIsNone(fallback.search("artifact.restricted"))

    def test_validated_packs_release_their_payload_without_a_gc_pass(self):
        import weakref

        class Payload(dict):
            pass

        source = "src/web/data/structure/catena/one.json"
        self.write_json(source, {"text": "Content"})
        payloads = []
        decode = json.loads

        def load(text):
            payload = Payload(decode(text))
            payloads.append(weakref.ref(payload))
            return payload

        with mock.patch.object(self.tool.json, "loads", side_effect=load):
            self.tool._validate_liturgical_public_data(
                self.root / source, logical_relative="structure/catena/one.json",
                conclusions=self.tool._ConclusionSources(), quarantine_match=lambda _: None,
            )
        self.assertIsNone(payloads[0]())

    def test_protected_ids_match_the_decoded_value_and_exact_token_boundaries(self):
        relative = "src/web/data/structure/propers/identities.json"
        manifest = "src/sources/works/test/id/editions/test/artifacts/data/artifact.toml"
        for identity in ("artifact.fixture.secret", "artifact.Fixture+secret"):
            self.write(manifest, (f'id = "{identity}"\nedition_id = "edition.id"\n'
                                  'rights_status = "licensed"\n').encode())
            for text, blocked in ((f"({identity})", True), (identity + ".longer", False),
                                  ("x" + identity, False), (" " + identity + "/", True)):
                with self.subTest(text=text):
                    raw = json.dumps({"notes": text}).replace("artifact.", r"artifact\u002e")
                    self.write(relative, raw.encode())
                    if blocked:
                        with self.assertRaisesRegex(self.tool.ReleaseError, "protected source identity"):
                            self.tool.validate_liturgical_public_data(self.root / relative)
                    else:
                        self.tool.validate_liturgical_public_data(self.root / relative)

    def test_liturgy_quarantine_rejects_metadata_free_exact_text_value(self) -> None:
        for relative in (
            "src/web/data/structure/propers/test.json",
            "src/web/data/structure/new-public-family/test.json",
            "src/web/data/bibles.json",
        ):
            with self.subTest(relative=relative):
                self.write(
                    relative,
                    (
                        json.dumps(
                            {
                                "translations": [
                                    {"lang": "en", "text": self.quarantine_marker}
                                ]
                            }
                        )
                        + "\n"
                    ).encode(),
                )

                with self.assertRaises(self.tool.ReleaseError) as failure:
                    self.tool.validate_liturgical_public_data(self.root / relative)

                message = str(failure.exception)
                self.assertIn(digest(self.quarantine_marker.encode()), message)
                self.assertNotIn(self.quarantine_marker, message)

    def test_ordinary_language_absence_allows_only_safe_typed_aggregate(
        self,
    ) -> None:
        structure = "src/web/data/structure/ordinary/test.json"
        safe_rows = [
            {
                "key": "text-rights-withheld",
                "label": "Approved English text is not published here.",
                "lang": "en",
                "count": 2,
                "state": "rights-restricted",
                "kind": "rights-withheld",
            },
            {
                "key": "text-rights-unresolved",
                "label": "An English witness is still under review.",
                "lang": "la",
                "count": 1,
                "state": "unresolved",
                "kind": "rights-unresolved",
            },
        ]
        self.write(
            structure,
            (json.dumps({"language_absences": safe_rows}) + "\n").encode(),
        )

        self.tool.validate_liturgical_public_data(self.root / structure)

        unsafe = dict(safe_rows[0])
        unsafe["source_id"] = "edition.example.private"
        self.write(
            structure,
            (json.dumps({"language_absences": [unsafe]}) + "\n").encode(),
        )
        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_liturgical_public_data(self.root / structure)

        self.assertIn(
            "must contain exactly key, label, lang, count, state and kind",
            str(failure.exception),
        )

        unsafe = dict(safe_rows[0])
        unsafe["label"] = "Permission details: src/private/rights-record"
        self.write(
            structure,
            (json.dumps({"language_absences": [unsafe]}) + "\n").encode(),
        )
        with self.assertRaisesRegex(
            self.tool.ReleaseError, "absence label must be concise public prose"
        ):
            self.tool.validate_liturgical_public_data(self.root / structure)

    def test_verifier_rejects_copied_pdf_without_owning_catalog_link(self) -> None:
        self.authorize_current_inputs()
        publications = self.tool.validate_manifest(self.manifest)
        output = self.tool.build_site(self.manifest, publications, preview=False)
        catalog_path = output / "library/test.html"
        catalog_path.write_text(
            catalog_path.read_text(encoding="utf-8").replace(
                'href="../web/gpt/work.html"',
                'href="../nonexistent.html"',
            ),
            encoding="utf-8",
        )

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.verify_output(self.manifest, publications, output, preview=False)

        self.assertIn(
            "work: publication is not reachable from library/test.html",
            str(failure.exception),
        )

    def test_legacy_review_is_alpha_included_but_hold_is_excluded(self) -> None:
        self.add_unapproved_publication(
            "review-work",
            "review",
            install_pdf=True,
            link_catalog="library/test.md",
        )
        self.add_unapproved_publication("held-work", "hold")
        self.authorize_current_inputs()

        publications = self.tool.validate_manifest(self.manifest)
        public = self.tool.included_publications(publications, False)
        preview = self.tool.included_publications(publications, True)
        expected = {("gpt", "work"), ("gpt", "review-work")}
        self.assertEqual(set(public), expected)
        self.assertEqual(set(preview), expected)

        catalog = (self.root / "library/test.md").read_text(encoding="utf-8")
        filtered = self.tool.filter_catalog(
            "library/test.md", catalog, set(public)
        )
        self.assertIn("../pdf/gpt/review-work.pdf", filtered)
        self.assertNotIn("held-work", filtered)

        artifact = self.tool.artifact_manifest_data(self.manifest, public, False)
        entries = {entry["id"]: entry for entry in artifact["publications"]}
        self.assertEqual(entries["review-work"]["status"], "alpha")
        self.assertNotIn("gates", entries["review-work"])
        self.assertEqual(
            entries["review-work"]["authorization"], "test-authorization"
        )
        self.assertEqual(
            entries["review-work"]["reader"],
            "web/gpt/review-work.html",
        )
        self.assertNotIn("held-work", entries)

    def test_structure_pack_inspection_checks_privacy_and_exclusions_even_on_invalid_data(self):
        from _gzip_packs import gzip_bytes

        self.add_unapproved_publication("held-work", "hold")
        publications, output = self.build_verified_artifact()
        manifest = "browse/bibles.json"
        relative = "browse/structure/docs.json.gz"
        self.write(manifest, b'{"bibles":[{"id":"offered","numbering":"vulgate"}]}')
        (output / manifest).parent.mkdir(exist_ok=True)
        (output / relative).parent.mkdir(exist_ok=True)
        shutil.copyfile(self.root / manifest, output / manifest)
        for suffix in (b"", b"\xff"):
            raw = b'{"path":"file:///local","url":"web/gpt/held-work.html"}' + suffix
            self.write(relative, gzip_bytes(raw))
            shutil.copyfile(self.root / relative, output / relative)
            self.tool.write_checksums(output)
            files = {entry: self.root / entry for entry in (manifest, relative)}
            with mock.patch.object(self.tool, "web_data_files", return_value=files):
                with self.assertRaises(self.tool.ReleaseError) as failure:
                    self.tool.verify_output(self.manifest, publications, output, False)
            message = str(failure.exception)
            self.assertIn(f"{relative}: contains local file URL", message)
            self.assertIn(f"{relative}: advertises excluded publication held-work", message)
            if suffix:
                self.assertIn(f"cannot read {relative}", message)

    def test_verifier_rejects_an_excluded_web_route_in_copied_json(self) -> None:
        self.add_unapproved_publication("held-work", "hold")
        self.authorize_current_inputs()
        publications = self.tool.validate_manifest(self.manifest)
        output = self.tool.build_site(self.manifest, publications, preview=False)
        leaked = output / "data/structure/documents/corpus.json"
        leaked.parent.mkdir(parents=True)
        leaked.write_text(
            json.dumps({
                "web": "web/gpt/held-work.html",
                "status": "hold",
            }) + "\n",
            encoding="utf-8",
        )
        self.tool.write_checksums(output)

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.verify_output(
                self.manifest, publications, output, preview=False
            )

        self.assertIn(
            "data/structure/documents/corpus.json: advertises excluded "
            "publication held-work",
            str(failure.exception),
        )

    def test_alpha_does_not_require_unresolved_maturity_gate(self) -> None:
        self.add_unapproved_publication(
            "review-work",
            "review",
            install_pdf=True,
            link_catalog="library/test.md",
        )
        self.authorize_current_inputs()
        self.manifest["publications"][-1]["gates"] = []

        publications = self.tool.validate_manifest(self.manifest)
        self.assertIn(("gpt", "review-work"), publications)

    def test_local_alpha_record_overrides_legacy_row_and_hash_is_generated(self) -> None:
        self.authorize_current_inputs()
        self.write(
            "release/publications/gpt/work.json",
            (
                json.dumps(
                    {
                        "schema_version": 1,
                        "id": "work",
                        "catalog": "library/test.md",
                        "status": "alpha",
                        "authorization": "test-authorization",
                    },
                    indent=2,
                )
                + "\n"
            ).encode(),
        )
        self.write("pdf/gpt/work.pdf", b"new independently published bytes\n")

        publications = self.tool.validate_manifest(self.manifest)
        artifact = self.tool.artifact_manifest_data(
            self.manifest, publications, preview=False
        )

        self.assertIn("release/publications/gpt/work.json", publications[("gpt", "work")]["_alpha_record"])
        self.assertEqual("alpha", artifact["publications"][0]["status"])
        self.assertIn("source_identity", artifact["publications"][0])
        self.assertNotIn("pdf_sha256", artifact["publications"][0])

    def test_url_path_segment_passes_but_a_local_home_path_fails(self) -> None:
        self.authorize_current_inputs()
        publications = self.tool.validate_manifest(self.manifest)
        page = (
            '<!doctype html><meta name="robots" content="index, follow">'
            '<title>test</title><a href="https://example.invalid/home/records">x</a>\n'
        )
        with mock.patch.object(self.tool, "render_source_page", return_value=page):
            with mock.patch.object(
                self.tool, "verify_catalog_reachability", return_value=[]
            ), mock.patch.object(
                self.tool, "verify_link_previews", return_value=[]
            ):
                output = self.tool.build_site(self.manifest, publications, preview=False)
                self.tool.verify_output(self.manifest, publications, output, preview=False)

        leaked = page.replace("https://example.invalid", "file:///home/someone")
        with mock.patch.object(self.tool, "render_source_page", return_value=leaked):
            with mock.patch.object(
                self.tool, "verify_catalog_reachability", return_value=[]
            ), mock.patch.object(
                self.tool, "verify_link_previews", return_value=[]
            ):
                output = self.tool.build_site(self.manifest, publications, preview=False)
                with self.assertRaises(self.tool.ReleaseError) as failure:
                    self.tool.verify_output(
                        self.manifest, publications, output, preview=False
                    )

        self.assertIn("contains home-directory path", str(failure.exception))

    def test_build_site_does_not_perform_the_independent_verification(self) -> None:
        publications = self.tool.publication_map(self.manifest)
        with mock.patch.object(
            self.tool,
            "render_source_page",
            return_value="<!doctype html><title>test</title>\n",
        ):
            with mock.patch.object(self.tool, "verify_output") as verify_output:
                output = self.tool.build_site(self.manifest, publications, preview=False)

        verify_output.assert_not_called()
        self.assertTrue((output / "SHA256SUMS").is_file())

    def test_held_pictorial_selection_rechecks_source_bytes_and_membership(self) -> None:
        self.write("art/image.png", b"one")
        self.write("records/current.toml", b"current")
        def discover(root):
            records = {p.relative_to(root).as_posix() for p in (root / "records").glob("*.toml")}
            return {"small": {"art/image.png"}}, records

        with mock.patch.object(self.tool, "_pictorial_gallery_selection", side_effect=discover) as select:
            for relative in ("art/image.png", "records/current.toml", "records/added.toml"):
                with self.subTest(relative=relative), self.assertRaisesRegex(
                    self.tool.ReleaseError, "pictorial selection changed"
                ), self.tool.held_repository_inputs():
                    self.tool.pictorial_gallery_selection()
                    self.write(relative, b"changed")
            self.assertEqual(select.call_count, 6)
            select.reset_mock()
            with self.tool.held_repository_inputs():
                first, sources = self.tool.pictorial_gallery_selection()
                first["small"].clear()
                sources.clear()
                self.assertEqual(self.tool.pictorial_gallery_selection(), discover(self.root))
                self.assertEqual(select.call_count, 1)
            self.assertEqual(select.call_count, 2)

    def test_build_refuses_symlinked_output_root_without_deleting_external_target(
        self,
    ) -> None:
        publications = self.tool.publication_map(self.manifest)
        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory)
            external_site = external / "site"
            external_site.mkdir()
            sentinel = external_site / "must-survive.txt"
            sentinel.write_text("outside the build root\n", encoding="utf-8")
            (self.root / "build").mkdir()
            self.tool.OUTPUT_ROOT.symlink_to(external, target_is_directory=True)

            with self.assertRaises(self.tool.ReleaseError) as failure:
                self.tool.build_site(self.manifest, publications, preview=False)

            self.assertIn("refusing unsafe output path", str(failure.exception))
            self.assertTrue(sentinel.is_file())
            self.assertEqual(
                sentinel.read_text(encoding="utf-8"),
                "outside the build root\n",
            )

    def test_build_rejects_symlinked_or_non_directory_parent_components(self) -> None:
        publications = self.tool.publication_map(self.manifest)
        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory)
            sentinel = external / "must-survive.txt"
            sentinel.write_text("external\n", encoding="utf-8")
            (self.root / "build").symlink_to(external, target_is_directory=True)

            with self.assertRaises(self.tool.ReleaseError) as failure:
                self.tool.build_site(self.manifest, publications, preview=False)

            self.assertIn("is a symlink", str(failure.exception))
            self.assertEqual("external\n", sentinel.read_text(encoding="utf-8"))

        shutil_target = self.root / "build"
        shutil_target.unlink()
        shutil_target.write_text("not a directory\n", encoding="utf-8")
        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.build_site(self.manifest, publications, preview=False)
        self.assertIn("not a directory", str(failure.exception))

    def test_verify_rejects_an_external_path_and_a_symlinked_artifact(self) -> None:
        publications = self.tool.publication_map(self.manifest)
        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory)
            with self.assertRaises(self.tool.ReleaseError) as failure:
                self.tool.verify_output(
                    self.manifest, publications, external, preview=False
                )
            self.assertIn("refusing unsafe verification path", str(failure.exception))

            (self.root / "build/public-alpha").mkdir(parents=True)
            (self.tool.OUTPUT_ROOT / "site").symlink_to(
                external, target_is_directory=True
            )
            with self.assertRaises(self.tool.ReleaseError) as failure:
                self.tool.verify_output(
                    self.manifest,
                    publications,
                    self.tool.OUTPUT_ROOT / "site",
                    preview=False,
                )
            self.assertIn("is a symlink", str(failure.exception))

    def test_verify_never_reads_a_nested_symlink_target(self) -> None:
        publications, output = self.build_verified_artifact()
        artifact = output / "PUBLICATION-MANIFEST.json"

        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory) / "sensitive.json"
            external.write_text('{"must": "not be read"}\n', encoding="utf-8")
            artifact.unlink()
            artifact.symlink_to(external)
            opened_symlinks: list[Path] = []
            original_open = Path.open

            def reject_symlink_open(path: Path, *args, **kwargs):
                if path.is_symlink():
                    opened_symlinks.append(path)
                    raise AssertionError(f"verifier followed artifact symlink: {path}")
                return original_open(path, *args, **kwargs)

            with mock.patch.object(Path, "open", new=reject_symlink_open):
                with self.assertRaises(self.tool.ReleaseError) as failure:
                    self.tool.verify_output(
                        self.manifest,
                        publications,
                        output,
                        preview=False,
                    )

            self.assertIn(
                "artifact contains a symlink: PUBLICATION-MANIFEST.json",
                str(failure.exception),
            )
            self.assertEqual([], opened_symlinks)
            self.assertEqual(
                '{"must": "not be read"}\n',
                external.read_text(encoding="utf-8"),
            )

    def test_verify_rejects_file_swapped_to_symlink_after_topology_scan(self) -> None:
        publications, output = self.build_verified_artifact()
        artifact = output / "PUBLICATION-MANIFEST.json"
        held = output / ".PUBLICATION-MANIFEST.held"
        original_read = self.tool._read_artifact_regular_file
        original_open = os.open
        original_os_read = os.read
        swapped = False
        symlink_open_flags: list[int] = []
        external_reads: list[int] = []

        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory) / "sensitive.json"
            external.write_text('{"must": "not be read"}\n', encoding="utf-8")
            external_identity = external.stat()

            def swap_at_read_boundary(
                parent_fd: int,
                name: str,
                relative: str,
                expected,
            ) -> bytes:
                nonlocal swapped
                if relative == "PUBLICATION-MANIFEST.json" and not swapped:
                    artifact.rename(held)
                    artifact.symlink_to(external)
                    swapped = True
                return original_read(parent_fd, name, relative, expected)

            def guarded_open(path, flags: int, *args, **kwargs):
                dir_fd = kwargs.get("dir_fd")
                if path == artifact.name and dir_fd is not None:
                    candidate = Path(f"/proc/self/fd/{dir_fd}") / artifact.name
                    if candidate.is_symlink():
                        symlink_open_flags.append(flags)
                        if not flags & getattr(os, "O_NOFOLLOW", 0):
                            raise AssertionError(
                                "verifier attempted to follow the swapped artifact symlink"
                            )
                return original_open(path, flags, *args, **kwargs)

            def guarded_read(descriptor: int, size: int) -> bytes:
                if self.tool._same_inode(os.fstat(descriptor), external_identity):
                    external_reads.append(descriptor)
                    raise AssertionError("verifier read the external symlink target")
                return original_os_read(descriptor, size)

            try:
                with mock.patch.object(
                    self.tool,
                    "_read_artifact_regular_file",
                    side_effect=swap_at_read_boundary,
                ), mock.patch.object(os, "open", side_effect=guarded_open), mock.patch.object(
                    os, "read", side_effect=guarded_read
                ):
                    with self.assertRaises(self.tool.ReleaseError) as failure:
                        self.tool.verify_output(
                            self.manifest,
                            publications,
                            output,
                            preview=False,
                        )

                self.assertTrue(swapped)
                self.assertTrue(symlink_open_flags)
                self.assertTrue(
                    all(
                        flags & getattr(os, "O_NOFOLLOW", 0)
                        for flags in symlink_open_flags
                    )
                )
                self.assertEqual([], external_reads)
                self.assertIn(
                    "artifact path changed during verification: PUBLICATION-MANIFEST.json",
                    str(failure.exception),
                )
                self.assertEqual(
                    '{"must": "not be read"}\n',
                    external.read_text(encoding="utf-8"),
                )
            finally:
                if artifact.is_symlink():
                    artifact.unlink()
                if held.exists():
                    held.rename(artifact)

    def test_snapshot_holds_each_directory_once_and_captures_empty_directories(self) -> None:
        source = self.root / "artifact"
        files = {
            "a/b/one.json": b"one", "a/b/two.json": b"two", "a/three.json": b"three"
        }
        for name, data in files.items():
            self.write("artifact/" + name, data)
        (source / "empty").mkdir()
        descriptor = os.open(source, self.tool.DIRECTORY_OPEN_FLAGS)
        self.addCleanup(os.close, descriptor)
        topology = self.tool._scan_artifact_topology(descriptor)
        with mock.patch.object(os, "open", wraps=os.open) as opens:
            with self.tool._capture_artifact_snapshot(descriptor, topology) as snapshot:
                paths = {p.relative_to(snapshot).as_posix() for p in snapshot.rglob("*")}
                self.assertEqual(paths, set(topology))
                self.assertEqual({k: (snapshot / k).read_bytes() for k in files}, files)
                names = [call.args[0] for call in opens.call_args_list]
                for name in ("a", "b", "empty"):
                    self.assertEqual(names.count(name), 1)

    def test_snapshot_rejects_replaced_held_parent_before_accepting_siblings(self) -> None:
        source = self.root / "artifact"
        self.write("artifact/nested/a.json", b"a")
        self.write("artifact/nested/b.json", b"b")
        alternate = self.root / "alternate"
        self.write("alternate/b.json", b"external")
        descriptor = os.open(source, self.tool.DIRECTORY_OPEN_FLAGS)
        self.addCleanup(os.close, descriptor)
        topology = self.tool._scan_artifact_topology(descriptor)
        read = self.tool._read_artifact_regular_file
        captured = {}

        def replace_after_read(parent_fd, name, relative, expected):
            data = read(parent_fd, name, relative, expected)
            captured[relative] = data
            if name == "a.json":
                (source / "nested").rename(self.root / "moved")
                (source / "nested").symlink_to(alternate, target_is_directory=True)
            return data

        with mock.patch.object(
            self.tool, "_read_artifact_regular_file", side_effect=replace_after_read
        ), self.assertRaisesRegex(self.tool.ReleaseError, "artifact path changed during verification: nested"):
            with self.tool._capture_artifact_snapshot(descriptor, topology):
                self.fail("captured a directory replaced during verification")
        self.assertEqual(captured, {"nested/a.json": b"a", "nested/b.json": b"b"})

    def test_cleanup_swap_cannot_redirect_build_deletion_outside_output_root(
        self,
    ) -> None:
        publications = self.tool.publication_map(self.manifest)
        with mock.patch.object(
            self.tool,
            "render_source_page",
            return_value="<!doctype html><title>test</title>\n",
        ):
            output = self.tool.build_site(
                self.manifest, publications, preview=False
            )

        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory)
            sentinel = external / "must-survive.txt"
            sentinel.write_text("outside\n", encoding="utf-8")
            original_remove = self.tool._remove_directory_entry

            swapped_entries: list[tuple[str, str]] = []

            def swap_before_cleanup(
                parent_fd: int,
                name: str,
                expected_fd: int,
                expected_topology: dict,
            ) -> None:
                if "-retired-" not in name:
                    original_remove(
                        parent_fd, name, expected_fd, expected_topology
                    )
                    return
                held = f"{name}.held"
                os.rename(name, held, src_dir_fd=parent_fd, dst_dir_fd=parent_fd)
                os.symlink(
                    external,
                    name,
                    target_is_directory=True,
                    dir_fd=parent_fd,
                )
                swapped_entries.append((name, held))
                original_remove(parent_fd, name, expected_fd, expected_topology)

            try:
                with mock.patch.object(
                    self.tool,
                    "_remove_directory_entry",
                    side_effect=swap_before_cleanup,
                ), mock.patch.object(
                    self.tool,
                    "render_source_page",
                    return_value="<!doctype html><title>test</title>\n",
                ):
                    with self.assertRaises(self.tool.ReleaseError):
                        self.tool.build_site(
                            self.manifest, publications, preview=False
                        )
            finally:
                for name, held in swapped_entries:
                    replacement = self.tool.OUTPUT_ROOT / name
                    if replacement.is_symlink():
                        replacement.unlink()
                    held_path = self.tool.OUTPUT_ROOT / held
                    if held_path.exists():
                        shutil.rmtree(held_path)

            self.assertEqual("outside\n", sentinel.read_text(encoding="utf-8"))
            self.assertTrue(output.is_dir())
            self.assertFalse(output.is_symlink())
            self.assertTrue((output / "PUBLICATION-MANIFEST.json").is_file())
            self.assertEqual(
                self.tool.expected_checksum_text(output),
                (output / "SHA256SUMS").read_text(encoding="utf-8"),
            )

    def test_retired_real_directory_swap_preserves_external_and_canonical_trees(
        self,
    ) -> None:
        publications = self.tool.publication_map(self.manifest)
        with mock.patch.object(
            self.tool,
            "render_source_page",
            return_value="<!doctype html><title>test</title>\n",
        ):
            output = self.tool.build_site(
                self.manifest, publications, preview=False
            )

        original_remove = self.tool._remove_directory_entry
        swapped_entries: list[tuple[str, str]] = []
        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory)
            substitute = external / "substitute"
            substitute.mkdir()
            sentinel = substitute / "must-survive.txt"
            sentinel.write_text("outside\n", encoding="utf-8")

            def swap_before_cleanup(
                parent_fd: int,
                name: str,
                expected_fd: int,
                expected_topology: dict,
            ) -> None:
                if "-retired-" not in name:
                    original_remove(
                        parent_fd, name, expected_fd, expected_topology
                    )
                    return
                held = f"{name}.held"
                os.rename(name, held, src_dir_fd=parent_fd, dst_dir_fd=parent_fd)
                os.rename(
                    substitute,
                    name,
                    src_dir_fd=None,
                    dst_dir_fd=parent_fd,
                )
                swapped_entries.append((name, held))
                original_remove(parent_fd, name, expected_fd, expected_topology)

            try:
                with mock.patch.object(
                    self.tool,
                    "_remove_directory_entry",
                    side_effect=swap_before_cleanup,
                ), mock.patch.object(
                    self.tool,
                    "render_source_page",
                    return_value="<!doctype html><title>test</title>\n",
                ):
                    with self.assertRaises(self.tool.ReleaseError):
                        self.tool.build_site(
                            self.manifest, publications, preview=False
                        )

                self.assertTrue(output.is_dir())
                self.assertFalse(output.is_symlink())
                self.assertTrue((output / "PUBLICATION-MANIFEST.json").is_file())
                self.assertEqual(
                    self.tool.expected_checksum_text(output),
                    (output / "SHA256SUMS").read_text(encoding="utf-8"),
                )
                replacement = self.tool.OUTPUT_ROOT / swapped_entries[0][0]
                self.assertEqual(
                    ["must-survive.txt"],
                    sorted(path.name for path in replacement.iterdir()),
                )
            finally:
                for name, held in swapped_entries:
                    replacement = self.tool.OUTPUT_ROOT / name
                    if replacement.exists():
                        replacement.rename(substitute)
                    held_path = self.tool.OUTPUT_ROOT / held
                    if held_path.exists():
                        shutil.rmtree(held_path)

            self.assertEqual("outside\n", sentinel.read_text(encoding="utf-8"))

    def test_staging_swap_cannot_redirect_build_writes_or_install_a_symlink(
        self,
    ) -> None:
        publications = self.tool.publication_map(self.manifest)
        with mock.patch.object(
            self.tool,
            "render_source_page",
            return_value="<!doctype html><title>test</title>\n",
        ):
            output = self.tool.build_site(
                self.manifest, publications, preview=False
            )

        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory)
            sentinel = external / "must-survive.txt"
            sentinel.write_text("outside\n", encoding="utf-8")
            original_build = self.tool._build_site_contents
            saved: list[Path] = []

            def swap_at_write_boundary(
                manifest: dict,
                mapped: dict,
                preview: bool,
                writer,
            ) -> None:
                lexical = self.tool._descriptor_path(writer.root_fd).resolve()
                held = lexical.with_name(lexical.name + ".held")
                lexical.rename(held)
                lexical.symlink_to(external, target_is_directory=True)
                saved.append(held)
                original_build(manifest, mapped, preview, writer)

            with mock.patch.object(
                self.tool,
                "_build_site_contents",
                side_effect=swap_at_write_boundary,
            ), mock.patch.object(
                self.tool,
                "render_source_page",
                return_value="<!doctype html><title>test</title>\n",
            ):
                with self.assertRaises(self.tool.ReleaseError) as failure:
                    self.tool.build_site(
                        self.manifest, publications, preview=False
                    )

            self.assertIn("changed during cleanup", str(failure.exception))
            self.assertEqual(["must-survive.txt"], sorted(path.name for path in external.iterdir()))
            self.assertEqual("outside\n", sentinel.read_text(encoding="utf-8"))
            self.assertTrue(output.is_dir())
            self.assertFalse(output.is_symlink())
            self.assertTrue(saved and saved[0].is_dir())
            for held in saved:
                lexical = held.with_name(held.name.removesuffix(".held"))
                if lexical.is_symlink():
                    lexical.unlink()
                shutil.rmtree(held)

    def test_nested_staging_symlink_swap_cannot_redirect_a_write(self) -> None:
        publications = self.tool.publication_map(self.manifest)
        with mock.patch.object(
            self.tool,
            "render_source_page",
            return_value="<!doctype html><title>test</title>\n",
        ):
            output = self.tool.build_site(
                self.manifest, publications, preview=False
            )

        original_directory = self.tool.StagingWriter._directory
        swapped: list[tuple[Path, Path]] = []
        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory)
            sentinel = external / "must-survive.txt"
            sentinel.write_text("outside\n", encoding="utf-8")

            def swap_after_mkdir(writer, path):
                descriptor = original_directory(writer, path)
                if path.as_posix() == "assets" and not swapped:
                    stage = self.tool._descriptor_path(writer.root_fd).resolve()
                    nested = stage / "assets"
                    held = stage / "assets.held"
                    nested.rename(held)
                    nested.symlink_to(external, target_is_directory=True)
                    swapped.append((stage, held))
                return descriptor

            try:
                with mock.patch.object(
                    self.tool.StagingWriter,
                    "_directory",
                    new=swap_after_mkdir,
                ), mock.patch.object(
                    self.tool,
                    "render_source_page",
                    return_value="<!doctype html><title>test</title>\n",
                ):
                    with self.assertRaises(self.tool.ReleaseError):
                        self.tool.build_site(
                            self.manifest, publications, preview=False
                        )

                self.assertEqual(
                    ["must-survive.txt"],
                    sorted(path.name for path in external.iterdir()),
                )
                self.assertEqual("outside\n", sentinel.read_text(encoding="utf-8"))
                self.assertTrue(output.is_dir())
                self.assertFalse(output.is_symlink())
            finally:
                for stage, held in swapped:
                    nested = stage / "assets"
                    if nested.is_symlink():
                        nested.unlink()
                    if held.exists():
                        shutil.rmtree(held)
                    if stage.exists():
                        stage.rmdir()

    def test_staging_real_directory_swap_is_not_written_or_deleted(self) -> None:
        publications = self.tool.publication_map(self.manifest)
        with mock.patch.object(
            self.tool,
            "render_source_page",
            return_value="<!doctype html><title>test</title>\n",
        ):
            output = self.tool.build_site(
                self.manifest, publications, preview=False
            )

        original_build = self.tool._build_site_contents
        swapped: list[tuple[Path, Path]] = []
        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory)
            substitute = external / "substitute"
            substitute.mkdir()
            sentinel = substitute / "must-survive.txt"
            sentinel.write_text("outside\n", encoding="utf-8")

            def swap_before_build(manifest, mapped, preview, writer) -> None:
                stage = self.tool._descriptor_path(writer.root_fd).resolve()
                held = stage.with_name(stage.name + ".held")
                stage.rename(held)
                substitute.rename(stage)
                swapped.append((stage, held))
                original_build(manifest, mapped, preview, writer)

            try:
                with mock.patch.object(
                    self.tool,
                    "_build_site_contents",
                    side_effect=swap_before_build,
                ), mock.patch.object(
                    self.tool,
                    "render_source_page",
                    return_value="<!doctype html><title>test</title>\n",
                ):
                    with self.assertRaises(self.tool.ReleaseError):
                        self.tool.build_site(
                            self.manifest, publications, preview=False
                        )

                self.assertTrue(swapped)
                self.assertEqual(
                    ["must-survive.txt"],
                    sorted(path.name for path in swapped[0][0].iterdir()),
                )
                self.assertTrue(output.is_dir())
                self.assertFalse(output.is_symlink())
            finally:
                for stage, held in swapped:
                    if stage.exists():
                        stage.rename(substitute)
                    if held.exists():
                        shutil.rmtree(held)

            self.assertEqual("outside\n", sentinel.read_text(encoding="utf-8"))

    def test_nested_staging_real_directory_swap_is_not_written_or_deleted(
        self,
    ) -> None:
        publications = self.tool.publication_map(self.manifest)
        with mock.patch.object(
            self.tool,
            "render_source_page",
            return_value="<!doctype html><title>test</title>\n",
        ):
            output = self.tool.build_site(
                self.manifest, publications, preview=False
            )

        original_directory = self.tool.StagingWriter._directory
        swapped: list[tuple[Path, Path, Path]] = []
        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory)
            substitute = external / "substitute"
            substitute.mkdir()
            sentinel = substitute / "must-survive.txt"
            sentinel.write_text("outside\n", encoding="utf-8")

            def swap_after_mkdir(writer, path):
                descriptor = original_directory(writer, path)
                if path.as_posix() == "assets" and not swapped:
                    stage = self.tool._descriptor_path(writer.root_fd).resolve()
                    nested = stage / "assets"
                    held = stage / "assets.held"
                    nested.rename(held)
                    substitute.rename(nested)
                    swapped.append((stage, held, nested))
                return descriptor

            try:
                with mock.patch.object(
                    self.tool.StagingWriter,
                    "_directory",
                    new=swap_after_mkdir,
                ), mock.patch.object(
                    self.tool,
                    "render_source_page",
                    return_value="<!doctype html><title>test</title>\n",
                ):
                    with self.assertRaises(self.tool.ReleaseError):
                        self.tool.build_site(
                            self.manifest, publications, preview=False
                        )

                self.assertTrue(swapped)
                self.assertEqual("outside\n", (swapped[0][2] / sentinel.name).read_text(encoding="utf-8"))
                self.assertEqual(
                    ["must-survive.txt"],
                    sorted(path.name for path in swapped[0][2].iterdir()),
                )
                self.assertTrue(output.is_dir())
                self.assertFalse(output.is_symlink())
            finally:
                for stage, held, nested in swapped:
                    if nested.exists():
                        nested.rename(substitute)
                    if held.exists():
                        shutil.rmtree(held)
                    if stage.exists():
                        stage.rmdir()

            self.assertEqual("outside\n", sentinel.read_text(encoding="utf-8"))

    def test_staging_writer_file_descriptors_are_bounded_by_depth(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "staging"
            root.mkdir()
            root_fd = os.open(root, self.tool.DIRECTORY_OPEN_FLAGS)
            try:
                with self.tool.StagingWriter(root_fd) as writer:
                    baseline = len(os.listdir("/proc/self/fd"))
                    peak = baseline
                    for index in range(1100):
                        writer.text(f"wide/d-{index}/value.txt", f"{index}\n")
                        peak = max(peak, len(os.listdir("/proc/self/fd")))
                    writer.checksums()
                    writer.finish()

                    self.assertGreater(len(writer.directories), 1024)
                    self.assertLessEqual(peak - baseline, 8)
            finally:
                os.close(root_fd)

    def test_artifact_scan_does_not_inherit_or_change_the_directory_cursor(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "one.txt").write_text("one\n", encoding="utf-8")
            (root / "nested").mkdir()
            (root / "nested/two.txt").write_text("two\n", encoding="utf-8")
            root_fd = os.open(root, self.tool.DIRECTORY_OPEN_FLAGS)
            try:
                with os.scandir(root_fd) as entries:
                    next(entries)
                    position = os.lseek(root_fd, 0, os.SEEK_CUR)
                self.assertGreater(position, 0)
                os.lseek(root_fd, position, os.SEEK_SET)
                topology = self.tool._scan_artifact_topology(root_fd)
                self.assertEqual({"one.txt", "nested", "nested/two.txt"}, set(topology))
                self.assertEqual(position, os.lseek(root_fd, 0, os.SEEK_CUR))
            finally:
                os.close(root_fd)

    def test_artifact_scan_stays_anchored_when_the_directory_is_replaced(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            root = parent / "staging"
            root.mkdir()
            (root / "held.txt").write_text("held\n", encoding="utf-8")
            root_fd = os.open(root, self.tool.DIRECTORY_OPEN_FLAGS)
            try:
                root.rename(parent / "held")
                root.mkdir()
                (root / "replacement.txt").write_text("replacement\n", encoding="utf-8")
                self.assertEqual({"held.txt"}, set(self.tool._scan_artifact_topology(root_fd)))
            finally:
                os.close(root_fd)

    def test_verify_rejects_target_replaced_after_held_tree_was_checked(self) -> None:
        self.authorize_current_inputs()
        publications = self.tool.validate_manifest(self.manifest)
        output = self.tool.build_site(self.manifest, publications, preview=False)
        original_verify = self.tool._verify_output_contents

        with tempfile.TemporaryDirectory() as external_directory:
            external = Path(external_directory)
            sentinel = external / "must-survive.txt"
            sentinel.write_text("outside\n", encoding="utf-8")
            held = output.with_name("site.held-for-verify")

            def swap_after_open(*arguments) -> None:
                output.rename(held)
                output.symlink_to(external, target_is_directory=True)
                original_verify(*arguments)

            try:
                with mock.patch.object(
                    self.tool,
                    "_verify_output_contents",
                    side_effect=swap_after_open,
                ):
                    with self.assertRaises(self.tool.ReleaseError) as failure:
                        self.tool.verify_output(
                            self.manifest,
                            publications,
                            output,
                            preview=False,
                        )
                self.assertIn("changed during operation", str(failure.exception))
                self.assertEqual("outside\n", sentinel.read_text(encoding="utf-8"))
            finally:
                if output.is_symlink():
                    output.unlink()
                if held.exists():
                    held.rename(output)

    def test_build_rejects_success_if_held_output_parent_was_detached(self) -> None:
        publications = self.tool.publication_map(self.manifest)
        original_build = self.tool._build_site_contents
        moved: list[tuple[Path, Path]] = []

        def detach_parent(
            manifest: dict,
            mapped: dict,
            preview: bool,
            writer,
        ) -> None:
            lexical = self.tool._descriptor_path(writer.root_fd).resolve()
            parent = lexical.parent
            held = parent.with_name(parent.name + ".held")
            parent.rename(held)
            parent.mkdir()
            moved.append((parent, held))
            original_build(manifest, mapped, preview, writer)

        try:
            with mock.patch.object(
                self.tool,
                "_build_site_contents",
                side_effect=detach_parent,
            ), mock.patch.object(
                self.tool,
                "render_source_page",
                return_value="<!doctype html><title>test</title>\n",
            ):
                with self.assertRaises(self.tool.ReleaseError) as failure:
                    self.tool.build_site(
                        self.manifest, publications, preview=False
                    )
            self.assertIn("changed during operation", str(failure.exception))
        finally:
            for parent, held in moved:
                if parent.is_dir():
                    parent.rmdir()
                if held.exists():
                    held.rename(parent)

    def test_build_and_verify_are_explicit_separate_commands(self) -> None:
        publications = self.tool.publication_map(self.manifest)
        output = self.tool.OUTPUT_ROOT / "site"
        with mock.patch.object(self.tool, "load_manifest", return_value=self.manifest):
            with mock.patch.object(
                self.tool, "validate_manifest", return_value=publications
            ):
                with mock.patch.object(
                    self.tool, "build_site", return_value=output
                ) as build_site:
                    with mock.patch.object(self.tool, "verify_output") as verify_output:
                        result, stdout, stderr = self.run_main("build")
        self.assertEqual(result, 0)
        self.assertEqual(stderr, "")
        self.assertIn("not verified", stdout)
        self.assertIn("tools/public-alpha verify", stdout)
        build_site.assert_called_once_with(self.manifest, publications, False)
        verify_output.assert_not_called()

        with mock.patch.object(self.tool, "load_manifest", return_value=self.manifest):
            with mock.patch.object(
                self.tool, "validate_manifest", return_value=publications
            ):
                with mock.patch.object(self.tool, "build_site") as build_site:
                    with mock.patch.object(self.tool, "verify_output") as verify_output:
                        result, stdout, stderr = self.run_main("verify")
        self.assertEqual(result, 0)
        self.assertEqual(stderr, "")
        self.assertIn("verified build/public-alpha/site", stdout)
        build_site.assert_not_called()
        verify_output.assert_called_once_with(
            self.manifest,
            publications,
            self.tool.OUTPUT_ROOT / "site",
            False,
        )


    def mixed_provider_catalog(self) -> str:
        return (
            "# Test shelf\n\n"
            "| Publication | Focus |\n"
            "| --- | --- |\n"
            "| **[Work](../pdf/gpt/work.pdf)** · "
            "[Claude edition](../pdf/claude/work.pdf) | Focus text. |\n"
        )

    def test_mixed_provider_row_degrades_unreleased_edition_to_em_dash(self) -> None:
        filtered = self.tool.filter_catalog(
            "library/test.md", self.mixed_provider_catalog(), {("gpt", "work")}
        )

        self.assertIn("[Work](../pdf/gpt/work.pdf)", filtered)
        self.assertNotIn("pdf/claude", filtered)
        self.assertIn("—", filtered)
        self.assertIn("Focus text.", filtered)

    def test_mixed_provider_row_keeps_every_released_edition(self) -> None:
        filtered = self.tool.filter_catalog(
            "library/test.md",
            self.mixed_provider_catalog(),
            {("gpt", "work"), ("claude", "work")},
        )

        self.assertIn("[Work](../pdf/gpt/work.pdf)", filtered)
        self.assertIn("[Claude edition](../pdf/claude/work.pdf)", filtered)
        self.assertNotIn("—", filtered)

    def read_link_catalog(self) -> str:
        return (
            "# Test shelf\n\n"
            "| Publication | ChatGPT | Claude | Focus |\n"
            "| --- | --- | --- | --- |\n"
            "| **Work** | [PDF](../pdf/gpt/work.pdf) · [Read](../web/gpt/work.html) | "
            "[PDF](../pdf/claude/work.pdf) · [Read](../web/claude/work.html) | "
            "Focus text. |\n"
        )

    def test_excluded_edition_degrades_its_pdf_and_read_links_to_one_dash(self) -> None:
        filtered = self.tool.filter_catalog(
            "library/test.md", self.read_link_catalog(), {("gpt", "work")}
        )

        self.assertIn("[Read](../web/gpt/work.html)", filtered)
        self.assertNotIn("web/claude", filtered)
        self.assertNotIn("pdf/claude", filtered)
        self.assertIn("| — |", filtered)
        self.assertNotIn("— · —", filtered)

    def test_read_links_do_not_change_catalog_occurrence_counting(self) -> None:
        (self.root / "library/test.md").write_text(
            self.read_link_catalog(), encoding="utf-8"
        )

        occurrences, multi_pdf_lines, _, _, _ = self.tool.catalog_occurrences(
            "gpt", ["gpt", "claude"]
        )

        self.assertEqual(occurrences[("gpt", "work")], ["library/test.md"])
        self.assertEqual(occurrences[("claude", "work")], ["library/test.md"])
        self.assertEqual(len(multi_pdf_lines), 1)
        self.assertEqual(
            multi_pdf_lines[0][1], [("gpt", "work"), ("claude", "work")]
        )

    def test_row_with_no_released_edition_is_dropped(self) -> None:
        filtered = self.tool.filter_catalog(
            "library/test.md", self.mixed_provider_catalog(), set()
        )

        self.assertNotIn("pdf/gpt", filtered)
        self.assertNotIn("pdf/claude", filtered)
        self.assertIn("No publications from this section are included", filtered)

    def test_catalog_link_to_undeclared_provider_is_rejected(self) -> None:
        with (self.root / "library/test.md").open("a", encoding="utf-8") as stream:
            stream.write("\n[Other edition](../pdf/other/work.pdf)\n")
        self.authorize_current_inputs()

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)

        self.assertIn(
            "library/test.md: catalog references undeclared provider edition "
            "pdf/other/work.pdf",
            str(failure.exception),
        )

    def test_mixed_status_row_survives_with_em_dash_for_held_claude_edition(self) -> None:
        self.write(
            "library/test.md",
            "# Test shelf\n\n"
            "[Work](../pdf/gpt/work.pdf) · "
            "[Claude edition](../pdf/claude/work.pdf)\n".encode(),
        )
        self.add_claude_publication("work", "hold")
        self.authorize_current_inputs()

        publications = self.tool.validate_manifest(self.manifest)
        included = self.tool.included_publications(publications, False)
        self.assertEqual(set(included), {("gpt", "work")})

        catalog = (self.root / "library/test.md").read_text(encoding="utf-8")
        filtered = self.tool.filter_catalog("library/test.md", catalog, set(included))
        self.assertIn("[Work](../pdf/gpt/work.pdf)", filtered)
        self.assertNotIn("pdf/claude", filtered)
        self.assertIn("—", filtered)

    def test_released_claude_edition_validates_and_enters_the_artifact(self) -> None:
        self.write(
            "library/test.md",
            "# Test shelf\n\n"
            "[Work](../pdf/gpt/work.pdf) · "
            "[Claude edition](../pdf/claude/work.pdf)\n".encode(),
        )
        self.add_claude_publication("work", "release")
        self.authorize_current_inputs()

        publications = self.tool.validate_manifest(self.manifest)
        included = self.tool.included_publications(publications, False)
        self.assertEqual(set(included), {("gpt", "work"), ("claude", "work")})

        artifact = self.tool.artifact_manifest_data(self.manifest, included, False)
        entries = {entry["id"]: entry["reader"] for entry in artifact["publications"]}
        self.assertEqual(
            entries,
            {"work": "web/gpt/work.html", "claude:work": "web/claude/work.html"},
        )
        expected_files = self.tool.expected_artifact_files(
            self.manifest,
            included,
            False,
            self.tool.artifact_authorization(self.manifest, included),
        )
        self.assertIn("web/gpt/work.html", expected_files)
        self.assertIn("web/claude/work.html", expected_files)
        self.assertFalse(any(path.endswith(".pdf") for path in expected_files))

    def test_provider_readers_keep_distinct_routes_and_identities(self) -> None:
        self.write("library/test.md", self.mixed_provider_catalog().encode())
        self.add_claude_publication("work", "release")
        self.authorize_current_inputs()
        publications = self.tool.validate_manifest(self.manifest)
        output = self.tool.build_site(self.manifest, publications, preview=False)
        self.tool.verify_output(self.manifest, publications, output, preview=False)
        artifact = json.loads((output / "PUBLICATION-MANIFEST.json").read_text())
        links = self.tool.parsed_html(output / "library/test.html").links
        readers = {entry["reader"] for entry in artifact["publications"]}
        self.assertEqual(readers, {"web/gpt/work.html", "web/claude/work.html"})
        for reader in readers:
            self.assertTrue((output / reader).is_file())
            self.assertIn("../" + reader, links)
        self.assertFalse(list(output.rglob("*.pdf")))

    def test_public_pdf_filename_distinguishes_every_identity(self) -> None:
        paths = [("gpt", "faith/work"), ("gpt", "law/work"), ("claude", "faith/work")]
        names = [Path(self.tool.public_pdf_path(provider, leaf)).name for provider, leaf in paths]
        self.assertEqual(len(set(names)), 3)
        self.assertEqual(names, [Path(self.tool.public_pdf_path(*path)).name for path in paths])

    def test_old_local_pdf_bytes_do_not_change_source_first_publication(self) -> None:
        publications, output = self.build_verified_artifact()
        reader = output / "web/gpt/work.html"
        original = reader.read_bytes()
        self.write("pdf/gpt/work.pdf", b"new revision\n")
        output = self.tool.build_site(self.manifest, publications, preview=False)
        self.tool.verify_output(self.manifest, publications, output, preview=False)
        self.assertEqual(reader.read_bytes(), original)
        self.assertFalse(list(output.rglob("*.pdf")))
        self.assertIn("../web/gpt/work.html", self.tool.parsed_html(output / "library/test.html").links)

    def test_public_pdf_links_preserve_queries_fragments_and_subpath_portability(self) -> None:
        alias = self.tool.public_pdf_path("gpt", "work")
        self.assertEqual(
            self.tool.source_to_output(
                "web/gpt/work.md", "web/gpt/work.html", "../../pdf/gpt/work.pdf?download=1#page=3",
                {("gpt", "work")},
            ),
            "work.html?download=1#page=3",
        )
        html_text = (
            '<a href="../pdf/gpt/work.pdf?x=1&amp;y=2#page=3">PDF</a>'
            '<a href="https://example.org/work.pdf">External</a>'
        )
        rewritten = self.tool.rewrite_pdf_hrefs(
            html_text, "library/test.html", {"pdf/gpt/work.pdf": alias}
        )
        self.assertIn(f'href="../{alias}?x=1&amp;y=2#page=3"', rewritten)
        self.assertIn('href="https://example.org/work.pdf"', rewritten)

    def test_browser_catalogue_projects_full_and_companion_pdfs_only(self) -> None:
        self.write("pdf/gpt/work-synthesis.pdf", b"companion bytes\n")
        aliases = self.tool.publication_routes([("gpt", "work"), ("gpt", "work-synthesis")])
        corpus = {"works": [{"leaf": "work", "editions": [{
            "provider": "gpt", "pdf": "pdf/gpt/work.pdf", "web": "web/gpt/work.html",
            "also": [{"kind": "synthesis", "pdf": "pdf/gpt/work-synthesis.pdf"},
                     {"kind": "homily", "pdf": None, "pdf_absent": "not published"}],
        }]}]}
        relative = "src/web/data/structure/documents/corpus.json"
        original = json.dumps(corpus).encode()
        self.write(relative, original)
        projected = json.loads(self.tool.projected_document_catalogue(
            "browse/structure/documents/corpus.json", self.root / relative, aliases
        ))
        edition = projected["works"][0]["editions"][0]
        self.assertNotIn("pdf", edition)
        self.assertEqual(edition["targets"]["print"], "print/gpt/work.html")
        self.assertEqual(edition["also"][0]["targets"]["print"], "print/gpt/work-synthesis.html")
        self.assertEqual(edition["also"][1], corpus["works"][0]["editions"][0]["also"][1])
        self.assertEqual(edition["web"], "web/gpt/work.html")
        self.assertEqual((self.root / relative).read_bytes(), original)

    def test_verifier_rejects_changed_alias_even_with_fresh_checksums(self) -> None:
        publications, output = self.build_verified_artifact()
        (output / "web/gpt/work.html").write_text("wrong source reader\n")
        self.tool.write_checksums(output)
        with self.assertRaisesRegex(self.tool.ReleaseError, "print landing does not match"):
            self.tool.verify_output(self.manifest, publications, output, preview=False)

    def test_verifier_rejects_old_pdf_link_outside_owning_catalogue(self) -> None:
        publications, output = self.build_verified_artifact()
        index = output / "index.html"
        index.write_text(index.read_text() + '<a href="pdf/gpt/work.pdf#page=2">PDF</a>')
        self.tool.write_checksums(output)
        with self.assertRaisesRegex(self.tool.ReleaseError, "filename-cache-unsafe canonical URL"):
            self.tool.verify_output(self.manifest, publications, output, preview=False)

    def test_reading_plan_pdf_links_route_to_their_reader(self) -> None:
        canonical = "pdf/reading-plans/narrative-spine-story-douay-rheims.pdf"
        reader = "reading-plans/narrative-spine-story-douay-rheims.html"
        with mock.patch.object(self.tool, "source_reader_routes", return_value={canonical: reader}):
            self.assertEqual(
                self.tool.source_to_output(
                    "README.md", "index.html", canonical + "#page=4", {("gpt", "work")}
                ),
                reader + "#page=4",
            )

    def test_ark_editions_share_one_catalog_row_and_keep_their_titles(self) -> None:
        catalog = (REPOSITORY_ROOT / "library/mariology.md").read_text(
            encoding="utf-8"
        )
        rows = [
            line
            for line in catalog.splitlines()
            if "theology/mariology/ark-of-the-covenant.pdf" in line
        ]

        self.assertEqual(len(rows), 1)
        row = rows[0]
        gpt_link = (
            "[*The Ark and the Mother of the Lord: The Journey of the Covenant "
            "Presence*](../pdf/gpt/theology/mariology/ark-of-the-covenant.pdf)"
        )
        claude_link = (
            "[*The Ark of the Covenant: From Sinai to the Woman Clothed with the "
            "Sun*](../pdf/claude/theology/mariology/ark-of-the-covenant.pdf)"
        )
        self.assertEqual(row.count(gpt_link), 1)
        self.assertEqual(row.count(claude_link), 1)

        gpt_pdf = (
            REPOSITORY_ROOT
            / "src/gpt/theology/mariology/ark-of-the-covenant/main.tex"
        )
        claude_pdf = (
            REPOSITORY_ROOT
            / "src/claude/theology/mariology/ark-of-the-covenant/main.tex"
        )
        self.assertNotEqual(
            gpt_pdf.read_bytes(),
            claude_pdf.read_bytes(),
        )

    def test_released_claude_edition_requires_catalog_link(self) -> None:
        self.add_claude_publication("work", "release")
        self.authorize_current_inputs()

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.validate_manifest(self.manifest)

        self.assertIn(
            "claude:work: expected one catalog link, found 0",
            str(failure.exception),
        )

    def test_held_claude_edition_with_installed_pdf_may_stay_unlinked(self) -> None:
        self.add_claude_publication("work", "hold")
        self.authorize_current_inputs()

        publications = self.tool.validate_manifest(self.manifest)

        self.assertEqual(publications[("claude", "work")]["status"], "hold")

    def test_legacy_expected_counts_do_not_gate_discovered_publications(self) -> None:
        self.authorize_current_inputs()
        self.manifest["expected_counts"] = {"providers": {"gpt": 5}}

        publications = self.tool.validate_manifest(self.manifest)

        self.assertEqual({("gpt", "work")}, set(publications))

    def test_publication_naming_undeclared_provider_is_rejected(self) -> None:
        self.manifest["publications"].append(
            {
                "id": "other:work",
                "status": "hold",
                "catalog": "library/test.md",
                "gates": [],
                "approval": None,
            }
        )

        with self.assertRaises(self.tool.ReleaseError) as failure:
            self.tool.publication_map(self.manifest)

        self.assertIn(
            "names an undeclared provider: 'other:work'",
            str(failure.exception),
        )


    # --- The papal readers the encyclicals catalogue links ------------------

    PAPAL_LATIN = "pdf/papal-documents/1891-05-15--papal.leo-xiii.rerum-novarum--la--0123456789abcdef.pdf"
    PAPAL_ENGLISH = "pdf/papal-documents/1891-05-15--papal.leo-xiii.rerum-novarum--en--fedcba9876543210.pdf"
    PAPAL_UNLINKED = "pdf/papal-documents/1832-08-15--papal.gregory-xvi.mirari-vos--la--00112233445566aa.pdf"

    def papal_document(self, identity: str, language: str, pdf: str, data: bytes) -> dict:
        return {
            "id": identity, "language": language, "pdf": pdf,
            "pdf_sha256": digest(data), "pages": 3, "bytes": len(data),
            "review": {"status": "PASS"},
            "source": {"rights_status": "public-domain"},
        }

    def make_encyclicals_fixture(self) -> dict:
        """A served data root, every entrance page, and two linked readers of three installed."""
        self.write_json("src/web/data/bibles.json", {
            "bibles": [{"id": "offered", "numbering": "vulgate"}],
        })
        self.write("src/sources/bibles/offered/chapters/Ps/1.json", b"{}\n")
        self.write("src/web/browser/shared/browser-core.js", b"// shared\n")
        for entrance in self.tool.WEB_BROWSER_ENTRANCES:
            self.write(
                f"src/web/browser/{entrance}/index.html",
                (
                    '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
                    f"<title>{entrance}</title>"
                    f'<link rel="stylesheet" href="{entrance}.css"></head>'
                    f'<body class="{entrance}-page"><main id="reading">'
                    '<p class="lede">A reading page fixture with a lede long enough '
                    "to describe it in a link preview.</p></main>"
                    f'<script src="{entrance}.js"></script></body></html>\n'
                ).encode(),
            )
            self.write(f"src/web/browser/{entrance}/{entrance}.css", b"/* fixture */\n")
            self.write(f"src/web/browser/{entrance}/{entrance}.js", b"// fixture\n")
        payloads = {
            self.PAPAL_LATIN: b"%PDF-1.7 latin reader\n",
            self.PAPAL_ENGLISH: b"%PDF-1.7 english reader\n",
            self.PAPAL_UNLINKED: b"%PDF-1.7 installed and not linked\n",
        }
        for path, data in payloads.items():
            self.write(path, data)
        release = {
            "schema": "triptych-papal-release/v1",
            "documents": [
                self.papal_document("papal.leo-xiii.rerum-novarum", "la",
                                    self.PAPAL_LATIN, payloads[self.PAPAL_LATIN]),
                self.papal_document("papal.leo-xiii.rerum-novarum", "en",
                                    self.PAPAL_ENGLISH, payloads[self.PAPAL_ENGLISH]),
                self.papal_document("papal.gregory-xvi.mirari-vos", "la",
                                    self.PAPAL_UNLINKED, payloads[self.PAPAL_UNLINKED]),
            ],
            "obsolete": [],
        }
        self.write_json("release/papal-documents.json", release)

        def reader(document: dict, extent: str) -> dict:
            return {
                "language": document["language"], "release_id": document["id"],
                "pdf": document["pdf"], "pdf_sha256": document["pdf_sha256"],
                "pages": document["pages"], "witness": "Acta Sanctae Sedis 23",
                "extent": extent,
            }

        catalogue = {
            "schema": "triptych-encyclicals-browser/v2",
            "encyclicals": [
                {
                    "id": "papal.leo-xiii.rerum-novarum", "title": "Rerum novarum",
                    "readers": [reader(release["documents"][0], "complete"),
                                reader(release["documents"][1], "fragment")],
                    "english_routes": [],
                    "links": {"vatican": "https://www.vatican.va/rerum.html"},
                    "no_local_text_reason": None,
                },
                {
                    "id": "papal.pius-xii.humani-generis", "title": "Humani generis",
                    "readers": [], "links": {"vatican": None},
                    "english_routes": [{
                        "url": "https://www.vatican.va/humani-generis-en.html",
                        "label": "Holy See English text", "language": "en",
                        "extent": "complete", "authority": "official",
                        "checked_on": "2026-10-30",
                        "source_index_url": "https://www.vatican.va/encyclicals.html",
                        "verification_note": "English body and closing checked.",
                    }],
                    "no_local_text_reason": "Published after 1930: protected text not offered",
                },
            ],
        }
        self.write_json("src/web/data/encyclicals/index.json", catalogue)
        texts = {}
        for document in release["documents"]:
            relative = f"src/sources/test-papal/{document['id']}-{document['language']}.txt"
            self.write(relative, f"Received {document['language']} source words.\n".encode())
            texts[document["pdf"]] = relative

        # The public-generator tests exercise its admitted source-page contract.
        # Exact source selection/rights/receipt validation is independently
        # exercised against real records by test_print_catalog.py.
        def source_pages():
            current = json.loads((self.root / "src/web/data/encyclicals/index.json").read_text())
            pages = {}
            for row in current["encyclicals"]:
                for reader in row["readers"]:
                    legacy = reader["pdf"]
                    relative = f"papal-documents/{Path(legacy).stem}.html"
                    text = (self.root / texts[legacy]).read_text()
                    pages[relative] = {
                        "title": row["title"], "html": f"<h1>{html.escape(row['title'])}</h1><p>{html.escape(text)}</p>",
                        "legacy_pdf": legacy,
                        "source_paths": ["src/web/data/encyclicals/index.json", "release/papal-documents.json", texts[legacy]],
                    }
            return pages
        self.tool.source_print_pages = source_pages
        return {"release": release, "catalogue": catalogue, "payloads": payloads, "texts": texts}

    def rewrite_encyclicals(self, fixture: dict, change) -> None:
        catalogue = json.loads(json.dumps(fixture["catalogue"]))
        change(catalogue)
        self.write_json("src/web/data/encyclicals/index.json", catalogue)

    def test_papal_reader_pdfs_are_never_site_sources(self) -> None:
        self.make_encyclicals_fixture()

        recognized = self.tool.site_source_paths()
        self.assertNotIn(self.PAPAL_LATIN, recognized)
        self.assertNotIn(self.PAPAL_ENGLISH, recognized)
        self.assertIn("release/papal-documents.json", recognized)
        self.assertIn("src/web/data/encyclicals/index.json", recognized)
        self.assertIn("src/web/browser/encyclicals/index.html", recognized)
        self.assertNotIn(self.PAPAL_UNLINKED, recognized)

    def test_served_encyclicals_catalogue_links_only_public_aliases(self) -> None:
        fixture = self.make_encyclicals_fixture()
        aliases = self.tool.source_reader_routes()
        relative = "browse/encyclicals/index.json"
        source = self.root / "src/web/data/encyclicals/index.json"
        original = source.read_bytes()

        projected = json.loads(self.tool.projected_web_data(relative, source, aliases))

        links = [reader["reader"] for row in projected["encyclicals"] for reader in row["readers"]]
        self.assertEqual([aliases[self.PAPAL_LATIN], aliases[self.PAPAL_ENGLISH]], links)
        # External English access stays metadata; it adds no PDF alias and its
        # route is preserved while only installed source-reader paths change.
        self.assertEqual(fixture["catalogue"]["encyclicals"][1]["english_routes"],
                         projected["encyclicals"][1]["english_routes"])
        self.assertEqual(source.read_bytes(), original)
        self.assertIsNone(
            self.tool.projected_encyclicals_catalogue("browse/other.json", source, aliases)
        )
        unadmitted = dict(aliases)
        del unadmitted[self.PAPAL_ENGLISH]
        with self.assertRaisesRegex(self.tool.ReleaseError, "has no public alias"):
            self.tool.projected_web_data(relative, source, unadmitted)
        self.assertEqual(fixture["catalogue"], json.loads(original))

    def test_artifact_serves_linked_papal_readers_and_refuses_any_other(self) -> None:
        self.make_encyclicals_fixture()
        publications, output = self.build_verified_artifact()
        aliases = self.tool.source_reader_routes()
        papal = sorted(
            path.relative_to(output).as_posix()
            for path in (output / "papal-documents").iterdir()
        )
        self.assertEqual(
            sorted([aliases[self.PAPAL_LATIN], aliases[self.PAPAL_ENGLISH]]),
            papal,
        )
        self.assertFalse(list(output.rglob("*.pdf")))
        served = json.loads((output / "browse/encyclicals/index.json").read_text())
        self.assertNotIn(self.PAPAL_LATIN, json.dumps(served))
        self.assertIn(aliases[self.PAPAL_LATIN], json.dumps(served))

        # An installed reader the catalogue does not link, planted in the artifact.
        planted = output / self.PAPAL_UNLINKED
        planted.parent.mkdir(parents=True)
        planted.write_bytes((self.root / self.PAPAL_UNLINKED).read_bytes())
        self.tool.write_checksums(output)
        with self.assertRaisesRegex(self.tool.ReleaseError, "artifact PDF mismatch") as failure:
            self.tool.verify_output(self.manifest, publications, output, preview=False)
        self.assertIn(self.PAPAL_UNLINKED, str(failure.exception))
        planted.unlink()

        for served_path, expected in ((aliases[self.PAPAL_LATIN], "source reader does not match its canonical text"),):
            with self.subTest(served=served_path):
                artifact = output / served_path
                approved = artifact.read_bytes()
                artifact.write_bytes(b"<p>Substituted source words.</p>\n")
                self.tool.write_checksums(output)
                with self.assertRaisesRegex(self.tool.ReleaseError, expected):
                    self.tool.verify_output(self.manifest, publications, output, preview=False)
                artifact.write_bytes(approved)
        self.tool.write_checksums(output)
        self.tool.verify_output(self.manifest, publications, output, preview=False)

    def test_unlinking_a_papal_reader_removes_it_from_recognized_site_sources(self) -> None:
        fixture = self.make_encyclicals_fixture()
        self.authorize_current_inputs()
        self.assertIn(fixture["texts"][self.PAPAL_ENGLISH], self.tool.site_source_paths(self.manifest))

        def unlink_english(catalogue: dict) -> None:
            catalogue["encyclicals"][0]["readers"].pop()

        self.rewrite_encyclicals(fixture, unlink_english)
        self.assertNotIn(fixture["texts"][self.PAPAL_ENGLISH], self.tool.site_source_paths(self.manifest))

    def test_mark_catalogue_tables_distinguishes_wide_postconciliar_ids_from_short_1962_ids(self) -> None:
        wide_table = (
            "<table><thead><tr><th>ID</th><th>Celebration</th><th>ChatGPT</th><th>Claude</th><th>Gemini</th></tr></thead>"
            "<tbody><tr><td>PC-R01</td><td><strong>Presentation of the Lord</strong></td><td>Planned</td><td>Planned</td><td>Planned</td></tr></tbody></table>"
        )
        short_table = (
            "<table><thead><tr><th>ID</th><th>Sunday</th><th>ChatGPT</th><th>Claude</th><th>Gemini</th></tr></thead>"
            "<tbody><tr><td>01</td><td><strong>First Sunday of Advent</strong></td><td>Planned</td><td>Planned</td><td>Planned</td></tr></tbody></table>"
        )
        marked_wide = self.tool.mark_catalogue_tables(wide_table)
        marked_short = self.tool.mark_catalogue_tables(short_table)
        self.assertIn('class="catalogue-table catalogue-details-3 catalogue-table-id catalogue-propers catalogue-propers-3 catalogue-propers-id catalogue-propers-id-wide"', marked_wide)
        self.assertIn('class="catalogue-table catalogue-details-3 catalogue-table-id catalogue-propers catalogue-propers-3 catalogue-propers-id"', marked_short)
        self.assertNotIn("catalogue-propers-id-wide", marked_short)
        css = (Path(__file__).resolve().parents[2] / "release/public-alpha/assets/site.css").read_text(encoding="utf-8")
        self.assertIn(".catalogue-propers tbody tr > td[data-label]", css)
        self.assertIn(".propers-cycle-bar", css)
        self.assertIn(".catalogue-table-handbooks tbody tr > td[data-label]", css)
        self.assertIn(".section-white .native-print-actions .native-print-actions__download", css)

    def test_page_shares_provider_read_across_shell_and_languages_only_for_that_render(self):
        self.tool.PAGE_MAP["es/README.md"] = "es/index.html"
        route = "print/bibles/work.html"
        page = {"title": "Title", "html": "<h1>Title</h1>"}
        with self.tool.held_repository_inputs(), mock.patch.object(
            self.tool, "_manifest_text", wraps=self.tool._manifest_text
        ) as read:
            self.tool.render_print_page(route, page, False, {})
            self.assertEqual(read.call_count, 1)
            self.tool.MANIFEST_PATH.write_text("{")
            with self.assertRaisesRegex(self.tool.ReleaseError, "Cannot read"):
                self.tool.render_print_page(route, page, False, {})
            self.assertEqual(read.call_count, 2)

    def test_catalogue_link_inventories_are_local_to_each_rewrite(self):
        route = "web/gpt/work.html"
        links = "[Read](../web/gpt/work.html)\n[PDF](../pdf/gpt/work.pdf)\n"
        self.write("src/web/data/bibles.json", b"{}")
        with (mock.patch.object(self.tool, "web_browser_pages", return_value={}) as browser,
              mock.patch.object(self.tool, "publication_reader_routes", side_effect=[{route}, set()]) as readers):
            def rewrite():
                return self.tool.rewrite_links("library/test.md", "library/test.html", links, {("gpt", "work")})
            self.assertEqual(rewrite().count(route), 2)
            self.assertEqual(rewrite().count("print/gpt/work.html"), 2)
            self.assertEqual(browser.call_count, 2)
            self.assertEqual(readers.call_count, 2)

    def test_print_page_loads_reader_stylesheet_before_native_print_stylesheet(self) -> None:
        page = {
            "title": "Print edition",
            "html": '<article class="native-print-landing"><h1>Title</h1></article>',
            "head_extra": '<link rel="stylesheet" href="../../shared/native-print.css">',
            "body_extra": '<script src="../../shared/native-print.js" defer></script>',
        }
        reader_head = '<link rel="stylesheet" href="../../shared/publication-reader.css">'
        with (
            mock.patch.object(
                self.tool, "publication_reader_shell",
                return_value=(page["html"], reader_head, '<script src="../../shared/publication-reader.js" defer></script>'),
            ),
            mock.patch.object(self.tool, "wrap_in_layout", return_value="<html>ok</html>") as wrap,
        ):
            self.tool.render_print_page("print/gpt/work.html", page, False, {})
        head_extra = wrap.call_args.kwargs["head_extra"]
        self.assertLess(head_extra.index("publication-reader.css"), head_extra.index("native-print.css"))

    def test_verify_links_rejects_duplicate_html_ids(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            (output / "index.html").write_text(
                '<!doctype html><html><body><a id="dup"></a><h2 id="dup">Heading</h2></body></html>',
                encoding="utf-8",
            )
            errors = self.tool.verify_links(output)
        self.assertEqual(errors, ["index.html: duplicate HTML id attribute: dup"])

    def test_day_catalog_links_require_a_published_bible_and_prayer_language_for_every_missal(self) -> None:
        from _gzip_packs import write_gzip_json

        fragment = "bible=torres-amat&orations=es"
        calendars = ("roman-1962", "postconciliar")
        self.write("site/liturgy/day.html", b'<main id="reader-document"></main>')
        self.write("site/liturgy/index.html", b"<main></main>")
        self.write_json("site/browse/bibles.json", {"bibles": [{"id": "torres-amat", "language": "es"}]})
        self.write_json("site/browse/structure/rubrics/index.json",
                        {"calendars": [{"calendar": calendar} for calendar in calendars]})
        missals = [{"id": calendar, "reader_file": f"structure/propers/reader/{calendar}.json.gz"}
                   for calendar in calendars]
        self.write_json("site/browse/structure/propers/index.json", {"missals": missals})
        for row in missals:
            write_gzip_json(self.root / "site/browse" / row["reader_file"],
                            {"coverage": {"languages": [{"lang": "en"}, {"lang": "es"}]}})

        valid = f"liturgy/day.html#{fragment}"
        for page, prefix in (("es/README.md", "../"), ("es/library/liturgy.md", "../../")):
            self.assertIn(f"[Misal de hoy]({prefix}{valid})", (REPOSITORY_ROOT / page).read_text(encoding="utf-8"))
        rejected = [valid.replace("torres-amat", "unpublished"), valid.replace("=es", "=en"),
                    valid + "&orations=es", valid + "&extra=1", f"liturgy/index.html#{fragment}"]
        self.write("site/index.html", "".join(f'<a href="{html.escape(href)}">Mass</a>'
                                             for href in [valid, *rejected]).encode())
        errors = self.tool.verify_links(self.root / "site")
        self.assertCountEqual(errors, [f"index.html: missing fragment target: {href}" for href in rejected])
        write_gzip_json(self.root / "site/browse" / missals[1]["reader_file"],
                        {"coverage": {"languages": [{"lang": "en"}]}})
        self.assertIn(f"index.html: missing fragment target: {valid}", self.tool.verify_links(self.root / "site"))

    def test_proper_search_allows_only_ordered_language_coverage(self) -> None:
        from _reader_publication_products import _tool
        payload = _tool(REPOSITORY_ROOT, "mass-propers").search_structure({
            "calendar": "roman-1962", "edition": "1962 Missal", "edition_short": "1962",
            "masses": [{"key": "easter", "name": "Easter", "kind": "temporal", "propers": []}],
        })
        coverage = payload["rows"][0]["coverage"]
        self.assertEqual([entry["lang"] for entry in coverage["languages"]], ["la", "en", "es"])
        self.tool.validate_proper_search_payload(payload, "search", "roman-1962")
        entry = coverage["languages"][0]
        for codes in (("la", "en"), ("la", "es", "en"), ("la", "en", "fr"), ("la", "en", "es", "es")):
            coverage["languages"] = [dict(entry, lang=language) for language in codes]
            with self.subTest(codes=codes), self.assertRaisesRegex(self.tool.ReleaseError, "coverage.languages"):
                self.tool.validate_proper_search_payload(payload, "search", "roman-1962")

    def test_comparative_liturgy_routes_to_faith_shelf_and_white_section(self) -> None:
        for route in (
            "web/gpt/liturgy/roman-rite/comparative/two-missals-one-sacrifice.md",
            "print/claude/liturgy/roman-rite/comparative/two-missals-one-sacrifice.html",
        ):
            self.assertEqual(self.tool.liturgical_section(route), "white")
            self.assertEqual(self.tool.reader_shelf(route), ("Faith", "library/faith.html"))

    def test_catalogue_table_markings_cover_handbooks_guide_and_absent_statuses(self) -> None:
        handbook = (
            "<table><thead><tr><th>Season and opening</th><th>ChatGPT</th><th>Claude</th><th>Gemini</th><th>Focus</th></tr></thead>"
            "<tbody><tr><td><strong>Advent</strong></td><td><a href=\"a.html\">Advent</a></td><td>Planned</td>"
            "<td>Planned with Easter Sunday</td><td>Focus text</td></tr>"
            "<tr><td><strong>Other</strong></td><td>Unresolved</td><td>—</td><td>Planned</td><td>More</td></tr></tbody></table>"
        )
        marked = self.tool.mark_catalogue_tables(handbook)
        self.assertIn("catalogue-table-handbooks", marked)
        self.assertIn('data-label="ChatGPT"', marked)
        self.assertIn(
            'class="catalogue-absent" data-label="Claude"><span class="planned-tag">Planned</span></td>',
            marked,
        )
        self.assertIn(
            'class="catalogue-absent" data-label="Gemini"><span class="catalogue-absent-text">'
            '<span class="planned-tag">Planned</span> with Easter Sunday</span></td>',
            marked,
        )
        self.assertIn('class="catalogue-absent" data-label="ChatGPT">Unresolved</td>', marked)
        guide_table = (
            "<table><thead><tr><th>ID</th><th>Guide</th><th>ChatGPT</th><th>Claude</th><th>Gemini</th></tr></thead>"
            "<tbody><tr><td>M01</td><td><strong>The Nuptial Mass</strong></td><td><a href=\"m.html\">Full</a></td><td>—</td><td>—</td></tr></tbody></table>"
        )
        self.assertIn("catalogue-propers-id", self.tool.mark_catalogue_tables(guide_table))

    def test_liturgy_portal_has_its_own_social_description_and_todays_missal_link(self) -> None:
        liturgy_md = (REPOSITORY_ROOT / "library/liturgy.md").read_text(encoding="utf-8")
        self.assertIn("[Today’s Missal](../liturgy/day.html)", liturgy_md)
        import markdown
        rendered = markdown.markdown(liturgy_md, extensions=self.tool.MARKDOWN_EXTENSIONS, output_format="html5")
        desc = self.tool.social_description(rendered, "")
        self.assertIn("1962 and postconciliar Roman rites", desc)
        self.assertNotIn("Eucharistic Books Through History", desc)

    def test_propers_table_emits_cycle_bar_hoisting_mass_lines_and_seasons(self) -> None:
        table = (
            "<table><thead><tr><th>Sunday</th><th>ChatGPT</th><th>Claude</th><th>Gemini</th></tr></thead>"
            "<tbody>"
            "<tr><td><strong>First Sunday of Advent</strong></td>"
            "<td>Year B: <a href=\"../web/gpt/propers/pc-s01-year-b.html\">Study</a> · "
            "<a href=\"../web/gpt/propers/pc-s01-year-b-synthesis.html\">Synthesis</a></td>"
            "<td>Year B: <a href=\"../web/claude/propers/pc-s01-year-b.html\">Study</a></td>"
            "<td>Planned</td></tr>"
            "<tr><td><strong>Nativity of the Lord</strong></td>"
            "<td>Years A, B, and C<br>Vigil · <a href=\"../web/gpt/propers/pc-s05-abc-vigil.html\">Study</a>"
            "<br>Day · <a href=\"../web/gpt/propers/pc-s05-abc-day.html\">Study</a></td>"
            "<td>Planned</td>"
            "<td>Years A, B, and C<br>Vigil · <a href=\"../web/gemini/propers/pc-s05-abc-vigil.html\">Study</a></td></tr>"
            "<tr><td><strong>Eighteenth Sunday in Ordinary Time</strong></td>"
            "<td>Year A: <a href=\"../web/gpt/propers/pc-s44-year-a.html\">Study</a>"
            "<br>Year B: <a href=\"../web/gpt/propers/pc-s44-year-b.html\">Study</a>"
            "<br>Year C: <a href=\"../web/gpt/propers/pc-s44-year-c.html\">Study</a></td>"
            "<td>Planned</td><td>Planned</td></tr>"
            "<tr><td><strong>First Sunday of Lent</strong></td><td>Planned</td><td>Planned</td><td>Planned</td></tr>"
            "</tbody></table>"
        )
        marked = self.tool.mark_catalogue_tables(table, "en-US", "library/novus-ordo-liturgy.md")
        self.assertIn('data-propers-cycle-bar hidden', marked)
        self.assertIn('data-cycle-count="all">3<', marked)
        self.assertIn('data-cycle-count="A">2<', marked)
        self.assertIn('data-cycle-count="B">3<', marked)
        self.assertIn('data-cycle-count="C">2<', marked)
        self.assertIn('data-row-cycle="B"', marked)
        self.assertIn('data-row-cycle="abc"', marked)
        self.assertIn('<span class="catalogue-row-cycle">Years A–C</span>', marked)
        self.assertIn('<span class="catalogue-mass-label">Vigil</span>', marked)
        self.assertIn('class="catalogue-row-absent" data-propers-absent="true"', marked)
        # Mixed-cycle row (18th OT) does not hoist a single row-level cycle badge.
        ot18_row = next(line for line in marked.splitlines() if "Eighteenth Sunday" in line)
        self.assertNotIn("catalogue-row-uniform-cycle", ot18_row)
        self.assertIn('data-cycles="A B C"', ot18_row)

    def test_propers_table_adds_season_dividers_on_canonical_rite_catalogs(self) -> None:
        import markdown
        for rel, tag, expected_seasons in (
            ("library/novus-ordo-liturgy.md", "en-US", 6),
            ("es/library/novus-ordo-liturgy.md", "es-US", 6),
            ("library/traditional-latin-mass.md", "en-US", 8),
            ("es/library/traditional-latin-mass.md", "es-US", 8),
        ):
            with self.subTest(rel=rel):
                md_text = (REPOSITORY_ROOT / rel).read_text(encoding="utf-8")
                rendered = markdown.markdown(md_text, extensions=self.tool.MARKDOWN_EXTENSIONS, output_format="html5")
                marked = self.tool.mark_catalogue_tables(rendered, tag, rel)
                self.assertEqual(marked.count('class="catalogue-season"'), expected_seasons)
                if tag != "en-US":
                    marked = self.tool.mark_planned_tags(marked, tag)
                tds = re.findall(r"<td\b[^>]*>.*?</td>", marked, re.DOTALL)
                token = self.tool.site_strings(tag)["planned"]
                # Every Planned/Previsto absent cell renders `.planned-tag` without
                # the misleading cross-language note, and no bare status word leaks.
                self.assertEqual(
                    [td for td in tds if "catalogue-absent" in td and "planned-tag__note" in td],
                    [],
                )
                planned_absent = [td for td in tds if "catalogue-absent" in td and token in td]
                self.assertTrue(planned_absent)
                self.assertTrue(all('class="planned-tag"' in td for td in planned_absent))
                self.assertEqual(
                    [
                        td for td in tds
                        if re.search(
                            r"(?<![\w-])" + re.escape(token) + r"(?![\w-])",
                            re.sub(r'<span class="planned-tag">.*?</span>(?:</span>)?', "", td, flags=re.DOTALL),
                        )
                    ],
                    [],
                )
                if "traditional-latin-mass" in rel:
                    self.assertIn('<div class="catalogue-provider-links">', marked)

    def test_catalogue_document_link_uses_concise_study_label_for_propers(self) -> None:
        leaf = "liturgy/roman-rite/1962/propers/temporal/01-first-sunday-of-advent"
        fake_records = {
            ("gpt", leaf): ({"kind": "proper-1962"}, {"role": "canonical"}),
            ("gpt", leaf + "-synthesis"): ({"kind": "proper-1962"}, {"role": "synthesis"}),
            ("gpt", leaf + "-homily"): ({"kind": "proper-1962"}, {"role": "homily"}),
        }
        with mock.patch.object(self.tool, "publication_source_records", return_value=fake_records):
            self.assertEqual(
                self.tool.catalogue_document_link("Full Study Guide", f"../web/gpt/{leaf}.html", f"../web/gpt/{leaf}.html", "en-US"),
                f"[Study](../web/gpt/{leaf}.html)",
            )
            self.assertEqual(
                self.tool.catalogue_document_link("Synthesis", f"../web/gpt/{leaf}-synthesis.html", f"../web/gpt/{leaf}-synthesis.html", "en-US"),
                f"[Synthesis](../web/gpt/{leaf}-synthesis.html)",
            )
            es_leaf = "liturgy/roman-rite/1962/es-us/propers/temporal/01-first-sunday-of-advent"
            fake_records[("gpt", es_leaf)] = ({"kind": "proper-1962"}, {"role": "canonical"})
            self.assertEqual(
                self.tool.catalogue_document_link("Estudio completo", f"../../web/gpt/{es_leaf}.html", f"../../web/gpt/{es_leaf}.html", "es-US"),
                f"[Estudio](../../web/gpt/{es_leaf}.html)",
            )


if __name__ == "__main__":
    unittest.main()
