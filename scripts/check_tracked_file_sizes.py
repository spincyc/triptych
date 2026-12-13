#!/usr/bin/env python3
"""Refuse tracked files approaching GitHub's hard push-size ceiling.

GitHub warns on blobs above 50 MB and hard-rejects `git push` above 100 MB.
Tracked JSON catalogs and manifests can cross 50 MB silently when pretty-printed
or when generated inventories grow linearly with corpus file counts.

This check asks Git for every tracked regular file in the index:

    git ls-files -z

and measures its materialized working-tree byte size. Every tracked path must be
present on disk so a sparse or incomplete checkout cannot silently report a pass
over unread files.

    python3 scripts/check_tracked_file_sizes.py

Exit 0 when every tracked file is below the fail ceiling, 1 when any file meets
or exceeds the fail ceiling, and 2 when the check could not run as specified.
Warnings at or above the warn ceiling print to stderr without failing.
"""

from __future__ import annotations

import argparse
import stat
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PROGRAM = "scripts/check_tracked_file_sizes.py"
DEFAULT_WARN_BYTES = 25_000_000
DEFAULT_FAIL_BYTES = 45_000_000


class GitError(RuntimeError):
    """Git could not answer the question this check is built on."""


def git(repo: Path, *arguments: str) -> bytes:
    """Run one read-only Git command, or say precisely why it could not run."""
    try:
        result = subprocess.run(
            ["git", "-C", str(repo), *arguments],
            capture_output=True,
            check=False,
        )
    except OSError as exc:
        raise GitError(f"cannot run git: {exc}") from exc
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).decode("utf-8", errors="replace").strip() or "no output"
        raise GitError(f"`git {' '.join(arguments)}` failed: {detail}")
    return result.stdout


def nul_separated(output: bytes) -> list[str]:
    """Paths as Git emits them under `-z`: never quoted, never ambiguous."""
    return [entry.decode("utf-8", errors="surrogateescape") for entry in output.split(b"\0") if entry]


def scan_tracked_sizes(
    repo: Path,
    *,
    warn_bytes: int = DEFAULT_WARN_BYTES,
    fail_bytes: int = DEFAULT_FAIL_BYTES,
) -> tuple[Path, int, list[tuple[int, str]], list[tuple[int, str]], list[str]]:
    """Measure every tracked file in `repo`.

    Returns `(toplevel, scanned_count, warnings, failures, missing)`.
    """
    toplevel = Path(git(repo, "rev-parse", "--show-toplevel").decode("utf-8").strip())
    tracked = nul_separated(git(repo, "ls-files", "-z"))
    warnings: list[tuple[int, str]] = []
    failures: list[tuple[int, str]] = []
    missing: list[str] = []
    scanned = 0
    for relative in tracked:
        path = toplevel / relative
        try:
            info = path.lstat()
        except FileNotFoundError:
            missing.append(relative)
            continue
        except OSError as exc:
            raise GitError(f"cannot stat tracked path {relative!r}: {exc}") from exc
        if not stat.S_ISREG(info.st_mode):
            continue
        scanned += 1
        size = info.st_size
        if size >= fail_bytes:
            failures.append((size, relative))
        elif size >= warn_bytes:
            warnings.append((size, relative))
    warnings.sort(reverse=True)
    failures.sort(reverse=True)
    return toplevel, scanned, warnings, failures, missing


def format_mb(size: int) -> str:
    return f"{size / 1_000_000:.2f} MB"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Fail when any tracked file meets or exceeds the repository size ceiling.",
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=REPO,
        help="repository to check (default: the one holding this script)",
    )
    parser.add_argument(
        "--warn-bytes",
        type=int,
        default=DEFAULT_WARN_BYTES,
        help=f"warn threshold in bytes (default: {DEFAULT_WARN_BYTES})",
    )
    parser.add_argument(
        "--fail-bytes",
        type=int,
        default=DEFAULT_FAIL_BYTES,
        help=f"hard fail threshold in bytes (default: {DEFAULT_FAIL_BYTES})",
    )
    arguments = parser.parse_args(argv)
    if arguments.warn_bytes < 0 or arguments.fail_bytes <= 0 or arguments.warn_bytes > arguments.fail_bytes:
        print(f"{PROGRAM}: invalid thresholds: warn={arguments.warn_bytes}, fail={arguments.fail_bytes}", file=sys.stderr)
        return 2

    try:
        toplevel, scanned, warnings, failures, missing = scan_tracked_sizes(
            arguments.repo,
            warn_bytes=arguments.warn_bytes,
            fail_bytes=arguments.fail_bytes,
        )
    except GitError as exc:
        print(f"{PROGRAM}: {exc}", file=sys.stderr)
        return 2

    if missing:
        print(
            f"{PROGRAM}: {len(missing)} tracked file(s) are not materialized in this checkout, "
            "so their sizes could not be checked:",
            file=sys.stderr,
        )
        for relative in missing[:20]:
            print(f"  {relative}", file=sys.stderr)
        if len(missing) > 20:
            print(f"  ... and {len(missing) - 20} more", file=sys.stderr)
        return 2

    if warnings:
        print(
            f"{PROGRAM}: warning: {len(warnings)} tracked file(s) >= {format_mb(arguments.warn_bytes)} "
            f"(hard ceiling {format_mb(arguments.fail_bytes)}):",
            file=sys.stderr,
        )
        for size, relative in warnings:
            print(f"  {format_mb(size):>10} ({size:,} B)  {relative}", file=sys.stderr)

    if failures:
        print(
            f"{PROGRAM}: {len(failures)} tracked file(s) meet or exceed the "
            f"{format_mb(arguments.fail_bytes)} ({arguments.fail_bytes:,} B) ceiling:",
            file=sys.stderr,
        )
        for size, relative in failures:
            print(f"  {format_mb(size):>10} ({size:,} B)  {relative}", file=sys.stderr)
        print(
            "\nCompact whitespace, shard monolithic catalogs, or keep generated outputs "
            "outside Git so tracked files stay well below GitHub's 50/100 MB push limits.",
            file=sys.stderr,
        )
        return 1

    print(
        f"{toplevel}: all {scanned:,} tracked regular files are below "
        f"{format_mb(arguments.fail_bytes)} ({len(warnings)} warning(s) >= {format_mb(arguments.warn_bytes)})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
