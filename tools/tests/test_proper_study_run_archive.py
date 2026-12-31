"""A terminal run's archive is the engine's bytes, verified, and nothing else.

Drivers of `tpt proper-study` copied each accepted run's results, packets,
seed and interventions into the leaf by hand, with a scratch script re-derived
three times. The archive is evidence a reader is asked to trust, so the tests
here come in three kinds.

Most build a small repository in a temporary directory -- a run directory, a
leaf, and a stand-in launcher that answers `status` and `replay` -- and ask
the tool's own functions what they make of it: what record.md says, and every
refusal. Each refusal also asserts that nothing was written, because the
failure that motivated building the archive aside was a half archive left in
the leaf that the next attempt then refused to overwrite.

The last kind is the one that would catch a real regression. Where this
checkout still holds the run directory of an already-archived run, the tool
archives it again into a scratch directory and the result must equal the
committed archive byte for byte. `build/tpt-runs/` is ignored output, so those
tests skip in a checkout that never ran the workflow, and say so.
"""

from __future__ import annotations

import hashlib
import importlib.machinery
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "tools" / "proper-study-run-archive"
LOADER = importlib.machinery.SourceFileLoader("triptych_run_archive", str(TOOL))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"cannot load {TOOL}")
ARCHIVER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = ARCHIVER
SPEC.loader.exec_module(ARCHIVER)

RUN = "0123456789abcdef"
PROPER = "liturgy/roman-rite/1962/propers/temporal/99-fixture-sunday"
LEAF = f"src/claude/{PROPER}"
CYCLES = "workflows/reviews/fixture/CYCLES.md"

# Committed archives whose run directories a working checkout may still hold.
REPRODUCIBLE = (
    (
        "df0ccb9ecfdea6c9",
        "src/gpt/liturgy/roman-rite/1962/propers/temporal/68-twenty-fourth-and-last-after-pentecost",
        "workflows/reviews/gpt-1962-68-production-2026-11-16/CYCLES.md",
    ),
    (
        "9c1136f1f8d1241c",
        "src/claude/liturgy/roman-rite/1962/propers/temporal/60-twentieth-after-pentecost",
        "workflows/reviews/claude-1962-60-production-2026-10-07/CYCLES.md",
    ),
    (
        "a27462e34ec9c09a",
        "src/claude/liturgy/roman-rite/1962/propers/temporal/59-nineteenth-after-pentecost",
        "workflows/reviews/claude-1962-59-production-2026-09-30/CYCLES.md",
    ),
    (
        "0b0f756d95e3ee20",
        "src/claude/liturgy/roman-rite/postconciliar/roman-missal-third-edition-en-us-2011/"
        "propers/temporal/pc-s54-twenty-eighth-sunday-in-ordinary-time-year-a",
        "workflows/reviews/claude-pc-s54-production-2026-10-08/CYCLES.md",
    ),
)

# The launcher stand-in prints <root>/engine/<verb>.json and exits with the
# status in <root>/engine/<verb>.rc, so a test can make the engine disagree.
STUB = """#!/usr/bin/env python3
import sys
from pathlib import Path
engine = Path(__file__).resolve().parents[1] / "engine"
verb = sys.argv[3]
sys.stdout.write((engine / f"{verb}.json").read_text())
rc = engine / f"{verb}.rc"
raise SystemExit(int(rc.read_text()) if rc.exists() else 0)
"""


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def tree(directory: Path) -> dict[str, bytes]:
    return {
        str(path.relative_to(directory)): path.read_bytes()
        for path in sorted(directory.rglob("*"))
        if path.is_file()
    }


class Fixture(unittest.TestCase):
    """A repository with one terminal run of three stages and its leaf."""

    stages = (("scope-gate", 0, "PASS"), ("research-review", 0, "CHANGES_REQUIRED"),
              ("research-review", 1, "PASS"))
    interventions = 1
    disposition = "ACCEPTED"

    def setUp(self) -> None:
        scratch = Path(os.environ.get("TRIPTYCH_ARCHIVE_TEST_SCRATCH",
                                      ROOT / ".scratch/pc-r-workflow-support/archive/tests")).resolve()
        scratch.mkdir(parents=True, exist_ok=True)
        self.scratch = tempfile.TemporaryDirectory(dir=scratch)
        self.root = Path(self.scratch.name)
        self.run_dir = self.root / "build" / "tpt-runs" / RUN
        (self.root / LEAF).mkdir(parents=True)
        launcher = self.root / "tools" / "tpt"
        launcher.parent.mkdir(parents=True)
        launcher.write_text(STUB, encoding="utf-8")
        launcher.chmod(0o755)
        self.build()

    def tearDown(self) -> None:
        self.scratch.cleanup()

    def build(self) -> None:
        for sub in ("results", "packets", "interventions"):
            (self.run_dir / sub).mkdir(parents=True, exist_ok=True)
        packets, results = [], []
        for stage, iteration, disposition in self.stages:
            stem = f"{stage}-{iteration:04d}"
            packet = f"PACKET {stem}\n".encode()
            result = json.dumps({"disposition": disposition, "stage": stage}).encode()
            (self.run_dir / "packets" / f"{stem}.txt").write_bytes(packet)
            (self.run_dir / "results" / f"{stem}.json").write_bytes(result)
            packets.append({"stage": stage, "iteration": iteration, "hash": sha(packet),
                            "path": f"build/tpt-runs/{RUN}/packets/{stem}.txt"})
            results.append({"stage": stage, "iteration": iteration, "hash": sha(result),
                            "disposition": disposition,
                            "path": f"build/tpt-runs/{RUN}/results/{stem}.json"})
        for index in range(self.interventions):
            (self.run_dir / "interventions" / f"{index:04d}.json").write_text(
                json.dumps({"text": f"intervention {index}"}), encoding="utf-8")
        bootstrap = b'{"bootstrap": true}\n'
        (self.run_dir / "bootstrap.json").write_bytes(bootstrap)
        self.manifest = {
            "bootstrap": {"path": "bootstrap.json", "sha256": sha(bootstrap), "version": 1},
            "normalized_args": {"proper": PROPER, "provider": "claude"},
            "repo_commit": "f" * 40,
            "run_id": RUN,
            "workflow_digest": "d" * 64,
            "workflow_id": "proper-study",
            "workflow_version": 11,
        }
        self.write_json("manifest.json", self.manifest)
        self.state = {
            "run_id": RUN,
            "disposition": self.disposition,
            "current_stage": self.disposition,
            "document_root": LEAF,
            "packet_hashes": packets,
            "result_hashes": results,
        }
        self.write_json("state.json", self.state)
        engine = self.root / "engine"
        engine.mkdir(exist_ok=True)
        (engine / "status.json").write_text(json.dumps(
            {"run_id": RUN, "disposition": self.disposition}, indent=2) + "\n")
        (engine / "replay.json").write_text(json.dumps(
            {"run_id": RUN, "disposition": self.disposition, "deterministic": None,
             "recorded_file_intact": True}, indent=2) + "\n")

    def write_json(self, name: str, value: dict) -> None:
        (self.run_dir / name).write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")

    @property
    def leaf_archive(self) -> Path:
        return self.root / LEAF / "evaluations" / "proper-study-results" / RUN

    def archived(self, output: Path | None = None, **options) -> Path:
        dest, _ = ARCHIVER.archive_run(self.root, RUN, CYCLES,
                                       str(output) if output else None, **options)
        return dest

    def refusal(self, *, output: Path | None = None, run: str = RUN,
                cycles: str = CYCLES, **options) -> str:
        before = tree(self.root)
        with self.assertRaises(ARCHIVER.ArchiveError) as raised:
            ARCHIVER.archive_run(self.root, run, cycles, str(output) if output else None, **options)
        self.assertEqual(tree(self.root), before, "a refusal wrote something")
        self.assertEqual(list(self.root.rglob(".*.partial-*")), [])
        return str(raised.exception)

    def retained_result(self, **fields) -> tuple[Path, dict]:
        path = self.run_dir / "results/research-review-0001.json"
        result = json.loads(path.read_text())
        result.update(fields)
        path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
        self.state["result_hashes"][-1]["hash"] = sha(path.read_bytes())
        self.write_json("state.json", self.state)
        return path, result


class SealAndUsageTests(Fixture):
    """Runs of version 27: a packet names its seal, and the engine reports cost."""

    SEAL = f"build/tpt-runs/{RUN}/seals/research-review-0001.json"

    def build(self) -> None:
        super().build()
        self.manifest["workflow_version"] = 27
        self.write_json("manifest.json", self.manifest)
        seal = self.root / self.SEAL
        seal.parent.mkdir(exist_ok=True)
        seal.write_bytes(b'{"files":{"a/b":"1"}}')
        self.reference = {"files": 1, "path": self.SEAL, "sha256": sha(seal.read_bytes())}
        self.state["packet_hashes"][-1]["review_inputs"] = self.reference
        self.write_json("state.json", self.state)
        (self.root / "engine" / "usage.json").write_text(
            json.dumps({"run_id": RUN, "stages": [], "totals": {}}) + "\n")

    def test_the_seal_and_the_usage_report_are_kept_and_named(self) -> None:
        dest = self.archived()
        self.assertEqual((dest / "seals/research-review-0001.json").read_bytes(),
                         (self.root / self.SEAL).read_bytes())
        self.assertEqual((dest / "usage.json").read_bytes(),
                         (self.root / "engine/usage.json").read_bytes())
        record = (dest / "record.md").read_text()
        self.assertIn("`seals/` holds", record)
        self.assertIn("`usage.json` is", record)

    def test_an_altered_or_misplaced_seal_is_refused(self) -> None:
        (self.root / self.SEAL).write_bytes(b"{}")
        self.assertIn("review seal hash mismatch", self.refusal())
        self.reference["path"] = f"build/tpt-runs/{RUN}/state.json"
        self.write_json("state.json", self.state)
        self.assertIn("recorded outside", self.refusal())

    def test_an_older_run_holds_neither(self) -> None:
        self.manifest["workflow_version"] = 26
        self.write_json("manifest.json", self.manifest)
        # Version 26 held the whole seal in the packet record.
        self.state["packet_hashes"][-1]["review_inputs"] = {"files": {"a/b": "1"}}
        self.write_json("state.json", self.state)
        dest = self.archived()
        self.assertFalse((dest / "seals").exists())
        self.assertFalse((dest / "usage.json").exists())
        self.assertNotIn("usage.json", (dest / "record.md").read_text())


class ArchiveContentTests(Fixture):
    def test_the_leaf_archive_holds_the_engine_bytes_exactly(self) -> None:
        dest = self.archived()
        self.assertEqual(dest, self.leaf_archive)
        held = tree(dest)
        for sub in ("results", "packets", "interventions"):
            for path in (self.run_dir / sub).iterdir():
                name = path.name if sub == "results" else f"{sub}/{path.name}"
                self.assertEqual(held.pop(name), path.read_bytes(), name)
        self.assertEqual(held.pop("seed-bootstrap.json"),
                         (self.run_dir / "bootstrap.json").read_bytes())
        self.assertEqual(held.pop("seed-manifest.json"),
                         (self.run_dir / "manifest.json").read_bytes())
        self.assertEqual(held.pop("terminal-status.json"),
                         (self.root / "engine" / "status.json").read_bytes())
        self.assertEqual(held.pop("terminal-replay.json"),
                         (self.root / "engine" / "replay.json").read_bytes())
        self.assertEqual(sorted(held), ["record.md"], "the archive holds something extra")

    def test_the_record_tabulates_every_result_against_its_packet(self) -> None:
        record = (self.archived() / "record.md").read_text(encoding="utf-8")
        for packet, result in zip(self.state["packet_hashes"], self.state["result_hashes"]):
            row = (f"| {result['stage']} | {result['iteration']} | "
                   f"{result['disposition']} | `{packet['hash']}` | `{result['hash']}` |")
            self.assertIn(row, record)
        self.assertIn(f"account of every cycle is in `{CYCLES}`.", record)
        self.assertIn("Workflow `proper-study`, version 11, digest `" + "d" * 64 + "`.", record)
        self.assertIn(f"Run `{RUN}`; seed commit `{'f' * 40}`. Terminal disposition "
                      "**ACCEPTED**.", record)
        self.assertIn("The run recorded 3 results over 3 packets, all of which are "
                      "preserved verbatim under `packets/`.", record)
        self.assertTrue(record.endswith("which it confirms.\n"))

    def test_one_intervention_is_spoken_of_in_the_singular(self) -> None:
        record = (self.archived() / "record.md").read_text(encoding="utf-8")
        self.assertIn("`interventions/` holds the 1 manual intervention this run "
                      "recorded. It is unencoded workflow debt, not an acceptance.", record)
        self.assertNotIn("interventions this run", record)

    def test_an_output_directory_receives_the_same_archive(self) -> None:
        elsewhere = self.root / "elsewhere"
        dest = self.archived(output=elsewhere)
        self.assertEqual(dest, elsewhere)
        self.assertFalse(self.leaf_archive.exists(), "--output also wrote the leaf")
        self.assertEqual(tree(elsewhere), tree(self.archived()))

    def test_an_empty_output_directory_is_not_an_overwrite(self) -> None:
        empty = self.root / "empty"
        empty.mkdir()
        self.assertIn("record.md", tree(self.archived(output=empty)))


