#!/usr/bin/env python3
"""What may live under `src/sources/calendars`, and which tool owns each kind.

A calendar directory used to hold exactly one kind of file, so the tools that
read it discovered their inputs with `rglob("*.yaml")` and treated whatever they
found as a mass index. That was an accident of there being only one kind, not a
decision that there could only ever be one: the moment a second kind of
calendar-scoped source landed beside `propers.yaml`, every one of those globs
read it as a mass index and failed on its missing `sections`.

So discovery is by the declared schema, and it lives here once. A file whose
schema names a kind another tool owns is skipped and *reported as skipped*; a
file whose schema is recognised by nobody is a hard failure. Silently ignoring
an unclassifiable file would be worse than the noisy failure it replaces --- a
mass index with a mistyped schema string would simply stop being checked.

It owns the other half of that seam too: which header fields a companion may
*not* carry. A calendar directory describes one book, and the mass index is the
file that identifies it. A companion that retypes the identity is a second copy
with nothing comparing it to the first, which is what `restated_identity`
refuses.
"""
from __future__ import annotations

from contextlib import contextmanager
from contextvars import ContextVar
import copy
import hashlib
import json
import os
import pickle
import re
import tomllib
from _tooling import prune_cache
from datetime import date as calendar_date
from pathlib import Path

# `yaml` is imported where it is parsed, not here. Every tool that touches a
# calendar imports this module, and PyYAML costs 6.8ms to import --- for a
# parse that, with the cache warm, usually never happens.

PROPER_CITATION_ROLE_SCHEMA = "triptych-proper-citation-role/v1"


def citation_reading_role(entry: dict, owner_source: str | None = None) -> dict | None:
    """A source-declared citation use; neither text similarity nor a new body claim."""
    if "reading_role" not in entry:
        return None
    role = entry["reading_role"]
    if (not isinstance(role, dict)
        or set(role) != {"schema", "kind", "source_id", "locus"}
        or role.get("schema") != PROPER_CITATION_ROLE_SCHEMA
        or role.get("kind") not in {"embedded-quotation", "following-psalm"}
        or not isinstance(role.get("source_id"), str)
        or not re.fullmatch(r"passage\.[a-z0-9][a-z0-9_.-]*", role["source_id"])
        or not isinstance(role.get("locus"), str) or not role["locus"].strip()
        or role["kind"] == "following-psalm" and entry.get("book") != "Psalms"
        or owner_source != "mixed"):
        raise ValueError("invalid source-owned Proper citation role")
    return dict(role)


MASS_INDEX_SCHEMA = "triptych-calendar-masses/v1"
MASS_INDEX = "propers.yaml"

# Every other schema that legitimately sits in a calendar directory, with the
# tool that validates it. Adding a kind of calendar source means adding a line
# here and nowhere else.
COMPANION_SCHEMAS = {
    "triptych-calendar-rubrics/v1": "calendar-rubrics",
    "triptych-calendar-titles/v1": "mass-propers",
    "triptych-everyday-names/v1": "mass-propers",
    "triptych-kalendarium/v1": "calendar-rubrics",
    "triptych-reading-hints/v1": "mass-propers",
    "triptych-saint-names/v1": "mass-propers",
}

# The identity of the book a calendar's masses are printed in. Since
# 2026-11-14 both names come from the missal designator registry
# (`_missal_designators`), which gives every coherent missal one affirmative
# designator: `edition` is that designator and `edition_short` its derived
# final segment ("1962 typical edition"), the one a select control has room
# for. Neither the mass index nor a companion beside it may write either out
# again; `restated_identity` refuses the copy. A synthetic calendar root with
# no registry keeps its own header, which is what fixtures exercise.
INDEX_OWNED = ("edition", "edition_short")

# The one way a mass or a proper says "this text is appointed here, and it is
# printed there". The books say it constantly and this schema could not: a
# fourth-class feria takes the preceding Sunday's Mass, a resumed Sunday after
# the Epiphany takes that Sunday's orations under the twenty-third Sunday after
# Pentecost's chants, a third-class saint takes a whole Mass from the Commune
# Sanctorum and supplies only a Collect. With no way to say it, the only way to
# carry such a day was to retype the text beside itself, and the copies drift:
# `resumed-epiphany-5` and `epiphany-5` held one Collect twice and disagreed at
# `caelestis` against `coelestis`, four such pairs disagreeing in five ways.
#
# `mass` names a mass key in the same file, `form` one of that mass's forms,
# and — on a proper only — `proper` the slot to take, defaulting to the
# referring proper's own name. `citation` records the edition's own printed
# pointer ("Missa Statuit, de Communi unius Martyris I loco [4]"), which is the
# evidence that the reference is the book's and not the reader's.
TAKES_FROM = "takes_from"
# Sections a reader chooses from and no day appoints: Masses for the dead, votive
# Masses and the Orationes diversae. Like a Common their entries have neither a
# season nor a date; unlike a Common they are complete in themselves.
CHOSEN_KINDS = ("requiem", "votive", "occasional-prayers")
# What a reader must know before choosing in such a Mass: when it may be used, or
# that the book offers more than stands here. Each note is one plain sentence with
# the place in the book that says so. A section's notes stand on all its Masses.
READER_NOTES = "reader_notes"
COMMON_SETS = "common_sets"
# In a Common set: two of its options are one prayer, printed with and without
# the words said only in one place. Fields: src/sources/calendars/README.md.
PLACE_WORDS = "place_words"
REFERENCE_FIELDS = ("mass", "form", "proper", "citation", "note", "latin_ending", COMMON_SETS, "appointment_overrides")
# A proper that takes its text from elsewhere holds no text of its own. Naming
# the slot twice is the restatement this key exists to remove, so the incipit
# comes from the resolved proper and may not be retyped beside the reference.
REFERENCE_EXCLUDES = (
    "source", "text", "verses", "cycles", "weekday_cycles", "incipit", "translations",
)

# A source Proper can state why it is not one cumulative member of the normal
# Ordinary frame.  This is row-local because alternatives and exceptional
# before/after-frame material are facts about the exact appointment, including
# a referenced appointment, rather than about a same-named slot everywhere.
ORDINARY_DISPOSITION = "ordinary_disposition"
ORDINARY_DISPOSITION_KINDS = frozenset({"alternative", "unplaced", "conditional"})
ORDINARY_ALTERNATIVE_FIELDS = frozenset({"kind", "group", "option", "basis"})
ORDINARY_UNPLACED_FIELDS = frozenset({"kind", "group", "region", "basis"})
ORDINARY_UNPLACED_REGIONS = frozenset({"before-frame", "after-frame"})
ORDINARY_DISPOSITION_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
PROPER_APPOINTMENT_FACTS = "proper_appointment_facts"
APPOINTMENT_APPLICABILITY = "appointment_applicability"
PROPER_SOURCE_PATHS = "proper_source_paths"
SOURCE_PATH_RELATION = "source_path_relation"


def _source_path_id(value: object, where: str) -> None:
    if not isinstance(value, str) or not ORDINARY_DISPOSITION_ID.fullmatch(value):
        raise ValueError(f"{where} must be a lowercase kebab-case id")


def validate_source_path_relation(value: object) -> str:
    """Validate the derived row guard without adding source semantics."""
    _source_path_id(value, "derived source_path_relation")
    return value


def validate_material_cycle(value: object) -> dict:
    if not isinstance(value, dict) or set(value) != {"family", "cycle"}:
        raise ValueError("source path material_cycle requires exactly family and cycle")
    families = {"cycles": ("A", "B", "C"), "weekday_cycles": ("I", "II"), None: ("all",)}
    family = value["family"]
    if not (family is None or isinstance(family, str)) or family not in families or value["cycle"] not in families[family]:
        raise ValueError("source path material_cycle family and cycle must be paired")
    return dict(value)


def validate_proper_source_paths(value: object) -> list[dict]:
    """Validate authored relation syntax; origin and held landing are derived."""
    if not isinstance(value, list) or not value:
        raise ValueError("proper_source_paths must be a nonempty array")
    relations = set()
    for relation in value:
        if not isinstance(relation, dict) or set(relation) != {"id", "form_id", "basis", "paths"}:
            raise ValueError("source path relation requires exactly id, form_id, basis, paths; source_edition is derived")
        for field in ("id", "form_id"):
            _source_path_id(relation[field], "source path relation " + field)
        identity = (relation["form_id"], relation["id"])
        if identity in relations:
            raise ValueError("proper_source_paths repeats a relation id on one form")
        relations.add(identity)
        if not isinstance(relation["basis"], str) or not relation["basis"].strip():
            raise ValueError("source path relation basis must be nonempty")
        if not isinstance(relation["paths"], list) or not relation["paths"]:
            raise ValueError("source path relation paths must be a nonempty array")
        paths = set()
        for path in relation["paths"]:
            required = {"id", "standing", "calendar_cycles", "choices", "members"}
            if not isinstance(path, dict) or not required <= set(path) or set(path) - required - {"when"}:
                raise ValueError("source path requires exact id, standing, calendar_cycles, choices, members and optional when")
            _source_path_id(path["id"], "source path id")
            if path["id"] in paths:
                raise ValueError("source path relation repeats a path id")
            paths.add(path["id"])
            if path["standing"] not in ("principal", "optional"):
                raise ValueError("source path standing must be principal or optional")
            course = path["calendar_cycles"]
            if not isinstance(course, dict) or set(course) != {"family", "in"}:
                raise ValueError("source path calendar_cycles requires exactly family and in")
            allowed = {"sunday": ("A", "B", "C"), "weekday": ("I", "II")}
            values = course["in"]
            if (not isinstance(course["family"], str) or course["family"] not in allowed
                    or not isinstance(values, list) or not values
                    or any(not isinstance(item, str) or item not in allowed[course["family"]] for item in values)
                    or len(set(values)) != len(values)):
                raise ValueError("source path calendar_cycles must contain distinct paired course values")
            choices = path["choices"]
            if not isinstance(choices, dict):
                raise ValueError("source path choices must be a mapping")
            for group, option in choices.items():
                _source_path_id(group, "source path choice group")
                _source_path_id(option, "source path choice option")
            if "when" in path:
                when = path["when"]
                if not isinstance(when, dict) or set(when) != {"fact", "is"}:
                    raise ValueError("source path when requires exactly fact and is")
                _source_path_id(when["fact"], "source path when.fact")
                if type(when["is"]) is not bool:
                    raise ValueError("source path when.is must be a boolean")
            if not isinstance(path["members"], list) or not path["members"]:
                raise ValueError("source path members must be a nonempty array")
            members = set()
            for member in path["members"]:
                if not isinstance(member, dict) or set(member) != {"appointment", "material_cycle"}:
                    raise ValueError("source path member requires exactly appointment and material_cycle")
                coordinate = validate_appointment_coordinate(member["appointment"])
                token = _appointment_token(coordinate)
                if token in members:
                    raise ValueError("source path repeats an appointment member")
                members.add(token)
                if coordinate["form_id"] != relation["form_id"]:
                    raise ValueError("source path member belongs to another authored form")
                validate_material_cycle(member["material_cycle"])
    return value


def _appointment_token(coordinate: dict) -> tuple:
    return tuple(coordinate[field] for field in ("mass", "form_id", "proper", "occurrence"))


class _SourcePathRelation(dict):
    """Original source edition survives shallow Mass copies and foreign merges."""
    def __init__(self, relation: dict, source_edition: str):
        super().__init__(relation)
        self.source_edition = getattr(relation, "source_edition", source_edition)


def _source_path_relations(mass: dict, calendar: str) -> list[dict]:
    if PROPER_SOURCE_PATHS not in mass:
        return []
    relations = validate_proper_source_paths(mass[PROPER_SOURCE_PATHS])
    carried = [_SourcePathRelation(relation, calendar) for relation in relations]
    for relation in carried:
        _source_path_id(relation.source_edition, "derived source path source_edition")
    return carried


def public_proper_source_paths(document: dict, mass: dict) -> list[dict]:
    """Project validated relations with their derived original edition."""
    relations = _source_path_relations(mass, str(document.get("calendar") or ""))
    if not relations:
        return []
    _, problems = resolve_propers(document, mass)
    if problems:
        raise ValueError("; ".join(problems))
    return [{**relation, "source_edition": relation.source_edition} for relation in relations]


def _source_path_authored_rows(mass: dict) -> dict[tuple, dict]:
    owned = {}
    forms = [("main", mass.get("propers") or [])]
    authored_ids = [form.get("id") for form in mass.get("forms") or [] if isinstance(form, dict)]
    for form_id in authored_ids:
        _source_path_id(form_id, "source path authored form")
    if len(set(authored_ids)) != len(authored_ids) or "main" in authored_ids:
        raise ValueError("source path authored form id must be unique and cannot be main")
    forms.extend((form.get("id"), form.get("propers") or []) for form in mass.get("forms") or [] if isinstance(form, dict))
    for form_id, rows in forms:
        seen = {}
        for proper in rows:
            if not isinstance(proper, dict):
                continue
            name = str(proper.get("name") or "")
            seen[name] = seen.get(name, 0) + 1
            coordinate = {"mass": mass.get("key"), "form_id": form_id, "proper": name, "occurrence": seen[name]}
            validate_appointment_coordinate(coordinate)
            token = _appointment_token(coordinate)
            if token in owned:
                raise ValueError("source path authored appointment coordinate is ambiguous")
            owned[token] = proper
    return owned


def validate_source_path_material(proper: dict) -> None:
    """Admit every authored cycle owner before any path can suppress it."""
    families = {"cycles": ("A", "B", "C"), "weekday_cycles": ("I", "II")}
    present = [family for family in families if family in proper]
    if len(present) > 1:
        raise ValueError("source path Proper carries both Sunday and weekday cycle families")
    for family in present:
        owners = proper[family]
        if not isinstance(owners, dict) or not owners:
            raise ValueError("source path cycle family must be a nonempty mapping")
        if any(not isinstance(key, str) or key not in families[family] for key in owners):
            raise ValueError("source path material has unsupported authored cycle keys")
        if any(field in proper for field in ("text", "verses", "translations")):
            raise ValueError("source path cyclic Proper cannot also carry top-level material")
        for owner in owners.values():
            fields = {"source", "verses", "text", "incipit", "notes", "psalm_numbering", "translations", "text_status"}
            if not isinstance(owner, dict) or not owner or set(owner) - fields:
                raise ValueError("source path authored cycle owner is malformed")
            source = owner.get("source", proper.get("source"))
            if source not in ("scripture", "mixed", "composed"):
                raise ValueError("source path cycle owner has no held source kind")
            if "text" in owner and (not isinstance(owner["text"], str) or not owner["text"].strip()):
                raise ValueError("source path cycle owner text must be nonempty")
            if source in ("scripture", "mixed") and (not isinstance(owner.get("verses"), list) or not owner["verses"] or any(not isinstance(verse, dict) for verse in owner["verses"])):
                raise ValueError("source path Scripture cycle owner must retain its verses")
            if source == "scripture" and "text" in owner or source == "composed" and "verses" in owner:
                raise ValueError("source path cycle owner contradicts its source kind")
            if source in ("composed", "mixed") and "text" not in owner and "text_status" not in owner:
                raise ValueError("source path cycle owner must retain its body or typed absence")
            if "text_status" in owner:
                status = owner["text_status"]
                if (not isinstance(status, dict) or set(status) != {"state", "scope", "reasons"}
                        or status["state"] != "unavailable" or status["scope"] != "proper-body"
                        or not isinstance(status["reasons"], list) or not status["reasons"]
                        or "text" in owner):
                    raise ValueError("source path cycle owner has a malformed body absence")
                for reason in status["reasons"]:
                    if (not isinstance(reason, dict) or reason.get("kind") not in ("witness-gap", "rights-withheld", "no-exemplar")
                            or set(reason) - {"kind", "source_id"}
                            or (reason["kind"] == "no-exemplar" and "source_id" in reason)
                            or (reason["kind"] != "no-exemplar" and (not isinstance(reason.get("source_id"), str) or not reason["source_id"].strip()))):
                        raise ValueError("source path cycle owner has a malformed body absence reason")


def _proper_source_path_problems(document: dict, mass: dict, entries: list) -> list[str]:
    try:
        relations = _source_path_relations(mass, str(document.get("calendar") or ""))
        guards = [proper for _, proper, _ in entries if getattr(proper, SOURCE_PATH_RELATION, None) is not None]
        if not relations:
            if guards:
                raise ValueError("whole-Mass source path inheritance requires the exact authored relation owner and form")
            return []
        owned = _source_path_authored_rows(mass)
        # Validate all source branches, including rows outside the union and
        # every unselected material cycle, before checking concrete selectors.
        for proper in owned.values():
            validate_source_path_material(proper)
        resolved = {}
        for _, proper, _ in entries:
            validate_source_path_material(proper)
            coordinate = getattr(proper, "appointment_identity", None)
            if coordinate is not None:
                token = _appointment_token(coordinate)
                if token in resolved:
                    raise ValueError("source path resolved appointment coordinate is ambiguous")
                resolved[token] = proper
        groups = {}
        group_names = set()
        for token, proper in owned.items():
            disposition = proper.get(ORDINARY_DISPOSITION)
            if not isinstance(disposition, dict):
                continue
            disposition = validate_ordinary_disposition(disposition)
            group_names.add((token[1], disposition["group"]))
            if disposition["kind"] == "alternative":
                groups.setdefault((token[1], disposition["group"]), {}).setdefault(disposition["option"], set()).add(token)
        extents = set()
        expected_guards = {}
        held_forms = {str(form.get("id")) for form in mass.get("forms") or [] if isinstance(form, dict)} if mass.get("forms") else {"main"}
        for relation in relations:
            form_id, relation_id = relation["form_id"], relation["id"]
            if form_id not in held_forms:
                raise ValueError("source path relation names an unheld authored form")
            if (form_id, relation_id) in group_names:
                raise ValueError("source path relation id collides with an actual Proper group")
            union = set()
            for path in relation["paths"]:
                members = {_appointment_token(member["appointment"]) for member in path["members"]}
                for member in path["members"]:
                    coordinate = member["appointment"]
                    token = _appointment_token(coordinate)
                    if coordinate["mass"] != mass.get("key") or token not in owned or token not in resolved:
                        raise ValueError("source path member must land on one exact same-Mass authored appointment")
                    proper = resolved[token]
                    selector = member["material_cycle"]
                    family, cycle = selector["family"], selector["cycle"]
                    if family is None:
                        if "cycles" in proper or "weekday_cycles" in proper:
                            raise ValueError("source path noncyclic selector cannot select a cyclic Proper")
                        if not (proper.get("text") or proper.get("verses") or proper.get("text_status")):
                            raise ValueError("source path noncyclic selector has no held material owner")
                    elif not isinstance((proper.get(family) or {}).get(cycle), dict):
                        raise ValueError("source path material selector is not held on its exact terminal row")
                    if relation.source_edition != document.get("calendar"):
                        marker = getattr(proper, APPOINTMENT_APPLICABILITY, None)
                        if marker is None or marker.get("source_edition") != relation.source_edition:
                            raise ValueError("foreign source path union requires its original unsupported applicability marker")
                    disposition = proper.get(ORDINARY_DISPOSITION)
                    if isinstance(disposition, dict) and disposition.get("kind") == "alternative" and path["choices"].get(disposition["group"]) != disposition["option"]:
                        raise ValueError("source path member requires its exact actual group option")
                for group, option in path["choices"].items():
                    options = groups.get((form_id, group))
                    if not options or option not in options:
                        raise ValueError("source path choice names an unknown actual group or option")
                    selected = options[option]
                    full_group = set().union(*options.values())
                    if members & full_group != selected:
                        raise ValueError("source path must include the complete selected actual option bundle")
                union.update(members)
            owned_groups = {group for path in relation["paths"] for group in path["choices"]}
            for group in owned_groups:
                if not set().union(*groups[(form_id, group)].values()) <= union:
                    raise ValueError("source path relation must own every raw member of each actual group")
            if union & extents:
                raise ValueError("source path relation extents must be disjoint")
            extents.update(union)
            for token in union:
                expected_guards[token] = relation_id
        actual_guards = {_appointment_token(proper.appointment_identity): getattr(proper, SOURCE_PATH_RELATION) for proper in guards}
        if actual_guards != expected_guards:
            raise ValueError("source path relation membership lost its exact appointment guard")
    except (ValueError, TypeError, KeyError) as error:
        return [f"mass {mass.get('key', '')}: {error}"]
    return []


def validate_appointment_applicability(value: object, calendar: str | None = None) -> dict:
    """A derived applicability boundary, independent of text availability."""
    fields = {"state", "reason", "source_edition", "target_edition", "basis"}
    if not isinstance(value, dict) or set(value) != fields:
        raise ValueError("appointment_applicability requires exact state, reason, source_edition, target_edition, basis")
    if value["state"] != "unresolved" or value["reason"] != "foreign-source-applicability":
        raise ValueError("appointment_applicability has an unsupported state or reason")
    for field in ("source_edition", "target_edition"):
        if not isinstance(value[field], str) or not ORDINARY_DISPOSITION_ID.fullmatch(value[field]):
            raise ValueError(f"appointment_applicability {field} must be a lowercase kebab-case edition code")
    if value["source_edition"] == value["target_edition"]:
        raise ValueError("appointment_applicability source and target editions must differ")
    if calendar is not None and value["target_edition"] != calendar:
        raise ValueError("appointment_applicability names another target edition")
    if not isinstance(value["basis"], str) or not value["basis"].strip():
        raise ValueError("appointment_applicability basis must be nonempty")
    return dict(value)


def validate_appointment_coordinate(value: object) -> dict:
    """An exact authored source coordinate; never a display-label join."""
    if not isinstance(value, dict) or set(value) != {"mass", "form_id", "proper", "occurrence"}:
        raise ValueError("appointment coordinate requires exactly mass, form_id, proper, occurrence")
    for field in ("mass", "form_id"):
        if not isinstance(value[field], str) or not ORDINARY_DISPOSITION_ID.fullmatch(value[field]):
            raise ValueError(f"appointment coordinate {field} must be a lowercase kebab-case id")
    if not isinstance(value["proper"], str) or not value["proper"].strip():
        raise ValueError("appointment coordinate proper must be a nonempty source name")
    if type(value["occurrence"]) is not int or value["occurrence"] < 1:
        raise ValueError("appointment coordinate occurrence must be a positive integer")
    return dict(value)


