"""The replay's own declarations, and the comparison it rests on.

Running all of the captured invocations is `make check-examples`, which `make
check` runs; it takes minutes and belongs there rather than in every suite run.
What belongs here is what costs nothing and must hold whatever else happens:
that every declaration narrowing the replay names a real capture, that nothing
is exempted by tool, that the comparison fails on the three things it exists to
catch, and that `make check` still invokes the replay at all.

That last one is the point of the exercise, and it is now the whole of it: the
help page prints the invocations and no longer the transcripts, so the replay
is the only reader a capture has. The convention this guards was once enforced
by a test that counted lines
beginning with a "$ " prompt, so nothing noticed when `tpt --list` stopped
printing its recorded fourth line, or when `research-staleness status` recorded
25 stale documents against a real 51. A replay nobody runs would be the same
failure in a new place.
"""

from __future__ import annotations

import ast
import io
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import replay_examples as replay  # noqa: E402


def capture(command: str, output: tuple[str, ...]) -> replay.Capture:
    return replay.Capture(
        tool="example", verb="", command=command, output=output, note="",
        line=1, span=None, indent=0,
    )


class DeclarationTests(unittest.TestCase):
    """Nothing may narrow the replay without naming something that exists."""

    def setUp(self) -> None:
        self.commands = {found.command for found in replay.captures()}

    def test_every_narrowing_declaration_names_a_captured_invocation(self) -> None:
        for table, name in (
            (replay.EXEMPT, "EXEMPT"),
            (replay.REQUIRES, "REQUIRES"),
            (replay.VOLATILE, "VOLATILE"),
            (replay.STALE, "STALE"),
        ):
            for command in table:
                with self.subTest(table=name, command=command):
                    self.assertIn(
                        command, self.commands,
                        f"{name} names an invocation no tool captures; a stale "
                        "declaration silences an example that no longer exists",
                    )

    def test_nothing_is_exempted_by_tool(self) -> None:
        """A verb whose siblings cannot run must still be checked itself."""
        for path in replay.tool_paths():
            found = replay.captures_of(path)
            exempt = [one for one in found if one.command in replay.EXEMPT]
            with self.subTest(tool=path.name):
                self.assertLess(
                    len(exempt), len(found),
                    f"{path.name}: every capture is exempt, which is a tool-wide "
                    "exemption wearing per-invocation clothes",
                )

    def test_the_never_replayed_set_is_exactly_the_declared_one(self) -> None:
        """Adding one must be a decision, not a diff nobody reads."""
        self.assertEqual(
            sorted(replay.EXEMPT),
            sorted(
                [
                    "tools/history-browser-acceptance --url http://127.0.0.1:0/history/ "
                    "--plan .scratch/history-browser-example/plan.json "
                    "--site .scratch/history-browser-example/site "
                    "--out .scratch/history-browser-example/owned-server --json",
                    "tools/history-browser-acceptance --url http://127.0.0.1:8000/history/ "
                    "--plan .scratch/history-browser-example/plan.json "
                    "--out .scratch/history-browser-example/existing-server --json",
                    "tools/harvest ask --passage 'Psalms 24' --runs 1 --top 5"
                    " --out build/example-harvest",
                    "tools/harvest record --ledger build/example-harvest/ledger.yaml"
                    " --results build/example-results.yaml --model claude-opus-5"
                    " --audited-on 2026-07-31",
                    "tools/harvest record --ledger build/example-harvest/ledger.yaml"
                    " --results build/example-results.yaml --model claude-opus-5"
                    " --audited-on 2026-07-31 --format json",
                    "tools/knox-bible fetch --root build/knox",
                    "tools/lectern open --surface day --date 2026-12-25",
                    "tools/lectern open --surface catena --ref 'John 1'",
                    'tools/native-print-service serve --toolchain-id "$TRIPTYCH_PRINT_TOOLCHAIN"',
                    'tools/native-print-service serve --port 8081 --origin http://localhost:8000 '
                    '--toolchain-id "$TRIPTYCH_PRINT_TOOLCHAIN"',
                    "tools/release-bindings refresh",
                    "tools/release-bindings migrate-publications",
                ]
            ),
        )

    def test_every_outward_reaching_verb_is_among_them(self) -> None:
        """The two tools that spend outside this machine, by their spending verb."""
        self.assertTrue(any("harvest ask --passage" in one for one in replay.EXEMPT))
        self.assertTrue(any("knox-bible fetch" in one for one in replay.EXEMPT))

    def test_every_exemption_says_why(self) -> None:
        for command, reason in replay.EXEMPT.items():
            with self.subTest(command=command):
                self.assertGreater(len(reason.split()), 5, "an exemption must argue")

    def test_every_known_stale_transcript_says_what_moved_and_when(self) -> None:
        for command, note in replay.STALE.items():
            with self.subTest(command=command):
                self.assertRegex(note, r"^\d{4}-\d{2}-\d{2}: ", "date the observation")
                self.assertGreater(len(note.split()), 6, "say what moved")


