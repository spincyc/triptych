#!/usr/bin/env python3
"""The Mass by its parts: what changed, when, by whose act, and how we know.

`mass-parts-v1.toml` only CLASSIFIES. A row names one record that already exists
(a change of a stage dossier, an act or its departures, or a compared text) and
adds three things: the part of the Mass, one of the declared states, and a plain
sentence. Before, after, dates, sources and limits are joined from the record
here and are never typed again, so the page and the evidence cannot part ways.

WHAT IT REFUSES

  * a record, part, state, use or event that is not declared;
  * `unchanged` unless both texts were read and compare equal;
  * a sentence (`says`) on a row whose record is not established;
  * one before/after shown for two parts;
  * a departure read as something it is not (an absence called a rewording);
  * a sentence written for an older form of its record (`pin`).

The last is softer in a build: the sentence is withheld, the row says so, and
the test fails, so that a repair to a record never stops the site.

    python3 scripts/_mass_parts.py check
    python3 scripts/_mass_parts.py suggest [use]    rows for what is not placed yet
    python3 scripts/_mass_parts.py pin              fill in or renew the pins
"""
from __future__ import annotations

import argparse
from collections.abc import Iterable, Mapping
from dataclasses import replace
from difflib import SequenceMatcher
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
import tomllib

import _act_history_mass as mass
from _eucharistic_history import safe_url
from _gzip_packs import gzip_bytes, read_json_or_gz

INVENTORY = "src/sources/inventories/mass-parts-v1.toml"
CONNECTIONS = "src/sources/inventories/eucharistic-connections-v1.json"
RELATIONSHIPS = "src/sources/inventories/eucharistic-book-relationships-v1.toml"
STAGES = "src/sources/inventories/eucharistic-stages"
SCHEMA = "triptych-mass-parts/v1"
# What the manifest calls each product. A page finds them there and nowhere else.
PRODUCTS = {f"mass_{name}_path": f"mass-{name}.json.gz" for name in ("parts", "churches", "texts", "links")}

# What a departure of an act may be called. An `unrecorded` one is not established.
DEPARTURES = {
    "absent": {"removed"}, "added": {"added"}, "moved": {"moved"}, "reslotted": {"moved"},
    # A replaced prayer may keep every word and lose only a gesture; the record's own note says which.
    "replaced": {"replaced", "reworded", "rubric"}, "renamed": {"rubric"}, "unrecorded": set(),
}
LEVELS = {"text-collated": "compared", "primary-description": "described",
          "scholarly-description": "scholar", "bibliographic-only": "catalogue"}
# A line of these kinds is an instruction or a title, not words of the prayer.
INSTRUCTION = re.compile(r"(?:rubric|note|heading)\b")


class MassPartsError(ValueError):
    """The inventory says something its records do not bear out."""


def _slug(unit: Mapping[str, object]) -> str:
    return re.sub(r"^\d+-", "", str(unit["native_path"][-1]))