def validate_appointment_when(value: object) -> dict:
    if not isinstance(value, dict) or set(value) != {"fact", "in"}:
        raise ValueError("appointment when requires exactly fact and in")
    if not isinstance(value["fact"], str) or not ORDINARY_DISPOSITION_ID.fullmatch(value["fact"]):
        raise ValueError("appointment when.fact must be a lowercase kebab-case id")
    values = value["in"]
    if (not isinstance(values, list) or not values
            or any(not isinstance(item, str) or not ORDINARY_DISPOSITION_ID.fullmatch(item) for item in values)
            or len(set(values)) != len(values)):
        raise ValueError("appointment when.in must contain distinct enum ids")
    return {"fact": value["fact"], "in": list(values)}


def validate_proper_appointment_facts(
    value: object,
    calendar: str,
    *,
    document: dict | None = None,
    masses: dict[str, dict] | None = None,
) -> dict:
    if not isinstance(value, dict) or not value:
        raise ValueError(f"{PROPER_APPOINTMENT_FACTS} must be a nonempty mapping")
    for identifier, fact in value.items():
        if not isinstance(identifier, str) or not ORDINARY_DISPOSITION_ID.fullmatch(identifier):
            raise ValueError("proper appointment fact ids must be lowercase kebab-case")
        selectors = {"season_values", "mass_values", "usage_values"} & set(fact) if isinstance(fact, dict) else set()
        if not isinstance(fact, dict) or len(selectors) != 1 or set(fact) != {"edition", "values", "basis", *selectors}:
            raise ValueError(f"appointment fact {identifier!r} has an unsupported shape")
        if fact["edition"] != calendar:
            raise ValueError(f"appointment fact {identifier!r} names a different edition")
        values = fact["values"]
        if (not isinstance(values, list) or not values
                or any(not isinstance(item, str) or not ORDINARY_DISPOSITION_ID.fullmatch(item) for item in values)
                or len(values) != len(set(values))):
            raise ValueError(f"appointment fact {identifier!r} values must be distinct enum ids")
        if "season_values" in fact:
            seasons = fact["season_values"]
            if not isinstance(seasons, dict) or not seasons:
                raise ValueError(f"appointment fact {identifier!r} season_values must be a nonempty mapping")
            if any(not isinstance(season, str) or not ORDINARY_DISPOSITION_ID.fullmatch(season)
                   or (answer is not None and answer not in values) for season, answer in seasons.items()):
                raise ValueError(f"appointment fact {identifier!r} has an unknown season value")
        elif "mass_values" in fact:
            bindings = fact["mass_values"]
            if not isinstance(bindings, dict) or not bindings:
                raise ValueError(f"appointment fact {identifier!r} mass_values must be a nonempty mapping")
            known_masses = masses if masses is not None else (mass_index(document) if document is not None else None)
            for mass, binding in bindings.items():
                if not isinstance(mass, str) or not ORDINARY_DISPOSITION_ID.fullmatch(mass):
                    raise ValueError(f"appointment fact {identifier!r} mass_values requires exact source Mass keys")
                if (not isinstance(binding, dict) or set(binding) != {"value", "basis"}
                        or not isinstance(binding["value"], str) or binding["value"] not in values
                        or not isinstance(binding["basis"], str) or not binding["basis"].strip()):
                    raise ValueError(f"appointment fact {identifier!r} mass_values requires exact declared value and nonempty basis")
                if known_masses is not None and mass not in known_masses:
                    raise ValueError(f"appointment fact {identifier!r} mass_values names an unheld source Mass {mass!r}")
        else:
            usages = fact["usage_values"]
            permitted = [{"own-sunday", "borrowed-feria"}]
            if calendar == "roman-pre-1955":
                permitted.append({"sunday-nativity-vigil", "weekday-nativity-vigil"})
            if not isinstance(usages, dict) or set(usages) not in permitted:
                raise ValueError(f"appointment fact {identifier!r} usage_values needs an exact supported usage pair")
            if any(not isinstance(answer, str) or answer not in values for answer in usages.values()):
                raise ValueError(f"appointment fact {identifier!r} usage_values requires declared enum strings")
        if not isinstance(fact["basis"], str) or not fact["basis"].strip():
            raise ValueError(f"appointment fact {identifier!r} requires a nonempty basis")
    return value


class _AppointmentProper(dict):
    """Resolver-only metadata; dict serialization cannot leak the trace."""
    def __init__(self, proper: dict, identity: dict | None, source_proper: dict | None = None, replacement: dict | None = None, applicability: dict | None = None, source_path_relation: str | None = None):
        super().__init__(proper)
        self.appointment_identity = identity
        self.source_proper = source_proper if source_proper is not None else getattr(proper, "source_proper", proper)
        self.appointment_replacement = replacement if replacement is not None else getattr(proper, "appointment_replacement", None)
        self.appointment_applicability = applicability if applicability is not None else getattr(proper, "appointment_applicability", None)
        self.source_path_relation = source_path_relation if source_path_relation is not None else getattr(proper, SOURCE_PATH_RELATION, None)


def validate_appointment_replacement(value: object) -> dict:
    if not isinstance(value, dict) or set(value) != {"source_group", "anchor", "basis"}:
        raise ValueError("appointment_replacement requires exact source_group, anchor and basis")
    group = value["source_group"]
    if not isinstance(group, dict) or set(group) != {"mass", "form_id", "id"} or any(not isinstance(item, str) or not ORDINARY_DISPOSITION_ID.fullmatch(item) for item in group.values()):
        raise ValueError("appointment_replacement source_group must name an exact source owner/form/group")
    validate_appointment_coordinate(value["anchor"])
    if group["mass"] != value["anchor"]["mass"] or group["form_id"] != value["anchor"]["form_id"]:
        raise ValueError("appointment_replacement anchor belongs to another source owner/form")
    if not isinstance(value["basis"], str) or not value["basis"].strip():
        raise ValueError("appointment_replacement basis must be nonempty")
    return value


def _new_appointment(proper: dict) -> bool:
    disposition = proper.get(ORDINARY_DISPOSITION)
    return isinstance(disposition, dict) and (
        disposition.get("kind") == "conditional" or "anchor" in disposition or "when" in disposition
    )


def _appointment_rows(mass: dict, form: str, propers: list[dict], required: list[dict] = ()) -> list[dict]:
    form_id = "main"
    if form:
        held = [one for one in mass.get("forms") or [] if one.get("name") == form]
        form_id = held[0].get("id") if len(held) == 1 else None
    seen: dict[str, int] = {}
    result = []
    relation_members = {}
    if PROPER_SOURCE_PATHS in mass:
        for relation in validate_proper_source_paths(mass[PROPER_SOURCE_PATHS]):
            for path in relation["paths"]:
                for member in path["members"]:
                    token = _appointment_token(member["appointment"])
                    if token in relation_members and relation_members[token] != relation["id"]:
                        raise ValueError("source path relation extents must be disjoint")
                    relation_members[token] = relation["id"]
    for proper in propers:
        if "appointment_identity" in proper or "appointment_replacement" in proper or APPOINTMENT_APPLICABILITY in proper or SOURCE_PATH_RELATION in proper:
            raise ValueError("appointment identity/replacement/applicability metadata is derived, never source-authored")
        name = str(proper.get("name") or "")
        seen[name] = seen.get(name, 0) + 1
        if isinstance(proper, _AppointmentProper):
            result.append(proper)
            continue
        coordinate = {"mass": mass["key"], "form_id": form_id, "proper": name, "occurrence": seen[name]}
        relation_id = relation_members.get(_appointment_token(coordinate))
        if _new_appointment(proper) or coordinate in required or relation_id is not None:
            validate_appointment_coordinate(coordinate)
            result.append(_AppointmentProper(proper, coordinate, source_path_relation=relation_id))
        else:
            result.append(proper)
    return result


def validate_appointment_overrides(value: object) -> list[dict]:
    if not isinstance(value, list) or not value:
        raise ValueError("appointment_overrides must be a nonempty array")
    seen = set()
    for replacement in value:
        if not isinstance(replacement, dict) or set(replacement) != {"mass", "form_id", "group", "state", "by", "basis"}:
            raise ValueError("appointment override requires exact source group owner, state, by and basis")
        for field in ("mass", "form_id", "group"):
            if not isinstance(replacement[field], str) or not ORDINARY_DISPOSITION_ID.fullmatch(replacement[field]):
                raise ValueError(f"appointment override {field} must be an exact id")
        selector = (replacement["mass"], replacement["form_id"], replacement["group"])
        if selector in seen:
            raise ValueError("appointment_overrides repeats a source group")
        seen.add(selector)
        if replacement["state"] != "replaced":
            raise ValueError("appointment override state must be replaced")
        if not isinstance(replacement["basis"], str) or not replacement["basis"].strip():
            raise ValueError("appointment override basis must be nonempty")
        if not isinstance(replacement["by"], list) or not replacement["by"]:
            raise ValueError("appointment override by must contain exact local coordinates")
        coordinates = [validate_appointment_coordinate(item) for item in replacement["by"]]
        if len({tuple(item[field] for field in ("mass", "form_id", "proper", "occurrence")) for item in coordinates}) != len(coordinates):
            raise ValueError("appointment override by repeats a coordinate")
    return value


def _appointment_contract_problems(
    document: dict,
    key: str,
    entries: list[tuple[str, dict, dict | None]],
    *,
    masses: dict[str, dict] | None = None,
) -> list[str]:
    problems = []
    facts = document.get(PROPER_APPOINTMENT_FACTS)
    if facts is not None:
        try:
            validate_proper_appointment_facts(
                facts, str(document.get("calendar") or ""), document=document, masses=masses
            )
        except ValueError as error:
            return [f"mass {key}: {error}"]
    for _, proper, _ in entries:
        applicability = getattr(proper, APPOINTMENT_APPLICABILITY, None)
        if applicability is not None:
            try:
                validate_appointment_applicability(applicability, str(document.get("calendar") or ""))
            except ValueError as error:
                problems.append(f"mass {key}: {error}")
        disposition = proper.get(ORDINARY_DISPOSITION)
        if not isinstance(disposition, dict) or "when" not in disposition:
            continue
        try:
            when = validate_appointment_when(disposition["when"])
            fact = (facts or {}).get(when["fact"])
            if not isinstance(fact, dict) or not set(when["in"]) <= set(fact["values"]):
                raise ValueError("appointment when references an unknown fact or enum value")
        except ValueError as error:
            problems.append(f"mass {key}: {error}")
    return problems

# --------------------------------------------------------------- recensions
#
# A recension is one state of a rite held as its DEPARTURES from another state,
# never as a second copy of it. guidance/recensions.md Rule 2 owns the rule; this
# is the mechanism, and it lives here because `resolve_propers` lives here and
# there must be exactly one way to resolve a day.
#
# Two relations are declared, and they are deliberately not the same field,
# because collapsing them is how a record ends up asserting that the older book
# descends from the newer one:
#
#   `text_from`     MECHANICAL. The calendar that supplies every entry this file
#                   does not state. It is a statement about where text has been
#                   transcribed in THIS REPOSITORY, not about which book came
#                   first. Today it points from the pre-1955 recension at
#                   `roman-1962`, because the 1962 typical edition is the only
#                   printing anyone here has read a proper from.
#
#   `stands_before` HISTORICAL. A non-empty list of ids in the acts inventory,
#                   naming the acts explicitly used to bound this recension.
#                   Nothing mechanical reads it. It is the claim
#                   about descent, and it is kept in the vocabulary of acts
#                   because guidance/the-shape.md section 7 fixes the station as
#                   the act and not the book.
#
# So a file may say "I stand before Maxima Redemptionis" and "my untouched
# entries were read from a 1962 printing" at once, and both are true. That is
# guidance/recensions.md Rule 2a -- attestation is separated from residence --
# and it is what lets a recension be declared before anything is transcribed.
RECENSION = "recension"
RECENSION_BASE = "text_from"
RECENSION_ACT = "stands_before"
RECENSION_ACT_INVENTORY = "latin-missal-acts-v1.toml"
RECENSION_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")

# A recension's short departure file is not evidence that the unstated book was
# checked and found equal to its base.  `recension_coverage` makes that boundary
# executable: every domain is accounted for, inherited material says how far it
# was collated, and each evidence or blocker row uses a closed vocabulary.  The
# prose in guidance/recensions.md Rule 4 remains the explanation; this is the
# part a gate can refuse when it drifts.
RECENSION_COVERAGE = "recension_coverage"
RECENSION_COVERAGE_SCHEMA = "triptych-recension-coverage/v1"
RECENSION_COVERAGE_FIELDS = frozenset(
    {"schema", "as_of", "status", "domains", "inheritance", "evidence", "blockers"}
)
RECENSION_COVERAGE_STATUSES = frozenset({"structural-only", "partial", "complete"})
RECENSION_COVERAGE_DOMAINS = (
    "calendar",
    "precedence",
    "propers",
    "commons",
    "ordinary",
    "ceremonies",
)
RECENSION_DOMAIN_FIELDS = frozenset({"state", "basis"})
RECENSION_DOMAIN_STATES = frozenset(
    {
        "unexamined",
        "none",
        "structural-only",
        "partial",
        "complete",
        "inherited-uncollated",
        "blocked-by-model",
        "out-of-scope",
    }
)
RECENSION_INHERITANCE_FIELDS = frozenset({"source_calendar", "status", "basis"})
RECENSION_INHERITANCE_STATUSES = frozenset({"uncollated", "partial", "complete"})
RECENSION_EVIDENCE_FIELDS = frozenset(
    {"id", "domains", "grade", "record", "basis", "witnesses"}
)
RECENSION_EVIDENCE_GRADES = frozenset(
    {"located-only", "ocr-structure-read", "text-layer-collated", "source-read",
     "page-image-collated"}
)
RECENSION_BLOCKER_FIELDS = frozenset({"id", "kind", "status", "record", "requirement"})
RECENSION_BLOCKER_KINDS = frozenset(
    {
        "missing-witness",
        "unregistered-artifact",
        "page-image-collation",
        "rights-restriction",
        "schema-gap",
        "unmodeled-recension",
        "provenance-gap",
        "data-transcription",
        "scope-exclusion",
    }
)
RECENSION_BLOCKER_STATUSES = frozenset({"open", "blocked"})

# guidance/recensions.md section 3 fixes this vocabulary. It is closed here so a
# misspelt kind fails instead of being read as a departure nobody classified.
DEPARTURE = "departure"
DEPARTURE_KINDS = (
    "absent",  # the base has this mass; this recension does not
    "added",  # this recension has one the base does not
    "replaced",  # both have it and the text differs
    "renamed",  # the same formulary under another name or key
    "moved",  # the same liturgy on another day, or at another hour
    "reslotted",  # the same words in a different slot
    "unrecorded",  # known to differ, correspondence not established
)
# Which kinds require the base to hold the key, and which require it not to.
# `added` is the only one that names something the base has never had; every
# other kind is a statement ABOUT a base entry, so a key the base does not hold
# is a reference that resolves to nothing -- the defect of guidance/the-shape.md
# section 1, in the one file written to prevent it.
DEPARTURE_NEEDS_BASE = tuple(k for k in DEPARTURE_KINDS if k != "added")
# A departure that resolves to the base entry unchanged, with only the scalar
# fields the recension restates overlaid. `renamed` and `moved` say the liturgy
# is the same one; restating its propers beside it would be the second copy
# Rule 2 exists to refuse.
DEPARTURE_OVERLAYS = ("renamed", "moved")
# Scalar fields a `renamed` or `moved` departure may overlay onto the base entry.
# Anything outside this list would be a silent edit of the base's text.
OVERLAY_FIELDS = ("name", "title", "date", "rank", "day", "hour", "key")
# Every departure must say what established it. A departure with no basis is a
# difference someone asserted, which is precisely what this vocabulary exists to
# keep apart from a difference someone read.
DEPARTURE_BASIS = "basis"
# The act-history station or attribution record for one departure claim. It is
# optional: leaving it unset says that no honest station has been established.
# An `unrecorded` difference may name the later station that inventories it;
# consumers must not restate every such station as a causal instrument.
DEPARTURE_ACT = "act"
# One liturgy can depart in several ways at once, and the Triduum is where that
# is the rule rather than the exception: the pre-1955 Holy Saturday service is
# the same liturgy MOVED to another hour, RENAMED, and REPLACED in most of its
# lessons. Forcing one kind per row would make the file choose which of those to
# record and drop the rest, so the primary `departure` is the one the machinery
# acts on and `also` carries the others, each with its own basis. Every kind in
# `also` is checked against the same closed vocabulary, so the secondary claims
# are held to the primary one's standard rather than living in prose.
DEPARTURE_ALSO = "also"

# A YAML top-level key sits at column zero, which is what makes this cheap scan
# equivalent to a parse for the one field it wants.
SCHEMA_LINE = re.compile(r"^schema:[ \t]*(?:['\"])?([^'\"\s#]+)", re.MULTILINE)
_HEADER_LINES: dict[str, re.Pattern[str]] = {}


def _header_line(field: str) -> re.Pattern[str]:
    if field not in _HEADER_LINES:
        _HEADER_LINES[field] = re.compile(
            rf"^{re.escape(field)}:[ \t]*(.+?)[ \t]*$", re.MULTILINE
        )
    return _HEADER_LINES[field]


def declared_schema(path: Path) -> str | None:
    """The `schema` a calendar source declares, or None if it declares none."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None
    found = SCHEMA_LINE.search(text)
    return found.group(1) if found else None


def header(path: Path, field: str) -> str | None:
    """A one-line top-level scalar a calendar source declares, or None."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None
    found = _header_line(field).search(text)
    return found.group(1).strip("'\"") if found else None


def designated_identity(root: Path, calendar: str) -> dict | None:
    """The registry's names for a calendar's book, or None without a registry."""
    import _missal_designators

    return _missal_designators.calendar_identity(_repository_for_calendar_root(root), calendar)


def index_header(root: Path, calendar: str, field: str) -> str | None:
    """A header field read from the calendar's mass index and nowhere else.

    The book's names are the exception: the designator registry owns them.
    """
    if field in INDEX_OWNED:
        identity = designated_identity(root, calendar)
        if identity is not None:
            return identity[field]
    return header(root / calendar / MASS_INDEX, field)


def missal_name(calendar: str, root: Path | None = None) -> str:
    """The book label for prose and controls. Keys remain available in structured output."""
    if root is None:
        root = Path(__file__).resolve().parents[1] / "src" / "sources" / "calendars"
    return index_header(root, calendar, "edition") or "Missal edition"


def partition(root: Path, calendar: str | None = None) -> tuple[list[Path], list[dict], list[str]]:
    """Split a calendar root into mass indexes, companions, and complaints.

    Returns `(indexes, companions, problems)`. `companions` records each file
    another tool owns, so a caller can say what it did not check rather than
    leaving the reader to infer it from a count.
    """
    if not root.is_dir():
        raise ValueError(f"missing calendar root: {root}")

    indexes: list[Path] = []
    companions: list[dict] = []
    problems: list[str] = []

    for path in sorted(root.rglob("*.yaml")):
        if calendar is not None and path.parent.name != calendar:
            continue
        schema = declared_schema(path)
        if schema == MASS_INDEX_SCHEMA:
            indexes.append(path)
        elif schema in COMPANION_SCHEMAS:
            companions.append(
                {
                    "path": path.as_posix(),
                    "schema": schema,
                    "owner": COMPANION_SCHEMAS[schema],
                }
            )
        else:
            problems.append(
                f"{path}: declares schema {schema!r}, which is neither the mass index "
                f"{MASS_INDEX_SCHEMA!r} nor a companion kind "
                f"({', '.join(sorted(COMPANION_SCHEMAS))}). A calendar source must "
                "declare a schema this repository recognises, so that a mistyped one "
                "fails instead of going unchecked."
            )

    return indexes, companions, problems


def restated_identity(root: Path, calendar: str | None = None) -> list[str]:
    """Every companion source that writes out an identity the index owns.

    `edition` sat hand-typed in both files of both calendar directories — four
    copies of two strings, with nothing in the repository comparing them. They
    happened to agree; nothing made them agree. This same repository has held
    one census in three copies that all disagreed, and a README restating four
    totals its own table gave differently, so agreement between hand-typed
    copies is a fact about a moment and not a property of the data.

    So a companion carrying one of these fields fails here whether or not its
    value matches. The disagreement is the symptom; the second copy is the
    defect, and it is the only thing a check can catch before the drift.
    """
    problems: list[str] = []
    indexes, companions, _ = partition(root, calendar)
    for index in indexes:
        if designated_identity(root, index.parent.name) is None:
            continue
        for field in INDEX_OWNED:
            found = header(index, field)
            if found is not None:
                problems.append(
                    f"{index}: restates {field} {found!r}; the missal designator "
                    "registry owns the book's name and every consumer reads it "
                    "from there. Delete the line."
                )
    for companion in companions:
        path = Path(companion["path"])
        index = root / path.parent.name / MASS_INDEX
        for field in INDEX_OWNED:
            found = header(path, field)
            if found is None:
                continue
            owned = index_header(root, path.parent.name, field)
            if found == owned:
                problems.append(
                    f"{path}: restates {field} {found!r}, which {index} owns and "
                    f"{companion['owner']} reads from there. Delete the line: a copy "
                    "that agrees today is a disagreement that has not happened yet."
                )
            else:
                problems.append(
                    f"{path}: declares {field} {found!r} while {index} declares "
                    f"{owned!r}. Two files claim a different book for the same "
                    f"calendar; the mass index is the owner, and {companion['owner']} "
                    "reads it from there. Delete the line."
                )
    return problems


_YAML_CACHE = Path(__file__).resolve().parents[1] / "build" / "yaml-cache"
_YAML_CACHE_VERSION = "1"
_YAML_CACHE_FLOOR = 256 * 1024
# Unlike the tree-fingerprinted caches, this one is keyed PER FILE, so every
# eligible file is "current" at once and they do not take turns. There are 38
# over the floor in this checkout; a retention below that number evicts a file
# another tool is about to ask for and the cache thrashes instead of hitting.
# Generous on purpose: an entry is a parsed copy of a file that already exists.
_YAML_CACHE_KEEP = 128
_VERIFIED_PARSE_CACHE = ContextVar("calendar_verified_parse_cache", default=None)
_VERIFIED_PARSE_DISK_DIR = ContextVar("calendar_verified_parse_disk_dir", default=None)


