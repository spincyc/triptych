#!/usr/bin/env python3
"""Deterministic AI-guidance workflow engine for tpt.

This module implements the core workflow engine that compiles deterministic
guidance packets, validates structured results, and drives stage transitions.
It is imported by tools/tpt and never instantiated directly by an operator.

The invariant:

    Given the same repository commit, workflow version, document type,
    arguments, workflow state, and prior structured results, tpt must emit
    the same next AI guidance packet byte-for-byte.

No AI agent decides what instructions its successor receives. The engine owns
fragment selection, ordering, packet composition, transitions, iteration
bounds, and stop conditions.
"""
from __future__ import annotations

import calendar
import copy
import difflib
import fcntl
import hashlib
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import time
import tomllib
from collections.abc import Callable
from pathlib import Path
from typing import Any

# Stage types
LINEAR = "linear"
EVALUATOR = "evaluator"
BOUNDED_REVISION = "bounded-revision"
GATE = "gate"

# The wall-clock budget of one gate command. It exists to stop a hung check,
# not to measure a working one: on the reference host `make
# check-release-bindings` takes about 790s alone, once one traced chronology
# computation runs per publication, and `document-library structure --check`
# about 320s. The earlier 300s budget failed both while each exited 0.
GATE_TIMEOUT_SECONDS = 1800

# Terminal states
ACCEPTED = "ACCEPTED"
BLOCKED = "BLOCKED"

# Execution modes. A stage declares exactly one, and the declaration is
# workflow data: the host that drives a run never decides whether a stage is
# run by one agent, by a fan-out over lanes, or by tpt itself.
SINGLE = "single"
FANOUT = "fanout"
PROGRAM = "program"
AGENT_MODES = (SINGLE, FANOUT)

# How hard the model dispatched to a stage is told to think, weakest first.
# This is workflow data for the same reason the execution mode is: an effort
# level chosen at the console is an input to the run that nothing records,
# and the same packet answered at two levels is two different runs wearing
# one id. A gate runs no agent and declares none.
EFFORT_LEVELS = ("low", "medium", "high", "xhigh", "max")

# The only parallelism a fan-out stage may request. The workflow owns the lane
# set; the host owns only how many of those lanes run at once.
HOST_MAX = "host-max"

# A repair route names, for one value of a blocking finding's repair target,
# the stage that owns the repair. Declaration order is priority order.
REPAIR_ROUTES = "repair_routes"
REPAIR_TARGET = "repair_target"

# The reciprocal of a repair route, declared on the stage that does the repair:
# the repair targets this stage is an owner of. A route says where a run goes
# next; this says who a finding is *for*, which is not the same question once
# more than one owner exists. A finding whose owner did not win the route is
# held until that owner next runs, rather than discarded because someone else
# was earlier in declaration order.
REPAIRS = "repairs"

# A workflow definition kept for the runs it already started, after its work
# has passed to a successor. It names the date, the successor and the reason;
# `seed` refuses it, and everything a recorded run needs keeps working.
RETIRED = "retired"
RETIRED_KEYS = frozenset({"on", "successor", "reason"})

# The command that prints what a review reads, as one JSON object. An evaluator
# that declares it is *sealed*: its packet names the stored seal, its PASS holds
# only while the seal still matches, and it is told what moved and what it said
# before.
SEALED = "review_input_command"
# A linear stage that is passed over on re-entry when no finding is addressed
# to it. The next reviewer judges its unchanged work against what moved.
SKIP_WHEN_UNADDRESSED = "skip_when_unaddressed"
# False on a program gate that acts rather than judges, and whose failure sends
# the run to a worker instead of back to it: the accepting gate checks what it
# left behind, so its last result need not be PASS.
REQUIRED_FOR_ACCEPTANCE = "required_for_acceptance"
# The linear stage whose first packet a stage's packet comes with, so that the
# host can start both. The early result is used only if the packet is the same
# when the run gets there.
LOOKAHEAD = "lookahead"
# Set only by the engine, on the finding that says a review's inputs moved: the
# review to run again where it stands.
STALE_REVIEW = "stale_review"
# How much of a failing command's output its finding quotes. One command can
# report several checks, and the repairing worker reads nothing else of it.
GATE_PROBLEM_LIMIT = 3000
# What `advance --usage` may state, all optional.
USAGE_COUNTS = ("input_tokens", "output_tokens", "cached_tokens")
USAGE_KEYS = ("model", *USAGE_COUNTS, "seconds")

# The only join a fan-out stage may request. Every declared lane is required,
# lane findings are preserved verbatim under their lane identity in the
# declared lane order, and the disposition is the worst any lane returned.
STRICT_UNION = "strict-union"


# The severity of a finding whose defect lies in an artifact no stage of the
# run may write — repository guidance, the source library, the workflow itself.
# It is not blocking, because the document under production is not at fault and
# no revision of it could help; it is not advisory, because something really is
# wrong and someone really must fix it. It leaves the run as a durable
# escalation record instead of dying inside it as a note nobody reads.
ACCEPTED_SEVERITY = "accepted"
ESCALATION = "escalation"


# The namespace a gate command may name the run itself in. A gate check is a
# shell command over the run's normalized arguments; the run's own identity —
# which workflow, at which version and digest, under which run id and from
# which seed commit — was not nameable there at all, so a check could compare a
# document against its arguments but never against the run producing it.
#
# The dot is what makes the addition safe rather than merely convenient. An
# argument name is a plain identifier, so `{run.run_id}` cannot be written by
# any argument a workflow declares, and a workflow that declares an argument
# called `run_id` still gets `{run_id}` for its own value and `{run.run_id}`
# for the engine's. `_validate_workflow` refuses an argument name in this
# namespace outright, so the two can never mean the same placeholder.
RUN_IDENTITY_PREFIX = "run."

# An argument the workflow derives from the others rather than takes from the
# command line: its spec names a command whose one-line output is the value.
# The value joins the normalized arguments at seed, so it is part of the run id,
# the manifest and every packet's ARGS line exactly as a typed argument is, and
# it is never re-derived afterwards: a run keeps the value it was seeded with.
DERIVED = "derived"
DERIVED_VALUE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")
# Fragments a stage adds only for runs whose arguments match. The stage's own
# `fragments` list is unchanged by their presence, so a run that matches none
# compiles exactly the bytes the stage would compile without them.
FRAGMENTS_WHEN = "fragments_when"

# Dispositions
PASS = "PASS"
CHANGES_REQUIRED = "CHANGES_REQUIRED"
FAIL = "FAIL"

# Worst-first ordering for the strict-union join. Wall-clock completion order
# never enters this: the reduction reads only dispositions, in lane order.
_DISPOSITION_RANK = {PASS: 0, CHANGES_REQUIRED: 1, FAIL: 1, BLOCKED: 2}

# Repair outcomes a reviser reports, per finding it was given.
#
# These exist because convergence is a fact only the reviser holds. An
# evaluator re-reading a document cannot tell a defect that resisted repair
# from a different defect that happens to carry the same finding id, and for
# three iterations of one production it did not: every id the iteration bound
# named as still unrepaired named a different defect in a different file each
# time, and the earlier ones had in fact been repaired.
REPAIRED = "repaired"
NOT_REPAIRED = "not-repaired"

# Where an evaluation's standing blocking findings are kept so that something
# outside the run holds them.
#
# `build/tpt-runs/<run-id>/` is ignored output: `.gitignore` line 1 is
# `/build/`, `make clean` is `rm -rf build`, and `wt tidy` deletes it without
# asking. A `content-evaluation` result therefore reached nothing tracked at
# all, which is why a rescue pipeline that starts after research has no
# carry-forward and why one authoring worker went and read a dead run's result
# directory to find out what was standing against the leaf it was rewriting.
# This is the tracked home those findings did not have.
STANDING_FINDINGS_PATH = "evaluations/blocking-findings-v1.toml"

# What that record's `standing_findings_schema` means.
#
#   1  the blocking findings and observations of the one stage that wrote it
#   2  the run's whole escalation ledger beside them
#   3  the accepted findings and the advisories beside those
#   4  one record, many stages: every entry names the `stage` that raised it,
#      `[[stages]]` says what each stage last said about this leaf, and a
#      write replaces only the recording stage's own entries.
#
# 4 exists because 1 to 3 were rewritten whole from the single result being
# recorded, and the declaration stopped being unique. Both `content-evaluation`
# and `synthesis-evaluation` declare `records_standing_findings`, and a
# synthesis evaluation runs only after the content evaluation has passed, so
# every run that reached `derive-synthesis` -- every run that succeeds --
# deleted the content evaluation's observations, accepted findings and
# advisories from the tree and replaced them with the synthesis evaluation's.
# Advisory CON-EVI-002 of the `55-fifteenth-after-pentecost` finish run, a
# defect in `research/scope.md` correctly left unrepaired because no
# `proper-finish` stage may write that file, stands nowhere in the tree because
# of it. Only escalations survived, and only because they are written from the
# run's whole ledger rather than from one stage's result.
#
# `OPERATOR-HISTORY.md` records the same loss at v25, when every evaluator wrote this
# path and a `web-evaluation` replaced the leaf's content findings with
# findings about generated HTML. Declaring the write per stage answered it
# then; v26 and v28 recreated it by giving a second stage the declaration. Per
# stage merging answers it without depending on how many stages declare it.
STANDING_FINDINGS_SCHEMA = 4

# What an entry is attributed to when the record it came from named no stage.
# Only a hand-edited or truncated file can reach this: every record this engine
# has ever written names its stage. It is kept rather than dropped, and kept
# visibly, because losing a recorded defect is the failure schema 4 is for.
UNRECORDED_STAGE = "(unrecorded)"

# Schema names
SCHEMA_WORKER = "worker-result.json"
SCHEMA_EVALUATOR = "evaluator-result.json"
SCHEMA_GATE = "gate-result.json"

PROTOCOL_VERSION = 1

# Bumping this invalidates every recorded workflow digest, because it changes
# what the digest is computed over rather than what the guidance says. Recipe 2
# added the bytes of every lane fragment: recipe 1 read only `stage.fragments`,
# so a fan-out stage's lane guidance — sixteen files, and the most substantive
# instructions the propers pipeline has — could be rewritten under a live run
# without the digest moving, while ARCHITECTURE.md said it could not.
DIGEST_RECIPE = 2

# Separator for packet assembly. Fixed bytes, never varies.
_PACKET_SEP = "\n--- FRAGMENT: "
_HEADER_SEP = "\n\n"
_FIELD_SEP = "\n"


class WorkflowError(RuntimeError):
    """A workflow engine error worth reporting as one line."""


# ---------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------

