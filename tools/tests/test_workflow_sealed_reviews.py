"""The proper-study definition driven end to end with stub commands.

The engine, the pipeline, its schemas and its fragments are the real ones. Only
the commands are stubs: a gate check fails while `fail/<check id>` exists, and a
seal hashes the few files its review reads.
"""
from __future__ import annotations

import copy
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
SCRATCH = ROOT / ".scratch"
SCRATCH.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT / "scripts"))
import _workflow  # noqa: E402
from _workflow import WorkflowEngine, WorkflowError  # noqa: E402

DOCUMENT = "liturgy/roman-rite/1962/propers/temporal/57-seventeenth-after-pentecost"
LEAF = "src/gpt/" + DOCUMENT
REGISTRY = "src/sources/registry.toml"
READS = {
    "research": [LEAF + "/research/scope.md", REGISTRY],
    "study": [LEAF + "/main.tex"],
    "synthesis": [LEAF + "/synthesis.tex"],
    "homily": [LEAF + "/homily.tex"],
}
SEAL = """import hashlib, json, pathlib, sys
files = {name: hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest()
         for name in sys.argv[2:]}
print(json.dumps({"schema": 1, "review": sys.argv[1], "files": files}))
"""
REVIEWS = ["research-review", "study-review", "synthesis-review", "homily-review"]
CLEAN = [
    "research", "source-registration", "research-review", "author-study",
    "study-review", "derive-synthesis", "synthesis-review", "derive-homily",
    "homily-review",
]
WRITES = {"research": "research/scope.md", "author-study": "main.tex",
          "derive-synthesis": "synthesis.tex", "derive-homily": "homily.tex"}


def finding(name, target=None, severity="blocking", location="main.tex", **more):
    entry = {"id": name, "severity": severity, "location": location,
             "problem": "p", "required_result": "r", **more}
    if severity == "blocking":
        entry["repair_target"] = target
    if severity == "accepted":
        entry.setdefault("accepted_because", "settled prose")
    return entry


class Run(unittest.TestCase):
    """One run of the real definition in a scratch checkout."""

    def setUp(self):
        temporary = tempfile.TemporaryDirectory(dir=SCRATCH)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        shutil.copytree(ROOT / "workflows", self.root / "workflows",
                        ignore=shutil.ignore_patterns("reviews", "handoffs"))
        self.path = self.root / "workflows/pipelines/proper-study.json"
        self.pipeline = json.loads(self.path.read_text())
        self.pipeline["document_discovery"].pop("validator")
        self.pipeline["argument_schema"]["language"]["derived"] = "echo en-US"
        for stage in self.pipeline["stages"]:
            if "review_input_command" in stage:
                review = stage["id"].removesuffix("-review")
                stage["review_input_command"] = " ".join(
                    ["python3 seal.py", review, *READS[review]])
            for check in stage.get("checks", []):
                check["command"] = (
                    f"test ! -e fail/{check['id']} || "
                    f"{{ cat fail/{check['id']} >&2; false; }}")
        self.adjust(self.pipeline)
        self.path.write_text(json.dumps(self.pipeline))
        (self.root / "seal.py").write_text(SEAL)
        (self.root / "fail").mkdir()
        for names in READS.values():
            for name in names:
                self.write(name, "original")
        self.stages = {stage["id"]: stage for stage in self.pipeline["stages"]}
        self.engine = WorkflowEngine(self.root, self.root / "workflows")
        self.engine.standing_findings_root = None
        self.run_id = self.seed()["run_id"]
        self.dispatched = []
        self.edits = True

    def adjust(self, pipeline):
        """A subclass may change the definition before it is seeded."""

    def seed(self):
        """Create the run; on a run that exists, audit all of its history."""
        with patch.object(self.engine, "get_repo_commit", return_value="a" * 40):
            return self.engine.seed("proper-study", {"proper": DOCUMENT})

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def fail_check(self, name, text="refused"):
        self.write("fail/" + name, text)

    def clear_check(self, name):
        (self.root / "fail" / name).unlink()

    @property
    def state(self):
        return self.engine.load_state(self.run_id)

    @property
    def current(self):
        return self.state["current_stage"]

    def packet(self):
        return (self.root / self.state["packet_hashes"][-1]["path"]).read_text()

    def header(self, name):
        for line in self.packet().splitlines():
            if line.startswith(name + ": "):
                return json.loads(line[len(name) + 2:])
        return None

    def result(self, *findings, **more):
        state = self.state
        stage = state["current_stage"]
        body = {"stage": stage, "disposition": "PASS", "summary": "fixture",
                "iteration": state["packet_hashes"][-1]["iteration"]}
        if self.stages[stage]["type"] == "evaluator":
            body["findings"] = list(findings)
            if any(f["severity"] == "blocking" for f in findings):
                body["disposition"] = "CHANGES_REQUIRED"
        forwarded = state.get("findings_forwarded_ids", {}).get(stage, [])
        if forwarded:
            body["finding_dispositions"] = [
                {"id": name, "outcome": "repaired"} for name in forwarded]
        return {**body, **more}

    def advance(self, *findings, options=None, **more):
        """Answer the current stage; an author writes its file as it does."""
        stage = self.current
        options = options or {}
        if self.stages[stage]["type"] == "gate":
            return self.engine.advance(self.run_id, run_gate=True, **options)
        body = self.result(*findings, **more)
        if self.edits and stage in WRITES:
            self.write(f"{LEAF}/{WRITES[stage]}", f"by {stage} {body['iteration']}")
        path = self.root / "result.json"
        path.write_text(json.dumps(body))
        response = self.engine.advance(self.run_id, result_path=str(path), **options)
        self.dispatched.append(stage)
        return response

    def to(self, target):
        for _ in range(100):
            if self.current == target:
                self.assertTrue(target in ("ACCEPTED", "BLOCKED")
                                or self.engine.replay(self.run_id)["deterministic"])
                return
            self.assertNotIn(self.current, ("ACCEPTED", "BLOCKED"))
            self.advance()
        self.fail("fixture did not reach " + target)

    def after(self, target):
        """The AI stages dispatched from here until `target`."""
        self.dispatched = []
        self.to(target)
        return self.dispatched