class ComparisonTests(unittest.TestCase):
    """The guard has to fail on a real gap, not merely exist."""

    def test_a_changed_line_is_a_divergence(self) -> None:
        one = capture("tools/example", ("alpha", "beta"))
        self.assertEqual(replay.compare(one, ["alpha", "beta"]), [])
        self.assertTrue(replay.compare(one, ["alpha", "gamma"]))

    def test_a_count_that_moved_is_a_divergence(self) -> None:
        """The failure this whole replay exists for: 25 recorded against 51 real."""
        one = capture("tools/example", ("first", "... 24 more lines"))
        self.assertEqual(replay.compare(one, ["first"] + ["x"] * 24), [])
        self.assertTrue(replay.compare(one, ["first"] + ["x"] * 50))

    def test_a_cut_line_must_continue_for_exactly_what_it_claims(self) -> None:
        one = capture("tools/example", ("abc... [+3 chars]",))
        self.assertEqual(replay.compare(one, ["abcdef"]), [])
        self.assertTrue(replay.compare(one, ["abcdefgh"]))
        self.assertTrue(replay.compare(one, ["xyzdef"]))

    def test_output_beyond_the_transcript_is_a_divergence(self) -> None:
        one = capture("tools/example", ("alpha",))
        self.assertTrue(replay.compare(one, ["alpha", "and one more"]))

    def test_a_transcript_that_outruns_the_command_is_a_divergence(self) -> None:
        one = capture("tools/example", ("alpha", "beta"))
        self.assertTrue(replay.compare(one, ["alpha"]))

    def test_the_repo_placeholder_stands_for_this_checkout(self) -> None:
        one = capture("tools/example", ("<repo>/tools/tpt",))
        self.assertEqual(replay.compare(one, [f"{replay.ROOT}/tools/tpt"]), [])
        self.assertTrue(replay.compare(one, ["/somewhere/else/tools/tpt"]))

    def test_a_volatile_line_still_has_to_hold_its_shape(self) -> None:
        """Declaring a line volatile buys the numbers, not the line."""
        command = "tools/pdf-review --explain"
        one = capture(command, ("pdf-review: host-available=1.00 GiB, ...",))
        pattern = replay.VOLATILE[command][1][0]
        self.assertTrue(
            pattern.search(
                "pdf-review: host-available=94.73 GiB, cgroup-headroom=unknown, "
                "effective=94.73 GiB, reserve=1.00 GiB, per-worker=1.00 GiB, "
                "cpu-cap=24, jobs=24"
            )
        )
        self.assertEqual(
            replay.compare(
                one,
                [
                    "pdf-review: host-available=7.00 GiB, cgroup-headroom=unknown, "
                    "effective=7.00 GiB, reserve=1.00 GiB, per-worker=1.00 GiB, "
                    "cpu-cap=8, jobs=8"
                ],
            ),
            [],
        )
        self.assertEqual(
            replay.compare(
                one,
                [
                    "pdf-review: host-available=55.06 GiB, cgroup-headroom=8.87 GiB, "
                    "effective=8.87 GiB, reserve=1.00 GiB, per-worker=1.00 GiB, "
                    "cpu-cap=1, jobs=1"
                ],
            ),
            [],
        )
        self.assertTrue(
            replay.compare(
                one,
                [
                    "pdf-review: host-available=55.06 GiB, cgroup-headroom=bogus, "
                    "effective=8.87 GiB, reserve=1.00 GiB, per-worker=1.00 GiB, "
                    "cpu-cap=1, jobs=1"
                ],
            )
        )
        self.assertTrue(replay.compare(one, ["pdf-review: something else entirely"]))

    def test_texfile_requirement_checks_host_kpsewhich_without_user_trees(self) -> None:
        observed_env: dict[str, str] = {}

        def fake_run(argv, *, env, stdout, stderr, text):
            observed_env.clear()
            observed_env.update(env)
            return subprocess.CompletedProcess(argv, 0, stdout="/usr/share/texmf/latin.ldf\n")

        with mock.patch.dict("os.environ", {"TEXMFHOME": "/tmp/user-texmf", "TEXINPUTS": "/tmp/in"}, clear=False), \
                mock.patch.object(replay.shutil, "which", return_value="/usr/bin/kpsewhich"), \
                mock.patch.object(replay.subprocess, "run", side_effect=fake_run):
            self.assertIsNone(replay.unmet("texfile:latin.ldf"))
        self.assertNotIn("TEXMFHOME", observed_env)
        self.assertNotIn("TEXINPUTS", observed_env)

        with mock.patch.object(replay.shutil, "which", return_value="/usr/bin/kpsewhich"), \
                mock.patch.object(
                    replay.subprocess, "run",
                    return_value=subprocess.CompletedProcess(["kpsewhich", "latin.ldf"], 1, stdout=""),
                ):
            self.assertEqual(replay.unmet("texfile:latin.ldf"), "texfile:latin.ldf")

    def test_the_harvest_dry_run_date_is_volatile_but_iso_shaped(self) -> None:
        command = "tools/harvest ask --passage 'Psalms 24' --runs 1 --top 5 --dry-run"
        one = capture(command, ("audited_on: 2026-08-27",))
        self.assertEqual(replay.compare(one, ["audited_on: 2026-08-28"]), [])
        self.assertTrue(replay.compare(one, ["audited_on: today"]))