class PublicDerivativeTests(Fixture):
    def test_stale_staging_contents_are_neither_published_nor_removed(self) -> None:
        output = self.root / "public-archive"
        stale = output.parent / f".{output.name}.partial-{os.getpid()}"
        stale.mkdir()
        (stale / "unreviewed.txt").write_text(f"Unreviewed: {self.root.parent}/external/evidence.json\n")
        expected = tree(stale)
        dest = self.archived(output=output, redact_repository_paths=True)
        self.assertEqual(tree(stale), expected)
        self.assertNotIn("unreviewed.txt", tree(dest))
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual(set(tree(dest)), {item["path"] for item in receipt["files"]}
                         | {ARCHIVER.REDACTION_RECEIPT, ARCHIVER.RECORD})

    def test_foreign_staging_symlink_is_neither_followed_nor_removed(self) -> None:
        output = self.root / "public-archive"
        foreign = self.root / "foreign"
        foreign.mkdir()
        (foreign / "keep.txt").write_text("Foreign contents.\n")
        stale = output.parent / f".{output.name}.partial-{os.getpid()}"
        stale.symlink_to(foreign, target_is_directory=True)
        expected = tree(foreign)
        dest = self.archived(output=output, redact_repository_paths=True)
        self.assertTrue(stale.is_symlink())
        self.assertEqual(stale.resolve(), foreign)
        self.assertEqual(tree(foreign), expected)
        self.assertNotIn("keep.txt", tree(dest))

    def test_copy_failure_cleans_only_its_new_staging_and_preserves_empty_destination(self) -> None:
        output = self.root / "public-archive"
        output.mkdir()
        stale = output.parent / f".{output.name}.partial-{os.getpid()}"
        stale.mkdir()
        (stale / "keep.txt").write_text("Foreign contents.\n")
        before, directories = tree(self.root), set(self.root.iterdir())
        with mock.patch.object(Path, "write_bytes", side_effect=OSError("injected copy failure")):
            with self.assertRaisesRegex(OSError, "injected copy failure"):
                self.archived(output=output, redact_repository_paths=True)
        self.assertEqual(tree(self.root), before)
        self.assertEqual(set(self.root.iterdir()), directories)
        self.assertTrue(output.is_dir())
        self.assertEqual(list(output.iterdir()), [])

    def test_only_notes_change_with_complete_hash_receipt_and_immutable_native_run(self) -> None:
        notes = (f"Read {self.root}/.scratch/evidence.json and {self.root}/research/audit.md; "
                 "Revelation 7:2-4, 9-14; https://example.test/source/home/reading.pdf.")
        path, original = self.retained_result(
            notes=notes, summary="The bounded evidence supports the finding.",
            review_inputs={"schema": 5, "sha256": "b" * 64, "paths": ["src/sources/work.toml"]},
            artifact_path="research/evidence.md", findings=[{"id": "F1", "severity": "accepted"}])
        native = tree(self.run_dir)
        original_bytes = path.read_bytes()
        dest = self.archived(redact_repository_paths=True)
        result = json.loads((dest / path.name).read_text())
        self.assertEqual(result, {**original, "notes": notes.replace(str(self.root) + "/", "")})
        self.assertEqual(tree(self.run_dir), native)
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual((receipt["schema"], receipt["policy"], receipt["run_id"]),
                         (1, ARCHIVER.REDACTION_POLICY, RUN))
        row = next(item for item in receipt["files"] if item["path"] == path.name)
        self.assertEqual(row, {"path": path.name, "native_sha256": sha(original_bytes),
                               "archived_sha256": sha((dest / path.name).read_bytes()),
                               "changes": [{"json_pointer": "/notes", "replacements": 2}]})
        original_archive = ARCHIVER.collect(self.root, RUN).files
        for item in receipt["files"]:
            self.assertEqual(item["archived_sha256"], sha((dest / item["path"]).read_bytes()))
            if item["path"] != path.name:
                self.assertEqual(item["native_sha256"], item["archived_sha256"])
                self.assertEqual(item["changes"], [])
                if item["path"] in original_archive:
                    self.assertEqual((dest / item["path"]).read_bytes(), original_archive[item["path"]])
        record = (dest / "record.md").read_text()
        self.assertIn("explicitly declared public derivatives", record)
        self.assertIn(row["native_sha256"], record)
        self.assertIn(row["archived_sha256"], record)
        self.assertIn("Archived result SHA-256", record)
        self.assertFalse(any(str(self.root).encode() in data for data in tree(dest).values()))

    def test_list_notes_record_every_changed_string_pointer_and_preserve_other_entries(self) -> None:
        notes = [f"Read {self.root}/.scratch/first.json.",
                 f"Keep {self.root}/research/second.md and {self.root}/research/third.md.",
                 "Already relative: research/fourth.md; John 1:1/3."]
        path, original = self.retained_result(notes=notes)
        dest = self.archived(redact_repository_paths=True)
        self.assertEqual(json.loads((dest / path.name).read_text()),
                         {**original, "notes": [text.replace(str(self.root) + "/", "") for text in notes]})
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        row = next(item for item in receipt["files"] if item["path"] == path.name)
        self.assertEqual(row["changes"], [{"json_pointer": "/notes/0", "replacements": 1},
                                          {"json_pointer": "/notes/1", "replacements": 2}])

    def test_already_relative_notes_and_http_citations_retain_exact_bytes(self) -> None:
        for notes in ("Read research/audit.md; https://example.test/home/source.pdf.",
                      [".scratch/evidence.json", "John 1:1-3; http://example.test/Users/source.pdf"]):
            with self.subTest(notes=notes):
                path, _ = self.retained_result(notes=notes)
                expected = path.read_bytes()
                dest = self.archived(output=self.root / f"relative-{isinstance(notes, list)}",
                                     redact_repository_paths=True)
                self.assertEqual((dest / path.name).read_bytes(), expected)
                receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
                self.assertTrue(all(item["native_sha256"] == item["archived_sha256"]
                                    and item["changes"] == [] for item in receipt["files"]))

    def test_derivative_reproduction_is_deterministic_and_leaves_native_state_exact(self) -> None:
        self.retained_result(notes=f"Checked {self.root}/.scratch/evidence.json.")
        before = tree(self.run_dir)
        first = self.archived(output=self.root / "first", redact_repository_paths=True)
        second = self.archived(output=self.root / "second", redact_repository_paths=True)
        self.assertEqual(tree(first), tree(second))
        self.assertEqual(tree(self.run_dir), before)

    def test_packet_placeholder_root_is_a_template_and_its_exact_bytes_are_preserved(self) -> None:
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        expected = b"Write `<document_root>/evaluations/blocking-findings-v1.toml`.\n"
        packet.write_bytes(expected)
        self.state["packet_hashes"][0]["hash"] = sha(expected)
        self.write_json("state.json", self.state)
        dest = self.archived(redact_repository_paths=True)
        self.assertEqual((dest / "packets/scope-gate-0000.txt").read_bytes(), expected)

    def test_default_refuses_private_notes_without_copying_or_rewriting_them(self) -> None:
        self.retained_result(notes=f"Checked {self.root}/.scratch/evidence.json.")
        self.assertIn("private absolute filesystem path", self.refusal())

    def test_unsupported_decision_seal_artifact_and_nested_note_fields_are_never_redacted(self) -> None:
        original = (self.run_dir / "results/research-review-0001.json").read_bytes()
        for field, value in (
            ("summary", f"Checked {self.root}/.scratch/evidence.json"),
            ("artifact_path", f"{self.root}/research/evidence.md"),
            ("review_inputs", {"paths": [f"{self.root}/src/sources/work.toml"]}),
            ("findings", [{"problem": f"Inspect {self.root}/research/evidence.md"}]),
            ("notes", [{"text": f"Inspect {self.root}/research/evidence.md"}]),
        ):
            with self.subTest(field=field):
                (self.run_dir / "results/research-review-0001.json").write_bytes(original)
                self.retained_result(**{field: value})
                self.assertIn("private absolute filesystem path",
                              self.refusal(redact_repository_paths=True))

    def test_other_absolute_paths_and_noncanonical_descendants_refuse(self) -> None:
        for path in (str(self.root.parent / "external/evidence.json"),
                     str(self.root) + "/../external/evidence.json",
                     str(self.root) + "/research//evidence.md", str(self.root)):
            with self.subTest(path=path):
                self.retained_result(notes=f"Inspect {path}")
                self.refusal(redact_repository_paths=True)

    def test_repeated_leading_posix_and_unc_separators_cannot_hide_absolute_paths(self) -> None:
        external = str(self.root.parent / "external/evidence.json").lstrip("/")
        paths = ["/" * count + external for count in (2, 3, 4, 8)]
        paths += ["/" * count + "synthetic-private" for count in (2, 3, 4, 8)]
        paths += ["\\" * count + "fixture-host\\evidence.txt" for count in (2, 3, 4, 8)]
        paths += ["\\" * count + "fixture-host" for count in (2, 3, 4, 8)]
        for path in paths:
            for redact in (False, True):
                with self.subTest(path=path, redact=redact):
                    self.retained_result(notes=f"Inspect {path}")
                    self.assertIn("private absolute filesystem path",
                                  self.refusal(redact_repository_paths=redact))

    def test_source_url_and_template_repeated_separators_remain_exact(self) -> None:
        notes = ("https://example.test///source.pdf and "
                 "<document_root>///evaluations/result.json are source and template references.")
        path, _ = self.retained_result(notes=notes)
        expected = path.read_bytes()
        dest = self.archived(redact_repository_paths=True)
        self.assertEqual((dest / path.name).read_bytes(), expected)

    def test_a_source_url_containing_current_machine_root_is_refused_without_changing_the_citation(self) -> None:
        self.retained_result(notes=f"https://example.test/source?path={self.root}/research/evidence.md")
        self.assertIn("private absolute filesystem path", self.refusal(redact_repository_paths=True))

    def test_packets_interventions_and_terminal_reports_remain_exact_or_refuse(self) -> None:
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        packet.write_text(f"Inspect {self.root}/research/evidence.md\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        self.assertIn("private absolute filesystem path", self.refusal(redact_repository_paths=True))
        self.build()
        intervention = self.run_dir / "interventions/0000.json"
        intervention.write_text(json.dumps({"text": f"Inspect {self.root}/research/evidence.md"}))
        self.assertIn("private absolute filesystem path", self.refusal(redact_repository_paths=True))
        self.build()
        report = self.root / "engine/status.json"
        data = json.loads(report.read_text())
        data["notes"] = f"Inspect {self.root}/research/evidence.md"
        report.write_text(json.dumps(data))
        self.assertIn("private absolute filesystem path", self.refusal(redact_repository_paths=True))

    def test_tex_quoted_in_a_packet_json_line_is_not_a_unc_path(self) -> None:
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        finding = {"problem": "typeset as '\\,'' after \\Needspace{12\\baselineskip}"}
        packet.write_text("STAGE: scope-gate\nPRIOR_FINDINGS: " + json.dumps([finding]) + "\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        dest = self.archived(redact_repository_paths=True)
        self.assertEqual((dest / "packets/scope-gate-0000.txt").read_bytes(), packet.read_bytes())

    def test_a_tex_line_break_before_closing_punctuation_is_not_a_unc_path(self) -> None:
        for sample in ("Share \\\\fixture-host\\evidence.txt", "Device \\\\.\\pipe\\x",
                       "Long \\\\?\\C:\\x", "Host (\\\\fixture-host)"):
            with self.subTest(sample=sample):
                self.retained_result(summary=sample)
                self.assertIn("private absolute filesystem path", self.refusal())
        self.build()
        path, _ = self.retained_result(observations=[{
            "location": "web Markdown line 3",
            "note": "The print line break (\\\\) becomes <br> in the reader; [\\\\] too.",
        }])
        expected = path.read_bytes()
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), expected)

    def test_a_unc_path_inside_a_packet_json_line_still_refuses(self) -> None:
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        finding = {"location": "\\\\fixture-host\\evidence.txt"}
        packet.write_text("PRIOR_FINDINGS: " + json.dumps([finding]) + "\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        self.assertIn("private absolute filesystem path", self.refusal(redact_repository_paths=True))

    def test_standard_preflight_timeout_survives_in_result_and_next_packet(self) -> None:
        finding = {"problem": (
            "command exited 1: proper-study: Command '('/usr/bin/python3', "
            "'<repo>/tools/check-content-preflight', '--root', '<repo>', '--provider', "
            "'gpt', '--document', 'liturgy/roman-rite/1962/propers/temporal/12-baptism', "
            "'--check', 'bindings-valid')' timed out after 240 seconds")}
        path, _ = self.retained_result(findings=[finding])
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        packet.write_text("PRIOR_FINDINGS: " + json.dumps([finding]) + "\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), path.read_bytes())
        self.assertEqual((dest / "packets/scope-gate-0000.txt").read_bytes(), packet.read_bytes())

    def test_preflight_timeout_does_not_exempt_paths_or_other_commands(self) -> None:
        message = ("command exited 1: proper-study: Command '('/usr/bin/python3', "
                   "'<repo>/tools/check-content-preflight', '--root', '<repo>', '--provider', "
                   "'gpt', '--document', 'liturgy/mass', '--check', 'bindings-valid')' "
                   "timed out after 240 seconds")
        for text in ("/usr/bin/python3", message.replace("python3", "python3/extra"),
                     message.replace("/usr/bin", "/home/user/bin"),
                     message.replace("check-content-preflight", "other"),
                     message.replace("liturgy/mass", "/tmp/mass"),
                     message.replace("'<repo>'", "'/private/checkout'"),
                     message + " at /tmp/report"):
            with self.subTest(text=text):
                self.build()
                self.retained_result(findings=[{"problem": text}])
                self.assertIn("private absolute filesystem path", self.refusal())

    def test_html_closing_tags_in_results_and_packets_are_not_filesystem_paths(self) -> None:
        path, _ = self.retained_result(
            summary="Eliminated <em>[</em>...<em>]</em> emphasis toggles and verified </span> and </a>.",
            findings=[{"id": "WEB-001", "problem": "Rendered as <em>[</em>64:2<em>]</em>."}])
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        finding = {"problem": "Check <em>...</em> and <a href=\"#sec\">link</a>."}
        packet.write_text("STAGE: scope-gate\nPRIOR_FINDINGS: " + json.dumps([finding]) + "\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), path.read_bytes())
        self.assertEqual((dest / "packets/scope-gate-0000.txt").read_bytes(), packet.read_bytes())

    def test_filesystem_paths_inside_or_beside_html_closing_tags_still_refuse(self) -> None:
        for text in ("See </home/user/evidence.json>.",
                     "Fixed </em> in /tmp/evidence.json.",
                     "Adjacent word</em>/etc/passwd must still refuse."):
            with self.subTest(text=text):
                self.build()
                self.retained_result(summary=text)
                self.assertIn("private absolute filesystem path", self.refusal())

    def test_relative_glob_segments_in_results_and_packets_are_not_filesystem_paths(self) -> None:
        path, _ = self.retained_result(
            notes=["Lines from workflows/reviews/gpt-*/CYCLES.md were not opened.",
                   "Crops: pustet-*/p400-091 Pustet, pl24-*/pl26-* Migne, **/notes.md."])
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        packet.write_text("STAGE: scope-gate\nPRIOR_FINDINGS: "
                          + json.dumps([{"problem": "See sections/*/90-apparatus.tex."}]) + "\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), path.read_bytes())
        self.assertEqual((dest / "packets/scope-gate-0000.txt").read_bytes(), packet.read_bytes())

    def test_an_elided_repository_path_is_not_a_filesystem_path(self) -> None:
        path, _ = self.retained_result(
            notes=["Read \u2026/pc-s01-first-sunday-of-advent-year-b/main.tex and "
                   "\u2026/propers/registry/{formula-dispositions,occurrences-2026}.md."])
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), path.read_bytes())

    def test_an_elision_that_leaves_a_system_root_still_refuses(self) -> None:
        for text in ("Kept in \u2026/home/user/evidence.json.",
                     "Kept in .../tmp/x/evidence.json.",
                     "Kept in \u2026 /home/user/evidence.json."):
            with self.subTest(text=text):
                self.build()
                self.retained_result(summary=text)
                self.assertIn("private absolute filesystem path", self.refusal())

    def test_brace_groups_and_iiif_suffixes_are_not_filesystem_paths(self) -> None:
        path, _ = self.retained_result(
            notes=["Registered {\u2026}/artifact.toml and {a,b}/passages/one.toml.",
                   "Leaf image https://iiif.example/iiif/x/0333 (/full/max/0/default.jpg)."])
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), path.read_bytes())

    def test_a_root_beside_a_iiif_suffix_still_refuses(self) -> None:
        for text in ("Saved (/tmp/full/max/0/default.jpg).",
                     "Saved (/home/user/x).",
                     "Saved {a,b}/home/alice/secret.",
                     "Saved {a,b}/etc/passwd.",
                     "Saved /full/max/0/default.jpg/home/alice/secret."):
            with self.subTest(text=text):
                self.build()
                self.retained_result(summary=text)
                self.assertIn("private absolute filesystem path", self.refusal())

    def test_an_elided_home_path_becomes_a_whole_placeholder_with_schema_9_receipt(self) -> None:
        path, original = self.retained_result(
            commands=[{"command": "python3 /home/\u2026/.scratch/lanes/runs/seal-compare.py run",
                       "exit_code": 0}])
        self.assertIn("private absolute filesystem path", self.refusal())
        dest = self.archived(redact_elided_home_paths=True)
        archived = json.loads((dest / path.name).read_text())
        self.assertEqual(archived["commands"][0]["command"], "python3 <elided-home-path> run")
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual(receipt["schema"], 9)
        self.assertIn({"policy": ARCHIVER.ELIDED_HOME_POLICY,
                       "operation": ARCHIVER.ELIDED_HOME_OPERATION}, receipt["operations"])
        row = next(item for item in receipt["files"] if item["path"] == path.name)
        self.assertEqual(row["changes"], [{"json_pointer": "/commands/0/command",
                                           "replacements": 1,
                                           "policy": ARCHIVER.ELIDED_HOME_POLICY}])
        self.assertNotIn(".scratch/lanes", (dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        record = (dest / "record.md").read_text()
        self.assertIn("`<elided-home-path>`", record)
        self.assertIn("The only permitted changes are", record)
        self.assertNotIn("Only current-repository-root prefixes in top-level `notes` strings were removed.",
                         record)

    def test_a_named_home_directory_still_refuses_with_the_elided_home_policy(self) -> None:
        self.retained_result(commands=[{"command": "python3 /home/user/tool.py", "exit_code": 0}])
        self.assertIn("private absolute filesystem path",
                      self.refusal(redact_elided_home_paths=True))

    def test_absolute_paths_with_glob_segments_still_refuse(self) -> None:
        for text in ("Kept in /tmp/*/evidence.json.",
                     "Searched * /etc/passwd.",
                     "Searched gpt-* /home/user/evidence.json."):
            with self.subTest(text=text):
                self.build()
                self.retained_result(summary=text)
                self.assertIn("private absolute filesystem path", self.refusal())

    def test_bare_system_root_names_in_results_and_packets_are_not_filesystem_paths(self) -> None:
        path, _ = self.retained_result(
            validation={"no_host_paths": "No /home, /tmp or .scratch string appears in any file."},
            notes=["Searched /usr and /etc for nothing; /var.", "Grep terms: '/home' \"/tmp\"."])
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        packet.write_text("STAGE: scope-gate\nPRIOR_FINDINGS: "
                          + json.dumps([{"problem": "A /home or /tmp string in the leaf."}]) + "\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), path.read_bytes())
        self.assertEqual((dest / "packets/scope-gate-0000.txt").read_bytes(), packet.read_bytes())

    def test_system_root_subpaths_and_longer_names_still_refuse(self) -> None:
        for text in ("Kept in /home/user.",
                     "Kept in /home/.",
                     "Kept in /tmp/x.json.",
                     "Kept in /tmpfoo.",
                     "Kept in /tmp.d now.",
                     "Kept in /opt/tool and /home.",
                     "Searched /home /srv/data."):
            with self.subTest(text=text):
                self.build()
                self.retained_result(summary=text)
                self.assertIn("private absolute filesystem path", self.refusal())

    def test_derivative_still_verifies_original_hash_before_any_replacement(self) -> None:
        path, _ = self.retained_result(notes=f"Inspect {self.root}/research/evidence.md")
        path.write_bytes(path.read_bytes() + b"\n")
        self.assertIn("result hash mismatch", self.refusal(redact_repository_paths=True))

    def test_privacy_refusal_preserves_an_empty_destination_and_leaves_no_partial_archive(self) -> None:
        self.retained_result(notes=str(self.root.parent / "external/evidence.json"))
        empty = self.root / "empty"
        empty.mkdir()
        self.refusal(output=empty, redact_repository_paths=True)
        self.assertTrue(empty.is_dir())
        self.assertEqual(list(empty.iterdir()), [])


class ArtifactPathDerivativeTests(Fixture):
    def test_existing_options_still_refuse_absolute_artifact_paths(self) -> None:
        self.retained_result(artifact_path=f"{self.root}/research/evidence.md")
        for options in ({}, {"redact_repository_paths": True},
                        {"redact_operation_handles": True},
                        {"redact_repository_paths": True, "redact_operation_handles": True}):
            with self.subTest(options=options):
                self.assertIn("private absolute filesystem path", self.refusal(**options))

    def test_only_the_top_level_artifact_path_changes_with_a_complete_receipt(self) -> None:
        path, original = self.retained_result(
            artifact_path=f"{self.root}/research/evidence.md", notes="Read research/evidence.md.",
            summary="The bounded evidence supports the finding.",
            review_inputs={"files": {"src/sources/work.toml": "b" * 64}},
            findings=[{"id": "F1", "severity": "accepted"}])
        native, original_bytes = tree(self.run_dir), path.read_bytes()
        dest = self.archived(relativize_artifact_paths=True)
        self.assertEqual(json.loads((dest / path.name).read_text()),
                         {**original, "artifact_path": "research/evidence.md"})
        self.assertEqual(tree(self.run_dir), native)
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual((receipt["schema"], receipt["run_id"]), (3, RUN))
        self.assertEqual(receipt["operations"], [
            {"policy": ARCHIVER.ARTIFACT_PATH_POLICY, "operation": ARCHIVER.ARTIFACT_PATH_OPERATION}])
        row = next(item for item in receipt["files"] if item["path"] == path.name)
        self.assertEqual(row, {
            "path": path.name, "native_sha256": sha(original_bytes),
            "archived_sha256": sha((dest / path.name).read_bytes()),
            "changes": [{"json_pointer": "/artifact_path", "replacements": 1,
                         "policy": ARCHIVER.ARTIFACT_PATH_POLICY}]})
        for item in receipt["files"]:
            self.assertEqual(item["archived_sha256"], sha((dest / item["path"]).read_bytes()))
            if item["path"] != path.name:
                self.assertEqual(item["native_sha256"], item["archived_sha256"])
                self.assertEqual(item["changes"], [])
        record = (dest / "record.md").read_text()
        self.assertIn("explicitly declared public derivatives", record)
        self.assertIn("`artifact_path`", record)
        self.assertIn(row["native_sha256"], record)
        self.assertIn(row["archived_sha256"], record)
        self.assertFalse(any(str(self.root).encode() in data for data in tree(dest).values()))

    def test_all_three_policies_are_independent_and_receipted_in_fixed_order(self) -> None:
        path, original = self.retained_result(
            artifact_path=f"{self.root}/research/evidence.md",
            notes=f"Read {self.root}/research/audit.md; aggregate session12345.")
        dest = self.archived(relativize_artifact_paths=True, redact_repository_paths=True,
                             redact_operation_handles=True)
        self.assertEqual(json.loads((dest / path.name).read_text()), {
            **original, "artifact_path": "research/evidence.md",
            "notes": "Read research/audit.md; <operation-handle>."})
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual(receipt["schema"], 3)
        policies = [ARCHIVER.REDACTION_POLICY, ARCHIVER.OPERATION_HANDLE_POLICY,
                    ARCHIVER.ARTIFACT_PATH_POLICY]
        self.assertEqual([row["policy"] for row in receipt["operations"]], policies)
        changed = next(row["changes"] for row in receipt["files"] if row["path"] == path.name)
        self.assertEqual(changed, [
            {"json_pointer": "/notes", "replacements": 1, "policy": policies[0]},
            {"json_pointer": "/notes", "replacements": 1, "policy": policies[1]},
            {"json_pointer": "/artifact_path", "replacements": 1, "policy": policies[2]}])

    def test_substantive_fields_nested_paths_and_artifact_handles_still_refuse(self) -> None:
        absolute = f"{self.root}/research/evidence.md"
        for field, value in (
            ("summary", f"Checked {absolute}"),
            ("review_inputs", {"paths": [absolute]}),
            ("findings", [{"problem": f"Inspect {absolute}"}]),
            ("notes", [{"text": f"Inspect {absolute}"}]),
            ("outputs", [{"artifact_path": absolute}]),
            ("artifact_path", {"path": absolute}),
            ("artifact_path", f"{self.root}/research/aggregate session12345.json"),
        ):
            with self.subTest(field=field, value=value):
                self.build()
                fields = {"artifact_path": absolute, field: value}
                self.retained_result(**fields)
                self.refusal(relativize_artifact_paths=True, redact_repository_paths=True,
                             redact_operation_handles=True)

    def test_other_absolute_and_noncanonical_artifact_paths_refuse(self) -> None:
        for value in (
            str(self.root.parent / "external/evidence.md"), str(self.root) + "-other/evidence.md",
            str(self.root), str(self.root) + "/", str(self.root) + "/../external/evidence.md",
            str(self.root) + "/research//evidence.md", str(self.root) + "/./research/evidence.md",
            str(self.root) + "/research/evidence.md/", str(self.root) + "/research/\0evidence.md",
            r"C:\fixture\evidence.md", r"\\fixture-host\evidence.md",
            f"https://example.test/source?path={self.root}/research/evidence.md",
        ):
            with self.subTest(value=value):
                self.retained_result(artifact_path=value)
                self.refusal(relativize_artifact_paths=True)

    def test_a_symlink_cannot_make_an_external_artifact_a_repository_descendant(self) -> None:
        with tempfile.TemporaryDirectory(dir=self.root.parent) as outside:
            (self.root / "linked").symlink_to(outside, target_is_directory=True)
            self.retained_result(artifact_path=f"{self.root}/linked/evidence.md")
            self.assertIn("canonical repository descendant",
                          self.refusal(relativize_artifact_paths=True))

    def test_relative_artifact_paths_keep_their_exact_native_bytes(self) -> None:
        path, _ = self.retained_result(artifact_path="research/evidence.md")
        original = path.read_bytes()
        dest = self.archived(relativize_artifact_paths=True)
        self.assertEqual((dest / path.name).read_bytes(), original)
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertTrue(all(row["native_sha256"] == row["archived_sha256"]
                            and row["changes"] == [] for row in receipt["files"]))

    def test_reproduction_is_deterministic_and_preserves_native_state(self) -> None:
        self.retained_result(artifact_path=f"{self.root}/research/evidence.md",
                             notes=f"Read {self.root}/research/audit.md.")
        before = tree(self.run_dir)
        options = {"relativize_artifact_paths": True, "redact_repository_paths": True}
        first = self.archived(output=self.root / "first", **options)
        second = self.archived(output=self.root / "second", **options)
        self.assertEqual(tree(first), tree(second))
        self.assertEqual(tree(self.run_dir), before)

    def test_native_hash_is_verified_before_artifact_path_relativization(self) -> None:
        path, _ = self.retained_result(artifact_path=f"{self.root}/research/evidence.md")
        path.write_bytes(path.read_bytes() + b"\n")
        self.assertIn("result hash mismatch", self.refusal(relativize_artifact_paths=True))

    def test_cli_wires_the_separately_opted_in_artifact_path_policy(self) -> None:
        path, _ = self.retained_result(artifact_path=f"{self.root}/research/evidence.md")
        native = tree(self.run_dir)
        with mock.patch("builtins.print"):
            result = ARCHIVER.main([
                RUN, "--cycles", CYCLES, "--root", str(self.root), "--relativize-artifact-paths"])
        self.assertEqual(result, 0)
        self.assertEqual(json.loads((self.leaf_archive / path.name).read_text())["artifact_path"],
                         "research/evidence.md")
        self.assertEqual(tree(self.run_dir), native)


class WorkerScratchTests(Fixture):
    """The driver's declared worker scratch directory, outside the checkout."""

    def setUp(self) -> None:
        super().setUp()
        self.outside = tempfile.TemporaryDirectory(dir=self.root.parent)
        self.workers = Path(self.outside.name) / "run01" / "workers"
        self.workers.mkdir(parents=True)

    def tearDown(self) -> None:
        self.outside.cleanup()
        super().tearDown()

    def test_existing_options_still_refuse_worker_scratch_paths(self) -> None:
        self.retained_result(validation={"worker_logs": f"{self.workers}/build-artifacts-0"})
        for options in ({}, {"redact_repository_paths": True},
                        {"redact_repository_paths": True, "redact_operation_handles": True,
                         "relativize_artifact_paths": True}):
            with self.subTest(options=options):
                self.assertIn("private absolute filesystem path", self.refusal(**options))

    def test_the_declared_directory_becomes_a_placeholder_in_any_result_string(self) -> None:
        path, original = self.retained_result(
            notes=f"Probes in {self.workers}/research-0/chron-base/. and "
                  f"{self.workers}/research-0/fetch; see https://example.test/a/b.",
            validation={"worker_logs": f"{self.workers}/build-artifacts-0 (check.json, rerun.log)",
                        "passed": True},
            review_inputs={"files": {"src/sources/work.toml": "b" * 64}})
        native, original_bytes = tree(self.run_dir), path.read_bytes()
        dest = self.archived(redact_worker_scratch=str(self.workers))
        self.assertEqual(json.loads((dest / path.name).read_text()), {
            **original,
            "notes": "Probes in <worker-scratch>/research-0/chron-base/. and "
                     "<worker-scratch>/research-0/fetch; see https://example.test/a/b.",
            "validation": {"worker_logs": "<worker-scratch>/build-artifacts-0 (check.json, rerun.log)",
                           "passed": True}})
        self.assertEqual(tree(self.run_dir), native)
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual((receipt["schema"], receipt["run_id"]), (4, RUN))
        self.assertEqual(receipt["operations"], [
            {"policy": ARCHIVER.WORKER_SCRATCH_POLICY,
             "operation": ARCHIVER.WORKER_SCRATCH_OPERATION}])
        row = next(item for item in receipt["files"] if item["path"] == path.name)
        self.assertEqual(row, {
            "path": path.name, "native_sha256": sha(original_bytes),
            "archived_sha256": sha((dest / path.name).read_bytes()),
            "changes": [
                {"json_pointer": "/notes", "replacements": 2,
                 "policy": ARCHIVER.WORKER_SCRATCH_POLICY},
                {"json_pointer": "/validation/worker_logs", "replacements": 1,
                 "policy": ARCHIVER.WORKER_SCRATCH_POLICY}]})
        for item in receipt["files"]:
            if item["path"] != path.name:
                self.assertEqual(item["native_sha256"], item["archived_sha256"])
        record = (dest / "record.md").read_text()
        self.assertIn("`<worker-scratch>`", record)
        self.assertIn(row["archived_sha256"], record)
        private = str(self.outside.name).encode()
        self.assertFalse(any(private in data for data in tree(dest).values()))

    def test_policies_combine_in_fixed_order(self) -> None:
        path, original = self.retained_result(
            artifact_path=f"{self.root}/research/evidence.md",
            notes=f"Read {self.root}/research/audit.md and {self.workers}/x.log; "
                  "aggregate session12345.")
        dest = self.archived(redact_repository_paths=True, redact_operation_handles=True,
                             relativize_artifact_paths=True,
                             redact_worker_scratch=str(self.workers))
        self.assertEqual(json.loads((dest / path.name).read_text()), {
            **original, "artifact_path": "research/evidence.md",
            "notes": "Read research/audit.md and <worker-scratch>/x.log; <operation-handle>."})
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual(receipt["schema"], 4)
        self.assertEqual([row["policy"] for row in receipt["operations"]], [
            ARCHIVER.REDACTION_POLICY, ARCHIVER.OPERATION_HANDLE_POLICY,
            ARCHIVER.ARTIFACT_PATH_POLICY, ARCHIVER.WORKER_SCRATCH_POLICY])

    def test_the_declared_directory_must_be_an_existing_external_absolute_directory(self) -> None:
        inside = self.root / "inside"
        inside.mkdir()
        self.retained_result(notes=f"{self.workers}/x.log")
        for value in ("run01/workers", str(self.workers / "absent"), str(self.root),
                      str(inside), str(self.root.parent), "/"):
            with self.subTest(value=value):
                self.assertIn("--redact-worker-scratch", self.refusal(redact_worker_scratch=value))

    def test_traversal_sibling_prefixes_and_other_paths_still_refuse(self) -> None:
        sibling = Path(str(self.workers) + "-other")
        sibling.mkdir()
        for value in (f"{self.workers}/../elsewhere/x.log", f"{sibling}/x.log",
                      f"{self.workers}/a/../../elsewhere/x.log",
                      f"{self.workers}/../{self.workers.name}/x.log",
                      f"{self.root.parent}/x.log", f"see {self.workers}/x.log and /etc/hosts"):
            with self.subTest(value=value):
                self.build()
                self.retained_result(validation={"log": value})
                self.refusal(redact_worker_scratch=str(self.workers))

    def test_traversal_that_stays_inside_the_directory_is_redacted(self) -> None:
        path, original = self.retained_result(
            notes=f"Read {self.workers}/research-0/../resolve-context-0/x.html once.")
        dest = self.archived(redact_worker_scratch=str(self.workers))
        self.assertEqual(json.loads((dest / path.name).read_text()), {
            **original,
            "notes": "Read <worker-scratch>/research-0/../resolve-context-0/x.html once."})

    def test_reproduction_is_deterministic_and_preserves_native_state(self) -> None:
        self.retained_result(validation={"worker_logs": f"{self.workers}/b"})
        before = tree(self.run_dir)
        first = self.archived(output=self.root / "first", redact_worker_scratch=str(self.workers))
        second = self.archived(output=self.root / "second", redact_worker_scratch=str(self.workers))
        self.assertEqual(tree(first), tree(second))
        self.assertEqual(tree(self.run_dir), before)

    def test_cli_wires_the_worker_scratch_policy(self) -> None:
        path, _ = self.retained_result(validation={"worker_logs": f"{self.workers}/b"})
        with mock.patch("builtins.print"):
            result = ARCHIVER.main([RUN, "--cycles", CYCLES, "--root", str(self.root),
                                    "--redact-worker-scratch", str(self.workers)])
        self.assertEqual(result, 0)
        self.assertEqual(json.loads((self.leaf_archive / path.name).read_text())
                         ["validation"]["worker_logs"], "<worker-scratch>/b")

    def test_a_spaced_template_root_is_prose_but_a_path_after_a_space_is_not(self) -> None:
        path, _ = self.retained_result(notes="Proof: --out <worker scratch>/proof, 4 pages.")
        original = path.read_bytes()
        dest = self.archived(output=self.root / "first")
        self.assertEqual((dest / path.name).read_bytes(), original)
        self.build()
        self.retained_result(notes="Proof: <worker scratch> /home/fixture/proof")
        self.assertIn("private absolute filesystem path", self.refusal())


class InterventionWorkerScratchTests(Fixture):
    """The eighth opt-in: the declared scratch directory in a driver's intervention."""

    def setUp(self) -> None:
        super().setUp()
        self.outside = tempfile.TemporaryDirectory(dir=self.root.parent)
        self.workers = Path(self.outside.name) / "run01" / "workers"
        self.workers.mkdir(parents=True)
        self.intervention = self.run_dir / "interventions/0000.json"
        self.note = {"stage": "source-registration", "encoded": False,
                     "text": f"Host notes: research 0's bytes in {self.workers}/research-0000/ "
                             f"and resolve-context-0000/ as read-only input."}
        self.intervention.write_text(json.dumps(self.note), encoding="utf-8")

    def tearDown(self) -> None:
        self.outside.cleanup()
        super().tearDown()

    def test_the_result_policy_alone_still_refuses_an_intervention_path(self) -> None:
        for options in ({}, {"redact_worker_scratch": str(self.workers)},
                        {"redact_worker_scratch": str(self.workers),
                         "redact_repository_paths": True}):
            with self.subTest(options=options):
                self.assertIn("private absolute filesystem path in interventions/0000.json",
                              self.refusal(**options))

    def test_the_opt_in_needs_the_declared_directory(self) -> None:
        self.assertIn("--redact-intervention-worker-scratch needs --redact-worker-scratch",
                      self.refusal(redact_intervention_worker_scratch=True))

    def test_the_opt_in_and_the_general_intervention_flag_are_alternatives(self) -> None:
        # Both write receipt schema 8 under different policy names; the general
        # flag would overwrite this one's intervention output, so neither runs.
        self.assertIn("are alternatives: give one",
                      self.refusal(redact_worker_scratch=str(self.workers),
                                   redact_intervention_worker_scratch=True,
                                   redact_interventions=True))

    def test_the_declared_directory_becomes_a_placeholder_in_an_intervention(self) -> None:
        native, original = tree(self.run_dir), self.intervention.read_bytes()
        dest = self.archived(redact_worker_scratch=str(self.workers),
                             redact_intervention_worker_scratch=True)
        self.assertEqual(json.loads((dest / "interventions/0000.json").read_text()), {
            **self.note,
            "text": "Host notes: research 0's bytes in <worker-scratch>/research-0000/ "
                    "and resolve-context-0000/ as read-only input."})
        self.assertEqual(tree(self.run_dir), native)
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual(receipt["schema"], 8)
        self.assertEqual(receipt["operations"], [
            {"policy": ARCHIVER.WORKER_SCRATCH_POLICY,
             "operation": ARCHIVER.WORKER_SCRATCH_OPERATION},
            {"policy": ARCHIVER.INTERVENTION_SCRATCH_POLICY,
             "operation": ARCHIVER.INTERVENTION_SCRATCH_OPERATION}])
        row = next(item for item in receipt["files"]
                   if item["path"] == "interventions/0000.json")
        self.assertEqual(row, {
            "path": "interventions/0000.json", "native_sha256": sha(original),
            "archived_sha256": sha((dest / "interventions/0000.json").read_bytes()),
            "changes": [{"json_pointer": "/text", "replacements": 1,
                         "policy": ARCHIVER.INTERVENTION_SCRATCH_POLICY}]})
        for item in receipt["files"]:
            if item["path"] != "interventions/0000.json":
                self.assertEqual(item["native_sha256"], item["archived_sha256"])
        record = (dest / "record.md").read_text()
        self.assertIn("recorded driver intervention", record)
        # Schema 8 is shared with --redact-interventions; its wording follows
        # that flag's policy names, never the schema number.
        self.assertNotIn("and so is the `text` string", record)
        self.assertNotIn("under the intervention policies above", record)
        private = str(self.outside.name).encode()
        self.assertFalse(any(private in data for data in tree(dest).values()))

    def test_other_paths_and_traversal_in_an_intervention_still_refuse(self) -> None:
        for value in (f"see {self.workers}/x.log and /etc/hosts",
                      f"{self.workers}/../elsewhere/x.log", f"{self.root}/research/a.md"):
            with self.subTest(value=value):
                self.intervention.write_text(json.dumps({"text": value}), encoding="utf-8")
                self.refusal(redact_worker_scratch=str(self.workers),
                             redact_intervention_worker_scratch=True)

    def test_cli_wires_the_intervention_policy(self) -> None:
        with mock.patch("builtins.print"):
            result = ARCHIVER.main([RUN, "--cycles", CYCLES, "--root", str(self.root),
                                    "--redact-worker-scratch", str(self.workers),
                                    "--redact-intervention-worker-scratch"])
        self.assertEqual(result, 0)
        self.assertIn("<worker-scratch>/research-0000/", json.loads(
            (self.leaf_archive / "interventions/0000.json").read_text())["text"])


class OperationHandleTests(Fixture):
    # Synthetic fixture identifiers, never live execution handles.
    handle = "aggregate session12345"

    def test_decoded_packet_header_handles_refuse_without_modifying_native_inputs(self) -> None:
        path = self.run_dir / "packets/scope-gate-0000.txt"
        path.write_text('PRIOR_FINDINGS: [{"notes": "aggregate\\u0020session12345"}]\n')
        self.state["packet_hashes"][0]["hash"] = sha(path.read_bytes())
        self.write_json("state.json", self.state)
        self.assertIn("operation handle", self.refusal(redact_operation_handles=True))

    def test_wrapped_packet_handles_refuse_without_modifying_native_inputs(self) -> None:
        path = self.run_dir / "packets/scope-gate-0000.txt"
        path.write_text("Completed through aggregate\nsession12345.\n")
        self.state["packet_hashes"][0]["hash"] = sha(path.read_bytes())
        self.write_json("state.json", self.state)
        self.assertIn("operation handle", self.refusal(redact_operation_handles=True))

    def test_default_and_repository_path_option_refuse_operation_handles(self) -> None:
        self.retained_result(notes=f"Completed through {self.handle}.")
        for options in ({}, {"redact_repository_paths": True}):
            with self.subTest(options=options):
                self.assertIn("private aggregate session operation handle", self.refusal(**options))

    def test_explicit_scalar_notes_have_a_hash_receipt_and_unchanged_native_seals(self) -> None:
        notes = (f"Completed through {self.handle}; checked AGGREGATE SESSION 7. "
                 "John 1:1; https://example.test/aggregate%20session12345.pdf.")
        path, original = self.retained_result(
            notes=notes, summary="The decision is unchanged.",
            review_inputs={"schema": 5, "sha256": "b" * 64, "paths": ["src/sources/work.toml"]},
            artifact_path="research/evidence.md", findings=[{"id": "F1", "severity": "accepted"}])
        native, original_bytes = tree(self.run_dir), path.read_bytes()
        dest = self.archived(redact_operation_handles=True)
        result = json.loads((dest / path.name).read_bytes())
        expected = notes.replace(self.handle, "<operation-handle>").replace(
            "AGGREGATE SESSION 7", "<operation-handle>")
        self.assertEqual(result, {**original, "notes": expected})
        self.assertEqual(tree(self.run_dir), native)
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_bytes())
        self.assertEqual(receipt["schema"], 2)
        self.assertEqual(receipt["operations"], [{
            "policy": ARCHIVER.OPERATION_HANDLE_POLICY, "operation": ARCHIVER.HANDLE_OPERATION}])
        row = next(item for item in receipt["files"] if item["path"] == path.name)
        self.assertEqual(row, {"path": path.name, "native_sha256": sha(original_bytes),
            "archived_sha256": sha((dest / path.name).read_bytes()), "changes": [{
                "json_pointer": "/notes", "policy": ARCHIVER.OPERATION_HANDLE_POLICY,
                "replacements": 2}]})
        original_archive = ARCHIVER.collect(self.root, RUN).files
        for item in receipt["files"]:
            if item["path"] != path.name:
                self.assertEqual(item["changes"], [])
                self.assertEqual(item["native_sha256"], item["archived_sha256"])
                if item["path"] in original_archive:
                    self.assertEqual((dest / item["path"]).read_bytes(), original_archive[item["path"]])
        record = (dest / ARCHIVER.RECORD).read_text()
        self.assertIn("`<operation-handle>`", record)
        self.assertIn(row["native_sha256"], record)
        self.assertIn(row["archived_sha256"], record)
        self.assertNotIn(self.handle, json.dumps(receipt))

    def test_flat_list_notes_record_counts_at_each_changed_pointer(self) -> None:
        notes = [f"Completed through {self.handle}.", "A council's session 12 is historical.",
                 "aggregate session 1 and aggregate\nsession2."]
        path, original = self.retained_result(notes=notes)
        dest = self.archived(redact_operation_handles=True)
        self.assertEqual(json.loads((dest / path.name).read_bytes()), {**original, "notes": [
            "Completed through <operation-handle>.", notes[1],
            "<operation-handle> and <operation-handle>."]})
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_bytes())
        row = next(item for item in receipt["files"] if item["path"] == path.name)
        self.assertEqual(row["changes"], [
            {"json_pointer": "/notes/0", "policy": ARCHIVER.OPERATION_HANDLE_POLICY, "replacements": 1},
            {"json_pointer": "/notes/2", "policy": ARCHIVER.OPERATION_HANDLE_POLICY, "replacements": 2}])

    def test_substantive_and_nested_fields_refuse_instead_of_being_rewritten(self) -> None:
        original = (self.run_dir / "results/research-review-0001.json").read_bytes()
        for field, value in (
            ("summary", self.handle), ("artifact_path", self.handle),
            ("review_inputs", {"notes": self.handle}),
            ("findings", [{"notes": self.handle}]),
            ("notes", {"text": self.handle}), ("notes", [{"text": self.handle}]),
            (self.handle, "field names are audited too"),
        ):
            with self.subTest(field=field, value=value):
                (self.run_dir / "results/research-review-0001.json").write_bytes(original)
                self.retained_result(**{field: value})
                self.assertIn("operation handle", self.refusal(redact_operation_handles=True))

    def test_packets_seeds_interventions_and_terminal_reports_refuse(self) -> None:
        for kind in ("packet", "bootstrap", "manifest", "intervention", "status", "replay"):
            with self.subTest(kind=kind):
                self.build()
                if kind == "packet":
                    path = self.run_dir / "packets/scope-gate-0000.txt"
                    path.write_text(self.handle)
                    self.state["packet_hashes"][0]["hash"] = sha(path.read_bytes())
                    self.write_json("state.json", self.state)
                elif kind == "bootstrap":
                    path = self.run_dir / "bootstrap.json"
                    path.write_text(json.dumps({"notes": self.handle}))
                    self.manifest["bootstrap"]["sha256"] = sha(path.read_bytes())
                    self.write_json("manifest.json", self.manifest)
                elif kind == "manifest":
                    self.manifest["notes"] = self.handle
                    self.write_json("manifest.json", self.manifest)
                elif kind == "intervention":
                    (self.run_dir / "interventions/0000.json").write_text(json.dumps({"notes": self.handle}))
                else:
                    path = self.root / "engine" / f"{kind}.json"
                    report = json.loads(path.read_text())
                    report["notes"] = self.handle
                    path.write_text(json.dumps(report))
                self.assertIn("operation handle", self.refusal(redact_operation_handles=True))

    def test_cycles_metadata_cannot_publish_a_recognized_handle(self) -> None:
        self.assertIn("operation handle", self.refusal(
            cycles=f"workflows/reviews/{self.handle}/CYCLES.md", redact_operation_handles=True))

    def test_archive_filenames_cannot_publish_a_recognized_handle(self) -> None:
        original = self.run_dir / "results/research-review-0001.json"
        renamed = original.with_name(self.handle + ".json")
        original.rename(renamed)
        self.state["result_hashes"][-1]["path"] = f"build/tpt-runs/{RUN}/results/{renamed.name}"
        self.write_json("state.json", self.state)
        self.assertIn("operation handle in an archive filename",
                      self.refusal(redact_operation_handles=True))

    def test_each_flag_is_independent_and_the_combination_is_deterministic(self) -> None:
        path, original = self.retained_result(notes=[
            f"Read {self.root}/research/audit.md via {self.handle}.",
            "https://example.test/aggregate%20session12345.pdf remains a citation."])
        self.assertIn("absolute filesystem path", self.refusal(redact_operation_handles=True))
        self.assertIn("operation handle", self.refusal(redact_repository_paths=True))
        native = tree(self.run_dir)
        first = self.archived(output=self.root / "first", redact_repository_paths=True,
                              redact_operation_handles=True)
        second = self.archived(output=self.root / "second", redact_repository_paths=True,
                               redact_operation_handles=True)
        self.assertEqual(tree(first), tree(second))
        self.assertEqual(tree(self.run_dir), native)
        self.assertEqual(json.loads((first / path.name).read_bytes()), {**original, "notes": [
            "Read research/audit.md via <operation-handle>.", original["notes"][1]]})
        receipt = json.loads((first / ARCHIVER.REDACTION_RECEIPT).read_bytes())
        self.assertEqual([op["policy"] for op in receipt["operations"]],
                         [ARCHIVER.REDACTION_POLICY, ARCHIVER.OPERATION_HANDLE_POLICY])
        row = next(item for item in receipt["files"] if item["path"] == path.name)
        self.assertEqual(row["changes"], [
            {"json_pointer": "/notes/0", "policy": ARCHIVER.REDACTION_POLICY, "replacements": 1},
            {"json_pointer": "/notes/0", "policy": ARCHIVER.OPERATION_HANDLE_POLICY, "replacements": 1}])

    def test_handle_free_notes_and_source_urls_preserve_exact_result_bytes(self) -> None:
        path, _ = self.retained_result(notes="Session 12; https://example.test/aggregate%20session12345.pdf")
        expected = path.read_bytes()
        dest = self.archived(redact_operation_handles=True)
        self.assertEqual((dest / path.name).read_bytes(), expected)
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_bytes())
        self.assertTrue(all(not row["changes"] and row["native_sha256"] == row["archived_sha256"]
                            for row in receipt["files"]))

    def test_native_hash_is_verified_before_handle_redaction(self) -> None:
        path, _ = self.retained_result(notes=self.handle)
        path.write_bytes(path.read_bytes() + b"\n")
        self.assertIn("result hash mismatch", self.refusal(redact_operation_handles=True))

    def test_path_option_alone_preserves_legacy_archive_bytes(self) -> None:
        path, _ = self.retained_result(
            notes=f"Read {self.root}/research/audit.md; stable source https://example.test/source.pdf.",
            summary="The decision remains unchanged.",
            review_inputs={"sha256": "b" * 64, "paths": ["src/sources/work.toml"]})
        native_hash = sha(path.read_bytes()).encode()
        data = tree(self.archived(redact_repository_paths=True))
        normalized = b"".join(name.encode() + b"\0" + raw.replace(
            native_hash, b"<native-result-sha256>") + b"\0" for name, raw in sorted(data.items()))
        # Captured from the preceding exporter; only the temporary-root-dependent
        # native result hash is normalized. Other tests verify that hash exactly.
        self.assertEqual(sha(normalized), "b174ffbad3cac4480dd3bfde9662eb10f5e4df0e9d034066720c368748024ba2")


