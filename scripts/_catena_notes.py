"""What three inventories add to the Catena's source records for its reader.

The records say what was found. These files say what was afterwards settled about
them, and are kept apart so that settling it does not change a record that a
reviewed binding is pinned to:

  `catena-reader-notes-v1.toml`  a sentence on an author's standing, or on the
                                 state of one edition's text;
  `catena-work-dates-v1.toml`    when a work was written, or first printed, where
                                 its own record gives no year;
  `catena-text-marks-v1.toml`    a heading that is the publisher's and not the
                                 author's, left out when the text is published;
                                 the translations whose original is withdrawn; the
                                 wrong translations that others replace; and the
                                 misprints that would mislead a reader.

A file that is absent adds nothing. A row that names something not held is a
typing error, and stops the build: `problems` lists them for `check` as well.
`guidance/web-data.md` says which published field each of them becomes.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path
import re
import tomllib
from typing import Any, Container, NamedTuple

_INVENTORIES = Path("src/sources/inventories")
NOTES_RELATIVE = _INVENTORIES / "catena-reader-notes-v1.toml"
DATES_RELATIVE = _INVENTORIES / "catena-work-dates-v1.toml"
MARKS_RELATIVE = _INVENTORIES / "catena-text-marks-v1.toml"
NOTES_SCHEMA = "triptych-catena-reader-notes/v1"
DATES_SCHEMA = "triptych-catena-work-dates/v1"
MARKS_SCHEMA = "triptych-catena-text-marks/v1"
COMPOSITION, FIRST_PUBLICATION = "composition", "first-publication"


class NotesError(ValueError):
    """An inventory that cannot be read, or does not fit the text it marks."""


class ReaderNotes(NamedTuple):
    """The three inventories, by what each row is about."""

    authors: tuple[tuple[str, frozenset[str], str], ...] = ()
    editions: dict[str, str] = {}
    dates: dict[str, dict[str, Any]] = {}
    headings: dict[str, str] = {}
    unpaired: dict[str, str] = {}
    unpaired_note: str = ""
    withdrawn: dict[str, dict[str, Any]] = {}
    misprints: dict[str, str] = {}

    def fields(self, person: str, work_id: str, edition_id: str, passage_id: str) -> dict[str, str]:
        """`standing_note`, `quality_note` and `first_published`, each only where there is one."""
        said = {
            "standing_note": [note for one, works, note in self.authors
                              if one == person and (not works or work_id in works)],
            "quality_note": [self.editions.get(edition_id, ""),
                             self.unpaired_note if passage_id in self.unpaired else "",
                             self.misprints.get(passage_id, "")],
            "first_published": [_text(self._dated(work_id, FIRST_PUBLICATION), "display")],
        }
        return {name: " ".join(filter(None, notes)) for name, notes in said.items() if any(notes)}

    def without_pairs(self, published: Container[str]) -> "ReaderNotes":
        """The notes on a withdrawn original, for those really not published: beside it, one would be untrue."""
        return self._replace(unpaired={one: other for one, other in self.unpaired.items() if other not in published})

    def replaced(self, shown: Container[str]) -> list[dict[str, str]]:
        """What each of these passages stands in place of, for a saved link to the translation withdrawn."""
        return [{"passage_id": one, "replaced_by": row["replaced_by"], "reason": row["reason"]}
                for one, row in self.withdrawn.items() if row["replaced_by"] in shown]

    def _dated(self, work_id: str, kind: str) -> dict[str, Any]:
        row = self.dates.get(work_id) or {}
        return row if row.get("kind") == kind else {}

    def composition(self, work_id: str) -> dict[str, Any]:
        """When the work was written. A year of printing is never given as one."""
        return self._dated(work_id, COMPOSITION)

    def words(self, passage_id: str, text: str) -> str:
        """The author's words: the text without the heading its publisher set over it."""
        heading = self.headings.get(passage_id)
        return text if heading is None else text.removeprefix(heading + " ")

    def published(self, passage_id: str, passage: dict[str, Any]) -> dict[str, Any]:
        """The record as it is published. The source record itself is never changed."""
        heading = self.headings.get(passage_id)
        if heading is None:
            return passage
        segments = passage.get("transcription_segments") or [{"text": heading}]
        text = str(passage.get("text") or "")
        words = self.words(passage_id, text)
        if words == text or not words.strip() or segments[0].get("text") != heading:
            raise NotesError(f"{MARKS_RELATIVE}: {passage_id} does not begin with the heading {heading!r}")
        return {**passage, "text": words, "transcription_segments": segments[1:]}


@lru_cache(maxsize=6)
def _parsed(body: bytes) -> dict[str, Any]:
    """The development server asks for these again with every passage it shows."""
    return tomllib.loads(body.decode("utf-8"))