def git(root: Path, *arguments: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=Replay Test", "-c", "user.email=replay@example.invalid",
         "-c", "commit.gpgsign=false", *arguments],
        cwd=root, check=True, capture_output=True,
    )


class GuardTests(unittest.TestCase):
    """A replay reports a change to tracked state and destroys none.

    The guard cannot tell an example's write from another writer's, and it used
    to revert whatever changed: run beside another agent, `make check-examples`
    reported reverting `PROJECT-WORK.md` and a workflow fragment two workers were
    editing. Each case here changes a tracked path while the guard is watching,
    as a concurrent writer would, and requires the change to be reported and the
    path left exactly as that writer left it.
    """

    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        git(self.root, "init", "-q")
        (self.root / "clean.txt").write_text("committed\n", encoding="utf-8")
        (self.root / "dirty.txt").write_text("committed\n", encoding="utf-8")
        (self.root / "doomed.txt").write_text("committed\n", encoding="utf-8")
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "fixture")
        # Somebody's uncommitted work, present before the replay starts.
        (self.root / "dirty.txt").write_text("uncommitted work\n", encoding="utf-8")
        patcher = mock.patch.object(replay, "ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def text(self, name: str) -> str:
        return (self.root / name).read_text(encoding="utf-8")

    def test_another_writers_changes_are_reported_and_left_as_found(self) -> None:
        guard = replay.TrackedGuard()
        (self.root / "clean.txt").write_text("another agent's edit\n", encoding="utf-8")
        (self.root / "dirty.txt").write_text("another agent's next edit\n", encoding="utf-8")
        (self.root / "doomed.txt").unlink()

        self.assertEqual(guard.wrote(), ["clean.txt", "dirty.txt", "doomed.txt"])
        self.assertEqual(self.text("clean.txt"), "another agent's edit\n")
        self.assertEqual(self.text("dirty.txt"), "another agent's next edit\n")
        self.assertFalse((self.root / "doomed.txt").exists())

        # What the path held before the change, where that was not HEAD, is kept.
        self.assertIn("matched HEAD", guard.described("clean.txt"))
        kept = guard.saved["dirty.txt"]
        self.assertTrue(kept.is_relative_to(self.root / replay.PRE_IMAGES))
        self.assertEqual(kept.read_text(encoding="utf-8"), "uncommitted work\n")
        self.assertIn(str(kept.relative_to(self.root)), guard.described("dirty.txt"))

        # Charged once: the next example answers only for its own window.
        self.assertEqual(guard.wrote(), [])

    def test_a_replay_names_the_example_and_undoes_nothing(self) -> None:
        capture_one = capture("tools/example write", ())

        def writes_tracked_state(found: replay.Capture) -> replay.Result:
            (self.root / "clean.txt").write_text("written by the example\n", encoding="utf-8")
            return replay.Result(found, "match")

        with mock.patch.object(replay, "tool_paths", return_value=[self.root / "example"]), \
                mock.patch.object(replay, "prepare"), \
                mock.patch.object(replay, "captures_of", return_value=[capture_one]), \
                mock.patch.object(replay, "replay_one", side_effect=writes_tracked_state):
            results = replay.replay()

        self.assertEqual([result.status for result in results], ["wrote-tracked"])
        self.assertIn("clean.txt matched HEAD", results[0].problems[0])
        self.assertEqual(self.text("clean.txt"), "written by the example\n")
        self.assertEqual(self.text("dirty.txt"), "uncommitted work\n")
        stream = io.StringIO()
        self.assertEqual(replay.report(results, stream=stream), 1)
        self.assertIn("Nothing was undone", stream.getvalue())
        self.assertIn("$ tools/example write", stream.getvalue())

    def test_a_preparation_that_changes_tracked_state_stops_and_undoes_nothing(self) -> None:
        def prepares_into_tracked_state(tool: str) -> None:
            (self.root / "dirty.txt").write_text("prepared over it\n", encoding="utf-8")

        with mock.patch.object(replay, "tool_paths", return_value=[self.root / "example"]), \
                mock.patch.object(replay, "prepare", side_effect=prepares_into_tracked_state), \
                self.assertRaises(SystemExit) as stopped:
            replay.replay()
        self.assertIn("Nothing was undone", str(stopped.exception.code))
        self.assertIn("dirty.txt held uncommitted work", str(stopped.exception.code))
        self.assertEqual(self.text("dirty.txt"), "prepared over it\n")


class MachineryTests(unittest.TestCase):
    """One real invocation, so the replay is not merely well-declared."""

    def test_a_refusal_replays_exactly(self) -> None:
        found = [
            one
            for one in replay.captures(["tpt"])
            if one.command == "tools/tpt --path no-such-tool"
        ]
        self.assertEqual(len(found), 1, "tpt no longer captures its unknown-id refusal")
        result = replay.replay_one(found[0])
        self.assertEqual(result.status, "match", result.problems)

    def test_recapture_refuses_to_write_a_sibling_id_into_a_tool(self) -> None:
        """tmt reads one as an undeclared dependency; `tpt --list` prints one."""
        found = [
            one for one in replay.captures(["tpt"]) if one.command == "tools/tpt --list"
        ][0]
        self.assertEqual(replay.names_a_sibling(found, list(found.output)), "")
        self.assertEqual(
            replay.names_a_sibling(
                found, [*found.output, "  call or calls a model. knox-bible fetches"]
            ),
            "knox-bible",
        )

    def test_recapture_uses_the_first_result_of_a_stateful_writer(self) -> None:
        scratch = ROOT / ".scratch/example-recapture-tests"
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as directory:
            folder = Path(directory)
            tool = folder / "example"
            tool.write_text('EXAMPLES = {\n    "": (\n        Example(\n            "fixture-writer",\n            (\n                "obsolete",\n            ),\n        ),\n    ),\n}\n')
            state = {"written": False, "calls": 0}

            def prepare(_name):
                state["written"] = False

            def run(_command):
                state["calls"] += 1
                result = "unchanged" if state["written"] else "created"
                state["written"] = True
                return [result], 0

            with mock.patch.object(replay, "TOOLS", folder), \
                    mock.patch.object(replay, "tool_paths", return_value=[tool]), \
                    mock.patch.object(replay, "prepare", side_effect=prepare), \
                    mock.patch.object(replay, "run", side_effect=run), \
                    mock.patch("sys.stdout", new=io.StringIO()):
                self.assertEqual(replay.recapture(["example"]), 1)
            self.assertEqual(replay.captures_of(tool)[0].output, ("created",))
            self.assertEqual(state["calls"], 2, "one actual invocation per pass")

    def test_recapture_never_writes_a_run_that_was_stopped(self) -> None:
        """Until 2026-12-31 a command past the time limit had its sample erased."""
        scratch = ROOT / ".scratch/example-recapture-tests"
        scratch.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch) as directory:
            tool = Path(directory) / "example"
            tool.write_text('EXAMPLES = {\n    "": (\n        Example(\n            "fixture-slow",\n            (\n                "wrote 3 files",\n            ),\n        ),\n    ),\n}\n')
            before = tool.read_text()
            shown = io.StringIO()
            with mock.patch.object(replay, "TOOLS", Path(directory)), \
                    mock.patch.object(replay, "tool_paths", return_value=[tool]), \
                    mock.patch.object(replay, "prepare"), \
                    mock.patch.object(replay, "run", side_effect=subprocess.TimeoutExpired("fixture-slow", 900)), \
                    mock.patch("sys.stdout", new=shown):
                for accept_failing in (False, True):
                    self.assertEqual(replay.recapture(["example"], accept_failing=accept_failing), 0)
            self.assertEqual(tool.read_text(), before)
            self.assertIn("did not finish in 900s", shown.getvalue())

    def test_recapture_keeps_the_elisions_it_was_given(self) -> None:
        one = capture("tools/example", ("kept", "cut a... [+1 chars]", "... 2 more lines"))
        self.assertEqual(
            replay.recaptured(one, ["kept", "cut abcd", "x", "y", "z"]),
            ["kept", "cut a... [+3 chars]", "... 3 more lines"],
        )