class EndToEndTests(Run):
    def test_a_clean_run_is_nine_dispatches(self):
        self.assertEqual(self.after("ACCEPTED"), CLEAN)
        self.assertFalse([t for t in self.state["transitions"] if "via" in t])
        self.seed()

    def test_a_stale_research_seal_at_a_final_gate_repeats_each_review_once(self):
        for gate in ("source-gates", "publication-gates"):
            with self.subTest(gate=gate):
                self.setUp()
                self.to(gate)
                self.write(REGISTRY, "another guide's row changed")
                self.dispatched = []
                self.advance()
                self.assertEqual(self.current, "research-preflight")
                self.to("research-review")
                self.assertEqual(self.header("REVIEW_SCOPE"), [REGISTRY])
                self.assertEqual(self.header("PRIOR_FINDINGS"), [])
                self.assertEqual(self.state["review_returns"], {"research-review": "source-gates"})
                self.assertEqual(self.engine.status(self.run_id)["review_returns"],
                                 {"research-review": "source-gates"})
                self.assertTrue(self.engine.replay(self.run_id)["deterministic"])
                self.advance()
                self.assertEqual(self.current, "source-gates")
                # What the later reviews rested on was accepted anew.
                self.to("study-review")
                self.assertEqual(self.header("REVIEW_SCOPE"), [REGISTRY])
                self.to("ACCEPTED")
                self.assertEqual(self.dispatched, REVIEWS)
                self.assertEqual([t.get("reason") for t in self.state["transitions"]
                                  if t.get("reason")],
                                 ["stale-review", "returned-to-gate"] * 4)
                self.seed()

    def test_no_run_is_accepted_with_companions_judged_against_an_older_study(self):
        for gate in ("source-gates", "publication-gates"):
            with self.subTest(gate=gate):
                self.setUp()
                self.to(gate)
                self.write(LEAF + "/main.tex", "the study says something else")
                self.assertEqual(self.after("ACCEPTED"), REVIEWS[1:])
                self.seed()

    def test_a_study_fix_after_homily_review_leaves_the_companion_authors_alone(self):
        self.to("homily-review")
        self.advance(finding("HR-1", "study"))
        self.assertEqual(self.current, "author-study")
        self.assertEqual(self.after("ACCEPTED"), [
            "author-study", "study-review", "synthesis-review", "homily-review"])
        skipped = [step for t in self.state["transitions"] for step in t.get("via", [])]
        self.assertEqual(skipped, [
            {"stage": "derive-synthesis", "action": "skipped"},
            {"stage": "derive-homily", "action": "skipped"}])
        self.seed()

    def test_the_reviewer_of_unchanged_work_is_told_what_moved_upstream(self):
        self.to("homily-review")
        self.advance(finding("HR-1", "study"))
        self.to("synthesis-review")
        self.assertEqual(self.header("REVIEW_SCOPE"), ["main.tex"])


class SealTests(Run):
    def test_packet_record_and_result_name_the_stored_seal(self):
        self.to("research-review")
        record = self.state["packet_hashes"][-1]["review_inputs"]
        path = f"build/tpt-runs/{self.run_id}/seals/research-review-0000.json"
        self.assertEqual((record["files"], record["path"]), (2, path))
        self.assertEqual(self.header("REVIEW_INPUTS"), record)
        stored = (self.root / path).read_bytes()
        self.assertEqual(_workflow.hashlib.sha256(stored).hexdigest(), record["sha256"])
        self.assertEqual(set(json.loads(stored)["files"]), set(READS["research"]))
        self.advance()
        body = json.loads((self.root / self.state["result_hashes"][-1]["path"]).read_text())
        self.assertEqual(body["review_inputs"], record)

    def test_replay_reads_the_stored_seal_and_refuses_an_altered_one(self):
        self.to("research-review")
        before = self.engine.replay(self.run_id)
        self.write(REGISTRY, "changed")
        with patch.object(self.engine, "_review_inputs", side_effect=AssertionError):
            self.assertEqual(self.engine.replay(self.run_id), before)
        self.write(self.state["packet_hashes"][-1]["review_inputs"]["path"], "{}")
        with self.assertRaisesRegex(WorkflowError, "no longer matches"):
            self.engine.replay(self.run_id)
        with self.assertRaisesRegex(WorkflowError, "no longer matches"):
            self.seed()

    def test_a_worker_cannot_write_the_engines_evidence(self):
        self.to("research-review")
        with self.assertRaisesRegex(WorkflowError, "reserved"):
            self.advance(review_inputs={"sha256": "forged"})
        with self.assertRaisesRegex(WorkflowError, "reserved"):
            self.advance(finding("A", "research", stale_review="research-review"))
        self.assertEqual(self.current, "research-review")

    def test_a_seal_field_keyed_by_path_is_named_like_a_file(self):
        self.assertEqual(
            _workflow._seal_files({"files": {"a/b": "1"}, "rows": {"a/b": {"x": "2"}, "c/d": "3"},
                                   "lanes": {"mercy": "4"}, "schema": 1}),
            {"a/b": '1\n{"x":"2"}\n', "c/d": "3\n"})


    def test_the_research_seal_has_the_gate_budget_and_a_timeout_is_refused(self):
        state = self.state
        workflow = self.engine.load_bound_workflow(state)
        for name, budget in (("research-review", _workflow.GATE_TIMEOUT_SECONDS),
                             ("study-review", 600)):
            stage = self.stages[name]
            command = stage["review_input_command"]
            with self.subTest(stage=name), patch.object(
                    _workflow, "_run_gate_command",
                    side_effect=subprocess.TimeoutExpired(command, budget)) as run:
                with self.assertRaisesRegex(WorkflowError, "cannot seal review inputs"):
                    self.engine._review_inputs(workflow, stage, state)
                run.assert_called_once_with(command, self.root, timeout=budget)