class WorkflowEngine:
    """The deterministic workflow engine.

    All methods are pure with respect to their inputs: given the same
    workflow definition, state, and arguments, they produce the same output.
    The only nondeterministic value is the run_id, which is derived from
    inputs and therefore also deterministic for the same inputs.
    """

    # Whether `seed` may start a run of a workflow its definition marks
    # `retired`. Only a harness exercising the engine through a frozen
    # definition sets it, on a subclass of its own; the launcher never does.
    admit_retired_seeds = False

    def __init__(self, repo_root: Path, workflows_dir: Path) -> None:
        self.repo_root = repo_root.resolve()
        self.workflows_dir = workflows_dir.resolve()
        self.pipelines_dir = self.workflows_dir / "pipelines"
        self.fragments_dir = self.workflows_dir / "fragments"
        self.schemas_dir = self.workflows_dir / "schema"
        self.runs_dir = self.repo_root / "build" / "tpt-runs"
        # Where the tracked standing-findings record for a document is read
        # and written. Its own attribute rather than `repo_root` because this
        # is the engine's one write outside `build/`, into the working tree a
        # person is editing: a harness driving runs over published leaves
        # points it somewhere disposable so that exercising the behaviour does
        # not dirty the repository, and setting it to None turns the record
        # off entirely.
        self.standing_findings_root: Path | None = self.repo_root

    # --- Workflow definitions ---

    def list_workflows(self) -> list[dict[str, Any]]:
        """List all available workflow definitions, sorted by id."""
        workflows = []
        if not self.pipelines_dir.is_dir():
            return workflows
        for path in sorted(self.pipelines_dir.glob("*.json")):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                workflows.append({
                    "id": data["id"],
                    "version": data["version"],
                    "description": data.get("description", ""),
                    "retired": data.get(RETIRED),
                })
            except (json.JSONDecodeError, KeyError, OSError):
                continue
        return workflows

    def load_workflow(self, workflow_id: str) -> dict[str, Any]:
        """Load a workflow definition by id."""
        path = self.pipelines_dir / f"{workflow_id}.json"
        if not path.is_file():
            available = ", ".join(
                p.stem for p in sorted(self.pipelines_dir.glob("*.json"))
            )
            raise WorkflowError(
                f"unknown workflow: {workflow_id}\navailable: {available}"
            )
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise WorkflowError(f"{path}: invalid JSON: {error}") from error
        _validate_workflow(data, path)
        retired = data.get(RETIRED)
        if retired and not (
            self.pipelines_dir / f"{retired['successor']}.json"
        ).is_file():
            raise WorkflowError(
                f"{path}: retired in favour of {retired['successor']!r}, "
                f"which is not a workflow here"
            )
        self._validate_repair_route_coverage(data, path)
        self._validate_repair_reporting(data, path)
        return data

    def _validate_repair_reporting(
        self, workflow: dict[str, Any], path: Path
    ) -> None:
        """A stage cannot be required to report what its schema forbids.

        `reports_repairs` on a stage whose result schema defines no
        `finding_disposition_fields` is a deadlock nothing else catches:
        `_record_repair_outcomes` demands the report once findings are
        forwarded there, and `_validate_result` refuses a result carrying it
        because the schema does not define it. The run seeds, advances to that
        stage, and then cannot move in either direction. Caught at load, it is
        a typo in a pipeline; caught at run time it is a wedged production.
        """
        for stage in workflow["stages"]:
            if not stage.get("reports_repairs"):
                continue
            schema = self.load_schema(self.schema_name_for(stage))
            if "finding_disposition_fields" not in schema:
                raise WorkflowError(
                    f"{path}: {stage['id']}: declares 'reports_repairs' but "
                    f"its result schema {self.schema_name_for(stage)} defines "
                    f"no 'finding_disposition_fields', so a result carrying "
                    f"the report is refused and a result without one is "
                    f"refused too; the stage could never advance"
                )

    def _validate_repair_route_coverage(
        self, workflow: dict[str, Any], path: Path
    ) -> None:
        """A routed stage's schema and its routes must name the same owners.

        They are two lists in two files, and nothing else keeps them agreed. A
        target the schema admits but no route names would fall through to
        `fail_transition` in silence — a defect quietly routed to the wrong
        owner is exactly what naming the owner exists to prevent — and a route
        for a target the schema rejects can never fire.
        """
        for stage in workflow["stages"]:
            routes = stage.get(REPAIR_ROUTES)
            check_targets = [check[REPAIR_TARGET] for check in stage.get("checks", [])
                             if REPAIR_TARGET in check]
            if not routes:
                if check_targets:
                    raise WorkflowError(f"{path}: {stage['id']}: check repair_target requires repair_routes")
                continue
            schema_name = self.schema_name_for(stage)
            enums = self.load_schema(schema_name).get("finding_enums", {})
            admitted = enums.get(REPAIR_TARGET)
            if admitted is None:
                raise WorkflowError(
                    f"{path}: {stage['id']} declares {REPAIR_ROUTES}, so its "
                    f"schema {schema_name} must enumerate the values of "
                    f"{REPAIR_TARGET} its findings may carry"
                )
            declared = {route[REPAIR_TARGET] for route in routes}
            if any(not isinstance(target, str) or target not in declared for target in check_targets):
                raise WorkflowError(f"{path}: {stage['id']}: check repair_target must name a declared repair route")
            if set(admitted) != declared:
                raise WorkflowError(
                    f"{path}: {stage['id']} routes "
                    f"{', '.join(sorted(declared))} but {schema_name} admits "
                    f"{', '.join(sorted(admitted))}; every value a finding "
                    f"may carry needs a route, and every route needs a value"
                )
            self._validate_repair_ownership(workflow, stage, routes, path)

    @staticmethod
    def _validate_repair_ownership(
        workflow: dict[str, Any], stage: dict[str, Any],
        routes: list[dict[str, Any]], path: Path,
    ) -> None:
        """Every repair target has at least one stage that admits to owning it.

        A route says where the run goes; `repairs` says whose the finding is.
        They are two halves of one fact and nothing else keeps them agreed, so
        the stage a route points at must declare the target it is pointed at
        for. A target may have more owners than that — `authoring` is owned by
        `author-proper` as well as by `content-revision`, because both write
        the leaf and either may be the next to run — but it may not have fewer
        than the routes claim, or a finding would be held for a stage that
        never admits to being able to repair it.
        """
        owns: dict[str, set[str]] = {}
        for other in workflow["stages"]:
            for target in other.get(REPAIRS) or []:
                owns.setdefault(target, set()).add(other["id"])
        for route in routes:
            target = route[REPAIR_TARGET]
            destination = route["transition"]
            if destination in (ACCEPTED, BLOCKED):
                continue
            if destination not in owns.get(target, set()):
                raise WorkflowError(
                    f"{path}: {stage['id']} routes {REPAIR_TARGET} "
                    f"{target!r} to {destination}, which does not declare "
                    f"'{REPAIRS}': [\"{target}\"]. The stage a repair is sent "
                    f"to must say it owns that repair, or a finding held for "
                    f"its owner has no owner to be held for."
                )

    # --- Document discovery ---

    def list_documents(self, workflow: dict[str, Any]) -> list[str]:
        """Every document id this workflow can be seeded for, sorted.

        A document id is a path with no marker in the filesystem to say so,
        and until now the only way to obtain one was to go reading `src/`.
        The workflow declares where its documents live, because the workflow
        is what knows.
        """
        discovery = workflow.get("document_discovery")
        if not discovery:
            raise WorkflowError(
                f"workflow {workflow['id']} declares no 'document_discovery', "
                f"so it cannot list the documents it can run"
            )
        drops = discovery["id_drops_leading"]
        marker = discovery.get("marker")
        found: set[str] = set()
        for path in self.repo_root.glob(discovery["search"]):
            if not path.is_dir():
                continue
            if marker and not (path / marker).is_file():
                continue
            parts = path.relative_to(self.repo_root).parts
            if len(parts) > drops:
                found.add("/".join(parts[drops:]))
        return sorted(found)

    def resolve_document(self, workflow: dict[str, Any], token: str) -> str:
        """Accept a full document id, or an unambiguous shorthand for one.

        Strictly additive: anything that names a path is passed through
        untouched, so a token that worked before still works and a workflow
        that declares no discovery is unaffected. Only a bare token — the sort
        a person types from memory — is resolved, and only when exactly one
        document matches it.
        """
        if "/" in token or not workflow.get("document_discovery"):
            return token
        documents = self.list_documents(workflow)
        argument = workflow.get("document_argument", "document")
        for candidates in (
            [d for d in documents if d.rsplit("/", 1)[-1] == token],
            [d for d in documents if d.endswith("/" + token)],
            [d for d in documents if token in d],
        ):
            if len(candidates) == 1:
                return candidates[0]
            if len(candidates) > 1:
                raise WorkflowError(
                    f"{argument} {token!r} matches {len(candidates)} "
                    f"documents:\n  " + "\n  ".join(candidates) +
                    f"\nName one of them, or enough of its tail to be unique."
                )
        raise WorkflowError(
            self._unresolved_document(workflow, token, documents, argument)
        )

    @staticmethod
    def _unresolved_document(
        workflow: dict[str, Any], token: str, documents: list[str],
        argument: str,
    ) -> str:
        """Say what a bare token could have meant, and what it could not.

        A shorthand resolves against what exists, and a document that does not
        exist yet is exactly what `seed` is often reached for. Refusing a
        token without saying so sent a reader looking for a typo in a name
        that was simply new.
        """
        lines = [f"no {argument} matches {token!r}"]
        near = _nearest_document(token, documents)
        if near:
            lines.append("")
            lines.append(f"  did you mean:  {near}")
        parents = sorted({document.rsplit("/", 1)[0]
                          for document in documents if "/" in document})
        if parents:
            lines.append("")
            lines.append(
                f"  a {argument} that does not exist yet is named in full, so "
                f"seed it as one of:"
            )
            lines.extend(f"    {parent}/{token}" for parent in parents)
        lines.append("")
        lines.append(
            f"  every {argument} that does exist: "
            f"tools/tpt {workflow['id']} list"
        )
        return "\n".join(lines)

    def schema_name_for(self, stage: dict[str, Any]) -> str:
        """The result schema a stage's result is validated against."""
        if stage["type"] == GATE:
            return stage.get("result_schema", SCHEMA_GATE)
        if stage["type"] == EVALUATOR:
            return stage.get("result_schema", SCHEMA_EVALUATOR)
        return stage.get("result_schema", SCHEMA_WORKER)

    def workflow_source_digest(self, workflow: dict[str, Any]) -> str:
        """Digest every byte of guidance a run of this workflow can be driven by.

        A packet's bytes cover the fragments it quotes, but not the parts of
        the definition that decide what happens next: transitions, iteration
        limits, gate commands, schemas. A run is bound to this digest so that
        changing any of them mid-run is detected rather than silently obeyed.

        "Every fragment" means every lane fragment too. No single packet
        carries them all — a lane packet quotes its own lane's and no other's —
        which is precisely why the digest has to.
        """
        material = [
            f"recipe:{DIGEST_RECIPE}",
            "pipeline:" + json.dumps(
                workflow, sort_keys=True, separators=(",", ":")
            ),
        ]
        fragments: set[str] = set()
        schemas: set[str] = set()
        for stage in workflow["stages"]:
            fragments.update(stage.get("fragments", []))
            # A conditional fragment is guidance some run of this workflow is
            # driven by, so its bytes are covered whichever run is asking.
            for entry in stage.get(FRAGMENTS_WHEN, []):
                fragments.update(entry["fragments"])
            # A lane's own fragments are guidance a run is driven by exactly as
            # much as the stage's are, and for a fan-out stage they are most of
            # it. The pipeline JSON above covers their *names*; only this covers
            # their bytes.
            for lane in _stage_lanes(stage):
                fragments.update(lane.get("fragments", []))
            schemas.add(self.schema_name_for(stage))
        for name in sorted(fragments):
            material.append(f"fragment:{name}:{_lf(self.load_fragment(name))}")
        for name in sorted(schemas):
            path = self.schemas_dir / name
            if not path.is_file():
                raise WorkflowError(f"unknown schema: {name}")
            material.append(
                f"schema:{name}:{_lf(path.read_text(encoding='utf-8'))}"
            )
        return hashlib.sha256("\n".join(material).encode("utf-8")).hexdigest()

    def load_bound_workflow(self, state: dict[str, Any]) -> dict[str, Any]:
        """Load the workflow a run was seeded against, or fail closed.

        A run advances under the workflow source it started with. If the
        definition, a fragment, or a schema has changed since, the run cannot
        continue: it would claim continuity with a deterministic sequence it
        is no longer following.
        """
        workflow = self.load_workflow(state["workflow_id"])
        recorded = state.get("workflow_digest")
        if not recorded:
            raise WorkflowError(
                f"run {state['run_id']}: state records no workflow digest; "
                f"the run predates workflow-source binding and cannot advance"
            )
        if workflow["version"] != state["workflow_version"]:
            raise WorkflowError(
                f"run {state['run_id']} was seeded against "
                f"{state['workflow_id']} v{state['workflow_version']}; "
                f"the workflow on disk is v{workflow['version']}. "
                f"Seed a new run against the new version."
            )
        current = self.workflow_source_digest(workflow)
        if current != recorded:
            raise WorkflowError(
                f"workflow source changed since run {state['run_id']} was "
                f"seeded (recorded {recorded[:16]}, on disk {current[:16]}). "
                f"A run is bound to the pipeline, fragment, and schema bytes "
                f"it started with. Restore them, or seed a new run."
            )
        return workflow

    def load_schema(self, schema_name: str) -> dict[str, Any]:
        """Load a schema definition by filename."""
        path = self.schemas_dir / schema_name
        if not path.is_file():
            raise WorkflowError(f"unknown schema: {schema_name}")
        return json.loads(path.read_text(encoding="utf-8"))

    def load_fragment(self, fragment_path: str) -> str:
        """Load a fragment file from the fragments directory."""
        path = self.fragments_dir / fragment_path
        if not path.is_file():
            raise WorkflowError(f"missing fragment: {fragment_path}")
        return path.read_text(encoding="utf-8")

    # --- Collision detection ---

    def check_collisions(self, tool_ids: set[str]) -> None:
        """Reject any workflow id that collides with a registered tool id."""
        workflow_ids = {w["id"] for w in self.list_workflows()}
        collisions = workflow_ids & tool_ids
        if collisions:
            raise WorkflowError(
                f"workflow id collides with registered tool id: "
                f"{', '.join(sorted(collisions))}"
            )

    # --- Normalization ---

    def normalize_args(self, raw_args: dict[str, str]) -> dict[str, str]:
        """Normalize arguments to a deterministic, sorted, string-valued map."""
        normalized = {}
        for key in sorted(raw_args):
            value = raw_args[key]
            if value is not None:
                normalized[str(key)] = str(value)
        return normalized

    def get_repo_commit(self) -> str:
        """Get the current repository commit SHA."""
        try:
            result = subprocess.run(
                ["git", "rev-parse", "HEAD"],
                capture_output=True, text=True, cwd=self.repo_root,
            )
            if result.returncode != 0:
                raise WorkflowError(f"git rev-parse failed: {result.stderr.strip()}")
            return result.stdout.strip()
        except FileNotFoundError as error:
            raise WorkflowError("git not found") from error

    # --- Run management ---

    def compute_run_id(self, workflow_id: str, workflow_version: int,
                       commit: str, normalized_args: dict[str, str]) -> str:
        """Compute a deterministic run id from inputs."""
        material = json.dumps({
            "workflow_id": workflow_id,
            "workflow_version": workflow_version,
            "commit": commit,
            "args": normalized_args,
        }, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(material.encode("utf-8")).hexdigest()[:16]

    def run_dir(self, run_id: str) -> Path:
        return self.runs_dir / run_id

    def seed(self, workflow_id: str, raw_args: dict[str, str]) -> dict[str, Any]:
        """Create or verify a run and return its original bootstrap."""
        response = json.loads(self.seed_bytes(workflow_id, raw_args))
        # Internal callers historically use this convenience path. It is not
        # persisted or emitted by the CLI because an absolute checkout path is
        # outside the deterministic bootstrap contract.
        response["packet_abs_path"] = str(
            self.repo_root / response["packet_path"]
        )
        return response

    def _derive_argument(
        self, workflow: dict[str, Any], name: str, template: str,
        args: dict[str, str],
    ) -> str:
        """Run a derived argument's command and return its one-line value.

        The command is shell-quoted like a gate command, runs from the
        repository root, and must exit 0 printing one token. Anything else
        fails the seed closed: a run never starts on a guessed value.
        """
        command = _substitute_args(template, args, quote=True)
        try:
            proc = subprocess.run(
                command, shell=True, capture_output=True, text=True,
                cwd=self.repo_root, timeout=300,
            )
        except subprocess.TimeoutExpired:
            raise WorkflowError(
                f"{workflow['id']}: deriving {name!r} timed out: {command}"
            ) from None
        value = proc.stdout.strip()
        if proc.returncode != 0 or not DERIVED_VALUE.fullmatch(value):
            detail = (proc.stderr or proc.stdout or "").strip()
            raise WorkflowError(
                f"{workflow['id']}: cannot derive argument {name!r}"
                + (f": {detail}" if detail else "")
            )
        return value

    def _validate_document_argument(
        self, workflow: dict[str, Any], args: dict[str, str],
    ) -> None:
        """Refuse a document the workflow's own registry does not know.

        Discovery answers which documents exist as authored leaves; a workflow
        that can start a document not yet authored needs a separate authority
        for whether the identity is real. `document_discovery.validator` names
        it, and a non-zero exit fails the seed closed.
        """
        discovery = workflow.get("document_discovery") or {}
        template = discovery.get("validator")
        doc_arg = workflow.get("document_argument")
        if not template or not doc_arg or doc_arg not in args:
            return
        # Shell-quoted for the same reason a gate command is: the document id
        # is data, never a place to continue the command from.
        command = _substitute_args(template, args, quote=True)
        try:
            proc = subprocess.run(
                command, shell=True, capture_output=True, text=True,
                cwd=self.repo_root, timeout=300,
            )
        except subprocess.TimeoutExpired:
            raise WorkflowError(
                f"document validator timed out: {command}"
            ) from None
        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout or "").strip()
            raise WorkflowError(
                f"{workflow['id']}: {args[doc_arg]!r} is not a document this "
                f"workflow may run"
                + (f": {detail}" if detail else "")
            )

    def seed_bytes(self, workflow_id: str,
                   raw_args: dict[str, str]) -> bytes:
        """Create a run or replay its verified canonical bootstrap bytes."""
        workflow = self.load_workflow(workflow_id)
        commit = self.get_repo_commit()
        args = self.normalize_args(raw_args)

        # Validate required arguments
        arg_schema = workflow.get("argument_schema", {})
        for arg_name, arg_spec in arg_schema.items():
            if arg_spec.get("required") and arg_name not in args:
                default = arg_spec.get("default")
                if default is not None:
                    args[arg_name] = str(default)
                else:
                    raise WorkflowError(
                        f"missing required argument: {arg_name}"
                    )
        # Fill defaults
        for arg_name, arg_spec in arg_schema.items():
            if arg_name not in args and "default" in arg_spec:
                args[arg_name] = str(arg_spec["default"])
        # Derived arguments come last, from the arguments already settled.
        supplied = self.normalize_args(raw_args)
        for arg_name, arg_spec in arg_schema.items():
            if DERIVED not in arg_spec:
                continue
            if arg_name in supplied:
                raise WorkflowError(
                    f"argument {arg_name!r} is derived by the workflow and "
                    f"cannot be supplied"
                )
            args[arg_name] = self._derive_argument(
                workflow, arg_name, arg_spec[DERIVED], args)

        run_id = self.compute_run_id(
            workflow["id"], workflow["version"], commit, args
        )
        run_dir = self.run_dir(run_id)
        existing = self._existing_seed_bytes(
            run_dir, workflow, commit, args, creation_may_be_active=True
        )
        if existing is not None:
            return existing

        # A retired workflow starts nothing. Its definition stays loadable so
        # the runs it already started keep their status, replay and debt, and
        # so this engine's own suite can drive a frozen definition through
        # `admit_retired_seeds`; no production caller sets that.
        retired = workflow.get(RETIRED)
        if retired and not self.admit_retired_seeds:
            raise WorkflowError(
                f"workflow {workflow['id']} was retired on {retired['on']} and "
                f"seeds no new run: {retired['reason']} Seed "
                f"`{retired['successor']}` instead. Status, replay and debt "
                f"of existing {workflow['id']} runs remain available."
            )

        # A new run is where an identity is refused. The scope ledger is
        # written by the stage after this one, so an identity that no registry
        # knows has to fail before a run exists to write it: refusing at the
        # gate two stages later would already have let a worker record an
        # authorization for a proper that does not exist.
        self._validate_document_argument(workflow, args)

        # An atomic per-run creation lock makes simultaneous identical seeds
        # converge on one creator. Established runs never take this lock: their
        # replay path is wholly read-only.
        lock_fd = self._acquire_seed_lock(run_id)
        try:
            existing = self._existing_seed_bytes(
                run_dir, workflow, commit, args
            )
            if existing is not None:
                return existing
            return self._create_seed_bytes(
                run_id, run_dir, workflow, commit, args
            )
        finally:
            try:
                fcntl.flock(lock_fd, fcntl.LOCK_UN)
            finally:
                os.close(lock_fd)

    def _existing_seed_bytes(
        self, run_dir: Path, workflow: dict[str, Any], commit: str,
        args: dict[str, str], creation_may_be_active: bool = False,
    ) -> bytes | None:
        """Return a verified bootstrap for a published run, if one exists."""
        if run_dir.is_symlink():
            raise WorkflowError(
                f"run {run_dir.name}: run directory is a symlink and cannot "
                f"be trusted"
            )
        if not run_dir.exists():
            return None
        if not run_dir.is_dir():
            raise WorkflowError(
                f"run {run_dir.name}: run path is not a directory"
            )
        state_path = run_dir / "state.json"
        manifest_path = run_dir / "manifest.json"
        if state_path.is_symlink() or manifest_path.is_symlink():
            raise WorkflowError(
                f"run {run_dir.name}: state or manifest is a symlink and "
                f"cannot be trusted"
            )
        if not state_path.is_file():
            if creation_may_be_active:
                return None
            raise WorkflowError(
                f"run {run_dir.name}: state.json is missing; the run "
                f"directory is incomplete and cannot be repaired by seed"
            )
        state = self.load_state(run_dir.name)
        return self._load_verified_bootstrap(workflow, commit, args, state)

    def _acquire_seed_lock(self, run_id: str) -> int:
        """Serialize creation of one deterministic run across processes."""
        lock_dir = self.repo_root / "build" / "tpt-seed-locks"
        if lock_dir.is_symlink():
            raise WorkflowError("seed lock directory is a symlink")
        try:
            lock_dir.mkdir(parents=True, exist_ok=True)
        except OSError as error:
            raise WorkflowError(
                f"cannot create the seed lock directory: {error}"
            ) from error
        lock_path = lock_dir / f"{run_id}.lock"
        flags = os.O_RDWR | os.O_CREAT
        flags |= getattr(os, "O_NOFOLLOW", 0)
        try:
            fd = os.open(lock_path, flags, 0o600)
            fcntl.flock(fd, fcntl.LOCK_EX)
            return fd
        except OSError as error:
            if "fd" in locals():
                os.close(fd)
            raise WorkflowError(
                f"run {run_id}: cannot acquire seed lock: {error}"
            ) from error

    @staticmethod
    def _initial_seed_state(
        run_id: str, workflow: dict[str, Any], digest: str, commit: str,
        args: dict[str, str],
    ) -> dict[str, Any]:
        """The pristine state against which the first packet is compiled."""
        return {
            "run_id": run_id,
            "workflow_id": workflow["id"],
            "workflow_version": workflow["version"],
            "workflow_digest": digest,
            "repo_commit": commit,
            "normalized_args": args,
            "current_stage": workflow["stages"][0]["id"],
            "iteration": 0,
            "stage_iterations": {},
            "stage_failures": {},
            "stage_repeats": {},
            "stage_novel": {},
            "stage_blocking_ids": {},
            "stage_blocking_targets": {},
            "findings_forwarded_by": {},
            "findings_forwarded_ids": {},
            "unrepaired_for": {},
            "unrepaired_notes": {},
            # Resolved once, from values the run id already covers. Held in
            # state so that reading it never needs the workflow: `status` is
            # the one command that must keep working after the workflow on
            # disk has moved past the version this run is bound to, which is
            # exactly when an operator reaches for it.
            "document_root": _document_root(workflow, args),
            "escalations": [],
            "packet_hashes": [],
            "result_hashes": [],
            "transitions": [],
            "disposition": None,
        }

    def _create_seed_bytes(
        self, run_id: str, run_dir: Path, workflow: dict[str, Any],
        commit: str, args: dict[str, str],
    ) -> bytes:
        """Prepare and publish a new run, with state.json written last."""
        claimed = False
        try:
            if self.runs_dir.is_symlink():
                raise WorkflowError("the tpt runs directory is a symlink")
            self.runs_dir.mkdir(parents=True, exist_ok=True)
            run_dir.mkdir()
            claimed = True
            for subdir in ("packets", "results", "artifacts", "interventions"):
                (run_dir / subdir).mkdir()

            digest = self.workflow_source_digest(workflow)
            first_stage = workflow["stages"][0]["id"]
            state = self._initial_seed_state(
                run_id, workflow, digest, commit, args
            )
            stage = self._get_stage(workflow, first_stage)
            packet = self._compile_stage_packets(
                workflow, stage, state, run_dir, [], []
            )
            # Digesting and compilation read the same sources through separate
            # paths. Refuse a source edit that overlaps initial compilation.
            if self.workflow_source_digest(workflow) != digest:
                raise WorkflowError(
                    f"workflow source changed while run {run_id} was seeded; "
                    f"no run was published"
                )
            self._stage_packet(state, packet)
            bootstrap = self._bootstrap_response(
                workflow, commit, args, state, packet
            )
            bootstrap_bytes = _canonical_json_bytes(bootstrap)
            manifest = {
                "run_id": run_id,
                "workflow_id": workflow["id"],
                "workflow_version": workflow["version"],
                "workflow_digest": digest,
                "repo_commit": commit,
                "normalized_args": args,
                "created_at": _utc_timestamp(),
                "bootstrap": {
                    "version": 1,
                    "path": "bootstrap.json",
                    "sha256": hashlib.sha256(bootstrap_bytes).hexdigest(),
                },
            }
            seed_event = {
                "event": "seed",
                "workflow_id": workflow["id"],
                "workflow_version": workflow["version"],
                "stage": first_stage,
                "timestamp": _utc_timestamp(),
            }
            packet_event = {
                "event": "packet",
                "stage": packet["stage"],
                "iteration": packet["iteration"],
                "hash": packet["hash"],
                "size": packet["size"],
                "timestamp": _utc_timestamp(),
            }
            events = (
                json.dumps(seed_event, sort_keys=True, ensure_ascii=False)
                + "\n"
                + json.dumps(packet_event, sort_keys=True, ensure_ascii=False)
                + "\n"
            ).encode("utf-8")

            self._write_new_file(
                run_id, run_dir / "manifest.json",
                _canonical_json_bytes(manifest),
            )
            if "seal" in packet:
                (run_dir / "seals").mkdir()
            for path, payload in self._packet_writes(packet) + [
                (run_dir / "bootstrap.json", bootstrap_bytes),
                (run_dir / "events.jsonl", events),
            ]:
                self._write_new_file(run_id, path, payload)
            self.save_state(run_id, state)
            return bootstrap_bytes
        except OSError as error:
            raise WorkflowError(
                f"cannot create the run directory for {run_id}: {error}"
            ) from error
        finally:
            # Before state.json exists this invocation owns only an unpublished
            # directory. Remove it so a clean retry can create the run. Once
            # state exists, seed must never repair or rewrite the evidence.
            if claimed and not (run_dir / "state.json").exists():
                shutil.rmtree(run_dir, ignore_errors=True)

    def _write_new_file(self, run_id: str, path: Path, payload: bytes) -> None:
        """Create one seed artifact without following or replacing a path."""
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
        flags |= getattr(os, "O_NOFOLLOW", 0)
        try:
            fd = os.open(path, flags, 0o666)
            with os.fdopen(fd, "wb") as stream:
                stream.write(payload)
        except OSError as error:
            raise WorkflowError(
                f"run {run_id}: cannot write {path.name}: {error}"
            ) from error

    def _bootstrap_response(
        self, workflow: dict[str, Any], commit: str, args: dict[str, str],
        state: dict[str, Any], packet: dict[str, Any],
    ) -> dict[str, Any]:
        """Build the portable, canonical original bootstrap response."""
        stage = self._get_stage(workflow, packet["stage"])
        return {
            "bootstrap_version": 1,
            "run_id": state["run_id"],
            "workflow_id": workflow["id"],
            "workflow_version": workflow["version"],
            "workflow_digest": state["workflow_digest"],
            "repo_commit": commit,
            "normalized_args": args,
            "stage": packet["stage"],
            "iteration": packet["iteration"],
            "packet_hash": packet["hash"],
            "packet_path": packet["path"].relative_to(
                self.repo_root
            ).as_posix(),
            "instructions": self._driver_instructions(
                workflow, stage, state, packet, portable_path=True
            ),
        }

    def _load_verified_bootstrap(
        self, workflow: dict[str, Any], commit: str, args: dict[str, str],
        state: dict[str, Any],
    ) -> bytes:
        """Verify immutable bootstrap and initial-packet evidence once."""
        run_id = state["run_id"]
        expected_identity = {
            "workflow_id": workflow["id"],
            "workflow_version": workflow["version"],
            "repo_commit": commit,
            "normalized_args": args,
        }
        for key, expected in expected_identity.items():
            if state.get(key) != expected:
                raise WorkflowError(
                    f"run {run_id}: seed invocation disagrees with the "
                    f"immutable run identity on {key}"
                )
        bound = self.load_bound_workflow(state)
        self._verify_seed_replay_state(bound, state)
        run_dir = self.run_dir(run_id)
        manifest_path = run_dir / "manifest.json"
        if manifest_path.is_symlink():
            raise WorkflowError(
                f"run {run_id}: manifest.json is a symlink and cannot be "
                f"trusted"
            )
        manifest = _read_json(manifest_path)
        binding = manifest.get("bootstrap")
        if binding is None:
            raise WorkflowError(
                f"run {run_id} predates replayable bootstrap evidence; use "
                f"status, replay, or advance, or deliberately discard the "
                f"old run before seeding again"
            )
        if not isinstance(binding, dict) \
                or set(binding) != {"version", "path", "sha256"} \
                or type(binding.get("version")) is not int \
                or binding["version"] != 1 \
                or binding.get("path") != "bootstrap.json" \
                or not _is_sha256(binding.get("sha256")):
            raise WorkflowError(
                f"run {run_id}: manifest has invalid bootstrap evidence"
            )
        path = run_dir / "bootstrap.json"
        if path.is_symlink() or not path.is_file():
            raise WorkflowError(
                f"run {run_id}: bootstrap.json is missing or not a regular "
                f"file; seed cannot reconstruct it"
            )
        try:
            payload = path.read_bytes()
        except OSError as error:
            raise WorkflowError(
                f"run {run_id}: cannot read bootstrap.json: {error}"
            ) from error
        if hashlib.sha256(payload).hexdigest() != binding["sha256"]:
            raise WorkflowError(
                f"run {run_id}: bootstrap.json disagrees with its immutable "
                f"manifest hash"
            )

        records = state.get("packet_hashes")
        if not isinstance(records, list) or not records:
            raise WorkflowError(
                f"run {run_id}: state records no initial packet"
            )
        initial = records[0]
        first_stage = bound["stages"][0]["id"]
        expected_path = (
            run_dir / "packets" / f"{first_stage}-0000.txt"
        ).relative_to(self.repo_root).as_posix()
        if not isinstance(initial, dict) or initial.get("stage") != first_stage \
                or initial.get("iteration") != 0 \
                or initial.get("path") != expected_path \
                or not isinstance(initial.get("hash"), str):
            raise WorkflowError(
                f"run {run_id}: initial packet evidence is invalid"
            )
        packet_path = self.repo_root / expected_path
        if packet_path.is_symlink() or not packet_path.is_file():
            raise WorkflowError(
                f"run {run_id}: initial packet is missing or not a regular "
                f"file"
            )
        try:
            packet_bytes = packet_path.read_bytes()
        except OSError as error:
            raise WorkflowError(
                f"run {run_id}: cannot read the initial packet: {error}"
            ) from error
        if hashlib.sha256(packet_bytes).hexdigest() != initial["hash"]:
            raise WorkflowError(
                f"run {run_id}: initial packet disagrees with its recorded "
                f"hash"
            )
        pristine = self._initial_seed_state(
            run_id, bound, state["workflow_digest"], commit, args
        )
        compiled = self._compile_stage_packets(
            bound, self._get_stage(bound, first_stage), pristine,
            run_dir, [], iteration=0,
        )
        if compiled["path"] != packet_path \
                or compiled["hash"] != initial["hash"] \
                or compiled["bytes"] != packet_bytes:
            raise WorkflowError(
                f"run {run_id}: initial packet does not match the bound "
                f"workflow and pristine seed state"
            )
        self._verify_lane_packet_evidence(run_id, compiled, initial)
        packet = {
            "path": packet_path,
            "stage": initial["stage"],
            "iteration": initial["iteration"],
            "hash": initial["hash"],
            "lanes": [
                {
                    "lane": lane["lane"],
                    "index": lane["index"],
                    "hash": lane["hash"],
                    "path": self.repo_root / lane["path"],
                }
                for lane in initial.get("lanes", [])
            ],
        }
        expected = _canonical_json_bytes(self._bootstrap_response(
            bound, commit, args, state, packet
        ))
        if payload != expected:
            raise WorkflowError(
                f"run {run_id}: bootstrap.json is not the canonical response "
                f"for the immutable run evidence"
            )
        return payload

    def _verify_recorded_lane_files(
        self, run_id: str, record: dict[str, Any], directory: Path,
        stem: str, suffix: str,
    ) -> None:
        """Every recorded lane file must be present, named, and unaltered."""
        lanes = record.get("lanes")
        if lanes is None:
            return
        if not isinstance(lanes, list) or not lanes:
            raise WorkflowError(
                f"run {run_id}: {record.get('stage')} records an invalid lane "
                f"roster"
            )
        for index, lane in enumerate(lanes):
            if not isinstance(lane, dict) or lane.get("index") != index \
                    or not isinstance(lane.get("lane"), str) \
                    or not _is_sha256(lane.get("hash")):
                raise WorkflowError(
                    f"run {run_id}: {record.get('stage')} lane evidence is "
                    f"inconsistent"
                )
            expected = (
                directory / f"{stem}-lane-{index:02d}-{lane['lane']}{suffix}"
            ).relative_to(self.repo_root).as_posix()
            if lane.get("path") != expected:
                raise WorkflowError(
                    f"run {run_id}: {record.get('stage')} lane evidence has an "
                    f"invalid path"
                )
            path = self.repo_root / expected
            if path.is_symlink() or not path.is_file():
                raise WorkflowError(
                    f"run {run_id}: recorded lane file is missing or symlinked"
                )
            try:
                actual = hashlib.sha256(path.read_bytes()).hexdigest()
            except OSError as error:
                raise WorkflowError(
                    f"run {run_id}: cannot read recorded lane file: {error}"
                ) from error
            if actual != lane["hash"]:
                raise WorkflowError(
                    f"run {run_id}: recorded lane file hash is inconsistent"
                )

    def _verify_lane_packet_evidence(
        self, run_id: str, compiled: dict[str, Any], record: dict[str, Any]
    ) -> None:
        """A recorded lane roster must match what the workflow compiles now.

        Lane identity is what a lane result is bound to, so a lane roster that
        the bound workflow no longer produces — a lane renamed, reordered,
        added, or dropped under a live run — has to be an error rather than a
        run whose results answer packets nobody can recompile.
        """
        recorded = record.get("lanes", [])
        expected = compiled.get("lanes", [])
        if not isinstance(recorded, list) or len(recorded) != len(expected):
            raise WorkflowError(
                f"run {run_id}: recorded lane roster for {record['stage']} "
                f"disagrees with the bound workflow"
            )
        for index, (entry, lane) in enumerate(zip(recorded, expected)):
            relative = str(lane["path"].relative_to(self.repo_root))
            if not isinstance(entry, dict) \
                    or entry.get("lane") != lane["lane"] \
                    or entry.get("index") != index \
                    or entry.get("hash") != lane["hash"] \
                    or entry.get("path") != relative:
                raise WorkflowError(
                    f"run {run_id}: recorded lane evidence for "
                    f"{record['stage']} lane {index} is inconsistent"
                )
            path = self.repo_root / relative
            if path.is_symlink() or not path.is_file():
                raise WorkflowError(
                    f"run {run_id}: lane packet {relative} is missing or "
                    f"symlinked"
                )
            if path.read_bytes() != lane["bytes"]:
                raise WorkflowError(
                    f"run {run_id}: lane packet {relative} does not match the "
                    f"bound workflow and recorded state"
                )

    def _lookahead_path(self, run_id: str, target: str, iteration: int) -> Path:
        """Named by the iteration of the stage it came with: each is evidence."""
        return self.run_dir(run_id) / "lookahead" / f"{target}-with-{iteration:04d}.txt"

    def _verify_lookahead(
        self, run_id: str, stage: dict[str, Any], record: dict[str, Any],
        counts: dict[str, int], packets: list[dict[str, Any]],
    ) -> None:
        """A look-ahead is recorded exactly when it is due, and told truly."""
        target = stage.get(LOOKAHEAD)
        ahead = record.get(LOOKAHEAD)
        due = target is not None and not counts.get(target)
        sound = (ahead is not None) == due
        if ahead is not None and sound:
            path = self._lookahead_path(run_id, target, record["iteration"])
            sound = (
                ahead.get("stage") == target
                and ahead.get("path") == path.relative_to(self.repo_root).as_posix()
                and path.is_file() and not path.is_symlink()
                and hashlib.sha256(path.read_bytes()).hexdigest() == ahead.get("hash")
            )
        before = packets[:packets.index(record)]
        if not sound or record.get("early_result") != _early_result(before, record):
            raise WorkflowError(f"run {run_id}: look-ahead evidence is inconsistent")

    def _verify_seed_replay_state(
        self, workflow: dict[str, Any], state: dict[str, Any]
    ) -> None:
        """Reject structurally or historically inconsistent progressed state."""
        run_id = state["run_id"]
        stages = {stage["id"]: stage for stage in workflow["stages"]}
        stage_ids = set(stages)
        allowed_stages = stage_ids | {ACCEPTED, BLOCKED}
        packets = state.get("packet_hashes")
        results = state.get("result_hashes")
        transitions = state.get("transitions")
        stage_iterations = state.get("stage_iterations")
        stage_failures = state.get("stage_failures")
        if not isinstance(packets, list) or not packets \
                or not isinstance(results, list) \
                or not isinstance(transitions, list) \
                or not isinstance(stage_iterations, dict) \
                or not isinstance(stage_failures, dict):
            raise WorkflowError(
                f"run {run_id}: state history has an invalid structure"
            )
        if type(state.get("iteration")) is not int \
                or state["iteration"] != len(packets):
            raise WorkflowError(
                f"run {run_id}: state iteration disagrees with packet history"
            )
        if len(results) != len(transitions):
            raise WorkflowError(
                f"run {run_id}: result and transition histories disagree"
            )

        run_dir = self.run_dir(run_id)
        packets_dir = run_dir / "packets"
        results_dir = run_dir / "results"
        if packets_dir.is_symlink() or results_dir.is_symlink():
            raise WorkflowError(
                f"run {run_id}: packet or result directory is a symlink"
            )
        counts: dict[str, int] = {}
        for record in packets:
            if not isinstance(record, dict):
                raise WorkflowError(
                    f"run {run_id}: packet history contains a non-object"
                )
            stage = record.get("stage")
            iteration = record.get("iteration")
            if stage not in stage_ids or type(iteration) is not int \
                    or iteration != counts.get(stage, 0) \
                    or not _is_sha256(record.get("hash")):
                raise WorkflowError(
                    f"run {run_id}: packet history is inconsistent"
                )
            expected_path = (
                packets_dir / f"{stage}-{iteration:04d}.txt"
            ).relative_to(self.repo_root).as_posix()
            if record.get("path") != expected_path:
                raise WorkflowError(
                    f"run {run_id}: packet history has an invalid path"
                )
            path = self.repo_root / expected_path
            if path.is_symlink() or not path.is_file():
                raise WorkflowError(
                    f"run {run_id}: recorded packet is missing or symlinked"
                )
            try:
                actual = hashlib.sha256(path.read_bytes()).hexdigest()
            except OSError as error:
                raise WorkflowError(
                    f"run {run_id}: cannot read recorded packet: {error}"
                ) from error
            if actual != record["hash"]:
                raise WorkflowError(
                    f"run {run_id}: recorded packet hash is inconsistent"
                )
            if stages[stage].get(SEALED):
                reference = record.get("review_inputs")
                line = "REVIEW_INPUTS: " + json.dumps(
                    reference, sort_keys=True, separators=(",", ":"))
                if not isinstance(reference, dict) \
                        or line not in path.read_text().splitlines():
                    raise WorkflowError(
                        f"run {run_id}: review seal disagrees with hashed packet")
                self._read_seal(run_id, stage, iteration, reference)
            self._verify_recorded_lane_files(
                run_id, record, packets_dir, f"{stage}-{iteration:04d}", ".txt"
            )
            self._verify_lookahead(run_id, stages[stage], record, counts, packets)
            counts[stage] = iteration + 1
        if stage_iterations != counts:
            raise WorkflowError(
                f"run {run_id}: stage iteration counts disagree with packets"
            )
        for stage, count in stage_failures.items():
            if stage not in stage_ids or type(count) is not int or count < 0:
                raise WorkflowError(
                    f"run {run_id}: stage failure counts are inconsistent"
                )

        # The budget is replayed through the engine's own function rather than
        # recomputed here. Two implementations of one rule are two rules, and
        # this one only has to agree with the other forever.
        audit_state: dict[str, Any] = {
            "stage_failures": {}, "stage_repeats": {},
            "stage_novel": {},
            "stage_blocking_ids": {}, "stage_blocking_targets": {},
            "findings_forwarded_by": {}, "findings_forwarded_ids": {},
            "unrepaired_for": {}, "unrepaired_notes": {}, "escalations": [],
            "result_hashes": [], "packet_hashes": packets,
        }
        for index, (result, transition) in enumerate(zip(results, transitions)):
            packet = packets[index]
            if not isinstance(result, dict) or not isinstance(transition, dict) \
                    or result.get("stage") != packet["stage"] \
                    or result.get("iteration") != packet["iteration"] \
                    or transition.get("from") != packet["stage"] \
                    or transition.get("to") not in allowed_stages \
                    or not _is_sha256(result.get("hash")):
                raise WorkflowError(
                    f"run {run_id}: result or transition history is inconsistent"
                )
            expected_path = (
                results_dir
                / f"{packet['stage']}-{packet['iteration']:04d}.json"
            ).relative_to(self.repo_root).as_posix()
            if result.get("path") != expected_path:
                raise WorkflowError(
                    f"run {run_id}: result history has an invalid path"
                )
            path = self.repo_root / expected_path
            if path.is_symlink() or not path.is_file():
                raise WorkflowError(
                    f"run {run_id}: recorded result is missing or symlinked"
                )
            try:
                actual = hashlib.sha256(path.read_bytes()).hexdigest()
            except OSError as error:
                raise WorkflowError(
                    f"run {run_id}: cannot read recorded result: {error}"
                ) from error
            if actual != result["hash"]:
                raise WorkflowError(
                    f"run {run_id}: recorded result hash is inconsistent"
                )
            self._verify_recorded_lane_files(
                run_id, result, results_dir,
                f"{packet['stage']}-{packet['iteration']:04d}", ".json",
            )
            body = _read_json(path)
            stage = stages[packet["stage"]]
            _validate_result(
                body, self.load_schema(self.schema_name_for(stage)),
                stage["type"],
            )
            if stage.get(SEALED) and body.get("review_inputs") != packet.get("review_inputs"):
                raise WorkflowError(f"run {run_id}: review result seal disagrees with its packet")
            self._record_escalations(
                audit_state, stage, body, packet["iteration"]
            )
            disposition = body.get("disposition")
            if body.get("stage") != packet["stage"] \
                    or body.get("iteration") != packet["iteration"] \
                    or result.get("disposition") != disposition \
                    or transition.get("disposition") != disposition:
                raise WorkflowError(
                    f"run {run_id}: result metadata disagrees with its "
                    f"recorded JSON"
                )
            # The engine's own routing and successor rules, over the recorded
            # results and seals: two implementations of one rule would drift.
            target, _, reason = self._route(workflow, stage, body, audit_state)
            audit_state["result_hashes"].append(result)
            following = packets[index + 1] if index + 1 < len(packets) else {}
            passed_over = transition.get("via") or []

            def recorded_seal(entered: dict[str, Any]) -> str | None:
                for step in passed_over:
                    if isinstance(step, dict) and step.get("stage") == entered["id"]:
                        return step.get("sha256")
                if following.get("stage") == entered["id"]:
                    return (following.get("review_inputs") or {}).get("sha256")
                return None

            target, via = self._resolve_successor(
                run_id, workflow, audit_state, stage, body, target,
                recorded_seal,
            )
            if transition != self._transition_record(
                    stage, target, disposition, reason, via):
                raise WorkflowError(
                    f"run {run_id}: transition target disagrees with its "
                    f"recorded result"
                )
            self._record_forwarding(
                audit_state, stage, target,
                [] if via else self._extract_prior_findings(body, stage),
            )
            if target not in (ACCEPTED, BLOCKED):
                if following.get("stage") != target:
                    raise WorkflowError(
                        f"run {run_id}: transition does not lead to its packet"
                    )
            elif index != len(transitions) - 1:
                raise WorkflowError(
                    f"run {run_id}: terminal transition is not last"
                )
        if stage_failures != audit_state["stage_failures"]:
            raise WorkflowError(
                f"run {run_id}: stage failure counts disagree with results"
            )
        if state.get("stage_repeats", {}) != audit_state["stage_repeats"]:
            raise WorkflowError(
                f"run {run_id}: stage repeat counts disagree with results"
            )
        if state.get("stage_novel", {}) != audit_state["stage_novel"]:
            raise WorkflowError(
                f"run {run_id}: novel-round counts disagree with results"
            )
        for key, what in (("review_returns", "gates awaiting a review"),
                          ("stage_moved", "moved-input counts")):
            if (state.get(key) or {}) != (audit_state.get(key) or {}):
                raise WorkflowError(
                    f"run {run_id}: {what} disagree with results"
                )
        # An escalation is the one thing a run produces that outlives it, so
        # the ledger has to be what the results actually said rather than
        # whatever the state file now holds.
        if state.get("escalations", []) != audit_state["escalations"]:
            raise WorkflowError(
                f"run {run_id}: the escalation ledger disagrees with results"
            )

        first_stage = workflow["stages"][0]["id"]
        if packets[0]["stage"] != first_stage:
            raise WorkflowError(
                f"run {run_id}: packet history does not start at {first_stage}"
            )
        expected_current = transitions[-1]["to"] if transitions else first_stage
        if state.get("current_stage") != expected_current:
            raise WorkflowError(
                f"run {run_id}: current stage disagrees with transition history"
            )
        terminal = expected_current in (ACCEPTED, BLOCKED)
        if state.get("disposition") != (expected_current if terminal else None):
            raise WorkflowError(
                f"run {run_id}: disposition disagrees with current stage"
            )
        expected_packets = len(transitions) if terminal else len(transitions) + 1
        if len(packets) != expected_packets:
            raise WorkflowError(
                f"run {run_id}: packet count disagrees with transition history"
            )

    def advance(self, run_id: str, result_path: str | None = None,
                run_gate: bool = False,
                lane_results: list[tuple[str, str]] | None = None,
                through_gates: bool = False,
                usage: dict[str, Any] | None = None,
                ) -> dict[str, Any]:
        """Advance one stage, and with `through_gates` every gate after it.

        `usage` is what the host says the worker cost. It is checked before
        anything moves and recorded only as an event.
        """
        if usage is not None:
            _validate_usage(usage)
            if run_gate:
                raise WorkflowError("a gate uses no model; do not pass usage")
        response = self._advance_once(
            run_id, result_path, run_gate, lane_results, usage)
        gates: list[dict[str, Any]] = []
        while through_gates and response["disposition"] is None:
            state = self.load_state(run_id)
            workflow = self.load_bound_workflow(state)
            waiting = self._get_stage(workflow, state["current_stage"])
            if waiting["type"] != GATE:
                break
            try:
                response = self._advance_once(run_id, None, True, None, None)
            except WorkflowError as error:
                raise WorkflowError(
                    f"run {run_id} is recorded up to gate {waiting['id']}, "
                    f"which could not run; correct the cause and use "
                    f"--run-gate: {error}"
                ) from error
            gates.append(self.load_state(run_id)["transitions"][-1])
        if through_gates:
            response["gates_run"] = gates
        return response

    def _advance_once(
        self, run_id: str, result_path: str | None, run_gate: bool,
        lane_results: list[tuple[str, str]] | None,
        usage: dict[str, Any] | None,
    ) -> dict[str, Any]:
        """Validate a result and emit the next packet (or terminal state).

        For `single` linear/evaluator/bounded-revision stages: requires
        --result <path>. For `fanout` stages: requires one --lane-result per
        workflow-defined lane, and the engine performs the join itself.
        For gate stages: requires --run-gate (runs the gate checks directly).

        The whole successor is prepared before any of it is persisted: the
        result is validated, the transition determined, and the successor
        packet compiled against a copy of the state. Only then are the result,
        the packet, and the new state committed, state last. So a submission
        the engine refuses leaves no authoritative trace, and a run that could
        not be given its next packet stays at the stage it can still be driven
        from.
        """
        started = time.monotonic()
        state = self.load_state(run_id)
        if state["disposition"] is not None:
            raise WorkflowError(
                f"run {run_id} has reached terminal state: "
                f"{state['disposition']}"
            )
        workflow = self.load_bound_workflow(state)
        stage = self._get_stage(workflow, state["current_stage"])

        lanes = _stage_lanes(stage)
        lane_bodies: list[tuple[dict[str, Any], dict[str, Any]]] = []
        if stage["type"] == GATE:
            if not run_gate:
                raise WorkflowError(
                    f"stage {stage['id']} is a gate; use --run-gate"
                )
            if result_path is not None:
                raise WorkflowError(
                    f"stage {stage['id']} is a gate; do not pass --result"
                )
            if lane_results:
                raise WorkflowError(
                    f"stage {stage['id']} is a gate; it has no lanes and takes "
                    f"no --lane-result"
                )
            result = self._run_gate(workflow, stage, state, run_id)
        elif lanes:
            if run_gate:
                raise WorkflowError(
                    f"stage {stage['id']} is not a gate; pass one "
                    f"--lane-result <lane-id>=<path> per declared lane"
                )
            if result_path is not None:
                raise WorkflowError(
                    f"stage {stage['id']} is a {FANOUT} stage; pass one "
                    f"--lane-result <lane-id>=<path> per declared lane, not "
                    f"--result. The engine joins the lane results itself."
                )
            lane_bodies = self._load_and_validate_lane_results(
                lane_results or [], stage, state
            )
            result = self._join_lane_results(stage, state, lane_bodies)
            # Each lane was valid in isolation, but downstream identity is the
            # finding id alone.  Validate the engine's union as one result so
            # two lanes cannot mint the same id and leave routing, ownership,
            # and convergence to disagree about which finding survived.
            _validate_result(
                result,
                self.load_schema(self.schema_name_for(stage)),
                stage["type"],
            )
        else:
            if run_gate:
                raise WorkflowError(
                    f"stage {stage['id']} is not a gate; pass --result <path>"
                )
            if lane_results:
                raise WorkflowError(
                    f"stage {stage['id']} is a {SINGLE} stage; it declares no "
                    f"lanes and takes --result <path>, not --lane-result"
                )
            if result_path is None:
                raise WorkflowError(
                    f"stage {stage['id']} requires --result <path>"
                )
            result = self._load_and_validate_result(result_path, stage, state)

        # Everything below builds a candidate successor against a copy of the
        # state. Nothing durable changes until it is complete.
        pending = copy.deepcopy(state)
        transition, block_reason, reason = self._determine_transition(
            workflow, stage, result, pending
        )
        if transition == ACCEPTED:
            self._verify_final_acceptance(workflow, stage, state)

        result_write = self._prepare_result(pending, result, stage)
        lane_writes = self._prepare_lane_results(pending, stage, lane_bodies)

        # A seal is costly, and the one that decided reuse is the one the
        # packet then carries.
        seals: dict[str, dict[str, Any]] = {}

        def current_seal(entered: dict[str, Any]) -> str:
            seals[entered["id"]] = self._review_inputs(
                workflow, entered, pending)
            return _seal_digest(seals[entered["id"]])

        transition, via = self._resolve_successor(
            run_id, workflow, pending, stage, result, transition,
            current_seal,
        )
        pending["transitions"].append(self._transition_record(
            stage, transition, result["disposition"], reason, via))
        event = {
            "usage": usage, "via": via, "reason": reason, "started": started,
        }

        if transition in (ACCEPTED, BLOCKED):
            pending["disposition"] = transition
            pending["current_stage"] = transition
            # Before the commit, not after. This write is outside the run's
            # transaction either way, and raising after the commit reported
            # failure on a run that had already advanced: the packet was on
            # disk and the state named the next stage, so the obvious retry
            # then failed on a stage mismatch. Failing first leaves nothing
            # recorded and a retry that works.
            #
            # The terminal transition is the case the record exists for: a run
            # that blocks is a run whose findings have nowhere else to go.
            # Writing only on transitions that continue left the last
            # evaluation -- the one that spent the budget -- unrecorded.
            self._record_standing_findings(workflow, pending, stage, result)
            self._commit(run_id, pending, [result_write] + lane_writes)
            self._emit_result_event(run_id, stage, result, transition, event)
            if transition == ACCEPTED:
                self._emit_event(run_id, {
                    "event": "accepted",
                    "timestamp": _utc_timestamp(),
                })
                return {
                    "run_id": run_id,
                    "disposition": ACCEPTED,
                    "stage": ACCEPTED,
                    "escalations": pending.get("escalations", []),
                    "message": "Workflow complete. All stages passed."
                    + _escalation_note(pending),
                }
            self._emit_event(run_id, {
                "event": "blocked",
                "reason": block_reason or "evaluator returned BLOCKED",
                "timestamp": _utc_timestamp(),
            })
            return {
                "run_id": run_id,
                "disposition": BLOCKED,
                "stage": BLOCKED,
                "escalations": pending.get("escalations", []),
                "message": (block_reason or
                            "Workflow blocked. Evaluator returned BLOCKED.")
                + _escalation_note(pending),
            }

        # Transition to the next stage: compile its packet first, so a run is
        # never recorded at a stage whose guidance could not be produced.
        next_stage = self._get_stage(workflow, transition)
        pending["current_stage"] = transition
        self._record_forwarding(
            pending, stage, transition,
            [] if via else self._extract_prior_findings(result, stage),
        )
        packet = self._current_stage_packets(
            run_id, workflow, pending, fresh=result,
            seal=seals.get(transition),
        )
        self._stage_packet(pending, packet)
        # The packet is written before the result that produced it, so that a
        # commit which cannot store the successor leaves no record of the
        # submission either.
        self._record_standing_findings(workflow, pending, stage, result)
        self._commit(
            run_id, pending,
            self._packet_writes(packet) + [result_write] + lane_writes,
        )

        self._emit_result_event(run_id, stage, result, transition, event)
        self._emit_packet_event(run_id, packet)

        response = {
            "run_id": run_id,
            "stage": transition,
            "iteration": packet["iteration"],
            "packet_hash": packet["hash"],
            "packet_path": str(packet["path"].relative_to(self.repo_root)),
            "packet_abs_path": str(packet["path"]),
            "disposition": None,
            "instructions": self._driver_instructions(
                workflow, next_stage, pending, packet
            ),
        }
        if via:
            response["via"] = via
        record = pending["packet_hashes"][-1]
        for key in (LOOKAHEAD, "early_result"):
            if key in record:
                response[key] = record[key]
        return response

    # --- Status and inspection ---

    def status(self, run_id: str) -> dict[str, Any]:
        """Return the current run status.

        A result has to name the packet it answers, so the status of a running
        run states that packet rather than only the global counter: an operator
        reading `iteration` here and writing it into a result would otherwise
        name a packet that does not exist.
        """
        state = self.load_state(run_id)
        packets = state["packet_hashes"]
        packet = packets[-1] if packets else None
        return {
            "run_id": run_id,
            "workflow_id": state["workflow_id"],
            "workflow_version": state["workflow_version"],
            "workflow_digest": state["workflow_digest"],
            "repo_commit": state["repo_commit"],
            "current_stage": state["current_stage"],
            "disposition": state["disposition"],
            "awaiting_result_for": (
                None if state["disposition"] is not None or packet is None
                else {"stage": packet["stage"], "iteration": packet["iteration"]}
            ),
            "packet_path": packet["path"] if packet else None,
            "packet_hash": packet["hash"] if packet else None,
            "iteration": state["iteration"],
            "stage_iterations": state["stage_iterations"],
            "stage_failures": state["stage_failures"],
            "stage_repeats": state.get("stage_repeats", {}),
            "stage_novel": state.get("stage_novel", {}),
            "escalations": state.get("escalations", []),
            # What the tracked record says stands against this document. Read
            # here and nowhere else: it reaches no packet, so an operator can
            # see it without a run depending on it.
            "standing_findings": [
                finding.get("id") for finding in _standing_findings(
                    self.standing_findings_root,
                    state.get("document_root"),
                )
            ],
            "packets_emitted": len(state["packet_hashes"]),
            "results_received": len(state["result_hashes"]),
            "transitions": state["transitions"],
            **{key: state[key] for key in ("review_returns", "stage_moved")
               if state.get(key)},
        }

    def replay(self, run_id: str) -> dict[str, Any]:
        """Recompile the current packet from persisted state and compare hashes.

        Nothing is written: a replay that rewrote the packet it is checking
        would destroy the artifact whose bytes are in question.
        """
        state = self.load_state(run_id)
        last_pkt = state["packet_hashes"][-1] if state["packet_hashes"] else None
        report: dict[str, Any] = {
            "run_id": run_id,
            "stage": state["current_stage"],
            "last_recorded_hash": last_pkt["hash"] if last_pkt else None,
        }
        if last_pkt:
            recorded_file = self.repo_root / last_pkt["path"]
            report["recorded_file_intact"] = (
                recorded_file.is_file()
                and hashlib.sha256(recorded_file.read_bytes()).hexdigest()
                == last_pkt["hash"]
            )
        if state["disposition"] is not None:
            # A terminal run has no current packet to recompile.
            report.update({
                "disposition": state["disposition"],
                "recompiled_hash": None,
                "deterministic": None,
            })
            return report
        workflow = self.load_bound_workflow(state)
        # stage_iterations was incremented after the last packet was compiled,
        # so recompile at the iteration that packet used.
        iteration = (
            last_pkt["iteration"]
            if last_pkt and last_pkt["stage"] == state["current_stage"]
            else state["stage_iterations"].get(state["current_stage"], 0)
        )
        packet = self._current_stage_packets(
            run_id, workflow, state, iteration=iteration
        )
        deterministic = (
            packet["hash"] == last_pkt["hash"] if last_pkt else True
        )
        if LOOKAHEAD in packet:
            deterministic = deterministic and (
                (last_pkt or {}).get(LOOKAHEAD, {}).get("hash")
                == packet[LOOKAHEAD]["hash"])
        lanes = []
        if packet.get("lanes"):
            recorded = {
                entry["lane"]: entry
                for entry in (last_pkt or {}).get("lanes", [])
            }
            for lane in packet["lanes"]:
                was = recorded.get(lane["lane"], {}).get("hash")
                matched = was is None or was == lane["hash"]
                deterministic = deterministic and matched
                lanes.append({
                    "lane": lane["lane"],
                    "index": lane["lane_index"],
                    "last_recorded_hash": was,
                    "recompiled_hash": lane["hash"],
                    "deterministic": matched,
                })
        report.update({
            "disposition": None,
            "recompiled_hash": packet["hash"],
            "deterministic": deterministic,
            "lanes": lanes,
        })
        return report

    # --- Interventions ---

    def intervene(self, run_id: str, text: str, stage: str | None = None) -> dict[str, Any]:
        """Record a manual intervention during a run."""
        state = self.load_state(run_id)
        if stage is None:
            stage = state["current_stage"]
        run_dir = self.run_dir(run_id)
        interventions_dir = run_dir / "interventions"
        interventions_dir.mkdir(parents=True, exist_ok=True)
        existing = sorted(interventions_dir.glob("*.json"))
        next_num = len(existing)
        path = interventions_dir / f"{next_num:04d}.json"
        record = {
            "stage": stage,
            "text": text,
            "encoded": False,
            "timestamp": _utc_timestamp(),
        }
        path.write_text(
            json.dumps(record, sort_keys=True, indent=2) + "\n",
            encoding="utf-8",
        )
        self._emit_event(run_id, {
            "event": "intervene",
            "stage": stage,
            "text": text,
            "timestamp": _utc_timestamp(),
        })
        return {"run_id": run_id, "intervention_path": str(path), "record": record}

    def verify_document(self, run_id: str, doc_id: str) -> None:
        """Reject a command that names a different document than the run holds.

        The run id alone identifies a run, so a mistyped or stale document id
        used to pass unnoticed while the command acted on whatever run the id
        pointed at.
        """
        state = self.load_state(run_id)
        workflow = self.load_workflow(state["workflow_id"])
        doc_arg = workflow.get("document_argument")
        if not doc_arg:
            return
        actual = state["normalized_args"].get(doc_arg, "")
        if doc_id != actual:
            raise WorkflowError(
                f"run {run_id} is for {doc_arg} {actual!r}, not {doc_id!r}"
            )

    def debt(self, run_id: str) -> dict[str, Any]:
        """Show unencoded workflow debt (interventions with encoded=false)."""
        run_dir = self.run_dir(run_id)
        interventions_dir = run_dir / "interventions"
        unencoded = []
        if interventions_dir.is_dir():
            for path in sorted(interventions_dir.glob("*.json")):
                record = json.loads(path.read_text(encoding="utf-8"))
                if not record.get("encoded", False):
                    unencoded.append({
                        "path": str(path.relative_to(self.repo_root)),
                        "stage": record.get("stage", ""),
                        "text": record.get("text", ""),
                    })
        return {
            "run_id": run_id,
            "unencoded_count": len(unencoded),
            "interventions": unencoded,
        }

    # --- State persistence ---

    def load_state(self, run_id: str) -> dict[str, Any]:
        """Load the mutable state for a run, verified against its manifest.

        The manifest is written once and never rewritten. Checking the mutable
        state against it turns a hand-edited, half-written, or relocated run
        into an error instead of a run that quietly claims to be something
        else.
        """
        run_dir = self.run_dir(run_id)
        path = run_dir / "state.json"
        if not path.is_file():
            raise WorkflowError(f"no such run: {run_id}")
        state = _read_json(path)
        manifest_path = run_dir / "manifest.json"
        if not manifest_path.is_file():
            raise WorkflowError(
                f"run {run_id}: manifest.json is missing; the run directory is "
                f"incomplete and cannot be trusted"
            )
        manifest = _read_json(manifest_path)
        for key in ("run_id", "workflow_id", "workflow_version",
                    "workflow_digest", "repo_commit", "normalized_args"):
            if key not in manifest:
                raise WorkflowError(
                    f"run {run_id}: manifest.json is missing {key}"
                )
            if state.get(key) != manifest[key]:
                raise WorkflowError(
                    f"run {run_id}: state.json disagrees with the immutable "
                    f"manifest on {key} "
                    f"(state {state.get(key)!r}, manifest {manifest[key]!r})"
                )
        if manifest["run_id"] != run_id:
            raise WorkflowError(
                f"run {run_id}: manifest names run {manifest['run_id']}; the "
                f"run directory has been renamed or copied"
            )
        expected = self.compute_run_id(
            manifest["workflow_id"], manifest["workflow_version"],
            manifest["repo_commit"], manifest["normalized_args"],
        )
        if expected != run_id:
            raise WorkflowError(
                f"run {run_id}: manifest inputs hash to {expected}; the "
                f"manifest has been edited"
            )
        return state

    def save_state(self, run_id: str, state: dict[str, Any]) -> None:
        """Save the mutable state for a run, replacing it atomically."""
        path = self.run_dir(run_id) / "state.json"
        tmp = path.with_suffix(".tmp")
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp.write_text(
                json.dumps(state, sort_keys=True, indent=2) + "\n",
                encoding="utf-8",
            )
            tmp.replace(path)
        except OSError as error:
            tmp.unlink(missing_ok=True)
            raise WorkflowError(
                f"run {run_id}: cannot save state: {error}"
            ) from error

    def _commit(
        self, run_id: str, state: dict[str, Any],
        writes: list[tuple[Path, bytes]],
    ) -> None:
        """Make a prepared transition durable, the state last.

        Every file the new state refers to is written before the state that
        refers to it, and state.json is replaced atomically. A commit that
        fails part way therefore leaves the previous authoritative state and
        some orphaned files under the run directory: nothing points at them,
        and the retry rewrites them byte for byte.
        """
        for path, payload in writes:
            try:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(payload)
            except OSError as error:
                raise WorkflowError(
                    f"run {run_id}: cannot write {path.name}: {error}"
                ) from error
        self.save_state(run_id, state)

    # --- Internal: stage lookup ---

    def _get_stage(self, workflow: dict[str, Any], stage_id: str) -> dict[str, Any]:
        """Look up a stage by id in the workflow definition."""
        for stage in workflow["stages"]:
            if stage["id"] == stage_id:
                return stage
        if stage_id in (ACCEPTED, BLOCKED):
            raise WorkflowError(f"stage {stage_id} is terminal, no definition")
        raise WorkflowError(
            f"unknown stage: {stage_id} in workflow {workflow['id']}"
        )

    # --- Internal: packet compilation ---

    def _compile_packet(
        self,
        workflow: dict[str, Any],
        stage: dict[str, Any],
        state: dict[str, Any],
        run_dir: Path,
        prior_findings: list[dict[str, Any]],
        carried_findings: list[dict[str, Any]] | None = None,
        iteration: int | None = None,
        lane: dict[str, Any] | None = None,
        lane_index: int | None = None,
        advisory_findings: list[dict[str, Any]] | None = None,
        earlier_findings: list[dict[str, Any]] | None = None,
        seal: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Deterministically compile a guidance packet, writing nothing.

        `seal` is a sealed review's evidence when the caller has just computed
        it. A packet already recorded is recompiled from its stored seal, never
        from the tree.

        The caller decides when the bytes become durable, so that compiling a
        packet cannot itself advance a run, and replay can recompile the
        packet it is checking without destroying it.

        The packet bytes are assembled from:
        - A deterministic header (workflow, workflow-source digest, run id,
          commit, stage, iteration, execution policy, lane identity, args,
          prior findings)
        - Fragment contents in the declared order, with argument placeholders
          substituted

        With `lane`, this compiles that lane's own packet: the header names the
        lane and its canonical index, and the lane's own fragments follow the
        stage's. Lane identity comes from the workflow, so the same run state
        yields the same lane packets, byte for byte, however the lanes are
        scheduled. No worker process id, launch or completion timestamp,
        scheduler slot, or completion order reaches these bytes.

        No timestamps appear in the hashed bytes. Two things that look like
        exceptions are not: `DOCUMENT_ROOT` is a repository-relative path built
        from the workflow's own template and the normalized arguments, both
        already hashed, so it is a restatement of them and not a machine fact;
        and the run id does too, for the reason below. Nothing
        machine-specific — no absolute path, no scheduler state — reaches
        them. The run id: it is the engine's own hash of workflow, version, seed
        commit and normalized arguments, every one of which the header already
        carries, so it is a restatement of those bytes and not a new input, and
        the same run state still yields the same packet byte for byte. It is
        here because a worker that must record what produced the document it is
        writing cannot record the run it is part of unless the packet says
        which run that is; the packet is the whole instruction, and before this
        the four fields the header did carry were readable while the fifth was
        not. The hash is SHA-256 of the exact UTF-8 encoded packet text.
        """
        stage_iteration = (
            state["stage_iterations"].get(stage["id"], 0)
            if iteration is None else iteration
        )
        args = state["normalized_args"]

        review_inputs = None
        if stage.get(SEALED):
            recorded = next((record for record in state["packet_hashes"]
                             if record["stage"] == stage["id"]
                             and record["iteration"] == stage_iteration), None)
            if recorded is not None:
                review_inputs = recorded["review_inputs"]
                seal = self._read_seal(
                    state["run_id"], stage["id"], stage_iteration,
                    review_inputs)
            else:
                if seal is None:
                    seal = self._review_inputs(workflow, stage, state)
                review_inputs = self._seal_reference(
                    state["run_id"], stage["id"], stage_iteration, seal)

        # Build header
        header_lines = [
            f"WORKFLOW: {workflow['id']} v{workflow['version']}",
            f"WORKFLOW_DIGEST: {state['workflow_digest']}",
            f"RUN_ID: {state['run_id']}",
            f"COMMIT: {state['repo_commit']}",
            f"STAGE: {stage['id']}",
            f"ITERATION: {stage_iteration}",
            f"EXECUTION: {_execution_label(stage)}",
        ]

        if review_inputs is not None:
            header_lines.append("REVIEW_INPUTS: " + json.dumps(
                review_inputs, sort_keys=True, separators=(",", ":")))

        effort = _stage_effort(workflow, stage, lane)
        if effort:
            header_lines.append(f"EFFORT: {effort}")

        lanes = _stage_lanes(stage)
        if lanes:
            header_lines.append(
                "LANES: " + json.dumps(
                    [entry["id"] for entry in lanes],
                    sort_keys=True, separators=(",", ":"),
                )
            )
        if lane is not None:
            header_lines.append(f"LANE: {lane['id']}")
            header_lines.append(f"LANE_INDEX: {lane_index}")

        header_lines.append(
            f"ARGS: {json.dumps(args, sort_keys=True, separators=(',', ':'))}"
        )

        # The resolved path of the thing under work, when the workflow declares
        # how to build it. `ARGS` carries the arguments and a worker is left to
        # assemble the path from them, which is one inference too many where a
        # leaf of the same name exists under more than one provider: a lane of
        # this pipeline swept `src/gpt/...` to completion, caught it only from
        # an unrelated `git status`, and discarded a finished max-effort sweep.
        # The arguments already decide the answer, so the engine states it.
        document_root = _document_root(workflow, args)
        if document_root:
            header_lines.append(f"DOCUMENT_ROOT: {document_root}")

        # The repair owners this stage's own schema admits. A shared fragment
        # names all three that exist, and a pipeline may admit fewer:
        # `proper-finish` begins after research and owns only `authoring`, so a
        # lane following the shared fragment and naming `brief` had its finding
        # refused -- and on a fan-out stage one refused finding fails the whole
        # five-lane submission. The packet states what this run will accept
        # rather than leaving a worker to infer it from a route table it cannot
        # see.
        admitted = (
            self.load_schema(self.schema_name_for(stage))
            .get("finding_enums", {})
            .get(REPAIR_TARGET)
        )
        if admitted:
            header_lines.append(
                "REPAIR_TARGETS: " + json.dumps(
                    list(admitted), separators=(",", ":")
                )
            )

        # What moved since this stage last read the document. Absent on the
        # first evaluation of a run, which reads everything. A cold reader of a
        # dense document never runs out of true things to say, so a later round
        # is told where the work since its last read happened.
        scope = (self._seal_scope(workflow, state, stage, review_inputs, seal)
                 if stage.get(SEALED) else self._review_scope(state, stage))
        if scope is not None:
            header_lines.append(
                "REVIEW_SCOPE: " + json.dumps(
                    scope, separators=(",", ":")
                )
            )
        ahead_of = next((other for other in workflow["stages"]
                         if other.get(LOOKAHEAD) == stage["id"]), None)
        if ahead_of is not None:
            # What this work rests on, so that a packet compiled early and the
            # same packet compiled on arrival differ if it was judged anew.
            header_lines.append("ACCEPTED_REVIEWS: " + json.dumps({
                review: packet["review_inputs"]["sha256"]
                for review, packet in self._accepted_reviews(
                    workflow, state, ahead_of, len(state["result_hashes"])
                ).items()
            }, sort_keys=True, separators=(",", ":")))
        if stage.get(SEALED):
            header_lines.append("EARLIER_FINDINGS: " + json.dumps(
                earlier_findings or [], sort_keys=True, separators=(",", ":")))
        if prior_findings:
            header_lines.append(
                f"PRIOR_FINDINGS: {json.dumps(prior_findings, sort_keys=True, separators=(',', ':'))}"
            )
        else:
            header_lines.append("PRIOR_FINDINGS: []")

        # Two fields, because they are two different things and a worker acts
        # on them differently. PRIOR_FINDINGS came from the transition that
        # produced this packet. CARRIED_FINDINGS were raised earlier against
        # work this stage owns and never reached it, because another owner won
        # the route; they stand until this stage's own output is evaluated
        # again. Merging them into one list would tell a worker that everything
        # it is reading was just said, and that is not true.
        header_lines.append(
            "CARRIED_FINDINGS: " + json.dumps(
                carried_findings or [], sort_keys=True, separators=(",", ":")
            )
        )

        # A third field, and a third thing. These gate nothing and are owed no
        # entry in `finding_dispositions`; they ride along because the stage
        # about to edit the document is the only stage that can cheaply clear
        # them, and because an advisory that reaches no one is an advisory a
        # lane will re-file as blocking to be heard.
        header_lines.append(
            "ADVISORY_FINDINGS: " + json.dumps(
                advisory_findings or [], sort_keys=True, separators=(",", ":")
            )
        )

        header = _FIELD_SEP.join(header_lines)

        # Load fragments in declared order. Argument placeholders are
        # substituted here so that no worker has to infer what {proper} or
        # {provider} meant; the packet is the whole instruction.
        fragment_paths = _stage_fragments(stage, args)
        if lane is not None:
            fragment_paths += list(lane.get("fragments", []))
        body = ""
        for frag_path in fragment_paths:
            content = _substitute_args(self.load_fragment(frag_path), args)
            body += f"{_PACKET_SEP}{frag_path} ---\n{content}"
        if not fragment_paths:
            body = (
                "\n(gate stage: run by tpt with --run-gate; no AI worker)"
                if stage["type"] == GATE
                else "\n(no fragments for this stage)"
            )

        packet_text = header + _HEADER_SEP + body

        # Ensure consistent line endings (LF)
        packet_text = packet_text.replace("\r\n", "\n").replace("\r", "\n")

        # Encode
        packet_bytes = packet_text.encode("utf-8")

        # Hash
        packet_hash = hashlib.sha256(packet_bytes).hexdigest()

        name = f"{stage['id']}-{stage_iteration:04d}"
        if lane is not None:
            name += f"-lane-{lane_index:02d}-{lane['id']}"
        path = run_dir / "packets" / f"{name}.txt"

        compiled = {
            "hash": packet_hash,
            "bytes": packet_bytes,
            "path": path,
            "stage": stage["id"],
            "iteration": stage_iteration,
            "size": len(packet_bytes),
        }
        if review_inputs is not None:
            compiled["review_inputs"] = review_inputs
            compiled["seal"] = seal
        if lane is not None:
            compiled["lane"] = lane["id"]
            compiled["lane_index"] = lane_index
        return compiled

    def _compile_stage_packets(
        self,
        workflow: dict[str, Any],
        stage: dict[str, Any],
        state: dict[str, Any],
        run_dir: Path,
        prior_findings: list[dict[str, Any]],
        carried_findings: list[dict[str, Any]] | None = None,
        iteration: int | None = None,
        advisory_findings: list[dict[str, Any]] | None = None,
        earlier_findings: list[dict[str, Any]] | None = None,
        seal: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Compile a stage's packet and, for a fan-out stage, its lane packets.

        The parent packet is the stage's own record — the one the run's state,
        replay, and result binding key on. A fan-out stage additionally gets
        one packet per workflow-defined lane, compiled here in canonical lane
        order so that lane ids, lane ordering, lane packet bytes, and lane
        hashes are all fixed before any agent is launched.
        """
        packet = self._compile_packet(
            workflow, stage, state, run_dir, prior_findings, carried_findings,
            iteration=iteration, advisory_findings=advisory_findings,
            earlier_findings=earlier_findings, seal=seal,
        )
        packet["lanes"] = [
            self._compile_packet(
                workflow, stage, state, run_dir, prior_findings,
                carried_findings,
                iteration=packet["iteration"], lane=lane, lane_index=index,
                advisory_findings=advisory_findings,
            )
            for index, lane in enumerate(_stage_lanes(stage))
        ]
        return packet

    def _packet_writes(self, packet: dict[str, Any]) -> list[tuple[Path, bytes]]:
        """The packet files a transition must store, parent first."""
        writes = [(packet["path"], packet["bytes"])] + [
            (lane["path"], lane["bytes"]) for lane in packet.get("lanes", [])
        ]
        if "seal" in packet:
            writes.append((
                self.repo_root / packet["review_inputs"]["path"],
                _canonical_json_bytes(packet["seal"]),
            ))
        if LOOKAHEAD in packet:
            ahead = packet[LOOKAHEAD]
            writes.append((self.repo_root / ahead["path"], ahead["bytes"]))
        return writes

    def _stage_packet(
        self, state: dict[str, Any], packet: dict[str, Any]
    ) -> None:
        """Record a compiled packet in a state dict, persisting nothing."""
        record = {
            "stage": packet["stage"],
            "iteration": packet["iteration"],
            "hash": packet["hash"],
            "path": str(packet["path"].relative_to(self.repo_root)),
        }
        if "review_inputs" in packet:
            record["review_inputs"] = packet["review_inputs"]
        if LOOKAHEAD in packet:
            record[LOOKAHEAD] = {
                key: packet[LOOKAHEAD][key] for key in ("stage", "hash", "path")}
        early = _early_result(state["packet_hashes"], record)
        if early is not None:
            record["early_result"] = packet["early_result"] = early
        if packet.get("lanes"):
            record["lanes"] = [
                {
                    "lane": lane["lane"],
                    "index": lane["lane_index"],
                    "hash": lane["hash"],
                    "path": str(lane["path"].relative_to(self.repo_root)),
                }
                for lane in packet["lanes"]
            ]
        state["packet_hashes"].append(record)
        # Increment global iteration
        state["iteration"] += 1
        # Increment stage iteration
        stage_id = packet["stage"]
        state["stage_iterations"][stage_id] = (
            state["stage_iterations"].get(stage_id, 0) + 1
        )

    def _emit_packet_event(self, run_id: str, packet: dict[str, Any]) -> None:
        self._emit_event(run_id, {
            "event": "packet",
            "stage": packet["stage"],
            "iteration": packet["iteration"],
            "hash": packet["hash"],
            "size": packet["size"],
            "timestamp": _utc_timestamp(),
        })

    def _emit_result_event(
        self, run_id: str, stage: dict[str, Any],
        result: dict[str, Any], transition: str, facts: dict[str, Any],
    ) -> None:
        """Record the result, and what the stage cost where anything knows it.

        `elapsed_seconds` runs from the packet to this result, so for a gate it
        is the gate's own time and for a worker the whole dispatch;
        `engine_seconds` is this advance alone.
        """
        iteration = result["iteration"]
        issued = next((
            _event_seconds(event) for event in reversed(self._events(run_id))
            if event.get("event") == "packet"
            and event.get("stage") == stage["id"]
            and event.get("iteration") == iteration), None)
        event = {
            "event": "result",
            "stage": stage["id"],
            "iteration": iteration,
            "disposition": result["disposition"],
            "transition": transition,
            "engine_seconds": round(time.monotonic() - facts["started"], 1),
            "timestamp": _utc_timestamp(),
        }
        if issued is not None:
            event["elapsed_seconds"] = max(0, int(time.time() - issued))
        for key in ("usage", "via", "reason"):
            if facts[key]:
                event[key] = facts[key]
        self._emit_event(run_id, event)

    def _events(self, run_id: str) -> list[dict[str, Any]]:
        """The run's events that can be read; none of them is evidence."""
        path = self.run_dir(run_id) / "events.jsonl"
        events = []
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeError):
            return []
        for line in lines:
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if isinstance(event, dict):
                events.append(event)
        return events

    def usage(self, run_id: str) -> dict[str, Any]:
        """What each stage of a run cost, from its packets and its events."""
        state = self.load_state(run_id)
        # Older engines wrote result events without an iteration; the nth
        # result of a stage answers its nth packet.
        answered: dict[tuple[Any, Any], dict[str, Any]] = {}
        seen: dict[Any, int] = {}
        for event in self._events(run_id):
            if event.get("event") != "result":
                continue
            name = event.get("stage")
            answered[(name, event.get("iteration", seen.get(name, 0)))] = event
            seen[name] = seen.get(name, 0) + 1
        rows: dict[str, dict[str, Any]] = {}
        for record in state["packet_hashes"]:
            row = rows.setdefault(record["stage"], {
                "stage": record["stage"], "runs": 0, "ai": True,
                "models": [], "packet_bytes": 0,
            })
            row["runs"] += 1
            for entry in [record, *record.get("lanes", [])]:
                try:
                    payload = (self.repo_root / entry["path"]).read_bytes()
                except OSError:
                    continue
                row["packet_bytes"] += len(payload)
                if f"\nEXECUTION: {PROGRAM}\n".encode() in payload[:4096]:
                    row["ai"] = False
            event = answered.get((record["stage"], record["iteration"]), {})
            stated = event.get("usage")
            stated = stated if isinstance(stated, dict) else {}
            model = stated.get("model")
            if model and model not in row["models"]:
                row["models"].append(model)
            for key, value in (
                *((key, stated.get(key)) for key in (*USAGE_COUNTS, "seconds")),
                ("elapsed_seconds", event.get("elapsed_seconds")),
                ("engine_seconds", event.get("engine_seconds")),
            ):
                if type(value) in (int, float):
                    row[key] = round(row.get(key, 0) + value, 1)
        stages = list(rows.values())
        totals: dict[str, Any] = {
            "ai_dispatches": sum(row["runs"] for row in stages if row["ai"]),
            "gate_runs": sum(row["runs"] for row in stages if not row["ai"]),
        }
        for key in ("packet_bytes", *USAGE_COUNTS, "seconds",
                    "elapsed_seconds", "engine_seconds"):
            values = [row[key] for row in stages if key in row]
            if values:
                totals[key] = round(sum(values), 1)
        return {"run_id": run_id, "stages": stages, "totals": totals}

    # --- Internal: result handling ---

    def _review_inputs(self, workflow, stage, state):
        """Compute declared review evidence from the tree; only tpt may seal."""
        command = _substitute_args(stage["review_input_command"],
                                   _gate_substitutions(workflow, state), quote=True)
        # The proper-study research seal repeats the gate's library and
        # Catena checks. Give it the same budget on dispatch and recheck.
        timeout = GATE_TIMEOUT_SECONDS if stage["id"] == "research-review" else 600
        try:
            proc = _run_gate_command(command, self.repo_root, timeout=timeout)
            if proc.returncode:
                raise ValueError(self._portable_output(proc.stderr or proc.stdout))
            value = json.loads(proc.stdout)
            if not isinstance(value, dict) or not value:
                raise ValueError("review input command must return a nonempty JSON object")
            return value
        except (OSError, ValueError, subprocess.TimeoutExpired) as error:
            raise WorkflowError(f"{stage['id']}: cannot seal review inputs: {error}") from error

    def _seal_reference(
        self, run_id: str, stage_id: str, iteration: int, seal: dict[str, Any],
    ) -> dict[str, Any]:
        """What a packet, its record and its result carry in place of a seal."""
        files = seal.get("files")
        return {
            "files": len(files) if isinstance(files, dict) else 0,
            "path": self._seal_path(run_id, stage_id, iteration),
            "sha256": _seal_digest(seal),
        }

    def _seal_path(self, run_id: str, stage_id: str, iteration: int) -> str:
        path = self.run_dir(run_id) / "seals" / f"{stage_id}-{iteration:04d}.json"
        return path.relative_to(self.repo_root).as_posix()

    def _read_seal(
        self, run_id: str, stage_id: str, iteration: int,
        reference: dict[str, Any],
    ) -> dict[str, Any]:
        """The stored seal a reference names, or fail closed."""
        expected = self._seal_path(run_id, stage_id, iteration)
        path = self.repo_root / expected
        if reference.get("path") != expected or path.is_symlink() \
                or path.parent.is_symlink() or not path.is_file():
            raise WorkflowError(
                f"run {run_id}: the seal of {stage_id} iteration {iteration} "
                f"is missing or not where its packet says"
            )
        if hashlib.sha256(path.read_bytes()).hexdigest() \
                != reference.get("sha256"):
            raise WorkflowError(
                f"run {run_id}: the seal of {stage_id} iteration {iteration} "
                f"no longer matches its recorded hash"
            )
        return _read_json(path)

    def _accepted_reviews(
        self, workflow: dict[str, Any], state: dict[str, Any],
        stage: dict[str, Any], count: int,
    ) -> dict[str, dict[str, Any]]:
        """The packets of the sealed reviews before `stage` that then stood.

        `count` is how many of the run's results to look back over; a review
        stands when the last of them that is its own is a PASS.
        """
        earlier = set()
        for other in workflow["stages"]:
            if other["id"] == stage["id"]:
                break
            if other.get(SEALED):
                earlier.add(other["id"])
        standing: dict[str, dict[str, Any]] = {}
        # The nth result answers the nth packet.
        for result, packet in zip(state["result_hashes"][:count],
                                  state["packet_hashes"]):
            if result["stage"] in earlier:
                if result["disposition"] == PASS:
                    standing[result["stage"]] = packet
                else:
                    standing.pop(result["stage"], None)
        return standing

    def _superseded_reviews(
        self, workflow: dict[str, Any], state: dict[str, Any],
        stage: dict[str, Any],
    ) -> list[str]:
        """The reviews before `stage` that stood otherwise at its last result."""
        results = state["result_hashes"]
        last = max(index for index, entry in enumerate(results)
                   if entry["stage"] == stage["id"])
        then, now = (
            {sid: packet["review_inputs"]["sha256"] for sid, packet
             in self._accepted_reviews(workflow, state, stage, count).items()}
            for count in (last, len(results)))
        return [other["id"] for other in workflow["stages"]
                if then.get(other["id"]) != now.get(other["id"])]

    def _seal_scope(
        self, workflow: dict[str, Any], state: dict[str, Any],
        stage: dict[str, Any], reference: dict[str, Any],
        seal: dict[str, Any],
    ) -> list[str] | None:
        """What moved between what this review last judged and this packet.

        Both sides are the review's own seal and the seals of the reviews
        before it that stood at the time, all as dispatched and stored, so an
        edit made while the last reviewer was reading is still named. None on
        the first round.
        """
        if not stage.get("review_scope"):
            return None
        results = state["result_hashes"]
        last = max((index for index, entry in enumerate(results)
                    if entry["stage"] == stage["id"]), default=None)
        if last is None:
            return None
        run_id = state["run_id"]
        judged = state["packet_hashes"][last]

        def read(packet: dict[str, Any]) -> dict[str, Any]:
            return self._read_seal(run_id, packet["stage"],
                                   packet["iteration"], packet["review_inputs"])

        def digests(own: dict[str, Any], count: int) -> dict[str, set[str]]:
            seen: dict[str, set[str]] = {}
            upstream = self._accepted_reviews(workflow, state, stage, count)
            for evidence in [own, *map(read, upstream.values())]:
                for name, digest in _seal_files(evidence).items():
                    seen.setdefault(name, set()).add(digest)
            return seen

        before = read(judged)
        then, now = digests(before, last), digests(seal, len(results))
        root = state.get("document_root") or ""
        moved = sorted(
            name[len(root) + 1:] if root and name.startswith(root + "/")
            else name
            for name in set(then) | set(now) if then.get(name) != now.get(name)
        )
        if not moved and judged["review_inputs"]["sha256"] != reference["sha256"]:
            # Something other than a file moved; name the part of the seal.
            moved = sorted(key for key in set(before) | set(seal)
                           if before.get(key) != seal.get(key))
        return moved

    def _stale_reviews(self, workflow, state, review_input_stages=None,
                       first=False):
        """The sealed reviews that no longer hold.

        Either their accepted inputs are no longer the tree's, or a review
        before them, on which they rested, was accepted anew since.

        A gate asks for the first only: each is reviewed again before the next
        is looked at, and naming all of them every time would count the later
        ones as refused again.
        """
        latest = {record["stage"]: record for record in state["result_hashes"]}
        findings = []
        stages = workflow["stages"]
        if review_input_stages is not None:
            by_id = {other["id"]: other for other in stages}
            stages = [by_id[sid] for sid in review_input_stages]
        for other in stages:
            if not other.get(SEALED):
                continue
            if first and findings:
                break
            finding = {
                "id": "STALE-" + other["id"].upper(), "severity": "blocking",
                "check": "review-inputs", "location": other["id"],
                "repair_target": other["review_input_repair_target"],
            }
            try:
                current = self._review_inputs(workflow, other, state)
            except WorkflowError as error:
                # Nothing can be reviewed until its owner repairs it.
                findings.append({
                    **finding, "problem": str(error),
                    "required_result": "Repair the owning deliverable so that its review inputs can be sealed.",
                })
                continue
            record = latest.get(other["id"])
            try:
                if not record or record["disposition"] != PASS:
                    raise WorkflowError("no accepted review")
                path = self.repo_root / record["path"]
                if hashlib.sha256(path.read_bytes()).hexdigest() != record["hash"]:
                    raise WorkflowError("recorded review result hash changed")
                accepted = _read_json(path).get("review_inputs") or {}
                if accepted.get("sha256") != _seal_digest(current):
                    detail = "current input bytes differ from the accepted review"
                else:
                    superseded = self._superseded_reviews(workflow, state, other)
                    if not superseded:
                        continue
                    detail = (f"it rested on what {', '.join(superseded)} "
                              f"accepted, which has since been accepted anew")
            except (OSError, WorkflowError) as error:
                detail = str(error)
            findings.append({
                **finding, STALE_REVIEW: other["id"], "problem": detail,
                "required_result": "A new independent review of the current bytes.",
            })
        return findings

    def _load_and_validate_result(
        self,
        result_path: str,
        stage: dict[str, Any],
        state: dict[str, Any],
    ) -> dict[str, Any]:
        """Load a submitted result and check it, writing nothing.

        A submission is checked before any of it is kept: an unreadable file,
        malformed JSON, a shape the stage's schema refuses, and a result naming
        another packet all fail here, with the run untouched. Only a result the
        engine has accepted is ever written into the run's history, so a
        refused one cannot become the stage's result, alter a recorded hash, or
        reach a later replay.
        """
        result = self._read_result_file(result_path)
        schema = self.load_schema(self.schema_name_for(stage))
        _validate_result(result, schema, stage["type"])
        self._verify_result_answers_packet(result, stage, state)
        if stage.get(SEALED):
            if "review_inputs" in result:
                raise WorkflowError("review_inputs is reserved for engine-owned evidence")
            if any(STALE_REVIEW in finding for finding in result["findings"]):
                raise WorkflowError(f"{STALE_REVIEW} is reserved for the engine's own findings")
            sealed = _current_packet(state, stage["id"])["review_inputs"]
            result["review_inputs"] = sealed
            if result["disposition"] == PASS:
                self._withdraw_moved_pass(stage, state, result, sealed)
        return result

    def _withdraw_moved_pass(
        self, stage: dict[str, Any], state: dict[str, Any],
        result: dict[str, Any], sealed: dict[str, Any],
    ) -> None:
        """A PASS on inputs that moved while they were read is not a PASS.

        The review runs again; only when its inputs can no longer be sealed
        does the run go to their owner. Findings the reviewer did raise stand
        whatever moved, so CHANGES_REQUIRED never comes here.
        """
        finding = {
            "id": "STALE-" + stage["id"].upper(), "severity": "blocking",
            "location": stage["id"],
            "repair_target": stage["review_input_repair_target"],
        }
        try:
            current = self._review_inputs(
                self.load_bound_workflow(state), stage, state)
        except WorkflowError as error:
            finding.update({
                "problem": str(error),
                "required_result": "Repair the owning deliverable so that its review inputs can be sealed.",
                "out_of_scope_reason": "The engine could not seal the inputs when the verdict arrived.",
            })
        else:
            if _seal_digest(current) == sealed["sha256"]:
                return
            finding.update({
                STALE_REVIEW: stage["id"],
                "problem": "Review inputs changed after this review packet was dispatched.",
                "required_result": "A new independent review of the current bytes.",
            })
        result["disposition"] = CHANGES_REQUIRED
        result["findings"].append(finding)

    def _verify_result_answers_packet(
        self, result: dict[str, Any], stage: dict[str, Any],
        state: dict[str, Any],
    ) -> None:
        """A result must name the packet it answers.

        Without this the engine cannot tell a fresh result from the previous
        one resubmitted, from a result produced for a different stage, or from
        one written before the run advanced. Each of those would let a driver
        move the run without any worker doing the stage's work.
        """
        packet = _current_packet(state, stage["id"])
        declared_stage = result.get("stage")
        declared_iteration = result.get("iteration")
        if declared_stage != stage["id"]:
            raise WorkflowError(
                f"result declares stage {declared_stage!r}; the run is waiting "
                f"for stage {stage['id']!r} iteration {packet['iteration']}"
            )
        if declared_iteration != packet["iteration"]:
            raise WorkflowError(
                f"result declares iteration {declared_iteration!r} of stage "
                f"{stage['id']}; the emitted packet is iteration "
                f"{packet['iteration']}. A result must answer the packet the "
                f"engine last emitted."
            )

    def _load_and_validate_lane_results(
        self,
        submissions: list[tuple[str, str]],
        stage: dict[str, Any],
        state: dict[str, Any],
    ) -> list[tuple[dict[str, Any], dict[str, Any]]]:
        """Load one result per workflow-defined lane, writing nothing.

        Fail-closed in every direction the host could otherwise decide: an
        undeclared lane, a second result for a lane already answered, a result
        whose body names another lane than the flag that carried it, a result
        naming a lane packet hash the run did not emit, and a missing required
        lane are all refused here, with the run untouched. The controller does
        not get to judge whether a missing lane was good enough.

        The returned list is in canonical lane order, never submission order.
        """
        lanes = _stage_lanes(stage)
        declared = {lane["id"]: lane for lane in lanes}
        packet = _current_packet(state, stage["id"])
        emitted = {
            entry["lane"]: entry for entry in packet.get("lanes", [])
        }
        schema = self.load_schema(self.schema_name_for(stage))
        seen: dict[str, dict[str, Any]] = {}

        for lane_id, path_text in submissions:
            if lane_id not in declared:
                raise WorkflowError(
                    f"stage {stage['id']} declares no lane {lane_id!r}; its "
                    f"lanes are: {', '.join(sorted(declared))}. A host may "
                    f"not add a lane the workflow did not define."
                )
            if lane_id in seen:
                raise WorkflowError(
                    f"lane {lane_id} of stage {stage['id']} was submitted "
                    f"more than once"
                )
            body = self._read_result_file(path_text)
            _validate_result(body, schema, stage["type"])
            self._verify_result_answers_packet(body, stage, state)
            if body.get("lane") != lane_id:
                raise WorkflowError(
                    f"result submitted for lane {lane_id!r} declares lane "
                    f"{body.get('lane')!r}; a lane result must name its own "
                    f"lane"
                )
            expected = emitted[lane_id]["hash"]
            if body.get("lane_packet_hash") != expected:
                raise WorkflowError(
                    f"lane {lane_id} of stage {stage['id']} declares packet "
                    f"hash {body.get('lane_packet_hash')!r}; the emitted lane "
                    f"packet is {expected}. A lane result must answer the lane "
                    f"packet the engine emitted."
                )
            seen[lane_id] = body

        missing = [lane["id"] for lane in lanes if lane["id"] not in seen]
        if missing:
            raise WorkflowError(
                f"stage {stage['id']} cannot complete: no result for lane(s) "
                f"{', '.join(missing)}. Every workflow-defined lane is "
                f"required."
            )
        return [(lane, seen[lane["id"]]) for lane in lanes]

    def _join_lane_results(
        self,
        stage: dict[str, Any],
        state: dict[str, Any],
        ordered: list[tuple[dict[str, Any], dict[str, Any]]],
    ) -> dict[str, Any]:
        """The strict-union join: tpt's own reduction over the lane results.

        The parent controller is never asked to summarize several lane results
        into the next prompt, because a summary is guidance and guidance is the
        engine's. Each lane's structured findings are preserved verbatim under
        its lane identity, in canonical lane order, and the disposition is the
        worst any lane returned. Nothing here reads completion order, so lanes
        finishing C, A, D, B join exactly as A, B, C, D.
        """
        packet = _current_packet(state, stage["id"])
        emitted = {entry["lane"]: entry for entry in packet.get("lanes", [])}
        findings: list[dict[str, Any]] = []
        observations: list[dict[str, Any]] = []
        records: list[dict[str, Any]] = []
        parts: list[str] = []
        worst = PASS

        for index, (lane, body) in enumerate(ordered):
            disposition = body.get("disposition", "")
            if _DISPOSITION_RANK.get(disposition, 0) > \
                    _DISPOSITION_RANK.get(worst, 0):
                worst = disposition
            parts.append(f"{lane['id']}={disposition}")
            for finding in body.get("findings", []) or []:
                tagged = dict(finding)
                tagged["lane"] = lane["id"]
                findings.append(tagged)
            for observation in body.get("observations", []) or []:
                noted = dict(observation)
                noted["lane"] = lane["id"]
                observations.append(noted)
            records.append({
                "lane": lane["id"],
                "index": index,
                "disposition": disposition,
                "packet_hash": emitted[lane["id"]]["hash"],
                "result_hash": hashlib.sha256(
                    _result_bytes(body)
                ).hexdigest(),
            })

        return {
            "stage": stage["id"],
            "iteration": packet["iteration"],
            "disposition": worst,
            "summary": (
                f"{STRICT_UNION} join of {len(ordered)} workflow-defined "
                f"lanes: " + ", ".join(parts)
            ),
            "findings": findings,
            "observations": observations,
            "lanes": records,
        }

    def _prepare_lane_results(
        self,
        state: dict[str, Any],
        stage: dict[str, Any],
        ordered: list[tuple[dict[str, Any], dict[str, Any]]],
    ) -> list[tuple[Path, bytes]]:
        """Record each lane result under its lane identity; return its file.

        Keyed by lane, never by arrival: the file name and the state record
        both carry the lane id and its canonical index, so an auditor can read
        which lane produced which bytes without knowing when it finished.
        """
        if not ordered:
            return []
        stage_iter = _current_packet(state, stage["id"])["iteration"]
        run_dir = self.run_dir(state["run_id"])
        writes: list[tuple[Path, bytes]] = []
        records: list[dict[str, Any]] = []
        for index, (lane, body) in enumerate(ordered):
            dest = (
                run_dir / "results"
                / f"{stage['id']}-{stage_iter:04d}"
                  f"-lane-{index:02d}-{lane['id']}.json"
            )
            payload = _result_bytes(body)
            writes.append((dest, payload))
            records.append({
                "lane": lane["id"],
                "index": index,
                "hash": hashlib.sha256(payload).hexdigest(),
                "path": str(dest.relative_to(self.repo_root)),
                "disposition": body.get("disposition", ""),
            })
        state["result_hashes"][-1]["lanes"] = records
        return writes

    def _read_result_file(self, result_path: str) -> dict[str, Any]:
        """Read one submitted result file as a JSON object, or fail closed."""
        path = Path(result_path)
        if not path.is_file():
            raise WorkflowError(f"result file not found: {result_path}")
        try:
            body = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise WorkflowError(
                f"result is not valid JSON: {error}"
            ) from error
        except OSError as error:
            raise WorkflowError(
                f"result cannot be read: {error}"
            ) from error
        if not isinstance(body, dict):
            raise WorkflowError(
                f"result must be a JSON object, not {type(body).__name__}"
            )
        return body

    def _prepare_result(
        self, state: dict[str, Any],
        result: dict[str, Any], stage: dict[str, Any],
    ) -> tuple[Path, bytes]:
        """Record an accepted result in a state dict; return the file to write.

        The bytes recorded and the bytes hashed are the same bytes, and they
        are the result as submitted: nothing the engine derives afterwards is
        folded back into the run's copy of what a worker returned.
        """
        stage_iter = _current_packet(state, stage["id"])["iteration"]
        dest = (self.run_dir(state["run_id"]) / "results"
                / f"{stage['id']}-{stage_iter:04d}.json")
        payload = _result_bytes(result)
        state["result_hashes"].append({
            "stage": stage["id"],
            "iteration": stage_iter,
            "hash": hashlib.sha256(payload).hexdigest(),
            "path": str(dest.relative_to(self.repo_root)),
            "disposition": result.get("disposition", ""),
        })
        self._record_escalations(state, stage, result, stage_iter)
        return dest, payload

    @staticmethod
    def _record_escalations(
        state: dict[str, Any], stage: dict[str, Any],
        result: dict[str, Any], stage_iter: int,
    ) -> None:
        """Carry an unrepairable defect out of the run instead of losing it.

        An evaluator that finds a contradiction in repository guidance has
        nowhere to send it: no stage of this workflow may write `guidance/`,
        and neither blocking nor advisory is true of it. Blocking would end a
        run whose document is correct; advisory is where it went, and it was
        restated in every iteration of one real run and acted on in none,
        because nothing outlives the run to act on.

        So the run keeps a ledger. Escalations are held by `(stage, id)`, the
        latest restatement of each replacing the one before it — a lane that
        re-reports the same defect every iteration has not found a new one —
        and sorted, so the ledger is a function of what was found and not of
        when. It survives into `status`, into the terminal message, and into
        the state file an operator reads afterwards.
        """
        raised = [finding for finding in result.get("findings", []) or []
                  if finding.get("severity") == ESCALATION]
        if not raised:
            return
        ledger = {
            (entry["stage"], entry["finding"]["id"]): entry
            for entry in state.setdefault("escalations", [])
        }
        for finding in raised:
            key = (stage["id"], str(finding.get("id", "(unidentified)")))
            ledger[key] = {
                "stage": stage["id"],
                "iteration": stage_iter,
                "escalated_to": finding.get("escalated_to", ""),
                "finding": finding,
            }
        state["escalations"] = [ledger[key] for key in sorted(ledger)]

    # --- Internal: transitions ---

    def _determine_transition(
        self,
        workflow: dict[str, Any],
        stage: dict[str, Any],
        result: dict[str, Any],
        state: dict[str, Any],
    ) -> tuple[str, str | None, str | None]:
        """Refuse a verdict that contradicts itself or the run, then route it.

        Returns what `_route` returns. Only the counters in the state passed
        here are mutated, and that state is the caller's uncommitted copy.
        """
        # Read before the update below resets it: an evaluator's own result
        # clears its baseline.
        if stage.get(SEALED):
            packet = _current_packet(state, stage["id"])
            reference = packet["review_inputs"]
            scope_judged = self._seal_scope(
                workflow, state, stage, reference,
                self._read_seal(state["run_id"], stage["id"],
                                packet["iteration"], reference),
            )
        else:
            scope_judged = self._review_scope(state, stage)
        # On every result, because the edits that become the next evaluation's
        # scope are made by the revision stages.
        self._update_review_scope(workflow, state, stage)
        # Accepting a defect binds every later evaluation of the same stage,
        # so the ids accumulate; a later round need not restate them.
        accepted_now = sorted(
            str(finding.get("id", ""))
            for finding in result.get("findings", []) or []
            if isinstance(finding, dict)
            and finding.get("severity") == ACCEPTED_SEVERITY
            and str(finding.get("id", ""))
        )
        if accepted_now:
            held = state.setdefault("accepted_ids", {}).setdefault(
                stage["id"], []
            )
            held[:] = sorted(set(held) | set(accepted_now))
        disposition = result.get("disposition", "")

        if stage["type"] in (LINEAR, BOUNDED_REVISION):
            if disposition not in (PASS, BLOCKED):
                kind = "linear" if stage["type"] == LINEAR else "revision"
                raise WorkflowError(
                    f"{kind} stage {stage['id']} requires disposition PASS or "
                    f"BLOCKED, got {disposition}"
                )
        elif stage["type"] == EVALUATOR:
            standing = sorted(
                str(finding.get("id", "(unidentified)"))
                for finding in result.get("findings", []) or []
                if finding.get("severity") == "blocking"
            )
            if disposition == PASS and standing:
                # It would pass here and fail the acceptance audit, where no
                # revision path re-enters this evaluator.
                raise WorkflowError(
                    f"evaluator {stage['id']} returned {PASS} while its "
                    f"own findings still stand as blocking: "
                    f"{', '.join(standing)}. Resolve them, or return "
                    f"{CHANGES_REQUIRED}."
                )
            if disposition == CHANGES_REQUIRED:
                if not standing:
                    raise WorkflowError(
                        f"evaluator {stage['id']} returned "
                        f"{CHANGES_REQUIRED} with no blocking finding; asking "
                        f"for a change while naming none spends an iteration "
                        f"dispatching a worker with nothing to read, and on a "
                        f"stage that routes by owner it names no owner either"
                    )
                self._check_accepted_not_reraised(state, stage, result)
                self._check_review_scope(state, stage, result, scope_judged)
            elif disposition not in (PASS, BLOCKED):
                raise WorkflowError(
                    f"evaluator {stage['id']} returned invalid disposition: "
                    f"{disposition}"
                )
        elif stage["type"] == GATE:
            if disposition not in (PASS, FAIL):
                raise WorkflowError(
                    f"gate {stage['id']} returned invalid disposition: "
                    f"{disposition}"
                )
        else:
            raise WorkflowError(f"unknown stage type: {stage['type']}")
        return self._route(workflow, stage, result, state)

    @staticmethod
    def _review_entry(
        workflow: dict[str, Any], stage: dict[str, Any], review: str,
    ) -> str:
        """Where the run goes to have `review` done again.

        The gate that leads to it, if there is one: what that gate makes for
        the reviewer, such as the converted page, came from the old inputs.
        """
        return next((
            other["id"] for other in workflow["stages"]
            if other["type"] == GATE and other["id"] != stage["id"]
            and other["pass_transition"] == review), review)

    @staticmethod
    def _review_return(
        workflow: dict[str, Any], gate: str, review: str,
    ) -> str:
        """The gate a repeated `review` returns to, when `gate` sent it.

        The first after it that verifies it: every program stage between that
        one and `gate` worked from the bytes the old review accepted.
        """
        ids = [stage["id"] for stage in workflow["stages"]]
        return next((
            stage["id"] for stage in workflow["stages"][ids.index(review) + 1:]
            if stage.get("verify_review_inputs")
            and review in stage.get("review_input_stages", ids)), gate)

    def _route(
        self, workflow: dict[str, Any], stage: dict[str, Any],
        result: dict[str, Any], state: dict[str, Any],
    ) -> tuple[str, str | None, str | None]:
        """Where a valid result sends the run, charging the budgets it spends.

        Returns the next stage id, why the run is BLOCKED if it is, and what
        makes the move other than the stage's declared one. The replay audit
        calls this too, over the recorded results.
        """
        sid = stage["id"]
        disposition = result["disposition"]
        if stage["type"] in (LINEAR, BOUNDED_REVISION):
            if disposition == BLOCKED:
                return BLOCKED, (
                    f"worker at stage {sid} returned BLOCKED: "
                    f"{result.get('summary', '(no summary)')}"
                ), None
            self._record_repair_outcomes(state, stage, result)
            return stage["next"], None, None
        returns = state.setdefault("review_returns", {})
        if disposition == PASS:
            self._clear_failures(state, stage)
            gate = returns.pop(sid, None)
            if gate is not None:
                return gate, None, "returned-to-gate"
            return stage["pass_transition"], None, None
        if disposition == BLOCKED:
            return BLOCKED, None, None
        moved = _stale_review(result)
        if moved is not None:
            spent = self._moved_budget_spent(state, stage, moved)
            if spent:
                return BLOCKED, spent, None
            entry = self._review_entry(workflow, stage, moved)
            if stage["type"] == GATE:
                returns[moved] = self._review_return(workflow, sid, moved)
                return entry, None, "stale-review"
            return entry, None, "inputs-moved"
        # A repair changes what the gate asked about, so the review it sent
        # the run to follows its ordinary path from here.
        returns.pop(stage["pass_transition"] if stage["type"] == GATE else sid,
                    None)
        spent = self._failure_budget_spent(state, stage, result)
        if spent:
            return BLOCKED, spent, None
        route = _repair_route(stage, result)
        return (route["transition"] if route is not None
                else stage["fail_transition"]), None, None

    @staticmethod
    def _moved_budget_spent(
        state: dict[str, Any], stage: dict[str, Any], review: str,
    ) -> str | None:
        """Bound how often one review's inputs may move under one stage.

        Kept apart from the failure budgets: nothing was judged, so nothing
        failed to converge.
        """
        counts = state.setdefault("stage_moved", {}).setdefault(stage["id"], {})
        counts[review] = counts.get(review, 0) + 1
        if counts[review] < stage["max_iterations"]:
            return None
        return (
            f"the inputs of {review} moved {counts[review]} times before "
            f"{stage['id']} could rest on a review of them. Something outside "
            f"the run is writing those files: its seals under the run "
            f"directory say which. Stop that, and seed a fresh run."
        )

    @staticmethod
    def _transition_record(
        stage: dict[str, Any], target: str, disposition: str,
        reason: str | None, via: list[dict[str, Any]],
    ) -> dict[str, Any]:
        record: dict[str, Any] = {
            "from": stage["id"], "to": target, "disposition": disposition,
        }
        if reason:
            record["reason"] = reason
        if via:
            record["via"] = via
        return record

    def _resolve_successor(
        self, run_id: str, workflow: dict[str, Any], state: dict[str, Any],
        source: dict[str, Any], result: dict[str, Any], target: str,
        seal_digest: Callable[[dict[str, Any]], str | None],
    ) -> tuple[str, list[dict[str, Any]]]:
        """Pass over the stages that have nothing to do; name each and why.

        A linear stage may declare that it is skipped when it has passed
        before and no finding is addressed to it. A sealed review is not
        dispatched again when its evidence, and the evidence the reviews
        before it accepted, are what they were at its last PASS. The result
        is already in `state`, and the audit asks the same question with the
        recorded seals.
        """
        via: list[dict[str, Any]] = []
        results = state["result_hashes"]
        while target not in (ACCEPTED, BLOCKED):
            stage = self._get_stage(workflow, target)
            if any(step["stage"] == target for step in via):
                raise WorkflowError(
                    f"run {run_id}: {target} was passed over and reached "
                    f"again with no stage dispatched between"
                )
            if stage.get(SKIP_WHEN_UNADDRESSED):
                prior = ([] if via
                         else self._extract_prior_findings(result, source))
                if (not prior
                        and any(entry["stage"] == target
                                and entry["disposition"] == PASS
                                for entry in results)
                        and not self._carried_findings(
                            run_id, workflow, state, stage, prior,
                            fresh=result)):
                    via.append({"stage": target, "action": "skipped"})
                    target = stage["next"]
                    continue
            if stage.get(SEALED):
                digest = seal_digest(stage)
                last = max((index for index, entry in enumerate(results)
                            if entry["stage"] == target), default=None)
                if last is not None and results[last]["disposition"] == PASS:
                    packet = state["packet_hashes"][last]
                    if (digest == packet["review_inputs"]["sha256"]
                            and not self._superseded_reviews(
                                workflow, state, stage)):
                        via.append({
                            "stage": target, "action": "reused",
                            "iteration": packet["iteration"],
                            "sha256": digest,
                        })
                        target = (state.setdefault("review_returns", {})
                                  .pop(target, None)
                                  or stage["pass_transition"])
                        continue
            break
        return target, via

    @staticmethod
    def _record_forwarding(
        state: dict[str, Any], source: dict[str, Any], target: str,
        prior: list[dict[str, Any]],
    ) -> None:
        """Remember whose findings `target` was handed, for its repair report."""
        ids = sorted({str(finding.get("id", "(unidentified)"))
                      for finding in prior
                      if finding.get("severity") == "blocking"})
        for key, value in (("findings_forwarded_by", source["id"]),
                           ("findings_forwarded_ids", ids)):
            held = state.setdefault(key, {})
            if ids:
                held[target] = value
            else:
                held.pop(target, None)

    def _verify_final_acceptance(
        self, workflow: dict[str, Any], stage: dict[str, Any],
        state: dict[str, Any],
    ) -> None:
        """The conditions tpt checks itself before a run may become ACCEPTED.

        Acceptance is the one transition no agent may attest. A worker's PASS
        says that a stage's own work was done; whether the run as a whole may
        be accepted is a question about the run's recorded state, and tpt
        answers it from that state rather than from a summary. Judgment stays
        where judgment belongs, in the evaluator stages upstream; what is
        machine-checkable is checked here.

        A gate whose commands fail takes its `fail_transition`, which is a
        bounded revision path. Reaching acceptance with a run whose own record
        contradicts it is not repairable by revision, so it fails closed.
        """
        problems: list[str] = [finding["id"] + ": " + finding["problem"]
                               for finding in self._stale_reviews(workflow, state)]
        if stage["type"] != GATE:
            problems.append(
                f"stage {stage['id']} is a {stage['type']} stage; only a "
                f"program gate may accept a run"
            )

        latest: dict[str, dict[str, Any]] = {}
        for entry in state["result_hashes"]:
            latest[entry["stage"]] = entry

        acting = set()
        for other in workflow["stages"]:
            if other["id"] == stage["id"]:
                continue
            if other["type"] not in (EVALUATOR, GATE):
                continue
            entry = latest.get(other["id"])
            if other.get(REQUIRED_FOR_ACCEPTANCE) is False:
                acting.add(other["id"])
                if entry is not None:
                    continue
            if entry is None:
                problems.append(
                    f"{other['id']} has produced no result; a required check "
                    f"has not run"
                )
            elif entry["disposition"] != PASS:
                problems.append(
                    f"{other['id']} last recorded {entry['disposition']}, "
                    f"not {PASS}"
                )

        for entry in state["result_hashes"]:
            path = self.repo_root / entry["path"]
            if not path.is_file():
                problems.append(f"recorded result {entry['path']} is missing")
                continue
            recorded = path.read_bytes()
            if hashlib.sha256(recorded).hexdigest() != entry["hash"]:
                problems.append(
                    f"recorded result {entry['path']} no longer matches its "
                    f"recorded hash"
                )
                continue
            if entry is not latest.get(entry["stage"]):
                continue
            if entry["stage"] in acting | {stage["id"]}:
                # The accepting gate's last recorded result is the refusal that
                # sent the run round for revision. Its checks have just been
                # rerun and passed; that run, not the record of the earlier
                # one, is what acceptance rests on.
                continue
            body = json.loads(recorded.decode("utf-8"))
            unresolved = sorted(
                str(f.get("id", "(unidentified)"))
                for f in body.get("findings", [])
                if f.get("severity") == "blocking"
            )
            if unresolved:
                problems.append(
                    f"{entry['stage']} still reports blocking findings: "
                    f"{', '.join(unresolved)}"
                )

        for entry in state["packet_hashes"]:
            path = self.repo_root / entry["path"]
            if (not path.is_file()
                    or hashlib.sha256(path.read_bytes()).hexdigest()
                    != entry["hash"]):
                problems.append(
                    f"the packet recorded for {entry['stage']} iteration "
                    f"{entry['iteration']} is missing or altered "
                    f"({entry['path']})"
                )

        # Lane evidence is part of the run's record, so acceptance rests on it
        # too: a lane packet or lane result edited after the fact would
        # otherwise leave a joined result nothing stands behind.
        for entry in state["packet_hashes"] + state["result_hashes"]:
            for lane in entry.get("lanes", []):
                if "path" not in lane or "hash" not in lane:
                    continue
                path = self.repo_root / lane["path"]
                if (not path.is_file()
                        or hashlib.sha256(path.read_bytes()).hexdigest()
                        != lane["hash"]):
                    problems.append(
                        f"the lane evidence recorded for {entry['stage']} "
                        f"lane {lane.get('lane')} is missing or altered "
                        f"({lane['path']})"
                    )

        if problems:
            raise WorkflowError(
                f"run {state['run_id']}: final acceptance refused by "
                f"{stage['id']}:\n  " + "\n  ".join(problems)
            )

    def _document_file_hashes(
        self, workflow: dict[str, Any], state: dict[str, Any],
    ) -> dict[str, str] | None:
        """Hash every input file of the document under work.

        `evaluations/` is skipped: the engine rewrites the standing findings
        record after every evaluation, so counting it would report the leaf as
        changed on every round including the rounds where nothing moved, which
        is exactly the signal this exists to give honestly.
        """
        document_root = state.get("document_root") or _document_root(
            workflow, state["normalized_args"]
        )
        if not document_root:
            return None
        # The repository root, not `standing_findings_root`. In production the
        # two are the same object, but they are not the same idea: one is
        # where the document is, the other is where the engine's own record of
        # it goes, and a caller may point the record somewhere disposable
        # without moving the document.
        root = self.repo_root.resolve()
        try:
            base = (root / document_root).resolve()
            base.relative_to(root)
        except (OSError, ValueError):
            return None
        if not base.is_dir():
            return None
        hashes: dict[str, str] = {}
        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.is_symlink():
                continue
            try:
                relative = path.relative_to(base)
            except ValueError:
                continue
            if relative.parts and relative.parts[0] == "evaluations":
                continue
            try:
                hashes[relative.as_posix()] = hashlib.sha256(
                    path.read_bytes()
                ).hexdigest()
            except OSError:
                continue
        # An empty map is not the fact that the leaf is empty; it is the fact
        # that this engine could not see it -- a document root that does not
        # exist yet because the authoring stage has not run, a path template
        # that resolved somewhere unexpected, a permission it does not have.
        # Reporting that as "nothing changed" would let the scope discipline
        # refuse every finding a lane raises, so it reports nothing instead
        # and the scope rules stay switched off until there is something real
        # to compare.
        return hashes or None

    @staticmethod
    def _check_accepted_not_reraised(
        state: dict[str, Any], stage: dict[str, Any],
        result: dict[str, Any],
    ) -> None:
        """An accepted defect stays accepted for the life of the run.

        The mirror of the rule that forbids promoting an advisory. Accepting
        is a judgement that a true defect is not worth a repair round; a later
        round that blocks on it has not found anything new, it has disagreed
        with a decision already recorded, and it spends an iteration doing so.
        Where a lane genuinely believes the judgement was wrong, the escalation
        route exists and reaches a person, which is where a disagreement about
        what is worth repairing belongs.
        """
        accepted = set(
            (state.get("accepted_ids") or {}).get(stage["id"]) or []
        )
        if not accepted:
            return
        offenders = sorted(
            str(finding.get("id", ""))
            for finding in result.get("findings", []) or []
            if isinstance(finding, dict)
            and finding.get("severity") == "blocking"
            and str(finding.get("id", "")) in accepted
        )
        if offenders:
            raise WorkflowError(
                f"evaluator {stage['id']} raises as blocking findings this "
                f"run already accepted: {', '.join(offenders)}. Accepting a "
                f"defect records that it is real and not worth a repair "
                f"round, and the record of that judgement is in the leaf's "
                f"standing findings file. Re-raising it spends an iteration "
                f"reversing a decision rather than finding anything. If the "
                f"judgement was wrong, escalate it. A different defect needs "
                f"an id this run has not used."
            )

    def _check_review_scope(
        self, state: dict[str, Any], stage: dict[str, Any],
        result: dict[str, Any], scope: list[str] | None,
    ) -> None:
        """A blocking finding against text nothing touched must say why.

        Not a ban. A defect in an untouched file can become true because a
        different file moved, and a lane that sees one must be able to say so.
        What this refuses is the unremarked case: a fresh blocking finding, at
        an iteration with a scope, against a file no revision has touched
        since this stage last read it, with nothing said about why it is being
        raised now and was not raised before.

        That is the shape the churn took. Each round a cold lane re-read the
        whole settled document and found something new and true in prose no
        reviser had been near, and the run could not tell that from progress.
        `out_of_scope_reason` costs one sentence and makes the difference
        legible to the budget, to the next lane, and to whoever reads the
        record afterwards.

        A refused submission is recoverable cheaply: the lane that wrote the
        finding is still resumable and can amend its own result, which is why
        this refuses rather than merely recording. A driver that checks each
        lane result against this rule before submitting the join pays nothing
        at all. No such validator is tracked: the one this sentence once named
        lived in a driver's scratch area and survives only as a record in
        `workflows/reviews/claude-loop-recovery-2026-09-18/`.
        """
        if not scope:
            # No baseline, or nothing moved. Nothing moving is not the
            # evaluator's fault and refusing its findings would blame it for a
            # revision that changed no file; the novel-round counter is what
            # ends that loop, and it says so in the right words. This rule is
            # for the other case: files did move, and a finding arrived from
            # somewhere else.
            return
        standing = set(
            (state.get("stage_blocking_ids") or {}).get(stage["id"]) or []
        )
        offenders: list[str] = []
        for finding in result.get("findings", []) or []:
            if not isinstance(finding, dict):
                continue
            if finding.get("severity") != "blocking":
                continue
            finding_id = str(finding.get("id", "")) or "(unidentified)"
            if finding_id in standing or STALE_REVIEW in finding:
                continue
            location = str(finding.get("location", ""))
            if any(name and name in location for name in scope):
                continue
            if str(finding.get("out_of_scope_reason", "") or "").strip():
                continue
            offenders.append(finding_id)
        if not offenders:
            return
        moved = ", ".join(scope) if scope else "nothing"
        raise WorkflowError(
            f"evaluator {stage['id']} raises blocking findings against text "
            f"no revision has touched since it last read the document, "
            f"without saying why now: {', '.join(sorted(offenders))}. What "
            f"moved since then: {moved}. A finding like this is not forbidden "
            f"-- a defect can become true because another file changed -- but "
            f"it must carry 'out_of_scope_reason' saying what makes it true "
            f"now and what kept it from being raised before. Amend the lane "
            f"result and submit the join again."
        )

    def _update_review_scope(
        self, workflow: dict[str, Any], state: dict[str, Any],
        stage: dict[str, Any],
    ) -> None:
        """Keep each scoping evaluator's baseline, and its diff, in run state.

        For evaluators that seal nothing; a sealed one compares its stored
        seals instead (`_seal_scope`).

        Called once per recorded result, whatever the stage. An evaluator that
        scopes resets its own baseline: it has just read the whole document, so
        nothing stands between it and what it saw. Every scoping stage's diff
        is then recomputed against its baseline, which is how a revision's
        edits become the next evaluation's scope.

        The diff is stored rather than computed when the packet is built,
        because `replay` recompiles the current packet from persisted state and
        compares hashes. A header read off the working tree would be a new
        input the run state does not carry, and two replays either side of an
        edit would disagree about bytes that are supposed to be fixed. Stored,
        it is a restatement of state exactly as `DOCUMENT_ROOT` is a
        restatement of the arguments.
        """
        scoping = [
            entry["id"] for entry in workflow["stages"]
            if entry.get("review_scope") and not entry.get(SEALED)
        ]
        if not scoping:
            return
        current = self._document_file_hashes(workflow, state)
        if current is None:
            return
        baselines = state.setdefault("stage_scope_baseline", {})
        changed = state.setdefault("stage_scope_changed", {})
        if stage["id"] in scoping:
            baselines[stage["id"]] = current
            changed[stage["id"]] = []
        for stage_id in scoping:
            baseline = baselines.get(stage_id)
            if baseline is None or stage_id == stage["id"]:
                continue
            changed[stage_id] = sorted(
                name for name in set(baseline) | set(current)
                if baseline.get(name) != current.get(name)
            )

    def _review_scope(
        self, state: dict[str, Any], stage: dict[str, Any],
    ) -> list[str] | None:
        """What moved in the leaf since this stage last evaluated it.

        `None` means no baseline yet: the first evaluation of a run reads the
        whole document, which is the read worth paying for and the one this
        never suppresses.
        """
        if not stage.get("review_scope"):
            return None
        if stage["id"] not in (state.get("stage_scope_baseline") or {}):
            return None
        return list((state.get("stage_scope_changed") or {}).get(
            stage["id"], []
        ))

    @staticmethod
    def _clear_failures(state: dict[str, Any], stage: dict[str, Any]) -> None:
        """A stage that passes starts its next revision loop from zero.

        All four counters reset together. The standing finding ids go with
        them: after a pass, a finding raised again is new work against a
        document that satisfied this stage in between, not a repeat.
        """
        state.setdefault("stage_failures", {})[stage["id"]] = 0
        state.setdefault("stage_repeats", {})[stage["id"]] = 0
        state.setdefault("stage_novel", {})[stage["id"]] = 0
        state.setdefault("stage_blocking_ids", {}).pop(stage["id"], None)
        state.setdefault("stage_blocking_targets", {}).pop(stage["id"], None)
        state.setdefault("unrepaired_for", {}).pop(stage["id"], None)
        state.setdefault("unrepaired_notes", {}).pop(stage["id"], None)
        (state.get("stage_moved") or {}).pop(stage["id"], None)

    def _record_standing_findings(
        self, workflow: dict[str, Any], state: dict[str, Any],
        stage: dict[str, Any], result: dict[str, Any],
    ) -> None:
        """Merge this evaluation's findings into the leaf's tracked record.

        Written before the run's own commit, and outside it either way. After
        was the obvious order — a run that could not store its own result has
        no business publishing a claim about the leaf — and it was wrong: a
        failure here then reported failure on a run that had already advanced,
        leaving the packet on disk and the state naming the next stage, so the
        obvious retry failed on a stage mismatch. Failing first leaves nothing
        recorded and a retry that works.

        Merged per stage, never rewritten whole. Each entry carries the stage
        that raised it; a write replaces that stage's own entries and leaves
        every other stage's alone, so what the content evaluation last said
        about this leaf still stands here after the synthesis evaluation has
        spoken. Until schema 4 the file was rewritten from the single result
        being recorded, which was safe only while exactly one stage declared
        `records_standing_findings`; `STANDING_FINDINGS_SCHEMA` carries that
        history and the advisory it cost.

        Within a stage the result is still the whole truth: the stage's earlier
        entries go, because the record states what stands now and not a
        history. A PASS therefore writes an empty list for its own stage rather
        than deleting the file or touching another stage's entries, because
        "this leaf was evaluated and nothing stands" and "nobody has looked"
        are different facts, and they are different facts per stage.

        Older records are upgraded rather than dropped. A schema 1, 2 or 3 file
        was rewritten whole by one stage and names it in a top-level `stage`,
        so every entry in it is attributed to that stage, kept under it, and
        superseded only when that same stage next speaks; its header becomes
        that stage's `[[stages]]` entry. A file that will not parse is the one
        thing not carried: a record this engine cannot read is one it must not
        guess at, which is the rule `_standing_findings` already follows.

        The escalation ledger is still written whole from `state`, because
        it is the run's ledger across every stage, not one stage's result.
        """
        if self.standing_findings_root is None:
            return
        # Declared per stage. Every evaluator wrote this path, so a
        # `web-evaluation` that wanted changes replaced the leaf's content
        # findings with findings about generated HTML, and a
        # `research-synthesis` running before the author overwrote the previous
        # production's record with brief defects. The file says "standing
        # against this document"; only the stage that evaluates the document's
        # own prose may write it.
        if not stage.get("records_standing_findings"):
            return
        document_root = state.get("document_root") or _document_root(
            workflow, state["normalized_args"]
        )
        if not document_root:
            return
        root = self.standing_findings_root.resolve()
        target = root / document_root / STANDING_FINDINGS_PATH
        # `document_root` is a template filled from command-line arguments, and
        # `provider` is free text no validator constrains. A typo made a whole
        # `src/gtp/...` tree appear in the working copy; `..` in an argument
        # put it anywhere the user could write. Nothing here may leave the root
        # or pass through a symlink, which is the rule every other path this
        # engine trusts already follows.
        try:
            resolved = target.resolve()
            resolved.relative_to(root)
        except (OSError, ValueError):
            raise WorkflowError(
                f"run {state['run_id']}: the standing findings record for "
                f"{document_root} resolves outside {root}; refusing to write "
                f"it"
            ) from None
        if any(part.is_symlink() for part in
               (target, target.parent, target.parent.parent)):
            raise WorkflowError(
                f"run {state['run_id']}: the standing findings path for "
                f"{document_root} passes through a symlink; refusing to write "
                f"it"
            )
        stage_id = str(stage["id"])
        # Read before write. This is the whole of the fix: the record on disk
        # may hold another stage's word about this leaf, and that word is not
        # this stage's to spend.
        existing = _read_standing_record(target)
        # Inputs that moved say nothing about the document.
        all_findings = [f for f in result.get("findings", []) or []
                        if STALE_REVIEW not in f]
        findings = [
            f for f in all_findings if f.get("severity") == "blocking"
        ]
        # Two severities that gate nothing and, until now, survived nothing.
        #
        # An advisory reached the reviser's packet and then vanished with the
        # run directory, so the next cold read of the same leaf met the same
        # defect with no memory that anyone had weighed it, and weighed it
        # again -- often as blocking, which is the promotion the severity rule
        # forbids and could not detect, because the record it would have been
        # detected against did not carry advisories. An accepted finding is a
        # judgement that a true defect is not worth a repair round, and a
        # judgement that does not outlive its run is not a judgement, it is a
        # delay.
        accepted = [
            f for f in all_findings
            if f.get("severity") == ACCEPTED_SEVERITY
        ]
        advisories = [
            f for f in all_findings if f.get("severity") == "advisory"
        ]
        observations = list(result.get("observations", []) or [])

        # Findings, accepted findings and advisories are held by `(stage, id)`;
        # observations by `(stage, location, note)`, because an observation has
        # no id and those three are what identify a sighting. The same keying
        # the escalation ledger uses, for the same reason: the record is then a
        # function of what the stages found and not of the order they ran in.
        merged_findings = _merge_standing_entries(
            existing["findings"], stage_id, findings, ("id",))
        merged_accepted = _merge_standing_entries(
            existing["accepted"], stage_id, accepted, ("id",))
        merged_advisories = _merge_standing_entries(
            existing["advisories"], stage_id, advisories, ("id",))
        merged_observations = _merge_standing_entries(
            existing["observations"], stage_id, observations,
            ("location", "note"))
        # One header per stage that has ever written here, replacing this
        # stage's. It is where "evaluated, nothing stands" now lives: a stage
        # with no entries at all still has its say in the array.
        headers = dict(existing["stages"])
        headers[stage_id] = {
            "stage": stage_id,
            "iteration": _as_int(result.get("iteration", 0)),
            "disposition": str(result.get("disposition", "")),
            "run_id": str(state.get("run_id", "")),
            "workflow": str(workflow.get("id", "")),
            "workflow_version": _as_int(workflow.get("version", 0)),
        }

        def owned_by(entries: list[dict[str, Any]], owner: str) -> int:
            return sum(1 for entry in entries
                       if str(entry.get("stage", "")) == owner)

        lines = [
            "# Blocking findings standing against this publication, the",
            "# verdicts its evaluation lanes reached, and the observations",
            "# they recorded outside their own criteria. Written by tpt after",
            "# each evaluation of this leaf.",
            "#",
            "# One record, several stages. Every entry names the stage that",
            "# raised it, [[stages]] says what each stage last said, and an",
            "# evaluation replaces its own stage's entries and leaves every",
            "# other stage's alone -- so what the content evaluation found",
            "# still stands here after the synthesis evaluation has spoken. A",
            "# stage that looked and found nothing leaves an empty list",
            "# rather than no entry: \"evaluated, nothing stands\" and",
            "# \"nobody has looked\" are different facts, per stage.",
            "#",
            "# The keys directly below these comments describe the write that",
            "# last touched this file, and count every stage's entries",
            "# together. They are its summary line. What a given stage found",
            "# is in that stage's [[stages]] entry and in the entries naming",
            "# it -- reading the top-level stage as the record's one stage is",
            "# the mistake this schema exists to stop.",
            "#",
            "# It exists because a run's own results live under build/, which",
            "# is ignored, which `make clean` and `wt tidy` delete without",
            "# asking, and which nothing preserves between productions.",
            "#",
            "# Nothing reads this back into a run. Carrying findings from one",
            "# production into the next wants doing where the run's identity",
            "# can cover it -- a committed record, or this file's hash in the",
            "# run id and the acceptance audit -- and until then this is a",
            "# record for people.",
            "#",
            "# Escalations -- defects in artifacts no stage of the run may",
            "# write: guidance, the source library, the tools, the workflow --",
            "# are written here too, from the run's whole ledger, so that the",
            "# decision they ask of a maintainer outlives the run directory.",
            "#",
            "# Accepted findings are true defects a lane judged not worth a",
            "# repair round, with the reason it judged so. Advisories are",
            "# defects that did not merit blocking. Both are here because a",
            "# verdict that dies with the run is met again by the next cold",
            "# read as though nobody had ever weighed it, and weighed again --",
            "# which is how a document in good shape spends a whole iteration",
            "# budget. A later evaluation reads these before it raises.",
            "",
            f"standing_findings_schema = {STANDING_FINDINGS_SCHEMA}",
            'record_type = "standing-blocking-findings"',
            f"document = {_toml_string(state['normalized_args'].get('proper', ''))}",
            f"provider = {_toml_string(state['normalized_args'].get('provider', ''))}",
            # The run, stage and iteration of this write, and totals across
            # every stage. They are the file's summary line, and they are also
            # what a schema 1-3 reader knows how to ask for; `[[stages]]` below
            # is where a stage's own word is stated and read.
            f"run_id = {_toml_string(state.get('run_id', ''))}",
            f"workflow = {_toml_string(str(workflow.get('id', '')))}",
            f"workflow_version = {_as_int(workflow.get('version', 0))}",
            f"stage = {_toml_string(stage_id)}",
            f"iteration = {_as_int(result.get('iteration', 0))}",
            f"disposition = {_toml_string(str(result.get('disposition', '')))}",
            f"standing = {len(merged_findings)}",
            f"accepted_count = {len(merged_accepted)}",
            f"advisory_count = {len(merged_advisories)}",
            f"observation_count = {len(merged_observations)}",
            "",
        ]
        for owner in sorted(headers):
            header = headers[owner]
            lines.append("[[stages]]")
            lines.append(f"stage = {_toml_string(owner)}")
            lines.append(f"iteration = {_as_int(header.get('iteration'))}")
            lines.append(
                "disposition = "
                f"{_toml_string(str(header.get('disposition', '')))}"
            )
            lines.append(
                f"run_id = {_toml_string(str(header.get('run_id', '')))}")
            lines.append(
                f"workflow = {_toml_string(str(header.get('workflow', '')))}")
            lines.append(
                "workflow_version = "
                f"{_as_int(header.get('workflow_version'))}"
            )
            lines.append(f"standing = {owned_by(merged_findings, owner)}")
            lines.append(
                f"accepted_count = {owned_by(merged_accepted, owner)}")
            lines.append(
                f"advisory_count = {owned_by(merged_advisories, owner)}")
            lines.append(
                f"observation_count = {owned_by(merged_observations, owner)}")
            lines.append("")
        for finding in merged_findings:
            lines.extend(_standing_entry_lines("findings", finding, (
                "id", "lane", "severity", "location", "problem",
                "required_result", "repair_target",
            )))
        for finding in merged_accepted:
            lines.extend(_standing_entry_lines("accepted", finding, (
                "id", "lane", "severity", "location", "problem",
                "required_result", "accepted_because",
            )))
        for finding in merged_advisories:
            lines.extend(_standing_entry_lines("advisories", finding, (
                "id", "lane", "severity", "location", "problem",
                "required_result",
            )))
        for observation in merged_observations:
            lines.extend(_standing_entry_lines(
                "observations", observation, ("lane", "location", "note")))
        # The ledger is keyed by (stage, id) and sorted, so this is a function
        # of what the run found and not of when; the record carries the whole
        # of it, not only this stage's, because the file is the one place an
        # escalation raised by any stage reaches the tree.
        #
        # This section is still written whole, and it is the one place the file
        # is: `state["escalations"]` already spans every stage of the run, so
        # the loss schema 4 fixes never reached it. What it does mean is
        # that an escalation a *previous* run recorded here is dropped when a
        # new run writes -- unlike a finding, which its own stage supersedes.
        # Merging across runs would leave no way to clear a decision once a
        # maintainer had made it, so it waits for the carry-forward design
        # `_standing_findings` describes.
        for entry in state.get("escalations", []) or []:
            finding = entry.get("finding", {}) or {}
            lines.append("[[escalations]]")
            lines.append(f"stage = {_toml_string(str(entry.get('stage', '')))}")
            lines.append(f"iteration = {int(entry.get('iteration', 0))}")
            for key in (
                "id", "lane", "severity", "location", "problem",
                "required_result", "escalated_to",
            ):
                if key in finding:
                    lines.append(f"{key} = {_toml_string(str(finding[key]))}")
            lines.append("")

        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("\n".join(lines), encoding="utf-8")
        except (OSError, ValueError, UnicodeError) as error:
            # Reported, never guessed at. `ValueError` and `UnicodeError` are
            # here because they are reachable from a worker's own result: a
            # lone surrogate in a finding's text is valid JSON and cannot be
            # encoded, and it escaped an `OSError`-only guard as a traceback.
            raise WorkflowError(
                f"run {state['run_id']}: could not write standing findings to "
                f"{document_root}/{STANDING_FINDINGS_PATH}: {error}"
            ) from error

    @staticmethod
    def _record_repair_outcomes(
        state: dict[str, Any], stage: dict[str, Any],
        result: dict[str, Any],
    ) -> None:
        """Record what a reviser says it attempted and could not repair.

        This is the only place the engine learns whether a repair worked. The
        evaluator that raised the finding cannot tell it: re-reading a changed
        document, it sees defects, not the history of attempts on them. The
        reviser holds that fact and nothing else does, which is why the
        convergence budget in `_failure_budget_spent` reads what this writes.

        The report is charged back to the stage whose findings were routed
        here, recorded at the transition that forwarded them. A stage that
        received no blocking findings has nothing to report on and is skipped:
        a first authoring pass is not a failed repair.

        Every forwarded finding must be accounted for exactly once. A reviser
        that silently drops one is the failure this cannot afford to accept,
        because a dropped finding reads exactly like a repaired one and the
        budget would then treat an abandoned defect as progress.

        Only a stage that declares `reports_repairs` is held to this, and the
        declaration is in the pipeline because not every repairing stage can
        make the report. A fan-out `research` re-entry receives blocking
        findings and produces a result the engine composed by joining its
        lanes: no agent wrote it, and no lane can speak for the whole. Demanding
        the report there failed every research re-entry unconditionally. Where
        a stage cannot report, the repeat budget gets no signal from that route
        and `max_total_iterations` is what bounds it, which is the honest
        outcome rather than a guessed one.
        """
        if not stage.get("reports_repairs"):
            return
        owner = state.get("findings_forwarded_by", {}).get(stage["id"])
        if owner is None:
            return
        expected = set(state.get("findings_forwarded_ids", {}).get(
            stage["id"], []
        ))
        if not expected:
            return

        entries = result.get("finding_dispositions") or []
        seen: dict[str, dict[str, Any]] = {}
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            fid = str(entry.get("id", ""))
            if fid in seen:
                raise WorkflowError(
                    f"stage {stage['id']} reports finding {fid} twice in "
                    f"finding_dispositions; each finding is accounted for "
                    f"exactly once"
                )
            seen[fid] = entry

        missing = sorted(expected - set(seen))
        if missing:
            raise WorkflowError(
                f"stage {stage['id']} returned {PASS} without accounting for "
                f"every finding it was given: {', '.join(missing)}. Report "
                f"each one in finding_dispositions as {REPAIRED!r} or "
                f"{NOT_REPAIRED!r}. A finding left out reads exactly like a "
                f"repaired one, and the iteration budget would score an "
                f"abandoned defect as progress."
            )
        unknown = sorted(set(seen) - expected)
        if unknown:
            raise WorkflowError(
                f"stage {stage['id']} reports on findings it was not given: "
                f"{', '.join(unknown)}"
            )

        unrepaired = sorted(
            fid for fid, entry in seen.items()
            if entry.get("outcome") == NOT_REPAIRED
        )
        state.setdefault("unrepaired_for", {})[owner] = unrepaired
        state.setdefault("unrepaired_notes", {})[owner] = {
            fid: str(seen[fid].get("note", "")) for fid in unrepaired
        }

    @staticmethod
    def _failure_budget_spent(
        state: dict[str, Any], stage: dict[str, Any],
        result: dict[str, Any],
    ) -> str | None:
        """Charge the failure budgets; the reason once one is spent, or None.

        Three counters, all consecutive: a PASS clears them.

        `stage_repeats`, bounded by `max_iterations`, counts rounds that came
        back with a finding a repair did not clear. The reviser is the one who
        knows that: it was given the findings and tried them, and reports each
        in `finding_dispositions`. An evaluator that is not shown its earlier
        findings cannot know which ids they used, so an id in common proves
        nothing and is read only where no reviser reports. A sealed evaluator
        is shown them and told to keep an id only for the same defect, so
        there a repeated id counts whatever was reported; and a gate's ids are
        its check ids, so the same check refusing again always counts. A
        repaired finding and a fresh one cost nothing. The first failure of a streak is
        charged, or every declared limit would be one looser than it says.

        `stage_novel`, bounded by `max_novel_iterations` where declared, counts
        consecutive rounds that raised only new findings: a review that does
        not terminate says nothing against the document.

        `stage_failures` counts every failure and is bounded by
        `max_total_iterations`, twice `max_iterations` unless declared, so
        that a reviser who always reports success does not run for ever.
        """
        stage_id = stage["id"]
        standing = state.setdefault("stage_blocking_ids", {})
        previous = standing.get(stage_id)
        current = _blocking_ids(result)
        standing[stage_id] = current

        # The owner each standing id named last time, so that an id which came
        # back naming a different one can be told from an id that simply came
        # back. Kept beside the id list rather than folded into it: the list is
        # what the block message prints and what older runs recorded, and a
        # finding with no `repair_target` at all -- every gate result, every
        # evaluator that does not route by owner -- must keep charging exactly
        # as it did, which it does because both sides are then None.
        owners = state.setdefault("stage_blocking_targets", {})
        previous_owners = owners.get(stage_id) or {}
        current_owners = _blocking_targets(result)
        owners[stage_id] = current_owners

        failures = state.setdefault("stage_failures", {})
        count = failures.get(stage_id, 0) + 1
        failures[stage_id] = count

        # Two rules, from two runs that each blocked while converging, and
        # they compose.
        #
        # What charges the budget is a repair that was attempted and reported
        # failed, by the reviser this stage's findings were routed to. Where
        # no such report exists the comparison of finding ids is still the only
        # signal there is, and it stays: removing it everywhere would bound
        # such a stage by `max_total_iterations` alone and silently double
        # every limit an operator declared. Ground truth displaces the
        # heuristic exactly where it exists and nowhere else, and for the case
        # that prompted it -- `content-evaluation` routing to
        # `content-revision`, which reports -- ids are not read at all.
        #
        # And where ids are read, a repeat is the same defect coming back to
        # the *same owner*. An id that returns naming a different owner is the
        # second phase of a repair that is working: the first owner did its
        # half and the defect moved to whoever owns the rest. Run
        # ce4ecd514b64d2f9 died on exactly that -- CON-CIT-007 went to
        # `research`, research recorded the evidence, and the finding came back
        # as `authoring` because the leaf had still not cited it. Both sides of
        # that comparison are None for a finding with no owner, so a gate and
        # an evaluator that does not route by owner charge exactly as before.
        #
        # A gate keeps the comparison whatever a reviser reports. What makes an
        # id untrustworthy is that an AI lane mints it and cannot know what an
        # earlier iteration used; a gate's ids are its own check ids, so the
        # same check refusing again is the tool re-running, which is a
        # measurement and not a guess.
        unrepaired_map = state.get("unrepaired_for", {})
        reported = stage_id in unrepaired_map and stage["type"] != GATE
        unrepaired = sorted(unrepaired_map.get(stage_id) or [])
        notes = state.get("unrepaired_notes", {}).get(stage_id) or {}
        repeated = sorted(
            finding_id
            for finding_id in set(current) & set(previous or [])
            if current_owners.get(finding_id)
            == previous_owners.get(finding_id)
        )
        # A sealed evaluator is shown its earlier findings and told to keep an
        # id only for the same defect, so there a repeated id is evidence
        # whatever the reviser reported.
        looping = (sorted(set(unrepaired) | set(repeated))
                   if stage.get(SEALED)
                   else unrepaired if reported else repeated)
        repeats = state.setdefault("stage_repeats", {})
        spent = repeats.get(stage_id, 0)
        if previous is None or looping:
            spent += 1
        repeats[stage_id] = spent

        # The third counter, and the one the evidence asked for. A round is
        # *novel* when it failed, a round preceded it, and nothing came back:
        # no finding repeated, and no reviser reported a repair it could not
        # make. Every defect this round names is one no earlier round saw,
        # against a document whose earlier defects were all cleared.
        #
        # That is not a document failing to converge. It is a review failing
        # to terminate, and the two want opposite responses. Run
        # 6fb5fba4867eb8cf is the case: eight consecutive content evaluations,
        # eight failures, `stage_repeats` of 1, and `unrepaired_for` empty at
        # every one -- the reviser repaired everything it was ever handed and
        # seven of the eight rounds still found something new and true. The
        # repeat budget correctly never fired, because repair was working. The
        # absolute ceiling fired eight rounds and some nine million subagent
        # tokens later, and reported it as a document that had run out of
        # chances.
        #
        # A cold evaluator re-reading a dense document at maximum effort
        # against open-ended criteria will always find something. That is what
        # makes the first read worth its cost and what makes the eighth a
        # tax. So a stage may declare `max_novel_iterations`: the number of
        # consecutive purely-novel failures after which the run stops and says
        # so, in its own words, rather than grinding to an absolute ceiling
        # that will describe the wrong thing when it arrives.
        #
        # Undeclared, nothing changes: the counter is kept for the operator to
        # read and bounds nothing. A stage opts in.
        novel = state.setdefault("stage_novel", {})
        if previous is not None and not looping:
            fresh = novel.get(stage_id, 0) + 1
        else:
            fresh = 0
        novel[stage_id] = fresh
        # Consumed. A reviser's report charges the budget once; leaving it in
        # place would charge every later failure for one stale admission.
        state.setdefault("unrepaired_for", {}).pop(stage_id, None)
        state.setdefault("unrepaired_notes", {}).pop(stage_id, None)

        max_iter = stage.get("max_iterations", 3)
        ceiling = stage.get("max_total_iterations", 2 * max_iter)
        label = "gate " if stage["type"] == GATE else ""
        if spent >= max_iter:
            if repeated and stage.get(SEALED):
                why = (
                    f" The reviewer, who was shown its earlier findings, "
                    f"raised these again: {', '.join(repeated)}"
                )
                if unrepaired:
                    why += (f". The reviser had reported these not repaired: "
                            f"{', '.join(unrepaired)}")
            elif reported and unrepaired:
                detail = "; ".join(
                    f"{fid}: {notes[fid]}" if notes.get(fid) else fid
                    for fid in unrepaired
                )
                why = (
                    f" The reviser reported these findings attempted and not "
                    f"repaired: {detail}"
                )
            elif repeated and stage["type"] == GATE:
                why = (
                    f" The same checks refused again after a repair was "
                    f"reported: {', '.join(repeated)}. These ids are the "
                    f"gate's own check ids, so this is the check re-running "
                    f"and refusing, not two workers colliding on a name"
                )
            elif repeated:
                why = (
                    f" No stage on this route reports what it repaired, so "
                    f"this counts findings raised again by id: "
                    f"{', '.join(repeated)}. An id is a handle a worker minted "
                    f"for its own report and two iterations can put different "
                    f"defects behind the same one, so read the findings "
                    f"themselves before treating this as a loop"
                )
            else:
                why = (
                    " The first failure of a stage charges the budget, and "
                    "nothing since has reported a repair"
                )
            return (
                f"iteration limit exceeded for {label}{stage_id}: "
                f"{spent}/{max_iter} failures that did not converge." + why
            )
        max_novel = stage.get("max_novel_iterations")
        if max_novel is not None and fresh >= max_novel:
            if repeated:
                # Only an evaluator that is not shown its earlier findings
                # reaches here with ids in common.
                new = (
                    f"{fresh} consecutive rounds failed although the reviser "
                    f"reported every earlier finding repaired. Ids used in the "
                    f"last two rounds: {', '.join(repeated)}; this reviewer "
                    f"cannot see earlier ids, so read the findings to learn "
                    f"whether a defect stands"
                )
            else:
                new = (
                    f"{fresh} consecutive rounds raised only findings no "
                    f"earlier round had raised, against a document whose "
                    f"earlier findings were "
                    + ("all reported repaired" if reported
                       else "not raised again")
                )
            return (
                f"review did not terminate for {label}{stage_id}: {new}. The "
                f"repeat budget stands at {spent}/{max_iter} and the absolute "
                f"ceiling at {count}/{ceiling}, so nothing here says the "
                f"document is failing: it says a cold read of it does not run "
                f"out of true things to say. Read the standing findings and "
                f"decide whether they are worth another round; seed a fresh "
                f"run over the same leaf to continue, or accept the document "
                f"as it stands. This stop is a question for a person, not a "
                f"verdict on the leaf."
            )
        if count >= ceiling:
            if not repeated:
                seen = ""
            elif stage.get(SEALED):
                seen = f" Raised again in the last round: {', '.join(repeated)}."
            elif stage["type"] == GATE:
                seen = (
                    f" Checks refused in consecutive rounds: "
                    f"{', '.join(repeated)}."
                )
            else:
                seen = (
                    f" Finding ids seen in consecutive iterations: "
                    f"{', '.join(repeated)} -- diagnostic only, and not "
                    f"evidence of a repeat: lanes cannot know which ids an "
                    f"earlier iteration used, so an id says nothing about "
                    f"which defect wears it."
                )
            budget = (
                f"only {spent - 1} of those rounds came back with something "
                f"unrepaired" if spent > 1 else
                "no round reported a repair it could not make"
                if reported else
                "no round raised what the round before it raised"
            )
            return (
                f"iteration limit exceeded for {label}{stage_id}: "
                f"{count}/{ceiling} consecutive failures. The repeat budget "
                f"({spent}/{max_iter}) never ran out because {budget}; the "
                f"absolute ceiling stops a stage that finds something new "
                f"forever." + seen
            )
        return None

    def _extract_prior_findings(
        self,
        result: dict[str, Any],
        stage: dict[str, Any],
    ) -> list[dict[str, Any]]:
        """Extract findings to forward into the next stage's packet.

        For evaluator/gate stages that trigger a revision, the blocking
        findings are forwarded verbatim.

        For a linear fan-out stage, the joined lane findings are forwarded
        verbatim on PASS. Such a stage's findings are the whole of what it
        produced: read-only research lanes write no artifact between them, so
        the joined result exists only inside the run, and its successor is the
        only place it can go. Forwarding it is what keeps the
        integration worker's material the engine's own join rather than
        something a controller retyped. An evaluator's PASS still forwards
        nothing, because there its PASS means there was nothing to report.

        For all other transitions, no findings are forwarded.
        """
        if stage["type"] in (EVALUATOR, GATE):
            if result.get("disposition") in (CHANGES_REQUIRED, FAIL):
                blocking = [
                    f for f in result.get("findings", [])
                    if f.get("severity") == "blocking"
                    and STALE_REVIEW not in f
                ]
                if not stage.get(REPAIR_ROUTES):
                    return blocking
                # Only the findings that lead where the run goes. Matched by
                # destination, not by target, because two owners can share one
                # reviser, and a check that names no owner belongs to the
                # stage's `fail_transition`. The rest are carried to their
                # owners (`_carried_findings`).
                route = _repair_route(stage, result)
                chosen = (route["transition"] if route is not None
                          else stage["fail_transition"])
                return [f for f in blocking
                        if _finding_destination(stage, f) == chosen]
        if stage["type"] == LINEAR and _stage_lanes(stage) \
                and result.get("disposition") == PASS:
            return list(result.get("findings", []) or [])
        return []

    def _extract_advisory_findings(
        self,
        result: dict[str, Any],
        stage: dict[str, Any],
    ) -> list[dict[str, Any]]:
        """Extract advisory findings to forward alongside the blocking ones.

        An advisory used to reach nobody. It was recorded, reported in status,
        and never handed to a stage that could act on it, so a lane with a real
        defect it did not want to block on had exactly one way to be heard:
        raise it as blocking in a later iteration. Lanes did precisely that. In
        run e4aebcbd941b6b1a, 31% of every blocking finding was the raising
        lane's own advisory from an earlier round, and the run exhausted its
        absolute ceiling draining a backlog the budget could not see.

        So advisories travel with the repair. They do not gate anything, they
        spend no iteration budget, they are not part of `finding_dispositions`,
        and a reviser is free to leave one unrepaired. They arrive because the
        reviser is already in those files and clearing one costs it a sentence.

        Unlike a blocking finding, an advisory carries no `repair_target` and
        so cannot choose a route. It goes to whichever stage the route chose,
        which is the only stage that will be editing the document next.
        """
        if stage["type"] in (EVALUATOR, GATE):
            if result.get("disposition") in (CHANGES_REQUIRED, FAIL):
                return [
                    f for f in result.get("findings", [])
                    if f.get("severity") == "advisory"
                ]
        return []

    def _outstanding_advisories(
        self,
        run_id: str,
        workflow: dict[str, Any],
        state: dict[str, Any],
        fresh: dict[str, Any] | None = None,
    ) -> list[dict[str, Any]]:
        """Every advisory still waiting for a stage that will edit a document.

        An advisory is outstanding until the stage that raised it
        speaks again, and every reviser between those two points receives it.
        Derived, never consumed, exactly as the carried list is: delivering an
        advisory marks nothing, and what ends its life is its own evaluator
        producing another result, which the record already holds. A store that
        emptied as packets were compiled would make every packet that read it
        unreplayable.
        """
        # Per raising stage, not per run. Reading back only to the most recent
        # evaluator of any stage made another evaluator's PASS end advisories
        # it never saw: `study-review` filed three against the leaf's prose,
        # the route went up to `research`, `research-review` passed, and
        # `author-study` -- the stage that edits the files those advisories
        # name, and the only one that would -- was dispatched with an empty
        # advisory header. Each evaluator's own latest word decides the life
        # of its own advisories, exactly as the carried list reads each
        # evaluator's latest result for findings.
        outstanding: list[dict[str, Any]] = []
        seen: set[str] = set()
        results = state.get("result_hashes") or []
        for source in workflow["stages"]:
            if source["type"] not in (EVALUATOR, GATE):
                continue
            latest = None
            for entry in results:
                if entry["stage"] == source["id"]:
                    latest = entry
            if latest is None:
                continue
            if latest.get("disposition") not in (CHANGES_REQUIRED, FAIL):
                continue
            recorded = (
                fresh if fresh is not None and latest is results[-1]
                else self._read_recorded_result(
                    run_id, latest, state["current_stage"])
            )
            for finding in self._extract_advisory_findings(recorded, source):
                finding_id = str(finding.get("id"))
                if finding_id in seen:
                    continue
                seen.add(finding_id)
                outstanding.append(finding)
        return outstanding

    def _carried_findings(
        self,
        run_id: str,
        workflow: dict[str, Any],
        state: dict[str, Any],
        stage: dict[str, Any],
        forwarded: list[dict[str, Any]],
        fresh: dict[str, Any] | None = None,
    ) -> list[dict[str, Any]]:
        """Blocking findings this stage owns that no run of it has yet seen.

        Routing decides where a run goes next. It also, before this, decided
        who never heard about the defect at all: `_extract_prior_findings`
        keeps only the findings whose route leads where the winner's does, so
        with three owners a `brief` finding sent the run to
        `research-synthesis` and the seven `authoring` findings raised in the
        same breath reached nobody.
        The author then re-authored with an empty packet and the next
        evaluation rediscovered them, which is a five-lane evaluation and a
        third of a failure budget spent learning what the run already knew.
        That happened, in run b68cca80edb75854, at its first evaluation.

        The old defence — the downstream regenerates, so it is rediscovered,
        intended and not a loss — is true of `research`, which re-runs seven
        lanes and writes a new brief. It was never true of `brief`, where the
        only intervening stage corrects a sentence and hands the same document
        back to the same author.

        So a finding waits for its owner instead of dying at the route. This
        computes, from the recorded run alone, which findings are still
        waiting for the stage about to run:

        - only from each routed evaluator's or gate's *most recent* result, because a
          later evaluation of the same document supersedes an earlier one
          entirely;
        - only findings whose `repair_target` this stage declares in
          `repairs`;
        - never a finding the transition is already forwarding, which would
          list it twice;
        - and only while no owner of that target has run since. Delivery is
          once, to whichever owner reaches it first: `author-proper` and
          `content-revision` both write the leaf, and a finding delivered to
          the one is not owed to the other.

        Routing is untouched. This changes who hears, not where the run goes.
        """
        targets = set(stage.get(REPAIRS) or [])
        results = state.get("result_hashes") or []
        if not results:
            return []
        owners: dict[str, set[str]] = {}
        for other in workflow["stages"]:
            for target in other.get(REPAIRS) or []:
                owners.setdefault(target, set()).add(other["id"])

        seen = {str(finding.get("id")) for finding in forwarded}
        carried: list[dict[str, Any]] = []
        for evaluator in workflow["stages"]:
            if not evaluator.get(REPAIR_ROUTES):
                continue
            index = None
            for position, entry in enumerate(results):
                if entry["stage"] == evaluator["id"]:
                    index = position
            if index is None:
                continue
            if results[index]["disposition"] not in (CHANGES_REQUIRED, FAIL):
                continue
            # A finding with no target, which only a gate can raise, is owned
            # by the gate's own `fail_transition`.
            unowned = evaluator["fail_transition"]
            if not targets and stage["id"] != unowned:
                continue
            body = (
                fresh if fresh is not None and index == len(results) - 1
                else self._read_recorded_result(
                    run_id, results[index], stage["id"]
                )
            )
            for finding in body.get("findings", []) or []:
                if finding.get("severity") != "blocking" \
                        or STALE_REVIEW in finding:
                    continue
                target = finding.get(REPAIR_TARGET)
                if (target not in targets if target is not None
                        else stage["id"] != unowned):
                    continue
                owning = (owners.get(target, set()) if target is not None
                          else {unowned})
                finding_id = str(finding.get("id"))
                if finding_id in seen:
                    continue
                answered = any(
                    entry["stage"] in owning
                    for entry in results[index + 1:]
                )
                if answered:
                    continue
                seen.add(finding_id)
                carried.append(finding)
        return carried

    def _current_stage_packets(
        self, run_id: str, workflow: dict[str, Any], state: dict[str, Any],
        fresh: dict[str, Any] | None = None,
        seal: dict[str, Any] | None = None, iteration: int | None = None,
    ) -> dict[str, Any]:
        """Compile the packet of the stage the last transition leads to.

        The one way a packet after the first is compiled, by `advance` and by
        `replay`, so that everything in it is reconstructible from the record.
        `fresh` is the last result when it is not on disk yet. Nothing here is
        consumed by being delivered: a finding stops being outstanding when
        its owner produces a result, which the record holds.
        """
        stage = self._get_stage(workflow, state["current_stage"])
        prior, carried, advisory, earlier = self._findings_for_current(
            run_id, workflow, state, stage, fresh)
        packet = self._compile_stage_packets(
            workflow, stage, state, self.run_dir(run_id), prior, carried,
            iteration=iteration, advisory_findings=advisory,
            earlier_findings=earlier, seal=seal,
        )
        target = stage.get(LOOKAHEAD)
        if target is not None and not state["stage_iterations"].get(target):
            # With no findings: if any are addressed to it by the time the run
            # gets there, the packet differs and the early result is dropped.
            ahead = self._compile_stage_packets(
                workflow, self._get_stage(workflow, target), state,
                self.run_dir(run_id), [], iteration=0,
            )
            packet[LOOKAHEAD] = {
                "stage": target, "hash": ahead["hash"], "bytes": ahead["bytes"],
                "path": self._lookahead_path(
                    run_id, target, packet["iteration"],
                ).relative_to(self.repo_root).as_posix(),
            }
        return packet

    def _findings_for_current(
        self, run_id: str, workflow: dict[str, Any], state: dict[str, Any],
        stage: dict[str, Any], fresh: dict[str, Any] | None,
    ) -> tuple[list[dict[str, Any]], ...]:
        """The prior, carried, advisory and earlier findings of this packet."""
        transitions = state.get("transitions") or []
        results = state.get("result_hashes") or []
        if not transitions or not results \
                or transitions[-1].get("to") != stage["id"]:
            return [], [], [], []
        source = self._get_stage(workflow, transitions[-1]["from"])
        # Decided from the record before the result is opened: a replay of a
        # stage that forwards nothing must not fail on a file it never needed.
        prior: list[dict[str, Any]] = []
        if _may_forward(source, transitions[-1].get("disposition")):
            if fresh is None:
                fresh = self._read_recorded_result(
                    run_id, results[-1], stage["id"])
            if not transitions[-1].get("via"):
                prior = self._extract_prior_findings(fresh, source)
        advisory = self._outstanding_advisories(
            run_id, workflow, state, fresh=fresh)
        carried = self._carried_findings(
            run_id, workflow, state, stage, prior, fresh=fresh)
        earlier = self._earlier_findings(run_id, state, stage, fresh)
        return prior, carried, [f for f in advisory if f not in earlier], earlier

    def _earlier_findings(
        self, run_id: str, state: dict[str, Any], stage: dict[str, Any],
        fresh: dict[str, Any] | None,
    ) -> list[dict[str, Any]]:
        """What a sealed review said before, for the next one to answer.

        The blocking findings of its last result, each with the outcome a
        reviser reported; that result's advisories; and every finding it has
        accepted in this run, which it may not raise again.
        """
        results = state["result_hashes"]
        own = [index for index, entry in enumerate(results)
               if entry["stage"] == stage["id"]]
        if not stage.get(SEALED) or not own:
            return []

        def body(index: int) -> dict[str, Any]:
            if fresh is not None and index == len(results) - 1:
                return fresh
            return self._read_recorded_result(
                run_id, results[index], stage["id"])

        said = [finding for finding in body(own[-1])["findings"]
                if STALE_REVIEW not in finding]
        reports: dict[str, dict[str, Any]] = {}
        for index in range(own[-1] + 1, len(results)):
            for entry in body(index).get("finding_dispositions") or []:
                reports[entry["id"]] = entry
        earlier = []
        for finding in said:
            if finding.get("severity") == "blocking":
                report = reports.get(finding["id"], {})
                earlier.append({
                    **finding, "outcome": report.get("outcome", "not-reported"),
                    **({"note": report["note"]} if report.get("note") else {}),
                })
        earlier += [f for f in said if f.get("severity") == "advisory"]
        accepted: dict[str, dict[str, Any]] = {}
        for index in own:
            for finding in body(index)["findings"]:
                if finding.get("severity") == ACCEPTED_SEVERITY:
                    accepted[finding["id"]] = finding
        return earlier + [accepted[key] for key in sorted(accepted)]

    def _read_recorded_result(
        self, run_id: str, entry: dict[str, Any], current: str
    ) -> dict[str, Any]:
        """Read a recorded result a packet must forward from, or fail closed."""
        result_path = self.repo_root / entry["path"]
        if not result_path.is_file():
            raise WorkflowError(
                f"run {run_id}: the recorded result "
                f"{entry['path']} that triggered "
                f"{current} is missing; the findings this packet must "
                f"forward cannot be reconstructed"
            )
        recorded = result_path.read_bytes()
        if hashlib.sha256(recorded).hexdigest() != entry["hash"]:
            raise WorkflowError(
                f"run {run_id}: the recorded result {entry['path']} no "
                f"longer matches its recorded hash; it has been "
                f"replaced since the run received it"
            )
        return json.loads(recorded.decode("utf-8"))

    # --- Internal: gates ---

    def _run_gate(
        self,
        workflow: dict[str, Any],
        stage: dict[str, Any],
        state: dict[str, Any],
        run_id: str,
    ) -> dict[str, Any]:
        """Run deterministic gate checks and return a structured result.

        Only the untouched per-check logs are written here. The result itself
        is persisted with the transition it produces, like any other result.

        The checks run one after another, and must. Running them together was
        tried, on the reasoning that a check is one command judged by its exit
        code and so reads the tree and writes only its own log. That reasoning
        does not survive reading the checks this repository actually declares:
        `mechanical-gates` runs `make doc DOC={proper}` and `make doc
        DOC={proper}-synthesis`, two `make` invocations into one
        `build/{provider}/` tree with no lock between them, and
        `publication-gates` includes `make check-web-editions-current`, which
        begins by removing a fixed directory that its twenty siblings would
        then be racing. The timeout is the other half of it: the budget is
        wall-clock, and a check that fits alone can miss it while twenty
        siblings share the machine, surfacing as a blocking finding rather
        than as the scheduling problem it is.

        A command runs through a shell in a session of its own, and a timeout
        kills that whole process group. Killing only the shell left the
        command it had started running, unowned, beside every later check.
        """
        checks = stage.get("checks", [])
        # A gate command names the run's arguments and, under the reserved
        # `run.` namespace, the run itself: a check that must hold a document
        # against the run producing it has no other way to know which run that
        # is.
        args = _gate_substitutions(workflow, state)
        findings = []
        all_passed = True
        stage_iter = _current_packet(state, stage["id"])["iteration"]
        log_dir = self.run_dir(run_id) / "gate-logs"
        if stage.get("verify_review_inputs"):
            stale = self._stale_reviews(
                workflow, state, stage.get("review_input_stages"), first=True)
            if stale:
                return {"disposition": FAIL, "findings": stale,
                        "stage": stage["id"], "iteration": stage_iter}

        for check in checks:
            check_id = check["id"]
            finding_count = len(findings)
            command_template = check["command"]
            # Arguments are shell-quoted: a document id is data, never a place
            # to continue the command from.
            command = _substitute_args(command_template, args, quote=True)
            try:
                proc = _run_gate_command(command, self.repo_root)
                log_dir.mkdir(parents=True, exist_ok=True)
                (log_dir / f"{stage['id']}-{stage_iter:04d}-{check_id}.log"
                 ).write_text(
                    f"$ {command}\nexit {proc.returncode}\n"
                    f"--- stdout ---\n{proc.stdout}\n"
                    f"--- stderr ---\n{proc.stderr}\n",
                    encoding="utf-8",
                )
                if proc.returncode != 0:
                    all_passed = False
                    detail = (self._portable_output(proc.stderr)
                              or self._portable_output(proc.stdout))
                    findings.append({
                        "id": f"GATE-{check_id.upper()}",
                        "severity": "blocking",
                        "check": check_id,
                        "problem": (
                            f"command exited {proc.returncode}: "
                            f"{detail[:GATE_PROBLEM_LIMIT]}"
                        ),
                        "required_result": check.get(
                            "required_result",
                            f"command must exit 0: {command}"
                        ),
                    })
            except subprocess.TimeoutExpired:
                all_passed = False
                findings.append({
                    "id": f"GATE-{check_id.upper()}",
                    "severity": "blocking",
                    "check": check_id,
                    "problem": (f"command timed out after "
                                f"{GATE_TIMEOUT_SECONDS}s: {command}"),
                    "required_result": check.get(
                        "required_result",
                        f"command must complete within "
                        f"{GATE_TIMEOUT_SECONDS}s: {command}"
                    ),
                })
            except OSError as error:
                all_passed = False
                findings.append({
                    "id": f"GATE-{check_id.upper()}",
                    "severity": "blocking",
                    "check": check_id,
                    "problem": f"command failed to execute: {error}",
                    "required_result": check.get(
                        "required_result",
                        f"command must be executable: {command}"
                    ),
                })

            if REPAIR_TARGET in check:
                for finding in findings[finding_count:]:
                    finding[REPAIR_TARGET] = check[REPAIR_TARGET]

        return {
            "disposition": PASS if all_passed else FAIL,
            "findings": findings,
            "stage": stage["id"],
            "iteration": stage_iter,
        }

    def _portable_output(self, text: str) -> str:
        """Strip host-specific detail out of subprocess output.

        Gate findings are forwarded into the next packet, so anything a check
        prints is hashed guidance. An absolute path made the same repository
        at two locations emit two different packets for the same failure. The
        untouched output is kept under the run's gate-logs/ instead.
        """
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        for actual, token in (
            (str(self.repo_root), "<repo>"),
            (str(Path.home()), "<home>"),
        ):
            if actual not in ("", "/"):
                text = text.replace(actual, token)
        return "\n".join(line.rstrip() for line in text.strip().split("\n"))

    def _driver_instructions(
        self, workflow: dict[str, Any], stage: dict[str, Any],
        state: dict[str, Any], packet: dict[str, Any],
        portable_path: bool = False,
    ) -> str:
        """The exact next command, so no driver has to choose one."""
        run_id = state["run_id"]
        packet_path = (
            packet["path"].relative_to(self.repo_root).as_posix()
            if portable_path else str(packet["path"])
        )
        doc_arg = workflow.get("document_argument")
        doc = state["normalized_args"].get(doc_arg, "<doc-id>") if doc_arg \
            else "<doc-id>"
        prefix = f"tools/tpt {workflow['id']} {shlex.quote(doc)}"
        # A retired run's bootstrap is compared with these bytes.
        onward = "" if workflow.get(RETIRED) else " --through-gates"
        usage = "" if workflow.get(RETIRED) else (
            " [--usage '{\"model\":...,\"input_tokens\":...,"
            "\"output_tokens\":...,\"cached_tokens\":...,\"seconds\":...}']"
        )
        if stage["type"] == GATE:
            return (
                f"EXECUTION POLICY: PROGRAM GATE\n"
                f"\n"
                f"This stage is run by tpt. Do not start any subagent for it.\n"
                f"\n"
                f"1. This stage is a program gate. No AI worker runs it.\n"
                f"2. Run: {prefix} advance {run_id} --run-gate{onward}\n"
                f"3. Follow the next packet tpt emits.\n"
                f"4. Stop only at ACCEPTED or BLOCKED."
            )

        effort = _stage_effort(workflow, stage)
        at_effort = f" at reasoning effort {effort}" if effort else ""
        effort_rule = (
            f"Run it at reasoning effort {effort}. That level is workflow "
            f"data, not a host choice: do not raise or lower it.\n"
            if effort else ""
        )

        lanes = packet.get("lanes") or []
        ahead = packet.get(LOOKAHEAD)
        early = packet.get("early_result")
        note = ""
        if ahead:
            note = (
                f"\n\nLOOK-AHEAD: you may start {ahead['stage']} now as well, "
                f"with one more fresh subagent given exactly the contents of "
                f"{ahead['path']}. If you already started one on a packet with "
                f"hash {ahead['hash']}, keep that one. Let both finish before "
                f"step 4: they write in the same leaf, and the next gate reads "
                f"all of it. Keep the early result until tpt asks for "
                f"{ahead['stage']}."
            )
        elif early == "submit":
            note = (
                "\n\nLOOK-AHEAD: this packet is identical to the one compiled "
                "early. If you ran that one, do not start another subagent; "
                "submit its result at step 4."
            )
        elif early == "discard":
            note = (
                "\n\nLOOK-AHEAD: this packet differs from the one compiled "
                "early. Discard any early result and run this one."
            )
        if not lanes:
            return (
                f"EXECUTION POLICY: SINGLE\n"
                f"\n"
                f"Start exactly one fresh subagent.\n"
                f"{effort_rule}"
                f"Give it exactly the packet specified below.\n"
                f"Do not launch additional agents for this stage.\n"
                f"\n"
                f"1. Start exactly one fresh subagent{at_effort}.\n"
                f"2. Give it exactly the contents of {packet_path}.\n"
                f"3. Require its structured result as JSON at a path you "
                f"choose. The result must carry \"stage\": \"{stage['id']}\" "
                f"and \"iteration\": {packet['iteration']}.\n"
                f"4. Run: {prefix} advance {run_id} --result <path>{onward}{usage}\n"
                f"5. Follow the next packet tpt emits.\n"
                f"6. Stop only at ACCEPTED or BLOCKED."
                f"{note}"
            )

        count = len(lanes)
        lane_effort = {
            entry["id"]: _stage_effort(workflow, stage, entry)
            for entry in _stage_lanes(stage)
        }
        roster = "\n".join(
            f"  {lane['lane_index']}. {lane['lane']}\n"
            + (f"     effort: {lane_effort[lane['lane']]}\n"
               if lane_effort.get(lane["lane"]) else "")
            + f"     packet: {self._packet_display_path(lane, portable_path)}\n"
            f"     lane_packet_hash: {lane['hash']}"
            for lane in lanes
        )
        flags = " ".join(
            f"--lane-result {lane['lane']}=<path>" for lane in lanes
        )
        return (
            f"EXECUTION POLICY: FANOUT / HOST-MAX\n"
            f"\n"
            f"Launch one fresh subagent for each workflow-defined lane.\n"
            f"Run each lane at the reasoning effort its roster entry names. "
            f"That level is workflow data, not a host choice: do not raise or "
            f"lower it, and do not level the lanes to one effort because they "
            f"run together.\n"
            f"Use the maximum concurrent subagent capacity supported by this "
            f"host.\n"
            f"If all lanes cannot run simultaneously, execute them in "
            f"deterministic batches.\n"
            f"Do not invent, omit, combine, or subdivide lanes.\n"
            f"Give every lane a working area of its own, disjoint from every "
            f"other lane's, for any file it writes outside its result. Lanes "
            f"that run together otherwise share one default working area, "
            f"where a sibling can overwrite a lane's scripts or intermediate "
            f"output and neither lane is told.\n"
            f"Associate every result with its declared lane id.\n"
            f"Completion order must not affect result ordering or successor "
            f"guidance.\n"
            f"\n"
            f"LANES ({count}, in canonical order):\n"
            f"{roster}\n"
            f"\n"
            f"1. Start exactly {count} fresh subagents, one per lane listed "
            f"above and none besides, each at the reasoning effort its roster "
            f"entry names. Give each one exactly the contents of its own lane "
            f"packet and the location of its own working area, disjoint from "
            f"every other lane's, and nothing else.\n"
            f"2. Run as many of those lanes at once as this host supports, up "
            f"to all {count} simultaneously. If this host supports fewer "
            f"concurrent subagents than there are lanes, take the lanes in the "
            f"canonical order above, run one batch at the host maximum, then "
            f"the next batch, until every lane has completed. Batching changes "
            f"no lane id, no lane order, and no lane packet byte.\n"
            f"3. Require each lane's structured result as JSON at a path you "
            f"choose. Each result must carry \"stage\": \"{stage['id']}\", "
            f"\"iteration\": {packet['iteration']}, \"lane\": its own lane id, "
            f"and \"lane_packet_hash\": that lane's lane_packet_hash above.\n"
            f"4. Run: {prefix} advance {run_id} {flags}{onward}{usage}\n"
            f"5. Follow the next packet tpt emits.\n"
            f"6. Stop only at ACCEPTED or BLOCKED.\n"
            f"\n"
            f"tpt performs the join itself, in the canonical lane order above. "
            f"Do not summarize, merge, reconcile, reorder, or edit any lane "
            f"result, and do not supplement a lane's work yourself. A lane "
            f"that cannot do its work returns BLOCKED in its own structured "
            f"result; the workflow decides what that means."
        )

    def _packet_display_path(
        self, packet: dict[str, Any], portable_path: bool
    ) -> str:
        """A packet path as guidance names it: portable for the bootstrap."""
        return (
            packet["path"].relative_to(self.repo_root).as_posix()
            if portable_path else str(packet["path"])
        )

    # --- Internal: events ---

    def _emit_event(self, run_id: str, event: dict[str, Any]) -> None:
        """Append an event to the run's events.jsonl."""
        path = self.run_dir(run_id) / "events.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        line = json.dumps(event, sort_keys=True, ensure_ascii=False)
        with open(path, "a", encoding="utf-8") as f:
            f.write(line + "\n")


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