class UserHomeTests(Fixture):
    """Bare user-home tokens in retained result strings, never subpaths."""

    def test_existing_options_refuse_bare_user_home(self) -> None:
        home = Path.home().resolve().as_posix()
        self.retained_result(summary=f"Hygiene grep found zero {home} or .scratch paths.")
        for options in ({}, {"redact_repository_paths": True}):
            with self.subTest(options=options):
                self.assertIn("private absolute filesystem path", self.refusal(**options))

    def test_bare_user_home_becomes_placeholder_with_schema_5_receipt(self) -> None:
        home = Path.home().resolve().as_posix()
        path, original = self.retained_result(
            summary=f"Confirmed zero {home}, or .scratch occurrences; https://example.test{home}/doc.")
        native, original_bytes = tree(self.run_dir), path.read_bytes()
        dest = self.archived(redact_user_home=True)
        self.assertEqual(json.loads((dest / path.name).read_text()), {
            **original,
            "summary": f"Confirmed zero <user-home>, or .scratch occurrences; https://example.test{home}/doc."})
        self.assertEqual(tree(self.run_dir), native)
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual((receipt["schema"], receipt["run_id"]), (5, RUN))
        self.assertEqual(receipt["operations"], [
            {"policy": ARCHIVER.USER_HOME_POLICY, "operation": ARCHIVER.USER_HOME_OPERATION}])
        row = next(item for item in receipt["files"] if item["path"] == path.name)
        self.assertEqual(row["native_sha256"], sha(original_bytes))
        self.assertEqual(row["archived_sha256"], sha((dest / path.name).read_bytes()))
        self.assertEqual(row["changes"], [
            {"json_pointer": "/summary", "replacements": 1, "policy": ARCHIVER.USER_HOME_POLICY}])
        record = (dest / "record.md").read_text()
        self.assertIn("`<user-home>`", record)
        self.assertNotIn(home, record)
        self.assertNotIn(home, (dest / ARCHIVER.REDACTION_RECEIPT).read_text())

    def test_subpaths_under_user_home_still_refuse(self) -> None:
        home = Path.home().resolve().as_posix()
        self.retained_result(summary=f"Read {home}/private/notes.txt.")
        self.assertIn("private absolute filesystem path", self.refusal(redact_user_home=True))

    def test_packets_with_bare_user_home_still_refuse(self) -> None:
        home = Path.home().resolve().as_posix()
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        packet.write_text(f"Check {home}\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        self.assertIn("private absolute filesystem path", self.refusal(redact_user_home=True))


class HomeRelativePathTests(Fixture):
    """Whole home-relative path tokens (~/...) in retained result strings."""

    NOTE = ("Limitation: guidance asks that ~/.agent-config/guidance/* be read; "
            "the envelope closes ~/.agent-config/, so it was not read.")

    def test_existing_options_refuse_home_relative_paths(self) -> None:
        self.retained_result(notes=[self.NOTE])
        for options in ({}, {"redact_repository_paths": True}, {"redact_user_home": True}):
            with self.subTest(options=options):
                self.assertIn("private absolute filesystem path", self.refusal(**options))

    def test_home_relative_paths_become_whole_placeholders_with_schema_7_receipt(self) -> None:
        path, original = self.retained_result(
            notes=[self.NOTE, "Source https://example.test/~/doc.html stays."])
        native, original_bytes = tree(self.run_dir), path.read_bytes()
        dest = self.archived(redact_home_relative_paths=True)
        self.assertEqual(json.loads((dest / path.name).read_text()), {
            **original,
            "notes": ["Limitation: guidance asks that <home-relative-path> be read; "
                      "the envelope closes <home-relative-path>, so it was not read.",
                      "Source https://example.test/~/doc.html stays."]})
        self.assertEqual(tree(self.run_dir), native)
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual((receipt["schema"], receipt["run_id"]), (7, RUN))
        self.assertEqual(receipt["operations"], [
            {"policy": ARCHIVER.HOME_RELATIVE_POLICY, "operation": ARCHIVER.HOME_RELATIVE_OPERATION}])
        row = next(item for item in receipt["files"] if item["path"] == path.name)
        self.assertEqual(row["native_sha256"], sha(original_bytes))
        self.assertEqual(row["archived_sha256"], sha((dest / path.name).read_bytes()))
        self.assertEqual(row["changes"], [
            {"json_pointer": "/notes/0", "replacements": 2, "policy": ARCHIVER.HOME_RELATIVE_POLICY}])
        record = (dest / "record.md").read_text()
        self.assertIn("`<home-relative-path>`", record)
        for text in (record, (dest / ARCHIVER.REDACTION_RECEIPT).read_text(),
                     (dest / path.name).read_text()):
            self.assertNotIn(".agent-config", text)

    def test_absolute_paths_and_packets_still_refuse(self) -> None:
        for sample in ("Read ~/notes and /srv/private/notes.txt.", "Read ~/notes and C:\\x."):
            with self.subTest(sample=sample):
                self.retained_result(summary=sample)
                self.assertIn("private absolute filesystem path",
                              self.refusal(redact_home_relative_paths=True))
        self.build()
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        packet.write_text("Check ~/.agent-config/guidance\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        self.assertIn("private absolute filesystem path",
                      self.refusal(redact_home_relative_paths=True))


class InterventionRedactionTests(Fixture):
    """--redact-interventions: the selected path policies, on each intervention's text."""

    interventions = 2

    def setUp(self) -> None:
        super().setUp()
        self.outside = tempfile.TemporaryDirectory(dir=self.root.parent)
        self.scratch_dir = Path(self.outside.name) / "scratchpad"
        self.harness_dir = Path(self.outside.name) / "-harness-results"
        self.scratch_dir.mkdir()
        self.harness_dir.mkdir()

    def tearDown(self) -> None:
        self.outside.cleanup()
        super().tearDown()

    def briefing(self) -> str:
        return (f"**Packet.** `{self.root}/build/tpt-runs/{RUN}/packets/research-0000.txt`.\n"
                f"**Repository.** The checkout is `{self.root}`; start each command there.\n"
                f"**Result.** Write `{self.scratch_dir}/run-no2/results/research-0000.json`; "
                f"scratch `{self.scratch_dir}/run-no2/work/research-0000/` is yours.\n"
                f"Closed: (`{self.harness_dir}/` and `~/.agent-config/projects/`), "
                "`~/workspaces/`; see https://example.test/~/doc and "
                "https://example.test/tmp/kept.")

    def intervene(self, index: int, text: str, **extra) -> Path:
        """An intervention as the engine writes one."""
        record = {"encoded": False, "stage": "research", "text": text,
                  "timestamp": "2026-12-09T10:00:00Z", **extra}
        path = self.run_dir / "interventions" / f"{index:04d}.json"
        path.write_text(json.dumps(record, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        return path

    def all_policies(self, **extra) -> dict:
        return {"redact_interventions": True, "redact_repository_paths": True,
                "redact_worker_scratch": [str(self.scratch_dir), str(self.harness_dir)],
                "redact_home_relative_paths": True, **extra}

    def test_without_the_flag_every_path_policy_still_refuses_intervention_text(self) -> None:
        self.intervene(0, self.briefing())
        for options in ({}, {"redact_repository_paths": True},
                        {key: value for key, value in self.all_policies().items()
                         if key != "redact_interventions"}):
            with self.subTest(options=options):
                self.assertIn("private absolute filesystem path", self.refusal(**options))

    def test_only_the_text_string_changes_with_a_schema_8_receipt(self) -> None:
        changed = self.intervene(0, self.briefing())
        untouched = self.intervene(1, "Cold-reviewer envelope; scratch closed.")
        native, original = tree(self.run_dir), json.loads(changed.read_text())
        dest = self.archived(**self.all_policies())
        archived = json.loads((dest / "interventions/0000.json").read_text())
        self.assertEqual(archived, {**original, "text": (
            f"**Packet.** `build/tpt-runs/{RUN}/packets/research-0000.txt`.\n"
            "**Repository.** The checkout is `<repository>`; start each command there.\n"
            "**Result.** Write `<worker-scratch>/run-no2/results/research-0000.json`; "
            "scratch `<worker-scratch>/run-no2/work/research-0000/` is yours.\n"
            "Closed: (`<worker-scratch>/` and `<home-relative-path>`), "
            "`<home-relative-path>`; see https://example.test/~/doc and "
            "https://example.test/tmp/kept.")})
        # Written as the engine writes an intervention: only the string differs.
        self.assertEqual((dest / "interventions/0000.json").read_text(),
                         json.dumps(archived, sort_keys=True, indent=2) + "\n")
        self.assertEqual((dest / "interventions/0001.json").read_bytes(), untouched.read_bytes())
        self.assertEqual(tree(self.run_dir), native)
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual((receipt["schema"], receipt["run_id"]), (8, RUN))
        self.assertEqual([row["policy"] for row in receipt["operations"]], [
            ARCHIVER.REDACTION_POLICY, ARCHIVER.WORKER_SCRATCH_POLICY,
            ARCHIVER.HOME_RELATIVE_POLICY, ARCHIVER.INTERVENTION_REPOSITORY_POLICY,
            ARCHIVER.INTERVENTION_WORKER_SCRATCH_POLICY,
            ARCHIVER.INTERVENTION_HOME_RELATIVE_POLICY])
        self.assertEqual(receipt["operations"][1]["operation"],
                         ARCHIVER.WORKER_SCRATCH_OPERATION_MANY)
        rows = {row["path"]: row for row in receipt["files"]}
        self.assertEqual(rows["interventions/0000.json"], {
            "path": "interventions/0000.json", "native_sha256": sha(changed.read_bytes()),
            "archived_sha256": sha((dest / "interventions/0000.json").read_bytes()),
            "changes": [
                {"json_pointer": "/text", "replacements": 2,
                 "policy": ARCHIVER.INTERVENTION_REPOSITORY_POLICY},
                {"json_pointer": "/text", "replacements": 3,
                 "policy": ARCHIVER.INTERVENTION_WORKER_SCRATCH_POLICY},
                {"json_pointer": "/text", "replacements": 2,
                 "policy": ARCHIVER.INTERVENTION_HOME_RELATIVE_POLICY}]})
        for name, row in rows.items():
            self.assertEqual(row["archived_sha256"], sha((dest / name).read_bytes()))
            if name != "interventions/0000.json":
                self.assertEqual((row["native_sha256"], row["changes"]),
                                 (row["archived_sha256"], []))
        record = (dest / "record.md").read_text()
        self.assertIn("and so is the `text` string of each intervention", record)
        self.assertIn("in each intervention's top-level `text` string", record)
        self.assertIn("`<repository>`", record)
        self.assertIn("Their `text` strings are public derivatives", record)
        private = (str(self.outside.name), ".agent-config", "~/workspaces")
        for name, data in tree(dest).items():
            for value in private:
                self.assertNotIn(value.encode(), data, name)

    def test_each_policy_applies_only_when_selected(self) -> None:
        home = Path.home().resolve().as_posix()
        ancestor = self.root.resolve().parents[1].as_posix()
        self.intervene(0, f"Grep {home} and ({ancestor}/...) and ~/notes too.")
        self.intervene(1, f"Read {self.scratch_dir}/x.log.")
        dest = self.archived(redact_interventions=True, redact_user_home=True,
                             redact_repository_ancestors=True, redact_home_relative_paths=True,
                             redact_worker_scratch=str(self.scratch_dir))
        self.assertEqual(json.loads((dest / "interventions/0000.json").read_text())["text"],
                         "Grep <user-home> and (<repository-ancestor>/...) and "
                         "<home-relative-path> too.")
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual(receipt["operations"][-4:], [
            {"policy": ARCHIVER.INTERVENTION_WORKER_SCRATCH_POLICY,
             "operation": ARCHIVER.INTERVENTION_WORKER_SCRATCH_OPERATION},
            {"policy": ARCHIVER.INTERVENTION_USER_HOME_POLICY,
             "operation": ARCHIVER.INTERVENTION_USER_HOME_OPERATION},
            {"policy": ARCHIVER.INTERVENTION_REPO_ANCESTOR_POLICY,
             "operation": ARCHIVER.INTERVENTION_REPO_ANCESTOR_OPERATION},
            {"policy": ARCHIVER.INTERVENTION_HOME_RELATIVE_POLICY,
             "operation": ARCHIVER.INTERVENTION_HOME_RELATIVE_OPERATION}])
        self.assertNotIn(ARCHIVER.INTERVENTION_REPOSITORY_POLICY, json.dumps(receipt))
        self.assertNotIn(home, json.dumps(receipt))
        self.build()
        self.intervene(0, f"Read {self.root}/research/audit.md.")
        self.assertIn("private absolute filesystem path", self.refusal(
            output=self.root / "unselected", redact_interventions=True,
            redact_home_relative_paths=True))

    def test_elided_home_paths_in_intervention_text_with_schema_9_record(self) -> None:
        self.intervene(0, "Ran python3 /home/\u2026/.scratch/lanes/tool.py check.")
        self.intervene(1, "Clean intervention.")
        self.assertIn("private absolute filesystem path",
                      self.refusal(redact_elided_home_paths=True))
        dest = self.archived(redact_interventions=True, redact_elided_home_paths=True)
        self.assertEqual(
            json.loads((dest / "interventions/0000.json").read_text())["text"],
            "Ran python3 <elided-home-path> check.",
        )
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual(receipt["schema"], 9)
        self.assertEqual(receipt["operations"], [
            {"policy": ARCHIVER.ELIDED_HOME_POLICY,
             "operation": ARCHIVER.ELIDED_HOME_OPERATION},
            {"policy": ARCHIVER.INTERVENTION_ELIDED_HOME_POLICY,
             "operation": ARCHIVER.INTERVENTION_ELIDED_HOME_OPERATION},
        ])
        rows = {row["path"]: row for row in receipt["files"]}
        self.assertEqual(rows["interventions/0000.json"]["changes"], [
            {"json_pointer": "/text", "replacements": 1,
             "policy": ARCHIVER.INTERVENTION_ELIDED_HOME_POLICY},
        ])
        record = (dest / "record.md").read_text()
        self.assertIn("and so is the `text` string of each intervention", record)
        self.assertIn("in each intervention's top-level `text` string", record)
        self.assertIn("`<elided-home-path>`", record)
        self.assertIn("Their `text` strings are public derivatives under the intervention policies above",
                      record)
        self.assertNotIn("Only current-repository-root prefixes in top-level `notes` strings were removed.",
                         record)

    def test_the_flag_needs_a_path_policy(self) -> None:
        self.intervene(0, "Cold-reviewer envelope; scratch closed.")
        for options in ({}, {"redact_operation_handles": True},
                        {"relativize_artifact_paths": True}):
            with self.subTest(options=options):
                self.assertIn("--redact-interventions",
                              self.refusal(redact_interventions=True, **options))

    def test_other_keys_and_residual_paths_still_refuse_the_whole_archive(self) -> None:
        for text, extra in (
            ("Clean text.", {"stage": f"{self.root}/research"}),
            ("Clean text.", {"notes": f"{self.scratch_dir}/x.log"}),
            (f"Read {self.root.parent}/elsewhere/x.log.", {}),
            ("Read /etc/hosts.", {}),
            (f"Read {self.scratch_dir}/../elsewhere/x.log.", {}),
            (f"Read {self.root}/research//audit.md.", {}),
            (f"Grep {Path.home().resolve().as_posix()}.", {}),
            (f"Completed through aggregate session12345 in {self.root}/x.", {}),
        ):
            with self.subTest(text=text, extra=extra):
                self.build()
                self.intervene(0, text, **extra)
                self.refusal(**self.all_policies(redact_operation_handles=True))

    def test_reproduction_is_deterministic_and_flag_order_does_not_matter(self) -> None:
        self.intervene(0, self.briefing())
        self.retained_result(notes=f"Probes in {self.harness_dir}/a and {self.scratch_dir}/b.")
        before = tree(self.run_dir)
        first, second = self.root / "cli-first", self.root / "cli-second"
        for output, dirs in ((first, (self.scratch_dir, self.harness_dir)),
                             (second, (self.harness_dir, self.scratch_dir))):
            with mock.patch("builtins.print"):
                result = ARCHIVER.main([
                    RUN, "--cycles", CYCLES, "--root", str(self.root), "--output", str(output),
                    "--redact-interventions", "--redact-repository-paths",
                    "--redact-home-relative-paths",
                    "--redact-worker-scratch", str(dirs[0]),
                    "--redact-worker-scratch", str(dirs[1])])
            self.assertEqual(result, 0)
        self.assertEqual(tree(first), tree(second))
        self.assertEqual(tree(self.run_dir), before)
        receipt = json.loads((first / ARCHIVER.REDACTION_RECEIPT).read_text())
        row = next(item for item in receipt["files"]
                   if item["path"] == "research-review-0001.json")
        self.assertEqual(row["changes"], [{"json_pointer": "/notes", "replacements": 2,
                                           "policy": ARCHIVER.WORKER_SCRATCH_POLICY}])
        self.assertIn("worker scratch directories", (first / "record.md").read_text())

    def test_one_worker_scratch_directory_keeps_the_schema_4_receipt(self) -> None:
        self.retained_result(validation={"worker_logs": f"{self.scratch_dir}/b"})
        first = self.archived(output=self.root / "string",
                              redact_worker_scratch=str(self.scratch_dir))
        second = self.archived(output=self.root / "list",
                               redact_worker_scratch=[str(self.scratch_dir)])
        self.assertEqual(tree(first), tree(second))
        receipt = json.loads((first / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual((receipt["schema"], receipt["operations"]), (4, [
            {"policy": ARCHIVER.WORKER_SCRATCH_POLICY,
             "operation": ARCHIVER.WORKER_SCRATCH_OPERATION}]))
        self.assertNotIn("directories", (first / "record.md").read_text())


class QuotedSlashSuffixTests(Fixture):
    """Single-quoted editorial slash-suffixes ('/grace') are prose, not paths."""

    def test_single_quoted_lowercase_slash_suffix_stays_exact_in_results_and_packets(self) -> None:
        path, _ = self.retained_result(
            summary="Removed the unsupported '/grace' addition from Mode 3.")
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        packet.write_text("PRIOR_FINDINGS: [{\"problem\":\"remove '/grace' from reason/grace\"}]\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        expected_result, expected_packet = path.read_bytes(), packet.read_bytes()
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), expected_result)
        self.assertEqual((dest / "packets/scope-gate-0000.txt").read_bytes(), expected_packet)
        self.assertFalse((dest / ARCHIVER.REDACTION_RECEIPT).exists())

    def test_unquoted_subpaths_and_nonword_quoted_paths_still_refuse(self) -> None:
        for sample in (
            "Unquoted /grace still refuses.",
            "Subpath '/grace/sub' still refuses.",
            "Extension '/grace.txt' still refuses.",
            "Hyphenated '/my-dir' still refuses.",
            "System subpath '/home/user' still refuses.",
            "Temp subpath '/tmp/x' still refuses.",
        ):
            with self.subTest(sample=sample):
                self.retained_result(summary=sample)
                self.assertIn("private absolute filesystem path", self.refusal())


class UrlLanguageSegmentTests(Fixture):
    """A URL's language segment named in prose ("under /en/") is not a path."""

    def test_two_letter_language_segment_stays_exact_in_results(self) -> None:
        path, _ = self.retained_result(summary=(
            "st-en.html, the English at the same path under /en/, HTTP 200; "
            "the Latin is under /la/."))
        expected = path.read_bytes()
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), expected)
        self.assertFalse((dest / ARCHIVER.REDACTION_RECEIPT).exists())

    def test_deeper_longer_or_marked_segments_still_refuse(self) -> None:
        for sample in (
            "A subpath /en/x still refuses.",
            "Three letters /eng/ still refuse.",
            "Capitals /EN/ still refuse.",
            "Digits /e1/ still refuse.",
            "A dot after /en/.cache still refuses.",
            "A hyphen after /en/-x still refuses.",
            "One slash /en still refuses.",
            "System subpath /home/user still refuses.",
        ):
            with self.subTest(sample=sample):
                self.retained_result(summary=sample)
                self.assertIn("private absolute filesystem path", self.refusal())


class TranscriptionLineBreakTests(Fixture):
    """A word hyphenated across a line break ("spon-/sam") is prose, not a path."""

    def test_hyphenated_line_breaks_in_a_quoted_transcription_stay_exact(self) -> None:
        path, _ = self.retained_result(observations=[{"note": (
            "Col. 576 lines 6-11 read on the image: 'consensus resolvit sponsionem. Pervolat "
            "ad spon-/sam ... humanæ de-/sponsationis ... neque au-/ferat a Joseph virginem, "
            "sed reddat Christo, cui est in/utero'.")}])
        expected = path.read_bytes()
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), expected)
        self.assertFalse((dest / ARCHIVER.REDACTION_RECEIPT).exists())

    def test_a_path_after_a_hyphen_still_refuses(self) -> None:
        for sample in ("Logs in x-/home/user.", "Read word-/tmp/x now.", "See a-/b.txt.",
                       "Copy to -/var/log.", "Hyphen then digits a-/2024 refuse.",
                       "Space then root - /srv/data refuses."):
            with self.subTest(sample=sample):
                self.retained_result(summary=sample)
                self.assertIn("private absolute filesystem path", self.refusal())