class ScopeTests(Run):
    def test_an_edit_made_while_the_reviewer_read_is_in_the_next_scope(self):
        self.edits = False
        self.to("study-review")
        self.assertIsNone(self.header("REVIEW_SCOPE"))
        self.write(LEAF + "/main.tex", "edited during the review")
        self.advance(finding("SR-1", "study"))
        self.to("study-review")
        self.assertEqual(self.header("REVIEW_SCOPE"), ["main.tex"])

    def test_a_changed_library_file_is_in_scope_and_an_unmoved_one_needs_a_reason(self):
        self.edits = False
        self.to("research-review")
        self.advance(finding("RR-1", "research"))
        self.write(REGISTRY, "changed")
        self.to("research-review")
        self.assertEqual(self.header("REVIEW_SCOPE"), [REGISTRY])
        with self.assertRaisesRegex(WorkflowError, "without saying why now"):
            self.advance(finding("RR-2", "research", location="research/scope.md"))
        self.advance(finding("RR-3", "research", location=REGISTRY + " row 4"))
        self.assertEqual(self.current, "research")

    def test_a_seal_that_moved_in_no_file_names_the_part_that_did(self):
        self.edits = False
        self.to("study-review")
        self.advance(finding("SR-1", "study"))
        (self.root / "seal.py").write_text(SEAL.replace('"schema": 1', '"schema": 2'))
        self.to("study-review")
        self.assertEqual(self.header("REVIEW_SCOPE"), ["schema"])


class EarlierFindingsTests(Run):
    def test_a_reviewer_sees_what_its_stage_said_and_what_became_of_it(self):
        self.to("study-review")
        self.assertEqual(self.header("EARLIER_FINDINGS"), [])
        blocking = [finding("SR-1", "study"), finding("SR-2", "study"), finding("SR-3", "research")]
        advisory = finding("SR-4", severity="advisory")
        accepted = finding("SR-5", severity="accepted")
        self.advance(*blocking, advisory, accepted)
        self.to("author-study")
        self.assertIsNone(self.header("EARLIER_FINDINGS"))
        self.assertEqual({f["id"] for f in self.header("CARRIED_FINDINGS")}, {"SR-1", "SR-2"})
        self.to("study-review")
        self.assertEqual(self.header("EARLIER_FINDINGS"), [
            {**blocking[0], "outcome": "not-reported"},
            {**blocking[1], "outcome": "not-reported"},
            {**blocking[2], "outcome": "repaired"}, advisory, accepted])
        self.assertEqual(self.header("ADVISORY_FINDINGS"), [])
        # Its last word replaces the blocking and advisory ones; an acceptance
        # binds for the run.
        self.advance(finding("SR-6", "study"))
        self.assertEqual(self.current, "author-study")
        self.advance(finding_dispositions=[
            {"id": "SR-6", "outcome": "not-repaired", "note": "no source"}])
        self.to("study-review")
        self.assertEqual(self.header("EARLIER_FINDINGS"), [
            {**finding("SR-6", "study"), "outcome": "not-repaired", "note": "no source"},
            accepted])
        with self.assertRaisesRegex(WorkflowError, "already accepted: SR-5"):
            self.advance(finding("SR-5", "study"))
        self.seed()

    def test_an_advisory_outlives_another_reviews_pass_and_replays(self):
        self.to("study-review")
        self.advance(finding("SR-1", "research"), finding("SR-2", severity="advisory"))
        self.to("research-review")
        self.advance()
        # author-study has nothing blocking to do, so it is not dispatched; the
        # reviewer still holds the advisory.
        self.to("study-review")
        self.assertIn("SR-2", {f["id"] for f in self.header("EARLIER_FINDINGS")})
        self.advance(finding("SR-1", "study"), finding("SR-4", severity="advisory"))
        self.assertEqual([f["id"] for f in self.header("ADVISORY_FINDINGS")], ["SR-4"])


class SkipAndReuseTests(Run):
    def test_a_carried_finding_keeps_its_author_from_being_skipped(self):
        self.to("homily-review")
        self.advance(finding("HR-1", "study"), finding("HR-2", "homily"))
        self.assertEqual(self.after("homily-review"), [
            "author-study", "study-review", "synthesis-review", "derive-homily"])

    def test_registration_is_skipped_unless_a_finding_names_it(self):
        self.to("research-review")
        self.advance(finding("RR-1", "research", location="research/scope.md"))
        self.assertEqual(self.after("research-review"), ["research"])
        self.advance(finding("RR-2", "research", location="research/scope.md"), finding("RR-3", "registration", location="research/scope.md"))
        self.assertEqual(self.after("research-review"), ["research", "source-registration"])
        self.advance(finding("RR-4", "registration", location="research/scope.md"))
        self.assertEqual(self.after("research-review"), ["source-registration"])

    def test_a_review_of_unchanged_inputs_keeps_its_pass(self):
        self.to("homily-review")
        self.advance(finding("HR-1", "research"))
        self.edits = False
        self.assertEqual(self.after("homily-review"), ["research"])
        reused = [step["stage"] for t in self.state["transitions"]
                  for step in t.get("via", []) if step["action"] == "reused"]
        self.assertEqual(reused, ["research-review", "study-review", "synthesis-review"])
        self.seed()

    def test_a_review_runs_again_when_what_it_rested_on_was_accepted_anew(self):
        self.to("homily-review")
        self.advance(finding("HR-1", "research"))
        self.assertEqual(self.after("homily-review"), [
            "research", "research-review", "study-review", "synthesis-review"])

    def test_the_last_verdict_must_be_the_pass(self):
        self.edits = False
        self.to("study-review")
        self.advance(finding("SR-1", "study"))
        self.assertEqual(self.after("study-review"), ["author-study"])

    def test_the_audit_rederives_every_skip_and_reuse(self):
        self.to("homily-review")
        self.advance(finding("HR-1", "research"))
        self.edits = False
        self.to("ACCEPTED")
        self.seed()
        sound = self.state
        index = next(i for i, t in enumerate(sound["transitions"]) if "via" in t)

        def tampered(change):
            state = copy.deepcopy(sound)
            change(state)
            self.engine.save_state(self.run_id, state)
            with self.assertRaises(WorkflowError):
                self.seed()

        tampered(lambda s: s["transitions"][index].pop("via"))
        tampered(lambda s: s["transitions"][index]["via"].pop())
        tampered(lambda s: s["transitions"][index]["via"][0].update(action="reused"))
        tampered(lambda s: s["transitions"][0].update(reason="stale-review"))
        tampered(lambda s: s.update(review_returns={"study-review": "source-gates"}))
        tampered(lambda s: s.update(stage_moved={"study-review": {"study-review": 1}}))
        self.engine.save_state(self.run_id, sound)
        self.seed()


