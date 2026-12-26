"""Which readings of a memorial must be read, and which are only offered.

The weekday's readings are read on a memorial unless the memorial has proper
ones, which the Ordo lectionum marks one by one (Praenotanda 82-83). This module
loads those marks for the page data; the reader does the joining, because only a
date says which weekday the memorial falls on.
"""

from __future__ import annotations

import re
from pathlib import Path

import _calendars

# A psalm answers the reading before it, and an acclamation greets the Gospel
# after it, so each goes with its reading when the two sources are joined.
COMPANIONS = {
    "First Reading": ("First Reading", "Responsorial Psalm"),
    "Gospel": ("Gospel Acclamation", "Gospel"),
}
SLOTS = ("First Reading", "Responsorial Psalm", "Gospel Acclamation", "Gospel")
_VARIANT = re.compile(r" \([^)]*\)$")


def base_slot(name: str) -> str:
    """The slot a longer label belongs to: `Gospel (shorter form)` is the Gospel."""
    return _VARIANT.sub("", name)


def memorials(document: dict) -> dict[str, dict]:
    return {mass["key"]: mass for body in document["sections"].values()
            for mass in body.get("masses") or [] if "memorial" in str(mass.get("rank")).lower()}


def load(path: Path, document: dict, records: dict) -> dict[str, dict]:
    """Return `{mass: {proper, keep, locus, url?}}` for every memorial, or refuse the file."""
    if not path.is_file():
        return {}
    source = _calendars.read_toml(path)
    held = memorials(document)
    rule = records.get(source.get("rule_source_id")) or {}
    if source.get("schema") != 1 or rule.get("record_type") != "passage" or not source.get("rule_locus"):
        raise ValueError(f"{path.name}: the rule needs its registered passage and place")
    result: dict[str, dict] = {}
    for row in source["proper"]:
        key, slots = row["mass"], row["slots"]
        own = {base_slot(proper["name"]) for proper in (held.get(key) or {}).get("propers", [])}
        named = row.get("source_id")
        if (key not in held or key in result or not slots or len(set(slots)) != len(slots)
                or not set(slots) <= own & set(SLOTS)
                or named is not None and (records.get(named) or {}).get("record_type") != "artifact"
                or not row["url"].startswith("https://") or not row["locus"].strip()):
            raise ValueError(f"{path.name}: {key} marks a reading it does not have, or lacks its source")
        kept = {one for slot in slots for one in COMPANIONS.get(slot, (slot,))}
        result[key] = {"proper": list(slots), "keep": [slot for slot in SLOTS if slot in kept],
                       "locus": row["locus"], "url": row["url"]}
    for group in source["unmarked"]:
        if not group["basis"].strip():
            raise ValueError(f"{path.name}: an unmarked group needs its basis")
        for key in group["masses"]:
            if key not in held or key in result:
                raise ValueError(f"{path.name}: {key} is not a memorial here, or is listed twice")
            result[key] = {"proper": [], "keep": [], "locus": source["rule_locus"]}
    missing = sorted(set(held) - set(result))
    if missing:
        raise ValueError(f"{path.name}: no ruling for {', '.join(missing)}")
    return result