class CitationAndTransliterationSlashTests(Fixture):
    """Numbered citation sub-items (16(c)/59-60) and apostrophe-final transliterations (hu'/autos/Ipse) are prose."""

    def test_citation_subitem_and_transliteration_slashes_stay_exact(self) -> None:
        path, _ = self.retained_result(
            summary="Verified NUALC 5/16(c)/59-60 and Hebrew/LXX/Latin hu'/autos and hu'/autos/Ipse.")
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        packet.write_text("PRIOR_FINDINGS: [{\"problem\":\"check 16(c)/59-60 and hu'/autos/Ipse\"}]\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        expected_result, expected_packet = path.read_bytes(), packet.read_bytes()
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), expected_result)
        self.assertEqual((dest / "packets/scope-gate-0000.txt").read_bytes(), expected_packet)
        self.assertFalse((dest / ARCHIVER.REDACTION_RECEIPT).exists())

    def test_pathlike_citation_or_apostrophe_forms_still_refuse(self) -> None:
        for sample in (
            "Non-numeric suffix 16(c)/secret still refuses.",
            "System subpath 16(c)/etc/passwd still refuses.",
            "Extra segment 16(c)/59-60/secret still refuses.",
            "File extension 16(c)/59.txt still refuses.",
            "Unnumbered (c)/59-60 still refuses.",
            "Single-quoted 'hu'/autos still refuses.",
            "System subpath hu'/home/user still refuses.",
            "System subpath hu'/tmp/x still refuses.",
            "File extension hu'/autos/file.txt still refuses.",
            "Hyphenated hu'/my-dir still refuses.",
            "Numeric hu'/123 still refuses.",
            "Single-letter hu'/a still refuses.",
            "Prefixed foo/hu'/autos still refuses.",
        ):
            with self.subTest(sample=sample):
                self.retained_result(summary=sample)
                self.assertIn("private absolute filesystem path", self.refusal())