class StaleReviewTests(Run):
    def test_changes_required_on_a_stale_review_takes_the_repair_route(self):
        self.to("source-gates")
        self.write(REGISTRY, "changed")
        self.advance()
        self.to("research-review")
        self.advance(finding("RR-1", "research", location=REGISTRY))
        self.assertEqual(self.current, "research")
        self.assertEqual(self.state["review_returns"], {})
        self.assertEqual(self.after("source-gates"), [
            "research", "research-review", "study-review", "synthesis-review",
            "homily-review"])
        self.seed()

    def test_several_stale_reviews_are_taken_one_at_a_time(self):
        self.to("publication-gates")
        self.write(LEAF + "/synthesis.tex", "changed")
        self.write(LEAF + "/homily.tex", "changed")
        self.assertEqual(self.after("ACCEPTED"), ["synthesis-review", "homily-review"])
        self.assertEqual(self.state["stage_failures"].get("publication-gates"), 0)

    def test_a_review_repeated_from_the_last_gate_goes_back_through_the_first(self):
        self.to("publication-gates")
        self.write(LEAF + "/homily.tex", "changed")
        self.fail_check("source-projection-strict", "broken by the change")
        self.advance()
        self.to("homily-review")
        self.advance()
        self.assertEqual(self.current, "source-gates")
        self.advance()
        self.assertEqual(self.current, "library-repair")
        self.clear_check("source-projection-strict")
        self.to("ACCEPTED")
        self.assertEqual(self.state["stage_iterations"]["publish"], 2)
        self.seed()

    def test_the_acceptance_audit_refuses_a_superseded_upstream_review(self):
        self.to("publication-gates")
        self.write(LEAF + "/main.tex", "changed")
        workflow = self.engine.load_bound_workflow(self.state)
        self.advance()
        self.to("study-review")
        self.advance()
        self.assertEqual([f["id"] for f in self.engine._stale_reviews(workflow, self.state)],
                         ["STALE-SYNTHESIS-REVIEW", "STALE-HOMILY-REVIEW"])

    def test_a_pass_on_inputs_that_moved_is_dispatched_again(self):
        self.to("study-review")
        self.write(LEAF + "/main.tex", "moved")
        self.advance(finding("SR-1", severity="advisory"))
        self.assertEqual(self.current, "study-preflight")
        self.assertEqual(self.state["result_hashes"][-1]["disposition"], "CHANGES_REQUIRED")
        self.assertEqual(self.state["transitions"][-1]["reason"], "inputs-moved")
        self.to("study-review")
        self.assertEqual(self.header("REVIEW_SCOPE"), ["main.tex"])
        self.assertEqual([f["id"] for f in self.header("EARLIER_FINDINGS")], ["SR-1"])
        self.assertTrue(self.engine.replay(self.run_id)["deterministic"])
        self.assertEqual(self.state["stage_failures"].get("study-review", 0), 0)
        self.advance()
        self.assertEqual(self.current, "derive-synthesis")
        self.seed()

    def test_findings_on_inputs_that_moved_still_go_to_repair(self):
        self.to("study-review")
        self.write(LEAF + "/main.tex", "moved")
        self.advance(finding("SR-1", "study"))
        self.assertEqual(self.current, "author-study")

    def test_a_gate_still_waits_for_a_review_dispatched_twice(self):
        self.to("publication-gates")
        self.write(REGISTRY, "changed")
        self.advance()
        self.to("research-review")
        self.write(REGISTRY, "changed again")
        self.assertEqual(self.after("publication-gates"), ["research-review"] + REVIEWS)

    def test_inputs_that_never_rest_block_the_run_and_say_so(self):
        self.to("study-review")
        for count in range(4):
            self.write(LEAF + "/main.tex", f"moved {count}")
            response = self.advance(options={"through_gates": True})
        self.assertEqual(response["disposition"], "BLOCKED")
        self.assertIn("inputs of study-review moved 4 times", response["message"])
        self.seed()

    def test_a_refused_preflight_on_the_way_back_takes_the_ordinary_path(self):
        self.to("source-gates")
        self.write(LEAF + "/main.tex", "changed")
        self.fail_check("web-conversion")
        self.advance()
        self.assertEqual(self.current, "study-preflight")
        self.advance()
        self.assertEqual(self.current, "author-study")
        self.assertEqual(self.state["review_returns"], {})
        self.clear_check("web-conversion")
        self.assertEqual(self.after("source-gates"), [
            "author-study", "study-review", "synthesis-review", "homily-review"])
        self.seed()

    def test_inputs_restored_on_the_way_back_need_no_review(self):
        self.to("source-gates")
        before = (self.root / LEAF / "main.tex").read_text()
        self.write(LEAF + "/main.tex", "changed")
        self.advance()
        self.write(LEAF + "/main.tex", before)
        self.assertEqual(self.after("ACCEPTED"), [])
        self.seed()

    def test_inputs_that_cannot_be_sealed_go_to_their_owner(self):
        self.to("source-gates")
        (self.root / LEAF / "main.tex").unlink()
        self.advance()
        self.assertEqual(self.current, "author-study")
        self.assertIn("cannot seal", self.header("PRIOR_FINDINGS")[0]["problem"])

    def test_acceptance_still_rests_on_current_inputs(self):
        self.to("publication-gates")
        self.write(REGISTRY, "changed")
        stubbed = {"stage": "publication-gates", "iteration": 0,
                   "disposition": "PASS", "findings": []}
        with patch.object(self.engine, "_run_gate", return_value=stubbed), \
                self.assertRaisesRegex(WorkflowError, "STALE-RESEARCH-REVIEW"):
            self.advance()
        self.assertEqual(self.current, "publication-gates")


