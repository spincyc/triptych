"""Three-edition ownership and staged structural checks, with legacy isolation."""
from __future__ import annotations

import contextlib
import copy
import importlib.machinery
import importlib.util
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _proper_components as components
import _corpus


def load(name):
    loader = importlib.machinery.SourceFileLoader(name.replace("-", "_"), str(ROOT / "tools" / name))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    loader.exec_module(module)
    return module


def fixture(root: Path):
    provider = root / "src/gpt"
    leaf = provider / "proper"
    leaf.mkdir(parents=True)
    (leaf / "research").mkdir()
    elements = ["introit", "collect", "gospel", "communion"]
    data = dict(schema=2, record_type="proper-components", document="proper", calendar="roman-1962",
                entrypoint="main.tex", synthesis_entrypoint="synthesis.tex",
                homily_entrypoint="homily.tex", appointed_text_completeness="complete",
                element_keys=elements,
                outputs=dict(research="proper", synthesis="proper-synthesis", homily="proper-homily",
                             web="proper", canonical_label="Full PDF", synthesis_label="Synthesis PDF",
                             homily_label="Homily PDF"), components=[], lanes=[])
    for key, kind, modes in (
        ("appointed", "appointed-text", ["research"]),
        ("treatment", "proper-treatment", ["research"]),
        ("augustine", "interpretive-lane", ["research"]),
        ("gregory", "interpretive-lane", ["research"]),
        ("integrated", "integrated-commentary", ["synthesis"]),
        ("sermon", "homily", ["homily"]),
        ("terminal", "terminal-apparatus", list(components.MODES)),
    ):
        data["components"].append(dict(key=key, kind=kind, path=key + ".tex", modes=modes,
                                       element_keys=list(elements), references=[], depends_on=[]))
        (leaf / (key + ".tex")).write_text("Substantive fixture text.\n")
    for key in ("augustine", "gregory"):
        data["lanes"].append(dict(key=key, authors=[key.title(), "Thomas Aquinas"],
                                  sources=["research/sources.md"],
                                  senses=sorted(components.SENSES), element_keys=list(elements),
                                  component_keys=[key]))
    (leaf / "research/sources.md").write_text("Checked loci in source records.\n")
    (leaf / "generation-metadata.tex").write_text("Fixture provenance.\n")
    for mode, name in components.ENTRYPOINTS.items():
        body = "\\hypersetup{pdftitle={" + mode + "}}\n\\begin{document}\n"
        body += "".join("\\input{proper/" + item["path"] + "}\n"
                        for item in data["components"] if mode in item["modes"])
        body += "\\input{proper/generation-metadata}\n\\end{document}\n"
        (leaf / name).write_text(body)
    return data, leaf / components.MANIFEST, provider


def save(data, path):
    lines = []
    for key, value in data.items():
        if key not in {"outputs", "components", "lanes"}:
            lines.append(f"{key} = {json.dumps(value)}")
    lines.append("[outputs]")
    lines.extend(f"{key} = {json.dumps(value)}" for key, value in data["outputs"].items())
    for kind in ("components", "lanes"):
        for item in data[kind]:
            lines.append(f"[[{kind}]]")
            lines.extend(f"{key} = {json.dumps(value)}" for key, value in item.items())
    path.write_text("\n".join(lines) + "\n")


# A registered proper genre path. Since publication.toml discovery replaced the
# main.tex/proper-components.toml walk, only a leaf the document-schema
# registry classifies is a publication, and its outputs are discovered from
# its typed declaration.
PUBLISHED_DOCUMENT = "liturgy/roman-rite/1962/propers/temporal/proper"


def published(data, path, provider, document: str = PUBLISHED_DOCUMENT) -> Path:
    """Move the fixture leaf to a registered genre path and declare it."""
    import _document_schema as schema

    leaf = provider / document
    leaf.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(path.parent, leaf)
    data = copy.deepcopy(data)
    data["document"] = document
    for mode, suffix in (("research", ""), ("synthesis", "-synthesis"), ("homily", "-homily")):
        data["outputs"][mode] = document + suffix
    data["outputs"]["web"] = document
    for entry in leaf.glob("*.tex"):
        entry.write_text(entry.read_text().replace("proper/", document + "/"))
    save(data, leaf / components.MANIFEST)
    (leaf / "publication.toml").write_text(
        schema.dumps_manifest(schema.adapter_manifest(provider.parent.parent, leaf)))
    return leaf