def _validate_workflow(data: dict[str, Any], path: Path) -> None:
    """Validate the structural integrity of a workflow definition."""
    required_keys = {"id", "version", "stages"}
    missing = required_keys - set(data)
    if missing:
        raise WorkflowError(f"{path}: missing keys: {', '.join(sorted(missing))}")

    if not isinstance(data["id"], str) or not data["id"]:
        raise WorkflowError(f"{path}: id must be a nonempty string")
    if not isinstance(data["version"], int) or data["version"] < 1:
        raise WorkflowError(f"{path}: version must be a positive integer")
    if not isinstance(data["stages"], list) or not data["stages"]:
        raise WorkflowError(f"{path}: stages must be a nonempty list")

    _validate_effort(path, data["id"], "default_effort",
                     data.get("default_effort"))

    retired = data.get(RETIRED)
    if retired is not None and not (
        isinstance(retired, dict)
        and set(retired) == RETIRED_KEYS
        and all(isinstance(retired[key], str) and retired[key].strip()
                for key in RETIRED_KEYS)
        and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", retired["on"])
        and retired["successor"] != data["id"]
    ):
        raise WorkflowError(
            f"{path}: '{RETIRED}' declares exactly an 'on' date (YYYY-MM-DD), "
            f"a 'successor' workflow other than this one, and a 'reason'"
        )

    for arg_name in data.get("argument_schema", {}):
        if str(arg_name).startswith(RUN_IDENTITY_PREFIX):
            raise WorkflowError(
                f"{path}: argument {arg_name!r} is in the reserved "
                f"`{RUN_IDENTITY_PREFIX}` namespace, which a gate command "
                f"uses to name the run's own identity"
            )

    _validate_derived_arguments(path, data)

    doc_arg = data.get("document_argument")
    if doc_arg is not None and doc_arg not in data.get("argument_schema", {}):
        raise WorkflowError(
            f"{path}: document_argument {doc_arg!r} is not in argument_schema"
        )

    discovery = data.get("document_discovery")
    if discovery is not None:
        if not isinstance(discovery, dict) \
                or set(discovery) - {"search", "marker", "id_drops_leading",
                                     "validator"} \
                or not isinstance(discovery.get("search"), str) \
                or not discovery.get("search") \
                or type(discovery.get("id_drops_leading")) is not int \
                or discovery["id_drops_leading"] < 0 \
                or ("validator" in discovery
                    and not (isinstance(discovery["validator"], str)
                             and discovery["validator"])):
            raise WorkflowError(
                f"{path}: 'document_discovery' declares a 'search' glob, an "
                f"integer 'id_drops_leading', and optionally a 'marker' file "
                f"and a 'validator' command"
            )

    stage_ids = set()
    for i, stage in enumerate(data["stages"]):
        if not isinstance(stage, dict):
            raise WorkflowError(f"{path}: stages[{i}] must be an object")
        sid = stage.get("id")
        if not isinstance(sid, str) or not sid:
            raise WorkflowError(f"{path}: stages[{i}].id must be a nonempty string")
        if sid in stage_ids:
            raise WorkflowError(f"{path}: duplicate stage id: {sid}")
        stage_ids.add(sid)

        _validate_effort(path, sid, "effort", stage.get("effort"))

        stype = stage.get("type")
        if stype not in (LINEAR, EVALUATOR, BOUNDED_REVISION, GATE):
            raise WorkflowError(
                f"{path}: stages[{i}].type must be one of: "
                f"{LINEAR}, {EVALUATOR}, {BOUNDED_REVISION}, {GATE}"
            )

        if stype == LINEAR:
            if "next" not in stage:
                raise WorkflowError(f"{path}: {sid}: linear stage requires 'next'")
        elif stype == EVALUATOR:
            for key in ("pass_transition", "fail_transition", "max_iterations"):
                if key not in stage:
                    raise WorkflowError(
                        f"{path}: {sid}: evaluator stage requires '{key}'"
                    )
        elif stype == BOUNDED_REVISION:
            for key in ("revision_target", "next"):
                if key not in stage:
                    raise WorkflowError(
                        f"{path}: {sid}: bounded-revision stage requires '{key}'"
                    )
        elif stype == GATE:
            if "effort" in stage:
                raise WorkflowError(
                    f"{path}: {sid}: a gate runs no agent, so it declares no "
                    f"reasoning 'effort'"
                )
            for key in ("pass_transition", "fail_transition", "max_iterations"):
                if key not in stage:
                    raise WorkflowError(
                        f"{path}: {sid}: gate stage requires '{key}'"
                    )
            if "checks" not in stage or not isinstance(stage["checks"], list):
                raise WorkflowError(f"{path}: {sid}: gate stage requires 'checks' list")

        if SEALED in stage:
            if (stype != EVALUATOR or _stage_lanes(stage)
                    or not isinstance(stage["review_input_command"], str)
                    or not stage["review_input_command"].strip()
                    or stage.get("review_input_repair_target") not in
                    {route.get(REPAIR_TARGET) for route in stage.get(REPAIR_ROUTES, [])}):
                raise WorkflowError(f"{path}: {sid}: review inputs require a single evaluator, a command and an admitted repair target")
        if "verify_review_inputs" in stage and (stype != GATE or stage["verify_review_inputs"] is not True):
            raise WorkflowError(f"{path}: {sid}: verify_review_inputs requires a program gate and true")
        if "review_input_stages" in stage:
            selected = stage["review_input_stages"]
            if stype != GATE or stage.get("verify_review_inputs") is not True:
                raise WorkflowError(f"{path}: {sid}: review_input_stages requires a gate verifying review inputs")
            if (not isinstance(selected, list) or not selected
                    or any(not isinstance(value, str) or not value for value in selected)
                    or len(set(selected)) != len(selected)):
                raise WorkflowError(f"{path}: {sid}: review_input_stages must be a nonempty list of unique stage IDs")

        _validate_conditional_fragments(
            path, sid, stage, set(data.get("argument_schema", {})))
        _validate_execution(path, sid, stype, stage)
        _validate_repair_routes(path, sid, stype, stage)
        _validate_repairs(path, sid, stage)
        _validate_iteration_bounds(path, sid, stage)
        _validate_stage_flags(path, sid, stage)

    # Validate transitions point to valid stages or terminal states
    accepting = []
    stages_by_id = {stage["id"]: stage for stage in data["stages"]}
    order = list(stages_by_id)
    for stage in data["stages"]:
        if LOOKAHEAD not in stage:
            continue
        ahead = stages_by_id.get(stage[LOOKAHEAD])
        if (ahead is None or not order.index(stage["id"])
                or order.index(ahead["id"]) <= order.index(stage["id"])
                or any(one["type"] != LINEAR or _stage_lanes(one)
                       for one in (stage, ahead))):
            raise WorkflowError(
                f"{path}: {stage['id']}: '{LOOKAHEAD}' names a later {LINEAR} "
                f"stage run by one agent, from another such stage that is not "
                f"the first"
            )
    for stage in data["stages"]:
        sid = stage["id"]
        for selected_id in stage.get("review_input_stages", []):
            selected = stages_by_id.get(selected_id)
            if (selected is None or selected["type"] != EVALUATOR
                    or not selected.get("review_input_command")):
                raise WorkflowError(f"{path}: {sid}: review_input_stages references an unknown or unsealed evaluator: {selected_id}")
        targets = [
            (tkey, stage[tkey])
            for tkey in ("next", "pass_transition", "fail_transition")
            if tkey in stage
        ]
        targets += [
            (f"{REPAIR_ROUTES}[{index}].transition", route["transition"])
            for index, route in enumerate(stage.get(REPAIR_ROUTES) or [])
        ]
        for tkey, target in targets:
            if target not in stage_ids and target not in (ACCEPTED, BLOCKED):
                raise WorkflowError(
                    f"{path}: {sid}.{tkey} points to unknown stage: {target}"
                )
            if target == ACCEPTED:
                accepting.append((sid, tkey, stage["type"]))

    # Acceptance is the one transition no agent may attest. A stage whose
    # result comes from an AI worker cannot name ACCEPTED, because then the
    # worker's own PASS would be the whole of the acceptance decision. Only a
    # program gate, whose result tpt composes from checks it ran itself, may.
    for sid, tkey, stype in accepting:
        if stype != GATE:
            raise WorkflowError(
                f"{path}: {sid}.{tkey} is {ACCEPTED}, but {sid} is a {stype} "
                f"stage; only a {GATE} stage may accept a run"
            )
    if not accepting:
        raise WorkflowError(
            f"{path}: no stage transitions to {ACCEPTED}; the workflow has no "
            f"way to succeed"
        )