class FindingRouteTests(Run):
    def drive_rounds(self, raised):
        self.to("study-review")
        for count in range(6):
            response = self.advance(*raised(count))
            if response["disposition"]:
                return count + 1, response["message"]
            self.to("study-review")
        self.fail("the run never blocked")

    def test_an_id_raised_again_is_a_repeat_whatever_was_reported(self):
        rounds, message = self.drive_rounds(lambda n: [finding("SR-1", "study")])
        self.assertEqual(rounds, 4)
        self.assertIn("raised these again: SR-1", message)
        self.assertNotIn("no earlier round had raised", message)
        self.assertEqual(self.state["stage_novel"]["study-review"], 0)

    def test_a_repeat_beside_new_findings_for_another_owner_is_still_a_repeat(self):
        rounds, message = self.drive_rounds(
            lambda n: [finding("SR-1", "study"), finding(f"NEW-{n}", "research")])
        self.assertEqual(rounds, 4)
        self.assertIn("raised these again: SR-1", message)

    def test_rounds_of_only_new_findings_are_reported_as_such(self):
        rounds, message = self.drive_rounds(lambda n: [finding(f"NEW-{n}", "study")])
        self.assertEqual(rounds, 5)
        self.assertIn("no earlier round had raised", message)

    def test_gate_findings_for_two_owners_both_arrive(self):
        self.to("research-preflight")
        self.fail_check("source-pack", "no pack")
        self.fail_check("source-dispositions", "no row")
        self.advance()
        self.assertEqual(self.current, "source-registration")
        self.assertEqual([f["check"] for f in self.header("PRIOR_FINDINGS")],
                         ["source-dispositions"])
        self.clear_check("source-dispositions")
        self.advance()
        self.advance()
        self.assertEqual(self.current, "research")
        self.assertEqual([f["check"] for f in self.header("PRIOR_FINDINGS")], ["source-pack"])

    def test_a_missing_research_record_goes_to_research_alone(self):
        self.to("research-preflight")
        self.fail_check("research-records", "missing research/context.md")
        self.advance()
        self.assertEqual(self.current, "research")
        self.clear_check("research-records")
        self.assertEqual(self.after("research-review"), ["research"])

    def test_a_bad_binding_goes_to_registration_and_not_on_to_research(self):
        self.to("research-preflight")
        # The research phase reads the bindings too.
        for name in ("source-bindings", "research-records"):
            self.fail_check(name, "an unregistered id")
        self.advance()
        self.assertEqual(self.current, "source-registration")
        for name in ("source-bindings", "research-records"):
            self.clear_check(name)
        self.assertEqual(self.after("research-review"), ["source-registration"])

    def test_a_companions_source_fault_reaches_its_own_author(self):
        for check, author, review in (
                ("synthesis-output-contract", "derive-synthesis", "synthesis-review"),
                ("homily-output-contract", "derive-homily", "homily-review")):
            with self.subTest(check=check):
                self.setUp()
                self.to("source-gates")
                self.fail_check(check)
                self.advance()
                self.assertEqual(self.current, author)
                self.clear_check(check)
                self.assertEqual(self.after("ACCEPTED")[:2], [author, review])

    def test_a_companions_fault_that_fails_every_contract_check_is_still_repaired(self):
        self.to("source-gates")
        names = ("source-output-contract", "synthesis-output-contract", "homily-output-contract")
        for name in names:
            self.fail_check(name)
        self.advance()
        self.assertEqual(self.current, "author-study")
        self.to("derive-homily")
        for name in names:
            self.clear_check(name)
        self.to("ACCEPTED")

    def test_a_gate_finding_waits_for_the_owner_the_route_passed_over(self):
        self.to("source-gates")
        self.fail_check("source-output-contract")
        self.fail_check("source-projection-strict")
        self.advance()
        self.assertEqual(self.current, "author-study")
        workflow = self.engine.load_bound_workflow(self.state)
        waiting = self.engine._carried_findings(
            self.run_id, workflow, self.state, self.stages["library-repair"], [])
        self.assertEqual([f["check"] for f in waiting], ["source-projection-strict"])

    def test_a_long_gate_report_reaches_the_worker(self):
        self.to("study-preflight")
        self.fail_check("content", "x" * 5000)
        self.advance()
        problem = self.header("PRIOR_FINDINGS")[0]["problem"]
        self.assertEqual(problem.count("x"), 3000 + "command exited".count("x"))


class UntargetedCheckTests(Run):
    """A routed gate's check that names no owner belongs to `fail_transition`."""

    def adjust(self, pipeline):
        gate = next(s for s in pipeline["stages"] if s["id"] == "publication-gates")
        gate["checks"][0]["repair_target"] = "study"
        del gate["checks"][1]["repair_target"]

    def test_it_is_carried_when_a_named_owner_wins_the_route(self):
        self.to("publication-gates")
        self.fail_check("three-document-publication")
        self.fail_check("document-catalogue")
        self.advance()
        self.assertEqual(self.current, "author-study")
        self.clear_check("three-document-publication")
        self.clear_check("document-catalogue")
        self.fail_check("publish")
        self.to("install-publication")
        self.assertEqual([f["check"] for f in self.header("PRIOR_FINDINGS")], ["publish"])
        self.assertEqual([f["check"] for f in self.header("CARRIED_FINDINGS")], ["document-catalogue"])