class ProperV2Tests(unittest.TestCase):
    def setUp(self):
        (ROOT / ".scratch/components").mkdir(parents=True, exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(dir=ROOT / ".scratch/components")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.data, self.path, self.provider = fixture(self.root)
        save(self.data, self.path)

    def audit(self, **kwargs):
        components.audit_v2(self.data, self.path, self.provider, **kwargs)

    def test_complete_three_edition_graph(self):
        self.audit()

    def test_reference_only_retains_all_outputs_and_accepts_locator_content(self):
        self.data["appointed_text_completeness"] = "reference-only"
        self.data["outputs"]["canonical_label"] = "Research PDF"
        (self.path.parent / "appointed.tex").write_text(
            "Appointed elements: identified edition, page and passage locators.\n")
        save(self.data, self.path)
        self.audit()
        self.assertEqual(components.outputs(self.data)["web"], "proper")
        self.assertEqual(components.companion_owner(self.provider, "proper-homily"),
                         (self.path.parent, self.path.parent / "homily.tex"))

    def test_each_completeness_mode_keeps_its_label(self):
        for completeness, label in (("complete", "Full PDF"),
                                    ("rights-limited", "Research PDF"),
                                    ("reference-only", "Research PDF")):
            with self.subTest(completeness=completeness):
                self.data["appointed_text_completeness"] = completeness
                self.data["outputs"]["canonical_label"] = label
                self.audit()
                self.data["outputs"]["canonical_label"] = (
                    "Research PDF" if label == "Full PDF" else "Full PDF")
                with self.assertRaisesRegex(ValueError, "canonical_label"):
                    self.audit()

    def test_reference_only_still_requires_appointed_component_and_every_element(self):
        self.data["appointed_text_completeness"] = "reference-only"
        self.data["outputs"]["canonical_label"] = "Research PDF"
        appointed = self.data["components"][0]
        appointed["element_keys"].pop()
        with self.assertRaisesRegex(ValueError, "appointed-text must declare coverage"):
            self.audit()
        self.data["components"].remove(appointed)
        with self.assertRaisesRegex(ValueError, "exactly one appointed-text"):
            self.audit()

    def test_schema_one_outputs_keep_the_original_modes(self):
        self.data["schema"] = 1
        self.data["outputs"].pop("homily")
        self.data["outputs"].pop("homily_label")
        for completeness, label in (("complete", "Full PDF"), ("rights-limited", "Research PDF")):
            self.data["appointed_text_completeness"] = completeness
            self.data["outputs"]["canonical_label"] = label
            components.outputs(self.data)
        self.data["appointed_text_completeness"] = "reference-only"
        with self.assertRaisesRegex(ValueError, "appointed_text_completeness"):
            components.outputs(self.data)

    def test_postconciliar_standalone_audit_keeps_the_original_modes(self):
        document = ("liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
                    "propers/temporal/pc-s51-twenty-fifth-sunday-in-ordinary-time-year-a")
        self.data.update(document=document, calendar="postconciliar")
        for mode in (*components.MODES, "web"):
            self.data["outputs"][mode] = (
                document if mode in {"research", "web"} else f"{document}-{mode}")
        path = self.provider / document / components.MANIFEST
        path.parent.mkdir(parents=True)
        for completeness, label in (("complete", "Full PDF"), ("rights-limited", "Research PDF")):
            with self.subTest(completeness=completeness):
                self.data["appointed_text_completeness"] = completeness
                self.data["outputs"]["canonical_label"] = label
                components.outputs(self.data)
                components.audit_v2(self.data, path, self.provider, phase="scope")
        self.data["appointed_text_completeness"] = "reference-only"
        with self.assertRaisesRegex(ValueError, "appointed_text_completeness"):
            components.outputs(self.data)
        with self.assertRaisesRegex(ValueError, "appointed_text_completeness"):
            components.audit_v2(self.data, path, self.provider, phase="scope")

    def test_reference_only_outputs_require_an_explicit_valid_1962_calendar(self):
        self.data["appointed_text_completeness"] = "reference-only"
        self.data["outputs"]["canonical_label"] = "Research PDF"
        for calendar in (None, "roman-1962-typo"):
            with self.subTest(calendar=calendar):
                self.data.pop("calendar", None)
                if calendar is not None:
                    self.data["calendar"] = calendar
                with self.assertRaisesRegex(ValueError, "appointed_text_completeness"):
                    components.outputs(self.data)

    def test_calendar_identity_is_required(self):
        self.data.pop("calendar")
        with self.assertRaisesRegex(ValueError, "calendar"):
            self.audit(phase="scope")

    def test_opposite_calendar_content_is_refused_in_both_directions(self):
        families = ("1962/propers/temporal/leaf", "postconciliar/en-us-2011/propers/temporal/leaf")
        for own, other in (families, families[::-1]):
            with self.subTest(own=own):
                leaf = self.provider / "liturgy/roman-rite" / own
                target = self.provider / "liturgy/roman-rite" / other / "shared.tex"
                leaf.mkdir(parents=True, exist_ok=True)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("Separate calendar text.\n")
                entry = leaf / "main.tex"
                entry.write_text("\\input{" + target.relative_to(self.provider).as_posix() + "}\n")
                with self.assertRaisesRegex(ValueError, "calendar/proper boundary"):
                    components.include_graph(entry, leaf, self.provider)

    def test_postconciliar_locale_content_cannot_cross(self):
        leaf = self.provider / "liturgy/roman-rite/postconciliar/en-us-2011/propers/temporal/leaf"
        target = self.provider / "liturgy/roman-rite/postconciliar/en-gb-2011/propers/shared/text.tex"
        leaf.mkdir(parents=True)
        target.parent.mkdir(parents=True)
        target.write_text("Other territorial book.\n")
        entry = leaf / "main.tex"
        entry.write_text("\\input{" + target.relative_to(self.provider).as_posix() + "}\n")
        with self.assertRaisesRegex(ValueError, "edition/locale boundary"):
            components.include_graph(entry, leaf, self.provider)

    def test_five_complete_distinct_lanes_are_accepted(self):
        research = self.path.parent / "main.tex"
        for key in ("ambrose", "chrysostom", "bede"):
            component = copy.deepcopy(self.data["components"][2])
            component.update(key=key, path=key + ".tex")
            self.data["components"].append(component)
            lane = copy.deepcopy(self.data["lanes"][0])
            lane.update(key=key, authors=[key.title(), "Thomas Aquinas"], component_keys=[key])
            self.data["lanes"].append(lane)
            (self.path.parent / (key + ".tex")).write_text("Whole-proper fixture lane.\n")
            research.write_text(research.read_text() + "\\input{proper/" + key + "}\n")
        self.audit()

    def test_lane_count_boundaries(self):
        for count in (0, 1, 6):
            with self.subTest(count=count):
                data = copy.deepcopy(self.data)
                data["lanes"] = (data["lanes"] * 3)[:count]
                with self.assertRaisesRegex(ValueError, "2–5"):
                    components.audit_v2(data, self.path, self.provider)

    def test_each_lane_requires_every_sense_and_element(self):
        for field in ("senses", "element_keys"):
            data = copy.deepcopy(self.data)
            data["lanes"][0][field].pop()
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "four senses|every element"):
                components.audit_v2(data, self.path, self.provider)

    def test_lane_requires_authors_and_sources(self):
        for field in ("authors", "sources"):
            data = copy.deepcopy(self.data)
            data["lanes"][0][field] = []
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, field):
                components.audit_v2(data, self.path, self.provider)

    def test_each_lane_requires_two_distinct_authors(self):
        for authors in (["Augustine"], ["Augustine", " augustine "]):
            self.data["lanes"][0]["authors"] = authors
            with self.subTest(authors=authors), self.assertRaisesRegex(ValueError, "two distinct authors"):
                self.audit()

    def test_lane_component_binding_is_unique(self):
        self.data["lanes"][1]["component_keys"] = ["augustine"]
        with self.assertRaisesRegex(ValueError, "distinct research"):
            self.audit()

    def test_missing_homily_is_only_allowed_before_its_content_stage(self):
        (self.path.parent / "homily.tex").unlink()
        (self.path.parent / "sermon.tex").unlink()
        self.audit(phase="scope")
        self.audit(edition="research")
        with self.assertRaisesRegex(ValueError, "homily_entrypoint"):
            self.audit()

    def test_missing_lane_source_fails_content(self):
        (self.path.parent / "research/sources.md").unlink()
        with self.assertRaisesRegex(ValueError, "source"):
            self.audit()

    def test_lane_sources_have_one_research_owner(self):
        outside = self.path.parent / "sources.md"
        outside.write_text("Duplicate audit outside its owner.\n")
        self.data["lanes"][0]["sources"] = ["sources.md"]
        with self.assertRaisesRegex(ValueError, "owned beneath research"):
            self.audit()

    def test_no_output_can_escape_or_create_a_second_web_identity(self):
        for key, value in (("homily", "../stolen"), ("web", "proper-homily")):
            data = copy.deepcopy(self.data)
            data["outputs"][key] = value
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "outputs"):
                components.audit_v2(data, self.path, self.provider)

    def test_symlink_escape_is_refused(self):
        outside = self.root / "outside.tex"
        outside.write_text("Unowned content.")
        fragment = self.path.parent / "sermon.tex"
        fragment.unlink()
        fragment.symlink_to(outside)
        with self.assertRaisesRegex(ValueError, "inside the canonical leaf"):
            self.audit()

    def test_missing_and_cross_mode_includes_are_refused(self):
        entry = self.path.parent / "homily.tex"
        original = entry.read_text()
        for text in (original.replace("\\input{proper/sermon.tex}", ""),
                     original + "\\input{proper/appointed.tex}\n"):
            entry.write_text(text)
            with self.assertRaisesRegex(ValueError, "include graph"):
                self.audit()

    def test_conditional_and_cyclic_includes_are_refused(self):
        fragment = self.path.parent / "sermon.tex"
        for text in ("\\iffalse\\input{proper/sermon}\\fi", "\\input{proper/sermon}",
                     "\\newcommand{\\Unused}{\\input{proper/sermon}}"):
            fragment.write_text(text)
            with self.assertRaisesRegex(ValueError, "unconditional|cycle"):
                self.audit()

    def test_undeclared_local_fragment_cannot_bypass_modes(self):
        extra = self.path.parent / "extra.tex"
        extra.write_text("Unregistered sermon text.\n")
        entry = self.path.parent / "homily.tex"
        entry.write_text(entry.read_text() + "\\input{proper/extra}\n")
        with self.assertRaisesRegex(ValueError, "undeclared local"):
            self.audit()

    def test_missing_include_is_not_confused_with_an_empty_graph(self):
        entry = self.path.parent / "homily.tex"
        entry.write_text(entry.read_text() + "\\input{proper/missing}\n")
        with self.assertRaisesRegex(ValueError, "missing include"):
            self.audit()

    def test_homily_cannot_become_a_second_editable_leaf(self):
        (self.provider / "proper-homily").mkdir()
        with self.assertRaisesRegex(ValueError, "second editable leaf"):
            self.audit(phase="scope")

    def test_artifacts_requires_every_pdf(self):
        build = self.root / "review-pdfs"
        build.mkdir()
        for name in ("proper", "proper-synthesis"):
            (build / f"{name}.pdf").write_bytes(b"%PDF-1.7\nfixture")
        with self.assertRaisesRegex(ValueError, "homily output"):
            self.audit(phase="artifacts", build_root=build)
        (build / "proper-homily.pdf").write_bytes(b"%PDF-1.7\nfixture")
        self.audit(phase="artifacts", build_root=build)

    def test_v2_aux_needs_no_legacy_page_markers(self):
        aux = self.root / "empty.aux"
        aux.write_text("No fixed pagination.\n")
        result = subprocess.run([str(ROOT / "tools/check-proper-components"), "--root", str(self.root),
                                 "--document", "proper", "--aux", str(aux)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_homily_metadata_resolves_one_canonical_owner(self):
        checker = load("check-generation-metadata")
        source = checker.resolve_source(self.provider, "proper-homily")
        self.assertEqual(source.leaf, self.path.parent)
        self.assertEqual(source.entry.name, "homily.tex")
        checker.validate_provenance_input(source)
        source.entry.write_text(source.entry.read_text() + "\\input{proper/generation-metadata}\n")
        with self.assertRaisesRegex(ValueError, "exactly once"):
            checker.validate_provenance_input(source)

    def test_catalogue_carries_homily_as_third_issue(self):
        import _document_schema as schema

        leaf = published(self.data, self.path, self.provider)
        [publication] = schema.discover(self.root)
        self.assertEqual(publication["source_dir"], leaf.relative_to(self.root).as_posix())
        issues = _corpus._issues_of(publication, False, self.root)
        self.assertEqual([issue.kind for issue in issues], ["full", "synthesis", "homily"])
        self.assertEqual(issues[-1].title.text, "homily")

    def test_publication_discovery_and_owner(self):
        leaf = published(self.data, self.path, self.provider)
        public = load("public-alpha")
        with mock.patch.object(public, "ROOT", self.root):
            self.assertEqual(public.discover_source_ids("gpt"),
                             {PUBLISHED_DOCUMENT, PUBLISHED_DOCUMENT + "-synthesis",
                              PUBLISHED_DOCUMENT + "-homily"})
            # Each output is owned by its own entrypoint in the one canonical leaf.
            self.assertEqual(public.publication_source_path("gpt", PUBLISHED_DOCUMENT + "-homily"),
                             leaf / "homily.tex")

    def test_make_discovers_and_builds_homily_from_canonical_owner(self):
        shutil.copy2(ROOT / "Makefile", self.root / "Makefile")
        for directory in ("tools", "scripts"):
            (self.root / directory).mkdir()
        for name in ("_proper_components.py", "_tooling.py"):
            shutil.copy2(ROOT / "scripts" / name, self.root / "scripts" / name)
        shutil.copy2(ROOT / "tools/check-proper-components", self.root / "tools/check-proper-components")
        launcher = self.root / "tools/tpt"
        launcher.write_text('#!/usr/bin/env python3\nimport os, sys\nos.execv("./tools/" + sys.argv[1], sys.argv[1:])\n')
        launcher.chmod(0o755)
        result = subprocess.run(["make", "-n", "build/gpt/proper-homily.pdf"], cwd=self.root,
                                 capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("proper/homily.tex", result.stdout)
        self.assertIn("--pdf 'proper-homily'", result.stdout)
        listed = subprocess.run(["make", "-s", "list"], cwd=self.root, capture_output=True, text=True)
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertIn("proper-homily", listed.stdout)


REGISTRY = """schema = "triptych-author-standing/v1"
record_type = "author-standing"
audited_on = "2026-09-22"
""" + "".join(
    f"""
[[persons]]
id = "{pid}"
name = "{name}"
names = {names}
died = "unknown"
standing = "{standing}"
standing_basis = "Fixture."
basis_sources = ["https://example.org/{pid}"]
confession = "Catholic"
"""
    for pid, name, names, standing in (
        ("augustine", "Augustine of Hippo", '["Augustine", "Augustine of Hippo"]', "father"),
        ("thomas-aquinas", "Thomas Aquinas", '["Thomas Aquinas"]', "doctor"),
        ("gregory-the-great", "Gregory the Great", '["Gregory", "Gregory the Great"]', "father"),
        ("ildefonso-schuster", "Ildefonso Schuster", '["Ildefonso Schuster"]', "blessed"),
        ("another-blessed", "Another Blessed", '["Another Blessed"]', "blessed"),
        ("rupert-of-deutz", "Rupert of Deutz", '["Rupert of Deutz"]', "ecclesiastical-writer"),
    )
)


class AuthorityContractTests(unittest.TestCase):
    """Decision D1 of 2026-09-22, checked only for a manifest that opts in."""

    def setUp(self):
        (ROOT / ".scratch/components").mkdir(parents=True, exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(dir=ROOT / ".scratch/components")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.data, self.path, self.provider = fixture(self.root)
        self.registry = self.root / components.AUTHORITY_REGISTRY
        self.registry.parent.mkdir(parents=True)
        self.registry.write_text(REGISTRY)

    def opt_in(self, *carrying):
        data = copy.deepcopy(self.data)
        data["authority_contract"] = components.AUTHORITY_CONTRACT
        for lane in data["lanes"]:
            lane["authors"] = sorted(set(lane["authors"]) | set(carrying[0] if carrying else ()))
            lane["carrying_authors"] = list(carrying[0]) if carrying else list(lane["authors"])
        save(data, self.path)
        return data

    def audit(self, data, **kwargs):
        components.audit_v2(data, self.path, self.provider, **kwargs)

    def test_a_father_and_a_doctor_carry_a_reading(self):
        self.audit(self.opt_in(["Augustine", "Thomas Aquinas"]))

    def test_one_of_the_blessed_may_carry_beside_a_father(self):
        self.audit(self.opt_in(["Ildefonso Schuster", "Augustine"]))

    def test_an_ecclesiastical_writer_may_not_carry(self):
        with self.assertRaisesRegex(ValueError, "only a Father, a canonized saint or one of the Blessed"):
            self.audit(self.opt_in(["Augustine", "Rupert of Deutz"]))

    def test_two_of_the_blessed_need_a_father_or_saint(self):
        with self.assertRaisesRegex(ValueError, "requires a Father or a canonized saint"):
            self.audit(self.opt_in(["Ildefonso Schuster", "Another Blessed"]))

    def test_one_person_under_two_names_counts_once(self):
        with self.assertRaisesRegex(ValueError, "two distinct carrying authors"):
            self.audit(self.opt_in(["Augustine", "Augustine of Hippo"]))

    def test_a_name_the_registry_lacks_is_refused(self):
        with self.assertRaisesRegex(ValueError, "has no author-standing row"):
            self.audit(self.opt_in(["Augustine", "Origen"]))

    def test_a_carrying_author_must_be_among_the_authors(self):
        data = self.opt_in(["Augustine", "Thomas Aquinas"])
        data["lanes"][0]["carrying_authors"] = ["Augustine", "Gregory the Great"]
        with self.assertRaisesRegex(ValueError, "is not among its authors"):
            self.audit(data)

    def test_a_lane_without_carrying_authors_is_refused(self):
        data = self.opt_in(["Augustine", "Thomas Aquinas"])
        del data["lanes"][1]["carrying_authors"]
        with self.assertRaisesRegex(ValueError, "carrying_authors"):
            self.audit(data)

    def test_a_missing_registry_is_refused(self):
        self.registry.unlink()
        with self.assertRaisesRegex(ValueError, "requires the author-standing registry"):
            self.audit(self.opt_in(["Augustine", "Thomas Aquinas"]))

    def test_an_unknown_contract_is_refused(self):
        data = self.opt_in(["Augustine", "Thomas Aquinas"])
        data["authority_contract"] = "authority-standing-v0"
        with self.assertRaisesRegex(ValueError, "authority_contract must be"):
            self.audit(data)

    def test_requiring_the_contract_refuses_a_manifest_without_it(self):
        with self.assertRaisesRegex(ValueError, "authority_contract must be"):
            self.audit(self.data, require_authority=True)

    def test_the_default_path_never_consults_standing(self):
        # No contract declared: the audit runs exactly as before, the registry
        # is never read, lanes may name any authors, and nothing new is imported.
        self.registry.unlink()
        data = copy.deepcopy(self.data)
        data["lanes"][0]["authors"] = ["Rupert of Deutz", "William Durandus"]
        data["lanes"][0]["carrying_authors"] = ["Rupert of Deutz"]
        save(data, self.path)
        with mock.patch.object(components, "authority_lanes", side_effect=AssertionError("consulted")):
            for phase in ("scope", "content"):
                self.audit(data, phase=phase)

    def test_the_default_path_still_refuses_what_it_refused(self):
        data = copy.deepcopy(self.data)
        data["lanes"][0]["authors"] = ["Augustine", "augustine"]
        with self.assertRaisesRegex(ValueError, "at least two distinct authors"):
            self.audit(data)

    def test_the_tracked_registry_resolves_every_published_lane_author(self):
        import tomllib
        import _standing

        registry = _standing.Registry(ROOT)
        for manifest in sorted(ROOT.glob("src/*/liturgy/**/proper-components.toml")):
            for lane in tomllib.loads(manifest.read_text()).get("lanes", []):
                for author in lane["authors"]:
                    self.assertIsNotNone(registry.for_name(author), f"{manifest}: {author}")


class AuthorityGateTests(unittest.TestCase):
    """proper-study v7 makes the contract mandatory at the gates that read the manifest."""

    def setUp(self):
        (ROOT / ".scratch/components").mkdir(parents=True, exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(dir=ROOT / ".scratch/components")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.data, self.path, self.provider = fixture(self.root)
        registry = self.root / components.AUTHORITY_REGISTRY
        registry.parent.mkdir(parents=True)
        registry.write_text(REGISTRY)
        # The gate shells out to the real component checker, pointed at this root.
        (self.root / "tools").symlink_to(ROOT / "tools")
        save(self.data, self.path)

    def comply(self, carrying):
        self.data["authority_contract"] = components.AUTHORITY_CONTRACT
        for lane in self.data["lanes"]:
            lane["authors"] = sorted(set(lane["authors"]) | set(carrying))
            lane["carrying_authors"] = list(carrying)
        save(self.data, self.path)

    def gate(self, *flags):
        """The study-preflight command line, run through the real argument parser."""
        import _proper_study as study

        argv = ["_proper_study.py", "check", "--root", str(self.root), "--provider", "gpt",
                "--document", "proper", "--phase", "content", "--edition", "research", *flags]
        errors = io.StringIO()
        with mock.patch.object(study, "scope"), mock.patch.object(sys, "argv", argv), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(errors):
            return study.main(), errors.getvalue()

    def test_a_manifest_without_the_contract_fails_the_gate(self):
        code, errors = self.gate("--require-authority")
        self.assertEqual(code, 1)
        self.assertIn("authority_contract must be", errors)

    def test_a_manifest_without_the_coverage_pin_fails_the_gate(self):
        code, errors = self.gate("--require-coverage")
        self.assertEqual(code, 1)
        self.assertIn("coverage_contract must be", errors)

    def test_without_the_flag_a_historical_manifest_still_passes(self):
        self.assertEqual(self.gate(), (0, ""))

    def test_a_compliant_manifest_passes_the_gate(self):
        self.comply(["Augustine", "Thomas Aquinas"])
        self.assertEqual(self.gate("--require-authority"), (0, ""))

    def test_the_gate_tests_standing_and_not_only_the_declaration(self):
        self.comply(["Augustine", "Rupert of Deutz"])
        code, errors = self.gate("--require-authority")
        self.assertEqual(code, 1)
        self.assertIn("only a Father, a canonized saint or one of the Blessed", errors)

    def test_every_gate_after_the_manifest_exists_requires_the_contract(self):
        """`author-study` writes the manifest, so research preflight cannot require it.

        The proposal of 2026-09-22 put the flag on `research-preflight`; a new
        leaf has no `proper-components.toml` there, and the research phase never
        reads one, so the requirement starts at `study-preflight`, and the gate that
        closes the source phase repeats it.
        """
        pipeline = json.loads((ROOT / "workflows/pipelines/proper-study.json").read_text())
        self.assertGreaterEqual(pipeline["version"], 7)
        checks = {check["command"].split("--phase ")[1].split()[0] + ":" + stage["id"]: check["command"]
                  for stage in pipeline["stages"] for check in stage.get("checks", [])
                  if "scripts/_proper_study.py check" in check["command"]}
        for flag in ("--require-authority", "--require-coverage"):
            required = {key for key, command in checks.items() if flag in command}
            self.assertEqual(required, {"content:study-preflight", "content:synthesis-preflight",
                                        "content:homily-preflight", "artifacts:source-gates"}, flag)
        order = [stage["id"] for stage in pipeline["stages"]]
        self.assertLess(order.index("author-study"), order.index("study-preflight"))
        self.assertLess(order.index("research-preflight"), order.index("author-study"))


class CoverageContractTests(ProperV2Tests):
    """`argued-elements-v1`: lanes and companions declare what they use."""

    def setUp(self):
        super().setUp()
        self.data["coverage_contract"] = components.COVERAGE_CONTRACT

    def chronology(self, **names):
        (self.path.parent / "research/chronology.toml").write_text("".join(
            f"[[elements]]\nkey = {json.dumps(key)}\nname = {json.dumps(name)}\n"
            for key, name in names.items()))

    def declare(self, *elements, lane=0):
        self.data["lanes"][lane]["element_keys"] = list(elements)
        key = self.data["lanes"][lane]["key"]
        next(item for item in self.data["components"]
             if item["key"] == key)["element_keys"] = list(elements)

    def component(self, kind):
        return next(item for item in self.data["components"] if item["kind"] == kind)

    # The inherited rule is the one this contract replaces.
    def test_each_lane_requires_every_sense_and_element(self):
        self.data["lanes"][0]["senses"].pop()
        with self.assertRaisesRegex(ValueError, "four senses"):
            self.audit()

    def test_a_subset_passes_only_under_the_pin(self):
        self.declare("introit", "collect", "gospel")
        self.component("integrated-commentary")["element_keys"] = ["gospel"]
        self.component("homily")["element_keys"] = ["gospel", "collect"]
        self.audit()
        del self.data["coverage_contract"]
        with self.assertRaisesRegex(ValueError, "every element"):
            self.audit()

    def test_a_lane_argues_from_three_elements(self):
        self.declare("introit", "gospel")
        with self.assertRaisesRegex(ValueError, "at least 3 elements"):
            self.audit()

    def test_a_lane_argues_from_a_reading_where_the_record_names_one(self):
        self.declare("introit", "collect", "communion")
        self.audit()
        self.chronology(introit="Introit", gospel="Gospel")
        with self.assertRaisesRegex(ValueError, "at least one reading: gospel"):
            self.audit()

    def test_a_lane_and_its_components_declare_the_same_elements(self):
        self.data["lanes"][0]["element_keys"] = ["introit", "collect", "gospel"]
        with self.assertRaisesRegex(ValueError, "equal the elements the lane declares"):
            self.audit()

    def test_the_study_still_covers_every_element(self):
        for kind in ("appointed-text", "proper-treatment"):
            with self.subTest(kind=kind):
                item = self.component(kind)
                kept, item["element_keys"] = item["element_keys"], ["gospel"]
                with self.assertRaisesRegex(ValueError, "every element key"):
                    self.audit()
                item["element_keys"] = kept

    def test_the_companions_declare_something(self):
        for kind in ("integrated-commentary", "homily"):
            with self.subTest(kind=kind):
                item = self.component(kind)
                kept, item["element_keys"] = item["element_keys"], []
                with self.assertRaises(ValueError):
                    self.audit()
                item["element_keys"] = kept

    def test_the_pin_is_exact_and_can_be_required(self):
        self.audit(require_coverage=True)
        del self.data["coverage_contract"]
        with self.assertRaisesRegex(ValueError, "coverage_contract must be"):
            self.audit(require_coverage=True)
        self.data["coverage_contract"] = "argued-elements-v2"
        with self.assertRaisesRegex(ValueError, "coverage_contract must be"):
            self.audit()

    def test_reading_names_are_told_from_the_texts_around_them(self):
        self.chronology(a="Primera lectura", b="Aclamación antes del Evangelio",
                        c="Gospel, long form", d="Gospel Acclamation", e="Epistle",
                        f="Preface of the Passion of the Lord", g="Verse before the Gospel",
                        h="Passion according to Matthew", i="Collect")
        self.assertEqual(components.reading_elements(self.path.parent), {"a", "c", "e", "h"})


if __name__ == "__main__":
    unittest.main()
