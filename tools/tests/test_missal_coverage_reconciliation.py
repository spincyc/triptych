"""Reconcile real, isolated source graphs without accepting or rewriting drift."""
from __future__ import annotations

import copy
from contextlib import redirect_stdout
import io
import hashlib
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "tools/missal-coverage-reconciliation"
LOADER = importlib.machinery.SourceFileLoader("missal_reconciliation_test", str(TOOL))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
REPORT = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(REPORT)

WORK = "work.fixture.constituent"
EDITION = "edition.fixture.constituent.1900"
CONTAINER_EDITION = "edition.fixture.container.1900"
ARTIFACT = "artifact.fixture.container.1900.text"
SEGMENT = "segment.fixture.constituent.1900.text"


class CommandHelpTests(unittest.TestCase):
    def test_help_shows_both_real_commands_and_notes_without_audit_or_transcripts(self):
        output = io.StringIO()
        with mock.patch.object(REPORT, "run", side_effect=AssertionError("help ran the audit")), \
                redirect_stdout(output), self.assertRaises(SystemExit) as stopped:
            REPORT.main(["--help"])
        self.assertEqual(0, stopped.exception.code)
        help_text = output.getvalue()
        self.assertIn("examples (real invocations; `make check-examples` replays each one):", help_text)
        examples = REPORT.EXAMPLES[""]
        self.assertEqual([example.command for example in examples],
                         ["tools/missal-coverage-reconciliation", "tools/missal-coverage-reconciliation --json"])
        for example in examples:
            self.assertIn("$ " + example.command, help_text)
            self.assertIn(example.note, help_text)
            self.assertTrue(example.output, "each command must have an actual captured transcript")
            for line in example.output:
                self.assertNotIn(line, help_text)