@contextmanager
def verified_parse_cache(cache, *, disk_dir: Path | None = None):
    """Reuse parsing of exact bytes within an indexed reader's lifetime.

    The caller owns verification of every canonical read. No timestamp or old
    parsed value may avoid that read, and callers receive independent objects.
    When `disk_dir` is supplied, parsed JSON payloads for large verified inputs
    may also be persisted under that disposable cache directory strictly keyed
    by the verified SHA-256 digest of the canonical bytes.
    """
    token = _VERIFIED_PARSE_CACHE.set(cache)
    disk_token = _VERIFIED_PARSE_DISK_DIR.set(Path(disk_dir) if disk_dir is not None else None)
    try:
        yield
    finally:
        _VERIFIED_PARSE_DISK_DIR.reset(disk_token)
        _VERIFIED_PARSE_CACHE.reset(token)


def _cache_entry(path: Path, kind: str = "yaml") -> Path | None:
    """Where this file's parsed form is kept, or None where it is not cached."""
    if os.environ.get("TRIPTYCH_YAML_CACHE") == "0":
        return None
    try:
        stat = path.stat()
    except OSError:
        return None
    if stat.st_size < _YAML_CACHE_FLOOR:
        return None
    key = "\0".join(
        (_YAML_CACHE_VERSION, kind, str(path.resolve()),
         str(stat.st_mtime_ns), str(stat.st_size))
    )
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
    return _YAML_CACHE / digest[:2] / f"{digest}.json"


def _yaml_error() -> type[BaseException]:
    """PyYAML's error base, resolved only when something has already failed."""
    import yaml  # noqa: PLC0415

    return yaml.YAMLError


def read_yaml(path: Path):
    """Read a YAML file with the fastest SAFE loader this machine has.

    `yaml.safe_load` is the pure-Python scanner, and it was the whole cost of
    answering a single date: 2.1 of the 2.5 seconds `calendar-days day` took
    were spent scanning a megabyte of `propers.yaml` character by character,
    and `mass-propers show --bible` spent as much again on a 1.3 MB bible
    index. libyaml parses the same bytes about eight times faster.

    It is the same derivation over the same input and not a shortcut past one.
    That claim was checked rather than assumed: both loaders were run over
    every `propers.yaml` in this repository and the documents compared equal.
    `CSafeLoader` is the C SAFE loader — it constructs no arbitrary Python
    objects, exactly as `safe_load` does not — and where libyaml is not
    installed this falls back to the pure-Python one and only the speed
    changes.

    Above libyaml sits a parse cache, because the cost was never one parse.
    `tests/tools/*.test` makes 421 tool invocations, each a cold interpreter,
    and the tools compose each other as commands on purpose --- `mass-today`'s
    `invoke` says why --- so a single `mass-today show` is four processes
    re-scanning the same unchanged megabytes. A saving that does not outlive a
    process is no saving here, so the cache is a file: the parsed document as
    JSON under ignored `build/`, which `guidance/repository.md` already names
    as where caches live. Loading it costs 0.010s against libyaml's 0.49s and
    the pure-Python scanner's 2.09s for the 2.2 MB postconciliar propers.

    It caches the derivation rather than adding a second one, and that is
    checked per file every time an entry is written, not assumed once. A
    document reaches the cache only if `json.loads(json.dumps(document))`
    compares equal to it, so a file JSON cannot carry exactly is never cached
    and is parsed as it always was --- two of this repository's 31 YAML files
    today. The gate is that equality rather than a bare `try` because JSON
    coerces silently: a mapping keyed by integers survives `json.dumps` and
    returns keyed by strings, which is the reference that resolves
    successfully and wrongly, and `guidance/the-shape.md` names that as the
    one defect this repository exists to refuse.

    The key is the file's path, mtime and size, so an edited calendar misses
    rather than needing an invalidation anybody has to remember. Files below
    `_YAML_CACHE_FLOOR` are parsed directly: they are already faster than the
    round trip, and the suite writes thousands of small sandbox fixtures whose
    entries would never be read twice. `TRIPTYCH_YAML_CACHE=0` disables it.
    """
    import yaml

    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    return _cached_parse(
        path, "yaml", lambda text: yaml.load(text, Loader=loader)
    )


def read_toml(path: Path):
    """Read a TOML file, with the same parse cache `read_yaml` uses.

    `tomllib` is the pure-Python parser and there is no C one in the standard
    library, so the repository's ledgers cost what they weigh: 0.196s for the
    5.5 MB staleness inventory, 0.153s for the 4.2 MB Latin provenance. Every
    tool that answers one question about one proper paid both, in a fresh
    process, because the ledger is where the answer lives. Through the cache
    they load in 0.006s and 0.005s.

    The same round-trip gate applies and matters more here than for YAML: TOML
    has native dates and times, and JSON has not. A ledger carrying one is
    simply never cached and is parsed as it always was, rather than coming back
    with a string where a date went in.
    """
    import tomllib

    return _cached_parse(path, "toml", tomllib.loads)


def parse_toml(body: bytes):
    """Parse TOML bytes a caller has itself read, and checked where it must.

    Inside an indexed reader this shares one parse of the exact bytes with
    `read_toml`: a calendar's large ledgers are read by several owners for
    each selected Mass. Elsewhere, and below `_YAML_CACHE_FLOOR`, it is
    `tomllib.loads` of the UTF-8 text: hundreds of small source records would
    only evict the ledgers from the bounded cache.
    """
    verified = _VERIFIED_PARSE_CACHE.get()
    if verified is None or len(body) < _YAML_CACHE_FLOOR:
        return tomllib.loads(body.decode("utf-8"))
    return _verified_parse(verified, body, "toml", tomllib.loads)


def _verified_parse(verified, body: bytes, kind: str, parse):
    digest = hashlib.sha256(body).digest()
    key = (kind, digest)
    held = verified.get(key)
    if held is None:
        disk_dir = _VERIFIED_PARSE_DISK_DIR.get()
        entry = None
        if disk_dir is not None and len(body) >= _YAML_CACHE_FLOOR:
            hex_digest = digest.hex()
            entry = disk_dir / hex_digest[:2] / f"{_YAML_CACHE_VERSION}-{kind}-{hex_digest}.json"
            try:
                encoded = entry.read_text(encoding="utf-8")
                parsed = json.loads(encoded)
                if len(verified) >= _YAML_CACHE_KEEP:
                    verified.pop(next(iter(verified)))
                verified[key] = ("json", encoded)
                return parsed
            except (OSError, ValueError):
                pass
        parsed = parse(body.decode("utf-8"))
        try:
            encoded = json.dumps(parsed)
            roundtrip = json.loads(encoded)
            if roundtrip == parsed:
                held = ("json", encoded)
                if entry is not None:
                    try:
                        entry.parent.mkdir(parents=True, exist_ok=True)
                        aside = entry.with_suffix(f".{os.getpid()}.tmp")
                        aside.write_text(encoded, encoding="utf-8")
                        os.replace(aside, entry)
                        prune_cache(disk_dir, keep=_YAML_CACHE_KEEP, pattern="**/*.json")
                    except OSError:
                        pass
                if len(verified) >= _YAML_CACHE_KEEP:
                    verified.pop(next(iter(verified)))
                verified[key] = held
                return roundtrip
        except (TypeError, ValueError, RecursionError):
            pass
        try:
            held = ("pickle", pickle.dumps(parsed, protocol=pickle.HIGHEST_PROTOCOL))
        except (pickle.PicklingError, TypeError, AttributeError):
            held = ("obj", parsed)
        if len(verified) >= _YAML_CACHE_KEEP:
            verified.pop(next(iter(verified)))
        verified[key] = held
    mode, payload = held
    if mode == "json":
        return json.loads(payload)
    if mode == "pickle":
        return pickle.loads(payload)
    return copy.deepcopy(payload)


_PROCESS_PARSE_CACHE: dict[tuple[str, bytes], tuple[str, object]] = {}
_PROCESS_PARSE_KEEP = 16


def _cached_parse(path: Path, kind: str, parse):
    """Parse *path* with *parse*, through the JSON cache described above."""
    verified = _VERIFIED_PARSE_CACHE.get()
    if verified is not None:
        return _verified_parse(verified, path.read_bytes(), kind, parse)
    entry = _cache_entry(path, kind)
    if entry is not None:
        try:
            return json.loads(entry.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pass

    body = path.read_bytes()
    if entry is None and len(body) >= _YAML_CACHE_FLOOR:
        # Even with disk caching disabled (cold builds), verify live bytes by
        # SHA-256 and reuse the parsed structure within this process so multi-MB
        # ledgers are not re-parsed repeatedly from identical bytes.
        digest = hashlib.sha256(body).digest()
        key = (kind, digest)
        held = _PROCESS_PARSE_CACHE.get(key)
        if held is None:
            parsed = parse(body.decode("utf-8"))
            try:
                encoded = json.dumps(parsed)
                roundtrip = json.loads(encoded)
                if roundtrip == parsed:
                    if len(_PROCESS_PARSE_CACHE) >= _PROCESS_PARSE_KEEP:
                        _PROCESS_PARSE_CACHE.pop(next(iter(_PROCESS_PARSE_CACHE)))
                    _PROCESS_PARSE_CACHE[key] = ("json", encoded)
                    return roundtrip
            except (TypeError, ValueError, RecursionError):
                pass
            try:
                packed = pickle.dumps(parsed, protocol=pickle.HIGHEST_PROTOCOL)
                if len(_PROCESS_PARSE_CACHE) >= _PROCESS_PARSE_KEEP:
                    _PROCESS_PARSE_CACHE.pop(next(iter(_PROCESS_PARSE_CACHE)))
                _PROCESS_PARSE_CACHE[key] = ("pickle", packed)
                return pickle.loads(packed)
            except (pickle.PicklingError, TypeError, AttributeError):
                return parsed
        mode, payload = held
        if mode == "json":
            return json.loads(payload)
        return pickle.loads(payload)

    document = parse(body.decode("utf-8"))

    if entry is not None:
        try:
            encoded = json.dumps(document)
            if json.loads(encoded) == document:
                entry.parent.mkdir(parents=True, exist_ok=True)
                # Written aside and renamed, because these run in parallel and
                # a half-written entry read by a sibling is a wrong answer.
                aside = entry.with_suffix(f".{os.getpid()}.tmp")
                aside.write_text(encoded, encoding="utf-8")
                os.replace(aside, entry)
                prune_cache(_YAML_CACHE, keep=_YAML_CACHE_KEEP, pattern='**/*.json')
        except (OSError, TypeError, ValueError, RecursionError):
            pass

    return document


def _read(path: Path) -> dict:
    if not path.is_file():
        raise ValueError(f"no calendar index at {path}")
    document = read_yaml(path)
    if not isinstance(document, dict):
        raise ValueError(f"{path}: top level must be a mapping")
    return document


DEFAULT_CIVIL_YEARS = (2020, 2120)


def civil_years(root: Path, calendar: str) -> tuple[int, int]:
    """The first and last civil year the reader offers for a calendar.

    The calendar's own rubrics.yaml states them, with the reason. `calendar-days`
    writes these years and `calendar-rubrics` publishes them, so both read them
    here. A tree without that file or field keeps the default range.
    """
    path = root / calendar / "rubrics.yaml"
    stated = (_read(path) if path.is_file() else {}).get("civil_years")
    if stated is None:
        return DEFAULT_CIVIL_YEARS
    if not isinstance(stated, dict) or set(stated) != {"first", "last", "why"}:
        raise ValueError(f"{path}: civil_years must state exactly first, last and why")
    first, last = stated["first"], stated["last"]
    if (type(first) is not int or type(last) is not int or not 1583 <= first <= last <= 9998
            or not isinstance(stated["why"], str) or not stated["why"].strip()):
        raise ValueError(f"{path}: civil_years is not a range of civil years with its reason")
    return first, last


def base_of(root: Path, calendar: str) -> str | None:
    """The calendar a recension takes its unstated entries from, or None.

    Read with the cheap header scan rather than a parse, because callers ask
    this of every directory before deciding whether to load anything.
    """
    found = header(root / calendar / MASS_INDEX, RECENSION_BASE)
    return found or None


def departures_of(document: dict) -> list[tuple[str, dict, dict]]:
    """Every departure the document states, as (section, section body, mass)."""
    out: list[tuple[str, dict, dict]] = []
    for section, body in sorted((document.get("sections") or {}).items()):
        if not isinstance(body, dict):
            continue
        for mass in body.get("masses") or []:
            if isinstance(mass, dict):
                out.append((section, body, mass))
    return out


def load_document(
    root: Path,
    calendar: str,
    effective: bool = True,
    _chain: tuple[str, ...] = (),
) -> dict:
    """A calendar's document: for a recension, the base with its departures applied.

    This is the single derivation, and every tool that serves a day reads it
    from here. A calendar that declares no `text_from` is returned exactly as it
    sits on disk, so the two existing calendars are untouched by this path.

    `effective=False` returns the file as written, which is what the census
    counts: the size of a recension is the size of its DIFF, and a census that
    counted the merged document would report the base's mass count under the
    recension's name and call the projection large. guidance/versification.md
    section 8.0 settles the same point for editions -- the default rule writes no
    row, so the projection measures distance rather than volume.
    """
    if calendar in _chain:
        cycle = " -> ".join((*_chain, calendar))
        raise ValueError(f"calendar recension inheritance cycle: {cycle}")
    document = _with_designation(root, calendar, _read(root / calendar / MASS_INDEX))
    base_name = document.get(RECENSION_BASE)
    if not effective:
        return document
    if isinstance(base_name, str) and base_name:
        base = load_document(root, base_name, effective=True, _chain=(*_chain, calendar))
        document = _withhold_inherited_frames(_apply_departures(document, base, base_name))
    unsaid_alleluia_rules(document)
    return document


def _with_designation(root: Path, calendar: str, document: dict) -> dict:
    """The document carrying the registry's names for its book, never a copy of its own."""
    identity = designated_identity(root, calendar)
    if identity is None:
        return document
    return {**document, **{field: identity[field] for field in INDEX_OWNED}}


# A book may end an antiphon in an Alleluia and direct that it be left unsaid on
# some days. The antiphon is held as printed; this table holds the direction, and
# the published text gets the `unsaid` span the Order of Mass uses for its own
# closing words. A recension states its own table and never inherits its base's.
UNSAID_ALLELUIAS = "unsaid_closing_alleluias"
UNSAID_RUBRIC = "unsaid_rubric"
_CLOSING_ALLELUIA = re.compile(r"(?is)^(?P<words>.*\w)(?P<stop>[,.])(?P<alleluia>\s+all?el[uú][ijy]a\.\s*)$")
# "(T. P. Alleluia, alleluia.)": what an antiphon adds in Eastertide, as Latin and
# English books bracket it.
ALLELUIAS = r"all?el[uú][ijy]a(?:,?\s+all?el[uú][ijy]a)*"
BRACKETED_ALLELUIA = re.compile(
    r"(?i)(?P<stop>[^\w\s]?)(?P<gap>\s*)\((?:T\.\s*P\.|P\.\s*T\.|In Paschal time,|Easter Time:)"
    rf"\s*(?P<words>{ALLELUIAS})\.?\)(?P<after>[.!?]?)")


def closing_alleluia_span(text: str) -> dict:
    """The one Alleluia that closes `text`, and the stop its removal needs, or a refusal."""
    found = _CLOSING_ALLELUIA.match(text)
    if not found or re.search(r"(?i)all?el[uú][ijy]a$", found["words"]):
        raise ValueError(f"the text does not close in one plain Alleluia: …{text[-60:]!r}")
    if found["stop"] == ".":
        return {"text": found["alleluia"]}
    return {"text": found["stop"] + found["alleluia"], "close": "."}


def bracketed_alleluia_span(found: re.Match) -> dict:
    """One bracketed Alleluia: `as` it is sung, and the stop that `close`s the words without it."""
    stop, words = found["stop"], " ".join(found["words"].split())
    if stop and stop in ".!?":
        return {"text": found.group(), "close": stop,
                "as": stop + (found["gap"] or " ") + words[0].upper() + words[1:] + "."}
    end = found["after"] or "."
    keep = "" if stop in ("", ",", ";", ":") else stop
    return {"text": found.group(), "close": keep + end, "as": f"{keep}, {words[0].lower()}{words[1:]}{end}"}


def closing_brackets(text: str) -> re.Match | None:
    """The bracketed Alleluia that ends a text, if one does."""
    return next((one for one in BRACKETED_ALLELUIA.finditer(text) if not text[one.end():].strip()), None)


def unsaid_alleluia_rules(document: dict) -> dict[tuple[str, str, str, int], dict]:
    """The book's directions to leave out a closing Alleluia, by the place that prints them."""
    field = UNSAID_ALLELUIAS
    if field not in document:
        return {}
    table = document[field]
    if not isinstance(table, dict) or set(table) != {"unsaid", "locus", "directions"}:
        raise ValueError(f"{field} requires exactly unsaid, locus and directions")
    days, locus = table["unsaid"], table["locus"]
    if not isinstance(locus, str) or not locus.strip() or not isinstance(table["directions"], list):
        raise ValueError(f"{field} requires a locus and a list of directions")
    for held_days in (days, *(one["said"] for one in table["directions"] if isinstance(one, dict) and "said" in one)):
        if (not isinstance(held_days, dict) or set(held_days) != {"anchor", "from", "to"}
                or held_days["anchor"] != "easter" or type(held_days["from"]) is not int
                or type(held_days["to"]) is not int or held_days["from"] > held_days["to"]):
            raise ValueError(f"{field}: said and unsaid require days counted from easter")
    masses, rules = mass_index(document), {}
    for entry in table["directions"]:
        if (not isinstance(entry, dict) or set(entry) - {"said"} != {"la", "en", "es", "places"}
                or any(not isinstance(entry[lang], str) or not entry[lang].strip() for lang in ("la", "en", "es"))
                or not isinstance(entry["places"], list) or not entry["places"]):
            raise ValueError(f"{field}: a direction requires la, en, es and places")
        for place in entry["places"]:
            fields = {"mass", "form_id", "proper", "occurrence", "page"}
            if (not isinstance(place, dict) or set(place) - {"printed"} != fields
                    or type(place["page"]) is not int or place["page"] < 1
                    or "printed" in place and (not isinstance(place["printed"], str) or not place["printed"].strip())):
                raise ValueError(f"{field}: a place requires mass, form_id, proper, occurrence and page")
            coord = validate_appointment_coordinate({name: place[name] for name in fields - {"page"}})
            token = (coord["mass"], coord["form_id"], coord["proper"], coord["occurrence"])
            rows = _form_rows(masses.get(coord["mass"], {}), coord["form_id"]) or []
            index = _row_index(rows, coord["proper"], coord["occurrence"])
            row, held = rows[index] if index >= 0 else {}, token
            # A Mass may print its own direction over a text it takes from another.
            taken = row.get(TAKES_FROM)
            if taken and coord["occurrence"] == 1 and not taken.get("form"):
                held = (taken["mass"], "main", taken.get("proper") or coord["proper"], 1)
                rows = _form_rows(masses.get(taken["mass"], {}), "main") or []
                index = _row_index(rows, held[2], 1)
                row = rows[index] if index >= 0 else {}
            if token in rules or not row or TAKES_FROM in row:
                raise ValueError(f"{field}: no single held text at {token}")
            try:
                # A recension's own Latin comes later, from its book. Its base may
                # bracket what that book prints plain; `state_unsaid_alleluia` sees both.
                stamp = masses.get(held[0], {}).get(RECENSION) or {}
                if not (stamp.get(RECENSION_BASE) and closing_brackets(str(row.get("text") or ""))):
                    closing_alleluia_span(str(row.get("text") or ""))
            except ValueError as error:
                raise ValueError(f"{field}: {token}: {error}") from error
            # The book may name the days that have the Alleluia, not those without it.
            when = {"said": dict(entry["said"])} if "said" in entry else {"unsaid": dict(days)}
            rules[token] = {"held": held, "when": when, "locus": f"{locus}, PDF {place['page']}",
                            "rubric": {lang: entry[lang] for lang in ("la", "en", "es")}}
    return rules


def state_unsaid_alleluia(
    proper: dict, rules: dict, mass: dict, form_id: str, owner: tuple[str, str, str, int]
) -> dict:
    """Mark the closing Alleluia of a published text, in every language, with its days.

    The Mass that prints the antiphon, this one or the one it is taken from,
    may direct this over words held in a third; `owner` is where they are held.
    Another text the Mass has under the same name, as for Eastertide, is left alone.
    """
    name = str(proper.get("name") or "")
    printing, reference = (mass["key"], form_id, name, 1), reference_of(mass)
    if reference and not any(row.get("name") == name for row in _form_rows(mass, form_id) or []):
        printing = (reference.get("mass"), reference.get("form") or "main", name, 1)
    rule = rules.get(printing)
    if not rule or rule["held"] != tuple(owner):
        rule = rules.get(tuple(owner))
    if not rule:
        return proper

    def marked(side: dict) -> dict:
        if not side.get("text"):
            return side
        if "text_structure" in side:
            raise ValueError("a text with recorded stanzas or actions cannot lose its closing Alleluia")
        # A translation may bracket the Alleluia its Latin says all year but these days.
        found = closing_brackets(side["text"]) if side is not proper else None
        span = bracketed_alleluia_span(found) if found else closing_alleluia_span(side["text"])
        spoken = {"as": span["text"]} if "said" in rule["when"] else {}
        return {**side, "conditional_spans": [{**spoken, **span, **rule["when"], "locus": rule["locus"]}]}

    result = {**marked(proper), UNSAID_RUBRIC: rule["rubric"]}
    if proper.get("translations"):
        result["translations"] = [marked(one) for one in proper["translations"]]
    return result


def gregorian_easter(year: int) -> calendar_date:
    """Easter by the Gregorian computus: the Sunday after the first
    ecclesiastical full moon falling on or after March 21."""
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    lunar = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * lunar) // 451
    month = (h + lunar - 7 * m + 114) // 31
    day = ((h + lunar - 7 * m + 114) % 31) + 1
    return calendar_date(year, month, day)