class QuotedWordGlossTests(Fixture):
    """A quoted foreign word joined to its one-word gloss ('palaestae'/wrestling) is prose."""

    def test_quoted_word_and_gloss_stay_exact(self) -> None:
        path, _ = self.retained_result(
            summary="Ambrose on Psalm 38 (the 'palaestae'/wrestling image), then 'λόγος'/word.")
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        packet.write_text("REVIEW_INPUTS: [{\"basis\":\"the 'palaestae'/wrestling image\"}]\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        expected_result, expected_packet = path.read_bytes(), packet.read_bytes()
        dest = self.archived()
        self.assertEqual((dest / path.name).read_bytes(), expected_result)
        self.assertEqual((dest / "packets/scope-gate-0000.txt").read_bytes(), expected_packet)
        self.assertFalse((dest / ARCHIVER.REDACTION_RECEIPT).exists())

    def test_pathlike_quoted_forms_still_refuse(self) -> None:
        for sample in (
            "System subpath 'palaestae'/tmp/x still refuses.",
            "User subpath 'palaestae'/Users/someone still refuses.",
            "Quoted root 'home'/someone still refuses.",
            "Quoted root 'Users'/someone still refuses.",
            "Extra segment 'palaestae'/wrestling/notes still refuses.",
            "File extension 'palaestae'/wrestling.txt still refuses.",
            "Hyphenated 'palaestae'/my-dir still refuses.",
            "Numeric 'palaestae'/123 still refuses.",
            "Alphanumeric 'palaestae'/dir2 still refuses.",
            "Short word 'hu'/autos still refuses.",
            "Short gloss 'palaestae'/ab still refuses.",
            "Prefixed notes/'palaestae'/wrestling still refuses.",
            "Unquoted path /wrestling still refuses.",
        ):
            with self.subTest(sample=sample):
                self.retained_result(summary=sample)
                self.assertIn("private absolute filesystem path", self.refusal())


class RepositoryAncestorTests(Fixture):
    """Elided strict ancestor prefixes (<ancestor>/...) in retained result strings."""

    def test_existing_options_refuse_elided_repository_ancestor(self) -> None:
        ancestor = self.root.resolve().parents[1].as_posix()
        self.retained_result(observations=[{"location": "a", "note": f"Path ({ancestor}/...) leaked."}])
        for options in ({}, {"redact_repository_paths": True}, {"redact_user_home": True}):
            with self.subTest(options=options):
                self.assertIn("private absolute filesystem path", self.refusal(**options))

    def test_elided_repository_ancestor_becomes_placeholder_with_schema_6_receipt(self) -> None:
        ancestor = self.root.resolve().parents[1].as_posix()
        path, original = self.retained_result(
            observations=[{
                "location": "research/production-review.md",
                "note": f"Records machine path ({ancestor}/...); https://example.test{ancestor}/... stays.",
            }])
        native, original_bytes = tree(self.run_dir), path.read_bytes()
        dest = self.archived(redact_repository_ancestors=True)
        self.assertEqual(json.loads((dest / path.name).read_text()), {
            **original,
            "observations": [{
                "location": "research/production-review.md",
                "note": f"Records machine path (<repository-ancestor>/...); https://example.test{ancestor}/... stays.",
            }],
        })
        self.assertEqual(tree(self.run_dir), native)
        receipt = json.loads((dest / ARCHIVER.REDACTION_RECEIPT).read_text())
        self.assertEqual((receipt["schema"], receipt["run_id"]), (6, RUN))
        self.assertEqual(receipt["operations"], [
            {"policy": ARCHIVER.REPO_ANCESTOR_POLICY, "operation": ARCHIVER.REPO_ANCESTOR_OPERATION}])
        row = next(item for item in receipt["files"] if item["path"] == path.name)
        self.assertEqual(row["native_sha256"], sha(original_bytes))
        self.assertEqual(row["archived_sha256"], sha((dest / path.name).read_bytes()))
        self.assertEqual(row["changes"], [
            {"json_pointer": "/observations/0/note", "replacements": 1,
             "policy": ARCHIVER.REPO_ANCESTOR_POLICY}])
        record = (dest / "record.md").read_text()
        self.assertIn("`<repository-ancestor>/...`", record)
        self.assertNotIn(ancestor, record)
        self.assertNotIn(ancestor, (dest / ARCHIVER.REDACTION_RECEIPT).read_text())

    def test_non_ancestors_and_non_elided_paths_and_packets_still_refuse(self) -> None:
        ancestor = self.root.resolve().parents[1].as_posix()
        for sample in (
            f"Non-elided {ancestor}/sibling/file.txt refuses.",
            f"Non-ancestor /unrelated/tree/... refuses.",
        ):
            with self.subTest(sample=sample):
                self.retained_result(summary=sample)
                self.assertIn("private absolute filesystem path",
                              self.refusal(redact_repository_ancestors=True))
        packet = self.run_dir / "packets/scope-gate-0000.txt"
        packet.write_text(f"Check ({ancestor}/...)\n")
        self.state["packet_hashes"][0]["hash"] = sha(packet.read_bytes())
        self.write_json("state.json", self.state)
        self.assertIn("private absolute filesystem path",
                      self.refusal(redact_repository_ancestors=True))


class PluralTests(Fixture):
    interventions = 2

    def test_several_interventions_are_spoken_of_in_the_plural(self) -> None:
        record = (self.archived() / "record.md").read_text(encoding="utf-8")
        self.assertIn("`interventions/` holds the 2 manual interventions this run "
                      "recorded. They are unencoded workflow debt, not acceptances.", record)


class NoInterventionTests(Fixture):
    interventions = 0
    stages = (("scope-gate", 0, "BLOCKED"),)
    disposition = "BLOCKED"

    def test_a_blocked_run_with_no_intervention_says_so(self) -> None:
        dest = self.archived()
        record = (dest / "record.md").read_text(encoding="utf-8")
        self.assertIn("Terminal disposition **BLOCKED**.", record)
        self.assertIn("The run recorded 1 result over 1 packet, which is preserved", record)
        self.assertIn("The run recorded no manual intervention", record)
        self.assertFalse((dest / "interventions").exists())


class RefusalTests(Fixture):
    def test_a_run_that_is_not_terminal_is_refused(self) -> None:
        self.state.update(disposition=None, current_stage="research-review")
        self.write_json("state.json", self.state)
        message = self.refusal()
        self.assertIn("is not terminal", message)
        self.assertIn("'research-review'", message)

    def test_an_existing_archive_is_never_overwritten(self) -> None:
        self.archived()
        self.assertIn("refusing to overwrite", self.refusal())
        occupied = self.root / "occupied"
        occupied.mkdir()
        (occupied / "keep.txt").write_text("mine")
        self.assertIn("refusing to overwrite", self.refusal(output=occupied))

    def test_a_result_that_no_longer_hashes_to_its_record_is_refused(self) -> None:
        (self.run_dir / "results" / "research-review-0001.json").write_text("{}")
        self.assertIn("result hash mismatch", self.refusal())

    def test_a_packet_that_no_longer_hashes_to_its_record_is_refused(self) -> None:
        (self.run_dir / "packets" / "scope-gate-0000.txt").write_text("edited\n")
        self.assertIn("packet hash mismatch", self.refusal())

    def test_a_recorded_path_outside_the_run_is_not_followed(self) -> None:
        self.state["result_hashes"][0]["path"] = "src/elsewhere.json"
        self.write_json("state.json", self.state)
        self.assertIn("recorded outside", self.refusal())

    def test_a_packet_without_a_result_is_refused(self) -> None:
        self.state["result_hashes"].pop()
        self.write_json("state.json", self.state)
        self.assertIn("3 packets but 2 results", self.refusal())

    def test_lane_evidence_is_refused_rather_than_dropped(self) -> None:
        self.state["result_hashes"][0]["lanes"] = [{"lane": "a", "path": "x", "hash": "y"}]
        self.write_json("state.json", self.state)
        self.assertIn("lane evidence", self.refusal())

    def test_a_replay_that_does_not_confirm_integrity_is_refused(self) -> None:
        (self.root / "engine" / "replay.json").write_text(json.dumps(
            {"run_id": RUN, "disposition": "ACCEPTED", "recorded_file_intact": False}))
        self.assertIn("does not confirm", self.refusal())

    def test_an_engine_that_fails_is_refused(self) -> None:
        (self.root / "engine" / "status.rc").write_text("2")
        self.assertIn("exited 2", self.refusal())

    def test_another_workflows_run_is_refused(self) -> None:
        self.manifest["workflow_id"] = "proper"
        self.write_json("manifest.json", self.manifest)
        self.assertIn("proper-study runs only", self.refusal())

    def test_a_missing_leaf_is_not_created(self) -> None:
        (self.root / LEAF).rmdir()
        self.assertIn("does not exist; write the archive elsewhere", self.refusal())

    def test_an_unknown_or_malformed_run_is_refused(self) -> None:
        self.assertIn("no run 0000000000000000", self.refusal(run="0000000000000000"))
        self.assertIn("is not a run id", self.refusal(run=RUN[:8]))
        self.assertIn("is not a run id", self.refusal(run="../../etc"))

    def test_a_machine_path_for_the_cycles_record_is_refused(self) -> None:
        self.assertIn("repository-relative", self.refusal(cycles="/tmp/CYCLES.md"))
        self.assertIn("repository-relative", self.refusal(cycles="../CYCLES.md"))


class ExitStatusTests(Fixture):
    """A driver reads the exit status; the process must give the right one."""

    def run_tool(self, *argv: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(TOOL), "--root", str(self.root), *argv],
            capture_output=True, text=True, cwd=ROOT,
        )

    def test_an_archive_exits_zero_and_names_what_it_wrote(self) -> None:
        result = self.run_tool(RUN, "--cycles", CYCLES)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout,
            f"archived ACCEPTED run {RUN}: 3 results, 3 packets, 1 intervention -> "
            f"{LEAF}/evaluations/proper-study-results/{RUN}\n",
        )

    def test_a_refusal_exits_one_with_the_error_on_stderr(self) -> None:
        self.run_tool(RUN, "--cycles", CYCLES)
        result = self.run_tool(RUN, "--cycles", CYCLES)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.startswith(ARCHIVER.ERROR), result.stderr)

    def test_the_cycles_record_is_required(self) -> None:
        self.assertEqual(self.run_tool(RUN).returncode, 2)

    def test_explicit_derivative_flag_records_a_public_archive(self) -> None:
        self.retained_result(notes=f"Inspect {self.root}/research/evidence.md")
        result = self.run_tool(RUN, "--cycles", CYCLES, "--redact-repository-paths")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.leaf_archive / ARCHIVER.REDACTION_RECEIPT).is_file())

    def test_explicit_operation_handle_option_and_combined_flag_order(self) -> None:
        self.retained_result(notes=f"Read {self.root}/research/audit.md through aggregate session12345.")
        first, second = self.root / "cli-first", self.root / "cli-second"
        for output, flags in ((first, ["--redact-operation-handles", "--redact-repository-paths"]),
                              (second, ["--redact-repository-paths", "--redact-operation-handles"])):
            result = self.run_tool(RUN, "--cycles", CYCLES, "--output", str(output), *flags)
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(tree(first), tree(second))


