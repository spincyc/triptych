"""The mechanical part of a research handoff between language editions.

A proper study in a second site language is the same provider's study of the
same identity under the paired edition-locale (`release/site-languages.toml`),
written natively in that language. It may read its counterpart's research
records as leads, and it keeps the counterpart's section architecture so that
both languages share one layout (guidance/liturgy/postconciliar-propers.md,
"Published text in Spanish (es-US)"). This module derives, from the
counterpart's tracked records alone, the part of the handoff dossier a person
should not have to copy by hand:

- the counterpart and the research records it offers, each pinned by digest;
- the section architecture: every edition's regions, in order, as component
  keys and kinds;
- a claim skeleton: for every interpretation, its key, authors and carrying
  authors, the controlling claim as the counterpart's research record states
  it, each author-evidence entry's locus and the original-language phrases it
  quotes (the quotation slots), and which authors each element draws on.

Everything it prints is a lead. Nothing here is verification, and nothing
here is prose for the new edition: the claim and locus text is the
counterpart's research record, quoted so the new edition's researcher can
re-verify it at the source, never so its author can translate it.

`render` returns the generated block, fenced by two markers; a tracked dossier
holds that block beneath its own hand-written opening. `check` refuses a
dossier whose block is not what the counterpart's records now derive.
"""

from __future__ import annotations

import hashlib
import re
import tomllib
from pathlib import Path

BEGIN = "<!-- proper-study handoff: generated block begins; do not edit by hand -->"
END = "<!-- proper-study handoff: generated block ends -->"
READING = re.compile(r"^## Reading \d+ — `([a-z0-9-]+)`: (.+)$")
BOLD_LABEL = re.compile(r"^\*\*([^*]+)\.\*\*\s*(.*)$")
BULLET_AUTHOR = re.compile(r"^- \*\*([^*]+)\*\*\s*(?:\(([^()]*(?:\([^()]*\)[^()]*)*)\))?")
ITALIC = re.compile(r"(?<![*\w])\*([^*\n]+?)\*(?![*\w])")
SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-Z*])")
RECORDS = ("research/context.md", "research/scope.md", "research/interpretations.md",
           "research/source-bindings.toml", "research/source-dispositions.toml",
           "research/chronology-inputs.toml", "research/review-dependencies.toml",
           "propers/verified.md", "instance/manifest.md")


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def counterpart_leaf(root: Path, provider: str, document: str,
                     counterpart_language: str | None = None) -> tuple[str, str, Path]:
    import _site_languages

    table_root = root if (root / _site_languages.RECORD).is_file() else Path(__file__).resolve().parents[1]
    tag = counterpart_language or _site_languages.default_language(table_root).tag
    other = _site_languages.counterpart(document, tag, table_root)
    if other is None or other == document:
        raise ValueError(f"{document} has no counterpart in {tag} (release/site-languages.toml)")
    leaf = root / "src" / provider / other
    if not (leaf / "proper-components.toml").is_file():
        raise ValueError(f"counterpart {provider}/{other} has no component manifest")
    return tag, other, leaf


def architecture(leaf: Path) -> list[tuple[str, str, list[tuple[str, str]]]]:
    """(edition, region, [(component key, kind)]) for every declared region, in order."""
    publication = tomllib.loads((leaf / "publication.toml").read_text(encoding="utf-8"))
    components = tomllib.loads((leaf / "proper-components.toml").read_text(encoding="utf-8"))
    kinds = {item["key"]: item.get("kind", "") for item in components.get("components", [])}
    rows = []
    document = publication.get("document", {})
    for edition in ("main", "synthesis", "homily"):
        table = document.get(edition)
        if not isinstance(table, dict):
            continue
        for region, entries in table.items():
            if not isinstance(entries, list):
                continue
            keys = [(entry["component"], kinds.get(entry["component"], ""))
                    for entry in entries if isinstance(entry, dict) and "component" in entry]
            rows.append((edition, region, keys))
    return rows


def _readings(text: str) -> dict[str, dict]:
    readings: dict[str, dict] = {}
    current = None
    block = None
    for line in text.splitlines():
        heading = READING.match(line)
        if heading:
            current = readings.setdefault(heading.group(1), {
                "title": heading.group(2).strip(), "claim": "", "evidence": [], "elements": []})
            block = None
            continue
        if line.startswith("## "):
            current = None
            continue
        if current is None:
            continue
        label = BOLD_LABEL.match(line)
        if label:
            block = label.group(1).strip().lower()
            if block == "controlling claim":
                current["claim"] = label.group(2).strip()
            continue
        if block == "controlling claim" and line.strip() and not current["evidence"]:
            current["claim"] += " " + line.strip()
            continue
        if block == "author evidence":
            if line.startswith("- "):
                current["evidence"].append(line)
            elif line.startswith("  ") and current["evidence"]:
                current["evidence"][-1] += " " + line.strip()
            continue
        if block == "element contributions" and line.startswith("| ") and not line.startswith("| ---"):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if cells and cells[0] != "Element" and len(cells) >= 3:
                current["elements"].append((cells[0], cells[-1]))
    return readings