def without_unsaid_words(proper: dict, date: str | None) -> dict:
    """The proper as said on `date`, or as far as its Mass alone decides where no date is known.

    `scripts/_said_words.py` states what each span means, and
    `withoutUnsaidWords` in ordinary-seating.js is the twin of this function.
    """
    offset = None
    if date:
        said_on = calendar_date.fromisoformat(date)
        offset = (said_on - gregorian_easter(said_on.year)).days

    def said(side: dict) -> dict:
        text = side.get("text")
        for span in side.get("conditional_spans") or []:
            days = span.get("said") or span.get("unsaid")
            if days and offset is None:
                continue
            spoken = not days or (days["from"] <= offset <= days["to"]) == ("said" in span)
            put = span.get("as", span["text"]) if spoken else span.get("close", "")
            if put != span["text"]:
                at = text.rindex(span["text"])
                text = text[:at] + put + text[at + len(span["text"]):]
        return side if text == side.get("text") else {**side, "text": text.rstrip()}

    result, sides = said(proper), proper.get("translations") or []
    told = [said(one) for one in sides]
    if any(new is not old for new, old in zip(told, sides)):
        result = {**result, "translations": told}
    days = (proper.get("heading") or {}).get("said")
    if days and offset is not None and days["from"] <= offset <= days["to"]:
        result = {**result, "heading": {"text": proper["heading"]["text"]}}
    if result.get("text") != proper.get("text") and (proper.get("latin") or {}).get("text_sha256"):
        latin = proper["latin"]
        result["latin"] = {**latin, "source_text_sha256": latin["text_sha256"],
                           "text_sha256": hashlib.sha256(result["text"].encode()).hexdigest()}
    return result


# A recension inherits a formulary's words through `text_from`, not a seat its
# BASE Ordinary declares for them (2026-11-13). A recension whose own Ordinary
# leaves such a Proper unplaced names each exact inherited coordinate whose
# generic frame therefore stays withheld:
#
#     withheld_frames:
#       basis: >- why this recension's Ordinary has no seat for these rows
#       absent_from_book: true
#       forms:
#       - {mass: lent-1-ember-saturday, form_id: shorter, proper: Lesson, occurrence: 1}
#
# Only an inherited form that holds the named occurrence and has no frame of its
# own may be named; a stated departure records its frame on its own row.
# `absent_from_book` says that this recension's book does not print these forms.
# A day then opens the remaining form without asking; an explicit form still
# reaches them.
WITHHELD_FRAMES = "withheld_frames"
ABSENT_FROM_BOOK = "absent_from_book"


def _withhold_inherited_frames(document: dict) -> dict:
    declared = document.get(WITHHELD_FRAMES)
    if declared is None:
        return document
    if (not isinstance(declared, dict) or set(declared) - {ABSENT_FROM_BOOK} != {"basis", "forms"}
            or declared.get(ABSENT_FROM_BOOK, True) is not True):
        raise ValueError(f"{WITHHELD_FRAMES} requires exactly basis and forms, and may say {ABSENT_FROM_BOOK}: true")
    basis = declared["basis"]
    rows = declared["forms"]
    if not isinstance(basis, str) or not basis.strip():
        raise ValueError(f"{WITHHELD_FRAMES}.basis must be a nonempty string")
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{WITHHELD_FRAMES}.forms must be a nonempty list")
    wanted: dict[tuple[str, str], dict] = {}
    for row in rows:
        coordinate = validate_appointment_coordinate(row)
        target = (coordinate["mass"], coordinate["form_id"])
        if target in wanted:
            raise ValueError(f"{WITHHELD_FRAMES} names {target[0]}/{target[1]} twice")
        wanted[target] = coordinate
    frame = {"applicability": "unavailable", "basis": basis}
    seen: set[tuple[str, str]] = set()
    sections = {}
    for name, body in (document.get("sections") or {}).items():
        masses = []
        for mass in (body.get("masses") or []) if isinstance(body, dict) else []:
            named = [target for target in wanted if target[0] == mass.get("key")]
            if not named:
                masses.append(mass)
                continue
            stamp = mass.get(RECENSION)
            if not isinstance(stamp, dict) or stamp.get("stated") is not False:
                raise ValueError(f"{WITHHELD_FRAMES}.{mass.get('key')}: only an inherited mass "
                                 "may be named; a stated departure records its own frame")
            mass = dict(mass)
            forms = mass.get("forms") if isinstance(mass.get("forms"), list) else []
            if forms:
                mass["forms"] = forms = [dict(form) if isinstance(form, dict) else form for form in forms]
            for target in named:
                coordinate = wanted[target]
                holder = mass if target[1] == "main" and not forms else next(
                    (form for form in forms if isinstance(form, dict) and form.get("id") == target[1]), None)
                held = sum(1 for proper in (holder or {}).get("propers") or []
                           if isinstance(proper, dict) and proper.get("name") == coordinate["proper"])
                if holder is None or held < coordinate["occurrence"]:
                    raise ValueError(f"{WITHHELD_FRAMES}.{target[0]}/{target[1]} does not hold "
                                     f"{coordinate['proper']!r} occurrence {coordinate['occurrence']}")
                if "ordinary_frame" in holder or "ordinary_frame" in mass:
                    raise ValueError(f"{WITHHELD_FRAMES}.{target[0]}/{target[1]} already declares a frame")
                if ABSENT_FROM_BOOK in declared:
                    if holder is mass:
                        raise ValueError(f"{WITHHELD_FRAMES}.{target[0]}: only one of several forms may be absent")
                    holder[ABSENT_FROM_BOOK] = True
                holder["ordinary_frame"] = dict(frame)
                seen.add(target)
            masses.append(mass)
        sections[name] = dict(body, masses=masses) if isinstance(body, dict) else body
    unknown = sorted(f"{mass}/{form}" for mass, form in set(wanted) - seen)
    if unknown:
        raise ValueError(f"{WITHHELD_FRAMES} names forms the recension does not inherit: "
                         + ", ".join(unknown))
    return dict(document, sections=sections)


def _also(mass: dict) -> list[dict]:
    found = mass.get(DEPARTURE_ALSO)
    return [row for row in found if isinstance(row, dict)] if isinstance(found, list) else []


def _stamp(
    mass: dict,
    calendar: str,
    kind: str,
    basis: str,
    stated: bool,
    also: list[dict] | tuple = (),
    act: str = "",
) -> dict:
    """Mark a mass with how the recension reached it, so a page can say so.

    guidance/recensions.md Rule 2a: a text attested by only one printing says so.
    An entry carried through from the base with no departure is exactly that
    case, and it is the overwhelming majority, so the stamp goes on every entry
    rather than only on the interesting ones. A renderer that finds no stamp is
    reading a calendar that is nobody's recension.
    """
    out = dict(mass)
    stamp = {
        "calendar": calendar,
        "kind": kind,
        "stated": stated,
        "text_from": "" if stated else calendar,
        "basis": basis,
        "also": [],
    }
    if act:
        stamp[DEPARTURE_ACT] = act
    for row in also:
        secondary = {
            "kind": str(row.get(DEPARTURE) or ""),
            "basis": str(row.get(DEPARTURE_BASIS) or ""),
        }
        secondary_act = str(row.get(DEPARTURE_ACT) or "")
        if secondary_act:
            secondary[DEPARTURE_ACT] = secondary_act
        stamp["also"].append(secondary)
    out[RECENSION] = stamp
    return out


def _residence_of(mass: dict, fallback: str) -> str:
    """The calendar where inherited words reside, through any middle states."""
    held = mass.get(RECENSION)
    if not isinstance(held, dict):
        return fallback
    if held.get("stated"):
        return str(held.get("calendar") or fallback)
    return str(held.get("text_from") or held.get("calendar") or fallback)


def _without_inherited_proper_appointments(mass: dict, source_edition: str, target_edition: str) -> dict:
    """Retain foreign words while marking unsupported appointment applicability."""
    relations = _source_path_relations(mass, source_edition)
    source_path_members = {
        _appointment_token(member["appointment"]): relation
        for relation in relations for path in relation["paths"] for member in path["members"]
    }
    reference = reference_of(mass)
    replacements = (reference or {}).get("appointment_overrides")
    if replacements is not None:
        validate_appointment_overrides(replacements)
    replacement_members = {
        tuple(coordinate[field] for field in ("mass", "form_id", "proper", "occurrence")): override["basis"]
        for override in replacements or [] for coordinate in override["by"]
    }

    def rows_copy(rows: list, label: str, form_id: str) -> list:
        projected = []
        new_groups = set()
        seen = {}
        for proper in rows:
            if not isinstance(proper, dict):
                projected.append(proper)
                continue
            if any(field in proper for field in ("appointment_identity", "appointment_replacement", APPOINTMENT_APPLICABILITY, SOURCE_PATH_RELATION)):
                raise ValueError("appointment identity/replacement/applicability metadata is derived, never source-authored")
            carried = dict(proper)
            marker = getattr(proper, APPOINTMENT_APPLICABILITY, None)
            if marker is not None:
                marker = validate_appointment_applicability(marker)
                marker["target_edition"] = target_edition
            disposition = proper.get(ORDINARY_DISPOSITION)
            basis = None
            if _new_appointment(proper):
                disposition = validate_ordinary_disposition(disposition)
                basis = disposition["basis"]
                if disposition["kind"] == "alternative":
                    new_groups.add(disposition["group"])
                    carried[ORDINARY_DISPOSITION] = {field: disposition[field] for field in ("kind", "group", "option", "basis")}
                else:
                    carried.pop(ORDINARY_DISPOSITION, None)
            name = str(proper.get("name") or "")
            seen[name] = seen.get(name, 0) + 1
            coordinate = (str(mass.get("key") or ""), form_id, name, seen[name])
            relation = source_path_members.get(coordinate)
            if relation is not None:
                basis = basis or relation["basis"]
            basis = basis or replacement_members.get(coordinate)
            if basis is not None and marker is None:
                marker = {"state": "unresolved", "reason": "foreign-source-applicability",
                          "source_edition": relation.source_edition if relation is not None else source_edition, "target_edition": target_edition, "basis": basis}
            if marker is not None:
                marker = validate_appointment_applicability(marker, target_edition)
                identity = dict(zip(("mass", "form_id", "proper", "occurrence"), coordinate)) if relation is not None else None
                projected.append(_AppointmentProper(carried, identity, getattr(proper, "source_proper", proper), applicability=marker, source_path_relation=relation["id"] if relation is not None else None))
            else:
                projected.append(carried if carried != proper else proper)
        # Preserve a complete valid legacy exclusive grouping for diagnosis.
        # A formerly anchored group which cannot satisfy that old contract
        # loses only its presentation annotation; every member stays marked.
        for group in new_groups:
            members = [i for i, row in enumerate(projected) if isinstance(row, dict)
                       and isinstance(row.get(ORDINARY_DISPOSITION), dict)
                       and row[ORDINARY_DISPOSITION].get("group") == group]
            probe = []
            for row in projected:
                if not isinstance(row, dict):
                    continue
                candidate = dict(row)
                if not isinstance(candidate.get(ORDINARY_DISPOSITION), dict) or candidate[ORDINARY_DISPOSITION].get("group") != group:
                    candidate.pop(ORDINARY_DISPOSITION, None)
                probe.append(candidate)
            invalid = ordinary_disposition_source_problems(str(mass.get("key") or ""), label, probe)
            marker = next(getattr(projected[i], APPOINTMENT_APPLICABILITY, None) for i in members
                          if getattr(projected[i], APPOINTMENT_APPLICABILITY, None) is not None)
            for i in members:
                row = projected[i]
                carried = dict(row)
                if invalid:
                    carried.pop(ORDINARY_DISPOSITION, None)
                projected[i] = _AppointmentProper(carried, getattr(row, "appointment_identity", None), getattr(row, "source_proper", row), applicability=marker, source_path_relation=getattr(row, SOURCE_PATH_RELATION, None))
        return projected

    carried = dict(mass)
    if relations:
        carried[PROPER_SOURCE_PATHS] = relations
    if isinstance(mass.get("propers"), list):
        carried["propers"] = rows_copy(mass["propers"], "", "main")
    if isinstance(mass.get("forms"), list):
        carried["forms"] = [dict(form, propers=rows_copy(form.get("propers") or [], str(form.get("name") or "form"), str(form.get("id") or "")))
                            if isinstance(form, dict) else form for form in mass["forms"]]
    if reference is not None and "appointment_overrides" in reference:
        carried[TAKES_FROM] = {key: value for key, value in reference.items() if key != "appointment_overrides"}
    return carried


def _replace_recension_chant_groups(document: dict, base_name: str) -> None:
    """Substitute an earlier book's printed chant for an entire later group."""
    field = "replaced_chant_groups"
    if field not in document:
        return
    replacements = document[field]
    if not isinstance(replacements, list) or not replacements:
        raise ValueError(f"{field} must be a nonempty list")
    masses = mass_index(document)
    for row in replacements:
        if not isinstance(row, dict) or set(row) != {"mass", "source_groups", "source_roles", "proper", "basis"}:
            raise ValueError(f"{field} requires mass, source_groups, source_roles, proper and basis")
        if not all(isinstance(row[k], str) and row[k].strip() for k in ("mass", "basis")):
            raise ValueError(f"{field} needs a named Mass and source basis")
        mass = masses.get(row["mass"], {})
        rows = mass.get("propers")
        if ((mass.get(RECENSION) or {}).get("text_from") != base_name or reference_of(mass)
                or mass.get("forms") or not isinstance(rows, list)):
            raise ValueError(f"{field}: {row['mass']} must directly inherit its main form")
        groups = row["source_groups"]
        if (not isinstance(groups, list) or not groups or not all(isinstance(g, str) and g for g in groups)
                or len(set(groups)) != len(groups)):
            raise ValueError(f"{field}: expected distinct source group identifiers")
        matched = set()
        indices = []
        for index, proper in enumerate(rows):
            original = getattr(proper, "source_proper", proper)
            group = (original.get(ORDINARY_DISPOSITION) or {}).get("group")
            if group in groups:
                matched.add(group)
                indices.append(index)
        if (not indices or matched != set(groups) or indices != list(range(indices[0], indices[-1] + 1))
                or [rows[i]["name"] for i in indices] != row["source_roles"]
                or not all(getattr(rows[i], APPOINTMENT_APPLICABILITY, None) for i in indices)):
            raise ValueError(f"{field}: {row['mass']} must match the complete foreign groups in source order")
        replacement = row["proper"]
        if (not isinstance(replacement, dict) or set(replacement) != {"name", "incipit", "source", "verses"}
                or not all(isinstance(replacement[k], str) and replacement[k].strip() for k in ("name", "incipit"))
                or replacement["source"] != "scripture" or not isinstance(replacement["verses"], list)
                or not replacement["verses"]):
            raise ValueError(f"{field}: expected a named Scripture chant with its incipit and passages")
        mass["propers"] = rows[:indices[0]] + [dict(replacement, notes=row["basis"])] + rows[indices[-1] + 1:]
        mass["notes"] = row["basis"]
        mass[RECENSION] = {**mass[RECENSION], "basis": row["basis"]}


def _replace_recension_passions(document: dict, base_name: str) -> None:
    """Put an earlier book's longer Passion in the place of the later, shorter one."""
    field = "replaced_passions"
    if field not in document:
        return
    if not isinstance(document[field], list) or not document[field]:
        raise ValueError(f"{field} must be a nonempty list")
    masses = mass_index(document)
    for row in document[field]:
        if (not isinstance(row, dict) or set(row) != {"mass", "source_proper", "propers", "basis"}
                or not all(isinstance(row[k], str) and row[k].strip() for k in ("mass", "source_proper", "basis"))):
            raise ValueError(f"{field} requires mass, source_proper, propers and basis")
        mass = masses.get(row["mass"], {})
        rows = mass.get("propers")
        if ((mass.get(RECENSION) or {}).get("text_from") != base_name or reference_of(mass)
                or mass.get("forms") or not isinstance(rows, list)):
            raise ValueError(f"{field}: {row['mass']} must directly inherit its main form")
        at = [i for i, proper in enumerate(rows) if proper.get("name") == row["source_proper"]]
        if len(at) != 1 or rows[at[0]].get("source") != "scripture":
            raise ValueError(f"{field}: {row['mass']} must hold one {row['source_proper']}")
        readings = row["propers"]
        if (not isinstance(readings, list) or not readings or not all(
                isinstance(one, dict) and set(one) == {"name", "source", "verses"} and one["source"] == "scripture"
                and isinstance(one["name"], str) and one["name"].startswith(row["source_proper"])
                and isinstance(one["verses"], list) and one["verses"] for one in readings)):
            raise ValueError(f"{field}: expected the named Scripture readings of the same Passion")
        mass["propers"] = rows[:at[0]] + [dict(one, notes=row["basis"]) for one in readings] + rows[at[0] + 1:]
        mass[RECENSION] = {**mass[RECENSION], "basis": row["basis"]}


def _attest_recension_conditions(document: dict, base_name: str) -> None:
    """Bind a native rubric to an exact inherited row, without attesting its wording."""
    field = "attested_proper_conditions"
    if field not in document:
        return
    rows = document[field]
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{field} requires a nonempty list")
    calendar = document["calendar"]
    masses = mass_index(document)
    facts = validate_proper_appointment_facts(document.get(PROPER_APPOINTMENT_FACTS), calendar, masses=masses)
    seen = set()
    for row in rows:
        required = {"appointment", "source_when", "disposition"}
        if not isinstance(row, dict) or set(row) - required not in ({"incipit"}, {"verses"}) or not required <= set(row):
            raise ValueError(f"{field} requires an exact appointment, incipit or verses, source_when and disposition")
        coord = validate_appointment_coordinate(row["appointment"])
        token = _appointment_token(coord)
        if token in seen:
            raise ValueError(f"{field} repeats {token}")
        seen.add(token)
        mass = masses.get(coord["mass"], {})
        forms = mass.get("forms") or []
        holders = ([f for f in forms if f.get("id") == coord["form_id"]] if forms
                   else [mass] if coord["form_id"] == "main" else [])
        if (len(holders) != 1 or reference_of(mass) is not None
                or (mass.get(RECENSION) or {}).get("text_from") != base_name):
            raise ValueError(f"{field} needs a directly inherited form at {token}")
        propers = holders[0].get("propers") or []
        indices = [i for i, proper in enumerate(propers) if proper.get("name") == coord["proper"]]
        if len(indices) < coord["occurrence"]:
            raise ValueError(f"{field} cannot find {token}")
        index = indices[coord["occurrence"] - 1]
        proper = propers[index]
        marker = getattr(proper, APPOINTMENT_APPLICABILITY, None)
        source = getattr(proper, "source_proper", proper)
        source_rule = source.get(ORDINARY_DISPOSITION) or {}
        rule = validate_ordinary_disposition(row["disposition"])
        if row["source_when"] is None:
            # The resident row is unconditional. A target rubric can qualify
            # it only if no other rule, reference or unresolved trace is lost.
            matches_source = not source_rule and not marker and reference_of(proper) is None
        else:
            when = validate_appointment_when(row["source_when"])
            matches_source = (marker and marker["source_edition"] == base_name and marker["target_edition"] == calendar
                              and marker["basis"] == source_rule.get("basis") and source_rule.get("when") == when
                              and all(source_rule.get(k) == rule.get(k) for k in ("kind", "group", "anchor", "option")))
        if "verses" in row:
            matches_entry = (_common_chant_evidence(source, row["verses"])
                             and _common_chant_evidence(proper, row["verses"]))
        else:
            matches_entry = (isinstance(row["incipit"], str) and row["incipit"]
                             and source.get("incipit") == proper.get("incipit") == row["incipit"])
        if (not matches_source or not matches_entry or getattr(proper, SOURCE_PATH_RELATION, None)
                or getattr(proper, "appointment_replacement", None)
                or rule["kind"] not in ({"conditional"} if row["source_when"] is None else {"conditional", "alternative"})):
            raise ValueError(f"{field} does not match the checked source condition at {token}")
        fact = facts.get(rule["when"]["fact"])
        if fact is None or not set(rule["when"]["in"]).issubset(fact["values"]):
            raise ValueError(f"{field} needs a target-owned fact and valid values at {token}")
        # _apply_departures allocated the projected form's list. Carry its
        # original wording owner while replacing only the appointment evidence.
        propers[index] = _AppointmentProper(dict(proper, ordinary_disposition=rule), coord, source)


def preceding_services(masses: dict, calendar: str) -> dict:
    """Native references to distinct services preceding a Mass, in the same book."""
    relations = {}
    for key, mass in masses.items():
        if "preceding_service" not in mass:
            continue
        row = mass["preceding_service"]
        if (not isinstance(row, dict) or set(row) != {"mass", "form_id", "label", "basis"}
                or not all(isinstance(v, str) and v.strip() for v in row.values())
                or row["form_id"] != "main" or row["mass"] == key):
            raise ValueError(f"{key}: invalid preceding_service")
        target = masses.get(row["mass"], {})
        if (not target or target.get("forms") or "preceding_service" in target
                or mass.get("season") != target.get("season")
                or (mass.get("ordinary_frame") or {}).get("applicability") == "none"
                or (target.get("ordinary_frame") or {}).get("applicability") != "none"
                or any((member.get(RECENSION) or {}).get("calendar", calendar) != calendar
                       for member in (mass, target))):
            raise ValueError(f"{key}: preceding_service must name a separate, native non-Mass service")
        relations[key] = dict(row)
    # An inherited Mass cannot carry the field, so the native service names it.
    for key, service in masses.items():
        if "precedes" not in service:
            continue
        row = service["precedes"]
        if (not isinstance(row, dict) or set(row) - {"takes"} != {"mass", "label", "basis"}
                or not all(isinstance(row[field], str) and row[field].strip() for field in ("mass", "label", "basis"))
                or row["mass"] == key):
            raise ValueError(f"{key}: invalid precedes")
        mass = masses.get(row["mass"], {})
        native = (service.get(RECENSION) or {}).get("calendar") == calendar
        inherited = (mass.get(RECENSION) or {}).get("stated") is False
        if (not mass or not native or not inherited or service.get("forms") or "preceding_service" in service
                or row["mass"] in relations or mass.get("season") != service.get("season")
                or (mass.get("ordinary_frame") or {}).get("applicability") == "none"
                or (service.get("ordinary_frame") or {}).get("applicability") != "none"):
            raise ValueError(f"{key}: precedes must join a native non-Mass service to an inherited Mass")
        relations[row["mass"]] = {"mass": key, "form_id": "main", "label": row["label"], "basis": row["basis"]}
    return relations


class _AttestedCommonChants(dict):
    """A dated referral carries its own chant authority, separate from the donor's words."""

    def __init__(self, reference, appointments):
        super().__init__(reference)
        self.appointments = appointments