def _validate_repairs(
    path: Path, sid: str, stage: dict[str, Any]
) -> None:
    """A stage's declared repair ownership is a list of distinct targets."""
    if REPAIRS not in stage:
        return
    repairs = stage[REPAIRS]
    if not isinstance(repairs, list) or not repairs:
        raise WorkflowError(
            f"{path}: {sid}: '{REPAIRS}' must be a nonempty list of repair "
            f"targets this stage owns"
        )
    seen: set[str] = set()
    for index, target in enumerate(repairs):
        if not isinstance(target, str) or not target:
            raise WorkflowError(
                f"{path}: {sid}: {REPAIRS}[{index}] must be a nonempty string"
            )
        if target in seen:
            raise WorkflowError(
                f"{path}: {sid}: duplicate repair ownership: {target}"
            )
        seen.add(target)


def _validate_stage_flags(
    path: Path, sid: str, stage: dict[str, Any]
) -> None:
    """The per-stage switches are booleans, on stages they mean something to."""
    for key in ("reports_repairs", "records_standing_findings",
                SKIP_WHEN_UNADDRESSED, REQUIRED_FOR_ACCEPTANCE):
        if key in stage and not isinstance(stage[key], bool):
            raise WorkflowError(
                f"{path}: {sid}: '{key}' must be true or false"
            )
    if stage.get(SKIP_WHEN_UNADDRESSED) and (
            stage["type"] != LINEAR or not stage.get(REPAIRS)):
        raise WorkflowError(
            f"{path}: {sid}: '{SKIP_WHEN_UNADDRESSED}' needs a {LINEAR} stage "
            f"that declares what it '{REPAIRS}'; otherwise no finding could be "
            f"addressed to it"
        )
    if REQUIRED_FOR_ACCEPTANCE in stage and stage["type"] != GATE:
        raise WorkflowError(
            f"{path}: {sid}: only a {GATE} may declare "
            f"'{REQUIRED_FOR_ACCEPTANCE}'"
        )


