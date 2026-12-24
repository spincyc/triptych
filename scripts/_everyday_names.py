"""What people call a Mass, for the search of the Missals.

`everyday-names.yaml`, beside the calendars, holds the words and the Masses they
mean. This module reads it, stops at a Mass its missal does not have, and gives
each missal its own rows for the discovery index. `proper-search.js` does the
finding. The words never rename a Mass or decide a day.
"""
from __future__ import annotations

from pathlib import Path

import _calendars

FILE = "everyday-names.yaml"
SCHEMA = "triptych-everyday-names/v1"


def read_everyday_names(root: Path) -> dict | None:
    """The table beside these calendars, or none where they have no table."""
    path = Path(root) / FILE
    if not path.exists():
        return None
    held = _calendars.read_yaml(path)
    if not isinstance(held, dict) or set(held) != {"schema", "not_here", "names"} or held["schema"] != SCHEMA:
        raise ValueError(f"{path}: not a {SCHEMA} table")
    return held


def _masses(asked: list, kinds: dict[str, str], where: str) -> list[str]:
    found: list[str] = []
    for one in asked:
        if isinstance(one, dict):
            if set(one) != {"kind"}:
                raise ValueError(f"{where}: a target is a Mass key or a kind")
            keys = [key for key, kind in kinds.items() if kind == one["kind"]]
        else:
            keys = [one] if one in kinds else []
        if not keys:
            raise ValueError(f"{where}: this missal has no Mass {one!r}")
        found += [key for key in keys if key not in found]
    return found


def names_of(root: Path, structure: dict, calendars: list[str]) -> list[dict]:
    """One missal's rows, from the table beside its calendar."""
    return rows_of(read_everyday_names(root), structure, calendars)


def rows_of(table: dict | None, structure: dict, calendars: list[str]) -> list[dict]:
    """The rows of one missal: the words, the Masses they mean, and what is not here."""
    if table is None:
        return []
    calendar = structure["calendar"]
    kinds = {mass["key"]: mass["kind"] for mass in structure["masses"]}
    rows, said = [], set()
    for entry in table["names"]:
        words = entry.get("words")
        where = f"{FILE}: {words[0] if words else entry}"
        strange = set(entry) - {"words", "not_here", *calendars}
        if not words or strange:
            raise ValueError(f"{where}: needs its words, and knows no {sorted(strange)}")
        again = {word.casefold() for word in words} & said
        if again:
            raise ValueError(f"{where}: {sorted(again)} stands twice in the table")
        said |= {word.casefold() for word in words}
        absent = (entry.get("not_here") or {}).get(calendar)
        if absent is not None and absent not in table["not_here"]:
            raise ValueError(f"{where}: no sentence is called {absent!r}")
        masses = _masses(entry.get(calendar) or [], kinds, where)
        if masses or absent:
            rows.append({"words": words, "masses": masses,
                         "not_here": table["not_here"][absent] if absent else None})
    return rows