class PublishTests(Run):
    def test_a_failed_publish_goes_to_a_worker_and_the_run_can_still_be_accepted(self):
        self.to("publish")
        self.fail_check("publish", "no catalog row")
        self.advance()
        self.assertEqual(self.current, "install-publication")
        self.assertIn("no catalog row", self.header("PRIOR_FINDINGS")[0]["problem"])
        self.assertEqual(self.after("ACCEPTED"), ["install-publication"])
        self.seed()

    def test_a_publication_refusal_goes_to_the_same_worker(self):
        self.to("publication-gates")
        self.fail_check("document-catalogue")
        self.advance()
        self.assertEqual(self.current, "install-publication")
        self.clear_check("document-catalogue")
        self.assertEqual(self.after("ACCEPTED"), ["install-publication"])

    def test_a_library_failure_is_repaired_and_checked_again(self):
        self.to("source-gates")
        self.fail_check("source-projection-strict")
        self.advance()
        self.assertEqual(self.current, "library-repair")
        self.clear_check("source-projection-strict")
        self.advance()
        self.assertEqual(self.current, "source-gates")
        self.assertEqual(self.after("ACCEPTED"), [])


class JudgingPublishTests(PublishTests):
    """The same definition, with `publish` required like any other gate."""

    def adjust(self, pipeline):
        gate = next(s for s in pipeline["stages"] if s["id"] == "publish")
        del gate["required_for_acceptance"]

    def test_a_failed_publish_goes_to_a_worker_and_the_run_can_still_be_accepted(self):
        self.to("publish")
        self.fail_check("publish")
        self.to("publication-gates")
        with self.assertRaisesRegex(WorkflowError, "publish last recorded FAIL"):
            self.advance()


class ThroughGatesTests(Run):
    def test_it_stops_at_the_next_ai_stage(self):
        response = self.advance(options={"through_gates": True})
        self.assertEqual(response["stage"], "research")
        self.assertEqual(response["gates_run"], [])
        self.advance()
        response = self.advance(options={"through_gates": True})
        self.assertEqual((response["stage"], self.current), ("research-review",) * 2)
        self.assertEqual([(t["from"], t["disposition"]) for t in response["gates_run"]],
                         [("research-preflight", "PASS")])
        self.seed()

    def test_it_follows_a_failing_gate_to_its_repair_and_a_passing_run_to_the_end(self):
        self.to("author-study")
        self.fail_check("content")
        response = self.advance(options={"through_gates": True})
        self.assertEqual(response["stage"], "author-study")
        self.clear_check("content")
        self.to("homily-review")
        response = self.advance(options={"through_gates": True})
        self.assertEqual(response["disposition"], "ACCEPTED")
        self.assertEqual([t["from"] for t in response["gates_run"]],
                         ["source-gates", "publish", "publication-gates"])

    def test_a_check_that_prints_other_than_utf8_is_a_failed_check(self):
        self.to("author-study")
        (self.root / "fail/content").write_bytes(b"\xff\xfe not text")
        response = self.advance(options={"through_gates": True})
        self.assertEqual(response["stage"], "author-study")
        self.assertIn("not text", self.header("PRIOR_FINDINGS")[0]["problem"])

    def test_a_gate_that_cannot_run_says_the_result_was_recorded(self):
        self.to("author-study")
        with patch.object(self.engine, "_run_gate", side_effect=WorkflowError("no shell")), \
                self.assertRaisesRegex(WorkflowError, "recorded up to gate study-preflight"):
            self.advance(options={"through_gates": True})
        self.assertEqual(self.current, "study-preflight")


class UsageTests(Run):
    USAGE = {"model": "m-1", "input_tokens": 100, "output_tokens": 20,
             "cached_tokens": 60, "seconds": 1.5}

    def test_usage_is_an_event_and_touches_nothing_else(self):
        self.to("research")
        twin = copy.deepcopy(self.state)
        self.advance(options={"usage": self.USAGE})
        with_usage = self.state
        self.engine.save_state(self.run_id, twin)
        self.advance()
        self.assertEqual(self.state, with_usage)
        event = next(e for e in self.engine._events(self.run_id)
                     if e["event"] == "result" and "usage" in e)
        self.assertEqual(event["usage"], self.USAGE)
        self.assertGreaterEqual(event["elapsed_seconds"], 0)
        self.assertGreaterEqual(event["engine_seconds"], 0)

    def test_a_malformed_report_is_refused_before_anything_moves(self):
        self.to("research")
        for usage in ([], {"tokens": 1}, {"model": ""}, {"model": 4},
                      {"input_tokens": -1}, {"input_tokens": 1.5}, {"output_tokens": True},
                      {"seconds": float("nan")}, {"seconds": float("inf")}, {"seconds": "9"}):
            with self.subTest(usage=usage), self.assertRaisesRegex(WorkflowError, "usage"):
                self.advance(options={"usage": usage})
        self.assertEqual(self.current, "research")
        self.advance(options={"usage": {}})
        self.to("research-preflight")
        with self.assertRaisesRegex(WorkflowError, "no model"):
            self.advance(options={"usage": self.USAGE})

    def test_the_table_adds_up_by_stage(self):
        self.to("study-review")
        self.advance(finding("SR-1", "study"), options={"usage": self.USAGE})
        self.advance(options={"usage": {"model": "m-2", "input_tokens": 7}})
        self.to("study-review")
        self.advance(options={"usage": self.USAGE})
        report = self.engine.usage(self.run_id)
        rows = {row["stage"]: row for row in report["stages"]}
        self.assertEqual((rows["study-review"]["runs"], rows["study-review"]["input_tokens"],
                          rows["study-review"]["models"]), (2, 200, ["m-1"]))
        self.assertEqual(rows["author-study"]["input_tokens"], 7)
        self.assertNotIn("input_tokens", rows["research"])
        self.assertFalse(rows["scope-gate"]["ai"])
        self.assertEqual(report["totals"]["input_tokens"], 207)
        # derive-synthesis is dispatched and not answered.
        self.assertEqual(report["totals"]["ai_dispatches"], 8)

    def test_a_damaged_event_log_costs_the_figures_and_not_the_run(self):
        self.to("research")
        path = self.root / f"build/tpt-runs/{self.run_id}/events.jsonl"
        path.write_text('{"event": "packet"\n[]\n')
        self.advance()
        self.assertEqual(self.current, "source-registration")
        self.engine.usage(self.run_id)