def _pin(facts: object) -> str:
    raw = json.dumps(facts, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()[:12]


# -------------------------------------------------------------------- records

class Records:
    """Everything a row may name, read from the tracked source files."""

    def __init__(self, root: Path):
        self.root = root
        self.acts = mass.Acts.load(root)
        self.departures: dict[str, list[dict]] = {}
        self.units: dict[str, dict] = {}
        for name, path in mass.ACT_SLICES.items():
            if not (root / path).is_file():
                continue
            data = tomllib.loads((root / path).read_text(encoding="utf-8"))
            for row in data.get("departures", []):
                self.departures.setdefault(f"{name}/{row['act']}", []).append(row)
            for row in [*data.get("units", []), *data.get("masses", [])]:
                self.units[f"{name}/{row['id']}"] = row
        self.traditions: dict[str, dict] = {}
        self.stages: dict[str, dict] = {}
        self.transitions: dict[str, dict] = {}
        self.sources: dict[str, dict] = {}
        self.gaps: list[dict] = []
        for path in sorted((root / STAGES).glob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            self.sources |= {row["id"]: row for row in data["sources"]}
            self.traditions |= {row["id"]: row for row in data["traditions"]}
            self.stages |= {row["id"]: row for row in data["stages"]}
            self.gaps += data["gaps"]
            for row in data["transitions"]:
                self.transitions[row["id"]] = row

    # Each joiner returns the facts of one record: what a page may show, whether
    # the record is established, and the event it belongs to.

    def change(self, identifier: str, index: int, names: str | None = None) -> dict:
        row = self.transitions.get(identifier)
        if row is None or not 0 <= index < len(row["changes"]):
            raise MassPartsError(f"no change {index} in transition {identifier!r}")
        one = row["changes"][index]
        limits = row.get("limitations") or []
        if names is not None and names not in " ".join(one["after"].split()):
            raise MassPartsError(f"{identifier}/{index}: its record does not say {names!r}")
        shown = {"states": names} if names else {"before": one["before"], "after": one["after"]}
        return {
            "key": f"transition:{identifier}/{index}" + (f"#{names}" if names else ""),
            "established": row["status"] == "documented" and row["evidence_level"] != "bibliographic-only",
            "basis": LEVELS[row["evidence_level"]],
            "stage": row["to_stage"], "transition": identifier,
            **shown,
            "before_at": one.get("locus_before") or "", "after_at": one.get("locus_after") or "",
            "limits": limits if isinstance(limits, str) else " ".join(limits),
            "sources": self._cited(one.get("evidence") or row.get("evidence") or [], self.sources),
        }

    @staticmethod
    def _cited(evidence: Iterable[Mapping[str, str]], sources: Mapping[str, Mapping[str, str]]) -> list[dict]:
        out = []
        for row in evidence:
            source = sources[row["source_id"]]
            made = {"title": source["title"], "url": safe_url(source.get("url")) or "", "at": row.get("locus") or ""}
            if made not in out:
                out.append(made)
        return out

    def act(self, key: str, *, units: list[str] | None = None, names: str | None = None) -> dict:
        row = self.acts.rows.get(key)
        if row is None or "title" not in row:
            raise MassPartsError(f"no act {key!r}")
        out = {
            "key": f"act:{key}", "act": key,
            "established": bool(row.get("effect_established")),
            "basis": "unread-act" if row.get("read_from") == "not-read" else "act",
            "limits": "",
            "sources": [{"title": row.get("citation") or row.get("instrument") or "",
                         "url": safe_url(row.get("source_url")) or "", "at": ""}],
        }
        said = " ".join(str(row.get("effect") or "").split())
        if units is None:
            if names is not None and names not in said:
                raise MassPartsError(f"{key}: its record does not say {names!r}")
            return {**out, "states": names or said, "key": f"act:{key}" + (f"#{names}" if names else "")}
        held: dict[str, list[dict]] = {}
        for one in self.departures.get(key, []):
            if one["kind"] != "renamed" or one.get("unit"):
                held.setdefault(str(one.get("unit") or one.get("mass")), []).append(one)
        by_kind: dict[str, list[dict]] = {}
        for one in self.departures.get(key, []):
            by_kind.setdefault(f"{one['kind']}:{one.get('unit') or one.get('mass')}", []).append(one)
        found, kinds = [], []
        for name in units:
            rows = by_kind.get(name) or held.get(name, [])
            if not rows:
                raise MassPartsError(f"{key}: no departure for {name!r}")
            found += rows
            kinds.append({one["kind"] for one in rows})
        slice_id = key.split("/")[0]
        items = []
        for one in found:
            base = self.units.get(f"{slice_id}/{one.get('unit') or one.get('mass')}", {})
            items.append({"kind": one["kind"], "name": base.get("name") or base.get("title") or "",
                          "slot": str(base.get("slot") or one.get("to_slot") or "").replace("-", " "),
                          **({"withheld": True} if one.get("withheld") else {}),
                          **({"hour": one["hour"]} if one.get("hour") else {}),
                          **({"note": " ".join(one["note"].split())} if one.get("note") else {})})
        return {**out, "basis": "books", "key": f"act:{key}#" + ",".join(units), "items": items,
                "kinds": kinds,
                "established": out["established"] and all(one["kind"] != "unrecorded" for one in found)}


# ----------------------------------------------------------------- the inventory

def load(path: Path) -> dict:
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, tomllib.TOMLDecodeError) as error:
        raise MassPartsError(f"{path.name}: {error}") from error
    if data.get("schema_version") != 1 or data.get("record_type") != "mass-parts":
        raise MassPartsError(f"{path.name}: not a mass-parts v1 inventory")
    states = {row["id"] for row in data["states"]}
    uses: dict[str, dict] = {}
    for use in data["uses"]:
        if use["id"] in uses:
            raise MassPartsError(f"use {use['id']!r} is declared twice")
        parts = [part["id"] for part in use["parts"]]
        if len(set(parts)) != len(parts):
            raise MassPartsError(f"{use['id']}: a part is declared twice")
        uses[use["id"]] = {**use, "_parts": set(parts)}
    if data.get("default_use") not in uses:
        raise MassPartsError("default_use names no declared use")
    for row in data.get("changes", []):
        where = f"{row.get('use')}: {row.get('part')}: {str(row.get('says') or '')[:50]!r}"
        if row.get("use") not in uses:
            raise MassPartsError(f"{where}: unknown use")
        if row.get("part") not in uses[row["use"]]["_parts"]:
            raise MassPartsError(f"{where}: unknown part")
        if row.get("state") not in states:
            raise MassPartsError(f"{where}: unknown state {row.get('state')!r}")
        if sum(key in row for key in ("transition", "act", "text")) != 1:
            raise MassPartsError(f"{where}: name exactly one record: transition, act or text")
    return data


def _record(records: Records, row: Mapping[str, object]) -> dict:
    if "transition" in row:
        return records.change(row["transition"], row.get("change", 0), row.get("names"))
    if "act" in row:
        return records.act(row["act"], units=row.get("units"), names=row.get("names"))
    return {"key": f"text:{row['text']}", "text": row["text"], "established": True, "basis": "compared",
            "limits": "", "sources": []}


def _facts(found: Mapping[str, object]) -> str:
    return _pin({key: value for key, value in found.items() if key in ("before", "after", "states", "items", "established")})


def check_rows(data: Mapping[str, object], records: Records, *, strict: bool = True) -> list[dict]:
    """Every row with its record, or an error that names the row."""
    owner: dict[str, tuple[str, str]] = {}
    out = []
    for row in data.get("changes", []):
        found = _record(records, row)
        where = f"{row['use']}/{row['part']} ({found['key']})"
        if found.get("before") or found.get("after") or "items" in found:
            for key in ([found["key"]] if "items" not in found else [f"{row['act']}#{unit}" for unit in row["units"]]):
                if owner.setdefault(key, (row["use"], row["part"])) != (row["use"], row["part"]):
                    raise MassPartsError(f"{where}: its before and after are shown for another part already; "
                                         "one before/after describes one part")
        if row["state"] == "unchanged" and "text" not in row:
            raise MassPartsError(f"{where}: `unchanged` needs a compared text on both sides")
        if not found["established"] and row.get("says"):
            raise MassPartsError(f"{where}: its record is not established, so no sentence may state it")
        if strict and found["established"] and "text" not in row and not str(row.get("says") or "").strip():
            raise MassPartsError(f"{where}: its record is established, so a plain sentence (`says`) is required")
        for kinds in found.get("kinds", ()):  # a prayer both moved and reworded may be shown as either
            if "unrecorded" not in kinds and not any(row["state"] in DEPARTURES[kind] for kind in kinds):
                raise MassPartsError(f"{where}: the record says {'/'.join(sorted(kinds))!r}, the row says {row['state']!r}")
        pin, stale = _facts(found), False
        if row.get("says") and "text" not in row and row.get("pin") != pin:
            if strict:
                raise MassPartsError(f"{where}: the record has changed since its sentence was written. "
                                     f"Read it again, then set pin = \"{pin}\"")
            stale = True
        out.append({"row": row, "found": found, "stale": stale, "pin": pin})
    for row in data.get("set_aside", []):
        _record(records, row)
        if not row.get("why"):
            raise MassPartsError(f"set_aside {row}: say why")
    for row in data.get("names", []):
        _names(records, row)
    return out


def problems(data: Mapping[str, object], records: Records) -> list[str]:
    """Every row the records no longer bear out, not only the first, with what the record says now."""
    out = []
    for key in ("changes", "set_aside", "names"):
        for row in data.get(key, []):
            try:
                check_rows({**data, "changes": [], "set_aside": [], "names": [], key: [row]}, records)
            except MassPartsError as error:
                now = ""
                if "record has changed" in str(error):
                    found = _record(records, row)
                    now = f"\n  sentence: {row['says']}" + "".join(
                        f"\n  {name}: {found[name]}" for name in ("before", "after", "states", "items") if found.get(name))
                out.append(f"{error}{now}")
    return out


def _names(records: Records, row: Mapping[str, object]) -> dict:
    """A name people use, kept only where the tradition's own record, or a named page of
    this project, says it. A name so disputed that no label may use it (guidance/editorial.md)
    is `common`: the page finds by it, and says that people use it."""
    held = records.traditions.get(row["tradition"])
    if held is None:
        raise MassPartsError(f"names: no tradition {row['tradition']!r}")
    said = " ".join([json.dumps(held, ensure_ascii=False)] + [
        f"{one['label']} {one['scope']} {one['summary']} {one['reception']}" for one in records.stages.values()
        if one["tradition_id"] == row["tradition"]])
    if row.get("basis_in"):
        said = (records.root / row["basis_in"]).read_text(encoding="utf-8")
    if row["basis"] not in said:
        raise MassPartsError(f"names: the record of {row['tradition']!r} does not say {row['basis']!r}")
    for name in row["names"]:
        if name.casefold() not in row["basis"].replace("*", "").casefold():
            raise MassPartsError(f"names: {name!r} is not in the words given for it")
    return {"tradition": row["tradition"], "names": list(row["names"]), **({"common": True} if row.get("basis_in") else {})}


# ------------------------------------------------------------------ word by word

def git_words(folder: Path, pairs: list[tuple[str, str]]) -> list[list[tuple[str, int, int]]]:
    """Git's own word diff of many texts at once: ('=', n, n) and ('~', removed, added)."""
    for side in ("a", "b"):
        (folder / side).mkdir()
    for number, pair in enumerate(pairs):
        for side, body in zip("ab", pair):
            (folder / side / f"{number:06}").write_text(body, encoding="utf-8")
    out: list[list[tuple[str, int, int]]] = [
        [("=", len(a.split()), len(a.split()))] if a == b and a else [] for a, b in pairs]
    here: list | None = None
    body = False
    for line in mass._git_diff(folder, "--word-diff=porcelain", "-U1000000").split("\n"):
        if line.startswith("diff --git "):
            here, body = out[int(line.rsplit("/", 1)[1])], False
        elif line.startswith("@@"):
            body = True
        elif body and line[:1] in (" ", "+", "-"):
            count = len(line[1:].split())
            if not count:
                continue
            same = line[0] == " "
            if not here or (here[-1][0] == "=") != same:
                here.append(("=" if same else "~", 0, 0))
            kind, old, new = here[-1]
            here[-1] = (kind, old + (count if line[0] != "+" else 0), new + (count if line[0] != "-" else 0))
    for (a, b), runs in zip(pairs, out):
        if (sum(r[1] for r in runs), sum(r[2] for r in runs)) != (len(a.split()), len(b.split())):
            raise MassPartsError("Git's word diff does not cover both texts")
    return out


def pieces(form: mass.Form, lines: list[tuple[str, str]]) -> list[tuple[str, str, list[str]]]:
    """The printed words, each with the words of the comparison form it stands for."""
    raw = [(kind, word) for kind, line in lines for word in line.split()]
    whole = [token.word for token in form.tokens("\n".join(line for _, line in lines))]
    alone = [[token.word for token in form.tokens(word)] for _, word in raw]
    if [word for words in alone for word in words] == whole:
        return [(kind, word, words) for (kind, word), words in zip(raw, alone)]
    out: list[tuple[str, str, list[str]]] = []
    text = ""
    for kind, word in raw:  # a word divided or joined in print: grow until it settles
        text = f"{text} {word}" if text else word
        now = [token.word for token in form.tokens(text)]
        held = [one for piece in out for one in piece[2]]
        while out and now[:len(held)] != held:
            last = out.pop()
            word, held = f"{last[1]} {word}", held[:len(held) - len(last[2])]
        out.append((kind, word, now[len(held):]))
    if [one for piece in out for one in piece[2]] != whole:
        raise MassPartsError("a printed text does not follow its comparison form")
    return out


def packed(units: list[tuple[str, str, list[str]]]) -> list:
    """[[kind, word, word, [word, tokens], ...], ...]; a plain word stands for one token."""
    out: list = []
    for kind, word, words in units:
        if not out or out[-1][0] != kind:
            out.append([kind])
        out[-1].append(word if len(words) == 1 else [word, len(words)])
    return out


class Directions:
    """Which printed lines are directions to the priest, by book."""

    def __init__(self, data: Mapping[str, object]):
        self.lines: dict[tuple[str, str], set[str]] = {}
        for row in data.get("directions", []):
            for unit, lines in row["lines"].items():
                self.lines.setdefault((row["book"], unit), set()).update(lines)
        self.used: set[tuple[str, str]] = set()

    def of(self, book: str | None, unit: Mapping[str, object], text: str) -> list[tuple[str, str]]:
        key = (book or "", _slug(unit) if unit.get("native_path") else "")
        # Where one name stands twice in a book, its section is named too.
        full = (key[0], f"{re.sub(r'^\d+-', '', unit['native_path'][-2])}/{key[1]}") if len(unit.get("native_path") or []) > 1 else key
        lines = [line.strip() for line in text.split("\n") if line.strip()]
        if INSTRUCTION.match(str(unit.get("kind") or "")):
            return [("d", line) for line in lines]
        key = full if full in self.lines else key
        named = self.lines.get(key, set())
        if named - set(lines):
            raise MassPartsError(f"{key[0]}: {key[1]} has no line {sorted(named - set(lines))[0]!r}")
        self.used.add(key)
        return [("d" if line in named else "p", line) for line in lines]


def filled(made: list[tuple[str, str, list[str]]], whole: list[str]) -> list[tuple[str, str, list[str]]]:
    """The printed words among those that a torn leaf lost or that the book leaves to memory, which stand in the compared form."""
    held = [(index, word) for index, piece in enumerate(made) for word in piece[2]]
    if [word for _, word in held] == whole:
        return made
    size = [len(piece[2]) for piece in made]
    out: list[tuple[str, str, list[str]]] = []
    for kind, a, b, c, d in SequenceMatcher(None, [word for _, word in held], whole, autojunk=False).get_opcodes():
        if kind == "equal":
            for index in dict.fromkeys(one for one, _ in held[a:b]):
                words = [word for one, word in held[a:b] if one == index]
                here = made[index]
                out += [here] if len(words) == size[index] else [(here[0], word, [word]) for word in words]
        else:
            out += [("p", "N." if word == "n" else word, [word]) for word in whole[c:d]]
    return out


def printed(form: mass.Form, use: Mapping[str, object], state: mass.State,
            payloads: Mapping[str, Mapping[str, object]], directions: Directions) -> dict[str, list]:
    """Each unit of a compared book as it was printed, with its form words."""
    out: dict[str, list] = {}
    for text in state.row.get("texts", []):
        row = mass._text_row(use, text)
        by_slug = {}
        for unit in payloads[row["id"]]["units"]:
            kept = unit["native_path"][-2:] if row.get("section_from") == "native-path" else unit["native_path"][-1:]
            by_slug["/".join(re.sub(r"^\d+-", "", part) for part in kept)] = unit
        own = form.for_book(row["id"])
        for slot, slugs in (row.get("slots") or {slug: [slug] for slug in by_slug}).items():
            path = slot if "/" in slot else f"{row['section']}/{slot}"
            if path not in state.units:
                continue
            lines = [line for slug in slugs for line in directions.of(row["id"], by_slug[slug], by_slug[slug]["text"])]
            out[path] = filled(pieces(own, lines), [token.word for token in state.units[path].tokens])
    for path, unit in state.units.items():
        out.setdefault(path, [("p", "N." if t.word == "n" else t.word, [t.word]) for t in unit.tokens])
    return {path: out[path] for path in state.units}


def slots(use: Mapping[str, object], state: mass.State, payloads: Mapping[str, Mapping[str, object]]) -> dict[str, dict[str, list[str]]]:
    """Which units of each text of a book stand at each place: {text: {place: [unit id]}}."""
    out: dict[str, dict[str, list[str]]] = {}
    for text in state.row.get("texts", []):
        row = mass._text_row(use, text)
        number = {}
        for unit in payloads[row["id"]]["units"]:
            kept = unit["native_path"][-2:] if row.get("section_from") == "native-path" else unit["native_path"][-1:]
            number["/".join(re.sub(r"^\d+-", "", part) for part in kept)] = unit["unit_id"]
        for slot, slugs in (row.get("slots") or {slug: [slug] for slug in number}).items():
            path = slot if "/" in slot else f"{row['section']}/{slot}"
            if path in state.units:
                out.setdefault(row["id"], {})[path] = [number[slug] for slug in slugs]
    return out


def _kinds(units: list[tuple[str, str, list[str]]]) -> list[str]:
    """`p` for a word of the prayer, `d` for a direction. A printed cross is a gesture."""
    return ["d" if word in mass.SIGNS else kind for kind, _, words in units for word in words]


def tally(runs: list[tuple[str, int, int]], left: list[str], right: list[str]) -> tuple[int, int]:
    """(words of the prayer that differ, words of directions that differ)."""
    i = j = words = rules = 0
    for kind, old, new in runs:
        if kind == "~":
            a, b = left[i:i + old], right[j:j + new]
            words += max(a.count("p"), b.count("p"))
            rules += max(a.count("d"), b.count("d"))
        i, j = i + old, j + new
    return words, rules


def shelves(evolution: Mapping[str, object], states: Mapping[str, list[mass.State]]) -> dict[str, list[str]]:
    """Uses that set the same prayers in the same places stand on one shelf."""
    root = {}
    for use in evolution["uses"]:
        root[use["id"]] = root.get(use.get("layout_from"), use.get("layout_from")) or use["id"]
    out: dict[str, list[str]] = {}
    for name, top in root.items():
        out.setdefault(top, []).append(name)
    return {top: names for top, names in out.items() if sum(len(states[name]) for name in names) > 1}


def book_label(name: str, when: str) -> str:
    return f"{name} {when}" if when.isdigit() else f"{name}, {when}"


def compare_books(data, evolution, states, payloads, directions: Directions) -> dict[str, dict]:
    """Every pair of books on a shelf, prayer by prayer, as Git counts them."""
    form = mass.Form.from_record(evolution["comparison_form"])
    by_use = {row["id"]: row for row in evolution["uses"]}
    named = {row["state"]: row for row in data.get("books", [])}
    out = {}
    for top, names in shelves(evolution, states).items():
        books = [state for name in names for state in states[name] if state.row.get("texts")]
        books.sort(key=lambda one: (int(one.row["date"].split("-")[0]), one.row["date"], one.use))
        # What a book carries from the one before it was not read in that book, and is not shown as its words.
        books = [replace(one, units={path: unit for path, unit in one.units.items() if unit.carried_from is None}) for one in books]
        # One printed book may be compared in two groups of prayers. The fuller reading stands for it.
        read = [({text["text"] for text in one.witnesses if text["text"]}, set(one.units)) for one in books]
        books = [one for one, (texts, units) in zip(books, read)
                 if not any(texts and texts == others and units < more for others, more in read)]
        texts = {f"{one.use}/{one.id}": printed(form, by_use[one.use], one, payloads, directions) for one in books}
        order: list[str] = []
        for one in sorted(books, key=lambda one: (one.use != top, -len(one.units))):
            for index, path in enumerate(one.units):
                if path not in order:
                    before = [p for p in list(one.units)[:index] if p in order]
                    order.insert(order.index(before[-1]) + 1 if before else 0, path)
        labels = {f"{one.use}/{one.id}": book_label(named.get(f"{one.use}/{one.id}", {}).get("name")
                                                    or one.witnesses[0]["title"], one.when) for one in books}
        jobs = [(left, right, path) for i, left in enumerate(books) for right in books[i + 1:]
                for path in order if path in left.units and path in right.units]
        with tempfile.TemporaryDirectory(prefix="mass-words-") as held:
            found = git_words(Path(held), [(a.units[p].text(), b.units[p].text()) for a, b, p in jobs])
        pairs: dict[str, dict] = {}
        kept: dict[tuple[str, str, str], list] = {}
        for (a, b, path), runs in zip(jobs, found):
            left, right = f"{a.use}/{a.id}", f"{b.use}/{b.id}"
            kept[(left, right, path)] = runs
            kept[(right, left, path)] = [(kind, new, old) for kind, old, new in runs]
            counted = tally(runs, _kinds(texts[left][path]), _kinds(texts[right][path]))
            flat: list[int] = []
            i = j = 0
            for kind, old, new in runs:
                if kind == "~":
                    flat += [i, old, j, new]
                i, j = i + old, j + new
            pairs.setdefault(f"{left}|{right}", {})[path] = [*counted, *flat]
        out[top] = {
            "id": top, "parts": order, "marked": any(kind == "d" for held in texts.values() for units in held.values() for kind, _, _ in units),
            "books": [{"id": f"{one.use}/{one.id}", "use": one.use, "date": one.row["date"], "when": one.when,
                       "name": labels[f"{one.use}/{one.id}"],
                       "title": one.witnesses[0]["title"],
                       "natives": [text["text"] for text in one.witnesses if text["text"]],
                       "act": one.station or "", "order": list(one.units)} for one in books],
            "texts": {name: {path: packed(units) for path, units in held.items()} for name, held in texts.items()},
            "pairs": pairs, "_states": {f"{one.use}/{one.id}": one for one in books}, "_printed": texts, "_runs": kept,
            # Words that stand in the comparison but not on the page of the book: {book: {prayer: [why, how many]}}
            "supplied": {f"{one.use}/{one.id}": held for one in books if (held := {
                unit: [why, len(words)] for why, rows in (("memory", one.cues), ("lost", one.lost)) for unit, words, _ in rows if unit in one.units})},
            "_slots": {f"{one.use}/{one.id}": slots(by_use[one.use], one, payloads) for one in books},
        }
    return out


# ------------------------------------------------- the rows a comparison gives

def _quoted(units: list, start: int, count: int, *, kind: str) -> str:
    """The printed words behind some words of the comparison form. A printed cross is a gesture and no word."""
    at, out = 0, []
    for own, word, words in units:
        if own == kind and any(start <= at + step < start + count and one not in mass.SIGNS for step, one in enumerate(words)):
            out.append(word)
        at += len(words)
    return " ".join(out).strip(" ,.;:")


def _read_uses(use: Mapping[str, object]) -> list[str]:
    """The compared uses behind one page: none, one or several."""
    named = use.get("texts") or []
    return [named] if isinstance(named, str) else list(named)


def text_cells(use: Mapping[str, object], name_: str, shelf: Mapping[str, object]) -> dict[str, dict[str, dict]]:
    """{state: {part: cell}} for a use whose parts name the prayers that were compared."""
    out: dict[str, dict[str, dict]] = {}
    own = [book["id"] for book in shelf["books"] if book["use"] == name_]
    named = {book["id"]: book["name"] for book in shelf["books"]}
    spoken = {name: {path: _kinds(units).count("p")
                     for path, units in shelf["_printed"][name].items()} for name in own}
    read = {name: {path.split("/")[0] for path in shelf["_states"][name].units} for name in own}

    def strayed(elder: str, name: str) -> set[str]:
        """The prayers that two books put in different places."""
        old, new = shelf["_states"][elder].units, shelf["_states"][name].units
        both = [p for p in old if p in new and spoken[elder][p] and spoken[name][p]]
        blocks = SequenceMatcher(None, both, [p for p in new if p in both], autojunk=False).get_matching_blocks()
        return set(both) - {both[b.a + step] for b in blocks for step in range(b.size)}

    for number, name in enumerate(own):
        cells = out.setdefault(name, {})
        state = shelf["_states"][name]
        for part in use["parts"]:
            patterns = part.get("units", [])
            sections = {one.split("/")[0] for one in patterns}
            if not sections & read[name]:  # nobody read this section in this book
                continue
            elder = next((one for one in reversed(own[:number]) if sections & read[one]), None)
            wanted = [p for p in dict.fromkeys([*state.units, *(shelf["_states"][elder].units if elder else ())])
                      if any(re.fullmatch(one.replace("*", ".*"), p) for one in patterns)]
            if not wanted:
                continue
            if elder is None:
                cells[part["id"]] = {"state": "base", "says": ""}
                continue
            moved = strayed(elder, name)
            here = [p for p in wanted if p in state.units]
            there = [p for p in wanted if p in shelf["_states"][elder].units]
            pair = shelf["pairs"].get(f"{elder}|{name}", {})
            alone = {p: spoken[name if p in here else elder][p] for p in wanted if p not in pair}
            words = sum(pair[p][0] for p in wanted if p in pair) + sum(alone.values())
            rules = sum(pair[p][1] for p in wanted if p in pair) + sum(1 for count in alone.values() if not count)
            cell = {"compare": [shelf["id"], elder, name, wanted], "words": words, "rules": rules}
            other = named[elder]
            if not there:
                cell |= {"state": "added", "says": f"Printed here. {other} does not have it."}
            elif not here:
                cell |= {"state": "removed", "says": f"{other} has it. This book does not."}
            elif moved & set(wanted):
                cell |= {"state": "moved", "says": ("Printed in another place" if set(here) <= moved else "Some of it is printed in another place")
                         + (f", and {_number(words, 'word')} {_differ(words)} from {other}." if words else ". The words are the same.")}
            elif words:
                cell |= {"state": _direction(shelf, elder, name, wanted), "says": _change_in_words(shelf, elder, name, wanted, words)}
            elif rules:
                cell |= {"state": "rubric", "says": "The words of the prayer are the same as in " + other + "; the directions or the signs of the cross are not."}
            else:
                cell |= {"state": "unchanged", "says": f"The same words as in {other}."}
            cells[part["id"]] = cell
    return out


def _swaps(shelf, elder: str, name: str, paths: list[str]) -> list[tuple[str, str]]:
    """(words of the prayer in the elder book, words in its place in the other), directions left out."""
    out = []
    for path in paths:
        left, right = (shelf["_printed"][book].get(path, []) for book in (elder, name))
        flat = shelf["pairs"].get(f"{elder}|{name}", {}).get(path, [0, 0])[2:]
        if not (left and right):
            flat = [0, sum(len(one[2]) for one in left), 0, sum(len(one[2]) for one in right)]
        for at in range(0, len(flat), 4):
            i, old, j, new = flat[at:at + 4]
            both = _quoted(left, i, old, kind="p"), _quoted(right, j, new, kind="p")
            if any(both):
                out.append(both)
    return out


def _direction(shelf, elder: str, name: str, paths: list[str]) -> str:
    """Whole prayers gained or lost, or prayers with other words."""
    how = set()
    for path in paths:
        if _swaps(shelf, elder, name, [path]):
            before, after = (_kinds(shelf["_printed"][book].get(path, [])).count("p") for book in (elder, name))
            how.add("reworded" if before and after else "added" if after else "removed")
    return how.pop() if len(how) == 1 else "reworded"


def _differ(count: int) -> str:
    return "differs" if count == 1 else "differ"


def _number(count: int, noun: str) -> str:
    return f"{count} {noun}{'' if count == 1 else 's'}"


def _change_in_words(shelf, elder: str, name: str, paths: list[str], words: int) -> str:
    """A few changed words are quoted; many are counted."""
    def cut(text: str) -> str:
        run = text.split()
        return text if len(run) < 13 else f"{' '.join(run[:3])} … {' '.join(run[-3:])}"

    said = []
    for was, now in _swaps(shelf, elder, name, paths):
        said.append(f"“{cut(was)}” becomes “{cut(now)}”" if was and now else f"“{cut(now)}” is added" if now else f"“{cut(was)}” is left out")
    said = [one if said.count(one) == 1 else f"{one} in {said.count(one)} places" for one in dict.fromkeys(said)]
    if said and len(said) <= 3 and max(len(one) for one in said) <= 90:
        text = "; ".join(said)
        return text[0].upper() + text[1:] + "."
    other = next(book["name"] for book in shelf["books"] if book["id"] == elder)
    return f"{_number(words, 'word')} {_differ(words)} from {other}."


# ----------------------------------------------------------------------- output

def _event_key(row: Mapping[str, object], found: Mapping[str, object], declared: list[dict], records: Records) -> dict:
    """The declared event this record belongs to, or one made from the record."""
    for event in declared:
        if event["use"] != row["use"]:
            continue
        if found.get("act") in event.get("acts", []) or found.get("stage") in event.get("stages", []) \
                or found.get("text") in event.get("texts", []):
            return event
    if found.get("stage"):
        return {"use": row["use"], "id": re.sub(r"[^a-z0-9]+", "-", found["stage"].lower()).strip("-"),
                "title": records.stages[found["stage"]]["label"], "stages": [found["stage"]]}
    return {"use": row["use"], "id": found["act"].split("/")[1], "title": records.acts.rows[found["act"]]["title"],
            "acts": [found["act"]]}


ORDINALS = {
    "first": "1st", "second": "2nd", "third": "3rd",
    **{word: f"{number}th" for number, word in enumerate(
        "fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth "
        "sixteenth seventeenth eighteenth nineteenth twentieth".split(), 4)},
    "twenty-first": "21st",
}
_ORDINAL_TOKEN = r"(?:twenty-first|[\w]+)"


def _years(stage: Mapping[str, object]) -> str:
    """A short date for the margin, from the record's years and its own words."""
    start, end, said = stage["start_year"], stage["end_year"], stage["date_label"]
    century = re.match(rf"({_ORDINAL_TOKEN})(?:(?:[-–]| and )({_ORDINAL_TOKEN}))?[ -]centur(?:y|ies)", said, re.I)
    if start is None:
        return "Date not known"
    if century and (end is None or end - start > 20):
        return "–".join(ORDINALS.get(part.lower(), part) for part in century.groups() if part) + " century"
    if re.match(r"after\b", said, re.I) and end is not None and end - start > 20:
        return f"after {start}"
    about = "about " if re.search(r"\babout\b|\baround\b|\bc\. ?\d|\bafter\b|\b(?:quarter|half) of\b", said, re.I) else ""
    return f"{about}{start}" + (f"–{end}" if end is not None and end != start else "")


def _event(event: Mapping[str, object], records: Records, states: Mapping[str, mass.State]) -> dict:
    out = {"id": event["id"], "title": event["title"], "who": "", "named": "", "records": []}
    for key in event.get("texts", []):
        state = states.get(key)
        if state is not None:
            out.setdefault("date", state.row["date"])
            out.setdefault("when", state.when)
    for key in event.get("acts", []):
        row = records.act(key)  # refuses an unknown act
        act = records.acts.rows[key]
        out.setdefault("date", str(act["date"]))
        out["who"] = out["who"] or act.get("authority") or ""
        out["named"] = out["named"] or act.get("instrument") or ""
        out.setdefault("act", key)
        out["records"].append(key.replace("/", ":"))
        out.setdefault("source", row["sources"][0])
    for key in event.get("stages", []):
        if key not in records.stages:
            raise MassPartsError(f"event {event['id']!r}: no stage {key!r}")
        stage = records.stages[key]
        out.setdefault("stage", key)
        out["records"] += stage["witness_ids"]
        if "date" not in out:
            out["when"] = _years(stage)
            if stage["start_year"] is not None:
                out["date"] = f"{stage['start_year']:04}"
        out.setdefault("dated", stage["date_label"])
    out.setdefault("date", "")
    out.setdefault("when", str(int(out["date"][:4])) if out["date"] else "Date not known")
    out["records"] = list(dict.fromkeys(out["records"]))
    return out


def project(data: Mapping[str, object], records: Records, *, evolution=None, states=None, shelves_=None,
            strict: bool = True) -> dict:
    """The page's data: uses, their parts, and every change with its evidence."""
    checked = check_rows(data, records, strict=strict)
    by_state = {f"{name}/{one.id}": one for name, held in (states or {}).items() for one in held}
    shelf_of = {book["use"]: shelf for shelf in (shelves_ or {}).values() for book in shelf["books"]}
    limits = {row["id"]: row for row in data["states"]}
    out_uses = []
    for use in data["uses"]:
        events: dict[str, dict] = {}
        declared = [row for row in data.get("events", []) if row["use"] == use["id"]]

        def place(event: Mapping[str, object], cell: dict) -> None:
            held = events.setdefault(event["id"], {**_event(event, records, by_state), "changes": []})
            held["changes"].append(cell)

        written = {}
        for one in checked:
            row, found = one["row"], one["found"]
            if row["use"] != use["id"]:
                continue
            if "text" in row:
                written[(row["text"], row["part"])] = row
                continue
            cell = {"part": row["part"], "state": row["state"], "says": "" if one["stale"] else row.get("says", ""),
                    "basis": found["basis"], "sources": found["sources"], "key": found["key"]}
            for key in ("before", "after", "before_at", "after_at", "states", "items", "limits", "transition"):
                if found.get(key):
                    cell[key] = found[key]
            if not found["established"]:
                cell["reported"] = True
            if one["stale"]:
                cell["stale"] = True
            place(_event_key(row, found, declared, records), cell)
        shown = {name: shelf_of[name] for name in _read_uses(use) if name in shelf_of}
        for reading, shelf in shown.items():
            for name, cells in text_cells(use, reading, shelf).items():
                event = next((row for row in declared if name in row.get("texts", [])), None)
                state = by_state[name]
                if event is None:
                    act = state.station
                    event = {"use": use["id"], "id": name.split("/")[1], "title": state.row["change"], "texts": [name],
                             **({"acts": [act]} if act else {})}
                for part, cell in cells.items():
                    row = written.pop((name, part), None)
                    if row is not None:
                        if row["state"] != cell["state"]:
                            raise MassPartsError(f"{use['id']}/{part} ({name}): the texts give {cell['state']!r}, "
                                                 f"the row says {row['state']!r}")
                        cell["says"] = row.get("says") or cell["says"]
                    place(event, {"part": part, "basis": "compared", "key": f"text:{name}", "sources": [], **cell})
        if written and shelves_ is not None:
            raise MassPartsError(f"{use['id']}: no compared text stands behind {sorted(written)}")
        order = {part["id"]: number for number, part in enumerate(use["parts"])}
        for event in events.values():
            event["changes"].sort(key=lambda cell: order[cell["part"]])
        parts = [{key: part[key] for key in ("id", "name", "original", "lang", "group") if key in part} for part in use["parts"]]
        cited = {f"{one['found']['transition']}/{one['row'].get('change', 0)}" for one in checked if one["found"].get("transition")}
        cited |= {f"{row['transition']}/{row.get('change', 0)}" for row in data.get("set_aside", []) if "transition" in row}
        cited |= {f"{row['act']}#{unit}" for row in [one["row"] for one in checked if one["row"]["use"] == use["id"]]
                  + data.get("set_aside", []) for unit in row.get("units", []) if "act" in row}
        lines = {one["row"]["act"] for one in checked if one["row"]["use"] == use["id"] and "act" in one["row"]}
        ranked = sorted(events.values(), key=lambda one: (int(one["date"].split("-")[0]) if one["date"] else 9999, one["date"]))
        out_uses.append({
            **{key: use[key] for key in ("id", "title", "called", "group", "about", "open", "traditions") if key in use},
            "parts": parts, "events": ranked, "shelves": sorted({shelf["id"] for shelf in shown.values()}),
            "unplaced": unplaced(use, records, cited, lines), "life": life(use, records),
            "gaps": [{key: gap[key] for key in ("period", "missing", "consequence")}
                     for gap in records.gaps if gap["tradition_id"] in use["traditions"]],
        })
        opened = use.get("open")
        if opened and shelves_ is not None and opened not in {f"{one['id']}.{cell['part']}" for one in ranked for cell in one["changes"]}:
            raise MassPartsError(f"{use['id']}: `open` names no change: {opened!r}")
        spare = {row["id"] for row in declared if shelves_ is not None or not row.get("texts")} - set(events)
        if spare:
            raise MassPartsError(f"{use['id']}: these events hold no change: {sorted(spare)}")
    out_uses = in_groups(data, out_uses)
    return {
        "schema": SCHEMA, "form": mass.FORM_ID, "default_use": data["default_use"],
        "states": [{key: limits[one][key] for key in ("id", "label") } for one in limits],
        "uses": out_uses, "stories": stories(data, out_uses), "themes": themes(data, out_uses), "names": [_names(records, row) for row in data.get("names", [])],
        "in_communion": in_communion(data, out_uses),
    }


def in_communion(data: Mapping[str, object], uses: Iterable[Mapping[str, object]]) -> list[dict]:
    """The Churches in communion with Rome, each with the Mass it has today and the event that bears this out."""
    events = {f"{use['id']}/{event['id']}": (use, event) for use in uses for event in use["events"]}
    rows, seen = [], set()
    for row in data.get("churches", []):
        if missing := [field for field in ("name", "group", "at", "today") if not row.get(field)]:
            raise MassPartsError(f"church {row.get('name')!r}: {missing[0]} is required")
        if row["at"] not in events:
            raise MassPartsError(f"church {row['name']!r}: no event {row['at']!r}")
        if row["name"] in seen or (data.get("groups") and row["group"] not in data["groups"]):
            raise MassPartsError(f"church {row['name']!r}: it stands twice, or its group is not in `groups`")
        seen.add(row["name"])
        use, event = events[row["at"]]
        rows.append({"name": row["name"], "group": row["group"], "today": row["today"], "use": use["id"], "at": f"{event['id']}.{event['changes'][0]['part']}"})
    return rows


def in_groups(data: Mapping[str, object], uses: list[dict]) -> list[dict]:
    """The pages as the chooser lists them: by group in the declared order, then by title, the opening page first."""
    groups = data.get("groups")
    if groups is None:
        return uses
    if lost := [use["id"] for use in uses if use["group"] not in groups]:
        raise MassPartsError(f"{lost[0]}: its group is not in `groups`")
    return sorted(uses, key=lambda use: (groups.index(use["group"]), use["id"] != data["default_use"], use["title"].removeprefix("The ").casefold()))


def stories(data: Mapping[str, object], uses: Iterable[Mapping[str, object]]) -> list[dict]:
    """One thread through the years. A step names a row of the page and is told in that row's own words."""
    rows, held, uses = {}, {}, list(uses)
    # Steps stand by year, and so do the stories themselves.
    years_ = {f"{use['id']}/{event['id']}": int((event.get("date") or "9999").split("-")[0]) for use in uses for event in use["events"]}
    began = lambda step: years_[f"{step['use']}/{step['at'].rsplit('.', 1)[0]}"]
    for use in uses:
        names = {part["id"]: part["name"] for part in use["parts"]}
        for event in use["events"]:
            for cell in event["changes"]:
                rows.setdefault(f"{use['id']}/{event['id']}.{cell['part']}", []).append(
                    {"use": use["id"], "at": f"{event['id']}.{cell['part']}", "read": cell.get("basis") == "compared", "part": names[cell["part"]], "when": event["when"],
                     "title": event["title"], **{key: cell[key] for key in ("state", "says", "reported") if cell.get(key)}})
    for story in data.get("stories", []):
        for field in ("title", "one_sentence", "certainty", "steps"):
            if not story.get(field):
                raise MassPartsError(f"story {story['id']!r}: {field} is required")
        if story["id"] in held:
            raise MassPartsError(f"story {story['id']!r} is told twice")
        steps = []
        for step in story["steps"]:
            found = [row for row in rows.get(step["at"], []) if row.get("says") and row["says"].startswith(step.get("says", ""))]
            found = [row for row in found if not row["read"]] or found  # a written sentence before a counted one
            if len(found) != 1:
                raise MassPartsError(f"story {story['id']!r}: {step['at']}: {len(found)} rows, one with a sentence is needed")
            steps.append({key: value for key, value in found[0].items() if key != "read"})
        steps.sort(key=began)
        held[story["id"]] = {**{key: story[key] for key in ("id", "title", "one_sentence", "certainty")}, "steps": steps}
        # It is listed under the theme most of its steps belong to, unless it names another.
        of = [theme_of(data, step["at"].split("/")[0], step["at"].rsplit(".", 1)[1]) for step in story["steps"]]
        held[story["id"]]["theme"] = story.get("theme") or max(of, key=of.count)
        if held[story["id"]]["theme"] not in {theme["id"] for theme in data.get("themes", [])} and data.get("themes"):
            raise MassPartsError(f"story {story['id']!r}: no theme {held[story['id']]['theme']!r}")
    return sorted(held.values(), key=lambda story: began(story["steps"][0]))


def theme_of(data: Mapping[str, object], use: str, part: str) -> str:
    """The theme a part belongs to: the one that names this use, else the one that names the part."""
    themes_ = data.get("themes", [])
    return next((theme["id"] for name in (f"{use}/{part}", part) for theme in themes_ if name in theme["parts"]), "")


def themes(data: Mapping[str, object], uses: Iterable[Mapping[str, object]]) -> list[dict]:
    """One part of the Mass through every rite: the rows of all pages, by year. It adds no claim of its own."""
    declared, uses = data.get("themes", []), list(uses)
    if not declared:
        return []
    named = [name for theme in declared for name in theme["parts"]]
    if twice := {name for name in named if named.count(name) > 1}:
        raise MassPartsError(f"themes: {sorted(twice)[0]!r} is in two themes")
    parts = {f"{use['id']}/{part['id']}": part["name"] for use in uses for part in use["parts"]}
    if lost := [name for name in parts if not theme_of(data, *name.split("/"))]:
        raise MassPartsError(f"themes: {lost[0]!r} is in no theme")
    if idle := set(named) - set(parts) - {name.split("/")[1] for name in parts}:
        raise MassPartsError(f"themes: no page has the part {sorted(idle)[0]!r}")
    rows: dict[str, dict[tuple, dict]] = {theme["id"]: {} for theme in declared}

    def put(theme: str, use: str, event: Mapping[str, object], cell: Mapping[str, object]) -> None:
        # One decision told on the pages of several Churches is one line here, with all of them named.
        row = rows[theme].setdefault((event["when"], cell["state"], cell["says"]), {
            "seats": [], "date": event["date"], **{key: event[key] for key in ("when", "title")},
            **{key: cell[key] for key in ("state", "says", "reported") if cell.get(key)}})
        row["seats"].append([use, f"{event['id']}.{cell['part']}", parts[f"{use}/{cell['part']}"]])

    extra = {(theme["id"], one["at"], one.get("says", "")): 0 for theme in declared for one in theme.get("also", [])}
    for use in uses:
        for event in use["events"]:
            for cell in event["changes"]:
                if cell["state"] in ("base", "unchanged") or not cell.get("says"):
                    continue
                if cell.get("basis") == "compared" and any(one["part"] == cell["part"] and one.get("basis") != "compared" for one in event["changes"]):
                    continue  # the written rows of this part say it better
                put(theme_of(data, use["id"], cell["part"]), use["id"], event, cell)
                for theme, at, says in extra:
                    if at == f"{use['id']}/{event['id']}.{cell['part']}" and cell["says"].startswith(says):
                        put(theme, use["id"], event, cell)
                        extra[theme, at, says] += 1
    if wrong := [one for one, found in extra.items() if found != 1]:
        raise MassPartsError(f"themes: {wrong[0][0]}: {wrong[0][1]}: {extra[wrong[0]]} rows, one with a sentence is needed")
    year = lambda row: (int(row["date"].split("-")[0]) if row["date"] else 9999, row["date"] or "")
    return [{**{key: theme[key] for key in ("id", "title", "about", "parts")}, "rows": sorted(rows[theme["id"]].values(), key=year)} for theme in declared]


def is_church_event(stage: Mapping[str, object]) -> bool:
    """An act of Church government, which names no part of the Mass. The record says so itself."""
    return stage["components"] == ["governance"]


def life(use: Mapping[str, object], records: Records) -> list[dict]:
    """The dated acts of Church government in the traditions of a use: never a change to its Mass."""
    rows = [one for one in records.stages.values() if one["tradition_id"] in use["traditions"] and is_church_event(one)
            and one["status"] == "documented" and one["start_year"] is not None]
    rows.sort(key=lambda one: (one["start_year"], one["end_year"], one["id"]))
    return [{"stage": one["id"], "date": f"{one['start_year']:04d}", "when": _years(one), "dated": one["date_label"],
             "title": one["label"], "about": one["summary"]} for one in rows]


def unplaced(use: Mapping[str, object], records: Records, cited: set[str], acts: set[str] | None = None) -> list[dict]:
    """Recorded changes no row has classified yet. They are shown, not hidden."""
    out = []
    for identifier, row in records.transitions.items():
        stage = records.stages.get(row["to_stage"] or "", {})
        if stage.get("tradition_id") not in use["traditions"]:
            continue
        for index, change in enumerate(row["changes"]):
            if f"{identifier}/{index}" not in cited:
                out.append({"transition": identifier, "change": index, "date": stage["date_label"],
                            "year": stage["start_year"], "title": stage["label"], "component": change["component"],
                            "before": change["before"], "after": change["after"]})
    # An act that has a line in the table must be told whole: a difference it lists and no row shows is a gap.
    # A change set aside by `set_aside` counts as told, but gives its act no line in other tables.
    lines = acts if acts is not None else {one.split("#")[0] for one in cited if "#" in one}
    for act in sorted(lines):
        for one in records.departures.get(act, []):
            unit = one.get("unit") or one.get("mass")
            if f"{act}#{unit}" in cited or f"{act}#{one['kind']}:{unit}" in cited:
                continue
            row = records.acts.rows[act]
            base = records.units.get(f"{act.split('/')[0]}/{unit}", {})
            out.append({"act": act, "unit": unit, "kind": one["kind"], "date": str(row["date"]), "year": int(str(row["date"])[:4]),
                        "title": row["title"], "component": base.get("name") or base.get("title") or one.get("name") or str(unit).split(".")[-1].replace("-", " "),
                        "before": "", "after": " ".join(str(one.get("note") or "").split())})
    return sorted(out, key=lambda one: (one["year"] is None, one["year"] or 0))


def families(records: Records) -> dict[str, dict]:
    """The family and the place of every tradition. One without them would be missing from the list of Churches."""
    import _eucharistic_history as history
    held = tomllib.loads((records.root / history.TAXONOMY_PATH).read_text(encoding="utf-8"))["traditions"]
    if lost := sorted(set(records.traditions) - set(held)):
        raise MassPartsError(f"{history.TAXONOMY_PATH}: no family for {lost[0]!r}" + (f" and {len(lost) - 1} more" if lost[1:] else ""))
    return held


def churches(data: Mapping[str, object], records: Records, payloads: Iterable[Mapping[str, object]]) -> dict:
    """One line for every Church, order and diocese we have a dated book for."""
    import _eucharistic_history as history
    taxonomy = families(records)
    labels = {row["id"]: row["label"] for row in history.RITE_FAMILIES}
    regions = {row["id"]: row["label"] for row in history.GEOGRAPHIC_REGIONS}
    read = {stage for payload in payloads for stage in payload.get("stage_ids", [])}
    names: dict[str, list[str]] = {}
    for row in data.get("names", []):
        names.setdefault(row["tradition"], []).extend(row["names"])
    page = {one: use["id"] for use in data["uses"] for one in use["traditions"]}
    rows = []
    for identifier, row in records.traditions.items():
        held = [one for one in records.stages.values() if one["tradition_id"] == identifier and one["status"] == "documented"]
        events = [one for one in held if is_church_event(one)]
        held = [one for one in held if not is_church_event(one)]  # a decree on a diocese is not a book of the Mass
        years = sorted(year for one in held for year in (one["start_year"], one["end_year"]) if year is not None)
        place = taxonomy[identifier]
        rows.append({
            "id": identifier, "label": re.sub(r"(?: manuscript)? witness(?:es)?$", "", row["label"]), "about": row["scope"], "family": place.get("rite_family", ""),
            "region": regions.get(place.get("region"), ""), "place": place.get("subregion", ""),
            "books": len(held), "years": [years[0], years[-1]] if years else [],
            "texts": sum(one["id"] in read for one in held),
            **({"events": len(events)} if events else {}),
            **({"names": names[identifier]} if identifier in names else {}),
            **({"use": page[identifier]} if identifier in page else {}),
            **({"for_comparison": True} if identifier in data.get("for_comparison", []) else {}),
        })
    unknown = set(data.get("for_comparison", [])) - set(records.traditions)
    if unknown:
        raise MassPartsError(f"for_comparison: no tradition {sorted(unknown)[0]!r}")
    return {"schema": SCHEMA, "families": [{"id": key, "label": label} for key, label in labels.items()], "churches": rows}


# ------------------------------------------------------------------ connections

def load_connections(path: Path, relationships: Mapping[str, Mapping[str, object]]) -> dict:
    """Chains and parallels. Every relationship they name must exist."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or data.get("record_type") != "eucharistic-connections":
        raise MassPartsError(f"{path.name}: not an eucharistic-connections v1 record")
    if not str(data.get("title") or "").strip():
        raise MassPartsError(f"{path.name}: title is required")  # the source library asks for it too
    seen: set[str] = set()
    for kind, key in (("chains", "links"), ("parallels", "relationship_ids")):
        for row in data[kind]:
            if row["id"] in seen:
                raise MassPartsError(f"{path.name}: {row['id']} is used twice")
            seen.add(row["id"])
            missing = [one for one in row[key] if one not in relationships]
            if missing or not row[key]:
                raise MassPartsError(f"{path.name}: {row['id']}: no relationship {missing or 'named'}")
    for row in data["chains"]:
        for field in ("title", "one_sentence", "certainty", "what_would_change_our_mind"):
            if not str(row.get(field) or "").strip():
                raise MassPartsError(f"{path.name}: {row['id']}: {field} is required")
        words = re.findall(r"\bdc-[a-z0-9-]*[a-z0-9]|\bgeez-[a-z0-9-]*[a-z0-9]", row.get("note", ""))
        missing = [one for one in words if one not in relationships]
        if missing:
            raise MassPartsError(f"{path.name}: {row['id']}: its note names no relationship {missing[0]!r}")
    for row in data.get("families", []):
        for field in ("id", "title", "one_sentence", "certainty", "what_would_change_our_mind", "base"):
            if not str(row.get(field) or "").strip():
                raise MassPartsError(f"{path.name}: {row.get('id')}: {field} is required")
        for book in row["books"]:
            if len(book["cells"]) != len(row["places"]) or not set(book["cells"]) <= {0, 1, None}:
                raise MassPartsError(f"{path.name}: {row['id']}: {book['label']} {book['when']}: one mark for each place is needed")
    for row in data["parallels"]:
        keys = [one["key"] for one in row["witnesses"]]
        for line in row["rows"]:
            if not line["text"] or set(line["text"]) - set(keys):
                raise MassPartsError(f"{path.name}: {row['id']}: a row names a book that is not listed")
    return data


def relationship_table(*paths: Path) -> tuple[dict, dict, dict]:
    """(relationships, entities, sources) of one or more inventories, by id."""
    out: tuple[dict, dict, dict] = ({}, {}, {})
    for path in paths:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        for held, table in zip(out, ("relationships", "entities", "sources")):
            for row in data.get(table, []):
                if held.setdefault(row["id"], row) is not row:
                    raise MassPartsError(f"{path.name}: {row['id']} is declared twice")
    return out


def links(data: Mapping[str, object], connections: Mapping[str, object], tables: tuple[dict, dict, dict],
          titles: Mapping[str, str], seats: Mapping[str, list], form: mass.Form) -> dict:
    """The connections page: chains, texts side by side, and one card for each link."""
    relationships, entities, sources = tables

    def end(ref: str) -> dict:
        return {**named(ref), **({"at": seats[ref]} if seats.get(ref) else {})}

    def named(ref: str) -> dict:
        name = ref.rsplit("eucharistic-books:entity:", 1)[-1]
        if name in entities:
            return {"id": ref, "label": entities[name]["label"], "about": entities[name].get("scope", ""),
                    "limits": entities[name].get("limitations", "")}
        if ref not in titles:
            raise MassPartsError(f"connections: {ref!r} is neither a book nor a named tradition")
        return {"id": ref, "label": titles[ref]}

    parts: dict[str, list[str]] = {}
    declared = {f"{use['id']}/{part['id']}" for use in data["uses"] for part in use["parts"]}
    for row in data.get("connections", []):
        if row["relationship"] not in relationships:
            raise MassPartsError(f"connections: no relationship {row['relationship']!r}")
        for part in row["parts"]:
            if part not in declared:
                raise MassPartsError(f"connections: {row['relationship']}: no part {part!r}")
            parts.setdefault(part, []).append(row["relationship"])
    wanted = [one for row in connections["chains"] for one in row["links"]]
    wanted += [one for row in connections["parallels"] for one in row["relationship_ids"]]
    for row in connections["chains"]:
        wanted += [one for one in relationships if re.search(rf"(?<![\w-]){re.escape(one)}(?![\w-])", row.get("note", ""))]
    wanted += [one for held in parts.values() for one in held]
    cards = {}
    for name in dict.fromkeys(wanted):
        row = relationships[name]
        cards[name] = {
            **{key: row.get(key, "") for key in ("kind", "label", "certainty", "scope", "basis", "limitations")},
            "from": end(row["from"]), "to": end(row["to"]),
            "sources": Records._cited(row.get("evidence", []), sources),
        }
    texts = []
    for row in connections["parallels"]:
        tongue = {one["key"]: one.get("language", "") for one in row["witnesses"]}
        made = []
        for line in row["rows"]:
            # A book that has nothing at this place is given as null, and shown as such.
            split = {key: pieces(form, [("p", text)]) for key, text in line["text"].items() if text}
            held = {key: {word for _, _, words in units for word in words} for key, units in split.items()}
            made.append({"english": line.get("english", ""), "text": dict.fromkeys(line["text"]) | {
                key: [[word, int(bool(words) and any(set(words) <= held[other] for other in held
                                                    if other != key and tongue[other] == tongue[key]))]
                      for _, word, words in units] for key, units in split.items()}})
        texts.append({**{key: row[key] for key in ("id", "title", "relationship_ids") }, "note": row.get("note", ""),
                      "books": [{**one, "source": {
                          "title": sources.get(one.get("source_id"), {}).get("title", ""),
                          "url": safe_url(sources.get(one.get("source_id"), {}).get("url")) or "",
                      }} for one in row["witnesses"]], "rows": made})
    return {"schema": SCHEMA, "form": mass.FORM_ID, "chains": connections["chains"], "texts": texts, "families": connections.get("families", []),
            "links": cards, "parts": parts}


# ------------------------------------------------------------ comparison payloads

def _align(left: list[dict], right: list[dict]) -> list[tuple[list[int], list[int]]]:
    """Which units of two books stand side by side; a one-sided unit stands alone."""
    if len(left) == 1 or len(right) == 1:
        return [(list(range(len(left))), list(range(len(right))))]

    def path(unit):
        return "/".join(unit.get("native_path") or []).lower() or str(unit.get("element_key") or unit["unit_id"]).lower()

    def leaf(unit):
        return re.split(r"[./]", path(unit))[-1]

    def plain(unit):
        return re.sub(r"^(?:main|body|text)-", "", leaf(unit)).replace("v", "u").replace("j", "i")

    for key in (path, leaf, plain):
        a, b = [key(one) for one in left], [key(one) for one in right]
        if key is plain:  # `te-igitur` and `te-igitur-clementissime` are one prayer; a rubric is not its prayer
            rule = re.compile(r"(?:^|-)rubric$|heading$|title$|usage$")
            for i, one in enumerate(a):
                for j, two in enumerate(b):
                    short, long = sorted((one, two), key=len)
                    if one != two and len(short) >= 6 and long.startswith(short + "-") and bool(rule.search(one)) == bool(rule.search(two)):
                        b[j] = one
        if not set(a) & set(b):
            continue
        out: list[tuple[list[int], list[int]]] = []
        for op, i1, i2, j1, j2 in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == "equal":
                out += [([i], [j]) for i, j in zip(range(i1, i2), range(j1, j2))]
            else:
                out += [([i], []) for i in range(i1, i2)] + [([], [j]) for j in range(j1, j2)]
        return out
    if len(left) == len(right):
        return [([i], [i]) for i in range(len(left))]
    return [(list(range(len(left))), list(range(len(right))))]


def comparison_words(payload: Mapping[str, object], form: mass.Form, directions: Directions,
                     names: Mapping[str, str]) -> tuple[list[dict], list[tuple[str, str]], list]:
    """The aligned units of one comparison, ready for Git, with what is needed to read the answer."""
    sides = []
    for side in (payload["left"], payload["right"]):
        adapter = str(side.get("adapter") or "")
        book = adapter.removeprefix("native-book:") if adapter.startswith("native-book:") else None
        own = form.for_book(book) if book else form
        sides.append([pieces(own, directions.of(book, unit, unit["source_text"])) for unit in side["members"]])
    units, jobs, held = [], [], []
    for lefts, rights in _align(payload["left"]["members"], payload["right"]["members"]):
        a = [piece for i in lefts for piece in sides[0][i]]
        b = [piece for j in rights for piece in sides[1][j]]
        old = mass.own_layout([mass.Token(word) for _, _, words in a for word in words])
        new = mass.carried_layout(old, [mass.Token(word) for _, _, words in b for word in words])
        jobs.append(tuple("".join(mass._shown(line) + "\n" for line in lines) for lines in (old, new)))
        units.append({"left": lefts, "right": rights})
        held.append((a, b))
    return units, jobs, held


def shelf_words(payload: Mapping[str, object], shelves_: Iterable[Mapping[str, object]]) -> dict[str, object] | None:
    """A comparison of two books that also stand side by side takes its runs from there, so
    no two pages can count one passage in two ways. {units, left over on each side}."""
    text = [str(side.get("adapter") or "").removeprefix("native-book:") for side in (payload["left"], payload["right"])]
    for shelf in shelves_:
        at = [next((name for name, held in shelf["_slots"].items() if one in held), None) for one in text]
        if None in at or at[0] == at[1]:
            continue
        left, right = ({}, {})
        for held, side, name, one in zip((left, right), (payload["left"], payload["right"]), at, text):
            number = {unit["unit_id"]: index for index, unit in enumerate(side["members"])}
            held |= {path: [number[unit] for unit in units] for path, units in shelf["_slots"][name][one].items()
                     if all(unit in number for unit in units)}
        units = []
        for path in [*left, *(path for path in right if path not in left)]:
            a, b = (shelf["_printed"][name][path] if path in held else [] for name, held in zip(at, (left, right)))
            size = [sum(len(words) for _, _, words in one) for one in (a, b)]
            runs = shelf["_runs"][(*at, path)] if a and b else [("~", *size)]
            counted = tally(runs, _kinds(a), _kinds(b))
            units.append({"left": left.get(path, []), "right": right.get(path, []), "words": counted[0], "rules": counted[1],
                          "runs": segments(runs, a, b)})
        order = {unit["right"][0]: unit["left"][0] for unit in units if unit["left"] and unit["right"]}
        for unit in units:
            if unit["left"]:
                unit["_at"] = (unit["left"][0], 0)
            else:  # only in the second book: after the prayer it follows there
                rank = max((there for there in order if there < unit["right"][0]), default=None)
                unit["_at"] = (-1 if rank is None else order[rank], unit["right"][0] + 1)
        units.sort(key=lambda unit: unit.pop("_at"))
        rest = [[index for index in range(len(side["members"])) if not any(index in unit[name] for unit in units)]
                for name, side in (("left", payload["left"]), ("right", payload["right"]))]
        return {"units": units, "rest": rest}
    return None


def comparison_title(payload: Mapping[str, object], names: Mapping[str, str], labels: Mapping[str, Mapping[str, str]]) -> str:
    """`Paris 1481 and Rome 1570: Canon missae`: the books first, then what is compared."""
    short = []
    for side in (payload["left"], payload["right"]):
        name = names.get(str(side.get("adapter") or "").removeprefix("native-book:")) or str(side.get("title") or "").split(":")[0].strip()
        if not name:
            raise MassPartsError(f"comparison {payload['id']}: a book has no title")
        short.append(name)
    members = payload["left"]["members"]
    path = members[0].get("native_path") or [members[0].get("element_key") or members[0]["unit_id"].split(".")[-1]]
    leaf = re.sub(r"^\d+-", "", path[-1] if len(members) == 1 or len(path) < 2 else path[-2])
    named = next((row["name"] for key, row in labels.items() if key.split("/")[-1] == leaf), "") if len(members) == 1 else ""
    return f"{short[0]} and {short[1]}: {named or leaf.replace('-', ' ').capitalize()}"


def segments(runs: list[tuple[str, int, int]], left: list, right: list) -> list[list[str]]:
    """[class, left words, right words]: `=` the same, `s` spelling or punctuation only,
    `w` other words, `d` a direction that differs. Words of a direction are `=d` and `sd`."""
    def cells(units):
        return [("d" if one in mass.SIGNS else kind, word if n == 0 else "") for kind, word, words in units for n, one in enumerate(words)]
    def whole(units):  # a printed piece that is no word of its own stays beside its neighbour
        out: list[tuple[str, str, list[str]]] = []
        for kind, word, words in units:
            if words or not out:
                out.append((kind, word, words))
            else:
                last = out[-1]
                out[-1] = (last[0], f"{last[1]} {word}", last[2])
        while len(out) > 1 and not out[0][2]:
            out[:2] = [(out[1][0], f"{out[0][1]} {out[1][1]}", out[1][2])]
        return [unit for unit in out if unit[2]]
    a, b = cells(whole(left)), cells(whole(right))
    out: list[list[str]] = []

    def put(kind, old, new):
        old, new = " ".join(w for w in old if w), " ".join(w for w in new if w)
        if not old and not new:
            return
        if out and out[-1][0] == kind:
            out[-1][1] = f"{out[-1][1]} {old}".strip()
            out[-1][2] = f"{out[-1][2]} {new}".strip()
        else:
            out.append([kind, old, new])
    i = j = 0
    for kind, old, new in runs:
        if kind == "=":
            for (own, was), (_, now) in zip(a[i:i + old], b[j:j + new]):
                put(("=" if was == now else "s") + ("d" if own == "d" else ""), [was], [now])
        else:
            for mark, name in (("p", "w"), ("d", "d")):
                put(name, [w for k, w in a[i:i + old] if k == mark], [w for k, w in b[j:j + new] if k == mark])
        i, j = i + old, j + new
    return out


# ------------------------------------------------------------------ the build step

def _load(root: Path, name: str):
    for suffix in ("", ".gz"):
        if (root / (name + suffix)).is_file():
            return read_json_or_gz(root / (name + suffix))
    raise MassPartsError(f"the built data has no {name}")


def _write(target: Path, value: object, packed_: bool) -> str:
    raw = (json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=False) + "\n").encode()
    target = target.with_name(target.name + (".gz" if packed_ else ""))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(gzip_bytes(raw) if packed_ else raw)
    return target.name


def share_inputs(payloads: Iterable[dict], file: str) -> dict:
    """Move the file stamps of all comparisons into one table, and leave each its place there.

    Every comparison names each source record behind it, some three thousand rows that
    differ little from one to the next. `files` holds each row once; a set names its rows,
    in their order, as [first, end) runs of that table.
    """
    payloads = list(payloads)
    held: dict[str, dict] = {}
    for payload in payloads:
        for row in payload["inputs"]:
            if held.setdefault(row["path"], row) != row:
                raise MassPartsError(f"comparisons disagree about the source file {row['path']}")
    place = {path: at for at, path in enumerate(sorted(held))}
    sets: dict[str, list[list[int]]] = {}
    for payload in payloads:
        rows = payload.pop("inputs")
        name = hashlib.sha256(json.dumps(rows, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode()).hexdigest()
        if name not in sets:
            runs = sets[name] = []
            for at in (place[row["path"]] for row in rows):
                if runs and runs[-1][1] == at:
                    runs[-1][1] = at + 1
                else:
                    runs.append([at, at + 1])
        payload["input_set"] = {"path": file, "set": name, "count": len(rows)}
    return {"schema": "triptych-comparison-inputs/v1", "files": [held[path] for path in sorted(held)], "sets": sets}


def write_products(built: Path, root: Path, *, inventory: Path | None = None, connections: Path | None = None,
                   relationships: Iterable[Path] = (), compressed: bool = True) -> dict:
    """Write the reader's Mass pages into an act-history data folder already holding
    the catalogue, the native texts and the comparisons, and name them in its manifest."""
    records = Records(root)
    data = load(inventory or root / INVENTORY)
    evolution = mass.load_inventory(root / data.get("texts", mass.INVENTORY))
    payloads = {path.name.split(".")[0]: read_json_or_gz(path) for path in sorted((built / "native-texts").iterdir())}

    class Unasked(dict):  # the page claims no parentage; `mass.make_plan` checks the receipts
        def __contains__(self, key): return True
        def __getitem__(self, key): return ""

    ordo = json.loads((root / evolution["ordo_units"]).read_text(encoding="utf-8")) if evolution.get("ordo_units") else None
    states, _ = mass.resolve(evolution, root, payloads, Unasked(), records.acts, ordo=ordo,
                             edition_rights=lambda edition: mass._public_domain_edition(root, edition))
    directions = Directions(data)
    made = compare_books(data, evolution, states, payloads, directions)
    parts = project(data, records, evolution=evolution, states=states, shelves_=made, strict=False)
    catalogue = _load(built, "catalogue.json")
    told, across, communion = parts.pop("stories"), parts.pop("themes"), parts.pop("in_communion")
    titles = {row["id"]: row.get("title") or row["source_record"].get("title") or row["id"] for row in catalogue["entries"]}
    for use in parts["uses"]:
        file = _write(built / "mass-parts" / f"{use['id']}.json", use, compressed)
        use |= {"path": f"mass-parts/{file}", "changes": sum(len(event["changes"]) for event in use["events"]),
                "years": [years[0], years[-1]] if (years := [event["when"] for event in use["events"] if event["date"]]) else []}
    seats = {ref: [] for use in parts["uses"] for event in use["events"] for ref in event["records"]}
    for use in parts["uses"]:
        for event in use["events"]:
            for ref in event["records"]:
                seats[ref].append([use["id"], event["id"]])
    reads = {use["id"]: _read_uses(use) for use in data["uses"]}
    parts["uses"] = [{**{key: use[key] for key in ("id", "title", "called", "group", "about", "open", "traditions", "path", "changes",
                                                   "years", "shelves") if key in use},
                      "reads": reads[use["id"]], "part_names": {part["id"]: part["name"] for part in use["parts"]}}
                     for use in parts["uses"]]
    out = {"parts": _write(built / "mass-parts.json", parts, compressed),
           "churches": _write(built / "mass-churches.json", {**churches(data, records, payloads.values()), "in_communion": communion}, compressed)}
    names = {text: book["name"] for shelf in made.values() for book in shelf["books"] for text in book["natives"]}
    index = []
    labels = {row["path"]: row for row in data.get("prayers", [])}
    sections = {row["id"]: row["name"] for row in data.get("sections", [])}
    for shelf in made.values():
        public = {key: value for key, value in shelf.items() if not key.startswith("_")}
        unnamed = {path.split("/")[0] for path in shelf["parts"]} - set(sections)
        if unnamed:
            raise MassPartsError(f"{shelf['id']}: these sections have no name for a reader; add a [[sections]] row: {sorted(unnamed)}")
        public["parts"] = [{"id": path, "group": sections[path.split("/")[0]], "name": labels.get(path, {}).get("name") or path.split("/")[1].replace("-", " ").capitalize(),
                            **{key: labels[path][key] for key in ("english", "lang") if path in labels and key in labels[path]}}
                           for path in shelf["parts"]]
        declared = next((row for row in data.get("shelves", []) if row["id"] == shelf["id"]), None)
        if declared is None:
            raise MassPartsError(f"the compared books of {shelf['id']!r} have no title for a reader; add a [[shelves]] row")
        public["marked"] = public["marked"] and not declared.get("directions_run_on")
        public |= {key: declared[key] for key in ("title", "about", "base", "lang", "uses") if key in declared}
        file = _write(built / "mass-texts" / f"{shelf['id']}.json", public, compressed)
        base_use = str(public.get("base") or "").split("/")[0]
        matching_uses = [
            use["id"] for use in parts["uses"]
            if use.get("shelves") == [shelf["id"]] and (not base_use or base_use in use.get("reads", []))
        ]
        default_use = matching_uses[0] if len(matching_uses) == 1 else ""
        index.append({"id": shelf["id"], "path": f"mass-texts/{file}", "title": public.get("title", shelf["id"]),
                      "uses": sorted({book["use"] for book in shelf["books"]}), "books": len(shelf["books"]),
                      **({"default_use": default_use} if default_use else {})})
    out["texts"] = _write(built / "mass-texts.json", {"schema": SCHEMA, "shelves": index}, compressed)
    form = mass.Form.from_record(evolution["comparison_form"])
    connections = connections or root / CONNECTIONS
    for theme in across:
        rows = theme.pop("rows")
        file = _write(built / "mass-themes" / f"{theme['id']}.json", {"schema": SCHEMA, "id": theme["id"], "rows": rows}, compressed)
        dated = [row["when"] for row in rows if row["date"]]
        theme |= {"path": f"mass-themes/{file}", "changes": len(rows), "uses": len({seat[0] for row in rows for seat in row["seats"]}),
                  "years": [dated[0], dated[-1]] if dated else []}
    if connections.is_file():
        tables = relationship_table(root / RELATIONSHIPS, *relationships)
        out["links"] = _write(built / "mass-links.json", {**links(data, load_connections(connections, tables[0]), tables, titles, seats, form),
                                                                "stories": told, "themes": across}, compressed)
    compared, jobs, answers, titled = [], [], [], {}
    for path in sorted((built / "comparisons").iterdir()):
        payload = read_json_or_gz(path)
        known = shelf_words(payload, made.values())
        if known is None or any(known["rest"]):
            sides = known["rest"] if known else [range(len(payload[side]["members"])) for side in ("left", "right")]
            part = {side: {**payload[side], "members": [payload[side]["members"][index] for index in own]}
                    for side, own in zip(("left", "right"), sides)}
            units, wanted, held = comparison_words(part, form, directions, names)
            for unit in units:
                unit["left"], unit["right"] = [sides[0][i] for i in unit["left"]], [sides[1][j] for j in unit["right"]]
        else:
            units, wanted, held = [], [], []
        compared.append((path, payload, known["units"] if known else [], units, len(wanted)))
        jobs += wanted
        answers += held
    with tempfile.TemporaryDirectory(prefix="mass-words-") as folder:
        found = git_words(Path(folder), jobs)
    if compared:
        packed = compared[0][0].name.endswith(".gz")
        shared = share_inputs((payload for _, payload, *_ in compared), "comparison-inputs.json" + ".gz" * packed)
        _write(built / "comparison-inputs.json", shared, packed)
    at = 0
    for path, payload, ready, units, count in compared:
        for unit, runs, (left, right) in zip(units, found[at:at + count], answers[at:at + count]):
            unit["words"], unit["rules"] = tally(runs, _kinds(left), _kinds(right))
            unit["runs"] = segments(runs, left, right)
        at += count
        payload["words"] = {"form": mass.FORM_ID, "title": comparison_title(payload, names, labels),
                            "units": [*ready, *units]}
        titled[payload["id"]] = payload["words"]["title"]
        _write(path.with_name(path.name.removesuffix(".gz")), payload, path.name.endswith(".gz"))
    for row in catalogue.get("comparisons", []):  # the list names its comparisons as the page does
        if not row.get("title") and row["id"] in titled:
            row["title"] = titled[row["id"]]
    by_comp_title = {
        row["id"]: row.get("title") or row.get("label") or row["id"]
        for row in catalogue.get("comparisons", [])
    }
    for entry in (catalogue.get("cross_references") or {}).get("by_record_id", {}).values():
        for comp in entry.get("comparisons", []):
            if comp.get("id") in by_comp_title and (not comp.get("title") or comp["title"] == comp["id"]):
                comp["title"] = by_comp_title[comp["id"]]
    held = next(path for path in (built / "catalogue.json.gz", built / "catalogue.json") if path.is_file())
    _write(built / "catalogue.json", catalogue, held.suffix == ".gz")
    for name in ("stage-history.json.gz", "stage-history.json"):
        stage_path = built / name
        if stage_path.is_file():
            stage_doc = read_json_or_gz(stage_path)
            for row in stage_doc.get("comparisons", []):
                if not row.get("title") and row["id"] in titled:
                    row["title"] = titled[row["id"]]
            _write(built / "stage-history.json", stage_doc, stage_path.suffix == ".gz")
            break
    xref_path = built / "edition-cross-references.json"
    if xref_path.is_file():
        xref_doc = json.loads(xref_path.read_text(encoding="utf-8"))
        for edition in (xref_doc.get("editions") or {}).values():
            for comp in edition.get("comparisons", []):
                if comp.get("id") in by_comp_title and (not comp.get("title") or comp["title"] == comp["id"]):
                    comp["title"] = by_comp_title[comp["id"]]
        xref_path.write_text(
            json.dumps(xref_doc, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n",
            encoding="utf-8",
        )
    unused = set(directions.lines) - directions.used
    if unused:
        raise MassPartsError(f"directions name a book or prayer that was not read: {sorted(unused)[0]}")
    manifest = built / "index.json"
    listed = json.loads(manifest.read_text(encoding="utf-8")) if manifest.is_file() else {}
    listed |= {f"mass_{key}_path": name for key, name in out.items()}
    manifest.write_text(json.dumps(listed, ensure_ascii=False, sort_keys=True, indent=1) + "\n", encoding="utf-8")
    return out


# ---------------------------------------------------------------- the command line

def pinned(text: str, records: Records) -> str:
    """The inventory with every `pin` written from its record."""
    blocks = re.split(r"(?m)^(?=\[)", text)
    for number, block in enumerate(blocks):
        if not block.startswith("[[changes]]"):
            continue
        row = tomllib.loads(block)["changes"][0]
        if not row.get("says") or "text" in row:
            continue
        line = f'pin = "{_facts(_record(records, row))}"\n'
        block = re.sub(r"(?m)^pin = .*\n", "", block)
        blocks[number] = re.sub(r"(?m)^(says = .*\n)", lambda found: found[1] + line, block, count=1)
    return "".join(blocks)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--inventory", type=Path)
    parser.add_argument("command", choices=("check", "suggest", "pin", "build"))
    parser.add_argument("name", nargs="?", help="a use for `suggest`, an act-history data folder for `build`")
    parser.add_argument("--connections", type=Path)
    parser.add_argument("--relationships", type=Path, action="append", default=[])
    parser.add_argument("--plain", action="store_true", help="write .json and not .json.gz")
    args = parser.parse_args(argv)
    path = args.inventory or args.root / INVENTORY
    try:
        if args.command == "build":
            print(json.dumps(write_products(Path(args.name), args.root, inventory=path, connections=args.connections,
                                            relationships=args.relationships, compressed=not args.plain)))
            return 0
        records = Records(args.root)
        if args.command == "pin":
            path.write_text(pinned(path.read_text(encoding="utf-8"), records), encoding="utf-8")
        data = load(path)
        if args.command == "check" and (found := problems(data, records)):
            raise MassPartsError("\n".join([f"{len(found)} rows to read again", *found]))
        rows = check_rows(data, records)
        if args.command == "check":
            project(data, records)  # every event, name and story finds its record
            families(records)
        if args.command != "suggest":
            print(f"{len(rows)} rows in {len(data['uses'])} uses agree with their records")
            return 0
        for use in project(data, records)["uses"]:
            for one in use["unplaced"] if args.name in (None, use["id"]) else []:
                where = (f'act = "{one["act"]}"\nunits = ["{one["unit"]}"]  # {one["kind"]}' if "act" in one
                         else f'transition = "{one["transition"]}"\nchange = {one["change"]}')
                print(f"# {one['date']}: {one['title']}\n# before: {one['before']}\n# after:  {one['after']}\n"
                      f"[[changes]]\nuse = \"{use['id']}\"\n{where}\n"
                      f"part = \"\"  # {', '.join(part['id'] for part in use['parts'])}\nstate = \"\"\nsays = \"\"\n")
        return 0
    except (MassPartsError, mass.MassHistoryError) as error:
        print(f"mass-parts: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
