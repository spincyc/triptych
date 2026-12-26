"""The Latin and English title of each celebration, from `titles.yaml`.

`name` in the mass index is an identity and may hold editorial matter. The
title a reader sees comes from the companion table beside the index, which
states where each title was read. A recension may take its base's English
titles (`en_from`); it states its own Latin ones.
"""
from __future__ import annotations

import re
from pathlib import Path

import _calendars

SCHEMA = "triptych-calendar-titles/v1"
FILE = "titles.yaml"
LANGUAGES = ("la", "en")
# Titles this project wrote. They have no place in a book, so they state none.
PROJECT = "project"

# Words only the other language uses. A proper name is in neither list.
_ENGLISH = re.compile(
    r"\b(?:Saints?|the|of|and|with|within|after|before|Sunday|Monday|Tuesday|Wednesday|"
    r"Thursday|Friday|Saturday|Mass|Common|Feast|Vigil|Eve|Day|Week|Octave of|Our|Lady|"
    r"Pope|Bishop|Martyrs?|Virgins?|Confessors?|Abbot|Widow|Apostles?)\b")
_LATIN = re.compile(
    r"\b(?:Ss?\.|Comm\.|Feria|Dominica|Sabbato|Missae?|Commune|Pro|et|ac|atque|post|"
    r"infra|extra|cum|octavam?|tempore|tempus|Beatae|Virginis|Martyris|Martyrum|Papae|"
    r"Episcopi|Confessoris|Apostoli|Domini|Iesu|Jesu)(?=\W|$)")
_FOREIGN = {"la": _ENGLISH, "en": _LATIN}


def _text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip()) and value == " ".join(value.split())


def _table(root: Path, calendar: str) -> dict | None:
    path = root / calendar / FILE
    if not path.is_file():
        return None
    document = _calendars.read_yaml(path)
    if not isinstance(document, dict):
        raise ValueError(f"{path}: top level must be a mapping")
    return document


def _check_title(value: object, language: str, sources: dict) -> str | None:
    if not isinstance(value, dict) or set(value) - {"text", "from", "at"}:
        return "must hold text, from and at"
    if not _text(value.get("text")):
        return "text must be one trimmed line"
    source = value.get("from")
    if source not in sources:
        return f"names an unlisted source {source!r}"
    if (value.get("at") in (None, "")) != (source == PROJECT):
        return "must state its place in the source, and a project title none"
    if source == PROJECT and language == "la":
        return "a Latin title is never written by this project"
    found = _FOREIGN[language].search(value["text"])
    return f"mixes languages at {found.group()!r}" if found else None


def problems(root: Path, calendar: str, keys: set[str]) -> list[str]:
    """Everything wrong with one calendar's table, held against its mass keys."""
    document = _table(root, calendar)
    if document is None:
        return []
    where = f"{calendar}/{FILE}"
    out = []
    unknown = set(document) - {"schema", "calendar", "sources", "en_from", "titles", "gaps"}
    if unknown or document.get("schema") != SCHEMA or document.get("calendar") != calendar:
        out.append(f"{where}: header is not {SCHEMA} for {calendar}, or has {sorted(unknown)}")
    sources, titles = document.get("sources"), document.get("titles")
    if not isinstance(sources, dict) or not isinstance(titles, dict):
        return [*out, f"{where}: sources and titles must be mappings"]
    for name, source in sources.items():
        if name != PROJECT and not (isinstance(source, dict) and (source.get("artifact") or source.get("inventory"))):
            out.append(f"{where}: source {name} names no artifact or inventory")
        elif isinstance(source, dict) and "withheld" in source and not _text(source["withheld"]):
            out.append(f"{where}: source {name} is withheld without a reason")
    gaps: dict[str, set[str]] = {language: set() for language in LANGUAGES}
    for gap in document.get("gaps") or []:
        if (not isinstance(gap, dict) or set(gap) != {"language", "reason", "keys"}
                or gap["language"] not in LANGUAGES or not _text(gap["reason"])
                or not isinstance(gap["keys"], list) or not gap["keys"]):
            out.append(f"{where}: a gap needs language, reason and keys")
            continue
        gaps[gap["language"]].update(gap["keys"])
    base = document.get("en_from")
    inherited = titles_of(root, base) if base else {}
    for key in sorted(set(titles) - keys):
        out.append(f"{where}: {key} is no mass of this calendar")
    for language in LANGUAGES:
        for key in sorted(gaps[language] - keys):
            out.append(f"{where}: gap {key} is no mass of this calendar")
    for key in sorted(keys):
        row = titles.get(key)
        if not isinstance(row, dict) or set(row) - {*LANGUAGES, "note", "incipit"}:
            out.append(f"{where}: {key} needs a row of la, en, note and incipit")
            continue
        for language in LANGUAGES:
            if language in row:
                problem = _check_title(row[language], language, sources)
                if problem:
                    out.append(f"{where}: {key}.{language} {problem}")
                if key in gaps[language]:
                    out.append(f"{where}: {key}.{language} is both given and listed as a gap")
            elif key not in gaps[language] and not (language == "en" and "en" in inherited.get(key, {})):
                out.append(f"{where}: {key} has no {language} title and is not listed as a gap")
        if not ({*row} & {*LANGUAGES} or "en" in inherited.get(key, {})):
            out.append(f"{where}: {key} has no title at all")
        note = row.get("note")
        if note is not None and (not isinstance(note, dict) or not note or set(note) - {*LANGUAGES}
                                 or not all(_text(text) for text in note.values())
                                 or any(_FOREIGN[lang].search(text) for lang, text in note.items())):
            out.append(f"{where}: {key}.note must hold trimmed la and en text in its own language")
        if "incipit" in row and not _text(row["incipit"]):
            out.append(f"{where}: {key}.incipit must be one trimmed line")
    return out


def titles_of(root: Path, calendar: str) -> dict[str, dict]:
    """The `titles` each Mass carries: la, en, note and incipit, where stated.

    A title from a source marked `withheld` stays in the table and is not carried.
    """
    document = _table(root, calendar)
    if document is None:
        return {}
    base = document.get("en_from")
    inherited = titles_of(root, base) if base else {}
    withheld = {name for name, source in document["sources"].items()
                if isinstance(source, dict) and "withheld" in source}
    out = {}
    for key, row in document["titles"].items():
        found = {language: row[language]["text"] for language in LANGUAGES
                 if language in row and row[language]["from"] not in withheld}
        if "en" not in found and "en" in inherited.get(key, {}):
            found["en"] = inherited[key]["en"]
        found.update({field: row[field] for field in ("note", "incipit") if field in row})
        out[key] = found
    return out
