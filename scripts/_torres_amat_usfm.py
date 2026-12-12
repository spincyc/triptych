"""Turn the Emendatio USFM of the Torres Amat Bible into tracked verse text.

The retained input is one exact member of Emendatio's ``es-torres-amat-1884``
USFM archive per book (``src/sources/works/felix-torres-amat/sagrada-biblia/
editions/1883-barcelona-montaner-y-simon``). Those members use four markers
only — ``\\id``, ``\\h``, ``\\c`` and ``\\v`` — with each verse on one line, so
the reading is strict rather than tolerant: any other marker, any text outside
a verse line, an unordered or repeated address, or a tab, carriage return or
backslash inside verse text is refused. A new marker in a later release must be
read and decided, not silently dropped.

The output is the verse-text form the Douay-Rheims and the Clementine already
use: a ``book<TAB>chapter<TAB>verse<TAB>text`` header, then one LF-terminated
row per printed verse in the transcription's order, the book column carrying
the Douay-Rheims token registered in this edition's book index. The verse text
is kept exactly as transcribed, 1884 spelling included, with runs of
whitespace collapsed to one space and the ends stripped; nothing is
renumbered, so a verse the printing joins to its neighbour (Ecclesiasticus
29:16-18) stays absent here and is recorded in the edition's verse-alias table.

``tools/tests/test_torres_amat_usfm.py`` replays this function over every
retained member and requires byte equality with the tracked verse files.
"""

from __future__ import annotations

import re

# USFM book codes in the order of the Vulgate canon the Douay-Rheims and the
# Clementine follow, which is the order of this edition's book index. These
# are USFM's own codes (Emendatio uses DAG and ESG, the Greek-form Daniel and
# Esther, because its Daniel and Esther carry the Vulgate's additions).
USFM_CODES = (
    "GEN", "EXO", "LEV", "NUM", "DEU", "JOS", "JDG", "RUT", "1SA", "2SA",
    "1KI", "2KI", "1CH", "2CH", "EZR", "NEH", "TOB", "JDT", "ESG", "JOB",
    "PSA", "PRO", "ECC", "SNG", "WIS", "SIR", "ISA", "JER", "LAM", "BAR",
    "EZK", "DAG", "HOS", "JOL", "AMO", "OBA", "JON", "MIC", "NAM", "HAB",
    "ZEP", "HAG", "ZEC", "MAL", "1MA", "2MA", "MAT", "MRK", "LUK", "JHN",
    "ACT", "ROM", "1CO", "2CO", "GAL", "EPH", "PHP", "COL", "1TH", "2TH",
    "1TI", "2TI", "TIT", "PHM", "HEB", "JAS", "1PE", "2PE", "1JN", "2JN",
    "3JN", "JUD", "REV",
)

HEADER = "book\tchapter\tverse\ttext"
_NUMBER = re.compile(r"[1-9][0-9]*")
_ID = re.compile(r"\\id ([0-9A-Z]{3})(?: (.*))?")


class UsfmError(ValueError):
    """The member departs from the four-marker shape this reader accepts."""


def parse(usfm: bytes) -> tuple[str, str, list[tuple[int, int, str]]]:
    """Return the book code, the ``\\h`` running title, and the printed verses."""
    try:
        text = usfm.decode("utf-8")
    except UnicodeDecodeError as error:
        raise UsfmError(f"not UTF-8: {error}") from error
    if text.startswith("﻿"):
        raise UsfmError("unexpected byte-order mark")
    if not text.endswith("\n"):
        raise UsfmError("the member does not end with a line feed")
    lines = text[:-1].split("\n")
    first = _ID.fullmatch(lines[0]) if lines else None
    if first is None:
        raise UsfmError("the first line is not an \\id line")
    code = first.group(1)
    title = ""
    chapter = 0
    verses: list[tuple[int, int, str]] = []
    for number, line in enumerate(lines[1:], start=2):
        marker, _, rest = line.partition(" ")
        if marker == "\\h" and not verses and chapter == 0 and not title:
            title = rest.strip()
            if not title:
                raise UsfmError(f"line {number}: empty \\h title")
        elif marker == "\\c":
            if not _NUMBER.fullmatch(rest) or int(rest) != chapter + 1:
                raise UsfmError(f"line {number}: chapter {rest!r} does not follow {chapter}")
            chapter = int(rest)
        elif marker == "\\v":
            if chapter == 0:
                raise UsfmError(f"line {number}: verse before the first chapter")
            label, _, body = rest.partition(" ")
            if not _NUMBER.fullmatch(label):
                raise UsfmError(f"line {number}: verse number {label!r} is not a plain integer")
            verse = int(label)
            if verses and verses[-1][0] == chapter and verse <= verses[-1][1]:
                raise UsfmError(f"line {number}: verse {chapter}:{verse} is out of order")
            if any(character in body for character in "\t\r\\"):
                raise UsfmError(f"line {number}: tab, carriage return or marker inside verse text")
            words = " ".join(body.split())
            if not words:
                raise UsfmError(f"line {number}: verse {chapter}:{verse} has no text")
            verses.append((chapter, verse, words))
        else:
            raise UsfmError(f"line {number}: unsupported line {line[:40]!r}")
    if not verses:
        raise UsfmError("the member carries no verses")
    if {c for c, _, _ in verses} != set(range(1, chapter + 1)):
        raise UsfmError("a chapter carries no verses")
    return code, title, verses


def verse_tsv(usfm: bytes, token: str) -> bytes:
    """The tracked verse-text bytes for one book member under ``token``."""
    if not re.fullmatch(r"[A-Za-z0-9]+", token):
        raise UsfmError(f"invalid book token {token!r}")
    _, _, verses = parse(usfm)
    rows = [HEADER, *(f"{token}\t{c}\t{v}\t{text}" for c, v, text in verses)]
    return ("\n".join(rows) + "\n").encode("utf-8")
