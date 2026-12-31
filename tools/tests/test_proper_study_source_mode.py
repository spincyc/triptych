"""Source-first publication keeps substantive gates and exact review identities."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import DEFAULT, patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _document_schema as schema
import _proper_publish as conversion
import _proper_study as study
from tools.tests.test_proper_components_v2 import fixture, save

DOCUMENT = "liturgy/roman-rite/1962/propers/temporal/57-seventeenth-after-pentecost"
CATALOG = "library/traditional-latin-mass.md"
SCRATCH = ROOT / ".scratch/authoring-pipeline"


class SourceFixture(unittest.TestCase):
    def setUp(self):
        SCRATCH.mkdir(parents=True, exist_ok=True)
        temporary = tempfile.TemporaryDirectory(dir=SCRATCH)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        data, path, provider = fixture(self.root)
        self.leaf = provider / DOCUMENT
        self.leaf.parent.mkdir(parents=True)
        shutil.move(path.parent, self.leaf)
        data["document"] = DOCUMENT
        for mode, suffix in study.EDITIONS.items():
            data["outputs"][mode] = DOCUMENT + suffix
        data["outputs"]["web"] = DOCUMENT
        for path in self.leaf.glob("*.tex"):
            path.write_text(path.read_text().replace("proper/", DOCUMENT + "/"))
        for name in ("research/context.md", "research/scope.md", "research/interpretations.md",
                     "propers/verified.md", "propers/retrieved.txt"):
            path = self.leaf / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("Isolated structural fixture, not production evidence.\n")
        (self.leaf / "research/source-bindings.toml").write_text("bindings = []\n")
        (self.leaf / "research/review-dependencies.toml").write_text("paths = []\n")
        save(data, self.leaf / "proper-components.toml")
        self.declaration = schema.adapter_manifest(self.root, self.leaf)
        self.write_manifest()
        self.catalog = self.root / CATALOG
        self.catalog.parent.mkdir()
        self.catalog.write_text(
            f"<!-- triptych-publication-id: {DOCUMENT} -->\n"
            f"| Example | [Read](../web/gpt/{DOCUMENT}.html) |\n")
        release = self.root / "release/public-alpha.json"
        release.parent.mkdir()
        release.write_text(json.dumps({"provider": "gpt", "authorizations": {"standing": {}}}))
        for suffix in study.EDITIONS.values():
            output = DOCUMENT + suffix
            path = self.root / "release/publications/gpt" / f"{output}.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"schema_version": 1, "id": output, "catalog": CATALOG,
                                        "status": "alpha", "authorization": "standing"}))
        self.generated = self.root / "build/web/gpt" / f"{DOCUMENT}.md"
        self.generated.parent.mkdir(parents=True)
        self.generated.write_text("# Isolated canonical conversion fixture\n\nComplete fixture text.\n\n"
                                  "**Last revised (UTC):** 2026-11-05T11:26:30Z\n")
        (self.leaf / "web-edition.toml").write_text('eligibility="eligible"\nreviewed="2026-11-04"\n')
        # No web edition is tracked; the gate converts current sources afresh,
        # which this fixture's converter double reproduces.
        self.fresh_conversion = self.generated.read_text()
        digests = dict.fromkeys(study.EDITIONS, conversion.page_digest(self.generated))
        (self.leaf / study.WEB_RECEIPT).write_text(
            conversion.receipt_text(conversion.receipt("gpt", DOCUMENT, digests)))

    def write_manifest(self):
        (self.leaf / "publication.toml").write_text(schema.dumps_manifest(self.declaration))

    def source_state(self):
        # Source/schema/component/chronology checks run normally. Only external
        # owning-tool invocations get fixture exits; no editorial PASS is made.
        with patch.object(schema.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "", "")):
            return study.source_state(self.root, "gpt", DOCUMENT)

    def convert(self, root, provider, document, editions, out):
        pages = {edition: out / provider / f"{document}{study.EDITIONS[edition]}.md" for edition in editions}
        for page in pages.values():
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(self.fresh_conversion)
        return pages

    def publish(self, **kwargs):
        with patch.object(study, "scope", return_value=CATALOG), \
                patch.object(study, "run") as commands, \
                patch.object(conversion, "convert_pages", side_effect=self.convert), \
                patch.object(schema.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "", "")):
            study.publication(self.root, "gpt", DOCUMENT, **kwargs)
            return commands.call_args_list

    def test_declared_three_outputs_and_source_publication_need_no_pdf_access(self):
        original = Path.read_bytes
        pdf = self.root / "pdf/gpt" / f"{DOCUMENT}.pdf"
        pdf.parent.mkdir(parents=True)
        pdf.write_bytes(b"Unreviewed stale output must never be consulted.\n")

        def read_bytes(path):
            if path.suffix == ".pdf":
                raise AssertionError("source publication opened a PDF")
            return original(path)

        with patch.object(Path, "read_bytes", read_bytes), \
                patch.object(study, "artifacts", side_effect=AssertionError("print gate invoked")):
            state = self.source_state()
            commands = self.publish(mode="source")
        self.assertEqual(list(state["identities"]["outputs"]), ["canonical", "synthesis", "homily"])
        self.assertEqual(state["publication_mode"], "source")
        self.assertTrue(any("check-web-edition" in str(call) for call in commands))
        self.assertFalse(any("--pdf" in str(call) for call in commands))

    def test_a_reviewed_conversion_current_sources_no_longer_produce_fails(self):
        self.fresh_conversion = self.fresh_conversion.replace("Complete fixture", "Changed")
        with self.assertRaisesRegex(ValueError, "does not describe what current sources convert to"):
            self.publish(mode="source")

    def test_a_later_commit_of_the_same_words_changes_nothing(self):
        self.fresh_conversion = self.fresh_conversion.replace("11-05T11:26:30Z", "12-31T01:02:03Z")
        self.publish(mode="source")

    def test_the_artifact_and_publication_checks_do_not_judge_each_others_work(self):
        # A mistake in the catalog must not reach the study's author, nor the reverse.
        options = {"mode": "source"}
        contracts = ("presentation_contract", "format_contract", "authority_contract", "architecture_parity",
                     "reference_only_contract")
        with patch.object(study, "scope", return_value=CATALOG), patch.object(study, "run"), \
                patch.object(conversion, "convert_pages", side_effect=self.convert), \
                patch("_proper_chronology.presentation_contract", return_value="orientation-v4"), \
                patch.multiple(study, **dict.fromkeys(contracts, DEFAULT)):
            self.catalog.write_text("no catalog row\n")
            with patch.object(study, "source_state") as judged:
                study.check(self.root, "gpt", DOCUMENT, "artifacts", None, **options)
            judged.assert_called_once()
            with patch.object(study, "source_state", side_effect=AssertionError("content judged")), \
                    self.assertRaisesRegex(ValueError, "one catalog row"):
                study.check(self.root, "gpt", DOCUMENT, "publication", None, **options)

    def source_contract(self, edition):
        with patch.object(schema.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "", "")):
            study.source_contract(self.root, "gpt", DOCUMENT, edition)

    def test_a_fault_in_one_edition_fails_that_editions_check_alone(self):
        for edition, name in (("research", "appointed.tex"), ("synthesis", "integrated.tex"), ("homily", "sermon.tex")):
            path = self.leaf / name
            clean = path.read_text()
            path.write_text(clean + "Mercy (gloss: kindness).\n")
            for checked in study.EDITIONS:
                with self.subTest(fault=edition, checked=checked):
                    if checked == edition:
                        with self.assertRaisesRegex(ValueError, f"{edition} source output: .*{name}"):
                            self.source_contract(checked)
                    else:
                        self.source_contract(checked)
            path.write_text(clean)

    def test_research_answers_for_a_fault_no_companion_explains(self):
        (self.leaf / "research/scope.md").write_text("")
        for companion in ("synthesis", "homily"):
            self.source_contract(companion)
        with self.assertRaisesRegex(ValueError, "empty content for role scope"):
            self.source_contract("research")

    def test_missing_required_semantic_role_fails_source_gate(self):
        # A required record is declared by its registered path, so the role
        # fails only when the record itself is missing.
        self.declaration["structure"] = [item for item in self.declaration["structure"] if item["role"] != "scope"]
        self.write_manifest()
        (self.leaf / "research/scope.md").unlink()
        with self.assertRaisesRegex(ValueError, "missing required role: scope"):
            self.source_state()

    def test_held_companion_is_not_published_by_canonical_source_acceptance(self):
        path = self.root / "release/publications/gpt" / f"{DOCUMENT}-homily.json"
        record = json.loads(path.read_text())
        record["status"] = "hold"
        path.write_text(json.dumps(record))
        with self.assertRaisesRegex(ValueError, "release record does not authorize homily"):
            self.publish(mode="source")

    def test_missing_canonical_reader_fails_without_falling_back_to_print(self):
        self.catalog.write_text(f"<!-- triptych-publication-id: {DOCUMENT} -->\n| Example | unavailable |\n")
        with self.assertRaisesRegex(ValueError, "canonical web edition"):
            self.publish(mode="source")

    def test_missing_source_output_and_absent_pdf_link_fail(self):
        original = (self.leaf / "homily.tex").read_text()
        (self.leaf / "homily.tex").unlink()
        with self.assertRaises(ValueError):
            self.source_state()
        (self.leaf / "homily.tex").write_text(original)
        self.catalog.write_text(self.catalog.read_text().replace(
            " |\n", f" [Print](../pdf/gpt/{DOCUMENT}.pdf) |\n"))
        with self.assertRaisesRegex(ValueError, "absent site PDFs"):
            self.publish(mode="source")

    def test_source_web_seal_binds_content_evidence_and_render_inputs(self):
        seal = lambda: study.review_inputs(self.root, "gpt", DOCUMENT, "web", mode="source")
        before = seal()
        self.assertIn("source_publication", before)
        for filename in ("production-review.md", "artifacts.json"):
            (self.leaf / "research" / filename).write_text("Operational receipt only.\n")
        self.assertEqual(before, seal())
        (self.leaf / "sermon.tex").write_text("Changed separately authored homily fixture.\n")
        self.assertNotEqual(before, seal())
        self.assertNotIn("source_publication", study.review_inputs(self.root, "gpt", DOCUMENT, "web"))

    def test_recording_web_inspection_preserves_seal_but_reader_changes_do_not(self):
        declaration = self.leaf / "web-edition.toml"
        declaration.write_text('eligibility="eligible"\nreviewed="2026-11-04"\n')
        seal = lambda: study.review_inputs(self.root, "gpt", DOCUMENT, "web", mode="source")
        before = seal()
        declaration.write_text(declaration.read_text() +
                               'inspected="2026-11-05"\ninspected_by="gpt fixture"\n'
                               'inspection="Compared exact converted bytes with source."\n')
        self.assertEqual(before, seal())
        self.generated.write_text("Changed reader bytes after inspection.\n")
        self.assertNotEqual(before, seal())
        self.generated.write_text(self.fresh_conversion)
        (self.leaf / "sermon.tex").write_text("Changed source after inspection.\n")
        self.assertNotEqual(before, seal())

    def test_research_source_seal_tracks_rights_metadata_without_witness_io(self):
        artifact = self.root / "src/sources/works/author/book/editions/edition/artifacts/witness"
        artifact.mkdir(parents=True)
        witness = artifact / "witness.pdf"
        metadata = artifact / "artifact.toml"
        metadata.write_text('sha256="' + "a" * 64 + '"\nrights="permitted"\n')
        (self.leaf / "research/review-dependencies.toml").write_text(
            'paths=["' + witness.relative_to(self.root).as_posix() + '"]\n')
        # The exact external witness is deliberately absent. Its metadata owner
        # remains part of the research seal, without claiming byte inspection.
        before = study.review_inputs(self.root, "gpt", DOCUMENT, "research", mode="source")
        self.assertIn(metadata.relative_to(self.root).as_posix(), before["files"])
        self.assertNotIn(witness.relative_to(self.root).as_posix(), before["files"])
        metadata.write_text(metadata.read_text().replace("permitted", "restricted"))
        self.assertNotEqual(before, study.review_inputs(self.root, "gpt", DOCUMENT, "research", mode="source"))

    def test_historical_default_and_explicit_print_retain_render_gate(self):
        for options in ({}, {"mode": "print"}):
            with self.subTest(options=options), patch.object(study, "artifacts", side_effect=ValueError("exact PDF required")), \
                    self.assertRaisesRegex(ValueError, "exact PDF required"):
                self.publish(**options)

    def test_source_mode_cannot_create_a_visual_print_approval(self):
        with patch.object(study, "artifact_state", side_effect=AssertionError("PDF read")), \
                self.assertRaisesRegex(ValueError, "explicit print export"):
            study.review_inputs(self.root, "gpt", DOCUMENT, "visual", mode="source")

    def test_v6_narrow_web_seal_ignores_global_scripts_makefile_and_language_chrome(self):
        seal = lambda: study.review_inputs(
            self.root, "gpt", DOCUMENT, "web",
            review_contract=study.NARROW_SEAL_CONTRACT, mode="source",
        )
        before = seal()
        self.assertEqual(before["review_contract"], study.NARROW_SEAL_CONTRACT)
        self.assertNotIn("render", before["source_publication"]["identities"])
        # Unrelated global scripts, Makefile, and language chrome do not stale a v6 web review.
        (self.root / "Makefile").write_text("# unrelated make edit\n")
        (self.root / "scripts").mkdir(exist_ok=True)
        (self.root / "scripts/_unrelated_helper.py").write_text("X = 1\n")
        self.assertEqual(before, seal())
        # Leaf TeX or web output edits DO stale a v6 web review.
        (self.leaf / "sermon.tex").write_text("Changed homily under narrow web seal.\n")
        self.assertNotEqual(before, seal())


if __name__ == "__main__":
    unittest.main()
