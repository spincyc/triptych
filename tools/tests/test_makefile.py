#!/usr/bin/env python3
"""Focused regression tests for the PDF build and validation graph."""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import tempfile
import time
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]


class MakefileBuildGraphTests(unittest.TestCase):
    def setUp(self) -> None:
        scratch = REPOSITORY_ROOT / ".scratch/prepared-publisher/make-tests"
        scratch.mkdir(parents=True, exist_ok=True)
        self.temporary_directory = tempfile.TemporaryDirectory(prefix="makefile-", dir=scratch)
        self.root = Path(self.temporary_directory.name)
        shutil.copy2(REPOSITORY_ROOT / "Makefile", self.root / "Makefile")
        (self.root / "make").mkdir()
        shutil.copy2(REPOSITORY_ROOT / "make/workflows.mk", self.root / "make/workflows.mk")
        shutil.copy2(REPOSITORY_ROOT / "make/browser-data.mk", self.root / "make/browser-data.mk")
        shutil.copy2(
            REPOSITORY_ROOT / "requirements-public-alpha.txt",
            self.root / "requirements-public-alpha.txt",
        )

        (self.root / "src/gpt/common").mkdir(parents=True)
        (self.root / "src/gpt/common/preamble.tex").write_text(
            "% shared render dependency\n", encoding="utf-8"
        )
        curriculum_shared = (
            self.root / "src/gpt/curriculums/ecclesiastical-latin/shared"
        )
        curriculum_shared.mkdir(parents=True)
        (curriculum_shared / "course-format.sty").write_text(
            "% curriculum-wide render dependency\n", encoding="utf-8"
        )
        curriculum_research = (
            self.root / "src/gpt/curriculums/ecclesiastical-latin/research"
        )
        curriculum_research.mkdir()
        (curriculum_research / "curriculum-map.md").write_text(
            "# Fake curriculum map\n", encoding="utf-8"
        )
        for document in ("demo-a", "demo-b"):
            leaf = self.root / "src/gpt" / document
            (leaf / "research").mkdir(parents=True)
            (leaf / "main.tex").write_text("\\input{body}\n", encoding="utf-8")
            (leaf / "body.tex").write_text(f"{document}\n", encoding="utf-8")
            (leaf / "generation-metadata.tex").write_text(
                "metadata\n", encoding="utf-8"
            )
            (leaf / "research/notes.md").write_text("notes\n", encoding="utf-8")

        scripts = self.root / "scripts"
        scripts.mkdir()
        shutil.copy2(REPOSITORY_ROOT / "scripts/_document_types.py", scripts / "_document_types.py")
        (scripts / "_browser_data.py").write_text(
            "import sys\nfrom pathlib import Path\n"
            "args = sys.argv[1:]\n"
            "fam = args[args.index('--family') + 1]\n"
            "out = Path(args[args.index('--out') + 1])\n"
            "stamps = out / '.stamps'\n"
            "stamps.mkdir(parents=True, exist_ok=True)\n"
            "(stamps / f'{fam}.stamp').write_text('ok\\n', encoding='utf-8')\n",
            encoding="utf-8",
        )
        (scripts / "check_tracked_file_sizes.py").write_text("pass\n")
        (scripts / "_catena.py").write_text(
            "import sys\nassert sys.argv[1:] == ['check']\n", encoding="utf-8"
        )
        library = self.root / "tools"
        library.mkdir(parents=True)
        (self.root / "tools" / "tests").mkdir()
        (self.root / "tools/tests/test_curriculum_liturgical_rights.py").write_text(
            """import os
import unittest


class CurriculumLiturgicalRightsTests(unittest.TestCase):
    def test_gate_was_invoked(self):
        with open(os.environ["MAKE_TEST_CURRICULUM_RIGHTS_LOG"], "a", encoding="utf-8") as log:
            log.write("check\\n")

    test_hash_only_registry_is_complete_and_well_formed = test_gate_was_invoked
    test_allowlist_exactly_matches_tracked_curriculum_sources = test_gate_was_invoked
    test_unavailable_dispositions_cover_affected_stable_ids = test_gate_was_invoked
    test_scanner_is_location_and_surface_sensitive = test_gate_was_invoked
    test_tex_control_words_cannot_hide_a_window = test_gate_was_invoked
""",
            encoding="utf-8",
        )
        # The commentary-corpus gate composes two unit-test modules after its
        # CLI checks. Keep these fixture modules observable just like the
        # curriculum-rights gate, without running source-domain tests here.
        for module in ("test_harvest_work_identity", "test_commentary_mass_inheritance"):
            (self.root / "tools/tests" / f"{module}.py").write_text(
                "import os\nimport unittest\n\n"
                "class CommentaryCorpusGateTests(unittest.TestCase):\n"
                "    def test_gate_was_invoked(self):\n"
                "        with open(os.environ['MAKE_TEST_COMMENTARY_CORPUS_LOG'], 'a') as log:\n"
                f"            log.write({module!r} + '\\n')\n",
                encoding="utf-8",
            )
        for module in ("test_generated_proper_chronology_freshness", "test_generated_documents_freshness",
                       "test_septuagint", "test_septuagint_crosswalk", "test_site_languages"):
            (self.root / "tools/tests" / f"{module}.py").write_text(
                "import unittest\n\nclass AssemblyGateTests(unittest.TestCase):\n"
                "    def test_gate_was_invoked(self):\n        pass\n", encoding="utf-8")
        launcher = self.root / "tools" / "tpt"
        launcher.write_text(
            """#!/usr/bin/env python3
import os
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
target = os.path.join(root, "tools", sys.argv[1])
if not os.path.exists(target):
    sys.stderr.write("stub tpt: no fake tool for %s\\n" % sys.argv[1])
    raise SystemExit(127)
os.execv(target, [target] + sys.argv[2:])
""",
            encoding="utf-8",
        )
        launcher.chmod(0o755)
        self.checker = library / "check-generation-metadata"
        self.checker.write_text(
            """#!/bin/sh
printf '%s\\n' "$*" >> "$MAKE_TEST_CHECK_LOG"
last=
for argument do
    last=$argument
done
if [ "$3" = --pdf ] && [ ! -f "$last" ]; then
    exit 1
fi
""",
            encoding="utf-8",
        )
        self.checker.chmod(0o755)

        self.structure_checker = library / "check-curriculum-structure"
        self.structure_checker.write_text(
            """#!/usr/bin/env python3
import os
import sys
from pathlib import Path

arguments = sys.argv[1:]
with open(os.environ["MAKE_TEST_STRUCTURE_LOG"], "a", encoding="utf-8") as log:
    log.write(" ".join(arguments) + "\\n")
if "--sources-only" not in arguments:
    for option in ("--toc", "--out", "--pdf"):
        value = Path(arguments[arguments.index(option) + 1])
        if not value.is_file():
            raise SystemExit(f"missing {option}: {value}")
""",
            encoding="utf-8",
        )
        self.structure_checker.chmod(0o755)

        self.pdf_review = library / "pdf-review"
        self.pdf_review.write_text(
            """#!/usr/bin/env python3
import os
import sys

with open(os.environ["MAKE_TEST_REVIEW_LOG"], "a", encoding="utf-8") as log:
    log.write(" ".join(sys.argv[1:]) + "\\n")
""",
            encoding="utf-8",
        )
        self.pdf_review.chmod(0o755)

        self.source_library = library / "source-library"
        self.source_library.write_text(
            """#!/usr/bin/env python3
import os
import sys

with open(os.environ["MAKE_TEST_SOURCE_LIBRARY_LOG"], "a", encoding="utf-8") as log:
    log.write(" ".join(sys.argv[1:]) + "\\n")
with open(os.environ["MAKE_TEST_SOURCE_GATE_ORDER_LOG"], "a", encoding="utf-8") as log:
    log.write("library\\n")
""",
            encoding="utf-8",
        )
        self.source_library.chmod(0o755)

        self.source_reader = library / "source-reader"
        self.source_reader.write_text(
            """#!/usr/bin/env python3
import os
import sys

with open(os.environ["MAKE_TEST_SOURCE_READER_LOG"], "a", encoding="utf-8") as log:
    log.write(" ".join(sys.argv[1:]) + "\\n")
""",
            encoding="utf-8",
        )
        self.source_reader.chmod(0o755)

        # The deployment-source gate composes these read-only validators.  This
        # build-graph test exercises their ordering and arguments, not their
        # domain implementations, so deterministic no-op stubs are sufficient.
        for tool_name in (
            "act-history",
            "document-schema",
            "artifact-store",
            "snapshot-store",
            "document-library",
            "calendar-days",
            "calendar-ics",
            "reading-plan-ics",
            "corpus-index",
            "index-bible",
            "check-calendar-masses",
            "check-pdf-anchors",
            "mass-propers",
            "calendar-rubrics",
            "mass-ordinary",
        ):
            fake = library / tool_name
            fake.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
            fake.chmod(0o755)
        (scripts / "_papal_input_receipt.py").write_text(
            "import sys\nassert sys.argv[1:] == ['check']\n", encoding="utf-8"
        )
        # The fixture is not a git work tree, so it cannot derive a revision
        # stamp; this writes a fixed one the way the real tool does, only when
        # it changes, so the graph's rebuild behaviour is what is under test.
        (scripts / "_edition_revision.py").write_text(
            "import sys\nfrom pathlib import Path\n"
            "arguments = sys.argv[1:]\n"
            "assert arguments[0] == 'write', arguments\n"
            "out = Path(arguments[arguments.index('--out') + 1])\n"
            "text = '\\\\AIDocumentRevisionTimestamp{2026-01-01T00:00:00Z}\\n'\n"
            "if not out.is_file() or out.read_text() != text:\n"
            "    out.parent.mkdir(parents=True, exist_ok=True)\n"
            "    out.write_text(text)\n",
            encoding="utf-8",
        )

        self.source_inventory = library / "source-inventory"
        self.source_inventory.write_text(
            """#!/usr/bin/env python3
import os
import sys

with open(os.environ["MAKE_TEST_SOURCE_INVENTORY_LOG"], "a", encoding="utf-8") as log:
    log.write(" ".join(sys.argv[1:]) + "\\n")
with open(os.environ["MAKE_TEST_SOURCE_GATE_ORDER_LOG"], "a", encoding="utf-8") as log:
    log.write("inventory\\n")
""",
            encoding="utf-8",
        )
        self.source_inventory.chmod(0o755)

        self.source_family_migration = library / "source-family-migration"
        self.source_family_migration.write_text(
            """#!/usr/bin/env python3
import os
import sys

with open(os.environ["MAKE_TEST_SOURCE_FAMILY_MIGRATION_LOG"], "a", encoding="utf-8") as log:
    log.write(" ".join(sys.argv[1:]) + "\\n")
with open(os.environ["MAKE_TEST_SOURCE_GATE_ORDER_LOG"], "a", encoding="utf-8") as log:
    log.write("family\\n")
""",
            encoding="utf-8",
        )
        self.source_family_migration.chmod(0o755)

        # `check-sources` also asks the commentary index whether every
        # container record is entered in the containment inventory.
        self.commentary_work_index = library / "commentary-work-index"
        self.commentary_work_index.write_text(
            """#!/usr/bin/env python3
import os
import sys

with open(os.environ["MAKE_TEST_COMMENTARY_WORK_INDEX_LOG"], "a", encoding="utf-8") as log:
    log.write(" ".join(sys.argv[1:]) + "\\n")
""",
            encoding="utf-8",
        )
        self.commentary_work_index.chmod(0o755)

        self.harvest = library / "harvest"
        self.harvest.write_text(
            "#!/bin/sh\nprintf '%s\\n' \"$*\" >> \"$MAKE_TEST_HARVEST_LOG\"\n",
            encoding="utf-8",
        )
        self.harvest.chmod(0o755)

        self.pdflatex = scripts / "fake-pdflatex"
        self.pdflatex.write_text(
            """#!/bin/sh
printf '%s\\n' "$*" >> "$MAKE_TEST_LATEX_LOG"
printf '%s\\n' "$MAKEFLAGS" >> "$MAKE_TEST_FLAGS_LOG"
output_directory=
job_name=
for argument do
    case "$argument" in
        -output-directory=*) output_directory=${argument#*=} ;;
        -jobname=*) job_name=${argument#*=} ;;
    esac
done
mkdir -p "$output_directory"
printf 'test PDF for %s\\n' "$job_name" > "$output_directory/$job_name.pdf"
: > "$output_directory/$job_name.toc"
: > "$output_directory/$job_name.out"
""",
            encoding="utf-8",
        )
        self.pdflatex.chmod(0o755)

        self.check_log = self.root / "checker.log"
        self.structure_log = self.root / "structure.log"
        self.latex_log = self.root / "latex.log"
        self.flags_log = self.root / "flags.log"
        self.review_log = self.root / "review.log"
        self.source_library_log = self.root / "source-library.log"
        self.source_reader_log = self.root / "source-reader.log"
        self.source_inventory_log = self.root / "source-inventory.log"
        self.source_family_migration_log = self.root / "source-family-migration.log"
        self.source_gate_order_log = self.root / "source-gate-order.log"
        self.commentary_work_index_log = self.root / "commentary-work-index.log"
        self.curriculum_rights_log = self.root / "curriculum-rights.log"
        self.harvest_log = self.root / "harvest.log"
        self.commentary_corpus_log = self.root / "commentary-corpus.log"
        self.pacman_log = self.root / "pacman.log"
        self.codex_log = self.root / "codex.log"
        self.environment = os.environ.copy()
        self.environment.update(
            {
                "MAKE_TEST_CHECK_LOG": str(self.check_log),
                "MAKE_TEST_STRUCTURE_LOG": str(self.structure_log),
                "MAKE_TEST_LATEX_LOG": str(self.latex_log),
                "MAKE_TEST_FLAGS_LOG": str(self.flags_log),
                "MAKE_TEST_REVIEW_LOG": str(self.review_log),
                "MAKE_TEST_SOURCE_LIBRARY_LOG": str(self.source_library_log),
                "MAKE_TEST_SOURCE_READER_LOG": str(self.source_reader_log),
                "MAKE_TEST_SOURCE_INVENTORY_LOG": str(self.source_inventory_log),
                "MAKE_TEST_SOURCE_FAMILY_MIGRATION_LOG": str(
                    self.source_family_migration_log
                ),
                "MAKE_TEST_SOURCE_GATE_ORDER_LOG": str(self.source_gate_order_log),
                "MAKE_TEST_COMMENTARY_WORK_INDEX_LOG": str(
                    self.commentary_work_index_log
                ),
                "MAKE_TEST_CURRICULUM_RIGHTS_LOG": str(
                    self.curriculum_rights_log
                ),
                "MAKE_TEST_HARVEST_LOG": str(self.harvest_log),
                "MAKE_TEST_COMMENTARY_CORPUS_LOG": str(self.commentary_corpus_log),
                "MAKE_TEST_PACMAN_LOG": str(self.pacman_log),
                "MAKE_TEST_CODEX_LOG": str(self.codex_log),
                "PATH": f"{scripts}:{self.environment['PATH']}",
                "PDFLATEX": str(self.pdflatex),
            }
        )

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def run_make(self, *arguments: str, check: bool = True) -> subprocess.CompletedProcess[str]:
        result = subprocess.run(
            ["make", "--no-print-directory", *arguments],
            cwd=self.root,
            env=self.environment,
            text=True,
            capture_output=True,
            check=False,
        )
        if check and result.returncode:
            self.fail(
                f"make {' '.join(arguments)} failed ({result.returncode})\n"
                f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
            )
        return result

    @staticmethod
    def lines(path: Path) -> list[str]:
        if not path.exists():
            return []
        return path.read_text(encoding="utf-8").splitlines()

    def clear_logs(self) -> None:
        self.check_log.write_text("", encoding="utf-8")
        self.structure_log.write_text("", encoding="utf-8")
        self.latex_log.write_text("", encoding="utf-8")
        self.flags_log.write_text("", encoding="utf-8")
        self.review_log.write_text("", encoding="utf-8")
        self.source_library_log.write_text("", encoding="utf-8")
        self.source_reader_log.write_text("", encoding="utf-8")
        self.source_inventory_log.write_text("", encoding="utf-8")
        self.source_family_migration_log.write_text("", encoding="utf-8")
        self.source_gate_order_log.write_text("", encoding="utf-8")
        self.commentary_work_index_log.write_text("", encoding="utf-8")
        self.curriculum_rights_log.write_text("", encoding="utf-8")
        self.harvest_log.write_text("", encoding="utf-8")
        self.commentary_corpus_log.write_text("", encoding="utf-8")

    @staticmethod
    def sha256(path: Path) -> str:
        return hashlib.sha256(path.read_bytes()).hexdigest()

    @staticmethod
    def stamp_fields(path: Path) -> dict[str, str]:
        return dict(line.split("=", 1) for line in path.read_text(encoding="utf-8").splitlines())

    def test_direct_and_explicit_pdf_build_each_validate_a_new_pdf_once(self) -> None:
        self.run_make("build/gpt/demo-a.pdf")
        self.assertEqual(len(self.lines(self.latex_log)), 2)
        self.assertEqual(len(self.lines(self.check_log)), 2)  # own source + own PDF
        build_pdf = self.root / "build/gpt/demo-a.pdf"
        stamp = self.root / "build/gpt/.metadata/demo-a.ok"
        self.assertEqual(
            self.stamp_fields(stamp),
            {
                "schema": "1",
                "provider": "gpt",
                "document": "demo-a",
                "pdf_sha256": self.sha256(build_pdf),
                "validator_sha256": self.sha256(self.checker),
            },
        )

        shutil.rmtree(self.root / "build")
        self.clear_logs()
        result = self.run_make("pdf", "PDF_JOBS=2")
        self.assertEqual(len(self.lines(self.latex_log)), 4)
        self.assertEqual(len(self.lines(self.check_log)), 5)  # global + two source/PDF pairs
        self.assertTrue(all("-j2" in flags for flags in self.lines(self.flags_log)))
        self.assertNotIn("resetting jobserver", result.stderr)
        self.assertNotIn("jobserver unavailable", result.stderr)
        for document in ("demo-a", "demo-b"):
            self.assertTrue((self.root / f"build/gpt/{document}.pdf").is_file())
            document_pdf = self.root / f"build/gpt/{document}.pdf"
            document_stamp = self.root / f"build/gpt/.metadata/{document}.ok"
            self.assertEqual(
                self.stamp_fields(document_stamp)["pdf_sha256"],
                self.sha256(document_pdf),
            )

        self.clear_logs()
        self.run_make("-j4", "pdf")
        self.assertEqual(self.lines(self.latex_log), [])
        self.assertEqual(len(self.lines(self.check_log)), 3)  # global + two sources

    def test_mass_ordinary_checks_seating_after_both_browser_products(self) -> None:
        self.environment.pop("TRIPTYCH_BROWSER_DATA_PREPARED", None)
        (self.root / "tools/mass-ordinary").write_text(
            "#!/bin/sh\n"
            'test "$1" = check && test -f data/.stamps/ordinary.stamp && '
            "test -f data/.stamps/propers.stamp\n",
            encoding="utf-8",
        )
        self.run_make("-j4", "BROWSER_DATA_DIR=data", "check-mass-ordinary")

    def test_check_sources_invokes_validation_without_building(self) -> None:
        inventory = self.root / "src/sources/inventories/publications-v1.toml"
        inventory.parent.mkdir(parents=True, exist_ok=True)
        inventory.write_text("")
        self.run_make("check-sources")
        self.assertEqual(self.lines(self.source_library_log), ["validate"])
        self.assertEqual(self.lines(self.source_reader_log), [])
        self.assertEqual(self.lines(self.source_inventory_log), [
            "check --review src/sources/inventories/classification-review-v1.toml "
            "src/sources/inventories/publications-v1.toml"])
        self.assertEqual(self.lines(self.source_family_migration_log), ["check"])
        self.assertEqual(self.lines(self.commentary_work_index_log),
                         ["containment", "standing", "formulary", "build-corpus --check", "audit",
                          "queue --register docs/catena-collection.md --check --plain"])
        self.assertEqual(self.lines(self.source_gate_order_log), ["library", "inventory", "family"])
        self.assertEqual(self.lines(self.harvest_log), ["promote --check --json"])
        self.assertEqual(self.lines(self.commentary_corpus_log),
                         ["test_harvest_work_identity", "test_commentary_mass_inheritance"])
        self.assertEqual(self.lines(self.curriculum_rights_log), [])
        self.assertEqual(self.lines(self.latex_log), [])
        self.assertEqual(self.lines(self.check_log), [])

    def test_explicit_research_gate_retains_full_evidence_and_projection_audits(self) -> None:
        inventory = self.root / "src/sources/inventories/publications-v1.toml"
        inventory.parent.mkdir(parents=True, exist_ok=True)
        inventory.write_text("")
        self.run_make("check-research-sources")
        self.assertEqual(self.lines(self.curriculum_rights_log), ["check"] * 5)
        self.assertEqual(self.lines(self.source_library_log),
                         ["validate", "validate --full-evidence"])
        self.assertEqual(self.lines(self.source_reader_log),
                         ["check", "structure --check"])
        self.assertEqual(
            self.lines(self.source_inventory_log),
            [
                "check --review "
                "src/sources/inventories/classification-review-v1.toml "
                "src/sources/inventories/publications-v1.toml"
            ],
        )
        self.assertEqual(self.lines(self.source_family_migration_log), ["check"])
        self.assertEqual(
            self.lines(self.commentary_work_index_log),
            ["containment", "standing", "formulary", "build-corpus --check"],
        )
        self.assertEqual(
            self.lines(self.source_gate_order_log),
            ["library", "library", "inventory", "family"],
        )
        self.assertEqual(self.lines(self.harvest_log), ["promote --check --json"])
        self.assertEqual(
            self.lines(self.commentary_corpus_log),
            ["test_harvest_work_identity", "test_commentary_mass_inheritance"],
        )
        self.assertEqual(self.lines(self.latex_log), [])
        self.assertEqual(self.lines(self.check_log), [])

    def test_doc_scopes_source_validation_and_rejects_own_defect_before_tex(self) -> None:
        # Source validation itself is exercised with the real checker in
        # ScopedGenerationMetadataTests; this fixture proves build selection
        # and fail-before-TeX ordering without manufacturing a rendered PDF.
        self.checker.write_text(self.checker.read_text() + '''
if [ "$3" = --document ]; then
    [ -f "src/gpt/$4/generation-metadata.tex" ] || exit 41
elif [ "$#" -eq 2 ]; then
    [ ! -f src/gpt/unrelated/main.tex ] || exit 42
fi
''')
        unrelated = self.root / "src/gpt/unrelated"
        unrelated.mkdir()
        (unrelated / "main.tex").write_text("% unfinished sibling\n")
        self.run_make("doc", "DOC=demo-a")
        self.assertEqual(self.lines(self.check_log)[0], "--provider gpt --document demo-a")
        self.assertEqual(len(self.lines(self.latex_log)), 2)
        self.clear_logs()
        (self.root / "src/gpt/demo-b/generation-metadata.tex").unlink()
        result = self.run_make("doc", "DOC=demo-b", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.lines(self.latex_log), [])
        for target in ("pdf", "check-metadata"):
            with self.subTest(target=target):
                self.clear_logs()
                result = self.run_make(target, check=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(self.lines(self.check_log)[0], "--provider gpt")
                self.assertEqual(self.lines(self.latex_log), [])

    def test_doc_revalidates_cached_checker_and_detects_old_mtime_pdf_tampering(self) -> None:
        self.run_make("doc", "DOC=demo-a")
        time.sleep(0.02)
        self.checker.write_text(self.checker.read_text() + "# revised validator\n")
        self.clear_logs()
        self.run_make("doc", "DOC=demo-a")
        self.assertEqual(self.lines(self.latex_log), [])

        self.assertEqual(self.lines(self.check_log), [
            "--provider gpt --document demo-a",
            "--provider gpt --pdf demo-a build/gpt/demo-a.pdf",
        ])
        pdf = self.root / "build/gpt/demo-a.pdf"
        before = pdf.stat()
        pdf.write_bytes(b"tampered cached artifact\n")
        os.utime(pdf, ns=(before.st_atime_ns, before.st_mtime_ns))
        self.clear_logs()
        result = self.run_make("doc", "DOC=demo-a", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Validation stamp does not match current PDF/checker", result.stderr)
        self.assertEqual(self.lines(self.latex_log), [])

    def test_deleted_metadata_rejects_cached_doc_and_direct_pdf_without_tex(self) -> None:
        self.checker.write_text(self.checker.read_text() + '''
if [ "$3" = --document ]; then
    [ -f "src/gpt/$4/generation-metadata.tex" ] || exit 41
fi
''')
        self.run_make("doc", "DOC=demo-a")
        (self.root / "src/gpt/demo-a/generation-metadata.tex").unlink()
        for arguments in (("doc", "DOC=demo-a"), ("build/gpt/demo-a.pdf",)):
            with self.subTest(arguments=arguments):
                self.clear_logs()
                result = self.run_make(*arguments, check=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(self.lines(self.check_log), ["--provider gpt --document demo-a"])
                self.assertEqual(self.lines(self.latex_log), [])

    def test_single_builds_scope_sources_and_reject_cached_provenance_defects(self) -> None:
        self.checker.write_text(self.checker.read_text() + '''
if [ "$3" = --document ]; then
    [ -f "src/gpt/$4/generation-metadata.tex" ] || exit 41
    grep -qx metadata "src/gpt/$4/generation-metadata.tex" || exit 43
elif [ "$#" -eq 2 ]; then
    [ ! -f src/gpt/unrelated/main.tex ] || exit 42
fi
''')
        unrelated = self.root / "src/gpt/unrelated"
        unrelated.mkdir()
        (unrelated / "main.tex").write_text("% unfinished sibling\n")
        for document, arguments in (
            ("demo-a", ("doc", "DOC=demo-a")),
            ("demo-b", ("build/gpt/.metadata/demo-b.verify",)),
        ):
            with self.subTest(arguments=arguments):
                self.clear_logs()
                self.run_make(*arguments)
                built = self.root / f"build/gpt/{document}.pdf"
                original_bytes = built.read_bytes()
                self.assertEqual(self.lines(self.check_log), [
                    f"--provider gpt --document {document}",
                    f"--provider gpt --pdf {document} build/gpt/{document}.pdf",
                ])
                metadata = self.root / f"src/gpt/{document}/generation-metadata.tex"
                metadata_stat = metadata.stat()
                metadata.unlink()
                for defect in ("deleted", "invalid"):
                    with self.subTest(defect=defect):
                        if defect == "invalid":
                            metadata.write_text("invalid provenance\n")
                            os.utime(metadata, ns=(metadata_stat.st_atime_ns, metadata_stat.st_mtime_ns))
                        self.clear_logs()
                        result = self.run_make(*arguments, check=False)
                        self.assertNotEqual(result.returncode, 0)
                        self.assertEqual(self.lines(self.check_log), [f"--provider gpt --document {document}"])
                        self.assertEqual(self.lines(self.latex_log), [])
                        self.assertEqual(built.read_bytes(), original_bytes)
                metadata.write_text("metadata\n")
                os.utime(metadata, ns=(metadata_stat.st_atime_ns, metadata_stat.st_mtime_ns))
                built_stat = built.stat()
                built.write_bytes(b"tampered cached artifact\n")
                os.utime(built, ns=(built_stat.st_atime_ns, built_stat.st_mtime_ns))
                self.clear_logs()
                result = self.run_make(*arguments, check=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Validation stamp does not match current PDF/checker", result.stderr)
                self.assertEqual(self.lines(self.latex_log), [])

    def test_doc_verification_chain_builds_both_derived_companions(self) -> None:
        checker = self.root / "tools/check-proper-components"
        checker.write_text('''#!/bin/sh
case "$*" in
    *--list-derived*) echo demo-a-synthesis; echo demo-a-homily ;;
esac
''')
        checker.chmod(0o755)
        (self.root / "src/gpt/demo-a/proper-components.toml").write_text("schema = 2\n")
        for edition in ("synthesis", "homily"):
            (self.root / f"src/gpt/demo-a/{edition}.tex").write_text("Companion fixture.\n")
            self.clear_logs()
            self.run_make("doc", f"DOC=demo-a-{edition}")
            self.assertEqual(len(self.lines(self.latex_log)), 2)
            self.assertEqual(self.lines(self.check_log), [
                f"--provider gpt --document demo-a-{edition}",
                f"--provider gpt --pdf demo-a-{edition} build/gpt/demo-a-{edition}.pdf"
            ])
            stamp = self.root / f"build/gpt/.metadata/demo-a-{edition}.ok"
            self.assertEqual(self.stamp_fields(stamp)["validator_sha256"], self.sha256(self.checker))
            self.clear_logs()
            self.run_make("doc", f"DOC=demo-a-{edition}")
            self.assertEqual(self.lines(self.latex_log), [])
            self.assertEqual(self.lines(self.check_log), [f"--provider gpt --document demo-a-{edition}"])

    def test_individual_source_gates_keep_completion_screening_explicit(self) -> None:
        self.run_make("check-source-inventory")
        self.run_make("check-source-family-migration")
        self.run_make("check-source-family-screening")
        self.assertEqual(self.lines(self.source_library_log), [])
        self.assertEqual(self.lines(self.source_inventory_log), ["check"])
        self.assertEqual(
            self.lines(self.source_family_migration_log),
            ["check", "check --require-family-screened"],
        )
        self.assertEqual(self.lines(self.latex_log), [])

    def test_clean_review_bootstraps_bounded_jobs_and_reuses_a_jobserver(self) -> None:
        result = self.run_make("review-pdfs", "PDF_JOBS=2")
        self.assertEqual(len(self.lines(self.latex_log)), 4)
        self.assertEqual(len(self.lines(self.check_log)), 5)
        self.assertEqual(len(self.lines(self.review_log)), 1)
        self.assertFalse((self.root / "pdf").exists())
        self.assertTrue(all("-j2" in flags for flags in self.lines(self.flags_log)))
        self.assertNotIn("resetting jobserver", result.stderr)
        self.assertNotIn("jobserver unavailable", result.stderr)

        time.sleep(0.02)
        for document in ("demo-a", "demo-b"):
            (self.root / f"src/gpt/{document}/body.tex").write_text(
                f"changed {document}\n", encoding="utf-8"
            )
        self.clear_logs()
        result = self.run_make("-j2", "review-all-pdfs")
        self.assertEqual(len(self.lines(self.latex_log)), 4)
        self.assertEqual(len(self.lines(self.review_log)), 1)
        self.assertTrue(all("-j2" in flags for flags in self.lines(self.flags_log)))
        self.assertNotIn("resetting jobserver", result.stderr)
        self.assertNotIn("jobserver unavailable", result.stderr)

    def test_review_pdfs_rasters_only_pdfs_changed_since_its_last_run(self) -> None:
        self.run_make("review-pdfs")
        self.assertEqual(self.lines(self.review_log), [
            "build/gpt/demo-a.pdf build/gpt/demo-b.pdf",
        ])

        self.clear_logs()
        result = self.run_make("review-pdfs")
        self.assertEqual(self.lines(self.review_log), [])
        self.assertIn("byte-identical to the ones last rastered", result.stdout)

        # The fake compiler sets the same bytes on every build, so a changed
        # PDF is written directly; the build revalidates it before review.
        time.sleep(0.02)
        (self.root / "build/gpt/demo-b.pdf").write_bytes(b"revised demo-b\n")
        self.clear_logs()
        self.run_make("review-pdfs")
        self.assertEqual(self.lines(self.latex_log), [])
        self.assertEqual(self.lines(self.review_log), ["build/gpt/demo-b.pdf"])

    def test_parallel_review_aliases_install_one_complete_directory(self):
        self.run_make("-j4", "review-pdfs", "review-all-pdfs", "review-doc", "DOC=demo-b")
        self.assertEqual(self.lines(self.review_log), ["build/gpt/demo-a.pdf build/gpt/demo-b.pdf"])
        self.clear_logs()
        self.run_make("-j4", "review-doc", "review-pdfs", "DOC=demo-a")
        self.assertEqual(self.lines(self.review_log), ["build/gpt/demo-a.pdf"])

    def test_a_failed_review_selects_the_same_pdfs_again(self) -> None:
        self.run_make("pdf")
        self.pdf_review.write_text(self.pdf_review.read_text() + "raise SystemExit(1)\n")
        self.clear_logs()
        self.assertNotEqual(self.run_make("review-pdfs", check=False).returncode, 0)
        self.assertFalse((self.root / "build/gpt/.metadata/review-pdfs.sha256").exists())
        self.assertEqual(list((self.root / "build/gpt/.metadata").glob("review-pdfs.sha256.current.*")), [])

    def test_parallel_pdf_and_review_share_one_build_graph(self) -> None:
        result = self.run_make("-j4", "pdf", "review-all-pdfs")
        self.assertEqual(len(self.lines(self.latex_log)), 4)
        self.assertEqual(len(self.lines(self.check_log)), 5)
        self.assertNotIn("resetting jobserver", result.stderr)
        self.assertNotIn("jobserver unavailable", result.stderr)

    def test_combined_document_and_review_share_one_verification_without_explicit_jobs(self):
        self.run_make("doc", "pdf", "review-all-pdfs", "DOC=demo-a")
        self.assertEqual(len(self.lines(self.latex_log)), 4)
        self.assertCountEqual(self.lines(self.check_log), [
            "--provider gpt",
            "--provider gpt --document demo-a",
            "--provider gpt --pdf demo-a build/gpt/demo-a.pdf",
            "--provider gpt --document demo-b",
            "--provider gpt --pdf demo-b build/gpt/demo-b.pdf",
        ])

    def test_edition_registry_selects_one_owner_for_all_new_companions(self):
        # New locale + two adjacent celebrations with one shared owner each.
        edition = "liturgy/roman-rite/postconciliar/new-locale/propers"
        (self.root / "scripts/_proper_chronology_inputs.py").write_text(
            "from types import SimpleNamespace\n"
            "from pathlib import Path\n"
            "ROOT = Path.cwd()\n"
            "with open('registry.log', 'a') as log: print('called', file=log)\n"
            "def registered_target(leaf, root):\n"
            "    code = leaf.split('/')[-1].split('-')[1]\n"
            "    return SimpleNamespace(owner=f'temporal/shared/formularies/{code}/propers/verified.md')\n"
        )
        targets = []
        for code, form in (("s01", "day"), ("s01", "vigil"), ("s02", "vigil")):
            doc = f"{edition}/temporal/pc-{code}-feast-abc-{form}"
            owner = self.root / f"src/gpt/{edition}/temporal/shared/formularies/{code}/propers"
            owner.mkdir(parents=True, exist_ok=True)
            (owner / "verified.md").write_text("Owner\n")
            if code == "s01":
                (owner / "vigil.md").write_text("Vigil supplement\n")
            leaf = self.root / "src/gpt" / doc
            leaf.mkdir()
            (leaf / "proper-components.toml").write_text("schema = 2\n")
            (leaf / "evaluations").mkdir()
            (leaf / "evaluations/findings.toml").write_text("state='pending'\n")
            for entry in ("main", "homily", "synthesis"):
                (leaf / f"{entry}.tex").write_text("Fixture\n")
                target = f"build/gpt/{doc}" + ("" if entry == "main" else "-" + entry) + ".pdf"
                targets.append((target, code))
        self.run_make("help")
        self.assertFalse((self.root / "registry.log").exists())
        result = self.run_make("-qp", *(target for target, _ in targets), check=False)
        self.assertIn(result.returncode, (0, 1), result.stderr)
        self.assertEqual(self.lines(self.root / "registry.log"), ["called"])
        for target, code in targets:
            line = next(row for row in result.stdout.splitlines() if row.startswith(target + ":"))
            self.assertEqual([path for path in line.split() if path.endswith("/verified.md")],
                             [f"src/gpt/{edition}/temporal/shared/formularies/{code}/propers/verified.md"])
            supplements = [path for path in line.split() if path.endswith("/vigil.md")]
            self.assertEqual(supplements, [
                f"src/gpt/{edition}/temporal/shared/formularies/s01/propers/vigil.md"
            ] if code == "s01" and "-vigil" in target else [])
            self.assertNotIn("findings.toml", line)

    def test_aggregate_bible_and_track_share_the_selected_render(self):
        tool = self.root / "tools/typeset-bible"
        tool.write_text("#!/bin/sh\ncase \"$*\" in\n"
                        "  'list --format ids') echo 'first second';;\n"
                        "  'list --plan narrative-spine --format ids') echo 'short long';;\n"
                        "  *) exit 1;;\nesac\n")
        tool.chmod(0o755)
        result = self.run_make("-j4", "-n", "bibles", "bible", "BIBLE=first",
                               "tracks", "track", "VOLUME=short")
        for edition in ("first", "second"):
            self.assertEqual(result.stdout.count(f"render --bible '{edition}'"), 1)
        for volume in ("short", "long"):
            self.assertEqual(result.stdout.count(f"render --volume '{volume}'"), 1)
        self.assertEqual(result.stdout.count("reading-plan check"), 1)
        tool.write_text("#!/bin/sh\necho incomplete\nexit 1\n")
        self.assertNotEqual(self.run_make("-n", "bibles", check=False).returncode, 0)

    def test_papal_plan_is_shared_and_standalone_collection_does_not_render(self):
        for catalog in ("archives", "bullarium-catalog", "acta-catalog"):
            (self.root / f"{catalog}.json").write_text("{}\n")
        args = ("-n", "-j4", "PAPAL_MANIFEST_ROOT=.", "PAPAL_BASE_MANIFESTS=")
        plan = self.run_make(*args, "papal-collection", "papal-pdfs", "papal-plan").stdout
        for verb in ("plan", "render", 'collect "$@"'):
            self.assertEqual(plan.count("typeset-papal " + verb), 1)
        self.assertLess(plan.index("typeset-papal render"), plan.index("typeset-papal collect"))
        self.assertNotIn("typeset-papal render", self.run_make(*args, "papal-collection").stdout)

    def test_research_edits_do_not_build_but_tex_edits_do(self) -> None:
        self.run_make("pdf")
        self.clear_logs()

        notes = self.root / "src/gpt/demo-a/research/notes.md"
        notes.write_text("changed notes\n", encoding="utf-8")
        self.run_make("pdf")
        self.assertEqual(self.lines(self.latex_log), [])
        self.assertEqual(len(self.lines(self.check_log)), 3)  # global + two sources

        self.clear_logs()
        time.sleep(0.02)
        self.checker.write_text(
            self.checker.read_text(encoding="utf-8") + "# validator revision\n",
            encoding="utf-8",
        )
        self.run_make("pdf")
        self.assertEqual(self.lines(self.latex_log), [])
        self.assertEqual(len(self.lines(self.check_log)), 5)  # global + two source/PDF pairs

        self.clear_logs()
        time.sleep(0.02)
        body = self.root / "src/gpt/demo-a/body.tex"
        body.write_text("changed publication\n", encoding="utf-8")
        self.run_make("pdf")
        self.assertEqual(len(self.lines(self.latex_log)), 2)
        self.assertEqual(len(self.lines(self.check_log)), 4)  # global + two sources + changed PDF

    def test_curriculum_shared_source_rebuilds_each_dependent_packet(self) -> None:
        for module in ("01-first", "02-second"):
            leaf = (
                self.root
                / "src/gpt/curriculums/ecclesiastical-latin/01-foundations"
                / module
            )
            leaf.mkdir(parents=True)
            (leaf / "main.tex").write_text("\\input{module-data}\n", encoding="utf-8")
            (leaf / "module-data.tex").write_text(f"{module}\n", encoding="utf-8")
            (leaf / "generation-metadata.tex").write_text("metadata\n", encoding="utf-8")

        self.run_make("pdf")
        self.clear_logs()
        time.sleep(0.02)
        shared = (
            self.root
            / "src/gpt/curriculums/ecclesiastical-latin/shared/course-format.sty"
        )
        shared.write_text("% changed curriculum source\n", encoding="utf-8")

        self.run_make("pdf")

        curriculum_jobs = [
            line
            for line in self.lines(self.latex_log)
            if "curriculums/ecclesiastical-latin" in line
        ]
        self.assertEqual(len(curriculum_jobs), 4)
        self.assertEqual(len(self.lines(self.structure_log)), 3)
        self.assertFalse(any("demo-a" in line or "demo-b" in line for line in self.lines(self.latex_log)))

        self.clear_logs()
        self.run_make("check-curriculum-structure")
        self.assertEqual(self.lines(self.latex_log), [])
        self.assertEqual(len(self.lines(self.structure_log)), 3)
        self.assertTrue(
            all(
                "--toc" in line and "--out" in line and "--pdf" in line
                for line in self.lines(self.structure_log)
                if "--sources-only" not in line
            )
        )

    def test_pdf_revalidates_an_externally_replaced_build(self) -> None:
        self.run_make("-j4", "pdf")
        build_pdf = self.root / "build/gpt/demo-a.pdf"

        time.sleep(0.02)
        build_pdf.write_bytes(b"externally replaced PDF\n")
        self.clear_logs()
        self.run_make("pdf")
        self.assertEqual(self.lines(self.latex_log), [])
        self.assertEqual(len(self.lines(self.check_log)), 4)  # global + two sources + changed PDF

    def test_altar_server_review_builds_and_rasters_the_complete_series(self) -> None:
        owner = (
            self.root
            / "src/gpt/liturgy/roman-rite/1962/reference/altar-server-guides"
        )
        shared = owner / "shared"
        shared.mkdir(parents=True)
        (shared / "series-format.tex").write_text(
            "% shared altar-server render source\n", encoding="utf-8"
        )
        documents = (
            "01-low-mass",
            "01-low-mass-trainer-manual",
            "01-low-mass-flash-cards",
            "02-missa-cantata",
            "02-missa-cantata-cue-cards",
            "03-solemn-mass",
            "03-solemn-mass-cue-cards",
        )
        for document in documents:
            leaf = owner / document
            leaf.mkdir()
            (leaf / "main.tex").write_text(
                "\\input{series-format}\n", encoding="utf-8"
            )
            (leaf / "generation-metadata.tex").write_text(
                "metadata\n", encoding="utf-8"
            )

        self.run_make("review-altar-server-guides")

        altar_jobs = [
            line
            for line in self.lines(self.latex_log)
            if "altar-server-guides" in line
        ]
        self.assertEqual(len(altar_jobs), 14)
        self.assertEqual(len(self.lines(self.review_log)), 1)
        reviewed = self.lines(self.review_log)[0]
        for document in documents:
            relative = (
                "liturgy/roman-rite/1962/reference/altar-server-guides/"
                f"{document}.pdf"
            )
            self.assertIn(f"build/gpt/{relative}", reviewed)

        self.clear_logs()
        time.sleep(0.02)
        (shared / "series-format.tex").write_text(
            "% revised shared altar-server render source\n", encoding="utf-8"
        )
        self.run_make("altar-server-guides")
        altar_jobs = [
            line
            for line in self.lines(self.latex_log)
            if "altar-server-guides" in line
        ]
        self.assertEqual(len(altar_jobs), 14)

    def test_checker_refresh_revalidates_without_rebuilding(self) -> None:
        self.run_make("-j4", "pdf")
        built_pdfs = [
            self.root / f"build/gpt/{document}.pdf"
            for document in ("demo-a", "demo-b")
        ]
        built_mtimes = [pdf.stat().st_mtime_ns for pdf in built_pdfs]

        time.sleep(0.02)
        self.checker.write_text(
            self.checker.read_text(encoding="utf-8") + "# validator revision\n",
            encoding="utf-8",
        )
        self.clear_logs()
        self.run_make("pdf")

        self.assertEqual(len(self.lines(self.check_log)), 5)  # global + two source/PDF pairs
        self.assertEqual(self.lines(self.latex_log), [])
        self.assertEqual([pdf.stat().st_mtime_ns for pdf in built_pdfs], built_mtimes)

    def test_old_mtime_pdf_replacement_cannot_bypass_validation(self) -> None:
        self.run_make("pdf")
        build_pdf = self.root / "build/gpt/demo-a.pdf"
        stamp = self.root / "build/gpt/.metadata/demo-a.ok"
        original_stat = build_pdf.stat()
        self.assertLess(original_stat.st_mtime_ns, stamp.stat().st_mtime_ns)

        build_pdf.write_bytes(b"unvalidated replacement with restored timestamp\n")
        os.utime(
            build_pdf,
            ns=(original_stat.st_atime_ns, original_stat.st_mtime_ns),
        )
        self.clear_logs()
        result = self.run_make("pdf", check=False)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Validation stamp does not match current PDF/checker", result.stderr)

    def test_legacy_empty_stamp_is_revalidated_and_migrated(self) -> None:
        self.run_make("pdf")
        build_pdf = self.root / "build/gpt/demo-a.pdf"
        stamp = self.root / "build/gpt/.metadata/demo-a.ok"
        stamp.write_bytes(b"")
        self.clear_logs()

        self.run_make("pdf")

        self.assertEqual(self.lines(self.latex_log), [])
        self.assertEqual(len(self.lines(self.check_log)), 4)  # global + two sources + migrated PDF
        self.assertEqual(
            self.stamp_fields(stamp),
            {
                "schema": "1",
                "provider": "gpt",
                "document": "demo-a",
                "pdf_sha256": self.sha256(build_pdf),
                "validator_sha256": self.sha256(self.checker),
            },
        )

    def test_empty_parallel_limit_fails_closed(self) -> None:
        for arguments in (
            ("PDF_JOBS=",),
            ("PDF_JOBS=bad",),
            ("PDF_JOBS=bad", "_triptych_make_strip_decimal="),
            ("PDF_JOBS=bad", "_TRIPTYCH_PDF_JOBS_INVALID="),
            ("PDF_JOBS=bad", "_TRIPTYCH_MAKE_PARALLEL_FLAGS=-j"),
        ):
            with self.subTest(arguments=arguments):
                result = self.run_make(*arguments, check=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("requires a positive integer", result.stderr)

    def test_arch_dependency_target_uses_one_canonical_pacman_transaction(self) -> None:
        os_release = self.root / "arch-os-release"
        os_release.write_text('ID=arch\nNAME="Arch Linux"\n', encoding="utf-8")
        pacman = self.root / "fake-pacman"
        pacman.write_text(
            """#!/bin/sh
printf '%s\\n' "$@" > "$MAKE_TEST_PACMAN_LOG"
""",
            encoding="utf-8",
        )
        pacman.chmod(0o755)
        sudo = self.root / "fake-sudo"
        sudo.write_text(
            """#!/bin/sh
if [ "$1" = -- ]; then
    shift
fi
exec "$@"
""",
            encoding="utf-8",
        )
        sudo.chmod(0o755)
        shadow_bin = self.root / "shadow-bin"
        shadow_bin.mkdir()
        for name in ("codex", "gh", "rg"):
            executable = shadow_bin / name
            executable.write_text("#!/bin/sh\n", encoding="utf-8")
            executable.chmod(0o755)
        fake_id = shadow_bin / "id"
        fake_id.write_text(
            """#!/bin/sh
if [ "$1" = -u ]; then
    printf '1000\\n'
    exit 0
fi
exec /usr/bin/id "$@"
""",
            encoding="utf-8",
        )
        fake_id.chmod(0o755)
        self.environment["PATH"] = f"{shadow_bin}:{self.environment['PATH']}"

        # Neither the host's Python nor the network decides this test: a fake
        # interpreter records the environment it is asked for and puts a fake
        # one there, which records what it is asked to install.
        python = self.root / "fake-python"
        python_log = self.root / "python-calls.log"
        python.write_text(
            """#!/bin/sh
printf '%s\\n' "$*" >> "$MAKE_TEST_PYTHON_LOG"
[ "$1 $2" = "-m venv" ] || exit 97
mkdir -p "$3/bin"
cat > "$3/bin/python3" <<'EOF'
#!/bin/sh
printf 'venv: %s\\n' "$*" >> "$MAKE_TEST_PYTHON_LOG"
exit "$MAKE_TEST_PIP_STATUS"
EOF
chmod 755 "$3/bin/python3"
""",
            encoding="utf-8",
        )
        python.chmod(0o755)
        venv = self.root / "arch-venv"
        self.environment["MAKE_TEST_PYTHON_LOG"] = str(python_log)
        self.environment["MAKE_TEST_PIP_STATUS"] = "0"

        listed = self.run_make("dependencies-arch").stdout.splitlines()
        install_arguments = (
            "install-dependencies-arch",
            f"ARCH_OS_RELEASE={os_release}",
            f"ARCH_PACMAN={pacman}",
            f"ARCH_SUDO={sudo}",
            f"ARCH_ID={fake_id}",
            f"ARCH_PYTHON={python}",
            f"ARCH_VENV={venv}",
        )
        dry_run = self.run_make("-n", *install_arguments)
        self.assertIn(str(pacman), dry_run.stdout)
        self.assertIn(str(sudo), dry_run.stdout)
        self.assertIn(str(fake_id), dry_run.stdout)
        self.assertIn(str(python), dry_run.stdout)
        self.assertNotIn("/usr/bin/pacman", dry_run.stdout)
        self.assertNotIn("/usr/bin/sudo", dry_run.stdout)
        result = self.run_make(*install_arguments)
        python_calls = [
            f"-m venv {venv}",
            "venv: -m pip install --disable-pip-version-check"
            " -r requirements-public-alpha.txt -r requirements-tools.txt",
        ]
        self.assertEqual(self.lines(python_log), python_calls)
        self.assertIn(f". {venv}/bin/activate", result.stdout)
        arguments = self.lines(self.pacman_log)
        expected_packages = [
            "make",
            "bash",
            "findutils",
            "coreutils",
            "diffutils",
            "python",
            "tzdata",
            "python-yaml",
            "texlive-bin",
            "texlive-basic",
            "texlive-latex",
            "texlive-latexrecommended",
            "texlive-latexextra",
            "texlive-pictures",
            "texlive-fontsrecommended",
            "texlive-fontsextra",
            "texlive-langeuropean",
            "gnu-free-fonts",
            "poppler",
            "imagemagick",
            "pandoc",
            "nodejs",
            "git",
            "github-cli",
            "openai-codex",
            "ripgrep",
        ]

        self.assertEqual(arguments[:2], ["-Syu", "--needed"])
        self.assertEqual(arguments[2:], listed)
        self.assertEqual(listed, expected_packages)
        # `nodejs` was on this list until 2026-08-08 and should not have been:
        # tools/calendar-rubrics spawns `node -e` and tells the operator to
        # install it when absent, so the installer was documented as excluding
        # a package two checks fail without. npm stays excluded because nothing
        # here resolves a JavaScript package. The site's Markdown is pinned, so
        # it comes from the requirements file and never from Arch.
        for excluded in (
            "python-markdown",
            "base-devel",
            "texlive-meta",
            "npm",
            "ghostscript",
            "qpdf",
            # A browser is wanted only by the *_browser.mjs harnesses and is
            # declared by `dependencies-arch-browser`, never installed here.
            "chromium",
            "google-chrome-stable",
        ):
            self.assertNotIn(excluded, listed)
        self.assertNotIn("--noconfirm", arguments)
        self.assertNotIn(".local", " ".join(arguments))
        self.assertIn("shadows canonical /usr/bin/codex", result.stderr)
        self.assertIn("shadows canonical /usr/bin/gh", result.stderr)
        self.assertIn("shadows canonical /usr/bin/rg", result.stderr)

        self.environment["MAKE_TEST_PIP_STATUS"] = "1"
        failed = self.run_make(*install_arguments, check=False)
        self.assertNotEqual(failed.returncode, 0)
        self.assertNotIn("bin/activate", failed.stdout)
        self.assertEqual(self.lines(python_log), python_calls * 2)

    def test_arch_dependency_install_rejects_other_operating_systems(self) -> None:
        os_release = self.root / "other-os-release"
        os_release.write_text("ID=ubuntu\n", encoding="utf-8")
        pacman = self.root / "must-not-run-pacman"
        pacman.write_text(
            """#!/bin/sh
printf 'unexpected invocation\\n' > "$MAKE_TEST_PACMAN_LOG"
exit 99
""",
            encoding="utf-8",
        )
        pacman.chmod(0o755)

        result = self.run_make(
            "install-dependencies-arch",
            f"ARCH_OS_RELEASE={os_release}",
            f"ARCH_PACMAN={pacman}",
            check=False,
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unsupported host OS: ubuntu", result.stderr)
        self.assertFalse(self.pacman_log.exists())

    def test_roman_sanctuary_dictionary_uses_stamp_not_phony_prerequisite(self) -> None:
        rsd = self.root / "src/gpt/liturgy/roman-rite/1962/reference/roman-sanctuary-dictionary"
        (rsd / "shared/schema").mkdir(parents=True)
        (rsd / "shared/objects").mkdir(parents=True)
        (rsd / "research").mkdir(parents=True)
        (rsd / "altar-server").mkdir(parents=True)
        (rsd / "shared/schema/inventory-schema.toml").write_text("schema = 1\n", encoding="utf-8")
        (rsd / "shared/schema/edition-selections.toml").write_text("editions = []\n", encoding="utf-8")
        (rsd / "research/artwork-manifest.toml").write_text("artwork = []\n", encoding="utf-8")
        (rsd / "shared/objects/obj-altar.toml").write_text("id = 'obj-altar'\n", encoding="utf-8")
        (rsd / "altar-server/main.tex").write_text("altar-server\n", encoding="utf-8")
        (rsd / "altar-server/generation-metadata.tex").write_text("metadata\n", encoding="utf-8")

        render_log = self.root / "render-dictionary.log"
        renderer = self.root / "tools/render-sanctuary-dictionary"
        renderer.write_text(
            "#!/usr/bin/env python3\n"
            "import os, sys\n"
            "from pathlib import Path\n"
            "with open(os.environ['MAKE_TEST_RSD_LOG'], 'a', encoding='utf-8') as f:\n"
            "    f.write('render\\n')\n"
            "out = Path(sys.argv[sys.argv.index('--output') + 1])\n"
            "out.mkdir(parents=True, exist_ok=True)\n"
            "(out / 'ed-altar-server.tex').write_text('% generated\\n', encoding='utf-8')\n",
            encoding="utf-8",
        )
        renderer.chmod(0o755)
        self.environment["MAKE_TEST_RSD_LOG"] = str(render_log)

        target = "build/gpt/liturgy/roman-rite/1962/reference/roman-sanctuary-dictionary/altar-server.pdf"
        self.run_make(target)
        self.assertEqual(self.lines(render_log), ["render"])
        first_latex_count = len(self.lines(self.latex_log))
        self.assertGreater(first_latex_count, 0)

        # A no-op rebuild must neither re-run render-sanctuary-dictionary nor retypeset the PDF.
        self.run_make(target)
        self.assertEqual(self.lines(render_log), ["render"])
        self.assertEqual(len(self.lines(self.latex_log)), first_latex_count)

        # Editing an object input invalidates the stamp and triggers regeneration + retypeset.
        time.sleep(0.02)
        (rsd / "shared/objects/obj-altar.toml").write_text("id = 'obj-altar' # edited\n", encoding="utf-8")
        self.run_make(target)
        self.assertEqual(self.lines(render_log), ["render", "render"])
        self.assertGreater(len(self.lines(self.latex_log)), first_latex_count)

if __name__ == "__main__":
    unittest.main()
