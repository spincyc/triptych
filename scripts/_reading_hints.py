"""What a reading is about, in plain words, where a reader must choose.

`reading-hints.yaml`, beside the calendars, holds a few words for each reading a
Mass offers in a list. The words are this project's own and never the headings of
the Lectionary. This module reads the table; `reading-choices.js` shows it.
"""
from __future__ import annotations

from pathlib import Path

import _calendars

FILE = "reading-hints.yaml"
SCHEMA = "triptych-reading-hints/v1"
# A longer hint breaks the line it stands on.
LONGEST = 64
# Only a Mass that no day appoints is put together by the reader. On a day the
# calendar has already chosen, or the few texts it leaves open stand in full.
KINDS = ("common", *_calendars.CHOSEN_KINDS)
# The places of a Mass that the Lectionary fills. An antiphon is not such a place.
PLACES = ("First Reading", "Responsorial Psalm", "Second Reading", "Gospel", "Verse Before the Gospel")


def read_reading_hints(root: Path) -> dict[str, str]:
    """The table beside these calendars, or none where they have no table."""
    path = Path(root) / FILE
    if not path.exists():
        return {}
    held = _calendars.read_yaml(path)
    if not isinstance(held, dict) or set(held) != {"schema", "hints"} or held["schema"] != SCHEMA:
        raise ValueError(f"{path}: not a {SCHEMA} table")
    for reference, words in held["hints"].items():
        if not isinstance(words, str) or not words.strip() or words != words.strip():
            raise ValueError(f"{FILE}: {reference}: needs its words")
        if len(words) > LONGEST:
            raise ValueError(f"{FILE}: {reference}: longer than {LONGEST} letters")
    return held["hints"]


def reference_of(proper: dict) -> str:
    """The reading's whole reference, as the table writes it."""
    return "; ".join(str(entry["ref"]) for entry in proper.get("verses") or []
                     if isinstance(entry, dict) and entry.get("ref"))


def hint_for(hints: dict[str, str], kind: str, proper: dict) -> str | None:
    """The hint of one offered reading; none where the reader has nothing to choose."""
    offered = (proper.get(_calendars.ORDINARY_DISPOSITION) or {}).get("kind") == "alternative"
    placed = str(proper.get("name") or "").startswith(PLACES)
    return hints.get(reference_of(proper)) if offered and placed and kind in KINDS else None