# --- Resolving a Make goal to the recipes it actually runs -----------------
#
# The deployment gate's coverage was once asserted against one recipe body,
# read out of the Makefile with a regex. That pinned seven independent commands
# into a single serial recipe: moving any of them into a member target the gate
# depends on --- which is what makes them concurrent, and about six seconds of
# the deploy's critical path --- would have turned the assertion red for a
# change that left its property intact. What the gate owes is coverage, not the
# shape of the recipe that delivers it.
#
# Searching the whole Makefile would buy that freedom too cheaply: a command
# moved to a target nothing depends on would still be found, which is weaker
# than what the recipe regex guaranteed. So the goal is resolved to its own
# closure instead, and only the recipes inside it are searched.
MAKE_CONTINUATION = re.compile(r"\\\n[ \t]*")
MAKE_RULE = re.compile(
    r"^([_a-z][_a-z0-9-]*)[ \t]*:(?!=)([^\n]*)\n((?:\t[^\n]*\n|\n(?=\t))*)",
    re.MULTILINE,
)
MAKE_ASSIGNMENT = re.compile(
    r"^([A-Za-z_][A-Za-z0-9_]*)[ \t]*:?=[ \t]*([^\n]*)$", re.MULTILINE
)
MAKE_WORD = re.compile(r"[_a-z][_a-z0-9-]*")