class LookaheadTests(Run):
    def early(self):
        self.to("derive-synthesis")
        return self.state["packet_hashes"][-1]["lookahead"]

    def test_an_identical_packet_on_arrival_asks_for_the_early_result(self):
        self.to("study-review")
        response = self.advance()
        ahead = response["lookahead"]
        self.assertEqual(ahead["stage"], "derive-homily")
        self.assertIn("you may start derive-homily now", response["instructions"])
        self.assertIn("Let both finish before step 4", response["instructions"])
        early = (self.root / ahead["path"]).read_bytes()
        self.to("synthesis-review")
        response = self.advance()
        self.assertEqual(response["early_result"], "submit")
        self.assertIn("do not start another subagent", response["instructions"])
        self.assertEqual(response["packet_hash"], ahead["hash"])
        self.assertEqual(self.packet().encode(), early)
        self.assertEqual(set(self.header("ACCEPTED_REVIEWS")), {"research-review", "study-review"})
        self.seed()

    def test_a_study_judged_anew_in_between_discards_the_early_result(self):
        self.early()
        self.to("synthesis-review")
        self.advance(finding("YR-1", "study"))
        self.to("synthesis-review")
        response = self.advance()
        self.assertEqual(response["stage"], "derive-homily")
        self.assertEqual(response["early_result"], "discard")
        self.assertIn("Discard any early result", response["instructions"])
        self.seed()

    def test_a_synthesis_repair_keeps_the_early_packet(self):
        first = self.early()
        self.to("synthesis-review")
        self.advance(finding("YR-1", "synthesis"))
        again = self.early()
        self.assertEqual(again["hash"], first["hash"])
        self.assertNotEqual(again["path"], first["path"])

    def test_a_second_early_packet_leaves_the_first_as_it_was(self):
        first = self.early()
        self.to("synthesis-review")
        self.advance(finding("YR-1", "study"), finding("YR-2", "synthesis"))
        self.assertNotEqual(self.early()["hash"], first["hash"])
        self.seed()
        self.write(first["path"], "altered")
        with self.assertRaisesRegex(WorkflowError, "look-ahead"):
            self.seed()

    def test_there_is_none_once_the_stage_has_run(self):
        self.to("homily-review")
        self.advance(finding("HR-1", "study"))
        self.to("synthesis-review")
        self.advance(finding("YR-1", "synthesis"))
        self.assertEqual(self.current, "derive-synthesis")
        self.assertNotIn("lookahead", self.state["packet_hashes"][-1])
        self.seed()

    def test_the_audit_checks_what_was_recorded(self):
        self.early()
        self.to("derive-homily")
        sound = self.state
        for change in (
            lambda s: s["packet_hashes"][-1].update(early_result="discard"),
            lambda s: s["packet_hashes"][-1].pop("early_result"),
            lambda s: next(p for p in s["packet_hashes"] if "lookahead" in p).pop("lookahead"),
        ):
            state = copy.deepcopy(sound)
            change(state)
            self.engine.save_state(self.run_id, state)
            with self.assertRaisesRegex(WorkflowError, "look-ahead"):
                self.seed()


class HeaderTests(Run):
    HEADERS = ("ARGS WORKFLOW WORKFLOW_DIGEST RUN_ID COMMIT STAGE ITERATION DOCUMENT_ROOT "
               "PRIOR_FINDINGS CARRIED_FINDINGS ADVISORY_FINDINGS EARLIER_FINDINGS "
               "REVIEW_INPUTS REPAIR_TARGETS").split()

    def lines(self):
        head, _, body = self.packet().partition("\n\n")
        return {line.partition(": ")[0] for line in head.splitlines()}, body

    def test_every_header_a_prompt_names_is_in_its_packet(self):
        checked = set()
        self.fail_check("source-projection-strict")
        self.fail_check("publish")
        while self.current != "ACCEPTED":
            stage = self.stages[self.current]
            if stage["type"] != "gate":
                present, body = self.lines()
                for name in self.HEADERS:
                    if re.search(rf"\b{name}\b", body):
                        self.assertIn(name, present, stage["id"])
                self.assertNotIn("REVIEW_SCOPE", present)
                checked.add(stage["id"])
                if stage["id"] == "library-repair":
                    self.clear_check("source-projection-strict")
            self.advance()
        self.assertEqual(checked, {sid for sid, stage in self.stages.items()
                                   if stage["type"] != "gate"})

    def test_a_later_round_of_every_review_has_a_scope(self):
        for review in ("research", "study", "synthesis", "homily"):
            self.to(review + "-review")
            self.advance(finding("X-1", review))
            self.to(review + "-review")
            self.assertIn("REVIEW_SCOPE", self.lines()[0])
            self.advance()

    def test_repair_targets_are_what_the_schema_accepts(self):
        for review in ("research", "study", "synthesis", "homily"):
            sid = review + "-review"
            self.to(sid)
            targets = self.header("REPAIR_TARGETS")
            schema = self.engine.load_schema(self.stages[sid]["result_schema"])
            self.assertEqual(targets, schema["finding_enums"]["repair_target"])
            self.assertEqual(targets, [r["repair_target"] for r in self.stages[sid]["repair_routes"]])
            with self.assertRaisesRegex(WorkflowError, "repair_target is 'nobody'"):
                self.advance(finding("X-1", "nobody"))
            self.advance()


