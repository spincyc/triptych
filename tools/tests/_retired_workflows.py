"""An engine that may seed the retired `proper` and `proper-finish` workflows.

Both definitions were retired on 2026-11-04 in favour of `proper-study`, and the
engine refuses to seed them. They remain this suite's richest fixture for
engine behaviour that every workflow shares: fan-out lanes, repair routing,
convergence budgets, standing findings. The modules that drive those
definitions import `WorkflowEngine` from here, so the opt-in is visible at
the import and nowhere outside the suite can reach it.

Driving either one as far as its content evaluation runs a dozen cold content
checks over a published leaf, and a module does that once or more per test. A
check is a function of the tree, so each distinct command runs for real once in
a process and answers from memory while the leaf it names holds the same bytes.
"""

from __future__ import annotations

import hashlib
import shlex
import sys
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _workflow  # noqa: E402

CONTENT_CHECK = "tools/tpt check-content-preflight "
_run_for_real = _workflow._run_gate_command
_answers: dict[tuple[str, str], object] = {}


def _leaf_digest(command: str) -> str:
    """The bytes of the leaf a content check names."""
    words = shlex.split(command)
    provider, document = (words[words.index(flag) + 1]
                          for flag in ("--provider", "--document"))
    leaf = ROOT / "src" / provider / document
    digest = hashlib.sha256()
    for path in sorted(leaf.rglob("*")):
        if path.is_file():
            digest.update(f"{path.relative_to(leaf)}\0".encode())
            digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def _run_gate_command(command, cwd, *args, **kwargs):
    """The engine's own runner, asked each content check of this tree once."""
    if not command.startswith(CONTENT_CHECK) or Path(cwd).resolve() != ROOT:
        return _run_for_real(command, cwd, *args, **kwargs)
    key = command, _leaf_digest(command)
    if key not in _answers:
        _answers[key] = _run_for_real(command, cwd, *args, **kwargs)
    return _answers[key]


class WorkflowEngine(_workflow.WorkflowEngine):
    """The engine, admitting seeds of the frozen legacy definitions."""

    admit_retired_seeds = True

    def _run_gate(self, *args, **kwargs):
        with patch.object(_workflow, "_run_gate_command", _run_gate_command):
            return super()._run_gate(*args, **kwargs)