def _common_chant_evidence(source: dict, evidence: dict | list) -> bool:
    """Bind both the displayed citation and the verse range the Scripture reader selects."""
    if isinstance(evidence, dict):
        if (set(evidence) != {"refs", "text_sha256"} or source.get("source") not in {"mixed", "composed"}
                or not source.get("text") or hashlib.sha256(source["text"].encode()).hexdigest() != evidence["text_sha256"]):
            return False
        refs = evidence["refs"]
    else:
        if source.get("source") != "scripture" or not evidence:
            return False
        refs = evidence
    verses = source.get("verses") or []
    if not isinstance(refs, list) or [verse.get("ref") for verse in verses] != refs:
        return False
    for verse in verses:
        match = re.fullmatch(r"([A-Za-z ]+) (\d+):(\d+)(?:-(\d+))?", verse["ref"])
        if not match:
            return False
        book, chapter, first, last = match.groups()
        expected = [{"begin": {"chapter": int(chapter), "verse": int(first)},
                     "end": {"chapter": int(chapter), "verse": int(last or first)}}]
        if verse.get("book") != ("Psalms" if book == "Psalm" else book) or verse.get("ranges") != expected:
            return False
    return True


def _attest_recension_common_chants(document: dict, base_name: str) -> None:
    field = "attested_common_chants"
    if field not in document:
        return
    inventory = document[field]
    if not isinstance(inventory, dict) or set(inventory) != {"source_fact", "fact", "roles", "commons"}:
        raise ValueError(f"{field} requires the source and native facts, roles and Commons")
    calendar = document["calendar"]
    masses = mass_index(document)
    facts = validate_proper_appointment_facts(document[PROPER_APPOINTMENT_FACTS], calendar, masses=masses)
    roles = inventory["roles"]
    if (not isinstance(roles, dict) or set(roles) != {"Gradual", "Alleluia", "Tract", "Alleluia (Tempore paschali)"}
            or not isinstance(inventory["commons"], dict) or not inventory["commons"]):
        raise ValueError(f"{field} requires four named seasonal chant roles and their Commons")
    for key, common in inventory["commons"].items():
        if (not isinstance(common, dict) or set(common) - {"fact", "wording_owners"} != {"basis", "verses", "referrals"}
                or not isinstance(common["basis"], str) or not common["basis"].strip()
                or not isinstance(common["verses"], dict)
                or not isinstance(common["referrals"], dict) or not common["referrals"]):
            raise ValueError(f"{field}: incomplete chant evidence for {key}")
        fact_id = common.get("fact", inventory["fact"])
        fact = facts.get(fact_id, {})
        expected_roles = set(roles)
        if (fact.get("season_values") or {}).get("paschaltide") is None:
            expected_roles.discard("Alleluia (Tempore paschali)")
        if (not fact.get("season_values") or set(common["verses"]) != expected_roles
                or any(not isinstance(values, list) or not values or not set(values) <= set(fact["values"])
                       for values in roles.values())):
            raise ValueError(f"{field} requires complete native seasonal evidence for {key}")
        owners = common.get("wording_owners", {})
        if (not isinstance(owners, dict) or not set(owners) <= expected_roles
                or not all(isinstance(owner, str) and owner in masses for owner in owners.values())):
            raise ValueError(f"{field}: invalid chant wording owner for {key}")
        for receiver, referral in common["referrals"].items():
            mass = masses.get(receiver, {})
            reference = reference_of(mass)
            if (not isinstance(referral, dict) or set(referral) - {"basis"} != {"date", "page"}
                    or ("basis" in referral and (not isinstance(referral["basis"], str) or not referral["basis"].strip()))
                    or type(referral["page"]) is not int or referral["page"] < 1
                    or not referral["date"] or mass.get("date") != referral["date"]
                    or not reference or reference.get("mass") != key or reference.get("form")
                    or isinstance(reference, _AttestedCommonChants)
                    or (mass.get(RECENSION) or {}).get("calendar") not in {base_name, calendar}):
                raise ValueError(f"{field}: unproved dated referral {receiver} to {key}")
            entries, problems = resolve_propers(document, mass, masses=masses)
            if problems:
                raise ValueError(f"{field}: {receiver}: {'; '.join(problems)}")
            appointments = {}
            for label, proper, donor in entries:
                role = proper.get("name")
                if role not in expected_roles:
                    continue
                coord = {"mass": key, "form_id": "main", "proper": role, "occurrence": 1}
                owner = owners.get(role, key)
                source = getattr(proper, "source_proper", proper)
                source_rule = source.get(ORDINARY_DISPOSITION, {})
                appointment = proper
                if owner != key:
                    # A Common may print its own appointment but refer to another
                    # Common for the words. Verify that exact named referral.
                    wrappers = [p for p in masses[key].get("propers", []) if p.get("name") == role]
                    if len(wrappers) != 1 or reference_of(wrappers[0]) != {"mass": owner, "proper": role}:
                        raise ValueError(f"{field}: missing named wording referral at {key}/{role}")
                    appointment = wrappers[0]
                appointed_source = getattr(appointment, "source_proper", appointment)
                appointed_rule = appointed_source.get(ORDINARY_DISPOSITION, {})
                marker = getattr(appointment, APPOINTMENT_APPLICABILITY, None) or {}
                expected = {"fact": inventory["source_fact"], "in": roles[role]}
                anchor = dict(coord, proper="Alleluia")
                option = {"Alleluia": "regular", "Tract": "tract", "Alleluia (Tempore paschali)": "paschal"}.get(role)
                expected_kind = "alternative" if option else "conditional"
                if (role in appointments or label or not donor or donor.get("mass") != owner
                        or donor.get("form") or donor.get("proper") != role
                        or marker.get("source_edition") != base_name or marker.get("target_edition") != calendar
                        or marker.get("basis") != appointed_rule.get("basis") or appointed_rule.get("when") != expected
                        or appointed_rule.get("kind") != expected_kind or appointed_rule.get("option") != option
                        or appointed_rule.get("anchor") != (anchor if option else None)
                        or any(source_rule.get(k) != appointed_rule.get(k) for k in ("kind", "option", "when"))
                        or source_rule.get("anchor") != (dict(anchor, mass=owner) if option else None)
                        or not _common_chant_evidence(source, common["verses"][role])
                        or getattr(proper, SOURCE_PATH_RELATION, None) or getattr(proper, "appointment_replacement", None)):
                    raise ValueError(f"{field}: chant evidence differs at {receiver}/{key}/{role}")
                referral_basis = referral.get("basis") or f"Dated referral in the same witness, PDF p. {referral['page']}."
                rule = validate_ordinary_disposition(dict(appointed_rule, when=dict(expected, fact=fact_id),
                    basis=f"{common['basis']} {referral_basis}"))
                appointments[role] = (coord, rule, owner)
            if set(appointments) != expected_roles:
                raise ValueError(f"{field}: incomplete referred chant group at {receiver}")
            mass[TAKES_FROM] = _AttestedCommonChants(reference, appointments)


def _form_rows(mass: dict, form_id: str) -> list | None:
    """The live rows of one form; a Mass without named forms has only `main`."""
    if mass.get("forms"):
        return next((form.get("propers") for form in mass["forms"] if form.get("id") == form_id), None)
    return mass.get("propers") if form_id == "main" else None


def _row_index(rows: list, proper: str, occurrence: int) -> int:
    found = [index for index, row in enumerate(rows) if row.get("name") == proper]
    return found[occurrence - 1] if 0 < occurrence <= len(found) else -1