def project_makefile() -> str:
    """Follow the root file's wildcard include in the static coverage checks."""
    paths = [ROOT / "Makefile", *sorted((ROOT / "make").glob("*.mk"))]
    return "\n".join(path.read_text(encoding="utf-8") for path in paths)


def make_rules(text: str) -> tuple[dict[str, tuple[str, str]], dict[str, str]]:
    """Every plainly named target with its prerequisites and recipe, and the
    simple variables a prerequisite list or a recursive goal may name."""
    joined = MAKE_CONTINUATION.sub(" ", text)
    rules: dict[str, tuple[str, str]] = {}
    for found in MAKE_RULE.finditer(joined):
        rules.setdefault(found.group(1), (found.group(2), found.group(3)))
    variables = {
        found.group(1): found.group(2) for found in MAKE_ASSIGNMENT.finditer(joined)
    }
    # make/browser-data.mk names one target a data family through `eval`, and
    # one pattern rule builds them all.
    builder = re.search(r"(?m)^\$\(BROWSER_DATA_STAMPS\)/%\.stamp:.*\n((?:\t.*\n?)+)", joined)
    if builder and "$(eval browser-data-$(family):" in joined:
        for family in variables["BROWSER_DATA_FAMILIES"].split():
            rules.setdefault(f"browser-data-{family}", ("", builder.group(1)))
    return rules, variables


def make_expanded(fragment: str, variables: dict[str, str]) -> str:
    for _ in range(8):
        grown = re.sub(
            r"\$\(([A-Za-z_][A-Za-z0-9_]*)\)",
            lambda found: variables.get(found.group(1), found.group(0)),
            fragment,
        )
        if grown == fragment:
            return grown
        fragment = grown
    return fragment


def make_reached(goal: str, text: str) -> dict[str, str]:
    """The recipe of every target `make <goal>` can reach, keyed by target.

    An edge is a target's prerequisite list, or the goals of a recursive
    `$(MAKE)` line in its recipe --- this Makefile bootstraps a jobserver that
    way, so a member reached only through the recursion is still the gate's.
    Both are expanded through simple variable references, and only words that
    name a target here are followed, which is what stops `$(if $(strip ...))`
    from contributing `if` and `strip`.
    """
    rules, variables = make_rules(text)
    reached: dict[str, str] = {}
    pending = [goal]
    while pending:
        name = pending.pop()
        if name in reached or name not in rules:
            continue
        prerequisites, recipe = rules[name]
        reached[name] = recipe
        edges = [prerequisites]
        edges += [line for line in recipe.splitlines() if "$(MAKE)" in line]
        for edge in edges:
            pending.extend(
                word
                for word in MAKE_WORD.findall(make_expanded(edge, variables))
                if word in rules and word not in reached
            )
    return reached