class ReproductionTests(unittest.TestCase):
    """Archiving an archived run again reproduces the committed archive exactly."""

    def test_every_available_run_reproduces_its_committed_archive(self) -> None:
        reproduced = 0
        for run, leaf, cycles in REPRODUCIBLE:
            committed = ROOT / leaf / "evaluations" / "proper-study-results" / run
            if not (ROOT / "build" / "tpt-runs" / run).is_dir() or not committed.is_dir():
                continue
            options = {}
            receipt_path = committed / ARCHIVER.REDACTION_RECEIPT
            if receipt_path.is_file():
                receipt = json.loads(receipt_path.read_text())
                self.assertIn(receipt["schema"], (1, 2, 3))
                policies = ({receipt["policy"]} if receipt["schema"] == 1 else
                            {item["policy"] for item in receipt["operations"]})
                arguments = {
                    ARCHIVER.REDACTION_POLICY: "redact_repository_paths",
                    ARCHIVER.OPERATION_HANDLE_POLICY: "redact_operation_handles",
                    ARCHIVER.ARTIFACT_PATH_POLICY: "relativize_artifact_paths",
                }
                self.assertLessEqual(policies, arguments.keys())
                options = {arguments[policy]: True for policy in policies}
            scratch_root = ROOT / ".scratch" / "proper-study-run-archive-reproduction"
            scratch_root.mkdir(parents=True, exist_ok=True)
            with self.subTest(run=run), tempfile.TemporaryDirectory(dir=scratch_root) as scratch:
                dest, _ = ARCHIVER.archive_run(
                    ROOT, run, cycles, str(Path(scratch) / run), **options)
                self.assertEqual(tree(dest), tree(committed))
                reproduced += 1
        if not reproduced:
            self.skipTest("no archived run's directory is held under build/tpt-runs/")


if __name__ == "__main__":
    unittest.main()