def _validate_iteration_bounds(
    path: Path, sid: str, stage: dict[str, Any]
) -> None:
    """The two budgets a looping stage is bounded by, if it declares them.

    `max_iterations` bounds repetition; `max_total_iterations` is the absolute
    ceiling on consecutive failures and defaults to twice it. A ceiling below
    the repeat budget could never be reached by anything the repeat budget did
    not stop first, so declaring one is a mistake worth refusing at load.

    `max_novel_iterations` bounds the third counter: consecutive failures that
    repeated nothing and left nothing unrepaired. It is undeclared by default
    and bounds nothing when it is, because a stage whose evaluator is cheap has
    no reason to stop early. It may sit below `max_iterations` -- the two count
    different things and neither implies the other, so no ordering between
    them is a mistake.
    """
    novel = stage.get("max_novel_iterations")
    if novel is not None and (type(novel) is not int or novel < 1):
        raise WorkflowError(
            f"{path}: {sid}: 'max_novel_iterations' must be a positive integer"
        )
    if "max_iterations" not in stage and "max_total_iterations" not in stage:
        return
    max_iter = stage.get("max_iterations", 3)
    if type(max_iter) is not int or max_iter < 1:
        raise WorkflowError(
            f"{path}: {sid}: 'max_iterations' must be a positive integer"
        )
    if "max_total_iterations" not in stage:
        return
    ceiling = stage["max_total_iterations"]
    if type(ceiling) is not int or ceiling < max_iter:
        raise WorkflowError(
            f"{path}: {sid}: 'max_total_iterations' must be an integer of at "
            f"least 'max_iterations' ({max_iter}); a lower ceiling can never "
            f"be reached, because the repeat budget stops the stage first"
        )