def compared_rule_sha256(mass: dict, form_id: str, places: list[dict]) -> str:
    """Identify what one book appoints at these places, and when; never the words."""
    rows = _form_rows(mass, form_id) or []
    overrides = (reference_of(mass) or {}).get("appointment_overrides") or []
    held = []
    for place in places:
        coord = {"mass": mass["key"], "form_id": form_id, "proper": place["proper"], "occurrence": place["occurrence"]}
        index = _row_index(rows, coord["proper"], coord["occurrence"])
        row = rows[index] if index >= 0 else {}
        reference = reference_of(row) or {}
        held.append([coord, row.get(ORDINARY_DISPOSITION), row.get("incipit"),
                     [verse.get("ref") for verse in row.get("verses") or []],
                     [reference.get(field) for field in ("mass", "form", "proper")],
                     [override for override in overrides if coord in override["by"]]])
    return hashlib.sha256(json.dumps(held, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def _state_recension_rules(document: dict, base: dict, base_name: str) -> None:
    """Give an inherited place the rule its own book states, in place of the base's.

    Each entry covers one form of one Mass. `occurrence` is the inherited count,
    so a place can be dropped only where no later one of its name would move:
    text attestations and overrides name a place by that count. A place that no
    entry names keeps its foreign marker, and its page still stops.
    """
    field = "stated_proper_rules"
    if field not in document:
        return
    if not isinstance(document[field], list) or not document[field]:
        raise ValueError(f"{field} requires a nonempty list")
    calendar = document["calendar"]
    masses, originals = mass_index(document), mass_index(base)
    facts = validate_proper_appointment_facts(document.get(PROPER_APPOINTMENT_FACTS), calendar, masses=masses)
    settled = set()
    for entry in document[field]:
        required = {"mass", "form_id", "compared_with", "basis", "places"}
        if (not isinstance(entry, dict) or set(entry) - {"fact"} != required
                or not isinstance(entry["basis"], str) or not entry["basis"].strip()
                or not isinstance(entry["places"], list) or not entry["places"]):
            raise ValueError(f"{field} requires a Mass, form_id, compared_with, basis and places")
        key, form_id, basis = entry["mass"], entry["form_id"], entry["basis"]
        where = f"{field}: {key}/{form_id}"
        mass, original = masses.get(key, {}), originals.get(key, {})
        rows, source_rows = _form_rows(mass, form_id), _form_rows(original, form_id)
        if rows is None or source_rows is None or (mass.get(RECENSION) or {}).get("text_from") != base_name:
            raise ValueError(f"{where} is not a form inherited from {base_name}")

        named = {}
        for place in entry["places"]:
            modes = set(place) - {"proper", "occurrence"} if isinstance(place, dict) else set()
            if (len(modes) != 1 or not modes < {"in", "choice", "always", "appointed"}
                    or ("in" not in modes and place[next(iter(modes))] is not ("appointed" not in modes))):
                raise ValueError(f"{where}: a place states one of in, choice: true, always: true, appointed: false")
            coord = validate_appointment_coordinate({"mass": key, "form_id": form_id, **{
                name: place.get(name) for name in ("proper", "occurrence")}})
            token = _appointment_token(coord)
            index = _row_index(rows, coord["proper"], coord["occurrence"])
            at = _row_index(source_rows, coord["proper"], coord["occurrence"])
            marker = getattr(rows[index], APPOINTMENT_APPLICABILITY, None) if index >= 0 else None
            if (token in settled or at < 0 or not marker or marker["source_edition"] != base_name
                    or getattr(rows[index], SOURCE_PATH_RELATION, None)
                    or getattr(rows[index], "source_proper", None) != source_rows[at]):
                raise ValueError(f"{where}: no single unsettled {base_name} rule at {token[2:]}")
            settled.add(token)
            named[token] = (coord, index, source_rows[at], next(iter(modes)), place)
        found = compared_rule_sha256(original, form_id, entry["places"])
        if entry["compared_with"] != found:
            raise ValueError(f"{where}: the {base_name} rule compared with this one has changed (now {found}); "
                             "compare the two books again before restating it")

        groups = {}
        for token, (_, _, source, mode, place) in named.items():
            rule = source.get(ORDINARY_DISPOSITION) or {}
            if mode in {"in", "choice"} and (not rule or (mode == "choice" and rule["kind"] != "alternative")):
                raise ValueError(f"{where}: {base_name} has no such rule to restate at {token[2:]}")
            if rule:
                groups.setdefault(rule["group"], {})[token] = (rule, mode, place)
        for group, members in groups.items():
            kept = {token: one for token, one in members.items() if one[1] != "appointed"}
            if next(iter(members.values()))[0]["kind"] == "conditional":
                conditions = [one[2]["in"] for one in kept.values() if one[1] == "in"]
                if any(values != conditions[0] for values in conditions):
                    raise ValueError(f"{where}: group {group} must keep one condition")
                continue
            held = sum((row.get(ORDINARY_DISPOSITION) or {}).get("group") == group for row in source_rows)
            anchor = next(iter(members.values()))[0].get("anchor")
            if (len(members) != held or len({one[1] for one in kept.values()}) > 1
                    or any(one[1] == "always" for one in kept.values())
                    or kept and (len({one[0]["option"] for one in kept.values()}) < 2
                                 or anchor and _appointment_token(anchor) not in kept)):
                raise ValueError(f"{where}: alternative group {group} must be stated whole, by season or by choice, "
                                 "and keep its anchor and two options")

        for coord, index, source, mode, place in named.values():
            if mode == "appointed":
                continue
            row = {name: value for name, value in rows[index].items() if name != ORDINARY_DISPOSITION}
            if mode != "always":
                rule = {**source[ORDINARY_DISPOSITION], "basis": basis}
                rule.pop("when", None)
                if mode == "in":
                    rule["when"] = validate_appointment_when({"fact": entry.get("fact"), "in": place["in"]})
                    if not set(place["in"]) <= set((facts.get(entry.get("fact")) or {}).get("values") or ()):
                        raise ValueError(f"{where}: unknown fact or value at {coord['proper']}")
                row[ORDINARY_DISPOSITION] = validate_ordinary_disposition(rule)
            rows[index] = _AppointmentProper(row, coord, source)
        for coord, index, _, mode, _ in sorted(named.values(), key=lambda one: -one[1]):
            if mode == "appointed":
                if any(row.get("name") == coord["proper"] for row in rows[index + 1:]):
                    raise ValueError(f"{where}: dropping {coord['proper']} {coord['occurrence']} would renumber a later one")
                del rows[index]

        # The base's own readings replace a Common's group by name. The marker
        # had suspended that replacement, so it returns with this book's basis.
        restated = []
        for override in (reference_of(original) or {}).get("appointment_overrides") or []:
            modes = [named.get(_appointment_token(coord), (None,) * 5)[3] for coord in override["by"]]
            if any(modes):
                if None in modes or "appointed" in modes:
                    raise ValueError(f"{where}: the places replacing {override['group']} must be stated together")
                restated.append({**override, "basis": basis})
        if restated:
            reference = mass[TAKES_FROM]
            mass[TAKES_FROM] = {**reference, "appointment_overrides": [
                *reference.get("appointment_overrides", []), *restated]}


PART_TITLES = "part_titles"
PART_TITLE_SOURCES = frozenset({"heading", "running-head", "rubric"})


def reader_notes(owner: dict) -> list[dict[str, str]]:
    """The plain notes a section or a Mass carries, each with its place in the book."""
    held = owner.get(READER_NOTES, [])
    if not isinstance(held, list) or (READER_NOTES in owner and not held):
        raise ValueError(f"{READER_NOTES} must be a nonempty list")
    for note in held:
        if (not isinstance(note, dict) or set(note) != {"words", "locus"}
                or not all(isinstance(value, str) and value.strip() for value in note.values())):
            raise ValueError(f"{READER_NOTES}: each note has its words and its locus")
    return [dict(note) for note in held]


def part_titles(mass: dict) -> dict[str, dict[str, str]]:
    """The heading of each part of a long rite, by the Proper it stands before.

    The Mass holds them and not the Proper, so a borrowed text never brings
    the heading of the rite it was borrowed from.
    """
    if PART_TITLES not in mass:
        return {}
    rows = mass[PART_TITLES]
    names = [proper.get("name") for proper in mass.get("propers") or [] if isinstance(proper, dict)]
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{PART_TITLES} must be a nonempty list")
    found, last = {}, -1
    for row in rows:
        if (not isinstance(row, dict) or set(row) != {"before", "la", "en", "from", "at"}
                or not all(isinstance(value, str) and value.strip() for value in row.values())
                or row["from"] not in PART_TITLE_SOURCES):
            raise ValueError(f"{PART_TITLES} rows need before, la, en, at and from ({', '.join(sorted(PART_TITLE_SOURCES))})")
        if names.count(row["before"]) != 1 or names.index(row["before"]) <= last:
            raise ValueError(f"{PART_TITLES} must name single Propers of the Mass in their order: {row['before']!r}")
        last = names.index(row["before"])
        found[row["before"]] = {"la": row["la"], "en": row["en"]}
    return found


def _taken_by_services(stated: dict[str, dict]) -> dict[str, tuple[dict, list[str]]]:
    """The parts each rite takes over from the inherited Mass it precedes, by Mass.

    The base may hold a rite's chants inside the Mass; the older book then
    states them with the rite, and serving both would print them twice.
    """
    taken = {}
    for key, service in stated.items():
        row = service.get("precedes")
        if not isinstance(row, dict) or "takes" not in row:
            continue
        names = row["takes"]
        if not isinstance(names, list) or not names or not all(isinstance(name, str) for name in names) \
                or len(set(names)) != len(names) or row.get("mass") in taken:
            raise ValueError(f"{key}: precedes.takes must list each part once")
        held = [proper.get("name") for proper in service.get("propers") or []]
        if any(held.count(name) != 1 for name in names):
            raise ValueError(f"{key}: precedes.takes names a part the service does not state once")
        taken[row.get("mass")] = (key, names)
    return taken


def _without_taken(mass: dict, service: str, names: list[str]) -> dict:
    held = [proper.get("name") for proper in mass.get("propers") or []]
    if any(held.count(name) != 1 for name in names):
        raise ValueError(f"{service}: precedes.takes names a part {mass.get('key')} does not hold once")
    # The base's headings part the rite from the Mass; the service states its own.
    return dict({field: value for field, value in mass.items() if field != PART_TITLES},
                propers=[proper for proper in mass["propers"] if proper.get("name") not in names])


def _apply_departures(document: dict, base: dict, base_name: str) -> dict:
    calendar = str(document.get("calendar") or "")
    stated: dict[str, dict] = {}
    for _, _, mass in departures_of(document):
        key = str(mass.get("key") or "")
        if key:
            stated[key] = mass
    taken = _taken_by_services(stated)
    # Masses that a service stated here precedes: the base's own reference to
    # its form of the service gives way to that statement.
    preceded = {row.get("mass") for service in stated.values()
                if isinstance(row := service.get("precedes"), dict)}

    merged: dict[str, dict] = {}
    for section, body in sorted((base.get("sections") or {}).items()):
        if not isinstance(body, dict):
            continue
        kept: list[dict] = []
        for mass in body.get("masses") or []:
            if not isinstance(mass, dict):
                continue
            key = str(mass.get("key") or "")
            inherited_mass = _without_inherited_proper_appointments(mass, base_name, calendar)
            if key in taken:
                inherited_mass = _without_taken(inherited_mass, *taken[key])
            if key in preceded:
                inherited_mass = {field: value for field, value in inherited_mass.items() if field != "preceding_service"}
            departure = stated.pop(key, None)
            if departure is None:
                # A multi-hop recension must retain the calendar in which the
                # words actually reside. Re-stamping A's text as B merely
                # because C inherits through B creates false provenance.
                kept.append(
                    dict(inherited_mass)
                    if isinstance(mass.get(RECENSION), dict)
                    else _stamp(inherited_mass, base_name, "", "", stated=False)
                )
                continue
            kind = str(departure.get(DEPARTURE) or "")
            basis = str(departure.get(DEPARTURE_BASIS) or "")
            also = _also(departure)
            if kind == "absent":
                # Dropped outright. The reason lives in the departure row and is
                # reported by `recension_problems` if it is missing, so an
                # absence can never be silent.
                continue
            if kind in DEPARTURE_OVERLAYS:
                carried = dict(inherited_mass)
                for field in OVERLAY_FIELDS:
                    if field in departure:
                        carried[field] = departure[field]
                kept.append(
                    _stamp(
                        carried,
                        _residence_of(mass, base_name),
                        kind,
                        basis,
                        stated=False,
                        also=also,
                        act=str(departure.get(DEPARTURE_ACT) or ""),
                    )
                )
                continue
            if kind == "unrecorded":
                # Known to differ, correspondence not established. The base entry
                # is carried so the day still resolves, and the stamp is what
                # stops the page claiming the base's text was checked.
                kept.append(
                    _stamp(
                        inherited_mass,
                        _residence_of(mass, base_name),
                        kind,
                        basis,
                        stated=False,
                        also=also,
                        act=str(departure.get(DEPARTURE_ACT) or ""),
                    )
                )
                continue
            # replaced, reslotted: the recension's own entry wins outright.
            kept.append(
                _stamp(
                    departure,
                    calendar,
                    kind,
                    basis,
                    stated=True,
                    also=also,
                    act=str(departure.get(DEPARTURE_ACT) or ""),
                )
            )
        merged[section] = dict(body, masses=kept)

    # `added`, and anything whose key the base does not hold. The latter is a
    # defect `recension_problems` reports; it is still carried here so that one
    # bad row does not silently remove a mass from the served calendar.
    #
    # Departure rows stand in the order the Missal prints the days they fall
    # on, so an added mass follows the nearest earlier row's mass that its
    # section serves; only where none is served does it go to the section's
    # end. Appending them all put the pre-1955 Benedictio Palmarum after the
    # Last Sunday after Pentecost instead of beside Palm Sunday. A rite that
    # names the Mass it precedes stands beside that Mass.
    rows = [(section, str(mass.get("key") or "")) for section, _, mass in departures_of(document)]
    for key, departure in stated.items():
        section = _section_for(document, key) or "seasonal"
        body = merged.setdefault(section, dict((base.get("sections") or {}).get(section) or {}, masses=[]))
        masses = list(body.get("masses", []))
        at = len(masses)
        mine = [row for row_section, row in rows if row_section == section]
        served = [str(mass.get("key") or "") for mass in masses]
        beside = (departure.get("precedes") or {}).get("mass")
        for before in [beside, *reversed(mine[:mine.index(key)] if key in mine else [])]:
            if before in served:
                at = served.index(before) + 1
                break
        body["masses"] = [
            *masses[:at],
            _stamp(
                departure,
                calendar,
                str(departure.get(DEPARTURE) or "added"),
                str(departure.get(DEPARTURE_BASIS) or ""),
                stated=True,
                also=_also(departure),
                act=str(departure.get(DEPARTURE_ACT) or ""),
            ),
            *masses[at:],
        ]

    out = {k: v for k, v in document.items() if k != "sections"}
    out["sections"] = merged
    _replace_recension_chant_groups(out, base_name)
    _replace_recension_passions(out, base_name)
    _attest_recension_conditions(out, base_name)
    _attest_recension_common_chants(out, base_name)
    _state_recension_rules(out, base, base_name)
    return out


def _section_for(document: dict, key: str) -> str | None:
    for section, _, mass in departures_of(document):
        if str(mass.get("key") or "") == key:
            return section
    return None


def _coverage_shape(
    problems: list[str], where: str, node: object, required: frozenset[str]
) -> dict:
    if not isinstance(node, dict):
        problems.append(f"{where} must be a mapping")
        return {}
    fields = set(node)
    missing = sorted(required - fields)
    unknown = sorted(fields - required)
    if missing:
        problems.append(f"{where} is missing required fields: {', '.join(missing)}")
    if unknown:
        problems.append(f"{where} has unknown fields: {', '.join(unknown)}")
    return node


def _coverage_text(problems: list[str], where: str, node: dict, field: str) -> None:
    value = node.get(field)
    if not isinstance(value, str) or not value.strip():
        problems.append(f"{where}.{field} must be a non-empty string")


def _walk(value: object):
    yield value
    if isinstance(value, dict):
        for child in value.values():
            yield from _walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from _walk(child)


def _markdown_anchor(text: str, wanted: str) -> bool:
    """Whether a Markdown heading owns the GitHub-style fragment ``wanted``."""
    for line in text.splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        label = match.group(1).strip().lower()
        slug = re.sub(r"[^\w\- ]", "", label, flags=re.UNICODE)
        slug = re.sub(r"[\s-]+", "-", slug).strip("-")
        if slug == wanted:
            return True
    return False


def _contained_reference_path(repository: Path, relative: Path) -> Path | None:
    """Resolve a repository reference without following a symlink out of it."""

    try:
        root = repository.resolve()
        source = (root / relative).resolve()
    except (OSError, RuntimeError):
        return None
    return source if source.is_relative_to(root) else None


def _coverage_record_problem(repository: Path, reference: object, where: str) -> str | None:
    """Resolve one coverage evidence/blocker record, including its local locus."""
    if not isinstance(reference, str) or not reference.strip():
        return f"{where} must be a non-empty repo-relative reference"
    raw_path, marker, selector = reference.partition("#")
    relative = Path(raw_path)
    if relative.is_absolute() or ".." in relative.parts:
        return f"{where} must be repo-relative, got {reference!r}"
    source = _contained_reference_path(repository, relative)
    if source is None:
        return f"{where} escapes the repository through a symlink: {reference!r}"
    if not source.is_file():
        return f"{where} names missing record {raw_path!r}"
    if not marker or not selector:
        return None
    if source.suffix == ".md":
        try:
            text = source.read_text(encoding="utf-8")
        except OSError as error:
            return f"{where} cannot inspect {raw_path!r}: {error}"
        if not _markdown_anchor(text, selector):
            return f"{where} names absent heading #{selector} in {raw_path}"
        return None
    try:
        if source.suffix == ".toml":
            held = tomllib.loads(source.read_text(encoding="utf-8"))
        elif source.suffix == ".json":
            held = json.loads(source.read_text(encoding="utf-8"))
        elif source.suffix in {".yaml", ".yml"}:
            held = read_yaml(source)
        else:
            return f"{where} cannot resolve a fragment in {raw_path!r}"
    except (OSError, ValueError, tomllib.TOMLDecodeError, _yaml_error()) as error:
        return f"{where} cannot inspect {raw_path!r}: {error}"
    wanted = selector.removeprefix("id=")
    if isinstance(held, dict) and wanted in held:
        return None
    if any(isinstance(row, dict) and row.get("id") == wanted for row in _walk(held)):
        return None
    return f"{where} names absent record id {wanted!r} in {raw_path}"


def _repository_for_calendar_root(root: Path) -> Path:
    """The repository owning a canonical or synthetic calendar root."""
    if (
        root.name == "calendars"
        and root.parent.name == "sources"
        and root.parent.parent.name == "src"
    ):
        return root.parent.parent.parent
    return root.parent


def _act_ids(
    source: Path,
    chain: tuple[Path, ...] = (),
    boundary: Path | None = None,
) -> set[str]:
    """Act ids from the authoritative inventory and every file it extends."""
    try:
        boundary = boundary or source.parent.resolve()
        source = source.resolve()
    except (OSError, RuntimeError) as error:
        raise ValueError(f"cannot resolve authoritative act inventory {source}: {error}") from error
    if not source.is_relative_to(boundary):
        raise ValueError(f"act inventory escapes its local directory through a symlink: {source}")
    if source in chain:
        route = " -> ".join(str(path) for path in (*chain, source))
        raise ValueError(f"act inventory extends cycle: {route}")
    if not source.is_file():
        raise ValueError(f"no authoritative act inventory at {source}")
    try:
        document = tomllib.loads(source.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as error:
        raise ValueError(f"cannot read authoritative act inventory {source}: {error}") from error
    if document.get("acts_schema") != 1:
        raise ValueError(f"{source}: acts_schema must be 1")
    found = {
        row["id"]
        for row in document.get("acts") or []
        if isinstance(row, dict) and isinstance(row.get("id"), str)
    }
    extends = document.get("extends")
    if extends is not None:
        if (
            not isinstance(extends, str)
            or not extends.strip()
            or Path(extends).is_absolute()
            or ".." in Path(extends).parts
        ):
            raise ValueError(f"{source}: extends must be a local relative filename")
        found.update(_act_ids(source.parent / extends, (*chain, source), boundary))
    return found


def recension_coverage_problems(
    path: Path,
    document: dict,
    base_name: str,
    *,
    repository: Path | None = None,
) -> list[str]:
    """Validate what a recension independently establishes and merely inherits."""
    problems: list[str] = []
    where = f"{path}: {RECENSION_COVERAGE}"
    coverage = _coverage_shape(
        problems, where, document.get(RECENSION_COVERAGE), RECENSION_COVERAGE_FIELDS
    )
    if not coverage:
        return problems
    if coverage.get("schema") != RECENSION_COVERAGE_SCHEMA:
        problems.append(
            f"{where}.schema must be {RECENSION_COVERAGE_SCHEMA!r}, got "
            f"{coverage.get('schema')!r}"
        )
    as_of = coverage.get("as_of")
    if not isinstance(as_of, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", as_of):
        problems.append(f"{where}.as_of must be a quoted ISO date, got {as_of!r}")
    else:
        try:
            calendar_date.fromisoformat(as_of)
        except ValueError:
            problems.append(f"{where}.as_of is not a calendar date: {as_of!r}")
    status = coverage.get("status")
    if not isinstance(status, str) or status not in RECENSION_COVERAGE_STATUSES:
        problems.append(
            f"{where}.status must be one of "
            f"{', '.join(sorted(RECENSION_COVERAGE_STATUSES))}, got {status!r}"
        )

    domains = coverage.get("domains")
    if not isinstance(domains, dict):
        problems.append(f"{where}.domains must be a mapping")
        domains = {}
    domain_keys = set(domains)
    missing_domains = sorted(set(RECENSION_COVERAGE_DOMAINS) - domain_keys)
    unknown_domains = sorted(domain_keys - set(RECENSION_COVERAGE_DOMAINS))
    if missing_domains:
        problems.append(
            f"{where}.domains is missing required domains: {', '.join(missing_domains)}"
        )
    if unknown_domains:
        problems.append(f"{where}.domains has unknown domains: {', '.join(unknown_domains)}")
    for domain in RECENSION_COVERAGE_DOMAINS:
        if domain not in domains:
            continue
        row_where = f"{where}.domains.{domain}"
        row = _coverage_shape(
            problems, row_where, domains.get(domain), RECENSION_DOMAIN_FIELDS
        )
        if not row:
            continue
        if not isinstance(row.get("state"), str) or row.get("state") not in RECENSION_DOMAIN_STATES:
            problems.append(
                f"{row_where}.state must be one of "
                f"{', '.join(sorted(RECENSION_DOMAIN_STATES))}, got {row.get('state')!r}"
            )
        _coverage_text(problems, row_where, row, "basis")

    inheritance_where = f"{where}.inheritance"
    inheritance = _coverage_shape(
        problems,
        inheritance_where,
        coverage.get("inheritance"),
        RECENSION_INHERITANCE_FIELDS,
    )
    if inheritance:
        if inheritance.get("source_calendar") != base_name:
            problems.append(
                f"{inheritance_where}.source_calendar must equal {RECENSION_BASE} "
                f"{base_name!r}, got {inheritance.get('source_calendar')!r}"
            )
        if (
            not isinstance(inheritance.get("status"), str)
            or inheritance.get("status") not in RECENSION_INHERITANCE_STATUSES
        ):
            problems.append(
                f"{inheritance_where}.status must be one of "
                f"{', '.join(sorted(RECENSION_INHERITANCE_STATUSES))}, got "
                f"{inheritance.get('status')!r}"
            )
        _coverage_text(problems, inheritance_where, inheritance, "basis")

    evidence = coverage.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        problems.append(f"{where}.evidence must be a non-empty list")
        evidence = []
    evidence_ids: set[str] = set()
    for index, candidate in enumerate(evidence):
        row_where = f"{where}.evidence[{index}]"
        row = _coverage_shape(
            problems, row_where, candidate, RECENSION_EVIDENCE_FIELDS
        )
        if not row:
            continue
        _coverage_text(problems, row_where, row, "id")
        identifier = row.get("id")
        if isinstance(identifier, str):
            if not RECENSION_ID.fullmatch(identifier):
                problems.append(f"{row_where}.id is not kebab-case: {identifier!r}")
            if identifier in evidence_ids:
                problems.append(f"{row_where}.id {identifier!r} is repeated")
            evidence_ids.add(identifier)
        stated_domains = row.get("domains")
        if not isinstance(stated_domains, list) or not stated_domains:
            problems.append(f"{row_where}.domains must be a non-empty list")
        else:
            invalid = sorted({
                repr(one)
                for one in stated_domains
                if not isinstance(one, str) or one not in RECENSION_COVERAGE_DOMAINS
            })
            if invalid:
                problems.append(f"{row_where}.domains has unknown domains: {', '.join(invalid)}")
            if len(stated_domains) != len(set(map(str, stated_domains))):
                problems.append(f"{row_where}.domains repeats a domain")
        if (
            not isinstance(row.get("grade"), str)
            or row.get("grade") not in RECENSION_EVIDENCE_GRADES
        ):
            problems.append(
                f"{row_where}.grade must be one of "
                f"{', '.join(sorted(RECENSION_EVIDENCE_GRADES))}, got {row.get('grade')!r}"
            )
        _coverage_text(problems, row_where, row, "record")
        if problem := _coverage_record_problem(
            repository or _repository_for_calendar_root(path.parent.parent),
            row.get("record"),
            f"{row_where}.record",
        ):
            problems.append(problem)
        _coverage_text(problems, row_where, row, "basis")
        witnesses = row.get("witnesses")
        if (
            not isinstance(witnesses, list)
            or not witnesses
            or any(not isinstance(one, str) or not one.strip() for one in witnesses)
        ):
            problems.append(f"{row_where}.witnesses must be a non-empty list of strings")
        elif len(witnesses) != len(set(witnesses)):
            problems.append(f"{row_where}.witnesses repeats a witness")

    blockers = coverage.get("blockers")
    if not isinstance(blockers, list):
        problems.append(f"{where}.blockers must be a list")
        blockers = []
    blocker_ids: set[str] = set()
    blocker_kinds: set[str] = set()
    for index, candidate in enumerate(blockers):
        row_where = f"{where}.blockers[{index}]"
        row = _coverage_shape(
            problems, row_where, candidate, RECENSION_BLOCKER_FIELDS
        )
        if not row:
            continue
        _coverage_text(problems, row_where, row, "id")
        identifier = row.get("id")
        if isinstance(identifier, str):
            if not RECENSION_ID.fullmatch(identifier):
                problems.append(f"{row_where}.id is not kebab-case: {identifier!r}")
            if identifier in blocker_ids:
                problems.append(f"{row_where}.id {identifier!r} is repeated")
            blocker_ids.add(identifier)
        kind = row.get("kind")
        if not isinstance(kind, str) or kind not in RECENSION_BLOCKER_KINDS:
            problems.append(
                f"{row_where}.kind must be one of "
                f"{', '.join(sorted(RECENSION_BLOCKER_KINDS))}, got {kind!r}"
            )
        elif isinstance(kind, str):
            blocker_kinds.add(kind)
        if (
            not isinstance(row.get("status"), str)
            or row.get("status") not in RECENSION_BLOCKER_STATUSES
        ):
            problems.append(
                f"{row_where}.status must be one of "
                f"{', '.join(sorted(RECENSION_BLOCKER_STATUSES))}, got "
                f"{row.get('status')!r}"
            )
        _coverage_text(problems, row_where, row, "record")
        if problem := _coverage_record_problem(
            repository or _repository_for_calendar_root(path.parent.parent),
            row.get("record"),
            f"{row_where}.record",
        ):
            problems.append(problem)
        _coverage_text(problems, row_where, row, "requirement")

    if status == "complete" and blockers:
        problems.append(f"{where}.status is complete but blockers remain")
    if status == "complete":
        incomplete = [
            domain
            for domain in RECENSION_COVERAGE_DOMAINS
            if not isinstance(domains.get(domain), dict)
            or domains[domain].get("state") != "complete"
        ]
        if incomplete:
            problems.append(
                f"{where}.status is complete but these domains are not complete: "
                f"{', '.join(incomplete)}"
            )
        if inheritance.get("status") != "complete":
            problems.append(
                f"{where}.status is complete but inheritance.status is not complete"
            )
    if status != "complete" and not blockers:
        problems.append(f"{where}.status {status!r} requires at least one blocker")
    if status == "structural-only" and not any(
        isinstance(domains.get(domain), dict)
        and domains[domain].get("state") == "structural-only"
        for domain in RECENSION_COVERAGE_DOMAINS
    ):
        problems.append(
            f"{where}.status is structural-only but no domain has state structural-only"
        )
    if any(
        isinstance(domains.get(domain), dict)
        and domains[domain].get("state") == "blocked-by-model"
        for domain in RECENSION_COVERAGE_DOMAINS
    ) and "schema-gap" not in blocker_kinds:
        problems.append(f"{where} has a domain blocked-by-model but no schema-gap blocker")
    return problems


def recension_problems(root: Path, calendar: str) -> list[str]:
    """Every way a recension's departures fail to mean anything.

    guidance/recensions.md section 6 item 2 asks for exactly this check: one that
    fails when a recension's base does not exist, and when a departure names a
    mass the base does not hold. A row pointing at nothing is the same defect as
    a citation that resolves wrongly, and it is worse here, because a departure
    that resolves to nothing removes a Mass from the calendar instead of adding a
    broken link to it.
    """
    problems: list[str] = []
    path = root / calendar / MASS_INDEX
    try:
        document = _read(path)
    except ValueError as error:
        return [str(error)]
    base_name = document.get(RECENSION_BASE)
    if not isinstance(base_name, str) or not base_name:
        return []
    if not (root / base_name / MASS_INDEX).is_file():
        return [
            f"{path}: {RECENSION_BASE} names calendar {base_name!r}, which this "
            f"repository has no {MASS_INDEX} for. A recension whose base does not "
            "exist serves nothing and says nothing."
        ]
    if base_name == calendar:
        return [f"{path}: {RECENSION_BASE} points at itself"]
    historical_acts = document.get(RECENSION_ACT)
    known_acts: set[str] = set()
    if not isinstance(historical_acts, list) or not historical_acts:
        problems.append(
            f"{path}: declares {RECENSION_BASE} without {RECENSION_ACT}. A recension "
            "must give a non-empty list of acts it stands before, because `text_from` records where "
            "text was transcribed and is not a claim about which book came first."
        )
    else:
        invalid_acts = [
            act
            for act in historical_acts
            if not isinstance(act, str) or not RECENSION_ID.fullmatch(act)
        ]
        if invalid_acts:
            problems.append(
                f"{path}: {RECENSION_ACT} entries must be act ids, got {invalid_acts!r}"
            )
        if len(historical_acts) != len(set(map(str, historical_acts))):
            problems.append(f"{path}: {RECENSION_ACT} repeats an act id")
        act_source = root.parent / "inventories" / RECENSION_ACT_INVENTORY
        try:
            known_acts = _act_ids(act_source)
        except ValueError as error:
            problems.append(f"{path}: cannot resolve {RECENSION_ACT}: {error}")
        else:
            for historical_act in historical_acts:
                if isinstance(historical_act, str) and historical_act not in known_acts:
                    problems.append(
                        f"{path}: {RECENSION_ACT} names unknown act {historical_act!r} in "
                        f"{act_source}"
                    )
    problems.extend(
        recension_coverage_problems(
            path,
            document,
            base_name,
            repository=_repository_for_calendar_root(root),
        )
    )
    try:
        base = load_document(root, base_name, effective=True, _chain=(calendar,))
    except (OSError, ValueError) as error:
        problems.append(f"{path}: cannot resolve {RECENSION_BASE}: {error}")
        return problems
    held = mass_index(base)
    seen: set[str] = set()
    for _, _, mass in departures_of(document):
        key = str(mass.get("key") or "")
        where = f"{path}: departure {key or '(no key)'!r}"
        if not key:
            problems.append(f"{where}: every departure needs the key it departs in")
            continue
        if key in seen:
            problems.append(f"{where}: stated twice; a departure has one row")
        seen.add(key)
        kind = mass.get(DEPARTURE)
        if kind not in DEPARTURE_KINDS:
            problems.append(
                f"{where}: {DEPARTURE} must be one of {', '.join(DEPARTURE_KINDS)}, "
                f"got {kind!r}"
            )
            continue
        if not str(mass.get(DEPARTURE_BASIS) or "").strip():
            problems.append(
                f"{where}: {kind} departure states no {DEPARTURE_BASIS}. A difference "
                "with no basis is a difference someone asserted."
            )
        departure_act = mass.get(DEPARTURE_ACT)
        if departure_act is not None:
            if not isinstance(departure_act, str) or not RECENSION_ID.fullmatch(departure_act):
                problems.append(
                    f"{where}: {DEPARTURE_ACT} is not an act id: {departure_act!r}"
                )
            elif departure_act not in known_acts:
                problems.append(
                    f"{where}: {DEPARTURE_ACT} names unknown act {departure_act!r}"
                )
        if kind in DEPARTURE_NEEDS_BASE and key not in held:
            problems.append(
                f"{where}: {kind} names a mass {base_name!r} does not hold. Only "
                "`added` may name a key the base has never had."
            )
        if kind == "added" and key in held:
            problems.append(
                f"{where}: added names a mass {base_name!r} already holds; that is "
                "`replaced`, not `added`."
            )
        found = mass.get(DEPARTURE_ALSO)
        if found is not None and not isinstance(found, list):
            problems.append(f"{where}: {DEPARTURE_ALSO} must be a list of departures")
            continue
        for row in found or []:
            if not isinstance(row, dict):
                problems.append(f"{where}: every {DEPARTURE_ALSO} entry is a mapping")
                continue
            secondary = row.get(DEPARTURE)
            if secondary not in DEPARTURE_KINDS:
                problems.append(
                    f"{where}: {DEPARTURE_ALSO} {DEPARTURE} must be one of "
                    f"{', '.join(DEPARTURE_KINDS)}, got {secondary!r}"
                )
            if secondary == kind:
                problems.append(
                    f"{where}: {DEPARTURE_ALSO} repeats the primary kind {kind!r}; "
                    "a second row saying the same thing is a restatement, not a "
                    "second departure"
                )
            if not str(row.get(DEPARTURE_BASIS) or "").strip():
                problems.append(
                    f"{where}: {DEPARTURE_ALSO} {secondary!r} states no "
                    f"{DEPARTURE_BASIS}; a secondary claim is held to the primary "
                    "one's standard"
                )
            secondary_act = row.get(DEPARTURE_ACT)
            if secondary_act is not None:
                if not isinstance(secondary_act, str) or not RECENSION_ID.fullmatch(secondary_act):
                    problems.append(
                        f"{where}: {DEPARTURE_ALSO} {DEPARTURE_ACT} is not an act id: "
                        f"{secondary_act!r}"
                    )
                elif secondary_act not in known_acts:
                    problems.append(
                        f"{where}: {DEPARTURE_ALSO} {DEPARTURE_ACT} names unknown act "
                        f"{secondary_act!r}"
                    )
    return problems


def mass_index(document: dict) -> dict[str, dict]:
    """Every mass in the file, keyed by its `key`, in section order.

    A reference resolves inside one calendar. Reaching across calendars is
    refused on purpose: the 1962 and postconciliar books print different
    prayers under the same names, and a pointer that crossed would be the
    cycle-letter import `guidance/propers-for-agents.md` already forbids.
    """
    out: dict[str, dict] = {}
    for _, body in sorted((document.get("sections") or {}).items()):
        if not isinstance(body, dict):
            continue
        for mass in body.get("masses") or []:
            if isinstance(mass, dict) and isinstance(mass.get("key"), str):
                out.setdefault(mass["key"], mass)
    return out


# ------------------------------------------------- appointed across a span
#
# The books appoint a text on a RANGE of days as readily as on one: the Sequence
# Victimae paschali laudes is said at every Mass from Easter Sunday to Saturday
# in albis, and Veni Sancte Spiritus at every Mass of the octave of Pentecost.
# `takes_from` already carries such a text without copying it, one proper at a
# time. What no file could say was that the twelve days are ONE appointment: the
# Easter span survived as an English sentence in a `notes` string that nothing
# reads and nothing checks, and the Pentecost span was written nowhere at all.
#
# So the span is stated once, in the calendar's `rubrics.yaml`, and the masses
# reference the text as they reference any other. This is the reader, and it is
# the only one: the gate joins these rows to the masses, and a renderer that
# wants to print "appointed daily within the octave" beside a Sequence reads the
# same rows rather than re-deriving the day list from twelve separate entries.
#
# A span states where the text is PRINTED and which masses it is appointed on;
# it never carries the text. The entries are held to their own closed field list
# for the reason `PROPER_FIELDS` is closed in `check-calendar-masses`: a schema
# silent about unrecognised keys turns a typo into a rule nobody applies.
APPOINTED_ACROSS = "appointed_across"
SPAN_FIELDS = frozenset(
    {"id", "label", "prints", "keys", "before", "stated", "locus", "latin", "note"}
)
# Where the text is written out, once: a mass key in the same file and the name
# of one of its propers. Every mass in `keys` takes that proper by reference.
SPAN_PRINTS = "prints"
SPAN_PRINTS_FIELDS = frozenset({"mass", "proper"})
# `stated` is whether this repository has READ the rubric that appoints the
# span, and `locus` is where it read it. They are two fields rather than one
# because a span whose day list this repository is confident of, and whose
# printed rubric it has never seen, is the ordinary case here and must be able
# to say so: `stated: false` with `locus: null` is that sentence. Inventing a
# plausible citation instead would put a fabricated authority behind a real
# reading, which is worse than the missing one.
SPAN_STATED = "stated"
SPAN_LOCUS = "locus"


def spans_of(document: dict) -> list[dict]:
    """Every span a calendar's rubrics state, as written.

    Raw rows, as `departures_of` returns raw masses: the shape is validated by
    the gate that reports on it, so a malformed row is a complaint and not an
    exception thrown out of a reader.
    """
    found = document.get(APPOINTED_ACROSS)
    if not isinstance(found, list):
        return []
    return [row for row in found if isinstance(row, dict)]


def reference_of(node: object) -> dict | None:
    """The `takes_from` mapping a mass or proper carries, if it carries one."""
    if not isinstance(node, dict):
        return None
    found = node.get(TAKES_FROM)
    return found if isinstance(found, dict) else None


def validate_ordinary_disposition(value: object) -> dict:
    """Return one exact row disposition, or refuse a lossy/ambiguous shape."""

    if not isinstance(value, dict):
        raise ValueError(f"{ORDINARY_DISPOSITION} must be a mapping")
    kind = value.get("kind")
    if kind not in ORDINARY_DISPOSITION_KINDS:
        raise ValueError(
            f"{ORDINARY_DISPOSITION}.kind must be one of "
            f"{sorted(ORDINARY_DISPOSITION_KINDS)}, got {kind!r}"
        )
    fields = (ORDINARY_ALTERNATIVE_FIELDS if kind == "alternative" else
              (frozenset({"kind", "group", "basis", "when"}) if kind == "conditional" else ORDINARY_UNPLACED_FIELDS))
    allowed = fields | ({"anchor", "when", "seat", "omission_option"} if kind == "alternative" else set())
    unknown = sorted(str(field) for field in set(value) - allowed)
    missing = sorted(str(field) for field in fields - set(value))
    if unknown:
        raise ValueError(
            f"{ORDINARY_DISPOSITION} {kind!r} carries unknown field(s) "
            + ", ".join(unknown)
        )
    if missing:
        raise ValueError(
            f"{ORDINARY_DISPOSITION} {kind!r} is missing field(s) "
            + ", ".join(missing)
        )
    for field in ("group", "option") if kind == "alternative" else ("group",):
        held = value.get(field)
        if not isinstance(held, str) or not ORDINARY_DISPOSITION_ID.fullmatch(held):
            raise ValueError(
                f"{ORDINARY_DISPOSITION}.{field} must be a nonempty lowercase "
                f"kebab-case string, got {held!r}"
            )
    basis = value.get("basis")
    if not isinstance(basis, str) or not basis.strip():
        raise ValueError(f"{ORDINARY_DISPOSITION}.basis must be a nonempty string")
    if "omission_option" in value:
        omission = value["omission_option"]
        if (not isinstance(omission, str) or not ORDINARY_DISPOSITION_ID.fullmatch(omission)
                or omission == value["option"] or {"when", "anchor", "seat"}.intersection(value)):
            raise ValueError("an optional Proper needs a distinct stable omission option and a single unqualified seat")
    if kind == "unplaced" and value.get("region") not in ORDINARY_UNPLACED_REGIONS:
        raise ValueError(
            f"{ORDINARY_DISPOSITION}.region must be one of "
            f"{sorted(ORDINARY_UNPLACED_REGIONS)}, got {value.get('region')!r}"
        )
    if "anchor" in value:
        validate_appointment_coordinate(value["anchor"])
    if "seat" in value:
        if "anchor" not in value:
            raise ValueError(f"{ORDINARY_DISPOSITION}.seat requires an anchored alternative")
        if value["seat"] != "reading-1":
            raise ValueError(f"{ORDINARY_DISPOSITION}.seat must be exactly 'reading-1'")
    if "when" in value:
        validate_appointment_when(value["when"])
    # Source validation and resolution retain the exact authored evidence.
    # The public producer separately withholds protected study prose.
    return dict(value)


def ordinary_disposition_group_problems(
    key: str,
    entries: list[tuple[str, dict, dict | None]],
) -> list[str]:
    """Validate alternative groups over each resolved source formulary.

    Validation after reference resolution makes the rule self-cleaning: a
    removed option turns its former group into a singleton and a newly added
    row is not silently swept into a choice by its display name.
    """

    problems: list[str] = []
    alternatives: dict[tuple[str, str], list[dict]] = {}
    unplaced: dict[tuple[str, str], list[dict]] = {}
    conditionals: dict[tuple[str, str], list[dict]] = {}
    member_rows: dict[tuple[str, str], list[dict]] = {}
    for form, proper, _ in entries:
        if ORDINARY_DISPOSITION not in proper:
            continue
        name = str(proper.get("name") or "")
        where = (
            f"mass {key}"
            + (f" form {form!r}" if form else "")
            + f" proper {name!r}: {ORDINARY_DISPOSITION}"
        )
        try:
            disposition = validate_ordinary_disposition(
                proper[ORDINARY_DISPOSITION]
            )
        except ValueError as error:
            problems.append(f"{where}: {error}")
            continue
        identity = (form, disposition["group"])
        member_rows.setdefault(identity, []).append(proper)
        if disposition["kind"] == "alternative":
            alternatives.setdefault(identity, []).append(disposition)
        elif disposition["kind"] == "unplaced":
            unplaced.setdefault(identity, []).append(disposition)
        else:
            conditionals.setdefault(identity, []).append(disposition)

    for (form, group), members in alternatives.items():
        where = f"mass {key}" + (f" form {form!r}" if form else "")
        if (form, group) in unplaced or (form, group) in conditionals:
            problems.append(
                f"{where}: {ORDINARY_DISPOSITION} group {group!r} mixes "
                "alternative and unplaced rows"
            )
        options = {str(member["option"]) for member in members}
        omissions = {member["omission_option"] for member in members if "omission_option" in member}
        if omissions and (len(members) != 1 or omissions.intersection(options)):
            problems.append(f"{where}: an omitted Proper option needs exactly one independently optional row")
        if len(options | omissions) < 2:
            problems.append(
                f"{where}: alternative {ORDINARY_DISPOSITION} group {group!r} "
                "must retain at least two distinct options"
            )
        bases = {str(member["basis"]) for member in members}
        if len(bases) != 1:
            problems.append(
                f"{where}: alternative {ORDINARY_DISPOSITION} group {group!r} "
                "must carry one identical basis on every member"
            )
        seats = [("seat" in member, member.get("seat")) for member in members]
        if any(seat != seats[0] for seat in seats):
            problems.append(f"{where}: alternative group {group!r} must carry one identical seat presence and value on every member")
        anchors = [member.get("anchor") for member in members]
        if any(anchor is not None for anchor in anchors):
            if any(anchor is None or anchor != anchors[0] for anchor in anchors):
                problems.append(f"{where}: anchored alternative group {group!r} must carry one identical anchor")
            elif sum(getattr(row, "appointment_identity", None) == anchors[0]
                     for row in member_rows[(form, group)]) != 1:
                problems.append(f"{where}: anchored alternative group {group!r} anchor must be one exact member")
            owners = {((getattr(row, "appointment_identity", None) or {}).get("mass"),
                       (getattr(row, "appointment_identity", None) or {}).get("form_id"))
                      for row in member_rows[(form, group)]}
            if len(owners) != 1 or (None, None) in owners:
                problems.append(f"{where}: anchored alternative group {group!r} mixes source owners")
        for option in options:
            whens = [member.get("when") for member in members if member["option"] == option]
            if any(when != whens[0] for when in whens):
                problems.append(f"{where}: alternative option {option!r} must carry one identical when")
        if any("when" in member for member in members) and any("when" not in member for member in members):
            problems.append(f"{where}: conditional alternatives must disposition applicability for every option")
    for (form, group), members in conditionals.items():
        if ((form, group) in alternatives or (form, group) in unplaced
                or any(member["basis"] != members[0]["basis"] or member["when"] != members[0]["when"] for member in members)):
            problems.append(f"mass {key}: conditional group {group!r} must have one kind, basis and when")
        owners = {((getattr(row, "appointment_identity", None) or {}).get("mass"), (getattr(row, "appointment_identity", None) or {}).get("form_id")) for row in member_rows[(form, group)]}
        if len(owners) != 1 or (None, None) in owners:
            problems.append(f"mass {key}: conditional group {group!r} mixes source owners")
    for (form, group), members in unplaced.items():
        where = f"mass {key}" + (f" form {form!r}" if form else "")
        bases = {str(member["basis"]) for member in members}
        if len(bases) != 1:
            problems.append(
                f"{where}: unplaced {ORDINARY_DISPOSITION} group {group!r} "
                "must carry one identical basis on every member"
            )
        regions = {str(member["region"]) for member in members}
        if len(regions) != 1:
            problems.append(
                f"{where}: unplaced {ORDINARY_DISPOSITION} group {group!r} "
                "must carry one identical region on every member"
            )
    return problems


def ordinary_disposition_source_problems(
    key: str,
    form: str,
    propers: list[dict],
) -> list[str]:
    """Validate source-local group runs and out-of-frame boundaries."""

    entries = [(form, proper, None) for proper in propers]
    problems = ordinary_disposition_group_problems(key, entries)
    groups: dict[tuple[str, str], list[int]] = {}
    options: dict[tuple[str, str], list[int]] = {}
    before: list[int] = []
    after: list[int] = []
    for index, proper in enumerate(propers):
        if ORDINARY_DISPOSITION not in proper:
            continue
        try:
            disposition = validate_ordinary_disposition(
                proper[ORDINARY_DISPOSITION]
            )
        except ValueError:
            # The exact-shape problem is already reported by the shared group
            # walk; boundary checks cannot safely interpret a malformed row.
            continue
        kind = str(disposition["kind"])
        group = str(disposition["group"])
        if kind == "conditional" or (kind == "alternative" and "anchor" in disposition):
            continue
        groups.setdefault((kind, group), []).append(index)
        if kind == "alternative":
            options.setdefault((group, str(disposition["option"])), []).append(index)
        elif disposition["region"] == "before-frame":
            before.append(index)
        else:
            after.append(index)

    where = f"mass {key}" + (f" form {form!r}" if form else "")
    for (kind, group), positions in groups.items():
        if positions != list(range(positions[0], positions[-1] + 1)):
            problems.append(
                f"{where}: {kind} {ORDINARY_DISPOSITION} group {group!r} "
                "must occupy one contiguous source-order run"
            )
    for (group, option), positions in options.items():
        if positions != list(range(positions[0], positions[-1] + 1)):
            problems.append(
                f"{where}: alternative {ORDINARY_DISPOSITION} group {group!r} "
                f"option {option!r} must occupy one contiguous source-order bundle"
            )
    if before and before != list(range(0, before[-1] + 1)):
        problems.append(
            f"{where}: before-frame {ORDINARY_DISPOSITION} rows must be an exact "
            "source-order prefix"
        )
    if after and after != list(range(after[0], len(propers))):
        problems.append(
            f"{where}: after-frame {ORDINARY_DISPOSITION} rows must be an exact "
            "source-order suffix"
        )
    return problems


def _form_propers(mass: dict, form: str) -> tuple[list[dict], str | None]:
    """The propers of one form of a mass, or of the mass itself when `form` is empty."""
    forms = mass.get("forms")
    if isinstance(forms, list) and forms:
        if not form:
            names = ", ".join(str(f.get("name")) for f in forms if isinstance(f, dict))
            return [], f"names a mass printed in forms ({names}) without saying which"
        for body in forms:
            if isinstance(body, dict) and str(body.get("name")) == form:
                return [p for p in (body.get("propers") or []) if isinstance(p, dict)], None
        return [], f"names form {form!r}, which that mass does not print"
    if form:
        return [], f"names form {form!r} of a mass printed in no forms"
    return [p for p in (mass.get("propers") or []) if isinstance(p, dict)], None


def resolve_propers(
    document: dict,
    mass: dict,
    chain: tuple[str, ...] = (),
    *,
    appointments: bool = False,
    masses: dict[str, dict] | None = None,
) -> tuple[list[tuple[str, dict, dict | None]], list[str]]:
    """A mass's propers as appointed, following every `takes_from` to its text.

    Returns `(entries, problems)`; each entry is `(form label, proper,
    provenance)`, and `provenance` is `None` for a proper the mass prints
    itself or `{"mass", "form", "proper", "citation"}` for one it takes from
    elsewhere. Nothing is copied into the file: this is the single derivation,
    and both the validator and the browser's structure read it from here.

    A mass carrying `takes_from` starts from the referenced formulary and then
    applies its own `propers` as replacements matched on `name` — which is how
    a third-class saint says "the Mass of the Common, but this Collect".
    A local proper whose name the referenced formulary does not print is
    appended in the order given, because the Missal does add a slot the Common
    lacks and dropping it silently would be worse than an odd position.
    """
    key = str(mass.get("key") or "")
    problems: list[str] = []
    if masses is None:
        masses = mass_index(document)
    raw_local_propers = [
        proper
        for proper in (mass.get("propers") or [])
        if isinstance(proper, dict)
    ]
    reference = reference_of(mass)
    replacement_groups = (reference or {}).get("appointment_overrides")
    required = []
    if replacement_groups is not None:
        try:
            validate_appointment_overrides(replacement_groups)
            required = [coordinate for replacement in replacement_groups for coordinate in replacement["by"]]
        except ValueError as error:
            return [], [f"mass {key}: {error}"]
    try:
        local_propers = _appointment_rows(mass, "", raw_local_propers, required)
    except ValueError as error:
        return [], [f"mass {key}: {error}"]
    problems.extend(ordinary_disposition_source_problems(key, "", local_propers))
    appointed_forms = []
    for form in mass.get("forms") or []:
        if not isinstance(form, dict):
            continue
        label = str(form.get("name") or "form")
        try:
            form_propers = _appointment_rows(mass, label, [proper for proper in form.get("propers") or [] if isinstance(proper, dict)])
        except ValueError as error:
            problems.append(f"mass {key}: {error}")
            continue
        appointed_forms.append((label, form_propers))
        problems.extend(
            ordinary_disposition_source_problems(key, label, form_propers)
        )
    if reference is None:
        base: list[tuple[str, dict, dict | None]] = [
            ("", proper, None)
            for proper in local_propers
        ]
        for label, form_propers in appointed_forms:
            base.extend(
                (label, proper, None)
                for proper in form_propers
            )
    else:
        overrides = local_propers
        local_override_families = common_set_local_override_families(mass, overrides)
        base, common_families, reference_problems = _resolve_reference(
            document, mass, reference, chain, local_override_families, masses=masses
        )
        problems.extend(reference_problems)
        try:
            base, overrides = _apply_appointment_overrides(base, overrides, replacement_groups or [])
        except ValueError as error:
            return [], [*problems, f"mass {key}: {error}"]
        base = _apply_overrides(base, overrides, common_families)
        # A dated Mass may appoint the Common except for an own Collect family
        # whose wording is unavailable. Apply local overrides first, then
        # remove only inherited members of that family: a local non-Collect
        # override keeps both its printed position and its own provenance.
        status = mass.get("text_status")
        if (
            isinstance(status, dict)
            and status.get("state") == "unavailable"
            and status.get("scope") == "proper-collect"
        ):
            base = [
                entry
                for entry in base
                if not (
                    str(entry[1].get("name") or "").split(" (", 1)[0] == "Collect"
                    and entry[2] is not None
                )
            ]
    resolved: list[tuple[str, dict, dict | None]] = []
    for label, proper, provenance in base:
        inner = reference_of(proper)
        if inner is None:
            resolved.append((label, proper, provenance))
            continue
        taken, terminal, trouble = _resolve_proper(
            document, key, proper, inner, chain, source_form=label, masses=masses
        )
        problems.extend(trouble)
        if taken is not None:
            source = terminal or _provenance(inner, proper)
            if "latin_ending" in inner:
                if (inner["latin_ending"] != "omit-final-alleluia"
                        or not str(inner.get("citation") or "").strip()
                        or taken.get("name") != "Sequence"
                        or not re.search(r" Amen\. Allel[uú][ij]a\.\s*\Z", str(taken.get("text") or ""))):
                    problems.append(f"mass {key}: a Latin Sequence ending requires the cited Amen. Alleluia. source")
                    continue
                if document.get("calendar") == "roman-1962":
                    source = {**source, "latin_ending": inner["latin_ending"], "citation": inner["citation"]}
            resolved.append((label, taken, source))
    if not chain and isinstance(reference, _AttestedCommonChants):
        projected = []
        for label, proper, donor in resolved:
            appointment = reference.appointments.get(proper.get("name"))
            if appointment and donor and donor.get("mass") == appointment[2]:
                coord, rule, _ = appointment
                proper = _AppointmentProper(dict(proper, ordinary_disposition=rule), coord,
                                            getattr(proper, "source_proper", proper))
            projected.append((label, proper, donor))
        resolved = projected
    problems.extend(ordinary_disposition_group_problems(key, resolved))
    problems.extend(_appointment_contract_problems(document, key, resolved, masses=masses))
    problems.extend(_proper_source_path_problems(document, mass, resolved))
    if appointments:
        resolved = [(label, _public_appointment_proper(proper), provenance) for label, proper, provenance in resolved]
    return resolved, problems


def _appoint_resolved_proper(found: dict, wrapper: dict, wanted: str) -> dict:
    """Borrow target wording while retaining appointment-local structure."""

    if (_new_appointment(found) or getattr(found, "appointment_replacement", None) is not None
            or getattr(found, APPOINTMENT_APPLICABILITY, None) is not None
            or getattr(found, SOURCE_PATH_RELATION, None) is not None):
        wording = dict(found)
        if (_new_appointment(found) or getattr(found, "appointment_replacement", None) is not None
                or getattr(found, APPOINTMENT_APPLICABILITY, None) is not None):
            wording.pop(ORDINARY_DISPOSITION, None)
        found = _AppointmentProper(wording, None, getattr(found, "source_proper", found))
    local_name = str(wrapper.get("name") or "")
    if (local_name == wanted and ORDINARY_DISPOSITION not in wrapper and not hasattr(wrapper, "appointment_identity")
            and getattr(wrapper, APPOINTMENT_APPLICABILITY, None) is None):
        return found
    appointed = dict(found)
    if local_name != wanted:
        appointed["name"] = local_name
    if ORDINARY_DISPOSITION in wrapper:
        appointed[ORDINARY_DISPOSITION] = wrapper[ORDINARY_DISPOSITION]
    identity = getattr(wrapper, "appointment_identity", None) or getattr(found, "appointment_identity", None)
    # A display-name or disposition wrapper still owns no new wording. Keep
    # the selected source object even where it has no appointment metadata;
    # otherwise repeated source names lose their exact occurrence here.
    return _AppointmentProper(appointed, identity, getattr(found, "source_proper", found), getattr(wrapper, "appointment_replacement", None) or getattr(found, "appointment_replacement", None), getattr(wrapper, APPOINTMENT_APPLICABILITY, None), getattr(wrapper, SOURCE_PATH_RELATION, None))


def _public_appointment_proper(proper: dict) -> dict:
    identity = getattr(proper, "appointment_identity", None)
    applicability = getattr(proper, APPOINTMENT_APPLICABILITY, None)
    if identity is None and applicability is None:
        return proper
    projected = _AppointmentProper(proper, identity, getattr(proper, "source_proper", proper))
    if identity is not None:
        projected["appointment_identity"] = validate_appointment_coordinate(identity)
    if applicability is not None:
        projected[APPOINTMENT_APPLICABILITY] = validate_appointment_applicability(applicability)
    relation = getattr(proper, SOURCE_PATH_RELATION, None)
    if relation is not None:
        projected[SOURCE_PATH_RELATION] = validate_source_path_relation(relation)
    if getattr(proper, "appointment_replacement", None) is not None:
        projected["appointment_replacement"] = validate_appointment_replacement(proper.appointment_replacement)
    return projected


def _apply_appointment_overrides(base, local, replacements):
    """Replace an explicitly owned group at its exact source anchor, once."""
    groups = {}
    for index, (_, proper, _) in enumerate(base):
        disposition = proper.get(ORDINARY_DISPOSITION)
        identity = getattr(proper, "appointment_identity", None)
        if not identity or not _new_appointment(proper):
            continue
        selector = (identity["mass"], identity["form_id"], disposition["group"])
        groups.setdefault(selector, []).append(index)
    selected = {(item["mass"], item["form_id"], item["group"]) for item in replacements}
    for selector, indices in groups.items():
        names = {base[index][1]["name"] for index in indices}
        if selector not in selected and any(proper.get("name") in names for proper in local):
            raise ValueError("local override collides with a source appointment group; explicit appointment_overrides is required")
    remove = set()
    insert = {}
    used_local = set()
    for replacement in replacements:
        selector = (replacement["mass"], replacement["form_id"], replacement["group"])
        indices = groups.get(selector)
        if not indices:
            raise ValueError("appointment override names no inherited source group")
        disposition = base[indices[0]][1][ORDINARY_DISPOSITION]
        if disposition["kind"] == "conditional" and len(indices) != 1:
            raise ValueError("conditional appointment override requires one exact singleton anchor")
        anchor = disposition.get("anchor") or getattr(base[indices[0]][1], "appointment_identity")
        anchors = [index for index in indices if getattr(base[index][1], "appointment_identity", None) == anchor]
        if len(anchors) != 1:
            raise ValueError("appointment override group has no exact inherited anchor")
        chosen = []
        positions = []
        for coordinate in replacement["by"]:
            matches = [(i, p) for i, p in enumerate(local) if getattr(p, "appointment_identity", None) == coordinate]
            if len(matches) != 1 or matches[0][0] in used_local:
                raise ValueError("appointment override by must name each exact local source row once")
            index, proper = matches[0]
            used_local.add(index)
            positions.append(index)
            metadata = {"source_group": {"mass": selector[0], "form_id": selector[1], "id": selector[2]}, "anchor": anchor, "basis": replacement["basis"]}
            validate_appointment_replacement(metadata)
            chosen.append((base[anchors[0]][0], _AppointmentProper(proper, proper.appointment_identity, replacement=metadata), None))
        if positions != sorted(positions):
            raise ValueError("appointment override by must retain local source order")
        remove.update(indices)
        insert[anchors[0]] = chosen
    chosen_names = {entry[1]["name"] for entries in insert.values() for entry in entries}
    if any(proper.get("name") in chosen_names for i, proper in enumerate(local) if i not in used_local):
        raise ValueError("appointment override replacement collides with another local source row")
    result = []
    for index, entry in enumerate(base):
        result.extend(insert.get(index, []))
        if index not in remove:
            result.append(entry)
    return result, [proper for i, proper in enumerate(local) if i not in used_local]


def _provenance(reference: dict, proper: dict) -> dict:
    return {
        "mass": str(reference.get("mass") or ""),
        "form": str(reference.get("form") or ""),
        "proper": str(reference.get("proper") or proper.get("name") or ""),
        "citation": str(reference.get("citation") or ""),
    }


def _apply_overrides(
    base: list[tuple[str, dict, dict | None]],
    overrides: list[dict],
    family_overrides: set[str] | None = None,
) -> list[tuple[str, dict, dict | None]]:
    family_overrides = family_overrides or set()
    by_name = {str(p.get("name")): p for p in overrides}
    by_family = {
        proper_family(str(proper.get("name") or "")): proper
        for proper in overrides
        if proper_family(str(proper.get("name") or "")) in family_overrides
    }
    used: set[str] = set()
    used_families: set[str] = set()
    out: list[tuple[str, dict, dict | None]] = []

    def appointed_replacement(replacement: dict, inherited: dict) -> dict:
        # A local override replaces the target's wording at the same appointed
        # slot. Structural disposition belongs to that appointment and survives
        # unless the local row explicitly supplies its own exact disposition.
        if (
            ORDINARY_DISPOSITION in inherited
            and ORDINARY_DISPOSITION not in replacement
        ):
            appointed = {
                **replacement,
                ORDINARY_DISPOSITION: inherited[ORDINARY_DISPOSITION],
            }
            if hasattr(replacement, "appointment_identity"):
                return _AppointmentProper(appointed, replacement.appointment_identity, replacement.source_proper, replacement.appointment_replacement, getattr(replacement, APPOINTMENT_APPLICABILITY, None), getattr(replacement, SOURCE_PATH_RELATION, None))
            return appointed
        return replacement

    for label, proper, provenance in base:
        name = str(proper.get("name"))
        family = proper_family(name)
        if family in by_family:
            if family in used_families:
                continue
            replacement = by_family[family]
            replacement_name = str(replacement.get("name") or "")
            used.add(replacement_name)
            used_families.add(family)
            out.append((label, appointed_replacement(replacement, proper), None))
        elif name in by_name:
            used.add(name)
            out.append(
                (label, appointed_replacement(by_name[name], proper), None)
            )
        else:
            out.append((label, proper, provenance))
    for proper in overrides:
        if str(proper.get("name")) not in used:
            out.append(("", proper, None))
    return out


def proper_family(name: str) -> str:
    """The stable Proper slot governed by a qualified Common-set member."""

    return name.split(" (", 1)[0]


def common_set_local_override_families(
    mass: dict, local_propers: list[dict] | None = None
) -> set[str]:
    """Families left for ordinary overrides after exact replacements consume rows."""
    replacements = (reference_of(mass) or {}).get("appointment_overrides")
    required = []
    if replacements is not None:
        validate_appointment_overrides(replacements)
        required = [coordinate for replacement in replacements for coordinate in replacement["by"]]
    if local_propers is None:
        raw = [proper for proper in (mass.get("propers") or []) if isinstance(proper, dict)]
        local_propers = _appointment_rows(mass, "", raw, required) if required else raw
    return {
        proper_family(str(proper.get("name") or ""))
        for proper in local_propers
        if getattr(proper, "appointment_identity", None) not in required
    }


def common_set_families_locally_overridden(
    group: object, local_override_families: set[str]
) -> bool:
    """An omitted choice is harmless only when no declared family is borrowed."""
    families = group.get("families") if isinstance(group, dict) else None
    return (
        isinstance(families, list)
        and bool(families)
        and all(isinstance(family, str) and bool(family) for family in families)
        and len(set(families)) == len(families)
        and set(families) <= local_override_families
    )


def _common_set_propers(
    target: dict,
    reference: dict,
    where: str,
    local_override_families: set[str],
) -> tuple[list[dict], set[str], list[str]]:
    """Filter one Common formulary to its selected, or safely unresolved, sets.

    Common catalog entries remain a flat transcription of every printed
    alternative.  A whole-Mass reference must explicitly select one option or
    declare the choice unresolved, unless every family in that group is locally
    replaced.  No alternative Common wording is emitted for a wholly replaced
    or unresolved group.
    """

    propers = [p for p in (target.get("propers") or []) if isinstance(p, dict)]
    definitions = target.get(COMMON_SETS)
    selected_by_reference = reference.get(COMMON_SETS)
    if definitions is None:
        if selected_by_reference is not None:
            return (
                propers,
                set(),
                [
                    f"{where}: {TAKES_FROM}.{COMMON_SETS} selects a target that "
                    f"defines no {COMMON_SETS}"
                ],
            )
        return propers, set(), []
    if not isinstance(definitions, dict) or not definitions:
        return [], set(), [f"{where}: target {COMMON_SETS} must be a nonempty mapping"]

    selections = selected_by_reference if isinstance(selected_by_reference, dict) else {}
    problems: list[str] = []
    omitted = COMMON_SETS not in reference
    may_omit_group = omitted or bool(selections)
    if (not isinstance(selected_by_reference, dict) or not selections) and not (
        omitted and all(common_set_families_locally_overridden(group, local_override_families)
                        for group in definitions.values())
    ):
        problems.append(
            f"{where}: {TAKES_FROM} must disposition every target {COMMON_SETS} group"
        )
    selected_names: set[str] = set()
    grouped_names: set[str] = set()
    governed_families: set[str] = set()
    for group_id, group in definitions.items():
        group_where = f"{where}: {TAKES_FROM}.{COMMON_SETS}.{group_id}"
        if not isinstance(group, dict):
            problems.append(f"{group_where} targets a malformed group")
            continue
        families = group.get("families")
        if isinstance(families, list):
            governed_families.update(
                family for family in families if isinstance(family, str) and family
            )
        options = group.get("options")
        if not isinstance(options, dict):
            problems.append(f"{group_where} targets malformed options")
            continue
        group_names: set[str] = set()
        for members in options.values():
            if isinstance(members, list):
                group_names.update(
                    member for member in members if isinstance(member, str) and member
                )
        grouped_names.update(group_names)
        disposition = selections.get(group_id)
        if not isinstance(disposition, dict):
            if (group_id not in selections and may_omit_group
                    and common_set_families_locally_overridden(group, local_override_families)):
                # Retain exactly one positional source anchor per family. The
                # existing override pass consumes each before exposing a row;
                # this selects no Common option or Common wording.
                anchors: dict[str, str] = {}
                for proper in propers:
                    name = str(proper.get("name") or "")
                    family = proper_family(name)
                    if name in group_names and family in families:
                        anchors.setdefault(family, name)
                if set(anchors) == set(families):
                    selected_names.update(anchors.values())
                else:
                    problems.append(f"{group_where} lacks a source anchor for every locally overridden family")
                continue
            problems.append(f"{group_where} is not dispositioned")
            continue
        state = disposition.get("state")
        if state == "selected":
            option_id = disposition.get("option")
            members = options.get(option_id) if isinstance(option_id, str) else None
            if not isinstance(members, list):
                problems.append(f"{group_where} names unknown option {option_id!r}")
                continue
            selected_names.update(
                member for member in members if isinstance(member, str) and member
            )
        elif state == "unresolved":
            candidates = disposition.get("candidates")
            if not isinstance(candidates, list) or not candidates:
                problems.append(f"{group_where} unresolved candidates must be nonempty")
            elif any(
                not isinstance(candidate, str) or candidate not in options
                for candidate in candidates
            ):
                problems.append(f"{group_where} carries an unknown unresolved candidate")
            # A local oration remains appointed even when the inherited choice
            # is unresolved. Retain one source-order seat per locally replaced
            # family; `_apply_overrides` substitutes the local body before any
            # result is exposed, so no candidate Common wording escapes.
            seated: set[str] = set()
            for members in options.values():
                if not isinstance(members, list):
                    continue
                for member in members:
                    if not isinstance(member, str):
                        continue
                    family = proper_family(member)
                    if family in local_override_families and family not in seated:
                        selected_names.add(member)
                        seated.add(family)
            # Two printings of one prayer, for two places: the fuller one stands,
            # and its reader is told which words the place decides.
            shown = (group.get(PLACE_WORDS) or {}).get("shown")
            if shown in (candidates or []):
                selected_names.update(
                    member for member in options.get(shown) or [] if proper_family(member) not in seated)
        else:
            problems.append(f"{group_where}.state must be selected or unresolved")
    extra = sorted(set(selections) - set(definitions), key=str)
    if extra:
        problems.append(
            f"{where}: {TAKES_FROM}.{COMMON_SETS} carries unknown group(s) "
            + ", ".join(repr(group) for group in extra)
        )
    return (
        [
            proper
            for proper in propers
            if str(proper.get("name") or "") not in grouped_names
            or str(proper.get("name") or "") in selected_names
        ],
        governed_families,
        problems,
    )


def _resolve_reference(
    document: dict,
    mass: dict,
    reference: dict,
    chain: tuple[str, ...],
    local_override_families: set[str],
    *,
    masses: dict[str, dict] | None = None,
) -> tuple[list[tuple[str, dict, dict | None]], set[str], list[str]]:
    key = str(mass.get("key") or "")
    where = f"mass {key}"
    target_key = reference.get("mass")
    if not isinstance(target_key, str) or not target_key:
        return [], set(), [f"{where}: {TAKES_FROM} needs the key of the mass it takes from"]
    if target_key == key:
        return [], set(), [f"{where}: {TAKES_FROM} points at itself"]
    if target_key in chain:
        route = " -> ".join((*chain, key, target_key))
        return [], set(), [f"{where}: {TAKES_FROM} closes a cycle: {route}"]
    if masses is None:
        masses = mass_index(document)
    target = masses.get(target_key)
    if target is None:
        return [], set(), [f"{where}: {TAKES_FROM} names mass {target_key!r}, which this calendar has no entry for"]
    chosen_propers, common_families, set_problems = _common_set_propers(
        target, reference, where, local_override_families
    )
    form = str(reference.get("form") or "")
    if form or isinstance(target.get("forms"), list):
        if target.get(COMMON_SETS) is not None:
            return (
                [],
                common_families,
                [*set_problems, f"{where}: {TAKES_FROM}.{COMMON_SETS} cannot target forms"],
            )
        chosen, trouble = _form_propers(target, form)
        if trouble:
            return [], common_families, [f"{where}: {TAKES_FROM} {trouble}"]
        try:
            chosen = _appointment_rows(target, form, chosen)
        except ValueError as error:
            return [], common_families, [f"{where}: {error}"]
        provenance = {"mass": target_key, "form": form, "proper": "", "citation": str(reference.get("citation") or "")}
        return [("", p, dict(provenance, proper=str(p.get("name") or ""))) for p in chosen], common_families, set_problems
    filtered_target = dict(target)
    raw_target_propers = [proper for proper in target.get("propers") or [] if isinstance(proper, dict)]
    originals = {id(raw): appointed for raw, appointed in zip(raw_target_propers, _appointment_rows(target, "", raw_target_propers))}
    filtered_target["propers"] = [originals[id(proper)] for proper in chosen_propers]
    inherited, problems = resolve_propers(document, filtered_target, (*chain, key), masses=masses)
    problems = [*set_problems, *problems]
    citation = str(reference.get("citation") or "")
    # Where the text is PRINTED, not the first hop toward it.
    #
    # `target` may itself take a proper from a third mass, and this loop used to
    # throw the inner provenance away and name `target` regardless. The text was
    # right and the address was wrong, which is the quiet half of the failure:
    # `overlay_key` files a proper's translation under the mass that prints it,
    # so seven days -- Perpetua and Felicitas, Frances of Rome, Petronilla,
    # Elizabeth -- looked up their English at a Common that carries none, found
    # nothing, and rendered Latin while the terminal Common's English sat in the
    # ledger. Keeping the inner provenance makes the address follow the text.
    out = [
        (
            label,
            proper,
            inner
            or {
                "mass": target_key,
                "form": label,
                "proper": str(proper.get("name") or ""),
                "citation": citation,
            },
        )
        for label, proper, inner in inherited
    ]
    return out, common_families, problems


def _resolve_proper(
    document: dict,
    key: str,
    proper: dict,
    reference: dict,
    chain: tuple[str, ...],
    *,
    source_form: str = "",
    masses: dict[str, dict] | None = None,
) -> tuple[dict | None, dict | None, list[str]]:
    name = str(proper.get("name") or "")
    where = f"mass {key} proper {name!r}"
    target_key = reference.get("mass")
    if not isinstance(target_key, str) or not target_key:
        return None, None, [f"{where}: {TAKES_FROM} needs the key of the mass it takes from"]
    form = str(reference.get("form") or "")
    if masses is None:
        masses = mass_index(document)
    if target_key == key:
        # A book may print one proper once and direct a later sibling form back
        # to it. The explicit, different form is a complete target, not the
        # self-cycle made by a whole Mass pointing at itself. Keep this exception
        # narrow: only a directly printed target proper may cross the sibling
        # edge; same-form and chained sibling references remain refused.
        if not form or form == source_form:
            route = " -> ".join((*chain, key, target_key))
            return None, None, [f"{where}: {TAKES_FROM} closes a cycle: {route}"]
        target = masses.get(target_key)
        if target is None:  # Defensive: the referring mass came from this index.
            return None, None, [
                f"{where}: {TAKES_FROM} names mass {target_key!r}, which this calendar has no entry for"
            ]
        candidates, trouble = _form_propers(target, form)
        if trouble:
            return None, None, [f"{where}: {TAKES_FROM} {trouble}"]
        try:
            candidates = _appointment_rows(target, form, candidates)
        except ValueError as error:
            return None, None, [f"{where}: {error}"]
        wanted = str(reference.get("proper") or name)
        for found in candidates:
            if str(found.get("name")) != wanted:
                continue
            if reference_of(found) is not None:
                return None, None, [
                    f"{where}: {TAKES_FROM} names a sibling-form proper which itself takes from elsewhere"
                ]
            appointed = _appoint_resolved_proper(found, proper, wanted)
            return appointed, _provenance(reference, proper), []
        return None, None, [
            f"{where}: {TAKES_FROM} names proper {wanted!r} of form {form!r} of mass "
            f"{target_key!r}, which appoints no such proper"
        ]
    if target_key in chain:
        route = " -> ".join((*chain, key, target_key))
        return None, None, [f"{where}: {TAKES_FROM} closes a cycle: {route}"]
    target = masses.get(target_key)
    if target is None:
        return None, None, [
            f"{where}: {TAKES_FROM} names mass {target_key!r}, which this calendar has no entry for"
        ]
    wanted = str(reference.get("proper") or name)
    entries, problems = resolve_propers(document, target, (*chain, key), masses=masses)
    for label, found, terminal in entries:
        if str(found.get("name")) == wanted and (not form or label == form):
            # The reference names where the text is printed; the wrapper names
            # the slot as it is appointed here. Usually those names agree and
            # the target object can pass through unchanged. A qualified local
            # slot such as ``Collect (Item altera oratio)`` may deliberately
            # name the target's unqualified ``Collect``, however. Keep that
            # local display/slot identity while borrowing every other field
            # from the target. This is shallow on purpose: verses, cycles and
            # translations remain the target's objects rather than restated
            # content free to drift.
            return _appoint_resolved_proper(found, proper, wanted), terminal, problems
    where_form = f" of form {form!r}" if form else ""
    return None, None, [
        *problems,
        f"{where}: {TAKES_FROM} names proper {wanted!r}{where_form} of mass "
        f"{target_key!r}, which appoints no such proper",
    ]


def _latin_source_presentation(proper: dict) -> tuple[str, str]:
    """Keep a checked source quotation's qualification beside its words.

    Exact transcription establishes the wording of the named source, not its
    identity with the target Missal. The public ledger's note owns that
    distinction; do not invent a historical relation or print general Proper
    apparatus for every Latin body.
    """
    latin = proper.get("latin")
    if not proper.get("text") or not isinstance(latin, dict):
        return "", ""
    from _proper_qualified_latin import finite_postconciliar
    if finite_postconciliar.claims_public(latin):
        scope = finite_postconciliar.public_scope(latin)
        if (scope is None or not isinstance(proper.get("text"), str)
                or hashlib.sha256(proper["text"].encode("utf-8")).hexdigest() != scope["body_sha256"]):
            raise ValueError("source-based finite Latin reading lacks exact admission")
        note = "\n\n".join(dict.fromkeys([scope["note"], scope["notice"]]))
        return "Latin source: " + scope["source_date"], note
    provenance = latin.get("provenance")
    publication = latin.get("publication")
    if not (
        latin.get("withheld") is False
        and latin.get("state") != "unavailable"
        and isinstance(provenance, dict)
        and provenance.get("status") == "collated"
        and provenance.get("relationship") == "exact-transcription"
        and isinstance(publication, dict)
        and publication.get("status") == "permitted"
    ):
        return "", ""
    note = latin.get("note") or proper.get("notes")
    if not isinstance(note, str) or not note.strip():
        return "", ""
    source = provenance.get("source_date") or provenance.get("source_id")
    return (f"Latin source: {source}" if source else ""), note.strip()


def translation_note(translation: dict) -> str:
    """What a reader is told about one translation, as the site tells it.

    The witness's short note stands before its `caution`, which is the full
    record of its rights and sources; a remark on the wording follows either.
    """
    return "\n\n".join(
        part for part in (
            translation.get("public_note") or translation.get("caution"),
            translation.get("wording_note"),
        ) if isinstance(part, str) and part
    )


def texts_of(
    proper: dict, lang: str, witness: str | None = None
) -> list[tuple[str, str, str]]:
    """Which of a proper's texts to print, and under whose name.

    Latin is the tracked text; any other language is a carried translation.
    Where a proper holds two translations in the requested language, BOTH are
    returned and each is named. A terminal has no dropdown, and picking one
    silently would hide exactly what the reader asked to see: two witnesses to
    one prayer are worth showing precisely because they differ, and their
    disagreement is what caught 38 wrong orations in this corpus. `witness`
    narrows to one when that is what is wanted.

    Returns `(text, attribution, note)` triples; the attribution identifies a
    qualified Latin source or distinguishes multiple translations. It lives
    here rather than in `mass-propers` because two tools print a proper — that one and
    `mass-today --expanded` — and a second copy of this rule would be a second
    answer to "which text is this Mass said in".
    """
    if lang == "la":
        attribution, note = _latin_source_presentation(proper)
        return [(str(proper.get("text") or ""), attribution, note)]
    found = [
        translation
        for translation in proper.get("translations") or []
        if isinstance(translation, dict) and translation.get("lang") == lang
        and (witness is None or translation.get("source_id") == witness)
    ]
    if found:
        named = len(found) > 1
        return [
            (
                str(translation.get("text") or ""),
                (str(translation.get("source_label") or translation.get("source_id") or "")
                 if lang == "es" else str(translation.get("source_id") or "this project") if named else ""),
                translation_note(translation),
            )
            for translation in found
        ]
    if proper.get("text"):
        if lang == "es":
            return [("", "", "Texto del Misal no disponible en español.")]
        scope = f" from {witness}" if witness else ""
        # A proper nobody has reached and one deliberately left without English
        # print the same Latin, and only one of them is work outstanding. The
        # `untranslated` ledger records which is which and the reason; say so
        # rather than let a settled decision read as a gap. A record decides
        # only its own language: an English one says nothing about French.
        # The pre-typed shapes are read as `whole_unit_untranslated` in
        # `tools/mass-propers` reads them: a bare `True` names no language and
        # stands for the one asked about, and a lone mapping is one record.
        recorded = proper.get("untranslated")
        if isinstance(recorded, dict):
            recorded = [recorded]
        deliberate = recorded is True or any(
            isinstance(record, dict) and record.get("lang") == lang
            for record in recorded or []
        )
        if deliberate and not witness:
            note = f"no {lang} recorded, deliberately; see the untranslated ledger"
        else:
            note = f"no {lang} translation{scope} recorded; showing Latin"
        attribution, source_note = _latin_source_presentation(proper)
        if source_note:
            note += ". " + source_note
        return [(str(proper["text"]), attribution, note)]
    return []


def incipit_only_of(
    proper: dict, lang: str, witness: str | None = None
) -> dict[str, str] | None:
    """Return a cited scripture incipit as apparatus, never selected text.

    A chant's Latin incipit identifies its cited scripture proper and records
    only the opening words.  It is not a translation into the language the
    reader requested, and it is not the full Latin proper.  Keep that
    distinction in shared semantics so a terminal cannot turn an unlabelled
    incipit into an apparent English rendering merely by printing it below an
    English heading.

    This result concerns the proper body selected by :func:`texts_of`.
    Citation-backed scripture is a separate material layer: the Bible may
    resolve the reference while the liturgical identifier remains a Latin
    incipit.  A composed proper without a publishable body does *not* enter
    this path; its typed unavailable or untranslated record owns that absence.
    """
    incipit = str(proper.get("incipit") or "").strip()
    cited_scripture = (
        proper.get("source") == "scripture"
        and any(
            isinstance(verse, dict) and verse.get("ref")
            for verse in proper.get("verses") or []
        )
    )
    if (
        not cited_scripture
        or not incipit
        or any(text for text, _, _ in texts_of(proper, lang, witness))
    ):
        return None

    note = "Latin incipit only"
    if lang != "la":
        scope = f" from {witness}" if witness else ""
        note += f"; no {lang} rendering{scope} recorded"
    material = {
        "text": incipit,
        "language": "la",
        "extent": "incipit",
        "requested_language": lang,
        "note": note,
    }
    if witness:
        material["requested_witness"] = witness
    return material