class OlderVersionTests(Run):
    def adjust(self, pipeline):
        pipeline["version"] = 26

    def upgrade(self):
        self.pipeline["version"] = 27
        self.path.write_text(json.dumps(self.pipeline))

    def test_a_terminal_run_still_answers_status_replay_and_usage(self):
        self.to("ACCEPTED")
        before = self.engine.status(self.run_id), self.engine.replay(self.run_id)
        self.upgrade()
        self.assertEqual((self.engine.status(self.run_id), self.engine.replay(self.run_id)), before)
        self.assertTrue(before[1]["recorded_file_intact"])
        self.assertEqual(self.engine.usage(self.run_id)["totals"]["ai_dispatches"], 9)

    def test_an_active_run_is_refused_by_version(self):
        self.to("research")
        self.upgrade()
        for act in (self.advance, lambda: self.engine.replay(self.run_id)):
            with self.assertRaisesRegex(WorkflowError, "seeded against proper-study v26"):
                act()


class DefinitionTests(unittest.TestCase):
    def setUp(self):
        self.workflow = json.loads(
            (ROOT / "workflows/pipelines/proper-study.json").read_text())
        self.stages = {stage["id"]: stage for stage in self.workflow["stages"]}

    def refuse(self, pattern):
        with self.assertRaisesRegex(WorkflowError, pattern):
            _workflow._validate_workflow(self.workflow, Path("fixture"))

    def test_the_stage_table(self):
        self.assertEqual(self.workflow["version"], 27)
        self.assertEqual(list(self.stages), [
            "scope-gate", "research", "source-registration", "research-preflight",
            "research-review", "author-study", "study-preflight", "study-review",
            "derive-synthesis", "synthesis-preflight", "synthesis-review",
            "derive-homily", "homily-preflight", "homily-review", "source-gates",
            "library-repair", "publish", "install-publication", "publication-gates"])
        self.assertEqual({sid for sid, stage in self.stages.items()
                          if stage.get("skip_when_unaddressed")},
                         {"source-registration", "author-study", "derive-synthesis",
                          "derive-homily"})
        owners = {target for stage in self.stages.values() for target in stage.get("repairs", [])}
        self.assertEqual(owners, {"research", "registration", "study", "synthesis",
                                  "homily", "library", "publication"})

    def test_fragments_come_in_one_order_and_exist(self):
        for sid, stage in self.stages.items():
            if stage["type"] == "gate":
                continue
            review = stage["type"] == "evaluator"
            shared = ["brief", "result-review" if review else "result-author", "contract"]
            shared += ["review"] if review else []
            names = [Path(name).stem for name in stage["fragments"]]
            self.assertEqual(names, [*shared, sid])
            spanish = _workflow._stage_fragments(stage, {"language": "es-US"})[len(names):]
            self.assertEqual(spanish[0], "proper-study/contract-es.md")
            for name in [*stage["fragments"], *spanish]:
                self.assertTrue((ROOT / "workflows/fragments" / name).is_file(), name)

    def test_each_seal_and_conversion_names_the_run(self):
        for review in ("research", "study", "synthesis", "homily"):
            command = self.stages[review + "-review"]["review_input_command"]
            self.assertIn(f"--review {review} --review-contract proper-study-v7 --mode source", command)
            self.assertEqual("--run-id {run.run_id}" in command, review != "research")

    def test_a_check_judges_only_what_its_owner_can_repair(self):
        def checks(gate):
            return {check["id"]: check for check in self.stages[gate]["checks"]}
        research = checks("research-preflight")
        for name, check in research.items():
            if check["repair_target"] == "registration":
                self.assertNotIn("--phase research --mode", check["command"], name)
        self.assertIn("_proper_study.py source-dispositions ",
                      research["source-dispositions"]["command"])
        source = checks("source-gates")
        for name, edition, owner in (("source-output-contract", "research", "study"),
                                     ("synthesis-output-contract", "synthesis", "synthesis"),
                                     ("homily-output-contract", "homily", "homily")):
            self.assertIn(f"--phase artifacts --edition {edition} ", source[name]["command"])
            self.assertEqual(source[name]["repair_target"], owner)

    def test_the_new_switches_are_refused_where_they_mean_nothing(self):
        self.stages["author-study"]["skip_when_unaddressed"] = "yes"
        self.refuse("must be true or false")
        self.stages["author-study"]["skip_when_unaddressed"] = True
        self.stages["study-review"]["skip_when_unaddressed"] = True
        self.refuse("needs a linear stage")
        del self.stages["study-review"]["skip_when_unaddressed"]
        repairs = self.stages["author-study"].pop("repairs")
        self.refuse("needs a linear stage")
        self.stages["author-study"]["repairs"] = repairs
        self.stages["research"]["required_for_acceptance"] = False
        self.refuse("only a gate")
        del self.stages["research"]["required_for_acceptance"]
        for target in ("author-study", "homily-review", "nowhere"):
            self.stages["derive-synthesis"]["lookahead"] = target
            self.refuse("names a later linear")


class CommandLineTests(unittest.TestCase):
    def test_help_and_refusals(self):
        def tpt(*words):
            return subprocess.run([str(ROOT / "tools/tpt"), "proper-study", *words],
                                  cwd=ROOT, capture_output=True, text=True)
        helped = tpt("--help").stdout
        for word in ("--through-gates", "--usage <json>", "usage <run-id>"):
            self.assertIn(word, helped)
        document = "liturgy/roman-rite/1962/propers/temporal/57-seventeenth-after-pentecost"
        self.assertIn("missing run-id", tpt(document, "usage").stderr)
        self.assertIn("not valid JSON",
                      tpt(document, "advance", "0" * 16, "--usage", "{").stderr)
        self.assertIn("no such run", tpt(document, "usage", "0" * 16).stderr)


if __name__ == "__main__":
    unittest.main()