def _validate_effort(
    path: Path, sid: str, field: str, value: Any
) -> None:
    """A declared reasoning effort is one of the levels, or is not declared.

    A level the engine does not know reaches a host as a word it will either
    ignore or guess at, and a stage silently run at the host's own default is
    the ungoverned dispatch this file exists to prevent.
    """
    if value is None:
        return
    if not isinstance(value, str) or value not in EFFORT_LEVELS:
        raise WorkflowError(
            f"{path}: {sid}: {field} must be one of: "
            f"{', '.join(EFFORT_LEVELS)}"
        )


def _validate_execution(
    path: Path, sid: str, stype: str, stage: dict[str, Any]
) -> None:
    """Every stage declares, as workflow data, who executes it and how many.

    Leaving this to the host left the one decision the engine exists to own —
    what work is dispatched to whom — outside the deterministic sequence. A
    host could run an evaluator as one agent or as five of its own invention,
    and nothing recorded which had happened.
    """
    execution = stage.get("execution")
    if not isinstance(execution, dict):
        raise WorkflowError(
            f"{path}: {sid}: stage requires an 'execution' policy object"
        )
    mode = execution.get("mode")

    if stype == GATE:
        # A gate is run by tpt. Letting one name an agent mode would put a
        # subagent between the engine and a check the engine runs itself.
        if mode != PROGRAM:
            raise WorkflowError(
                f"{path}: {sid}: a {GATE} stage must declare execution mode "
                f"{PROGRAM!r}, not {mode!r}; a program gate is run by tpt and "
                f"may not declare an agent execution mode"
            )
        if set(execution) != {"mode"}:
            raise WorkflowError(
                f"{path}: {sid}: a {PROGRAM} execution policy declares "
                f"nothing but 'mode'"
            )
        return

    if mode == PROGRAM:
        raise WorkflowError(
            f"{path}: {sid}: execution mode {PROGRAM!r} is for {GATE} stages "
            f"only; {sid} is a {stype} stage"
        )
    if mode not in AGENT_MODES:
        raise WorkflowError(
            f"{path}: {sid}: execution mode must be one of: "
            f"{', '.join(AGENT_MODES)}"
        )

    if mode == SINGLE:
        if set(execution) != {"mode"}:
            raise WorkflowError(
                f"{path}: {sid}: a {SINGLE} execution policy declares nothing "
                f"but 'mode'"
            )
        return

    if set(execution) != {"mode", "parallelism", "join", "lanes"}:
        raise WorkflowError(
            f"{path}: {sid}: a {FANOUT} execution policy declares exactly "
            f"'mode', 'parallelism', 'join', and 'lanes'"
        )
    if execution["parallelism"] != HOST_MAX:
        raise WorkflowError(
            f"{path}: {sid}: fan-out parallelism must be {HOST_MAX!r}"
        )
    if execution["join"] != STRICT_UNION:
        raise WorkflowError(
            f"{path}: {sid}: fan-out join must be {STRICT_UNION!r}"
        )
    lanes = execution["lanes"]
    if not isinstance(lanes, list) or len(lanes) < 2:
        raise WorkflowError(
            f"{path}: {sid}: a {FANOUT} stage declares at least two lanes; "
            f"one lane is a {SINGLE} stage"
        )
    seen: set[str] = set()
    for index, lane in enumerate(lanes):
        if not isinstance(lane, dict) \
                or set(lane) - {"id", "fragments", "effort"} \
                or "id" not in lane:
            raise WorkflowError(
                f"{path}: {sid}: lanes[{index}] declares an 'id' and "
                f"optionally 'fragments' and 'effort', and nothing else"
            )
        lane_id = lane["id"]
        if not isinstance(lane_id, str) or not lane_id \
                or not all(c in _LANE_ID_CHARS for c in lane_id):
            raise WorkflowError(
                f"{path}: {sid}: lanes[{index}].id must be a nonempty "
                f"lowercase-kebab identifier"
            )
        if lane_id in seen:
            raise WorkflowError(
                f"{path}: {sid}: duplicate lane id: {lane_id}"
            )
        seen.add(lane_id)
        _validate_effort(
            path, sid, f"lanes[{index}].effort", lane.get("effort")
        )
        fragments = lane.get("fragments", [])
        if not isinstance(fragments, list) or not all(
            isinstance(name, str) and name for name in fragments
        ):
            raise WorkflowError(
                f"{path}: {sid}: lanes[{index}].fragments must be a list of "
                f"fragment paths"
            )