# Every generated missal layer, by the command that checks it. A layer that
# leaves this tuple leaves the deployment gate with it, which is the whole
# reason the tuple is written out rather than derived.
MISSAL_LAYER_CHECKS = (
    "$(SOURCE_READER_TOOL) check",
    "$(SOURCE_READER_TOOL) structure --check",
    "tools/tpt calendar-days check",
    "tools/tpt check-calendar-masses",
    "tools/tpt mass-propers structure --check",
    "tools/tpt calendar-rubrics check",
    "tools/tpt mass-ordinary check",
)


class GateTests(unittest.TestCase):
    """`make check` has to run the replay, or none of the above matters."""

    def test_make_check_depends_on_the_replay(self) -> None:
        text = project_makefile()
        recipe = re.search(r"\ncheck:((?:.*\\\n)*.*)\n", text)
        self.assertIsNotNone(recipe, "no `check` target; did the Makefile change shape?")
        self.assertIn("check-examples", recipe.group(1))

    def test_make_check_depends_on_calendar_day_freshness(self) -> None:
        text = project_makefile()
        recipe = re.search(r"\ncheck:((?:.*\\\n)*.*)\n", text)
        self.assertIsNotNone(recipe, "no `check` target; did the Makefile change shape?")
        prerequisites = recipe.group(1)
        self.assertIn("check-calendar-days", prerequisites)
        self.assertLess(
            prerequisites.index("check-calendar-days"),
            prerequisites.index("check-calendar-rubrics"),
        )

    def test_calendar_day_target_invokes_check_mode(self) -> None:
        text = project_makefile()
        day = make_reached("check-calendar-days", text)
        self.assertIn("$(BROWSER_DATA_STAGE) build", day["browser-data-calendar"])
        self.assertIn("tools/tpt calendar-days check", day["deployment-calendar-days"])

    def test_development_and_deployment_share_missal_checks(self) -> None:
        text = project_makefile()
        ordinary = make_reached("check", text)
        deployment = make_reached("check-deployment-sources", text)
        for command in MISSAL_LAYER_CHECKS[2:]:
            with self.subTest(command=command):
                owners = [name for name, recipe in {**ordinary, **deployment}.items() if command in recipe]
                self.assertEqual(len(owners), 1, owners)
                self.assertIn(owners[0], ordinary)
                self.assertIn(owners[0], deployment)

    def test_deployment_source_gate_checks_every_generated_missal_layer(self) -> None:
        """Publication authenticates projections; research replays them."""
        text = project_makefile()
        heading = re.search(r"\ncheck-deployment-sources:([^\n]*)\n", text)
        self.assertIsNotNone(heading, "check-deployment-sources has no target")
        reached = make_reached("check-deployment-sources", text)
        required = {"browser-data-calendar", "browser-data-propers", "browser-data-rubrics",
                    "browser-data-ordinary", "deployment-source-gates",
                    "check-document-schemas",
                    "check-artifact-delivery", "check-snapshot-delivery",
                    "check-papal-inputs", "check-source-graph",
                    "check-curriculum-source-rights",
                    "check-document-catalogue"}
        self.assertEqual(required - reached.keys(), set())
        self.assertNotIn("check-act-history", reached)
        self.assertNotIn("check-source-evidence", reached)
        self.assertNotIn("check-curriculum-rights", reached)
        body = "\n".join(recipe for _, recipe in sorted(reached.items()))
        for command in (
            "$(BROWSER_DATA_STAGE) build",
            "$(DOCUMENT_SCHEMA_TOOL) check", "$(ARTIFACT_STORE_TOOL) check",
            "$(SNAPSHOT_STORE_TOOL) check", "scripts/_papal_input_receipt.py check",
            "$(SOURCE_LIBRARY_TOOL) validate",
            *MISSAL_LAYER_CHECKS[2:],
        ):
            with self.subTest(command=command):
                self.assertIn(
                    command,
                    body,
                    "no recipe the deployment gate reaches invokes this; searched "
                    f"{', '.join(sorted(reached))}",
                )

    def test_check_all_is_source_only_and_research_keeps_full_replay(self) -> None:
        text = project_makefile()
        reached = make_reached("check-all", text)
        self.assertEqual(
            {"check", "check-examples", "check-expensive", "check-research-sources",
             "check-source-evidence", "check-source-reader", "check-act-history"}
            - reached.keys(), set(),
        )
        self.assertFalse({"check-typeset", "_typeset-tree", "pdf", "all"} & reached.keys())
        research = "\n".join(make_reached("check-research-sources", text).values())
        for command in ("$(SOURCE_LIBRARY_TOOL) validate --full-evidence",
                        "$(SOURCE_READER_TOOL) check",
                        "$(SOURCE_READER_TOOL) structure --check",
                        "tools/tpt act-history structure --check"):
            self.assertIn(command, research)
        typeset = make_reached("check-typeset", text)
        self.assertIn("_typeset-tree", typeset)

    def test_the_gate_resolution_follows_the_goal_and_not_the_whole_makefile(self) -> None:
        """Both halves of what the assertion above rests on, on a fixture.

        The freedom is worth nothing if the resolution cannot miss, and worth
        less than the recipe regex it replaced if it cannot miss a command
        parked where the gate never runs it.
        """
        fixture = (
            "MEMBERS := gate-member\n"
            "\n"
            "gate: gate-first \\\n"
            "\t\t$(if $(strip $(FLAGS)),$(MEMBERS))\n"
            "\t$(if $(strip $(FLAGS)),,+@$(MAKE) $(MEMBERS))\n"
            "\t@$(PYTHON) tools/tpt in-the-gates-own-recipe\n"
            "\n"
            "gate-first:\n"
            "\t@$(PYTHON) tools/tpt in-a-plain-prerequisite\n"
            "\n"
            "gate-member: gate-deeper\n"
            "\t@$(PYTHON) tools/tpt in-a-variable-named-member\n"
            "\n"
            "gate-deeper:\n"
            "\t@$(PYTHON) tools/tpt in-a-member-of-a-member\n"
            "\n"
            "unrelated:\n"
            "\t@$(PYTHON) tools/tpt where-the-gate-never-runs-it\n"
        )
        reached = make_reached("gate", fixture)
        self.assertEqual(
            sorted(reached), ["gate", "gate-deeper", "gate-first", "gate-member"]
        )
        body = "\n".join(reached.values())
        for command in (
            "in-the-gates-own-recipe",
            "in-a-plain-prerequisite",
            "in-a-variable-named-member",
            "in-a-member-of-a-member",
        ):
            with self.subTest(command=command):
                self.assertIn(command, body)
        self.assertIn("where-the-gate-never-runs-it", fixture)
        self.assertNotIn("where-the-gate-never-runs-it", body)

    def test_pages_installs_every_deployment_gate_python_dependency(self) -> None:
        """Trace the workflow's Python tool closure back to its exact locks.

        setup-python supplies an interpreter, not third-party modules. Merely
        asserting that a particular requirements filename appears would repeat
        the 2026-08-27 defect under a new name: the Pages gate grew PyYAML-backed
        commands while its install step still named only the renderer lock.
        Derive the invoked tools from the workflow and Make recipes, walk their
        local imports, and require every external import to be owned by a lock
        that the workflow actually installs.

        The derivation follows each invoked goal's whole closure, not the two
        named recipes alone. Reading only those missed four tools the deploy
        genuinely runs --- act-history, document-library, source-inventory and
        source-library, all of them in member targets --- and would have gone
        on missing whichever of the gate's own commands moved into a member
        next. Where a command sits is a scheduling decision; what the deploy
        imports is not.
        """
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(
            encoding="utf-8"
        )
        makefile = project_makefile()
        make_targets = set(re.findall(
            r"(?m)^\s*run: make (?:-f make/pages\.mk )?(?:-j\d+ )?([a-z][a-z0-9-]*)$",
            workflow,
        ))
        self.assertIn("pages-dependencies", make_targets)
        installs = "\n".join(make_reached("pages-dependencies", makefile).values())
        installed_locks = set(re.findall(r"-r\s+(requirements-[a-z0-9-]+\.txt)", installs))
        self.assertTrue(installed_locks, "Pages installs no requirement lock")

        distribution_imports = {
            "deflate": {"deflate"},
            "markdown": {"markdown"},
            "pyyaml": {"yaml"},
        }
        installed_imports: set[str] = set()
        for relative in sorted(installed_locks):
            path = ROOT / relative
            self.assertTrue(path.is_file(), f"Pages names missing lock {relative}")
            for line in path.read_text(encoding="utf-8").splitlines():
                line = line.partition("#")[0].strip()
                if not line:
                    continue
                pinned = re.fullmatch(r"([A-Za-z0-9_.-]+)==[^\s]+", line)
                self.assertIsNotNone(
                    pinned,
                    f"{relative} has an unpinned entry: {line}",
                )
                distribution = re.sub(r"[-_.]+", "-", pinned.group(1)).lower()
                self.assertIn(
                    distribution,
                    distribution_imports,
                    f"declare the import name supplied by {pinned.group(1)}",
                )
                installed_imports.update(distribution_imports[distribution])

        coordinator_path = ".github/scripts/pages-native-reference.py"
        self.assertIn("pages-verify-site", make_targets)
        verification = "\n".join(make_reached("pages-verify-site", makefile).values())
        self.assertIn(f"{coordinator_path} --verify-site", verification)
        coordinator = (ROOT / coordinator_path).read_text(encoding="utf-8")
        distributed = {"pages-canonical-checks",
                       "check-proper-chronology-current", "check-source-graph"}

        # The coordinator prebuilds the protected writer's prerequisites and
        # then runs the writer. Follow that Make invocation as well.
        coordinator_tree = ast.parse(coordinator)
        verify_site = next(node for node in coordinator_tree.body
                           if isinstance(node, ast.FunctionDef) and node.name == "verify_site")
        for node in ast.walk(verify_site):
            match node:
                case ast.Call(func=ast.Name(id="spawn"),
                              args=[ast.List(elts=[ast.Constant(value="make"), *arguments]), *_]):
                    make_targets.update(arg.value for arg in arguments if isinstance(arg, ast.Constant)
                                        and isinstance(arg.value, str) and MAKE_WORD.fullmatch(arg.value))
        self.assertIn("pages-protected-writer", make_targets)
        self.assertIn("public-site-artifact", make_reached("pages-protected-writer", makefile))
        tool_variables = dict(
            re.findall(
                r"^([A-Z_]+_TOOL)\s*:=\s*tools/tpt\s+([a-z][a-z0-9-]*)",
                makefile,
                flags=re.MULTILINE,
            )
        )
        tool_ids = set()
        scripts = []
        reached_targets = set()
        for target in make_targets:
            reached = make_reached(target, makefile)
            reached_targets.update(reached)
            self.assertIn(
                target, reached, f"workflow invokes missing target {target}"
            )
            for body in reached.values():
                tool_ids.update(re.findall(r"tools/tpt\s+([a-z][a-z0-9-]*)", body))
                scripts.extend(re.findall(
                    r"(?:\bpython3?|\$\(PYTHON\))\s+((?:\.github/)?scripts/[a-zA-Z0-9_-]+\.py)\b", body
                ))
                for variable in re.findall(r"\$\(([A-Z_]+_TOOL)\)", body):
                    self.assertIn(variable, tool_variables)
                    tool_ids.add(tool_variables[variable])

        self.assertEqual(distributed - reached_targets, set())
        required = make_reached("deployment-source-gates", makefile).keys() - {"deployment-source-gates"}
        self.assertEqual(required - reached_targets, set(), "Pages omits a deployment source gate")

        # The coordinator also imports the publication tool in-process.
        scripts += re.findall(r'runpy\.run_path\("(tools/[a-z0-9-]+)"\)', coordinator)
        self.assertIn("tools/public-alpha", scripts)
        pending = [ROOT / relative for relative in scripts] + [ROOT / "tools/tpt"] + [
            ROOT / "tools" / tool_id for tool_id in sorted(tool_ids)
        ]
        seen: set[Path] = set()
        external_imports: set[str] = set()
        while pending:
            path = pending.pop()
            if path in seen:
                continue
            seen.add(path)
            self.assertTrue(path.is_file(), f"deployment tool is missing: {path}")
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            imported = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imported.update(
                        alias.name.partition(".")[0] for alias in node.names
                    )
                elif (
                    isinstance(node, ast.ImportFrom)
                    and node.level == 0
                    and node.module
                ):
                    imported.add(node.module.partition(".")[0])
            for module in imported:
                if module == "__future__" or module in sys.stdlib_module_names:
                    continue
                local = ROOT / "scripts" / f"{module}.py"
                package = ROOT / "scripts" / module
                if local.is_file():
                    pending.append(local)
                elif package.is_dir():
                    # A local package (document_projections, ...): walk
                    # every module in it, not just the name.
                    pending.extend(sorted(package.glob("*.py")))
                else:
                    external_imports.add(module)

        self.assertEqual(
            external_imports,
            installed_imports,
            "Pages deployment imports and explicitly installed locks disagree",
        )

    def test_the_replay_target_exists_and_invokes_the_script(self) -> None:
        text = project_makefile()
        self.assertRegex(
            text, r"\ncheck-examples:\n\t@?\$\(PYTHON\) scripts/replay_examples\.py"
        )


if __name__ == "__main__":
    unittest.main()
