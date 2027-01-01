"""Check the paired reader notes against the pages their commits changed."""

from __future__ import annotations

import os
import posixpath
import re
import subprocess
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

import _site_chrome


MAX_ITEMS = 12
MAX_LENGTH = 160
NOTE = re.compile(
    r"- ([^<>\[\]]*)\[([^\[\]<>]+)\]\(([^()\s]+)\)([^<>\[\]]*)"
    r" <!-- change: ([a-f0-9]{40}(?: [a-f0-9]{40})*) -->"
)
MONTHS = "January February March April May June July August September October November December".split()
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()


@dataclass(frozen=True)
class Entry:
    heading: str
    position: int
    path: str
    query: str
    fragment: str
    commits: tuple[str, ...]

    def identity(self):
        return (self.position, _site_chrome.unprefixed(self.path), self.query, self.fragment, self.commits)


def _entries(root: Path, source: str) -> Iterator[Entry]:
    text = (root / source).read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# ") or not lines[0][2:].strip():
        raise ValueError(f"{source}: missing title")
    heading = None
    count = 0
    for number, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        if line.startswith("## "):
            if heading and not count:
                raise ValueError(f"{source}:{number}: empty date group")
            heading, count = line[3:], 0
            continue
        label = f"{source}:{number}"
        match = NOTE.fullmatch(line)
        if not heading or not match or "\\" in line or "`" in line:
            raise ValueError(f"{label}: expected a dated bullet with one link and commit evidence")
        before, link, target, after, commits = match.groups()
        sentence = before + link + after
        if (not link.strip() or before.endswith("!") or len(sentence) > MAX_LENGTH
                or not sentence.endswith(".") or re.search(r"[.!?]\s", sentence)):
            raise ValueError(f"{label}: write one linked sentence of at most {MAX_LENGTH} characters")
        parts = urlsplit(target)
        if parts.scheme or parts.netloc or not parts.path or target.startswith("/"):
            raise ValueError(f"{label}: expected a site-relative destination")
        path = posixpath.normpath(posixpath.join(posixpath.dirname(source), parts.path))
        if parts.path.endswith("/"):
            path += "/index.html"
        if source.startswith("es/") and not path.startswith("es/"):
            if (root / "es" / path).is_file() or (root / "src/web/browser/es" / path).is_file():
                raise ValueError(f"{label}: use the Spanish destination for {path}")
            if "Previsto · " not in before:
                raise ValueError(f"{label}: mark the English-only link with Previsto ·")
        count += 1
        yield Entry(heading, count, path, parts.query, parts.fragment, tuple(commits.split()))
    if not count:
        raise ValueError(f"{source}: missing entries")


def _evidence(root: Path, commit: str, paths: set[str]) -> date:
    """Read commit and tree metadata only, including in a blobless Pages checkout."""
    def git(*args):
        return subprocess.run(["git", *args], cwd=root, env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
                              capture_output=True, text=True, check=True).stdout
    try:
        git("merge-base", "--is-ancestor", commit, "HEAD")
        change = git("show", "--no-show-signature", "--format=%as", "--name-only", "--no-renames", "--diff-filter=AM",
                     commit, "--", *sorted(paths))
    except subprocess.CalledProcessError as exc:
        raise ValueError(f"CHANGES.md: {commit} is not a commit in this checkout's history") from exc
    lines = change.splitlines()
    if not paths.intersection(lines[1:]):
        raise ValueError(f"CHANGES.md: {commit} did not change {' or '.join(sorted(paths))}")
    return date.fromisoformat(lines[0])


def _source(root: Path, target: str, page_map) -> str:
    if target in page_map and _site_chrome.unprefixed(target) != "CHANGES.md" and (root / target).is_file():
        return target
    if target.endswith(".html") and ".." not in target.split("/"):
        browser = Path("src/web/browser") / target
        if (root / browser).is_file():
            return browser.as_posix()
    raise ValueError(f"CHANGES.md: unknown page {target}")


def validate(root: Path, page_map) -> None:
    notes = list(_entries(root, "CHANGES.md"))
    mirror = list(_entries(root, "es/CHANGES.md"))
    if len(notes) != len(mirror) or len(notes) > MAX_ITEMS:
        raise ValueError(f"CHANGES.md: both languages must list the same changes, at most {MAX_ITEMS}")
    seen = set()
    previous = None
    for english, spanish in zip(notes, mirror):
        commits = english.commits
        if english.identity() != spanish.identity():
            raise ValueError(f"es/CHANGES.md: destination or evidence differs for {commits[0]}")
        sources = {_source(root, entry.path, page_map) for entry in (english, spanish)}
        if seen.intersection(commits) or len(set(commits)) != len(commits):
            raise ValueError(f"CHANGES.md: repeated evidence for {commits[0]}")
        seen.update(commits)
        day = max(_evidence(root, commit, sources) for commit in commits)
        if previous and (day > previous or (day == previous and english.position == 1)):
            raise ValueError("CHANGES.md: group dates newest first")
        previous = day
        expected = f"{MONTHS[day.month - 1]} {day.day}, {day.year}"
        expected_es = f"{day.day} de {MESES[day.month - 1]} de {day.year}"
        if english.heading != expected or spanish.heading.split(" {#")[0] != expected_es:
            raise ValueError(f"CHANGES.md: expected {expected} / {expected_es} for {commits[0]}")