# A misspelling of an existing name and a new name from the same family score
# almost alike, because these ids share most of their text. Two things tell
# them apart, and a token needs only one: a near-certain match stands on its
# own, and short of that the best match must lead the next by a distance. A
# one-character slip scores about 0.98 against the name it came from, while a
# genuinely new name in the same family tops out around 0.89 and is barely
# ahead of its neighbours.
_NEAREST_FLOOR = 0.6
_NEAREST_CERTAIN = 0.9
_NEAREST_MARGIN = 0.1


def _nearest_document(token: str, documents: list[str]) -> str | None:
    """The one document a token is probably a misspelling of, if any."""
    scored = sorted(
        (
            difflib.SequenceMatcher(
                None, token, document.rsplit("/", 1)[-1]
            ).ratio(),
            document,
        )
        for document in documents
    )
    if not scored or scored[-1][0] < _NEAREST_FLOOR:
        return None
    if scored[-1][0] >= _NEAREST_CERTAIN:
        return scored[-1][1]
    if len(scored) > 1 and scored[-1][0] - scored[-2][0] < _NEAREST_MARGIN:
        return None
    return scored[-1][1]


def _may_forward(stage: dict[str, Any], disposition: Any) -> bool:
    """Whether this stage, ending this way, forwards anything to its successor.

    The mirror of the cases `_extract_prior_findings` acts on, decided from
    the transition record alone.
    """
    if stage["type"] in (EVALUATOR, GATE):
        return disposition in (CHANGES_REQUIRED, FAIL)
    return (
        stage["type"] == LINEAR
        and bool(_stage_lanes(stage))
        and disposition == PASS
    )


def _escalation_note(state: dict[str, Any]) -> str:
    """The one line a terminal message owes the escalation ledger.

    A run that ends without saying it found something only a maintainer can
    fix has lost the finding as surely as discarding it would have.
    """
    escalations = state.get("escalations") or []
    if not escalations:
        return ""
    named = ", ".join(
        f"{entry['finding'].get('id', '(unidentified)')} "
        f"-> {entry.get('escalated_to') or '(unnamed artifact)'}"
        for entry in escalations
    )
    return (
        f" {len(escalations)} escalation"
        f"{'' if len(escalations) == 1 else 's'} stand for a maintainer, in "
        f"no artifact this run may write: {named}."
    )


def _document_root(
    workflow: dict[str, Any], args: dict[str, Any]
) -> str | None:
    """The repo-relative root of the thing under work, or None.

    Built from the workflow's own `document_root` template, so the engine
    states a path without knowing anything about what a proper leaf is. A
    workflow that declares no template gets no header line rather than a
    guessed one.
    """
    template = workflow.get("document_root")
    if not template:
        return None
    try:
        return template.format(**args)
    except (KeyError, IndexError):
        return None


def _standing_findings(
    repo_root: Path | None, document_root: str | None
) -> list[dict[str, Any]]:
    """Blocking findings a previous production left standing, or [].

    An absent file means no previous production recorded anything, and is not
    an error: it is the ordinary state of a leaf nobody has evaluated.

    **Nothing in the engine reads this into a packet, deliberately.** It was
    briefly read at seed, to give a pipeline beginning after research the
    carry-forward it has no stage for. That was wrong three ways at once and a
    cold review found all three: the pristine recompile in
    `_load_verified_bootstrap` did not know about the argument, so a run seeded
    against a non-empty record could never be seeded again -- breaking the
    idempotency `OPERATOR.md` promises and a whole suite tests; the file is
    untracked working-tree state that no `repo_commit` moves with and no
    `workflow_source_digest` covers, so the same run id could produce different
    bootstrap bytes; and on the full pipeline the findings reached only the
    `seed` stage's packet, unfiltered by `repair_target`.

    Carrying findings between productions still wants doing. It wants doing
    where the run's identity can cover it: either an operator subcommand whose
    output is committed, so `repo_commit` moves with it, or the record's own
    hash in `compute_run_id` and in the acceptance audit. Until then this is a
    record for people to read, and the format it defines.
    """
    if not document_root or repo_root is None:
        return []
    path = repo_root / document_root / STANDING_FINDINGS_PATH
    if not path.is_file():
        return []
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        # A record this run cannot read is a record it must not guess at. The
        # run proceeds with nothing carried, which is the state it would have
        # been in without the file at all.
        return []
    standing = []
    for entry in data.get("findings", []) or []:
        if not isinstance(entry, dict):
            continue
        standing.append({
            # `stage` since schema 4, where the record holds every stage that
            # spoke: what stands against the leaf is the union, and which stage
            # said so travels with the finding rather than with the file.
            key: entry[key] for key in (
                "stage", "id", "lane", "severity", "location", "problem",
                "required_result", "repair_target",
            ) if key in entry
        })
    return standing


def _as_int(value: Any) -> int:
    """An integer for a TOML count, from whatever a record actually holds.

    The counts and iterations in a record on disk were written by this engine,
    but the file is in the working tree a person edits, and a hand-edited
    `iteration = "3"` must not raise inside the one write the engine makes
    outside `build/`.
    """
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def _read_standing_record(path: Path) -> dict[str, Any]:
    """The record already on disk, with every entry attributed to a stage.

    The reader half of the merge. It answers for every schema a leaf in the
    tree can carry:

    - Schema 4 entries name their own `stage`, and `[[stages]]` carries the
      per-stage headers.
    - Schema 1, 2 and 3 records were rewritten whole by one stage and name it
      in a top-level `stage`, so every entry in such a file belongs to that
      stage: it is attributed there and its header becomes that stage's
      `[[stages]]` entry. Nothing in an older file is discarded, and the stage
      that wrote it is the stage that can supersede it.
    - A file that names no stage at all -- only a hand-edited one can --
      has its entries attributed to `UNRECORDED_STAGE`, which no stage will
      ever supersede, rather than being silently dropped.
    - A file that will not parse, or will not decode, carries nothing. A record
      this engine cannot read is one it must not guess at, which is the rule
      `_standing_findings` follows for the same bytes.

    Only the keys the writer writes come back, so a merge cannot smuggle an
    unknown key into the record it rewrites.
    """
    record: dict[str, Any] = {
        "stages": {}, "findings": [], "accepted": [], "advisories": [],
        "observations": [],
    }
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError, UnicodeError):
        return record
    if not isinstance(data, dict):
        return record
    named_stage = str(data.get("stage", "") or "")
    default_stage = named_stage or UNRECORDED_STAGE
    for table, keys in (
        ("findings", ("id", "lane", "severity", "location", "problem",
                      "required_result", "repair_target")),
        ("accepted", ("id", "lane", "severity", "location", "problem",
                      "required_result", "accepted_because")),
        ("advisories", ("id", "lane", "severity", "location", "problem",
                        "required_result")),
        ("observations", ("lane", "location", "note")),
    ):
        for entry in data.get(table, []) or []:
            if not isinstance(entry, dict):
                continue
            kept = {key: entry[key] for key in keys if key in entry}
            kept["stage"] = str(entry.get("stage", "") or "") or default_stage
            record[table].append(kept)
    for entry in data.get("stages", []) or []:
        if not isinstance(entry, dict):
            continue
        owner = str(entry.get("stage", "") or "")
        if not owner:
            continue
        record["stages"][owner] = {
            "stage": owner,
            "iteration": _as_int(entry.get("iteration")),
            "disposition": str(entry.get("disposition", "") or ""),
            "run_id": str(entry.get("run_id", "") or ""),
            "workflow": str(entry.get("workflow", "") or ""),
            "workflow_version": _as_int(entry.get("workflow_version")),
        }
    # The pre-4 header, promoted to the stage it belongs to. Skipped when
    # `[[stages]]` already speaks for that stage, so a schema 4 file's
    # top-level summary of its last write never overwrites the array.
    carries_entries = any(record[table] for table in
                          ("findings", "accepted", "advisories",
                           "observations"))
    if default_stage not in record["stages"] and (
            named_stage or carries_entries):
        record["stages"][default_stage] = {
            "stage": default_stage,
            "iteration": _as_int(data.get("iteration")),
            "disposition": str(data.get("disposition", "") or ""),
            "run_id": str(data.get("run_id", "") or ""),
            "workflow": str(data.get("workflow", "") or ""),
            "workflow_version": _as_int(data.get("workflow_version")),
        }
    return record


