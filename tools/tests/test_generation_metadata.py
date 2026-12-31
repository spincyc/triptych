from __future__ import annotations

import hashlib
import io
import importlib.machinery
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CHECKER_PATH = ROOT / "tools" / "check-generation-metadata"
LOADER = importlib.machinery.SourceFileLoader(
    "triptych_generation_metadata_checker", str(CHECKER_PATH)
)
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"cannot load {CHECKER_PATH}")
CHECKER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = CHECKER
SPEC.loader.exec_module(CHECKER)

TIMESTAMP = "2026-07-17T13:48:28Z"
CONTRIBUTION = (
    r"\AIModelContribution{test-model}{effort=high}"
    r"{OpenAI Codex CLI 1.2.3; API workspace}"
)
SECOND_CONTRIBUTION = (
    r"\AIModelContribution{test-model}{effort=high}"
    r"{OpenAI Codex CLI 1.2.4; API workspace; review role}"
)
CLAUDE_RUNTIME = (
    "Anthropic Claude Code agent; Claude Code CLI 2.1.219; "
    "unexposed: server revision"
)
PROVENANCE = (
    r"\AIGenerationProvenance"
    r"{unknown}{unknown}{unknown}{unknown}{unknown}{unknown}"
)
RECORDED_PROVENANCE = (
    r"\AIGenerationProvenance{proper}{11}"
    r"{" + "a" * 64 + r"}{" + "b" * 16 + r"}{" + "c" * 40 + r"}{" + "d" * 40 + r"}"
)
# What every record in this file states about its production unless the test is
# about production: nothing was recoverable.
NOTHING_RECOVERABLE = None
# The stamp a committed edition derives; the gate compares renderings with it.
REVISION = CHECKER.Revision("gpt", "valid", TIMESTAMP, "c" * 40, False, ())


