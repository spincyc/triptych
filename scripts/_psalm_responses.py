"""The verse each responsorial psalm's response is taken from.

The Lectionary prints a verse number beside the response of a psalm. The number
is a fact, and the wording is not ours to print, so what is held here is a
citation. A page shows the reader's own Bible at that place, and says so.
"""

from __future__ import annotations

from pathlib import Path

import _calendars

FIELDS = {"mass", "psalm", "response", "cycle", "adapted", "number", "counted", "targets", "source"}
REQUIRED = {"mass", "psalm", "response"}
TARGETS = ("vulgate", "hebrew")
# Psalms with one number everywhere and no title to count: only their verse divisions differ.
SAME_NUMBER_UNTITLED = {1, 2, 148, 149, 150}


def psalm_slots(document: dict) -> dict[tuple[str, str, str], None]:
    """Every (mass, cycle, psalm reference) a Responsorial Psalm appoints."""
    found: dict[tuple[str, str, str], None] = {}
    for body in document["sections"].values():
        for mass in body.get("masses") or []:
            for proper in mass.get("propers") or []:
                if not str(proper.get("name")).startswith("Responsorial Psalm"):
                    continue
                owners = [("", proper)]
                for field in ("cycles", "weekday_cycles"):
                    owners += list((proper.get(field) or {}).items())
                for cycle, owner in owners:
                    for entry in owner.get("verses") or []:
                        found[mass["key"], str(cycle), str(entry["ref"])] = None
    return found


def other_sources(source: dict, where: str, records: dict | None) -> set[str]:
    """The ids of the sources outside the book, each registered or given by its page."""
    names: set[str] = set()
    for entry in source.get("source") or []:
        name = entry.get("id")
        kind = {"artifact"} if "artifact" in entry else {"url", "retrieved"}
        if set(entry) != {"id", "locus"} | kind or not all(str(value).strip() for value in entry.values()):
            raise ValueError(f"{where}: source {name} needs an artifact, or a url and its date, and a locus")
        if name in names:
            raise ValueError(f"{where}: source {name} is given twice")
        if records is not None and "artifact" in entry and (
                records.get(entry["artifact"]) or {}).get("record_type") != "artifact":
            raise ValueError(f"{where}: {entry['artifact']} is not a registered artifact")
        names.add(name)
    used = {row["source"] for row in source["response"] if "source" in row}
    if used != names:
        raise ValueError(f"{where}: sources named and not given, or given and not named: {sorted(used ^ names)}")
    return names


def load(path: Path, document: dict, canon, records: dict | None = None) -> dict[tuple[str, str, str], dict]:
    """Return the rows by appointment, or refuse the file.

    A row for a psalm no Mass appoints is refused, so a corrected psalm takes its
    response with it. So is an appointment left without a row or a stated reason.
    """
    if not path.is_file():
        return {}
    source = _calendars.read_toml(path)
    where = path.name
    if source.get("schema") != 1 or not source.get("source_id"):
        raise ValueError(f"{where}: needs schema 1 and the book it was read from")
    if records is not None and (records.get(source["source_id"]) or {}).get("record_type") != "artifact":
        raise ValueError(f"{where}: {source['source_id']} is not a registered artifact")
    other_sources(source, where, records)
    appointed = psalm_slots(document)
    rows: dict[tuple[str, str, str], dict] = {}
    for row in source["response"]:
        key = (row.get("mass"), row.get("cycle", ""), row.get("psalm"))
        if set(row) - FIELDS or REQUIRED - set(row):
            raise ValueError(f"{where}: {key} has fields outside {sorted(FIELDS)}")
        if key not in appointed or key in rows:
            raise ValueError(f"{where}: {key} is not an appointed psalm, or is given twice")
        entry = canon.parse_citation(row["response"])
        psalm = entry["book"] == "Psalms"
        targets = {name: canon.parse_citation(ref) for name, ref in (row.get("targets") or {}).items()}
        if "counted" in row and not psalm or "targets" in row and (
                "counted" in row or tuple(sorted(targets, reverse=True)) != TARGETS or psalm and any(
                    named["book"] != "Psalms" or span["begin"]["chapter"] not in SAME_NUMBER_UNTITLED
                    for named in (entry, *targets.values()) for span in named["ranges"])):
            raise ValueError(f"{where}: {key} counts a psalm, or names both numberings of another book "
                             "or of a psalm with one number and no title")
        rows[key] = {
            "entry": entry,
            "adapted": bool(row.get("adapted")),
            "counted": canon.parse_citation(row["counted"]) if "counted" in row else None,
            "targets": targets,
            "number": row.get("number"),
        }
    absent = set()
    for group in source["absent"]:
        if not group["reason"].strip():
            raise ValueError(f"{where}: an absence needs its reason")
        for row in group["psalms"]:
            key = (row["mass"], row.get("cycle", ""), row["psalm"])
            if key not in appointed or key in rows or key in absent:
                raise ValueError(f"{where}: {key} is not an appointed psalm without a response")
            absent.add(key)
    missing = sorted(set(appointed) - set(rows) - absent)
    if missing:
        raise ValueError(f"{where}: no response and no reason for {missing[:5]}")
    return rows