def _merge_standing_entries(
    existing: list[dict[str, Any]], stage_id: str,
    raised: list[dict[str, Any]], key_fields: tuple[str, ...],
) -> list[dict[str, Any]]:
    """One stage's entries replaced, every other stage's kept.

    Held by `(stage,) + key_fields` — `(stage, id)` for a finding, an accepted
    finding or an advisory, and `(stage, location, note)` for an observation,
    which has no id. The stage is part of the key because two evaluators cannot
    coordinate their finding ids: each is handed an empty `PRIOR_FINDINGS` and
    mints its own, so a bare id is not an identity across stages.

    Within the recording stage the result is the whole truth and the stage's
    earlier entries are dropped, because the record states what stands now
    rather than a history — that is what made "rewritten whole" the right shape
    for one stage and the wrong shape for two.

    Stages are emitted in id order and entries in the order they were recorded,
    so the file is a function of what was found and not of when the stages ran.
    """
    by_stage: dict[str, dict[tuple[str, ...], dict[str, Any]]] = {}
    for entry in existing:
        owner = str(entry.get("stage", "") or "")
        if owner == stage_id:
            continue
        key = tuple(str(entry.get(field, "")) for field in key_fields)
        by_stage.setdefault(owner, {})[key] = entry
    for entry in raised:
        item = dict(entry)
        item["stage"] = stage_id
        key = tuple(str(item.get(field, "")) for field in key_fields)
        by_stage.setdefault(stage_id, {})[key] = item
    return [entry for owner in sorted(by_stage)
            for entry in by_stage[owner].values()]


def _standing_entry_lines(
    table: str, entry: dict[str, Any], keys: tuple[str, ...]
) -> list[str]:
    """One array-of-tables entry of the standing record, stage first.

    Attribution is written first and unconditionally: an entry whose stage a
    reader cannot see is an entry no stage can be held to and none can replace.
    """
    lines = [
        f"[[{table}]]",
        f"stage = {_toml_string(str(entry.get('stage', '')))}",
    ]
    for key in keys:
        if key in entry:
            lines.append(f"{key} = {_toml_string(str(entry[key]))}")
    lines.append("")
    return lines


def _toml_string(value: str) -> str:
    """One TOML basic string, for prose nobody sanitized on the way in.

    The values here are a lane's own finding text. It quotes the document, so
    it arrives carrying quotation marks, backslashes out of LaTeX, and
    newlines, and it is written to a file another run has to parse. An escaper
    that is merely usually right produces a record that parses as something
    else, or not at all.

    Every quote is escaped in both forms, so the closing delimiter can never be
    read out of the content. That is more escaping than a multi-line string
    strictly needs and it is the reason this is short enough to be obviously
    correct: the earlier version tried to escape only `\"\"\"` and mangled a
    value ending in one.
    """
    text = str(value).replace("\r\n", "\n").replace("\r", "\n")
    # Control characters other than tab and newline are not permitted raw, and
    # `>= 0x20` is not that test: U+007F (DEL) satisfies it and TOML refuses it
    # anyway, so one stray byte in a quoted source made the whole record
    # unparseable -- and the reader, catching the parse error, discarded every
    # well-formed finding in it without a word. A lone surrogate is excluded
    # for the same reason one layer down: it is `str` that cannot be encoded.
    text = "".join(
        ch if ch in "\t\n" or (0x20 <= ord(ch) < 0x7F) or (
            0xA0 <= ord(ch) and not 0xD800 <= ord(ch) <= 0xDFFF
        )
        else "\\u%04x" % ord(ch)
        for ch in text
    )
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    if "\n" not in text:
        return '"' + escaped + '"'
    return '"""\n' + escaped + '"""'


def _blocking_ids(result: dict[str, Any]) -> list[str]:
    """Every blocking finding id in a result, sorted and unique.

    Sorted because the set is compared and reported, never read in the order
    lanes happened to finish in.
    """
    return sorted({
        str(finding.get("id", "(unidentified)"))
        for finding in result.get("findings", []) or []
        if finding.get("severity") == "blocking"
    })


def _validate_retrievals(
    schema: dict[str, Any], finding: dict[str, Any], index: int
) -> None:
    """Every retrieval receipt names the bytes, not the source.

    A finding's `evidence` is prose a later reader checks by hand. A receipt is
    what a machine registers: the exact URL fetched, the digest of what came
    back, its size, and where the lane left it. The library cannot be written
    from prose -- `guidance/sources.md` requires an artifact record to carry
    the bytes' own identity -- and a receipt reconstructed after the lane has
    exited is a guess at a source URL, which is the one thing that must never
    be guessed.

    An empty list is a legitimate receipt: a lane that swept and found nothing,
    or that read only sources the library already registers, retrieved nothing.
    Absence of the field is not, because it cannot be told from either.
    """
    fields = schema.get("retrieval_fields")
    if not fields or "retrievals" not in schema.get("finding_fields", []):
        return
    receipts = finding.get("retrievals")
    if not isinstance(receipts, list):
        raise WorkflowError(
            f"findings[{index}].retrievals must be a list; a finding that "
            f"retrieved nothing carries an empty one"
        )
    for position, receipt in enumerate(receipts):
        if not isinstance(receipt, dict):
            raise WorkflowError(
                f"findings[{index}].retrievals[{position}] must be an object"
            )
        for field in fields:
            if field not in receipt:
                raise WorkflowError(
                    f"findings[{index}].retrievals[{position}] missing "
                    f"required field: {field}"
                )
        digest = receipt.get("sha256")
        if not _is_sha256(digest):
            raise WorkflowError(
                f"findings[{index}].retrievals[{position}].sha256 must be a "
                f"sha256 digest of the bytes actually retrieved"
            )


def _blocking_targets(result: dict[str, Any]) -> dict[str, str]:
    """The repair owner each blocking finding named, by finding id.

    Only the ids `_blocking_ids` reports, so the two always describe the same
    findings. A blocking finding with no `repair_target` -- which is every one
    an evaluator that does not route by owner raises -- is absent here rather
    than present with a placeholder, so that comparing two runs of such a stage
    compares None with None and charges exactly as it always did.
    """
    targets: dict[str, str] = {}
    for finding in result.get("findings", []) or []:
        if finding.get("severity") != "blocking":
            continue
        target = finding.get(REPAIR_TARGET)
        if target is None:
            continue
        targets[str(finding.get("id", "(unidentified)"))] = str(target)
    return targets


def _repair_route(
    stage: dict[str, Any], result: dict[str, Any]
) -> dict[str, Any] | None:
    """The declared route this result's blocking findings select, or None.

    An evaluator can find two different kinds of defect, and they are not
    repaired in the same place. Which one a run goes to is read from a field
    the evaluator set on each blocking finding, not from prose, a filename, a
    finding-id prefix, or anything a controller decides.

    Declaration order is priority order: the first declared target that any
    blocking finding names wins, so a result carrying both kinds takes the
    earlier route. Nothing here reads finding order or completion order, so
    the same result always selects the same route.
    """
    routes = stage.get(REPAIR_ROUTES)
    if not routes:
        return None
    named = {
        finding.get(REPAIR_TARGET)
        for finding in result.get("findings", []) or []
        if finding.get("severity") == "blocking"
    }
    for route in routes:
        if route[REPAIR_TARGET] in named:
            return route
    return None


def _finding_destination(
    stage: dict[str, Any], finding: dict[str, Any]
) -> str:
    """The stage one blocking finding of a routed stage is for."""
    for route in stage[REPAIR_ROUTES]:
        if route[REPAIR_TARGET] == finding.get(REPAIR_TARGET):
            return route["transition"]
    return stage["fail_transition"]


def _early_result(
    before: list[dict[str, Any]], record: dict[str, Any]
) -> str | None:
    """Whether a stage's first packet is the one last compiled ahead for it."""
    if record["iteration"]:
        return None
    for earlier in reversed(before):
        ahead = earlier.get(LOOKAHEAD) or {}
        if ahead.get("stage") == record["stage"]:
            return "submit" if ahead["hash"] == record["hash"] else "discard"
    return None


def _stale_review(result: dict[str, Any]) -> str | None:
    """The review this result says must run again where it stands, if any."""
    return next((finding[STALE_REVIEW]
                 for finding in result.get("findings") or []
                 if STALE_REVIEW in finding), None)


def _validate_repair_routes(
    path: Path, sid: str, stype: str, stage: dict[str, Any]
) -> None:
    """Repair ownership is a closed, ordered list, declared by the workflow.

    An evaluator that can find two kinds of defect needs somewhere to send
    each. Leaving that to a controller reading finding prose would put the
    one decision the routing exists to make back where it started.
    """
    if REPAIR_ROUTES not in stage:
        return
    if stype not in (EVALUATOR, GATE):
        raise WorkflowError(
            f"{path}: {sid}: only an {EVALUATOR} or a {GATE} stage may "
            f"declare '{REPAIR_ROUTES}'; {sid} is a {stype} stage"
        )
    routes = stage[REPAIR_ROUTES]
    if not isinstance(routes, list) or not routes:
        raise WorkflowError(
            f"{path}: {sid}: '{REPAIR_ROUTES}' must be a nonempty list"
        )
    seen: set[str] = set()
    for index, route in enumerate(routes):
        if not isinstance(route, dict) \
                or set(route) != {REPAIR_TARGET, "transition"}:
            raise WorkflowError(
                f"{path}: {sid}: {REPAIR_ROUTES}[{index}] declares exactly "
                f"'{REPAIR_TARGET}' and 'transition'"
            )
        target = route[REPAIR_TARGET]
        if not isinstance(target, str) or not target:
            raise WorkflowError(
                f"{path}: {sid}: {REPAIR_ROUTES}[{index}].{REPAIR_TARGET} "
                f"must be a nonempty string"
            )
        if target in seen:
            raise WorkflowError(
                f"{path}: {sid}: duplicate repair target: {target}"
            )
        seen.add(target)


def _stage_fragments(stage: dict[str, Any],
                     args: dict[str, str]) -> list[str]:
    """The stage's fragments for a run with these arguments, in packet order.

    The stage's own list comes first and unchanged; each `fragments_when`
    entry whose every condition equals the run's argument follows, in
    declaration order.
    """
    paths = list(stage.get("fragments", []))
    for entry in stage.get(FRAGMENTS_WHEN, []):
        if all(args.get(key) == value for key, value in entry["when"].items()):
            paths += list(entry["fragments"])
    return paths


def _validate_conditional_fragments(
    path: Path, sid: str, stage: dict[str, Any], arguments: set[str],
) -> None:
    entries = stage.get(FRAGMENTS_WHEN)
    if entries is None:
        return
    problem = (
        f"{path}: {sid}: '{FRAGMENTS_WHEN}' is a nonempty list of objects, "
        f"each with a nonempty 'when' map from declared argument names to "
        f"string values and a nonempty 'fragments' list"
    )
    if not isinstance(entries, list) or not entries:
        raise WorkflowError(problem)
    for entry in entries:
        if (not isinstance(entry, dict) or set(entry) != {"when", "fragments"}
                or not isinstance(entry["when"], dict) or not entry["when"]
                or any(key not in arguments or not isinstance(value, str)
                       for key, value in entry["when"].items())
                or not isinstance(entry["fragments"], list)
                or not entry["fragments"]
                or any(not isinstance(item, str) or not item
                       for item in entry["fragments"])):
            raise WorkflowError(problem)


def _validate_derived_arguments(path: Path, data: dict[str, Any]) -> None:
    for name, spec in data.get("argument_schema", {}).items():
        if not isinstance(spec, dict) or DERIVED not in spec:
            continue
        if (not isinstance(spec[DERIVED], str) or not spec[DERIVED].strip()
                or spec.get("required") or "default" in spec
                or name == data.get("document_argument")):
            raise WorkflowError(
                f"{path}: argument {name!r}: a derived argument names a "
                f"nonempty command and is neither required, defaulted nor "
                f"the document argument"
            )


def _stage_execution(stage: dict[str, Any]) -> dict[str, Any]:
    """A stage's declared execution policy."""
    execution = stage.get("execution")
    return execution if isinstance(execution, dict) else {}


def _stage_lanes(stage: dict[str, Any]) -> list[dict[str, Any]]:
    """The workflow-defined lanes of a fan-out stage, in canonical order.

    Canonical order is declaration order, and it is the only order anything
    downstream uses: lane packets, lane results, the join, and the successor
    packet all read this list, never the order lanes happened to finish in.
    """
    execution = _stage_execution(stage)
    if execution.get("mode") != FANOUT:
        return []
    return list(execution["lanes"])


def _stage_effort(
    workflow: dict[str, Any], stage: dict[str, Any],
    lane: dict[str, Any] | None = None,
) -> str | None:
    """The reasoning effort the agent for this packet is dispatched at.

    Most specific wins: the lane's own declaration, then the stage's, then
    the workflow default. A gate is run by tpt and has no effort at all.
    """
    if stage.get("type") == GATE:
        return None
    if lane is not None and lane.get("effort"):
        return str(lane["effort"])
    if stage.get("effort"):
        return str(stage["effort"])
    default = workflow.get("default_effort")
    return str(default) if default else None


def _execution_label(stage: dict[str, Any]) -> str:
    """The execution policy as it appears in hashed packet material."""
    execution = _stage_execution(stage)
    mode = execution.get("mode", "")
    if mode == FANOUT:
        return f"{FANOUT}/{execution.get('parallelism', '')}"
    return str(mode)


def _validate_result(
    result: dict[str, Any], schema: dict[str, Any], stage_type: str
) -> None:
    """Validate a result against a schema (structural, dependency-free)."""
    required_fields = schema.get("required_fields", [])
    for field in required_fields:
        if field not in result:
            raise WorkflowError(
                f"result missing required field: {field}"
            )

    # Validate disposition
    disposition = result.get("disposition")
    valid_dispositions = schema.get("valid_dispositions", [])
    if valid_dispositions and disposition not in valid_dispositions:
        raise WorkflowError(
            f"result has invalid disposition: {disposition}; "
            f"expected one of: {', '.join(valid_dispositions)}"
        )

    # Validate findings
    if "findings" in result:
        findings = result["findings"]
        if not isinstance(findings, list):
            raise WorkflowError("result.findings must be a list")
        _validate_unique_result_ids(findings, "findings")
        finding_fields = schema.get("finding_fields", [])
        # A field the engine branches on is required only where it is read.
        # Demanding it of an advisory finding would reject a legitimate note;
        # accepting a blocking finding without it would leave the engine to
        # guess at the one thing it must not guess at.
        blocking_fields = schema.get("blocking_finding_fields", [])
        escalation_fields = schema.get("escalation_finding_fields", [])
        accepted_fields = schema.get("accepted_finding_fields", [])
        finding_enums = schema.get("finding_enums", {})
        for i, finding in enumerate(findings):
            if not isinstance(finding, dict):
                raise WorkflowError(f"findings[{i}] must be an object")
            for field in finding_fields:
                if field not in finding:
                    raise WorkflowError(
                        f"findings[{i}] missing required field: {field}"
                    )
            _validate_retrievals(schema, finding, i)
            if finding.get("severity") == "blocking":
                for field in blocking_fields:
                    if field not in finding:
                        raise WorkflowError(
                            f"findings[{i}] is blocking and missing required "
                            f"field: {field}"
                        )
            elif finding.get("severity") == ACCEPTED_SEVERITY:
                # True, seen, and judged not worth a repair round. The tier
                # exists because the severity rule had only two answers for a
                # real defect -- block, or file advisory -- and an advisory
                # reached no record that outlived the run, so the next cold
                # read met the same defect with no memory of the judgement and
                # raised it again. That is not warehousing, which is a lane
                # holding back a defect it believes blocks; it is a lane
                # putting a decision somewhere it will still be when the next
                # lane arrives.
                for field in accepted_fields:
                    if field not in finding:
                        raise WorkflowError(
                            f"findings[{i}] is accepted and missing required "
                            f"field: {field}. An accepted finding states why "
                            f"the defect is not worth a repair round, because "
                            f"that sentence is the whole of what a later "
                            f"reader has to judge it by."
                        )
                # Accepting a defect is deciding not to route it. Naming an
                # owner would make it blocking wearing a severity that exempts
                # it, which is the failure the escalation rule below guards
                # against in the other direction.
                for field in blocking_fields:
                    if field in finding:
                        raise WorkflowError(
                            f"findings[{i}] is accepted and carries "
                            f"'{field}'; accepting a defect is deciding it "
                            f"needs no repair. Name an owner and it is "
                            f"blocking."
                        )
            elif finding.get("severity") == ESCALATION:
                for field in escalation_fields:
                    if field not in finding:
                        raise WorkflowError(
                            f"findings[{i}] is an escalation and missing "
                            f"required field: {field}"
                        )
                # An escalation is precisely a defect no stage in this run may
                # repair. Naming a repair owner would make it a blocking
                # finding wearing a severity that exempts it from the audit.
                for field in blocking_fields:
                    if field in finding:
                        raise WorkflowError(
                            f"findings[{i}] is an escalation and carries "
                            f"'{field}'; an escalation has no repair owner in "
                            f"this run, which is what makes it an escalation. "
                            f"Name one and it is blocking."
                        )
            for field in sorted(finding_enums):
                if field in finding \
                        and finding[field] not in finding_enums[field]:
                    raise WorkflowError(
                        f"findings[{i}].{field} is {finding[field]!r}; "
                        f"expected one of: "
                        f"{', '.join(finding_enums[field])}"
                    )

    # An observation is a lane's record of something real it saw and its own
    # criteria do not reach. It carries no severity and routes no repair: it
    # exists so that such a sighting reaches the run at all. Before it, the
    # only route from a lane to the record was the driver writing a finding of
    # its own, which the fan-out policy forbids and which is what made an
    # earlier run unreplayable — so four defects that four max-effort sweeps
    # located were seen, correctly declined, and lost.
    if "observations" in result:
        observations = result["observations"]
        if not isinstance(observations, list):
            raise WorkflowError("result.observations must be a list")
        observation_fields = schema.get("observation_fields", [])
        if not observation_fields and observations:
            raise WorkflowError(
                "result carries observations, which this stage's schema does "
                "not define"
            )
        for i, observation in enumerate(observations):
            if not isinstance(observation, dict):
                raise WorkflowError(f"observations[{i}] must be an object")
            for field in observation_fields:
                if field not in observation:
                    raise WorkflowError(
                        f"observations[{i}] missing required field: {field}"
                    )

    # A reviser's account of what it did with each finding it was given. The
    # engine's convergence budget is charged from this and from nothing else,
    # so a malformed report is refused rather than read past.
    if "finding_dispositions" in result:
        dispositions = result["finding_dispositions"]
        if not isinstance(dispositions, list):
            raise WorkflowError("result.finding_dispositions must be a list")
        _validate_unique_result_ids(dispositions, "finding_dispositions")
        disposition_fields = schema.get("finding_disposition_fields", [])
        if not disposition_fields and dispositions:
            raise WorkflowError(
                "result carries finding_dispositions, which this stage's "
                "schema does not define"
            )
        disposition_enums = schema.get("finding_disposition_enums", {})
        for i, entry in enumerate(dispositions):
            if not isinstance(entry, dict):
                raise WorkflowError(
                    f"finding_dispositions[{i}] must be an object"
                )
            for field in disposition_fields:
                if field not in entry:
                    raise WorkflowError(
                        f"finding_dispositions[{i}] missing required field: "
                        f"{field}"
                    )
            for field in sorted(disposition_enums):
                if field in entry \
                        and entry[field] not in disposition_enums[field]:
                    raise WorkflowError(
                        f"finding_dispositions[{i}].{field} is "
                        f"{entry[field]!r}; expected one of: "
                        f"{', '.join(disposition_enums[field])}"
                    )

    # Malformed results fail closed: if we got here without raising,
    # the result is structurally valid.


def _validate_unique_result_ids(entries: list[Any], field: str) -> None:
    """Require one stable, nonempty identity per result collection.

    Findings may reuse an id in a later iteration: that recurrence is how the
    convergence budget recognizes a standing defect.  Inside one submitted
    result, however, every downstream consumer keys on id alone.  Accepting a
    duplicate would make a set keep one copy, a mapping keep the last owner,
    and route selection see both.  Dispositions form their own collection and
    may refer to findings from an earlier result, but they must be unique among
    themselves for the same reason.
    """
    seen: dict[str, int] = {}
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            # The collection-specific validator below owns this clearer error.
            continue
        identity = entry.get("id")
        if not isinstance(identity, str) or not identity.strip():
            raise WorkflowError(
                f"{field}[{index}].id must be a nonempty string"
            )
        if identity in seen:
            raise WorkflowError(
                f"{field}[{index}].id duplicates {field}[{seen[identity]}].id: "
                f"{identity!r}"
            )
        seen[identity] = index


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _utc_timestamp() -> str:
    """A human-readable UTC timestamp. Never used in packet hashes."""
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


# One placeholder: a brace pair with no brace inside it. The name between the
# braces is looked up, and a name nothing supplies is left exactly as written.
_PLACEHOLDER = re.compile(r"\{([^{}]*)\}")


def _substitute_args(template: str, args: dict[str, str],
                     quote: bool = False) -> str:
    """Substitute {name} placeholders in a template, in one pass.

    With quote=True the value is shell-quoted, for a gate command that runs
    through a shell.

    One pass is the security property, not an optimisation. Substituting each
    name in turn re-reads what the previous substitution wrote, so a value
    holding the text of another placeholder had that placeholder expanded
    inside it — a supplied value deciding what a later name expands to, inside
    a template the workflow wrote. Nothing in this repository exploited it and
    nothing needs to: a value is data, and data is never scanned for names. A
    name no caller supplies is still left alone, so a template may say
    `{example}` and mean it.
    """
    def replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in args:
            return match.group(0)
        return shlex.quote(args[key]) if quote else args[key]

    return _PLACEHOLDER.sub(replace, template)


def _run_identity(workflow: dict[str, Any],
                  state: dict[str, Any]) -> dict[str, str]:
    """The run's own facts, under the reserved `run.` namespace.

    These are exactly the five identifying facts the packet header states —
    workflow, version, source digest, run id, seed commit — and they are
    stated here for the same reason the header states them: a check that must
    hold a document against the run that produced it cannot do it from the
    document's arguments, which say nothing about which run is holding them.

    Every one is engine-generated: two are hashes, one is a workflow id the
    definition declares, one an integer, one a commit sha. None of that is
    relied on. They are substituted as data and shell-quoted exactly like an
    argument, because a value's provenance is not a security property.
    """
    return {
        f"{RUN_IDENTITY_PREFIX}workflow_id": str(workflow["id"]),
        f"{RUN_IDENTITY_PREFIX}workflow_version": str(workflow["version"]),
        f"{RUN_IDENTITY_PREFIX}workflow_digest": str(state["workflow_digest"]),
        f"{RUN_IDENTITY_PREFIX}run_id": str(state["run_id"]),
        f"{RUN_IDENTITY_PREFIX}repo_commit": str(state["repo_commit"]),
    }


def _run_gate_command(command: str, cwd: Path,
                      timeout: float | None = None
                      ) -> subprocess.CompletedProcess:
    """Run one gate command; on timeout kill its whole process group.

    `subprocess.run(..., shell=True, timeout=...)` kills only the shell, so a
    long check the shell started (make, then the tool make runs) went on
    running after its finding was written. The command therefore starts a
    session of its own, and the timeout ends every process in it before the
    timeout is raised.
    """
    limit = GATE_TIMEOUT_SECONDS if timeout is None else timeout
    # A check may quote bytes that are not text.
    with subprocess.Popen(command, shell=True, cwd=cwd, text=True,
                          encoding="utf-8", errors="replace",
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          start_new_session=True) as proc:
        try:
            stdout, stderr = proc.communicate(timeout=limit)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            proc.communicate()
            raise
    return subprocess.CompletedProcess(command, proc.returncode, stdout, stderr)


def _gate_substitutions(workflow: dict[str, Any],
                        state: dict[str, Any]) -> dict[str, str]:
    """What a gate command may name: the run's arguments and the run itself.

    A collision here would let an argument decide what a run fact expands to,
    which is the whole of what this namespace exists to prevent, so it is a
    refusal and not a precedence rule. `_validate_workflow` refuses such an
    argument when the definition is loaded; this refuses it again at the point
    of use, because an argument may reach a run without being declared.
    """
    args = state["normalized_args"]
    identity = _run_identity(workflow, state)
    collisions = sorted(set(args) & set(identity))
    if collisions:
        raise WorkflowError(
            f"run {state['run_id']}: argument "
            f"{', '.join(repr(name) for name in collisions)} is in the "
            f"reserved `{RUN_IDENTITY_PREFIX}` namespace, which names the "
            f"run's own identity to a gate command; an argument may not "
            f"decide what a run fact expands to"
        )
    return {**args, **identity}


def _result_bytes(result: dict[str, Any]) -> bytes:
    """The canonical bytes a result is both stored and hashed as."""
    return (
        json.dumps(result, sort_keys=True, indent=2) + "\n"
    ).encode("utf-8")


def _canonical_json_bytes(value: dict[str, Any]) -> bytes:
    """Canonical JSON object bytes used for persisted protocol evidence."""
    return (
        json.dumps(
            value, sort_keys=True, indent=2, ensure_ascii=True,
            allow_nan=False, separators=(",", ": "),
        ) + "\n"
    ).encode("utf-8")


_LANE_ID_CHARS = frozenset("abcdefghijklmnopqrstuvwxyz0123456789-")


def _seal_digest(seal: dict[str, Any]) -> str:
    """The hash of a seal's canonical JSON, which is the hash of its file."""
    return hashlib.sha256(_canonical_json_bytes(seal)).hexdigest()


def _seal_files(seal: dict[str, Any]) -> dict[str, str]:
    """Every repository path a seal names, with a digest of what it says of it.

    `files` is the usual place. Another field may also be keyed by path, such
    as the rows this leaf uses of a shared registry.
    """
    found: dict[str, str] = {}
    for value in seal.values():
        if not isinstance(value, dict):
            continue
        for name, stated in value.items():
            if "/" not in name:
                continue
            text = stated if isinstance(stated, str) else json.dumps(
                stated, sort_keys=True, separators=(",", ":"))
            found[name] = found.get(name, "") + text + "\n"
    return found


def _validate_usage(usage: Any) -> None:
    """Refuse a usage report that is not the few facts it may state."""
    if not isinstance(usage, dict):
        raise WorkflowError("usage must be a JSON object")
    unknown = sorted(set(usage) - set(USAGE_KEYS))
    if unknown:
        raise WorkflowError(
            f"usage has unknown keys: {', '.join(unknown)}; it may state "
            f"{', '.join(USAGE_KEYS)}"
        )
    if "model" in usage and not (
            isinstance(usage["model"], str) and usage["model"].strip()):
        raise WorkflowError("usage.model must be a nonempty string")
    for key in (*USAGE_COUNTS, "seconds"):
        value = usage.get(key, 0)
        kinds = (int, float) if key == "seconds" else (int,)
        if type(value) not in kinds or not 0 <= value < float("inf"):
            raise WorkflowError(f"usage.{key} must be a non-negative "
                                f"{'number' if key == 'seconds' else 'integer'}")


def _event_seconds(event: dict[str, Any]) -> float | None:
    """An event's timestamp as seconds since the epoch, if it has one."""
    try:
        return calendar.timegm(
            time.strptime(event["timestamp"], "%Y-%m-%dT%H:%M:%SZ"))
    except (KeyError, TypeError, ValueError):
        return None


def _is_sha256(value: Any) -> bool:
    """Whether value is one lowercase 64-character SHA-256 hex digest."""
    return (
        isinstance(value, str) and len(value) == 64
        and all(char in "0123456789abcdef" for char in value)
    )


def _read_json(path: Path) -> dict[str, Any]:
    """Read a run's JSON, reporting a half-written file as a workflow error."""
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise WorkflowError(f"{path}: invalid JSON: {error}") from error
    except OSError as error:
        raise WorkflowError(f"{path}: cannot read: {error}") from error
    if not isinstance(value, dict):
        raise WorkflowError(
            f"{path}: expected a JSON object, not {type(value).__name__}"
        )
    return value


def _lf(text: str) -> str:
    """Normalize line endings, so a checkout's newlines cannot change a hash."""
    return text.replace("\r\n", "\n").replace("\r", "\n")


def _current_packet(state: dict[str, Any], stage_id: str) -> dict[str, Any]:
    """The packet record the run is currently waiting on an answer for."""
    packets = state.get("packet_hashes") or []
    if not packets:
        raise WorkflowError(
            f"run {state.get('run_id')}: no packet has been emitted for stage "
            f"{stage_id}"
        )
    last = packets[-1]
    if last["stage"] != stage_id:
        raise WorkflowError(
            f"run {state.get('run_id')}: the last emitted packet is for stage "
            f"{last['stage']}, not {stage_id}; the run state is inconsistent"
        )
    return last