class ScopedGenerationMetadataTests(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / ".scratch/components/scoped-metadata"
        scratch.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.provider = self.root / "src/gpt"
        self.leaf = self.provider / "valid"
        self.leaf.mkdir(parents=True)
        (self.leaf / "main.tex").write_text("\\input{valid/generation-metadata}\n")
        (self.leaf / "generation-metadata.tex").write_text(
            PROVENANCE + "\n" + CONTRIBUTION + "\n"
        )
        (self.provider / "incomplete").mkdir()
        (self.provider / "incomplete/main.tex").write_text("% preauthoring scaffold\n")

    def run_checker(self, *arguments):
        output, errors = io.StringIO(), io.StringIO()
        with mock.patch.object(CHECKER, "ROOT", self.root), \
                mock.patch.object(sys, "argv", [str(CHECKER_PATH), *arguments]), \
                mock.patch.object(sys, "stdout", output), mock.patch.object(sys, "stderr", errors):
            try:
                status = CHECKER.main()
            except SystemExit as exc:
                status = exc.code
        return status, output.getvalue(), errors.getvalue()

    def test_selected_valid_source_ignores_unrelated_scaffold_but_global_refuses(self):
        status, output, errors = self.run_checker("--document", "valid")
        self.assertEqual((status, errors), (0, ""))
        self.assertIn("1 canonical record(s)", output)
        status, _, errors = self.run_checker()
        self.assertEqual(status, 1)
        self.assertIn("incomplete: missing structured provenance", errors)

    def test_selected_source_still_rejects_missing_metadata_and_duplicate_input(self):
        metadata = self.leaf / "generation-metadata.tex"
        original = metadata.read_text()
        metadata.unlink()
        self.assertIn("missing structured provenance", self.run_checker("--document", "valid")[2])
        metadata.write_text(original)
        (self.leaf / "main.tex").write_text("\\input{valid/generation-metadata}\n" * 2)
        status, _, errors = self.run_checker("--document", "valid")
        self.assertEqual(status, 1)
        self.assertIn("exactly once", errors)

    def test_selected_declared_companions_share_the_canonical_provenance(self):
        from tools.tests.test_proper_components_v2 import fixture, save
        data, manifest, _ = fixture(self.root)
        save(data, manifest)
        (manifest.parent / "generation-metadata.tex").write_text((self.leaf / "generation-metadata.tex").read_text())
        for document in ("proper-synthesis", "proper-homily"):
            with self.subTest(document=document):
                status, _, errors = self.run_checker("--document", document)
                self.assertEqual((status, errors), (0, ""))

    def test_source_and_rendered_selection_are_mutually_exclusive(self):
        status, _, errors = self.run_checker("--document", "valid", "--pdf", "valid", "unused.pdf")
        self.assertEqual(status, 2)
        self.assertIn("not allowed with argument", errors)

    def test_missing_and_escaping_ids_are_refused(self):
        for document in ("", "missing", "../outside", str(self.leaf), "valid/../incomplete"):
            with self.subTest(document=document):
                status, _, _ = self.run_checker("--document", document)
                self.assertEqual(status, 1)
        self.assertEqual(self.run_checker("--provider", "../gpt", "--document", "valid")[0], 2)

    def test_symlinked_source_cannot_escape_its_provider(self):
        outside = self.root / "outside"
        outside.mkdir()
        (outside / "main.tex").write_text("\\input{escaped/generation-metadata}\n")
        (self.provider / "escaped").symlink_to(outside, target_is_directory=True)
        status, _, errors = self.run_checker("--document", "escaped")
        self.assertEqual(status, 1)
        self.assertIn("inside its provider", errors)


class GenerationMetadataParserTests(unittest.TestCase):
    def parse(self, text: str):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "generation-metadata.tex"
            path.write_text(text, encoding="utf-8")
            return CHECKER.parse_record(path)

    def test_accepts_canonical_and_inherited_records(self) -> None:
        canonical = self.parse(
            PROVENANCE + "\n" + CONTRIBUTION + "\n"
        )
        self.assertEqual(len(canonical.contributions), 1)
        self.assertIsNone(canonical.inheritance)

        inherited = self.parse(
            PROVENANCE + "\n"
            + r"\AIInheritedGenerationMetadata{theology/sacraments}"
            + "\n"
        )
        self.assertEqual(inherited.inheritance, "theology/sacraments")
        self.assertFalse(inherited.contributions)

    def test_rejects_any_tracked_revision_timestamp(self) -> None:
        """The stamp is derived from git per edition; a tracked one is refused."""
        stamp = rf"\AIDocumentRevisionTimestamp{{{TIMESTAMP}}}"
        cases = {
            "initial, as every record once was": stamp + "\n" + PROVENANCE + "\n" + CONTRIBUTION + "\n",
            "after the provenance": PROVENANCE + "\n" + stamp + "\n" + CONTRIBUTION + "\n",
            "trailing": PROVENANCE + "\n" + CONTRIBUTION + "\n" + stamp + "\n",
        }
        for label, text in cases.items():
            with self.subTest(label=label), self.assertRaisesRegex(ValueError, "derived from git"):
                self.parse(text)

    def test_provenance_is_the_first_declaration(self) -> None:
        with self.assertRaisesRegex(ValueError, "first declaration"):
            self.parse(CONTRIBUTION + "\n" + PROVENANCE + "\n")

    def test_rejects_inheritance_mixed_with_contribution_and_stray_text(self) -> None:
        mixed = (
            PROVENANCE + "\n"
            + r"\AIInheritedGenerationMetadata{theology/sacraments}"
            + "\n"
            + CONTRIBUTION
            + "\n"
        )
        stray = (
            PROVENANCE + "\n"
            + CONTRIBUTION
            + "\nnot structured\n"
        )
        for text in (mixed, stray):
            with self.assertRaises(ValueError):
                self.parse(text)

    def test_rejects_exact_duplicate_contribution(self) -> None:
        text = (
            PROVENANCE
            + "\n"
            + CONTRIBUTION
            + "\n"
            + CONTRIBUTION
            + "\n"
        )
        with self.assertRaisesRegex(ValueError, "exact duplicate model contribution"):
            self.parse(text)

    def test_rejects_noncontiguous_model_group(self) -> None:
        other = (
            r"\AIModelContribution{other-model}{effort=medium}"
            r"{OpenAI Codex CLI 1.2.3; API workspace; other role}"
        )
        text = (
            PROVENANCE
            + "\n"
            + CONTRIBUTION
            + "\n"
            + other
            + "\n"
            + SECOND_CONTRIBUTION
            + "\n"
        )
        with self.assertRaisesRegex(ValueError, "noncontiguous model and qualifier"):
            self.parse(text)

    def test_revision_timestamp_requires_strict_possible_utc_whole_seconds(self) -> None:
        invalid = (
            "2026-07-17",
            "2026-07-17T13:48:28+00:00",
            "2026-07-17T13:48:28.1Z",
            "2026-02-30T13:48:28Z",
            "2026-07-17T24:00:00Z",
        )
        for value in invalid:
            with self.subTest(value=value), self.assertRaises(ValueError):
                CHECKER.validate_revision_timestamp(value)
        self.assertEqual(
            CHECKER.validate_revision_timestamp(TIMESTAMP).strftime(
                "%Y-%m-%dT%H:%M:%SZ"
            ),
            TIMESTAMP,
        )

    def test_accepts_claude_contribution_with_conforming_runtime(self) -> None:
        CHECKER.validate_contribution(
            CHECKER.Contribution(
                "claude-fable-5", "unexposed: numeric qualifiers", CLAUDE_RUNTIME
            )
        )

    def test_rejects_claude_runtime_missing_cli_version(self) -> None:
        with self.assertRaisesRegex(ValueError, "requires runtime component"):
            CHECKER.validate_contribution(
                CHECKER.Contribution(
                    "claude-fable-5",
                    "unexposed: numeric qualifiers",
                    "Anthropic Claude Code agent; unexposed: server revision",
                )
            )

    def test_rejects_generic_claude_family_labels(self) -> None:
        generic = (
            "claude",
            "Claude",
            "claude 4",
            "claude-4.5",
            "claude-fable",
            "claude opus",
            "Claude Mythos",
        )
        for model in generic:
            with self.subTest(model=model), self.assertRaisesRegex(
                ValueError, "generic or unavailable"
            ):
                CHECKER.validate_contribution(
                    CHECKER.Contribution(
                        model, "unexposed: numeric qualifiers", CLAUDE_RUNTIME
                    )
                )
        self.assertIsNone(CHECKER.GENERIC_MODEL_RE.search("claude-fable-5"))

    def test_handwritten_revision_label_is_rejected_as_legacy(self) -> None:
        self.assertRegex(r"\textbf{Last revised (UTC):}", CHECKER.LEGACY_LABEL_RE)

    def test_rejects_standalone_generation_metadata_wrapper_headings(self) -> None:
        headings = (
            r"\section{Generation Metadata}",
            r"\section*{AI Generation Metadata}",
            r"\chapter{Generation Metadata}",
            r"\addcontentsline{toc}{section}{Generation Metadata}",
            r"\noindent{\small\bfseries Generation Metadata\par}",
            r"\noindent\textbf{Generation Metadata}\par",
        )
        for heading in headings:
            with (
                self.subTest(heading=heading),
                self.assertRaisesRegex(ValueError, "wrapper heading"),
            ):
                CHECKER.validate_source_metadata_display(heading)

    def test_allows_metadata_input_without_a_wrapper_heading(self) -> None:
        CHECKER.validate_source_metadata_display(
            r"\input{articles/faith/example/generation-metadata}"
        )

    def test_rendered_record_keeps_contributions_audit_only(self) -> None:
        first = CHECKER.Contribution(
            "same-model", "effort=high", "OpenAI Codex CLI 1.2.3; first role"
        )
        second = CHECKER.Contribution(
            "same-model", "effort=high", "OpenAI Codex CLI 1.2.4; second role"
        )
        record = CHECKER.Record((first, second), None, NOTHING_RECOVERABLE)
        rendered = CHECKER.normalize(
            f"Last revised (UTC): {TIMESTAMP}\n"
        )
        with (
            mock.patch.object(CHECKER, "validate_pdf_info"),
            mock.patch.object(CHECKER, "pdf_text", return_value=rendered),
        ):
            CHECKER.validate_rendered_record(Path("unused.pdf"), record, revision=REVISION)

        exposed = CHECKER.normalize(
            f"Last revised (UTC): {TIMESTAMP}\n"
            "Model: same-model; effort=high\n"
        )
        with (
            mock.patch.object(CHECKER, "validate_pdf_info"),
            mock.patch.object(CHECKER, "pdf_text", return_value=exposed),
            self.assertRaisesRegex(ValueError, "tracked model"),
        ):
            CHECKER.validate_rendered_record(Path("unused.pdf"), record, revision=REVISION)

    def test_rendered_record_rejects_runtime_and_process_ledger_fields(self) -> None:
        contribution = CHECKER.Contribution(
            "test-model", "effort=high", "OpenAI Codex CLI 1.2.3; first role"
        )
        record = CHECKER.Record((contribution,), None, NOTHING_RECOVERABLE)
        cases = (
            f"Agent/runtime: {contribution.runtime}",
            f"Client/runtime: {contribution.runtime}",
            "Agent instance: reviewer",
            "Contribution count: 1",
            "Process ledger: drafting and review",
            contribution.runtime,
        )
        for ledger in cases:
            rendered = CHECKER.normalize(
                f"Last revised (UTC): {TIMESTAMP}\n"
                f"{ledger}\n"
            )
            with (
                self.subTest(ledger=ledger),
                mock.patch.object(CHECKER, "validate_pdf_info"),
                mock.patch.object(CHECKER, "pdf_text", return_value=rendered),
                self.assertRaisesRegex(
                    ValueError, "production-ledger|agent/runtime record"
                ),
            ):
                CHECKER.validate_rendered_record(Path("unused.pdf"), record, revision=REVISION)

    def test_rendered_record_rejects_model_identity_and_effort(self) -> None:
        first = CHECKER.Contribution(
            "first-model", "effort=high", "OpenAI Codex CLI 1.2.3; first role"
        )
        second = CHECKER.Contribution(
            "second-model", "effort=low", "OpenAI Codex CLI 1.2.4; second role"
        )
        record = CHECKER.Record((first, second), None, NOTHING_RECOVERABLE)
        for exposed in ("first-model", "effort=high"):
            rendered = CHECKER.normalize(
                f"Last revised (UTC): {TIMESTAMP}\n{exposed}\n"
            )
            with (
                self.subTest(exposed=exposed),
                mock.patch.object(CHECKER, "validate_pdf_info"),
                mock.patch.object(CHECKER, "pdf_text", return_value=rendered),
                self.assertRaisesRegex(ValueError, "tracked model|model effort"),
            ):
                CHECKER.validate_rendered_record(Path("unused.pdf"), record, revision=REVISION)

    def test_inherited_render_rejects_duplicated_model_or_ledger(self) -> None:
        record = CHECKER.Record((), "theology/sacraments", NOTHING_RECOVERABLE)
        inherited = CHECKER.Record(
            (
                CHECKER.Contribution(
                    "test-model",
                    "effort=high",
                    "OpenAI Codex CLI 1.2.3; inherited role",
                ),
            ),
            None,
            NOTHING_RECOVERABLE,
        )
        for field in ("Model: test-model; effort=high", "Agent/runtime: hidden"):
            rendered = CHECKER.normalize(
                f"Last revised (UTC): {TIMESTAMP}\n{field}\n"
            )
            with (
                self.subTest(field=field),
                mock.patch.object(CHECKER, "validate_pdf_info"),
                mock.patch.object(CHECKER, "pdf_text", return_value=rendered),
                self.assertRaises(ValueError),
            ):
                CHECKER.validate_rendered_record(
                    Path("unused.pdf"), record, inherited, revision=REVISION
                )

    def test_rendered_record_allows_ordinary_pedagogical_model_heading(self) -> None:
        record = CHECKER.Record((), "theology/sacraments", NOTHING_RECOVERABLE)
        inherited = CHECKER.Record(
            (
                CHECKER.Contribution(
                    "test-model",
                    "effort=high",
                    "OpenAI Codex CLI 1.2.3; inherited role",
                ),
            ),
            None,
            NOTHING_RECOVERABLE,
        )
        rendered = CHECKER.normalize(
            f"Last revised (UTC): {TIMESTAMP}\n"
            "Model: practice the first sentence before continuing.\n"
        )
        with (
            mock.patch.object(CHECKER, "validate_pdf_info"),
            mock.patch.object(CHECKER, "pdf_text", return_value=rendered),
        ):
            CHECKER.validate_rendered_record(
                Path("unused.pdf"), record, inherited, revision=REVISION
            )


@unittest.skipUnless(
    all(shutil.which(tool) for tool in ("pdflatex", "pdfinfo", "pdftotext")),
    "TeX and Poppler tools are required",
)
class ReproduciblePdfMetadataTests(unittest.TestCase):
    def compile(self, source: Path, output: Path, environment: dict[str, str]) -> Path:
        output.mkdir()
        command = [
            "pdflatex",
            "-interaction=nonstopmode",
            "-halt-on-error",
            "-jobname=document",
            f"-output-directory={output}",
            str(source),
        ]
        for _ in range(2):
            result = subprocess.run(
                command,
                cwd=source.parent,
                env=environment,
                check=False,
                capture_output=True,
                text=True,
                timeout=60,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return output / "document.pdf"

    def test_derived_moddate_has_no_clock_fields_and_rebuild_is_identical(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temporary_path = Path(temporary)
            # What every supported build writes beside the job, and the shared
            # preamble reads as \jobname.revision.tex.
            (temporary_path / "document.revision.tex").write_text(REVISION.tex(), encoding="utf-8")
            source = temporary_path / "main.tex"
            preamble = next(
                path
                for path in (
                    ROOT / "src/common/preamble.tex",
                    ROOT / "src/gpt/common/preamble.tex",
                )
                if path.is_file()
            )
            source.write_text(
                rf"\input{{{preamble.as_posix()}}}"
                "\n"
                r"\hypersetup{pdftitle={Reproducibility test},pdfsubject={Metadata test}}"
                "\n"
                r"\begin{document}"
                "\nTest\n"
                + RECORDED_PROVENANCE
                + "\n"
                + CONTRIBUTION
                + "\n"
                + SECOND_CONTRIBUTION
                + "\n"
                + r"\end{document}"
                + "\n",
                encoding="utf-8",
            )

            first_environment = os.environ.copy()
            first_environment.update(
                TZ="Pacific/Honolulu",
                SOURCE_DATE_EPOCH="123456789",
                FORCE_SOURCE_DATE="1",
            )
            second_environment = os.environ.copy()
            second_environment.update(
                TZ="Europe/Warsaw",
                SOURCE_DATE_EPOCH="1893456000",
                FORCE_SOURCE_DATE="1",
            )
            first = self.compile(source, temporary_path / "first", first_environment)
            second = self.compile(source, temporary_path / "second", second_environment)

            first_bytes = first.read_bytes()
            self.assertEqual(
                hashlib.sha256(first_bytes).digest(),
                hashlib.sha256(second.read_bytes()).digest(),
            )
            CHECKER.validate_pdf_info(first, TIMESTAMP)
            CHECKER.validate_rendered_record(
                first,
                CHECKER.Record(
                    (
                        CHECKER.Contribution(
                            "test-model",
                            "effort=high",
                            "OpenAI Codex CLI 1.2.3; API workspace",
                        ),
                        CHECKER.Contribution(
                            "test-model",
                            "effort=high",
                            "OpenAI Codex CLI 1.2.4; API workspace; review role",
                        ),
                    ),
                    None,
                    NOTHING_RECOVERABLE,
                ),
                revision=REVISION,
            )
            rendered = CHECKER.pdf_text(first)
            self.assertEqual(rendered.count(f"Last revised (UTC): {TIMESTAMP}"), 1)
            self.assertNotIn("Model:", rendered)
            self.assertNotIn("test-model", rendered)
            self.assertNotIn("effort=high", rendered)
            self.assertNotIn("Agent/runtime:", rendered)
            self.assertNotIn("OpenAI Codex CLI 1.2.3; API workspace", rendered)
            self.assertNotIn(
                "OpenAI Codex CLI 1.2.4; API workspace; review role", rendered
            )
            # The production record is tracked and never printed.
            self.assertNotIn("proper", rendered)
            for value in ("a" * 64, "b" * 16, "c" * 40, "d" * 40):
                self.assertNotIn(value, rendered)
            self.assertIsNone(re.search(rb"/ID\s*\[", first_bytes))

    def test_uncommitted_sources_are_said_on_the_page_and_held_to_it(self) -> None:
        uncommitted = CHECKER.Revision("gpt", "valid", "2026-11-04T20:00:00Z", None, True, ())
        with tempfile.TemporaryDirectory() as temporary:
            temporary_path = Path(temporary)
            (temporary_path / "document.revision.tex").write_text(uncommitted.tex(), encoding="utf-8")
            source = temporary_path / "main.tex"
            source.write_text(
                rf"\input{{{(ROOT / 'src/common/preamble.tex').as_posix()}}}" "\n"
                r"\hypersetup{pdftitle={Uncommitted},pdfsubject={Metadata test}}" "\n"
                r"\begin{document}" "\nTest\n" + PROVENANCE + "\n" + CONTRIBUTION + "\n"
                r"\end{document}" "\n",
                encoding="utf-8",
            )
            pdf = self.compile(source, temporary_path / "out", os.environ.copy())
            rendered = CHECKER.pdf_text(pdf)
            self.assertEqual(
                rendered.count("Last revised (UTC): 2026-11-04T20:00:00Z (uncommitted sources)"), 1)
            CHECKER.validate_rendered_revision(pdf, rendered, uncommitted)
            # Once committed, the same PDF no longer passes for the edition.
            with self.assertRaisesRegex(ValueError, "uncommitted sources, which are now committed"):
                CHECKER.validate_rendered_revision(pdf, rendered, REVISION)
            # A committed-looking PDF cannot pass while the sources are dirty.
            with self.assertRaisesRegex(ValueError, "differ from HEAD"):
                CHECKER.validate_rendered_revision(pdf, rendered.replace(" (uncommitted sources)", ""), uncommitted)

    def test_a_build_without_a_derived_stamp_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temporary_path = Path(temporary)
            source = temporary_path / "main.tex"
            source.write_text(
                rf"\input{{{(ROOT / 'src/common/preamble.tex').as_posix()}}}" "\n"
                r"\begin{document}" "\nTest\n" r"\end{document}" "\n",
                encoding="utf-8",
            )
            output = temporary_path / "out"
            output.mkdir()
            result = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "-jobname=document",
                 f"-output-directory={output}", str(source)],
                cwd=temporary_path, check=False, capture_output=True, text=True, timeout=60)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("No edition revision stamp", result.stdout)



class ProductionRecordTests(unittest.TestCase):
    """What produced a document, and the ways that record could lie."""

    def parse(self, text: str):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "generation-metadata.tex"
            path.write_text(text, encoding="utf-8")
            return CHECKER.parse_record(path)

    def record(self, provenance: str) -> str:
        return (
            provenance
            + "\n"
            + CONTRIBUTION
            + "\n"
        )

    def test_unknown_reads_back_as_absence_and_a_value_as_itself(self) -> None:
        nothing = self.parse(self.record(PROVENANCE)).production
        self.assertEqual(
            (
                nothing.workflow_id,
                nothing.workflow_version,
                nothing.workflow_digest,
                nothing.run_id,
                nothing.seed_commit,
                nothing.install_commit,
            ),
            (None,) * 6,
        )
        self.assertFalse(nothing.recorded)

        stated = self.parse(self.record(RECORDED_PROVENANCE)).production
        self.assertEqual(stated.workflow_id, "proper")
        self.assertEqual(stated.workflow_version, "11")
        self.assertEqual(stated.workflow_digest, "a" * 64)
        self.assertEqual(stated.run_id, "b" * 16)
        self.assertEqual(stated.seed_commit, "c" * 40)
        self.assertEqual(stated.install_commit, "d" * 40)
        self.assertTrue(stated.recorded)

    def test_the_record_is_required_and_stands_first(self) -> None:
        missing = CONTRIBUTION + "\n"
        with self.assertRaisesRegex(ValueError, "exactly one generation-provenance"):
            self.parse(missing)

        twice = self.record(PROVENANCE).replace(
            PROVENANCE + "\n", PROVENANCE + "\n" + PROVENANCE + "\n"
        )
        with self.assertRaisesRegex(ValueError, "exactly one generation-provenance"):
            self.parse(twice)

        after = CONTRIBUTION + "\n" + PROVENANCE + "\n"
        with self.assertRaisesRegex(ValueError, "must be the first declaration"):
            self.parse(after)

    def test_every_field_is_held_to_its_own_shape(self) -> None:
        cases = {
            "workflow_id": "Proper",
            "workflow_version": "v11",
            "workflow_digest": "a" * 63,
            "run_id": "b" * 40,
            "seed_commit": "c" * 16,
            "install_commit": "not-a-commit",
        }
        for field, value in cases.items():
            fields = {name: None for name, _ in CHECKER.PRODUCTION_FIELD_PATTERNS}
            fields["workflow_id"] = "proper"
            fields[field] = value
            with self.subTest(field=field), self.assertRaisesRegex(
                ValueError, f"generation provenance {field}"
            ):
                CHECKER.validate_production(CHECKER.Production(**fields))

    def test_a_run_fact_may_not_be_carried_without_its_workflow(self) -> None:
        """A digest or a run id with no workflow names a provenance nobody can check."""
        for field, value in (
            ("workflow_version", "11"),
            ("workflow_digest", "a" * 64),
            ("run_id", "b" * 16),
            ("seed_commit", "c" * 40),
        ):
            fields = {name: None for name, _ in CHECKER.PRODUCTION_FIELD_PATTERNS}
            fields[field] = value
            with self.subTest(field=field), self.assertRaisesRegex(
                ValueError, "no workflow it belongs to"
            ):
                CHECKER.validate_production(CHECKER.Production(**fields))
        # An install commit is a fact about this repository and not about a run,
        # so it stands on its own. Every backfilled document in the corpus is
        # exactly this shape.
        alone = {name: None for name, _ in CHECKER.PRODUCTION_FIELD_PATTERNS}
        alone["install_commit"] = "d" * 40
        CHECKER.validate_production(CHECKER.Production(**alone))

    def test_a_production_value_reaching_the_page_is_refused(self) -> None:
        production = CHECKER.Production(
            "proper", "11", "a" * 64, "b" * 16, "c" * 40, "d" * 40
        )
        record = CHECKER.Record((), "theology/sacraments", production)
        inherited = CHECKER.Record(
            (CHECKER.Contribution("test-model", "effort=high", CLAUDE_RUNTIME),),
            None,
            NOTHING_RECOVERABLE,
        )
        for leaked in ("a" * 64, "b" * 16, "c" * 40, "d" * 40):
            rendered = CHECKER.normalize(
                f"Last revised (UTC): {TIMESTAMP}\nRun {leaked}\n"
            )
            with (
                self.subTest(leaked=leaked[:8]),
                mock.patch.object(CHECKER, "validate_pdf_info"),
                mock.patch.object(CHECKER, "pdf_text", return_value=rendered),
                self.assertRaisesRegex(ValueError, "generation-provenance"),
            ):
                CHECKER.validate_rendered_record(
                    Path("unused.pdf"), record, inherited, revision=REVISION
                )

    def test_the_whole_corpus_records_what_produced_it(self) -> None:
        """Every leaf answers the question, even when the answer is `unknown`."""
        sys.path.insert(0, str(ROOT / "scripts"))
        import _corpus  # noqa: PLC0415

        for document in _corpus.documents(extents=False):
            with self.subTest(document=f"{document.provider}/{document.leaf}"):
                self.assertIsNotNone(document.provenance.produced)


class ScannedProductionFieldsTests(unittest.TestCase):
    """Which production fields a rendered page can honestly be scanned for.

    Scanning is a substring search over extracted text. It is evidence only
    where a match cannot happen by accident, and two of the six fields are an
    ordinary lowercase word and a small integer. The propers workflow's id is
    `proper`; the word appears on nearly every page of a document about the
    Propers, and scanning for it failed every propers document in the corpus
    while proving nothing. These tests hold the gate to the four fields that
    are evidence and to the two that are not.
    """

    def rendered(self, text: str, record) -> None:
        with (
            mock.patch.object(CHECKER, "validate_pdf_info"),
            mock.patch.object(CHECKER, "pdf_text", return_value=CHECKER.normalize(text)),
        ):
            CHECKER.validate_rendered_record(Path("unused.pdf"), record, revision=REVISION)

    def test_the_scanned_fields_are_the_high_entropy_ones_and_only_those(self) -> None:
        self.assertEqual(
            CHECKER.SCANNED_PRODUCTION_FIELDS,
            ("workflow_digest", "run_id", "seed_commit", "install_commit"),
        )
        for field in CHECKER.SCANNED_PRODUCTION_FIELDS:
            self.assertIn(field, CHECKER.PRODUCTION_FIELDS)
        for field in ("workflow_id", "workflow_version"):
            self.assertNotIn(field, CHECKER.SCANNED_PRODUCTION_FIELDS)

    def test_an_ordinary_word_workflow_id_on_the_page_is_not_a_leak(self) -> None:
        """`proper` is the workflow's id and also the subject of the document.

        This is the shape of the defect exactly: every value in the record was
        substring-matched against the extracted text, so a document about the
        Propers, produced by the `proper` workflow at version 11, failed its
        own publication gate on the word "proper" and on the number 11.
        """
        record = CHECKER.Record(
            (CHECKER.Contribution("test-model", "effort=high", CLAUDE_RUNTIME),),
            None,
            CHECKER.Production("proper", "11", "a" * 64, "b" * 16, "c" * 40, "d" * 40),
        )
        self.rendered(
            f"Last revised (UTC): {TIMESTAMP} The proper of the Mass, in its "
            f"proper order, at Psalm 11 and page 11.",
            record,
        )

    def test_every_scanned_field_is_still_refused_when_it_reaches_the_page(self) -> None:
        values = {
            "workflow_digest": "a" * 64,
            "run_id": "b" * 16,
            "seed_commit": "c" * 40,
            "install_commit": "d" * 40,
        }
        record = CHECKER.Record(
            (CHECKER.Contribution("test-model", "effort=high", CLAUDE_RUNTIME),),
            None,
            CHECKER.Production("proper", "11", *values.values()),
        )
        for field, leaked in values.items():
            with (
                self.subTest(field=field),
                self.assertRaisesRegex(ValueError, f"generation-provenance {field}"),
            ):
                self.rendered(f"Last revised (UTC): {TIMESTAMP} Run {leaked}", record)


@unittest.skipUnless(
    all(shutil.which(tool) for tool in ("pdfinfo", "pdftotext")),
    "Poppler tools are required",
)
class TheGateOnRealDocumentsTests(unittest.TestCase):
    """Run the gate the pipeline runs, on the documents it runs it against.

    Nothing did this. Every rendered-record test in this file was built from a
    fabricated `Record` and a fabricated page, and each of them passed while
    the real command failed on all thirty-four installed propers documents. A
    gate whose only evidence is a fixture is a gate nobody has run.
    """

    @classmethod
    def setUpClass(cls) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import _corpus  # noqa: PLC0415

        cls.propers = [
            (document.provider, document.leaf, issue.pdf)
            for document in _corpus.documents(extents=False)
            for issue in document.issues
            if "/propers/" in document.leaf
            and issue.kind == _corpus.FULL
            and issue.pdf
        ]

        # `pdf/` is built, never tracked. A fresh checkout holds none of it, and
        # this gate reads the PDFs that `make install` left here.
        cls.declared = len(cls.propers)
        cls.propers = [row for row in cls.propers if (ROOT / row[2]).is_file()]

    def setUp(self) -> None:
        self.assertGreater(self.declared, 0, "no propers document declares a PDF")
        if not self.propers:
            self.skipTest(f"none of the {self.declared} declared propers PDFs is built here")

    def test_the_pdf_gate_passes_on_every_installed_propers_document(self) -> None:
        for provider, leaf, pdf in self.propers:
            with self.subTest(document=f"{provider}/{leaf}"):
                CHECKER.audit_document(ROOT / "src" / provider, leaf, ROOT / pdf)

    def test_the_command_the_pipeline_runs_exits_zero(self) -> None:
        """The gate as `workflows/pipelines/proper.json` and the Makefile spell it."""
        seen = set()
        for provider, leaf, pdf in self.propers:
            if provider in seen:
                continue
            seen.add(provider)
            with self.subTest(provider=provider):
                result = subprocess.run(
                    [
                        sys.executable,
                        str(CHECKER_PATH),
                        "--provider",
                        provider,
                        "--pdf",
                        leaf,
                        pdf,
                    ],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("Generation metadata valid", result.stdout)
        self.assertTrue(seen)


class RecordedOriginAgainstRunEvidenceTests(unittest.TestCase):
    """A recorded origin may not be contradicted by the run that produced it.

    `build/tpt-runs/<run-id>/manifest.json` is what the engine wrote when the
    run was seeded: the workflow, its version, its source digest, the seed
    commit, and the arguments naming the document. It is untracked and
    therefore not always present, so this skips rather than fails when it is
    gone — but where it is present it is the primary evidence, and a document's
    own record may not disagree with it.

    This is the check that was missing. One leaf recorded `proper v10` with
    every other field `unknown` while a manifest in the tree named the run that
    produced it at v11, and the version was promoted into a structured fact out
    of prose an earlier pass had written.
    """

    RUNS = ROOT / "build" / "tpt-runs"

    @classmethod
    def setUpClass(cls) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import _corpus  # noqa: PLC0415

        cls.corpus = _corpus
        cls.manifests = []
        if cls.RUNS.is_dir():
            for path in sorted(cls.RUNS.glob("*/manifest.json")):
                try:
                    cls.manifests.append(json.loads(path.read_text(encoding="utf-8")))
                except (OSError, ValueError):
                    continue

    def setUp(self) -> None:
        if not self.manifests:
            self.skipTest("no run manifests are present under build/tpt-runs")

    def test_a_recorded_run_agrees_with_its_manifest_in_every_field(self) -> None:
        by_run = {row["run_id"]: row for row in self.manifests}
        compared = 0
        for document in self.corpus.documents(extents=False):
            produced = document.provenance.produced
            if produced is None or not produced.run_id:
                continue
            manifest = by_run.get(produced.run_id)
            if manifest is None:
                continue
            compared += 1
            with self.subTest(document=f"{document.provider}/{document.leaf}"):
                self.assertEqual(produced.workflow_id, manifest["workflow_id"])
                self.assertEqual(
                    produced.workflow_version, str(manifest["workflow_version"])
                )
                if produced.workflow_digest:
                    self.assertEqual(
                        produced.workflow_digest, manifest["workflow_digest"]
                    )
                if produced.seed_commit:
                    self.assertEqual(produced.seed_commit, manifest["repo_commit"])
                args = manifest.get("normalized_args", {})
                self.assertEqual(args.get("provider"), document.provider)
                self.assertIn(document.leaf, args.values())
        if not compared:
            self.skipTest("no document records a run this tree still holds")

    def test_a_stated_workflow_is_grounded_where_the_run_evidence_exists(self) -> None:
        """Naming a workflow while the tree holds the runs is half an answer.

        A record that states which workflow produced a document, in a tree that
        holds manifests for runs of that workflow against that very document,
        must say which of them it was. Otherwise the version is an assertion
        with evidence sitting beside it that nobody checked it against — which
        is exactly how `v10` came to be recorded for a document a v11 run wrote.
        """
        for document in self.corpus.documents(extents=False):
            produced = document.provenance.produced
            if produced is None or not produced.workflow_id:
                continue
            candidates = [
                row
                for row in self.manifests
                if row.get("workflow_id") == produced.workflow_id
                and row.get("normalized_args", {}).get("provider") == document.provider
                and document.leaf in row.get("normalized_args", {}).values()
            ]
            if not candidates:
                continue
            with self.subTest(document=f"{document.provider}/{document.leaf}"):
                self.assertTrue(
                    produced.run_id,
                    "this tree holds run manifests for this document, so the "
                    "record must name which run produced it rather than "
                    "stating a bare workflow version",
                )
                self.assertIn(
                    produced.run_id,
                    [row["run_id"] for row in candidates],
                    "the recorded run is not one of the runs this tree holds "
                    "for this document",
                )


PRE_REWRITE_PINS = (
    ROOT / "tools" / "tests" / "fixtures" / "generation-metadata"
    / "pre-rewrite-install-commits.json"
)
# Names a clone holding the history from before the rewrite of 2026-09-04, in
# which `pdf/` and `doc/` are still tracked. Only such a history can rerun the
# derivation; this one cannot, and says so rather than failing.
PRE_REWRITE_HISTORY = "TRIPTYCH_PRE_REWRITE_HISTORY"


def installs_in(history: Path, revision: str) -> dict[str, list[str]]:
    """Every commit that added or modified each installed PDF, latest first.

    The rule in `scripts/_corpus.py`, replayed in a single pass over the history
    of `pdf/` and `doc/` at `revision`, resolving renames itself, so that holding
    every record to it costs one `git log` rather than one per document.

    `--diff-filter=AMR` keeps renames in the stream so the walk can follow a
    path back through them, and only `A` and `M` entries are recorded as
    installs: a pure rename moves a path without installing anything, which is
    exactly the distinction that decides this derivation. Three commits in that
    history are pure renames of the whole tree — `doc/` to `pdf/`, and two
    renumberings of the propers registries — and without it every document in
    the corpus would name one of them.
    """
    result = subprocess.run(
        ["git", "-C", str(history), "log", "--format=C %H", "--name-status",
         "--diff-filter=AMR", "-M", revision, "--", "pdf/", "doc/"],
        capture_output=True, text=True, check=False,
    )
    if result.returncode:
        raise AssertionError(
            f"git log over {history} at {revision} failed: "
            f"{result.stderr.strip()}"
        )
    # Walked newest first, so `alias` maps the name a path had at this point
    # in history to the name it has at `revision`.
    alias: dict[str, str] = {}
    installs: dict[str, list[str]] = {}
    commit = None
    for line in result.stdout.splitlines():
        if line.startswith("C "):
            commit = line[2:].strip()
            continue
        if not line.strip():
            continue
        parts = line.split("\t")
        if parts[0].startswith("R"):
            old, new = parts[1], parts[2]
            alias[old] = alias.pop(new, new)
        else:
            path = parts[1]
            installs.setdefault(alias.get(path, path), []).append(commit)
    return installs


@unittest.skipUnless(shutil.which("git"), "git is required")
class InstallCommitDerivationTests(unittest.TestCase):
    """The backfilled install commits, and the rule that produced them.

    They were derived from the history of `pdf/` rather than recorded by the
    run that installed each artifact, and a derivation nobody can rerun is a
    derivation nobody can check. The rule is written out in
    `scripts/_corpus.py` beside the field it produces:

        git log --follow --diff-filter=AM --format=%H -1 -- pdf/<...>.pdf

    The rewrite of 2026-09-04 took that history away: `pdf/` and `doc/` were
    removed from every commit and every commit was renamed, so this history
    holds neither the paths the rule walks nor the commits the records name.
    The rule was therefore run on 2026-09-23 against a clone of the pre-rewrite
    history, and its answers are pinned in `PRE_REWRITE_PINS` with the
    revisions they were taken at. It was run at two revisions: the newest
    pre-rewrite main commit that clone holds, which is what the record claims
    (the latest install), and the backfill commit, which is what the values
    were derived at.

    In this history the corpus is held to the pins. The derivation itself
    reruns only when `TRIPTYCH_PRE_REWRITE_HISTORY` names a pre-rewrite
    clone.
    """

    @classmethod
    def setUpClass(cls) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import _corpus  # noqa: PLC0415

        cls.corpus = _corpus
        cls.pins = json.loads(PRE_REWRITE_PINS.read_text(encoding="utf-8"))
        cls.documents = {}
        cls.recorded = {}
        for document in _corpus.documents(extents=False):
            key = f"{document.provider}/{document.leaf}"
            pdf = next(
                (issue.pdf for issue in document.issues
                 if issue.kind == _corpus.FULL and issue.pdf),
                None,
            )
            cls.documents[key] = pdf
            produced = document.provenance.produced
            if produced is not None and produced.install_commit:
                cls.recorded[key] = produced.install_commit

    def test_the_rule_is_written_where_the_field_is_defined(self) -> None:
        rule = (ROOT / "scripts" / "_corpus.py").read_text(encoding="utf-8")
        self.assertIn("--diff-filter=AM", rule)
        self.assertIn("--follow", rule)
        self.assertIn(PRE_REWRITE_PINS.relative_to(ROOT).as_posix(), rule)
        self.assertIn(PRE_REWRITE_HISTORY, rule)

    def test_no_install_commit_is_recorded_that_was_not_derived(self) -> None:
        """Nothing new appears, and `unknown` stays unknown.

        No history since the rewrite can derive an install commit, so a value
        a record gains now was not derived by anything; and a record may carry
        only a value the pre-rewrite history derived for that same document at
        that same path.
        """
        pinned = self.pins["documents"]
        self.assertTrue(self.recorded, "no record carries an install commit")
        for key, value in sorted(self.recorded.items()):
            with self.subTest(document=key):
                self.assertTrue(
                    key in pinned,
                    f"{key}: an install commit no pre-rewrite derivation produced; "
                    "installed PDFs are not tracked since 2026-09-04, so a "
                    "record written since has nothing to name and states "
                    "`unknown`",
                )
                pin = pinned[key]
                self.assertEqual(self.documents[key], pin["pdf"])
                self.assertIn(
                    value, {pin["at_backfill"], pin["latest_install"]},
                    "the recorded value is not one the pre-rewrite history "
                    "derived for this document",
                )

    def test_every_recorded_install_commit_is_that_pdf_s_latest_install(self) -> None:
        """What the field claims: the last commit that installed these bytes."""
        main = self.pins["revisions"]["main"]["commit"]
        for key, value in sorted(self.recorded.items()):
            pin = self.pins["documents"].get(key)
            if pin is None:
                continue  # refused by the test above, not twice
            with self.subTest(document=key):
                self.assertEqual(
                    value, pin["latest_install"],
                    f"the latest install at pre-rewrite main {main[:9]} is "
                    f"{pin['latest_install'][:9]}, not the recorded "
                    f"{value[:9]}. {self.pins['finding']}",
                )

    def test_every_pin_is_a_document_here_and_a_commit_this_history_renamed(
        self,
    ) -> None:
        """The pins are pre-rewrite names, each tied to its name here."""
        for key, pin in self.pins["documents"].items():
            with self.subTest(document=key):
                self.assertTrue(key in self.documents, f"a pin for no document: {key}")
        named = {
            commit
            for pin in self.pins["documents"].values()
            for commit in (pin["at_backfill"], pin["latest_install"])
        } | {
            revision["commit"]
            for revision in self.pins["revisions"].values()
        }
        self.assertLessEqual(named, set(self.pins["commits"]))
        for commit, entry in self.pins["commits"].items():
            with self.subTest(commit=commit):
                shown = subprocess.run(
                    ["git", "log", "-1", "--format=%s%x00%aI",
                     entry["post_rewrite"]],
                    cwd=ROOT, capture_output=True, text=True, check=False,
                )
                self.assertEqual(
                    shown.returncode, 0,
                    f"{entry['post_rewrite']} is not in this history",
                )
                self.assertEqual(
                    shown.stdout.strip().split("\0"),
                    [entry["subject"], entry["author_date"]],
                )

    def test_the_pins_are_what_the_pre_rewrite_history_derives(self) -> None:
        """The derivation, rerun, where a history that can run it is named."""
        named = os.environ.get(PRE_REWRITE_HISTORY)
        if not named:
            self.skipTest(
                f"set {PRE_REWRITE_HISTORY} to a clone holding the history "
                "from before the 2026-09-04 rewrite to rerun the install-"
                "commit derivation; this history lost pdf/ and doc/ in that "
                "rewrite, so here the corpus is held to the pins instead"
            )
        history = Path(named)
        for role, field in (("main", "latest_install"),
                            ("backfill", "at_backfill")):
            revision = self.pins["revisions"][role]["commit"]
            with self.subTest(revision=role):
                present = subprocess.run(
                    ["git", "-C", str(history), "cat-file", "-e",
                     f"{revision}^{{commit}}"],
                    capture_output=True, check=False,
                )
                self.assertEqual(
                    present.returncode, 0,
                    f"{history} does not hold {revision}, so it is not the "
                    "pre-rewrite history",
                )
                installs = installs_in(history, revision)
                for key, pin in self.pins["documents"].items():
                    with self.subTest(document=key):
                        history_of = installs.get(pin["pdf"], [])
                        self.assertTrue(
                            history_of, f"no install of {pin['pdf']}")
                        self.assertEqual(history_of[0], pin[field])
            for commit, entry in self.pins["commits"].items():
                with self.subTest(commit=commit):
                    shown = subprocess.run(
                        ["git", "-C", str(history), "log", "-1",
                         "--format=%s%x00%aI", commit],
                        capture_output=True, text=True, check=False,
                    )
                    self.assertEqual(
                        shown.stdout.strip().split("\0"),
                        [entry["subject"], entry["author_date"]],
                    )


@unittest.skipUnless(
    all(shutil.which(tool) for tool in ("pdflatex", "pdfinfo", "pdftotext")),
    "TeX and Poppler tools are required",
)
class ProductionRecordIsInertTests(unittest.TestCase):
    """Backfilling provenance had to leave every accepted PDF byte-identical.

    134 leaves were already reviewed, installed and hash-pinned when this record
    was added, and `installed-pdf-matches-accepted` byte-compares each installed
    PDF against the artifact its review accepted. A record that printed even one
    space would have invalidated all of them at once. So the macro renders
    nothing, and this compiles the same document with and without the record to
    show that nothing is exactly what it renders.
    """

    def compile(self, body: str, where: Path) -> bytes:
        where.mkdir()
        (where / "document.revision.tex").write_text(REVISION.tex(), encoding="utf-8")
        source = where / "main.tex"
        preamble = ROOT / "src/common/preamble.tex"
        source.write_text(
            rf"\input{{{preamble.as_posix()}}}"
            "\n"
            r"\hypersetup{pdftitle={Inertness test},pdfsubject={Inertness test}}"
            "\n"
            r"\begin{document}"
            "\nSome body text, so the page has something to typeset and a rebuild\n"
            "has something to move if anything moves at all.\n"
            "\n" + r"\clearpage" + "\n\n" + body + r"\end{document}" + "\n",
            encoding="utf-8",
        )
        environment = os.environ.copy()
        environment.update(
            TZ="UTC", SOURCE_DATE_EPOCH="1000000000", FORCE_SOURCE_DATE="1"
        )
        for _ in range(2):
            result = subprocess.run(
                [
                    "pdflatex",
                    "-interaction=nonstopmode",
                    "-halt-on-error",
                    "-jobname=document",
                    f"-output-directory={where}",
                    str(source),
                ],
                cwd=where,
                env=environment,
                check=False,
                capture_output=True,
                text=True,
                timeout=120,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return (where / "document.pdf").read_bytes()

    def test_adding_the_record_moves_no_byte_of_the_rendered_pdf(self) -> None:
        without = CONTRIBUTION + "\n"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            before = self.compile(without, root / "before")
            after = self.compile(
                RECORDED_PROVENANCE + "\n" + without,
                root / "after",
            )
        self.assertEqual(
            hashlib.sha256(before).hexdigest(), hashlib.sha256(after).hexdigest()
        )

    def test_the_macro_that_carries_the_record_typesets_nothing(self) -> None:
        """The mechanism, stated where a reader of the preamble will find it."""
        preamble = (ROOT / "src/common/preamble.tex").read_text(encoding="utf-8")
        self.assertIn(
            r"\newcommand{\AIGenerationProvenance}[6]{\ignorespaces}", preamble
        )


if __name__ == "__main__":
    unittest.main()