class ReconciliationTests(unittest.TestCase):
    def setUp(self):
        scratch = Path(os.environ.get("TMPDIR", ROOT / ".scratch"))
        scratch.mkdir(parents=True, exist_ok=True)
        temporary = tempfile.TemporaryDirectory(prefix="missal-reconciliation-", dir=scratch)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        (self.root / "src/gpt").mkdir(parents=True)
        for name in ("container", "constituent"):
            base = f"src/sources/works/fixture/{name}"
            self.toml(base + "/work.toml", {
                "schema": 1, "record_type": "work", "id": f"work.fixture.{name}",
                "title": name, "responsible": "Constructed test fixture",
                "work_type": "test-fixture", "languages": ["en"], "locus_pattern": "line-[0-9]+",
            })
            self.toml(base + "/editions/1900/edition.toml", {
                "schema": 1, "record_type": "edition", "id": f"edition.fixture.{name}.1900",
                "work_id": f"work.fixture.{name}", "title": name, "language": "en",
                "publication": "Constructed fixture", "date": "1900",
            })
        self.artifact_base = "src/sources/works/fixture/container/editions/1900/artifacts/text/"
        body = b"Container introduction.\nConstituent text.\nContainer appendix.\n"
        self.write(self.artifact_base + "text.txt", body)
        self.digest = hashlib.sha256(body).hexdigest()
        self.artifact = {
            "schema": 2, "record_type": "artifact", "id": ARTIFACT,
            "edition_id": CONTAINER_EDITION, "artifact_type": "plain-text", "media_type": "text/plain",
            "storage": "tracked", "rights_status": "public-domain", "rights_basis": "Original test fixture",
            "rights_jurisdiction": "United States", "source_url": "https://example.org/fixture",
            "retrieved": "2026-01-01", "sha256": self.digest, "byte_size": len(body),
            "path": self.artifact_base + "text.txt", "indexable": True, "encoding": "utf-8", "page_count": 3,
        }
        self.toml(self.artifact_base + "artifact.toml", self.artifact)
        self.segment_path = "src/sources/works/fixture/constituent/editions/1900/segments/text.toml"
        self.segment = {
            "schema": 2, "record_type": "segment", "id": SEGMENT, "edition_id": EDITION,
            "artifact_id": ARTIFACT, "artifact_sha256": self.digest, "segment_type": "constituent-work",
            "states": ["cataloged", "acquired"], "context": "Constructed bounded constituent.",
            "physical_line_ranges": [[2, 2]], "artifact_page_ranges": [[2, 2]],
        }
        self.toml(self.segment_path, self.segment)
        self.candidate = {
            "id": "candidate", "source_library_work_id": WORK, "source_library_edition_id": EDITION,
            "source_artifact_ids": [ARTIFACT], "source_segment_ids": [SEGMENT], "source_ids": ["catalogue"],
        }
        self.write(REPORT.history.DEFAULT_SOURCE,
                   'schema_version = 1\nrecord_type = "catholic-eucharistic-history"\nscope_ref = "fixture"\n')
        self.write_inventory()
        self.write(REPORT.INVENTORIES["western"][0], "candidates = []\ncoverage = []\nsources = []\n")
        self.coverage = {
            "schema_version": 1, "record_type": "eucharistic-book-stage-coverage-audit",
            "audit_id": "fixture", "title": "Constructed coverage fixture",
            "inputs": [], "count_semantics": {
                "eastern_census_slots": 1, "western_coverage_trajectories": 0,
                "eastern_candidates": 1, "western_candidates": 0, "presentation_groups": 0,
                "eastern_empty_candidate_slots_at_input": [], "western_empty_candidate_slots_at_input": 0,
            },
            "dossier_snapshot": [], "canonical_traditions": [], "proposed_traditions": [],
            "sources": [], "western_trajectory_coverage": [],
            "eastern_church_coverage": [{
                "id": "church", "candidate_ids": ["candidate"],
                "dossier_coverage": {"status": "unmapped", "text_coverage_counts": {}},
            }],
            "validation": {"coverage_status_counts": {"unmapped": 1}},
        }
        self.refresh_fixture_snapshot()

    def write(self, relative, content):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode())

    def toml(self, relative, fields):
        self.write(relative, self.toml_fields(fields))

    @staticmethod
    def toml_fields(fields):
        return "".join(f"{key} = {json.dumps(value)}\n" for key, value in fields.items())

    def write_inventory(self):
        fields = {key: value for key, value in self.candidate.items() if key != "chronology"}
        nested = ("[records.chronology]\n" + self.toml_fields(self.candidate["chronology"])
                  if "chronology" in self.candidate else "")
        self.write(REPORT.INVENTORIES["eastern"][0],
                   '[[sources]]\nid = "catalogue"\n[[records]]\n' + self.toml_fields(fields) + nested
                   + '[[church_coverage]]\nid = "church"\ncandidate_ids = ["candidate"]\n')

    def witness(self, start, end, **fields):
        row = {"candidate_id": "candidate", "start_year": start, "end_year": end,
               "date_role": "independently authored date explanation", **fields}
        self.coverage["eastern_church_coverage"][0]["witnesses"] = [row]
        return row

    def chronology(self, start, end):
        self.candidate.update(chronology_start=start, chronology_end=end,
                              chronology_kind="publication", chronology_certainty="constructed fixture")

    def refresh_fixture_snapshot(self):
        # Only fixture setup updates pins here. The audit never does; --refresh is
        # the tool's one explicit writing mode and has its own tests below.
        self.coverage["inputs"] = [REPORT.history.fingerprint(self.root, self.root / path)
                                   for path in [REPORT.history.DEFAULT_SOURCE,
                                                *(spec[0] for spec in REPORT.INVENTORIES.values())]]
        self.write_coverage()

    def write_coverage(self):
        self.write(REPORT.COVERAGE, json.dumps(self.coverage))

    def codes(self, payload):
        return {row["code"] for row in payload["findings"]}

    def cli(self):
        return subprocess.run([sys.executable, "-B", str(TOOL), "--root", str(self.root), "--json"],
                              capture_output=True, text=True, check=False,
                              env={**os.environ, "TRIPTYCH_LIBRARY_CACHE": "1"})

    def filesystem_state(self):
        return {path.relative_to(self.root).as_posix():
                (path.stat().st_mtime_ns, path.read_bytes() if path.is_file() else None)
                for path in self.root.rglob("*")}

    def test_cross_work_segment_is_valid_and_unresolved_research_is_not_failure(self):
        result = self.cli()
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual("ok", payload["status"])
        self.assertEqual([], payload["findings"])
        self.assertEqual(["church"], payload["research_limits"]["coverage_rows_without_stages"])

    def test_taxonomy_requires_exact_membership_and_real_geography(self):
        path = REPORT.history.TAXONOMY_PATH
        self.write(path, '[traditions.one]\nrite_family="byzantine"\nregion="rome-italy"\nsubregion="Rome"\n')
        audit = REPORT.Audit(self.root)
        audit.taxonomy({"one"})
        self.assertEqual([], audit.findings)
        self.write(path, '[traditions.two]\nrite_family="byzantine"\nregion="unknown"\nsubregion=" "\n')
        audit.taxonomy({"one"})
        self.assertEqual({"missing-subregion", "stale-membership"}, {row["code"] for row in audit.findings})
        for value, code in [('traditions=[]', 'invalid-taxonomy'),
                            ('[traditions.one]\nrite_family="byzantine"\nregion=[]\nsubregion="Rome"', 'unknown-region')]:
            self.write(path, value)
            audit = REPORT.Audit(self.root)
            audit.taxonomy({"one"})
            self.assertEqual([code], [row["code"] for row in audit.findings])

    def test_malformed_permission_metadata_reports_findings(self):
        name = REPORT.PERMISSION_REGISTER
        path = REPORT.REVIEWS + name + ".json"
        for changes, code in [
                ({"register_counts": None}, "invalid-permission-register"),
                ({"register_counts": {"original_instrument_strict": {"batch5_with_stated_caveat": [None]}}},
                 "invalid-permission-caveats"),
                ({"scoped_supersessions": [None]}, "invalid-supersession"),
                ({"permissions": [{"id": "entry", "evidence_basis": []}]}, "invalid-evidence-basis")]:
            with self.subTest(changes=changes):
                self.write(path, json.dumps({"id": name, "register_counts": {}, "permissions": [], **changes}))
                audit = REPORT.Audit(self.root)
                audit.permissions()
                self.assertIn(code, {row["code"] for row in audit.findings})

    def test_invalid_evidence_basis_does_not_abort_subsequent_permission_checks(self):
        name = REPORT.PERMISSION_REGISTER
        path = REPORT.REVIEWS + name + ".json"
        packet = {
            "id": name,
            "permissions": [
                {"id": "bad-one", "evidence_basis": []},
                {"id": "bad-two", "evidence_basis": "   "},
                {"id": "orig", "scope": "A report.", "evidence_basis": "original-instrument"},
                {"id": "bad-copy", "duplicate_of": "orig", "scope": "Altered.", "evidence_basis": "original-instrument"},
            ],
            "scoped_supersessions": [{"permission_id": "orig", "supersedes": "missing",
                                      "scope": "S", "retained_evidence": "R"}],
            "register_counts": {},
        }
        self.write(path, json.dumps(packet))
        audit = REPORT.Audit(self.root)
        audit.permissions()
        invalid_basis_locs = {row["location"] for row in audit.findings if row["code"] == "invalid-evidence-basis"}
        self.assertEqual(invalid_basis_locs, {"bad-one", "bad-two"})
        codes = {row["code"] for row in audit.findings}
        self.assertIn("invalid-permission-copy", codes)
        self.assertIn("invalid-supersession", codes)
        self.assertIn("stale-permission-count", codes)

    def test_permission_register_distinguishes_copies_and_scoped_supersessions(self):
        name = REPORT.PERMISSION_REGISTER
        path = REPORT.REVIEWS + name + ".json"
        original = {"id": "first", "scope": "A historical report."}
        duplicate = {**original, "id": "copy", "duplicate_of": "first"}
        fresh = {"id": "second", "evidence_basis": "original-instrument"}
        packet = {"id": name, "permissions": [original, duplicate, fresh],
                  "scoped_supersessions": [{"permission_id": "second", "supersedes": "first",
                                             "scope": "Approval", "retained_evidence": "Reception"}],
                  "register_counts": {"by_register": {name: 3}, "raw_findings": 3, "distinct_findings": 2,
                                      "active_permission_findings": 1, "by_evidence_basis": {"original-instrument": 1},
                                      "uncaveated_original_instruments": 1}}

        def codes():
            self.write(path, json.dumps(packet))
            audit = REPORT.Audit(self.root)
            audit.permissions()
            return {row["code"] for row in audit.findings}

        self.assertEqual(set(), codes())
        duplicate["scope"] = "Different evidence"
        self.assertEqual({"invalid-permission-copy"}, codes())
        packet["permissions"].append(original)
        self.assertIn("duplicate-id", codes())
        self.assertIn("stale-permission-count", codes())
        packet["scoped_supersessions"][0]["supersedes"] = "missing"
        self.assertIn("invalid-supersession", codes())

    def test_container_requires_an_explicit_matching_segment_on_this_row(self):
        del self.candidate["source_segment_ids"]
        self.write_inventory()
        self.refresh_fixture_snapshot()
        payload = REPORT.run(self.root)
        self.assertEqual({"edition-member-mismatch"}, self.codes(payload))

    def test_same_edition_artifact_needs_no_segment(self):
        self.candidate.update(source_library_work_id="work.fixture.container",
                              source_library_edition_id=CONTAINER_EDITION, source_segment_ids=[])
        self.write_inventory()
        self.refresh_fixture_snapshot()
        self.assertEqual([], REPORT.run(self.root)["findings"])

    def test_segment_for_another_edition_cannot_excuse_wrong_artifact(self):
        self.candidate["source_library_edition_id"] = CONTAINER_EDITION
        self.write_inventory()
        self.refresh_fixture_snapshot()
        payload = REPORT.run(self.root)
        self.assertIn("edition-work-mismatch", self.codes(payload))
        self.assertTrue(any(row["code"] == "edition-member-mismatch"
                            and row["location"].endswith(".source_segment_ids") for row in payload["findings"]))
        # The candidate's edition must match the segment, even when the artifact
        # is a valid container for another constituent elsewhere in the graph.
        self.candidate["source_library_edition_id"] = "edition.fixture.container.other"
        self.toml("src/sources/works/fixture/container/editions/other/edition.toml", {
            "schema": 1, "record_type": "edition", "id": self.candidate["source_library_edition_id"],
            "work_id": "work.fixture.container", "title": "Other edition", "language": "en",
            "publication": "Constructed fixture", "date": "1901",
        })
        self.candidate["source_library_work_id"] = "work.fixture.container"
        self.write_inventory()
        self.refresh_fixture_snapshot()
        payload = REPORT.run(self.root)
        self.assertTrue(any(row["code"] == "edition-member-mismatch"
                            and row["location"].endswith(".source_artifact_ids") for row in payload["findings"]))

    def test_segment_does_not_cover_sibling_or_derivative_artifact(self):
        sibling = copy.deepcopy(self.artifact)
        sibling.update(id="artifact.fixture.container.1900.sibling", storage="remote",
                       source_url="https://example.org/sibling", indexable=False,
                       derived_from=ARTIFACT, transformation="Constructed derivative fixture")
        for key in ("path", "encoding"):
            sibling.pop(key)
        self.toml("src/sources/works/fixture/container/editions/1900/artifacts/sibling/artifact.toml", sibling)
        self.candidate["source_artifact_ids"].append(sibling["id"])
        self.write_inventory()
        self.refresh_fixture_snapshot()
        payload = REPORT.run(self.root)
        self.assertEqual({"edition-member-mismatch"}, self.codes(payload))
        self.assertIn(sibling["id"], payload["findings"][0]["message"])

    def test_owner_rejects_stale_hash_or_out_of_bounds_segment(self):
        for field, value in (("artifact_sha256", "0" * 64), ("artifact_page_ranges", [[2, 4]]),
                             ("physical_line_ranges", [[2, 4]])):
            with self.subTest(field=field):
                changed = {**self.segment, field: value}
                self.toml(self.segment_path, changed)
                payload = REPORT.run(self.root)
                self.assertIn("source-owner-validation", self.codes(payload), payload)
        self.toml(self.segment_path, self.segment)

    def test_container_exception_does_not_reassign_passage_ownership(self):
        passage = "passage.fixture.container.1900.line-2"
        self.toml("src/sources/works/fixture/container/editions/1900/passages/line-2.toml", {
            "schema": 2, "record_type": "passage", "id": passage,
            "edition_id": CONTAINER_EDITION, "artifact_id": ARTIFACT,
            "artifact_sha256": self.digest, "locus": "line-2", "states": ["acquired"],
            "context": "A passage attributed to the container edition.", "physical_line_ranges": [[2, 2]],
        })
        self.candidate["source_library_passage_ids"] = [passage]
        self.write_inventory()
        self.refresh_fixture_snapshot()
        payload = REPORT.run(self.root)
        self.assertEqual({"edition-member-mismatch"}, self.codes(payload))
        self.assertTrue(payload["findings"][0]["location"].endswith(".source_library_passage_ids"))

    def test_unknown_and_wrong_type_canonical_records_remain_invalid(self):
        for segment, expected in (("segment.fixture.missing", "unknown-canonical-record"),
                                  (ARTIFACT, "canonical-type")):
            with self.subTest(segment=segment):
                self.candidate["source_segment_ids"] = [segment]
                self.write_inventory()
                self.refresh_fixture_snapshot()
                payload = REPORT.run(self.root)
                self.assertIn(expected, self.codes(payload))
                self.assertIn("edition-member-mismatch", self.codes(payload))

    def test_stale_coverage_and_unknown_references_fail_without_repair(self):
        self.coverage["count_semantics"]["eastern_candidates"] = 99
        self.coverage["inputs"][0]["sha256"] = "0" * 64
        self.coverage["eastern_church_coverage"][0]["candidate_ids"] = ["missing"]
        self.coverage["eastern_church_coverage"][0]["next_sources"] = {"inventory_source_ids": ["missing"]}
        self.write_coverage()
        before = self.filesystem_state()
        result = self.cli()
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertTrue({"stale-count", "stale-fingerprint", "stale-membership", "unknown-candidate", "unknown-source"}
                        <= self.codes(json.loads(result.stdout)))
        self.assertEqual(before, self.filesystem_state())

    def test_stale_witness_dates_fail_even_with_current_inventory_fingerprints(self):
        cases = (
            ((1900, 1900), (1901, 1901)),
            ((1870, 1890), (1870, 1880)),
            ((1870, 1890), (1880, 1880)),
            ((1900, 1900), (None, None)),
        )
        for canonical, snapshot in cases:
            with self.subTest(canonical=canonical, snapshot=snapshot):
                self.chronology(*canonical)
                self.witness(*snapshot)
                self.write_inventory()
                self.refresh_fixture_snapshot()
                before = self.filesystem_state()
                result = self.cli()
                self.assertEqual(1, result.returncode, result.stdout + result.stderr)
                findings = json.loads(result.stdout)["findings"]
                self.assertEqual(1, len(findings), findings)
                finding = findings[0]
                self.assertEqual(("stale", "stale-witness-date"), (finding["kind"], finding["code"]))
                self.assertEqual(REPORT.COVERAGE + ":eastern_church_coverage[church].witnesses[0]",
                                 finding["location"])
                self.assertEqual({"start_year": snapshot[0], "end_year": snapshot[1]}, finding["declared"])
                self.assertEqual({"start_year": canonical[0], "end_year": canonical[1]}, finding["actual"])
                self.assertEqual("candidate", finding["candidate_id"])
                self.assertEqual(before, self.filesystem_state())

    def test_changing_owner_to_unpositioned_invalidates_old_range_snapshot(self):
        self.chronology(1870, 1890)
        self.witness(1870, 1890)
        self.write_inventory()
        self.refresh_fixture_snapshot()
        self.assertEqual([], REPORT.run(self.root)["findings"])
        for field in ("start", "end", "kind", "certainty"):
            self.candidate.pop("chronology_" + field)
        self.candidate.update(date="Disputed composite range: 1870–1890", date_role="unresolved")
        self.write_inventory()
        # Refreshed pins are not evidence that the embedded witness dates agree.
        self.refresh_fixture_snapshot()
        payload = REPORT.run(self.root)
        self.assertEqual({"stale-witness-date"}, self.codes(payload))
        self.assertEqual({"start_year": None, "end_year": None}, payload["findings"][0]["actual"])
        self.witness(None, None)
        self.write_coverage()
        self.assertEqual([], REPORT.run(self.root)["findings"])

    def test_unpositioned_dates_and_authored_date_roles_remain_valid(self):
        self.candidate.update(date="circa 1700, disputed", date_role="unresolved")
        self.witness(None, None, date_role="unresolved or non-coordinate date; see qualification")
        self.write_inventory()
        self.refresh_fixture_snapshot()
        self.assertEqual([], REPORT.run(self.root)["findings"])
        self.chronology(1700, 1720)
        self.witness(1700, 1720, date_role="catalogue-publication-range-reported")
        self.write_inventory()
        self.refresh_fixture_snapshot()
        self.assertEqual([], REPORT.run(self.root)["findings"])

    def test_nested_chronology_controls_snapshot_in_preference_to_flat_fields(self):
        self.chronology(1900, 1900)
        self.candidate["chronology"] = {"start": 1880, "end": 1890, "kind": "attestation",
                                        "certainty": "constructed fixture"}
        self.witness(1880, 1890)
        self.write_inventory()
        self.refresh_fixture_snapshot()
        self.assertEqual([], REPORT.run(self.root)["findings"])
        self.witness(1900, 1900)
        self.write_coverage()
        payload = REPORT.run(self.root)
        self.assertEqual({"stale-witness-date"}, self.codes(payload))
        self.assertEqual({"start_year": 1880, "end_year": 1890}, payload["findings"][0]["actual"])

    def test_read_only_deterministic_cli_even_when_cache_is_enabled(self):
        before = self.filesystem_state()
        first, second = self.cli(), self.cli()
        self.assertEqual(0, first.returncode, first.stdout + first.stderr)
        self.assertEqual((first.returncode, first.stdout, first.stderr),
                         (second.returncode, second.stdout, second.stderr))
        self.assertEqual(before, self.filesystem_state())
        self.assertFalse((self.root / "build").exists())

    def refreshed(self, *arguments):
        result = subprocess.run([sys.executable, "-B", str(TOOL), "--root", str(self.root), "--refresh", "--json", *arguments],
                                capture_output=True, text=True, check=False)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.coverage = json.loads((self.root / REPORT.COVERAGE).read_text())
        return json.loads(result.stdout)

    def dossier(self, stages):
        self.write(REPORT.stages_owner.DIRECTORY + "/fixture.json", json.dumps({
            "dossier_id": "fixture-stages", "title": "Constructed dossier",
            "traditions": [{"id": "fixture-tradition", "label": "Constructed tradition"}],
            "stages": [{"id": key, "tradition_id": tradition, "witness_ids": witnesses, "status": status,
                        "text_coverage": "not-transcribed"} for key, tradition, witnesses, status in stages],
            "gaps": []}))

    def test_refresh_makes_a_stale_audit_pass_and_then_changes_nothing(self):
        self.chronology(1870, 1890)
        self.witness(1900, 1900)
        self.write_inventory()
        self.coverage["count_semantics"]["eastern_candidates"] = 99
        self.write_coverage()
        self.assertEqual(1, self.cli().returncode)
        report = self.refreshed("--checked-on", "2026-12-23")
        self.assertEqual("refreshed", report["status"])
        self.assertIn("count_semantics.eastern_candidates", report["changes"])
        self.assertIn("eastern_church_coverage[church].witnesses[candidate].start_year", report["changes"])
        self.assertEqual("2026-12-23", self.coverage["checked_on"])
        result = self.cli()
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        before = self.filesystem_state()
        self.assertEqual({"v": 1, "status": "current", "changes": []}, self.refreshed("--checked-on", "2030-01-01"))
        self.assertEqual(before, self.filesystem_state())

    def test_refresh_keeps_authored_decisions_and_cannot_hide_a_bad_reference(self):
        row = self.coverage["eastern_church_coverage"][0]
        row["candidate_ids"] = ["missing"]
        row["missing_stage_chain"] = "authored research"
        self.coverage["count_semantics"]["presentation_groups"] = 7
        self.write_coverage()
        self.refreshed()
        kept = self.coverage["eastern_church_coverage"][0]
        self.assertEqual(["missing"], kept["candidate_ids"])
        self.assertEqual("authored research", kept["missing_stage_chain"])
        self.assertEqual("unmapped", kept["dossier_coverage"]["status"])
        self.assertTrue({"unknown-candidate", "stale-membership"} <= self.codes(json.loads(self.cli().stdout)))

    def test_refresh_selects_stages_only_through_what_the_row_declares(self):
        self.dossier([("by-witness", "elsewhere", ["eastern:candidate"], "documented"),
                      ("by-tradition", "fixture-tradition", [], "provisional"),
                      ("unrelated", "elsewhere", ["western:candidate"], "documented")])
        row = self.coverage["eastern_church_coverage"][0]
        self.write(REPORT.history.TAXONOMY_PATH,
                   '[traditions.fixture-tradition]\nrite_family="byzantine"\nregion="rome-italy"\nsubregion="Rome"\n')
        row["canonical_tradition_ids"] = ["fixture-tradition"]
        row["dossier_coverage"].update(dossier_ids=["retired-dossier"], stage_ids=["retired-stage"])
        self.write_coverage()
        self.refreshed()
        detail = self.coverage["eastern_church_coverage"][0]["dossier_coverage"]
        self.assertEqual((["by-witness"], ["by-tradition"], ["fixture-stages"], {"not-transcribed": 2}),
                         (detail["stage_ids"], detail["provisional_stage_ids"], detail["dossier_ids"], detail["text_coverage_counts"]))
        self.assertEqual([("dossier:fixture-stages", REPORT.stages_owner.DIRECTORY + "/fixture.json")],
                         [(entry["id"], entry["path"]) for entry in self.coverage["inputs"] if "id" in entry])
        self.assertEqual((2, 1), (self.coverage["dossier_snapshot"][0]["documented_stage_count"],
                                  self.coverage["dossier_snapshot"][0]["provisional_stage_count"]))

    def test_checked_on_is_refused_outside_refresh(self):
        with mock.patch("sys.stderr", io.StringIO()), self.assertRaises(SystemExit) as refused:
            REPORT.main(["--root", str(self.root), "--checked-on", "2026-12-23"])
        self.assertEqual(2, refused.exception.code)

    def test_dangling_gap_ids_are_rejected_and_declared_gap_ids_pass(self):
        self.write(REPORT.stages_owner.DIRECTORY + "/fixture.json", json.dumps({
            "schema_version": 1,
            "record_type": "eucharistic-book-stages",
            "dossier_id": "fixture-stages",
            "title": "Constructed dossier",
            "traditions": [{
                "id": "fixture-tradition", "label": "Constructed tradition",
                "family": "eastern", "scope": "Fixture scope", "coverage_note": "Fixture note",
            }],
            "sources": [{
                "id": "fixture-stages:source-1", "title": "Constructed source",
                "url": "https://example.org/fixture-source", "kind": "primary-book",
                "inspection": "Inspected fixture", "checked_on": "2026-01-01",
                "status": "inspected", "limitations": "Constructed test fixture.",
            }],
            "stages": [{
                "id": "fixture-stages:by-witness", "tradition_id": "fixture-tradition",
                "label": "Constructed stage", "date_label": "1900",
                "start_year": 1900, "end_year": 1900, "date_kind": "publication",
                "status": "documented", "scope": "Fixture scope",
                "components": ["ordinary"], "witness_ids": [],
                "witness_label": "Fixture witness", "summary": "Constructed stage.",
                "text_coverage": "not-transcribed",
                "evidence": [{"source_id": "fixture-stages:source-1", "locus": "p. 1", "claim": "Fixture claim."}],
                "limitations": "Constructed fixture.", "reception": "Constructed reception.",
            }],
            "transitions": [],
            "gaps": [{
                "id": "fixture-stages:known-gap", "tradition_id": "fixture-tradition",
                "period": "1900", "missing": "Missing witness.",
                "next_source": "Check archive.", "consequence": "Unresolved.",
            }],
        }))
        row = self.coverage["eastern_church_coverage"][0]
        row["canonical_tradition_ids"] = ["fixture-tradition"]
        row["dossier_coverage"]["gap_ids"] = ["fixture-stages:known-gap"]
        self.write(REPORT.history.TAXONOMY_PATH,
                   '[traditions.fixture-tradition]\nrite_family="byzantine"\nregion="rome-italy"\nsubregion="Rome"\n')
        self.write_coverage()
        self.refreshed()
        self.assertEqual([], REPORT.run(self.root)["findings"])
        self.coverage["eastern_church_coverage"][0]["dossier_coverage"]["gap_ids"].append("fixture-stages:dangling-gap")
        self.write_coverage()
        payload = REPORT.run(self.root)
        self.assertEqual({"unknown-gap"}, self.codes(payload))
        finding = payload["findings"][0]
        self.assertEqual("invalid", finding["kind"])
        self.assertEqual("fixture-stages:dangling-gap", finding["reference"])
        self.assertTrue(finding["location"].endswith(".dossier_coverage.gap_ids"))


if __name__ == "__main__":
    unittest.main()