def _document(root: Path, relative: Path, schema: str) -> dict[str, Any]:
    path = Path(root) / relative
    if not path.is_file():
        return {}
    try:
        data = _parsed(path.read_bytes())
    except (UnicodeError, tomllib.TOMLDecodeError) as error:
        raise NotesError(f"{relative}: cannot be read ({error})") from error
    if data.get("schema") != schema:
        raise NotesError(f"{relative}: schema is not {schema}")
    return data


def _text(row: dict[str, Any], name: str) -> str:
    value = row.get(name)
    return value.strip() if isinstance(value, str) else ""


def _by_id(rows: Any, name: str, relative: Path) -> dict[str, dict[str, Any]]:
    held: dict[str, dict[str, Any]] = {}
    for row in rows or ():
        identifier = _text(row, name)
        if not identifier or identifier in held:
            raise NotesError(f"{relative}: {name} is missing or repeated: {identifier!r}")
        held[identifier] = row
    return held


def _misprints(rows: Any) -> dict[str, str]:
    """One passage can hold several. They are said together, in the order of the file."""
    held: dict[str, str] = {}
    for row in rows or ():
        identifier, note = _text(row, "passage_id"), _text(row, "note")
        if not identifier or not note:
            raise NotesError(f"{MARKS_RELATIVE}: a misprint without its passage or its note: {identifier!r}")
        held[identifier] = f"{held[identifier]} {note}" if identifier in held else note
    return held


def load(root: Path) -> ReaderNotes:
    """Read the three files. Whether what they name is held is a question for `problems`."""
    notes = _document(root, NOTES_RELATIVE, NOTES_SCHEMA)
    dates = _document(root, DATES_RELATIVE, DATES_SCHEMA)
    marks = _document(root, MARKS_RELATIVE, MARKS_SCHEMA)
    unpaired = marks.get("unpaired") or {}
    return ReaderNotes(
        tuple((_text(row, "person_id"), frozenset(row.get("works") or ()), _text(row, "note"))
              for row in notes.get("authors") or ()),
        {one: _text(row, "note")
         for one, row in _by_id(notes.get("editions"), "edition_id", NOTES_RELATIVE).items()},
        _by_id(dates.get("works"), "work_id", DATES_RELATIVE),
        dict(marks.get("headings") or {}),
        dict(unpaired.get("passages") or {}),
        _text(unpaired, "note"),
        _by_id(marks.get("withdrawn"), "passage_id", MARKS_RELATIVE),
        _misprints(marks.get("misprints")),
    )


def problems(
    notes: ReaderNotes, *, persons: Container[str], works: Container[str],
    editions: Container[str], passages: Container[str],
) -> list[str]:
    """Every row that says nothing, or says it of something not held. `passages` are those published."""
    found = []
    for person, some, note in notes.authors:
        if person not in persons:
            found.append(f"{NOTES_RELATIVE}: no author {person!r} in the author-standing registry")
        found.extend(f"{NOTES_RELATIVE}: no work {one!r}" for one in sorted(some) if one not in works)
        if not note:
            found.append(f"{NOTES_RELATIVE}: an empty note on {person}")
    for edition, note in notes.editions.items():
        if edition not in editions:
            found.append(f"{NOTES_RELATIVE}: no edition {edition!r}")
        if not note:
            found.append(f"{NOTES_RELATIVE}: an empty note on {edition}")
    for work_id, row in notes.dates.items():
        if work_id not in works:
            found.append(f"{DATES_RELATIVE}: no work {work_id!r}")
        if row.get("kind") not in (COMPOSITION, FIRST_PUBLICATION):
            found.append(f"{DATES_RELATIVE}: {work_id} is neither {COMPOSITION} nor {FIRST_PUBLICATION}")
        if not _text(row, "display") or not _text(row, "basis") or type(row.get("sort_year", 0)) is not int:
            found.append(f"{DATES_RELATIVE}: {work_id} needs display, basis and a whole number for sort_year")
    if notes.unpaired and not notes.unpaired_note:
        found.append(f"{MARKS_RELATIVE}: unpaired translations without a note")
    found.extend(f"{MARKS_RELATIVE}: {one} is not published"
                 for one in sorted({*notes.headings, *notes.unpaired, *notes.misprints}) if one not in passages)
    for one, row in notes.withdrawn.items():
        if one in passages:
            found.append(f"{MARKS_RELATIVE}: {one} is withdrawn, and still published")
        if _text(row, "replaced_by") not in passages:
            found.append(f"{MARKS_RELATIVE}: {one} is withdrawn, and its replacement is not published")
        if not re.fullmatch(r"Withdrawn because \S.*\.", _text(row, "reason")):
            found.append(f"{MARKS_RELATIVE}: {one} is withdrawn without a reason that begins \"Withdrawn because\"")
    return found