def _first_sentence(text: str) -> str:
    text = " ".join(text.split())
    return SENTENCE_END.split(text, 1)[0] if text else ""


def render(root: Path, provider: str, document: str, *,
           counterpart_language: str | None = None) -> str:
    root = Path(root).resolve()
    tag, other, leaf = counterpart_leaf(root, provider, document, counterpart_language)
    components = tomllib.loads((leaf / "proper-components.toml").read_text(encoding="utf-8"))
    interpretations = leaf / "research/interpretations.md"
    readings = _readings(interpretations.read_text(encoding="utf-8")) if interpretations.is_file() else {}
    out = [BEGIN, "",
           f"Generated by `python3 scripts/_proper_study.py handoff --provider {provider} "
           f"--document {document}` from the counterpart's tracked records. Every line is a "
           "lead to re-verify at its source, never inherited verification, and nothing here "
           "is prose for this edition.", "",
           "## Counterpart and its research records", "",
           f"- This edition: `{provider}/{document}`",
           f"- Counterpart ({tag}): `{provider}/{other}`", "",
           "| Record | SHA-256 |", "| --- | --- |"]
    for name in RECORDS:
        path = leaf / name
        if path.is_file():
            out.append(f"| `src/{provider}/{other}/{name}` | `{_digest(path)}` |")
    out += ["", "## Section architecture", "",
            "Keep these components, in this order, under the same keys; the file names and "
            "every heading and sentence are this edition's own.", "",
            "| Edition | Region | Components (key: kind) |", "| --- | --- | --- |"]
    for edition, region, keys in architecture(leaf):
        listed = ", ".join(f"`{key}`: {kind}" if kind else f"`{key}`" for key, kind in keys) or "—"
        out.append(f"| {edition} | {region} | {listed} |")
    out += ["", f"Element keys: {', '.join(f'`{key}`' for key in components.get('element_keys', []))}.", "",
            "## Claim skeleton", ""]
    for lane in components.get("lanes", []):
        key = lane["key"]
        reading = readings.get(key, {})
        out += [f"### Interpretation `{key}`", ""]
        if reading.get("title"):
            out.append(f"- Counterpart's working title (lead): {reading['title']}")
        out.append(f"- Authors: {', '.join(lane.get('authors', []))}")
        out.append(f"- Carrying authors: {', '.join(lane.get('carrying_authors', []))}")
        if reading.get("claim"):
            out.append(f"- Controlling claim (lead): {_first_sentence(reading['claim'])}")
        if reading.get("evidence"):
            out += ["", "| Author | Locus to re-verify | Phrases the record italicizes (quotation slots: confirm each is the original's wording, never quote an English rendering) |",
                    "| --- | --- | --- |"]
            for line in reading["evidence"]:
                bullet = BULLET_AUTHOR.match(line)
                if not bullet:
                    continue
                locus = " ".join((bullet.group(2) or "").split())
                phrases = [phrase.strip() for phrase in ITALIC.findall(line[bullet.end():])]
                quoted = "; ".join(f"*{phrase}*" for phrase in phrases) or "—"
                out.append(f"| {bullet.group(1).strip()} | {locus or '—'} | {quoted} |")
        if reading.get("elements"):
            out += ["", "| Element | Counterpart's warrant (lead) |", "| --- | --- |"]
            for element, warrant in reading["elements"]:
                out.append(f"| {element} | {warrant} |")
        out.append("")
    out += [END, ""]
    return "\n".join(out)


def block(text: str) -> str:
    start, end = text.find(BEGIN), text.find(END)
    if start < 0 or end < start:
        raise ValueError("dossier carries no generated handoff block")
    return text[start:end + len(END)]


def check(path: Path, expected: str) -> None:
    if not path.is_file():
        raise ValueError(f"no research handoff dossier at {path}")
    if block(path.read_text(encoding="utf-8")) != block(expected):
        raise ValueError(f"{path.name}: generated handoff block is not what the counterpart's "
                         "records now derive; regenerate it with scripts/_proper_study.py handoff")
