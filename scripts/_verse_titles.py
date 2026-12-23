"""Which words of a numbered verse are a title, and where the verse itself begins.

`verse-titles-v1.toml` owns the facts and says why they are kept. This module
checks every row against the Bible's own text and turns it into what a page
needs: for each such verse, either `true`, when it is nothing but title, or the
position at which its own words begin, counted in UTF-16 units as JavaScript
counts a string.
"""

from __future__ import annotations

import functools
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "src/sources/inventories/verse-titles-v1.toml"
SCHEMA = 1
POINT = re.compile(r"^([1-4]?[A-Z][A-Za-z]+) ([1-9]\d*):([1-9]\d*)$")


def _point(printed: object) -> tuple[str, int, int]:
    found = POINT.match(printed) if isinstance(printed, str) else None
    if found is None:
        raise ValueError(f"{RECORD.name}: {printed!r} is not a book token, chapter and verse")
    return found[1], int(found[2]), int(found[3])


def load(path: Path = RECORD) -> dict[str, dict[tuple[str, int, int], str | None]]:
    """Edition to verse to its first words, or None where the whole is title."""
    with path.open("rb") as handle:
        document = tomllib.load(handle)
    if document.get("schema") != SCHEMA or set(document) != {"schema", "editions"}:
        raise ValueError(f"{path.name}: needs exactly schema = {SCHEMA} and its editions")
    out: dict[str, dict[tuple[str, int, int], str | None]] = {}
    for edition in document["editions"]:
        if set(edition) != {"id", "whole", "begins"}:
            raise ValueError(f"{path.name}: an edition needs exactly id, whole and begins")
        rows: dict[tuple[str, int, int], str | None] = {}
        for printed, opening in [
            *((printed, None) for printed in edition["whole"]), *edition["begins"].items()
        ]:
            here = _point(printed)
            if here in rows:
                raise ValueError(f"{path.name}: {edition['id']} rules {printed} twice")
            if opening is not None and (not isinstance(opening, str) or not opening.strip()):
                raise ValueError(f"{path.name}: {edition['id']} {printed} gives no first words")
            rows[here] = opening
        if edition["id"] in out:
            raise ValueError(f"{path.name}: {edition['id']} is listed twice")
        out[edition["id"]] = rows
    return out


def _book_verses(artifacts: Path, tokens: set[str]) -> dict[tuple[str, int, int], str]:
    from _bible_reader import read_tsv  # noqa: PLC0415

    verses: dict[tuple[str, int, int], str] = {}
    for path in sorted(artifacts.glob("verse-text-*/*.tsv")):
        with path.open(encoding="utf-8") as handle:
            columns = handle.readline().rstrip("\n").split("\t")
            opening = handle.readline().rstrip("\n").split("\t")
        if dict(zip(columns, opening)).get("book") not in tokens:
            continue
        for row in read_tsv(path):
            if row["book"] in tokens:
                verses[(row["book"], int(row["chapter"]), int(row["verse"]))] = row["text"]
    return verses


def position(text: str, opening: str, where: str) -> int:
    if text.count(opening) != 1:
        raise ValueError(f"{where}: {opening!r} must stand once in the verse")
    at = text.index(opening)
    if not text[:at].strip():
        raise ValueError(f"{where}: no title stands before {opening!r}")
    return len(text[:at].encode("utf-16-le")) // 2


@functools.lru_cache(maxsize=None)
def titles(edition: str) -> dict:
    """`{book: {chapter: {verse: true | position}}}` for one edition, checked."""
    from _bible_editions import EDITIONS  # noqa: PLC0415
    from _bible_reader import SOURCE_ROOT  # noqa: PLC0415

    rows = load().get(edition)
    if not rows:
        return {}
    if edition not in EDITIONS:
        raise ValueError(f"{RECORD.name}: no edition {edition!r}")
    verses = _book_verses(
        SOURCE_ROOT / str(EDITIONS[edition]["artifacts"]), {token for token, _, _ in rows}
    )
    out: dict = {}
    for (token, chapter, verse), opening in sorted(rows.items()):
        where = f"{RECORD.name}: {edition} {token} {chapter}:{verse}"
        text = verses.get((token, chapter, verse))
        if text is None:
            raise ValueError(f"{where}: the edition prints no such verse")
        out.setdefault(token, {}).setdefault(str(chapter), {})[str(verse)] = (
            True if opening is None else position(text, opening, where)
        )
    return out
