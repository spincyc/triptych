#!/usr/bin/env python3
"""Deterministic liturgical iCalendar (.ics) derivation and RFC 5545 emitter.

Single source of truth shared by `tools/calendar-ics` and `tools/public-alpha`.
All civil-date arithmetic is delegated to `tools/calendar-days` and all rubrical
precedence is delegated to `tools/calendar-rubrics` + `assembly-model.js`.
"""
from __future__ import annotations

import hashlib
import importlib.machinery
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import _calendars  # noqa: E402
import _calendar_ics_es as es  # noqa: E402
from _site_identity import SITE_NAME, SITE_ORIGIN  # noqa: E402

CALENDARS_DIR = ROOT / "src/sources/calendars"
COMPANIONS_DIR = ROOT / "src/sources/calendar-ics"
MODEL_PATH = ROOT / "src/web/browser/liturgy/assembly-model.js"

# Current year (2026) plus the next ten full civil years (2027-2036).
DEFAULT_FIRST_YEAR = 2026
DEFAULT_LAST_YEAR = 2036
LANGUAGES = ("en-US", "es-US")

# Deterministic DTSTAMP so identical canonical inputs always emit byte-identical .ics files.
DETERMINISTIC_DTSTAMP = "20261208T000000Z"

WEEKDAY_NAMES = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
)

SEASON_LABELS = {
    "advent": "Advent",
    "christmas": "Christmas Time",
    "christmastide": "Christmastide",
    "epiphanytide": "Epiphanytide",
    "septuagesima": "Septuagesima",
    "lent": "Lent",
    "passiontide": "Passiontide",
    "holy-week": "Holy Week",
    "triduum": "Sacred Paschal Triduum",
    "easter": "Easter Time",
    "paschaltide": "Paschaltide",
    "after-pentecost": "Time after Pentecost",
    "ordinary-time": "Ordinary Time",
    "solemnities-of-the-lord": "Solemnities of the Lord",
}

SEASON_TO_MEDITATION_GROUP = {
    "advent": "advent",
    "christmas": "christmas",
    "christmastide": "christmas",
    "epiphanytide": "epiphany",
    "septuagesima": "septuagesima",
    "lent": "lent",
    "passiontide": "passiontide",
    "holy-week": "passiontide",
    "triduum": "triduum",
    "easter": "easter",
    "paschaltide": "easter",
    "after-pentecost": "ordinary-time",
    "ordinary-time": "ordinary-time",
    "solemnities-of-the-lord": "christological",
}

VALID_KINDS = {"saint", "saints", "feast", "mystery"}
VALID_ROLES = {
    "Church Father",
    "Church Father and Doctor of the Church",
    "Doctor of the Church",
    "Monastic Father",
    "Saint",
    "Blessed",
    "Spiritual Author",
}
VALID_GROUPS = {
    "advent", "christmas", "epiphany", "septuagesima", "lent", "passiontide",
    "triduum", "easter", "ascension", "pentecost", "ordinary-time",
    "marian", "marian-joseph", "christological",
    "apostles-evangelists", "martyrs", "martyrs-popes", "doctors",
    "pastors-confessors", "monks-abbots", "virgins-martyrs", "virgins-religious",
    "holy-women", "angels", "dedication", "all-saints", "all-souls",
    "saints-john-baptist",
}

FORBIDDEN_PROSE_RE = re.compile(
    r"(?i)(load-bearing|burden-bearing|guardrail|tracked source|source library|"
    r"\bocr\b|artifact\.toml|src/sources/|/home/|\bformular(?:y|ies)\b|schema check|"
    r"later christians believed|legendary varnish|pious embroidery|"
    r"devotional reading might|from a modern perspective|in these pages|"
    r"governing thesis|key takeaway|prepared with ai|chatgpt|project gutenberg|"
    r"\bclaude\s+(?:ai|opus|sonnet|haiku|model|translation)\b)"
)

FORBIDDEN_CITATION_RE = re.compile(
    r"(?:\b(?:Vol|vol|Co|ed|Rev|trans|sel|ch|Vulg|St|Bl)\.|"
    r"\b(?:edited by edited by|revised by edited by|translated by at)\b|"
    r"\bS\.\s+(?:Luke|Matthew|Mark|John|Paul|Peter)\b|"
    r"§|Project Gutenberg)"
)

FORBIDDEN_BLURB_ABBREV_RE = re.compile(
    r"(?:\b(?:Matt|Col|Macc|St|Bl)\.|(?:\(|,\s*|\s)(?:c|d|r)\.\s+\d)"
)

FORBIDDEN_SOURCE_PATH_TOKENS = (
    "claude", "chatgpt", "sophia-scriptura", "lapide.org",
    "historical-christian-faith",
)

TERRITORIAL_AXES: dict[str, tuple[str, str]] = {
    "epiphany": ("epiphany-january-6", "epiphany-transferred-to-sunday"),
    "ascension": ("ascension-thursday", "ascension-transferred-to-sunday"),
    "corpus-christi": ("corpus-christi-thursday", "corpus-christi-transferred-to-sunday"),
}

IMPLIED_1962_COMMEMORATIONS: dict[str, dict[str, Any]] = {
    "implied:advent-feria-early": {
        "title": "Feria of Advent",
        "med_group": "advent",
        "subjects": [],
        "note": "Privileged commemoration of the Advent feria, made at both Low and Sung Mass (1962 General Rubrics, no. 109e).",
        "note_es": "Conmemoración privilegiada de la feria de Adviento en la Misa rezada y en la cantada (Rúbricas generales de 1962, n. 109e).",
    },
    "implied:advent-feria-late": {
        "title": "Greater Feria of Advent",
        "med_group": "advent",
        "subjects": [],
        "note": "Privileged commemoration of the Greater Feria of Advent, made at both Low and Sung Mass (1962 General Rubrics, no. 109d–e).",
        "note_es": "Conmemoración privilegiada de la feria mayor de Adviento en la Misa rezada y en la cantada (Rúbricas generales de 1962, n. 109d–e).",
    },
    "implied:christmas-octave-day": {
        "title": "Octave of the Nativity of the Lord",
        "med_group": "christmas",
        "subjects": ["nativity-of-the-lord"],
        "note": "Privileged commemoration of the Octave of the Nativity, made at both Low and Sung Mass (1962 General Rubrics, no. 109c).",
        "note_es": "Conmemoración privilegiada de la octava de Navidad en la Misa rezada y en la cantada (Rúbricas generales de 1962, n. 109c).",
    },
}

ENGLISH_TITLE_MARKERS = (
    " of ", " the ", " with ", " within ", " and ", " after ",
    "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
    "Vigil", "Mass", "Action", "Ascension", "Pentecost", "Easter", "Trinity",
    "Office", "Day", "day", "Rogation",
)

PC_SOLEMNITY_GREAT_DAYS = frozenset({
    "nativity",
    "epiphany",
    "ascension",
    "pentecost",
    "easter-sunday",
})

PC_WEEKDAY_CYCLE_RANKS = frozenset({
    "Weekday",
    "Privileged Weekday",
    "Obligatory Memorial",
    "Optional Memorial",
    "Lenten Commemoration",
})


@dataclass(frozen=True)
class CalendarProfile:
    id: str
    calendar: str
    label: str
    calname_suffix: str
    territory: tuple[str, ...]
    description: str
    language: str = "en-US"

    def route(self, year: int) -> str:
        prefix = "es/" if self.language == "es-US" else ""
        return f"{prefix}liturgy/calendars/{self.id}-{year}.ics"


PUBLISHED_PROFILES: tuple[CalendarProfile, ...] = (
    CalendarProfile(
        id="roman-1962",
        calendar="roman-1962",
        label="1962 Roman Missal (General Roman Calendar)",
        calname_suffix="General Roman Calendar",
        territory=(),
        description=(
            "General Roman Calendar following the Roman Missal, 1962 typical edition, "
            "keeping Epiphany on 6 January and Ascension and Corpus Christi on Thursday. "
            "Includes each day’s primary celebration, commemorations, additional Masses, "
            "saint biographical notes, and public-domain patristic and spiritual meditations."
        ),
    ),
    CalendarProfile(
        id="postconciliar-universal",
        calendar="postconciliar",
        label="Postconciliar Roman Missal — Universal Dates",
        calname_suffix="General Roman Calendar (Universal)",
        territory=(
            "epiphany-january-6",
            "ascension-thursday",
            "corpus-christi-thursday",
        ),
        description=(
            "General Roman Calendar following the Roman Missal, 2002 third typical edition "
            "(2008 emended reprint), keeping Epiphany on 6 January and Ascension and Corpus Christi "
            "on Thursday. Includes each day’s primary celebration, optional memorials, Lenten "
            "commemorations, additional Masses, saint biographical notes, and public-domain meditations."
        ),
    ),
    CalendarProfile(
        id="postconciliar-sunday-transfers",
        calendar="postconciliar",
        label="Postconciliar Roman Missal — Sunday Transfers",
        calname_suffix="General Roman Calendar (Sunday Transfers)",
        territory=(
            "epiphany-transferred-to-sunday",
            "ascension-transferred-to-sunday",
            "corpus-christi-transferred-to-sunday",
        ),
        description=(
            "General Roman Calendar following the Roman Missal, 2002 third typical edition "
            "(2008 emended reprint), transferring Epiphany, Ascension, and Corpus Christi to Sunday "
            "(as observed in most United States dioceses). Includes each day’s primary celebration, "
            "optional memorials, Lenten commemorations, additional Masses, saint biographical notes, "
            "and public-domain meditations."
        ),
    ),
)

PROFILES_BY_ID: dict[str, CalendarProfile] = {p.id: p for p in PUBLISHED_PROFILES}


def profiles_for(language: str = "en-US") -> tuple[CalendarProfile, ...]:
    if language == "es-US":
        return tuple(es.profile_in_spanish(p) for p in PUBLISHED_PROFILES)
    if language != "en-US":
        raise CalendarIcsError(f"unsupported calendar language: {language}")
    return PUBLISHED_PROFILES

CALENDAR_RIGHTS_NOTICE = (
    " Computed finding aid for the General Roman Calendar; verify local celebrations against "
    "a competent annual Ordo. Biographical notes are licensed CC BY 4.0 (Triptych); "
    "historical quotations from the Church Fathers, saints, and spiritual authors remain "
    "in the public domain."
)


class CalendarIcsError(RuntimeError):
    """Raised when calendar-ics inputs, validation, or derivation fail closed."""


# --------------------------------------------------------------- tool loaders


@lru_cache(maxsize=4)
def _load_tool_module(name: str) -> Any:
    path = ROOT / "tools" / name
    if not path.is_file():
        raise CalendarIcsError(f"missing required tool: {path}")
    loader = importlib.machinery.SourceFileLoader(f"_triptych_tool_{name.replace('-', '_')}", str(path))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    if spec is None:
        raise CalendarIcsError(f"cannot load tool spec: {path}")
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


# --------------------------------------------------------- companion loading


def _normalize_for_match(text: str) -> str:
    t = re.sub(r"-\s*\n\s*", "", text)
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    t = re.sub(r"[^a-z0-9]+", " ", t.lower())
    return " ".join(t.split())


def companion_source_paths(repo_root: Path = ROOT) -> list[str]:
    """Return every rendered canonical companion YAML file relative to repo_root."""
    base = repo_root / "src/sources/calendar-ics"
    if not base.is_dir():
        return []
    paths: list[str] = []
    for candidate in sorted(base.rglob("*.yaml")):
        if candidate.is_file():
            paths.append(candidate.relative_to(repo_root).as_posix())
    return paths


def _spanish_subjects(base: Path, subjects: dict, links: dict) -> tuple[dict, dict]:
    """Share subject IDs, sources and feast bindings. Require all translated fields."""
    translated = {}
    for path in sorted((base / "subjects").glob("*.yaml")):
        doc = yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
        if doc.get("schema") != "triptych-calendar-ics-subjects-es-US/v1":
            raise CalendarIcsError(f"{path.name}: invalid Spanish subject schema")
        for sid, fields in doc["subjects"].items():
            if sid in translated or sid not in subjects:
                raise CalendarIcsError(f"{path.name}: duplicate or unknown Spanish subject {sid}")
            if set(fields) != {"title", "dates", "blurb"} or not all(
                isinstance(s, str) and s.strip() for s in fields.values()
            ):
                raise CalendarIcsError(f"{path.name}: incomplete Spanish subject {sid}")
            if not 30 <= len(fields["blurb"].split()) <= 125 or FORBIDDEN_PROSE_RE.search(fields["blurb"]):
                raise CalendarIcsError(f"{path.name}: invalid Spanish biography {sid}")
            translated[sid] = {**subjects[sid], **fields}
    if translated.keys() != subjects.keys():
        raise CalendarIcsError(f"missing Spanish subjects: {sorted(subjects.keys() - translated.keys())}")
    titles = yaml.load((base / "titles.yaml").read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
    if titles.pop("schema", None) != "triptych-calendar-ics-titles-es-US/v1":
        raise CalendarIcsError("invalid Spanish calendar title schema")
    for cal in ("roman-1962", "postconciliar"):
        unknown = titles[cal].keys() - links[cal].keys()
        if unknown:
            raise CalendarIcsError(f"{cal}: unknown Spanish title keys {sorted(unknown)}")
        for key, link in links[cal].items():
            ids = link["subjects"]
            if len(ids) == 1:
                titles[cal].setdefault(key, translated[ids[0]]["title"])
            if ids and not (isinstance(titles[cal].get(key), str) and titles[cal][key].strip()):
                raise CalendarIcsError(f"{cal}: missing Spanish calendar title {key}")
    return translated, titles


@lru_cache(maxsize=4)
def load_companions(repo_root: Path = ROOT, language: str = "en-US") -> dict[str, Any]:
    """Load calendar-links.yaml, subjects/*.yaml, and meditations/*.yaml."""
    base = repo_root / "src/sources/calendar-ics"
    links_path = base / "calendar-links.yaml"
    if not links_path.is_file():
        raise CalendarIcsError(f"missing canonical links file: {links_path}")
    links = yaml.load(links_path.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)

    subjects: dict[str, dict[str, Any]] = {}
    for p in sorted((base / "subjects").glob("*.yaml")):
        doc = yaml.load(p.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
        for sid, rec in (doc.get("subjects") or {}).items():
            if sid in subjects:
                raise CalendarIcsError(f"duplicate subject id '{sid}' in {p.name}")
            subjects[sid] = rec

    titles = {}
    if language == "es-US":
        base = base / "es-US"
        subjects, titles = _spanish_subjects(base, subjects, links)
        # The site and standalone downloads must reject an unverified selection
        # even when the operator has not run calendar-ics check separately.
        errors = []
        _validate_meditations(repo_root, base, subjects, True, errors)
        if errors:
            raise CalendarIcsError("\n".join(errors))
    elif language != "en-US":
        raise CalendarIcsError(f"unsupported calendar language: {language}")

    meditations: dict[str, dict[str, Any]] = {}
    by_feast_key: dict[str, list[str]] = {}
    by_subject_id: dict[str, list[str]] = {}
    by_group: dict[str, list[str]] = {}
    for p in sorted((base / "meditations").glob("*.yaml")):
        doc = yaml.load(p.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
        for mid, rec in (doc.get("meditations") or {}).items():
            if mid in meditations:
                raise CalendarIcsError(f"duplicate meditation id '{mid}' in {p.name}")
            meditations[mid] = rec
            fks = rec.get("feast_keys") or []
            sids = rec.get("subject_ids") or []
            for fk in fks:
                by_feast_key.setdefault(fk, []).append(mid)
            for sid in sids:
                by_subject_id.setdefault(sid, []).append(mid)
            # Only index genuinely general meditations into fallback group pools so
            # saint- or feast-specific passages never leak onto unrelated celebrations.
            if (not fks and not sids) or bool(rec.get("reusable_in_group")):
                for grp in rec.get("groups") or []:
                    by_group.setdefault(grp, []).append(mid)

    return {
        "links": links,
        "subjects": subjects,
        "titles": titles,
        "meditations": meditations,
        "by_feast_key": by_feast_key,
        "by_subject_id": by_subject_id,
        "by_group": by_group,
    }


def _check_blurb_syntax(blurb: str) -> list[str]:
    issues: list[str] = []
    if blurb.count("(") != blurb.count(")"):
        issues.append("unmatched parenthesis in blurb")
    if re.search(r"\.\s+[a-z]", blurb):
        issues.append("lowercase sentence start after period in blurb")
    if re.search(r"\bthe\s+and\b|\b[Aa]\s+account\b", blurb):
        issues.append("broken grammar token in blurb")
    m = FORBIDDEN_BLURB_ABBREV_RE.search(blurb)
    if m:
        issues.append(f"unexpanded abbreviation '{m.group(0).strip()}' in blurb")
    return issues


def validate_companions(
    repo_root: Path = ROOT,
    *,
    verify_verbatim: bool = True,
) -> dict[str, Any]:
    """Validate all calendar-ics companion files against calendars and tracked PD sources."""
    base = repo_root / "src/sources/calendar-ics"
    cal_root = repo_root / "src/sources/calendars"
    errors: list[str] = []

    links_path = base / "calendar-links.yaml"
    if not links_path.is_file():
        return {"ok": False, "errors": [f"missing {links_path}"], "counts": {}}
    links = yaml.load(links_path.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
    if not isinstance(links, dict) or links.get("schema") != "triptych-calendar-ics-links/v1":
        errors.append("calendar-links.yaml: invalid or missing schema")

    # Verify 100% coverage of non-seasonal feasts in both calendars
    for cal in ("roman-1962", "postconciliar"):
        doc = _calendars.load_document(cal_root, cal, effective=True)
        expected_ns = {
            m["key"]
            for sec in ("sanctoral", "marian", "christological")
            for m in doc["sections"][sec]["masses"]
        }
        all_known = {
            m["key"]
            for sec in doc["sections"].values()
            for m in sec["masses"]
        }
        cal_links = links.get(cal) or {}
        missing_ns = sorted(expected_ns - set(cal_links))
        unknown_keys = sorted(set(cal_links) - all_known)
        if missing_ns:
            errors.append(f"calendar-links.yaml:{cal}: missing non-seasonal keys {missing_ns[:10]}")
        if unknown_keys:
            errors.append(f"calendar-links.yaml:{cal}: unknown keys not in propers.yaml {unknown_keys[:10]}")

    # Validate subjects/*.yaml
    all_subs: dict[str, str] = {}
    for p in sorted((base / "subjects").glob("*.yaml")):
        doc = yaml.load(p.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
        if not isinstance(doc, dict) or doc.get("schema") != "triptych-calendar-ics-subjects/v1":
            errors.append(f"{p.name}: invalid schema")
            continue
        subs = doc.get("subjects")
        if not isinstance(subs, dict) or not subs:
            errors.append(f"{p.name}: empty subjects mapping")
            continue
        for sid, rec in subs.items():
            prefix = f"{p.name}:{sid}"
            if sid in all_subs:
                errors.append(f"{prefix}: duplicate subject id (already in {all_subs[sid]})")
            all_subs[sid] = p.name
            for req in ("title", "kind", "dates", "blurb", "sources"):
                if not rec.get(req):
                    errors.append(f"{prefix}: missing '{req}'")
            if rec.get("kind") and rec["kind"] not in VALID_KINDS:
                errors.append(f"{prefix}: invalid kind '{rec['kind']}'")
            blurb = str(rec.get("blurb") or "").strip()
            wc = len(blurb.split())
            if wc < 30 or wc > 125:
                errors.append(f"{prefix}: blurb word count {wc} outside [30, 125]")
            m = FORBIDDEN_PROSE_RE.search(blurb)
            if m:
                errors.append(f"{prefix}: forbidden prose token '{m.group(0)}'")
            for issue in _check_blurb_syntax(blurb):
                errors.append(f"{prefix}: {issue}")
            srcs = rec.get("sources")
            if not isinstance(srcs, list) or not all(isinstance(s, str) and s.strip() for s in srcs):
                errors.append(f"{prefix}: sources must be non-empty list of strings")
            else:
                for s in srcs:
                    m2 = FORBIDDEN_PROSE_RE.search(s)
                    if m2:
                        errors.append(f"{prefix}: forbidden token '{m2.group(0)}' in source '{s}'")

    referenced_subs: set[str] = set()
    for cal in ("roman-1962", "postconciliar"):
        for k, entry in (links.get(cal) or {}).items():
            grp = entry.get("meditation_group")
            if grp not in VALID_GROUPS:
                errors.append(f"calendar-links.yaml:{cal}:{k}: invalid meditation_group '{grp}'")
            for sid in entry.get("subjects") or []:
                referenced_subs.add(sid)
                if sid not in all_subs:
                    errors.append(f"calendar-links.yaml:{cal}:{k}: missing subject '{sid}'")
    orphans = sorted(set(all_subs) - referenced_subs)
    if orphans:
        errors.append(f"orphan subjects not linked in calendar-links.yaml: {orphans[:10]}")

    # Never substitute the English pool for a missing Spanish quotation.
    counts = _validate_meditations(repo_root, base, all_subs, verify_verbatim, errors)
    try:
        spanish_meds = len(load_companions(repo_root, "es-US")["meditations"])
    except (CalendarIcsError, KeyError, OSError, yaml.YAMLError) as exc:
        errors.append(f"es-US: {exc}")
        spanish_meds = 0
    return {
        "ok": not errors,
        "errors": errors,
        "spanish_meditations": spanish_meds,
        "counts": {
            "subjects": len(all_subs),
            **counts,
            "roman_1962_links": len(links.get("roman-1962") or {}),
            "postconciliar_links": len(links.get("postconciliar") or {}),
        },
    }


def _spanish_witness(source: Path, relative: str, artifact: dict) -> tuple[str, tuple[str, ...]]:
    """Bind passages to an identified Spanish text and retain its punctuation and accents."""
    edition = tomllib.loads((source.parents[2] / "edition.toml").read_text(encoding="utf-8"))
    data = source.read_bytes()
    if (edition.get("language") != "es" or artifact.get("edition_id") != edition.get("id")
            or artifact.get("path") != relative or artifact.get("sha256") != hashlib.sha256(data).hexdigest()
            or edition.get("work_id") not in es.WORKS):
        raise CalendarIcsError(f"expected the registered Spanish witness {relative}")

    def reflow(text: str) -> str:
        return " ".join(re.sub(r"-\s*\n\s*", "", text).split())

    raw = data.decode("utf-8")
    readings = [reflow(raw)]
    if edition["work_id"] == "work.luis-de-leon.de-los-nombres-de-cristo":
        # Onís prints marginal line numbers every fifth line.
        readings.append(reflow(re.sub(
            r"^[ \t]*(?:5|10|15|20|25|30)[ \t]+|[ \t]+(?:5|10|15|20|25|30)[ \t]*$",
            "", raw, flags=re.M,
        )))
    return edition["work_id"], tuple(readings)


def _validate_meditations(repo_root, base, all_subs, verify_verbatim, errors):
    spanish = base.name == "es-US"
    all_meds: dict[str, str] = {}
    groups_covered: set[str] = set()
    reusable_groups: dict[str, int] = {}
    seen_texts: dict[str, str] = {}
    author_roles: dict[str, set[str]] = {}
    source_editions: dict[str, set[str]] = {}
    source_cache: dict[Path, tuple[str, str]] = {}
    witnesses: dict[Path, tuple[str, tuple[str, ...]]] = {}

    for p in sorted((base / "meditations").glob("*.yaml")):
        doc = yaml.load(p.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
        if not isinstance(doc, dict) or doc.get("schema") != "triptych-calendar-ics-meditations/v1":
            errors.append(f"{p.name}: invalid schema")
            continue
        meds = doc.get("meditations")
        if not isinstance(meds, dict) or not meds:
            errors.append(f"{p.name}: empty meditations mapping")
            continue
        for mid, rec in meds.items():
            prefix = f"{p.name}:{mid}"
            if mid in all_meds:
                errors.append(f"{prefix}: duplicate meditation id (already in {all_meds[mid]})")
            all_meds[mid] = p.name
            for req in ("author", "author_role", "work", "locus", "edition", "source_path", "rights_basis", "groups", "text"):
                if not rec.get(req):
                    errors.append(f"{prefix}: missing '{req}'")
            if rec.get("author_role") and rec["author_role"] not in VALID_ROLES:
                errors.append(f"{prefix}: invalid author_role '{rec['author_role']}'")
            if rec.get("author") and rec.get("author_role"):
                author_roles.setdefault(str(rec["author"]), set()).add(str(rec["author_role"]))
            if rec.get("rights_basis") != "public-domain":
                errors.append(f"{prefix}: rights_basis must be 'public-domain'")
            for field in ("author", "work", "locus", "edition"):
                val = str(rec.get(field) or "")
                cm = FORBIDDEN_CITATION_RE.search(val)
                if cm:
                    errors.append(f"{prefix}: forbidden citation token '{cm.group(0)}' in {field}")
            grps = rec.get("groups")
            if not isinstance(grps, list) or not grps:
                errors.append(f"{prefix}: groups must be non-empty list")
            else:
                bad = [g for g in grps if g not in VALID_GROUPS]
                if bad:
                    errors.append(f"{prefix}: invalid groups {bad}")
                groups_covered.update(grps)
                is_reusable = (not rec.get("feast_keys") and not rec.get("subject_ids")) or bool(
                    rec.get("reusable_in_group")
                )
                if is_reusable:
                    for g in grps:
                        reusable_groups[g] = reusable_groups.get(g, 0) + 1
            for sid in rec.get("subject_ids") or []:
                if sid not in all_subs:
                    errors.append(f"{prefix}: unknown subject_id '{sid}'")
            text = str(rec.get("text") or "").strip()
            wc = len(text.split())
            if wc < 28 or wc > 175:
                errors.append(f"{prefix}: text word count {wc} outside [28, 175]")
            if "[...]" in text:
                errors.append(f"{prefix}: '[...]' ellipsis not allowed")
            norm_txt = _normalize_for_match(text)
            if norm_txt in seen_texts:
                errors.append(f"{prefix}: duplicate meditation text (same as {seen_texts[norm_txt]})")
            else:
                seen_texts[norm_txt] = mid
            src_rel = str(rec.get("source_path") or "")
            if src_rel and rec.get("edition"):
                source_editions.setdefault(src_rel, set()).add(str(rec["edition"]))
            if not src_rel.startswith("src/sources/works/") or ".." in Path(src_rel).parts:
                errors.append(f"{prefix}: source_path must be under src/sources/works/")
                continue
            if any(tok in src_rel.lower() for tok in FORBIDDEN_SOURCE_PATH_TOKENS):
                errors.append(f"{prefix}: disallowed AI-translated source_path '{src_rel}'")
                continue
            src_full = repo_root / src_rel
            if not src_full.is_file():
                errors.append(f"{prefix}: missing source_path '{src_rel}'")
                continue
            art_toml = src_full.parent / "artifact.toml"
            if not art_toml.is_file():
                errors.append(f"{prefix}: missing artifact.toml beside '{src_rel}'")
                continue
            art = tomllib.loads(art_toml.read_text(encoding="utf-8"))
            if art.get("storage") != "tracked" or art.get("rights_status") != "public-domain":
                errors.append(
                    f"{prefix}: artifact not tracked public-domain "
                    f"(storage={art.get('storage')}, rights={art.get('rights_status')})"
                )
                continue
            if spanish and verify_verbatim:
                if src_full not in witnesses:
                    try:
                        witnesses[src_full] = _spanish_witness(src_full, src_rel, art)
                    except (CalendarIcsError, OSError, ValueError) as exc:
                        errors.append(f"{prefix}: {exc}")
                        continue
                work_id, readings = witnesses[src_full]
                if tuple(rec.get(k) for k in ("author", "work", "author_role")) != es.WORKS[work_id]:
                    errors.append(f"{prefix}: citation disagrees with {work_id}")
                if not any(" ".join(text.split()) in reading for reading in readings):
                    errors.append(f"{prefix}: verbatim mismatch against {src_rel}")
            elif verify_verbatim:
                if src_full not in source_cache:
                    raw = src_full.read_text(encoding="utf-8", errors="replace")
                    norm = _normalize_for_match(raw)
                    norm_no_fn = " ".join(re.sub(r"\b\d{1,4}\b", "", norm).split())
                    source_cache[src_full] = (norm, norm_no_fn)
                norm_src, norm_src_no_fn = source_cache[src_full]
                if not norm_txt or norm_txt not in norm_src:
                    norm_txt_no_fn = " ".join(re.sub(r"\b\d{1,4}\b", "", norm_txt).split())
                    if not norm_txt_no_fn or norm_txt_no_fn not in norm_src_no_fn:
                        errors.append(f"{prefix}: verbatim mismatch against {src_rel}")

    missing_groups = sorted(VALID_GROUPS - groups_covered)
    if missing_groups:
        errors.append(f"meditation groups with no entries: {missing_groups}")

    empty_reusable = sorted(g for g in VALID_GROUPS if reusable_groups.get(g, 0) < 1)
    if empty_reusable:
        errors.append(f"meditation groups with no reusable fallback entries: {empty_reusable}")

    for author, rset in sorted(author_roles.items()):
        if len(rset) > 1:
            errors.append(f"inconsistent author_role for {author}: {sorted(rset)}")

    for sp, eset in sorted(source_editions.items()):
        if len(eset) > 1:
            errors.append(f"inconsistent edition strings for {sp}: {sorted(eset)}")

    return {"meditations": len(all_meds), "groups_covered": len(groups_covered)}


# ------------------------------------------------------- calendar derivation


def resolve_territorial_profile(
    calendar: str,
    profile_id: str | None = None,
    territories: tuple[str, ...] = (),
) -> CalendarProfile:
    """Resolve a profile id or (calendar, territories) into an explicit CalendarProfile."""
    if profile_id:
        if profile_id not in PROFILES_BY_ID:
            raise CalendarIcsError(
                f"unknown profile '{profile_id}'; expected one of {', '.join(PROFILES_BY_ID)}"
            )
        if calendar or territories:
            raise CalendarIcsError(
                "--profile cannot be combined with --calendar or --territory; specify either a named profile or calendar/territory options"
            )
        return PROFILES_BY_ID[profile_id]

    if calendar == "roman-1962":
        if territories:
            raise CalendarIcsError("roman-1962 has no territorial transfer options")
        return PROFILES_BY_ID["roman-1962"]

    if calendar != "postconciliar":
        raise CalendarIcsError(f"unsupported calendar '{calendar}'; use roman-1962 or postconciliar")

    if not territories:
        return PROFILES_BY_ID["postconciliar-universal"]

    chosen: dict[str, str] = {}
    for opt in territories:
        matched_axis = None
        for axis, vals in TERRITORIAL_AXES.items():
            if opt in vals:
                matched_axis = axis
                break
        if matched_axis is None:
            valid = [v for vals in TERRITORIAL_AXES.values() for v in vals]
            raise CalendarIcsError(f"unknown territory option '{opt}'; valid: {', '.join(valid)}")
        if matched_axis in chosen and chosen[matched_axis] != opt:
            raise CalendarIcsError(f"conflicting territory options for {matched_axis}: {chosen[matched_axis]} vs {opt}")
        chosen[matched_axis] = opt

    final_tuple = tuple(
        chosen.get(axis, TERRITORIAL_AXES[axis][0])
        for axis in ("epiphany", "ascension", "corpus-christi")
    )
    for prof in PUBLISHED_PROFILES:
        if prof.calendar == "postconciliar" and prof.territory == final_tuple:
            return prof

    short_parts = [
        "Epiphany Sun" if final_tuple[0].endswith("sunday") else "Epiphany 6 Jan",
        "Ascension Sun" if final_tuple[1].endswith("sunday") else "Ascension Thu",
        "Corpus Christi Sun" if final_tuple[2].endswith("sunday") else "Corpus Christi Thu",
    ]
    slug_parts = [
        "ep-sun" if final_tuple[0].endswith("sunday") else "ep-jan6",
        "asc-sun" if final_tuple[1].endswith("sunday") else "asc-thu",
        "cc-sun" if final_tuple[2].endswith("sunday") else "cc-thu",
    ]
    return CalendarProfile(
        id=f"postconciliar-{'-'.join(slug_parts)}",
        calendar="postconciliar",
        label=f"Postconciliar Roman Missal — {', '.join(short_parts)}",
        calname_suffix=f"General Roman Calendar ({', '.join(short_parts)})",
        territory=final_tuple,
        description=(
            "General Roman Calendar following the Roman Missal, 2002 third typical edition "
            f"(2008 emended reprint; {', '.join(short_parts)})."
        ),
    )


@lru_cache(maxsize=8)
def _derive_calendar_span(
    repo_root_str: str,
    calendar: str,
    first_year: int,
    last_year: int,
) -> tuple[dict[str, Any], dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    """Derive every civil date in [first_year, last_year] through calendar-days + assembly-model.js."""
    repo_root = Path(repo_root_str).resolve()
    cal_root = repo_root / "src/sources/calendars"
    model_js = (repo_root / "src/web/browser/liturgy/assembly-model.js").resolve()
    if not shutil.which("node"):
        raise CalendarIcsError("node is required to run assembly-model.js")
    if not model_js.is_file():
        raise CalendarIcsError(f"missing precedence model: {model_js}")

    cd = _load_tool_module("calendar-days")
    cr = _load_tool_module("calendar-rubrics")

    civil_years = list(range(first_year, last_year + 1))
    endings = list(range(first_year, last_year + 2))
    idx = cd.with_fixed(cd.load_calendar(cal_root, calendar), civil_years)
    built = cd.build_years(idx, endings)
    year_docs = {str(y): cd.year_document(idx, y, built) for y in civil_years}

    rdocs, problems, _ = cr.build(cal_root, calendar)
    if problems:
        raise CalendarIcsError(f"calendar-rubrics validation failed for {calendar}: {problems[0]}")
    rubrics_doc = rdocs[0]

    dates: list[str] = []
    for y in civil_years:
        cur = date(y, 1, 1)
        end = date(y, 12, 31)
        while cur <= end:
            dates.append(cur.isoformat())
            cur += timedelta(days=1)

    harness = (
        "const model = require(process.argv[1]);\n"
        "let raw = '';\n"
        "process.stdin.setEncoding('utf8');\n"
        "process.stdin.on('data', (c) => { raw += c; });\n"
        "process.stdin.on('end', () => {\n"
        "  const inp = JSON.parse(raw);\n"
        "  const out = {};\n"
        "  for (const d of inp.dates) {\n"
        "    const y = inp.years[d.slice(0, 4)];\n"
        "    out[d] = model.derive({ date: d, year: y, rubrics: inp.rubrics });\n"
        "  }\n"
        "  process.stdout.write(JSON.stringify(out));\n"
        "});\n"
    )
    proc = subprocess.run(
        ["node", "-e", harness, str(model_js)],
        input=json.dumps({"dates": dates, "years": year_docs, "rubrics": rubrics_doc}),
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise CalendarIcsError(f"assembly-model.js failed for {calendar}: {proc.stderr.strip()}")
    derived_by_date = json.loads(proc.stdout)

    meta = {
        "edition": _calendars.index_header(cal_root, calendar, "edition"),
        "edition_short": _calendars.index_header(cal_root, calendar, "edition_short"),
    }
    return meta, year_docs, derived_by_date


# ----------------------------------------------------------- event assembly


def _clean_latin_title(raw_name: str, english_title: str) -> str | None:
    """Return a clean Latin title only when raw_name actually carries genuine Latin."""
    if not raw_name or raw_name == english_title:
        return None
    cleaned = re.sub(r"^(?:Second|Third|Fourth)\s+day\s+within\s+the\s+octave:\s*", "", raw_name)
    cleaned = re.sub(r",\s*with\s+octave$", "", cleaned).strip()
    if not cleaned or cleaned == english_title:
        return None
    if any(tok in cleaned for tok in ENGLISH_TITLE_MARKERS):
        return None
    return cleaned


def _display_title(
    calendar: str,
    key: str | None,
    raw_name: str,
    links: dict[str, Any],
) -> tuple[str, str | None]:
    """Return (english_title, pure_latin_title_if_applicable)."""
    cal_links = links.get(calendar) or {}
    if key and key in cal_links and cal_links[key].get("english_title"):
        en = cal_links[key]["english_title"]
        latin = _clean_latin_title(raw_name, en) if calendar == "roman-1962" else None
        return en, latin
    return raw_name, None


def _format_implied_1962_feria(
    date_iso: str,
    winner: dict[str, Any],
    links: dict[str, Any],
) -> tuple[str, str | None]:
    """Return (english_title, rgmr_299_note_or_none) for an implied 1962 feria."""
    d = date.fromisoformat(date_iso)
    wd = WEEKDAY_NAMES[d.weekday()]
    form = winner.get("formulary") or {}
    fkey = form.get("key")
    raw_borrowed = form.get("name") or ""
    wid = winner.get("id", "")

    if raw_borrowed:
        borrowed_en, _ = _display_title("roman-1962", fkey, raw_borrowed, links)
        clean_borrowed = re.sub(r"^Mass\s+of\s+the\s+", "", borrowed_en)
        clean_borrowed = re.sub(r"^Mass\s+of\s+", "", clean_borrowed)
        # Strip parenthetical glosses for smooth weekday headline phrasing
        short_borrowed = re.sub(r"\s*\([^)]*\)$", "", clean_borrowed).strip()

        if fkey == "octava-nativitatis-domini":
            title = f"{wd} in Christmastide (Mass of 1 January)"
            note = (
                f"Appointed Mass: {borrowed_en} "
                "(1962 Roman Missal rubric; General Rubrics of the Roman Missal, no. 299)."
            )
            return title, note
        if fkey in {"in-epiphania-domini", "epiphany"}:
            title = f"{wd} after the Epiphany"
            note = (
                f"Appointed Mass: {borrowed_en} "
                "(1962 Roman Missal rubric; General Rubrics of the Roman Missal, no. 299)."
            )
            return title, note
        if fkey == "ascension":
            title = f"{wd} in Ascensiontide (Mass of the Ascension)"
            note = (
                f"Appointed Mass: {borrowed_en} "
                "(1962 Roman Missal rubric; General Rubrics of the Roman Missal, no. 299)."
            )
            return title, note
        if "Sunday" in short_borrowed:
            # Add definite article before ordinal Sundays ("after the First Sunday...")
            if re.match(r"^(?:First|Second|Third|Fourth|Fifth|Sixth|Seventh|Eighth|Ninth|Tenth|Eleventh|Twelfth|Thirteenth|Fourteenth|Fifteenth|Sixteenth|Seventeenth|Eighteenth|Nineteenth|Twentieth|Twenty-|Last)\b", short_borrowed):
                title = f"{wd} after the {short_borrowed}"
            else:
                title = f"{wd} after {short_borrowed}"
            note = f"Mass of the preceding Sunday: {short_borrowed} (General Rubrics of the Roman Missal, no. 299)."
            return title, note
        title = f"{wd} ({short_borrowed})"
        note = (
            f"Appointed Mass: {short_borrowed} "
            "(1962 Roman Missal rubric; General Rubrics of the Roman Missal, no. 299)."
        )
        return title, note

    season_map = {
        "implied:advent-feria": f"{wd} in Advent",
        "implied:advent-feria-early": f"{wd} in Advent",
        "implied:advent-feria-late": f"{wd} of the Greater Ferias of Advent",
        "implied:christmas-feria": f"{wd} in Christmastide",
        "implied:christmastide-feria": f"{wd} in Christmastide",
        "implied:epiphany-feria": f"{wd} after the Epiphany",
        "implied:septuagesima-feria": f"{wd} in Septuagesima",
        "implied:paschal-feria": f"{wd} in Paschaltide",
        "implied:paschaltide-feria": f"{wd} in Paschaltide",
        "implied:after-pentecost-feria": f"{wd} after Pentecost",
    }
    return season_map.get(wid, f"{wd} Feria"), None


def _normalize_pc_title(key: str | None, raw_name: str, profile: CalendarProfile) -> str:
    """Resolve postconciliar combined Jan 4-12 weekday titles for the active territorial profile."""
    if not raw_name:
        return raw_name
    m = re.match(r"^(\d+\s+January),\s+or\s+the\s+([A-Za-z]+\s+after\s+the\s+Epiphany)$", raw_name)
    if m:
        if "epiphany-transferred-to-sunday" in profile.territory:
            return m.group(2)
        return f"{m.group(1)} (Weekday after the Epiphany)"
    m2 = re.match(r"^(\d+\s+January),\s+a\s+Weekday\s+of\s+Christmas\s+Time,\s+where\s+the\s+Epiphany\s+is\s+kept\s+on\s+the\s+Sunday$", raw_name)
    if m2:
        return f"{m2.group(1)} (Weekday of Christmas Time)"
    return raw_name


def _select_branch(
    profile: CalendarProfile,
    date_iso: str,
    derived: dict[str, Any],
) -> dict[str, Any]:
    options = derived.get("options") or []
    if profile.calendar == "roman-1962":
        if len(options) != 1:
            raise CalendarIcsError(f"{profile.id} {date_iso}: expected 1 branch, got {len(options)}")
        return options[0]
    wanted = set(profile.territory)
    matched = [o for o in options if o.get("option") is None or o.get("option") in wanted]
    if len(matched) != 1:
        raise CalendarIcsError(
            f"{profile.id} {date_iso}: expected 1 territorial branch matching {sorted(wanted)}, "
            f"got {[o.get('option') for o in options]}"
        )
    return matched[0]


def _rank_label_1962(entry: dict[str, Any], fallback: str = "") -> str:
    cls = entry.get("class")
    if cls in {"I", "II", "III", "IV"}:
        return f"Class {cls}"
    return fallback


def _rank_label_pc(
    key: str | None,
    entry: dict[str, Any],
    candidate: dict[str, Any] | None,
    propers_rank: str | None = None,
) -> str:
    if key == "commemoration-all-faithful-departed-all-souls":
        return "Commemoration of All the Faithful Departed"
    basis = str((candidate or {}).get("basis") or "")
    nature = entry.get("nature") or (candidate or {}).get("nature") or ""
    if nature == "triduum" or "triduum" in basis:
        return "Sacred Paschal Triduum"
    if "privileged-weekday" in basis or nature == "privileged-weekday":
        return "Privileged Weekday"
    if nature == "solemnity-or-sunday":
        return "Solemnity" if key in PC_SOLEMNITY_GREAT_DAYS else "Sunday"
    if propers_rank:
        if propers_rank == "Memorial":
            return "Obligatory Memorial"
        if propers_rank == "All Souls commemoration":
            return "Commemoration of All the Faithful Departed"
        return propers_rank
    mapping = {
        "solemnity": "Solemnity",
        "sunday": "Sunday",
        "feast-of-the-lord": "Feast of the Lord",
        "feast": "Feast",
        "memorial": "Obligatory Memorial",
        "optional-memorial": "Optional Memorial",
        "weekday": "Weekday",
    }
    return mapping.get(nature, "Weekday" if key and key.startswith(("ot-", "advent-", "christmas-", "lent-", "easter-")) else "Liturgical Day")


def _select_meditation(
    *,
    date_iso: str,
    calendar: str,
    key: str | None,
    subject_ids: list[str],
    meditation_group: str,
    companions: dict[str, Any],
    avoid_ids: set[str] | frozenset[str] = frozenset(),
) -> tuple[str, dict[str, Any]]:
    meds = companions["meditations"]
    candidates: list[str] = []

    if key and key in companions["by_feast_key"]:
        candidates = list(companions["by_feast_key"][key])
    if not candidates:
        for sid in subject_ids:
            if sid in companions["by_subject_id"]:
                candidates.extend(companions["by_subject_id"][sid])
    if not candidates:
        candidates = list(companions["by_group"].get(meditation_group) or [])
    if not candidates:
        candidates = list(companions["by_group"].get("ordinary-time") or [])
    if not candidates:
        raise CalendarIcsError(f"no meditation available for {calendar} {date_iso} key={key} group={meditation_group}")

    candidates = sorted(dict.fromkeys(candidates))

    # Filter out avoid_ids; if every direct candidate is already used today/yesterday,
    # fall back to non-repeating entries in the reusable meditation_group pool.
    filtered = [m for m in candidates if m not in avoid_ids]
    if not filtered:
        group_pool = sorted(dict.fromkeys(companions["by_group"].get(meditation_group) or []))
        filtered = [m for m in group_pool if m not in avoid_ids]
    if not filtered:
        ot_pool = sorted(dict.fromkeys(companions["by_group"].get("ordinary-time") or []))
        filtered = [m for m in ot_pool if m not in avoid_ids]
    if filtered:
        candidates = filtered

    if len(candidates) == 1:
        mid = candidates[0]
        return mid, meds[mid]

    d = date.fromisoformat(date_iso)
    seed = f"{calendar}:{key or date_iso}:{d.year}:{d.timetuple().tm_yday}".encode("utf-8")
    idx = int.from_bytes(hashlib.sha256(seed).digest()[:4], "big") % len(candidates)
    mid = candidates[idx]
    return mid, meds[mid]


def _format_citation(meditation: dict[str, Any]) -> str:
    work = meditation["work"].strip()
    locus = (meditation.get("locus") or "").strip()
    edition = meditation["edition"].strip()
    # Avoid repeating the book title in the parenthetical edition when work already names it.
    ed_display = edition
    if ed_display.casefold().startswith(work.casefold()):
        tail = ed_display[len(work):].lstrip(" ,;:-—")
        if tail:
            ed_display = tail
    citation = f"— {meditation['author']}, {work}"
    if locus:
        citation += f", {locus}"
    citation += f" ({ed_display}; public domain)"
    return citation


def _subject_heading(subject_ids: list[str], subjects_map: dict[str, dict[str, Any]]) -> str:
    kinds = {subjects_map[s]["kind"] for s in subject_ids}
    if kinds <= {"feast", "mystery"}:
        return "About the Feast:"
    if len(subject_ids) > 1 or "saints" in kinds:
        return "About the Saints:"
    return "About the Saint:"


def _day_url(profile: CalendarProfile, date_iso: str) -> str:
    url = f"{SITE_ORIGIN}/liturgy/day.html#date={date_iso}&missal={profile.calendar}"
    if profile.language == "es-US":
        url += "&bible=torres-amat&orations=es&ordinary-lang=es"
    return url


def _compose_description(
    *,
    profile: CalendarProfile,
    date_iso: str,
    role_tag: str,
    rank_label: str,
    season_label: str,
    lectionary: dict[str, Any] | None,
    include_weekday_cycle: bool,
    latin_title: str | None,
    also_today: list[str],
    rubrical_notes: list[str],
    subject_ids: list[str],
    companions: dict[str, Any],
    meditation: dict[str, Any],
) -> str:
    parts: list[str] = []

    spanish = profile.language == "es-US"
    if spanish:
        role = "principal" if role_tag == "Primary" else "secundaria"
        header_bits = [f"Grado: {es.RANKS[rank_label]} ({role})"]
    else:
        header_bits = [f"Rank: {rank_label} ({role_tag})"]
    if season_label:
        header_bits.append(f"Tiempo: {season_label}" if spanish else f"Season: {season_label}")
    if lectionary:
        cyc = ("Año " if spanish else "Year ") + str(lectionary["sunday"])
        if include_weekday_cycle and lectionary.get("weekday"):
            cyc += (", ciclo ferial " if spanish else ", Weekday Cycle ") + str(lectionary["weekday"])
        header_bits.append(("Leccionario: " if spanish else "Lectionary: ") + cyc)
    parts.append(" | ".join(header_bits))

    if latin_title:
        parts.append(("Título latino: " if spanish else "Latin title: ") + latin_title)
    if also_today:
        parts.append(("También hoy: " if spanish else "Also observed today: ") + "; ".join(also_today))
    for note in rubrical_notes:
        parts.append(note)

    subjects_map = companions["subjects"]
    if subject_ids:
        heading = _subject_heading(subject_ids, subjects_map)
        if spanish:
            heading = "La celebración:" if heading == "About the Feast:" else "Santoral:"
        bio_blocks = [heading]
        for sid in subject_ids:
            sub = subjects_map[sid]
            bio_blocks.append(f"{sub['title']} ({sub['dates']}): {sub['blurb']}")
        parts.append("")
        parts.append("\n".join(bio_blocks))

    parts.append("")
    parts.append("Meditación:" if spanish else "Meditation:")
    parts.append(meditation["text"].strip())
    if spanish:
        parts.append(f"— {meditation['author']}, {meditation['work']}, {meditation['locus']} "
                     f"({meditation['edition']}, dominio público)")
    else:
        parts.append(_format_citation(meditation))

    parts.append("")
    day_url = _day_url(profile, date_iso)
    if spanish:
        parts.append(f"Liturgia del día: {day_url}")
        parts.append("Calendario Romano General. Consulten el Ordo local.")
    else:
        parts.append(f"Today's Mass: {day_url}")
        parts.append("Finding aid for the General Roman Calendar; verify local feasts against an annual Ordo.")
    return "\n".join(parts)


def resolve_span_events(
    profile: CalendarProfile,
    first_year: int,
    last_year: int,
    *,
    repo_root: Path = ROOT,
) -> tuple[dict[str, Any], dict[int, list[dict[str, Any]]]]:
    """Resolve all primary and secondary VEVENT records for [first_year, last_year]."""
    companions = load_companions(repo_root, profile.language)
    spanish = profile.language == "es-US"

    uid_prefix = ("es-" if spanish else "") + profile.id

    def tr(en_text: str, es_text: str) -> str:
        return es_text if spanish else en_text

    def spanish_title(key: str) -> str:
        titles = companions["titles"][profile.calendar]
        return titles.get(key) or es.seasonal_title(key, profile)

    def transfer(key: str, title: str, dest: str) -> str:
        if spanish:
            return f"{spanish_title(key)} (al {dest})" if dest != "another date" else spanish_title(key)
        return f"{title} (transferred to {dest})"

    links = companions["links"]
    meta, year_docs, derived_by_date = _derive_calendar_span(
        str(Path(repo_root).resolve()), profile.calendar, first_year, last_year
    )
    if spanish:
        meta = {**meta, "edition": es.EDITIONS[profile.calendar]}

    cal_doc = _calendars.load_document(Path(repo_root) / "src/sources/calendars", profile.calendar, effective=True)
    propers_by_key = {
        m["key"]: m
        for sec in cal_doc["sections"].values()
        for m in sec["masses"]
    }

    events_by_year: dict[int, list[dict[str, Any]]] = {y: [] for y in range(first_year, last_year + 1)}

    for y in range(first_year, last_year + 1):
        # Reset per civil year so single-year and multi-year builds emit byte-identical yearly feeds.
        prev_primary_med_id: str | None = None
        ydoc = year_docs[str(y)]
        lit_years = ydoc.get("liturgical_years") or []
        cur = date(y, 1, 1)
        end = date(y, 12, 31)
        while cur <= end:
            date_iso = cur.isoformat()
            derived = derived_by_date[date_iso]
            branch = _select_branch(profile, date_iso, derived)

            season_key = branch.get("season") or ""
            season_label = SEASON_LABELS.get(season_key, season_key.replace("-", " ").title())
            lectionary = None
            if profile.calendar == "postconciliar":
                for ly in lit_years:
                    if ly["begins"] <= date_iso <= ly["ends"]:
                        lectionary = ly.get("lectionary")
                        break
            default_med_group = SEASON_TO_MEDITATION_GROUP.get(season_key, "ordinary-time")

            cal_links = links.get(profile.calendar) or {}
            day_events: list[dict[str, Any]] = []
            secondary_specs: list[dict[str, Any]] = []
            primary_notes: list[str] = []

            if profile.calendar == "roman-1962":
                if not branch.get("settled") or not branch.get("winner"):
                    raise CalendarIcsError(f"roman-1962 {date_iso}: unsettled branch")
                winner = branch["winner"]
                w_key = winner.get("key")
                w_formulary = winner.get("formulary") or {}
                if w_key is None and w_formulary.get("kind") == "own" and w_formulary.get("key"):
                    # Saturday Mass of Our Lady
                    w_key = w_formulary["key"]
                    p_title, p_latin = _display_title(profile.calendar, w_key, winner["name"], links)
                    primary_notes.append(
                        tr("Saturday Mass of Our Lady (Class IV; kept when no feast occurs).",
                            "Misa de Santa María en sábado (IV clase), cuando no hay fiesta.")
                    )
                elif w_key is None:
                    if spanish:
                        borrowed = w_formulary["key"]
                        p_title, rgmr_note = es.implied_feria(cur, borrowed, spanish_title(borrowed))
                    else:
                        p_title, rgmr_note = _format_implied_1962_feria(date_iso, winner, links)
                    p_latin = None
                    if rgmr_note:
                        primary_notes.append(rgmr_note)
                else:
                    p_title, p_latin = _display_title(profile.calendar, w_key, winner["name"], links)

                if winner.get("source") == "arrived":
                    primary_notes.append(tr("Transferred to this date under the 1962 rubrics.",
                        "Celebración trasladada a esta fecha según las rúbricas de 1962."))
                if w_key == "nativitate-domini-octave":
                    primary_notes.append(tr("Three Masses are appointed for Christmas Day: Midnight, Dawn, and Daytime.",
                        "El día de Navidad hay tres Misas: de la noche, de la aurora y del día."))
                elif w_key == "commemoratione-omnium-fidelium-defunctorum":
                    primary_notes.append(tr("Priests are permitted to offer up to three Masses for the faithful departed (Benedict XV, Incruentum altaris).",
                        "Los sacerdotes pueden celebrar hasta tres Misas por los fieles difuntos (Benedicto XV, Incruentum altaris)."))

                p_rank = _rank_label_1962(winner, "Class IV")
                p_link = cal_links.get(w_key) if w_key else None
                p_subjects = list(p_link["subjects"]) if p_link else []
                p_med_group = p_link["meditation_group"] if p_link else default_med_group

                # Collect secondary celebrations: attached, commemorated (including privileged implied), additional
                seen_sec_keys: set[str] = set()
                transferred_out: list[str] = []
                impeded_out: list[str] = []
                choice_ids = {
                    arm.get("key")
                    for mc in (branch.get("massChoices") or [])
                    for arm in (mc.get("among") or [])
                    if arm.get("key")
                }

                cand_by_id = {
                    c["id"]: c
                    for c in (branch.get("candidates") or [])
                    if isinstance(c, dict) and c.get("id")
                }

                for loser in branch.get("losers") or []:
                    lid = loser.get("id") or ""
                    l_key = loser.get("key") or (cand_by_id.get(lid) or {}).get("key") or lid
                    disp = loser.get("disposition")
                    if lid.startswith("implied:"):
                        if disp in {"attached", "commemorated"} and lid in IMPLIED_1962_COMMEMORATIONS:
                            spec = IMPLIED_1962_COMMEMORATIONS[lid]
                            seen_sec_keys.add(lid)
                            secondary_specs.append({
                                "key": lid,
                                "summary_prefix": "Commemoration",
                                "title": spec["title"],
                                "latin": None,
                                "rank": "Privileged Commemoration",
                                "category": "SECONDARY,COMMEMORATION",
                                "subjects": list(spec["subjects"]),
                                "med_group": spec["med_group"],
                                "notes": [spec["note_es" if spanish else "note"]],
                            })
                        continue

                    l_title, l_latin = _display_title(profile.calendar, l_key, loser.get("name") or l_key, links)
                    if disp in {"attached", "commemorated"}:
                        seen_sec_keys.add(lid)
                        role_label = "Attached Commemoration" if disp == "attached" else "Commemoration"
                        sec_notes: list[str] = []
                        if disp == "attached":
                            sec_notes.append(
                                tr("Inseparable mutual commemoration under a single conclusion (1962 General Rubrics, no. 110).",
                                    "Conmemoración mutua inseparable bajo una sola conclusión (Rúbricas generales de 1962, n. 110).")
                            )
                        elif lid == "commemoration:greater-litanies":
                            sec_notes.append(
                                tr("Privileged commemoration of the Greater Litanies made in the Mass of Saint Mark where no procession is held (1962 General Rubrics, nos. 81, 108–109f).",
                                    "Donde no hay procesión, se hace la conmemoración privilegiada de las letanías mayores en la Misa de san Marcos (Rúbricas generales de 1962, nn. 81, 108–109f).")
                            )
                        else:
                            ckind = loser.get("kind") or "ordinary"
                            if ckind == "privileged":
                                sec_notes.append(tr("Privileged commemoration (made at both Low and Sung Mass).",
                                    "Conmemoración privilegiada en la Misa rezada y en la cantada."))
                            elif branch.get("sungDiffers"):
                                sec_notes.append(tr("Ordinary commemoration (made at Low Mass; omitted at Sung non-conventual Mass).",
                                    "Conmemoración ordinaria en la Misa rezada. Se omite en la Misa cantada no conventual."))
                            else:
                                sec_notes.append(tr("Ordinary commemoration.",
                                    "Conmemoración ordinaria."))
                        if l_key in choice_ids or lid in choice_ids:
                            sec_notes.append(tr("A separate festive Mass may be permitted locally under the 1962 rubrics.",
                                "Las rúbricas de 1962 permiten en ciertos lugares una Misa festiva aparte."))
                        l_link = cal_links.get(l_key)
                        l_display = re.sub(r"^Commemoration of\s+", "", l_title)
                        if l_display:
                            l_display = l_display[0].upper() + l_display[1:]
                        if lid == "commemoration:greater-litanies":
                            l_display = "Greater Litanies"
                            l_latin = None
                        sec_rank = (
                            "Attached Commemoration"
                            if disp == "attached"
                            else f"{(loser.get('kind') or 'ordinary').title()} Commemoration"
                        )
                        secondary_specs.append({
                            "key": lid,
                            "lookup_key": l_key,
                            "summary_prefix": role_label,
                            "title": l_display,
                            "latin": l_latin,
                            "rank": sec_rank,
                            "category": "SECONDARY,COMMEMORATION",
                            "subjects": list(l_link["subjects"]) if l_link else [],
                            "med_group": l_link["meditation_group"] if l_link else default_med_group,
                            "notes": sec_notes,
                        })
                    elif disp == "transferred":
                        dest = loser.get("destination") or "another date"
                        transferred_out.append(transfer(l_key, l_title, dest))
                    elif disp == "omitted":
                        impeded_out.append(spanish_title(l_key) if spanish else l_title)

                for row in branch.get("readable") or []:
                    rkey = row.get("key") or row.get("id")
                    if row.get("state") == "additional" and rkey and rkey not in seen_sec_keys:
                        seen_sec_keys.add(rkey)
                        r_title, r_latin = _display_title(
                            profile.calendar, rkey, row.get("label") or rkey, links
                        )
                        r_link = cal_links.get(rkey)
                        add_note = (
                            tr("Mass of the Rogations celebrated where the procession of the Greater Litanies is held (1962 General Rubrics, no. 81).",
                                "Donde se celebra la procesión de las letanías mayores, se dice la Misa de rogativas (Rúbricas generales de 1962, n. 81).")
                            if rkey == "rogation-mass"
                            else tr("Additional liturgical observance appointed alongside today's principal Mass.",
                                "Celebración adicional junto a la Misa principal de hoy.")
                        )
                        secondary_specs.append({
                            "key": rkey,
                            "lookup_key": rkey,
                            "summary_prefix": "Additional Mass",
                            "title": r_title,
                            "latin": r_latin,
                            "rank": "Additional Mass",
                            "category": "SECONDARY,ADDITIONAL-MASS",
                            "subjects": list(r_link["subjects"]) if r_link else [],
                            "med_group": r_link["meditation_group"] if r_link else default_med_group,
                            "notes": [add_note],
                        })

                if branch.get("sungDiffers"):
                    primary_notes.append(tr("Low Mass retains ordinary commemorations; Sung non-conventual Mass omits them.",
                        "La Misa rezada conserva las conmemoraciones ordinarias. La Misa cantada no conventual las omite."))
                if transferred_out:
                    primary_notes.append(tr("Transferred from today: ", "Traslados de hoy: ") + "; ".join(transferred_out) + ".")
                if impeded_out:
                    primary_notes.append(tr("Impeded on this date: ", "Celebraciones impedidas: ") + "; ".join(impeded_out) + ".")

            else:
                # postconciliar
                cand_by_key = {
                    c["key"]: c
                    for c in (branch.get("candidates") or [])
                    if isinstance(c, dict) and c.get("key")
                }
                unsettled = branch.get("unsettled") or []
                if not branch.get("settled"):
                    scopes = {u.get("scope") for u in unsettled}
                    if scopes != {"oration-owner"}:
                        raise CalendarIcsError(
                            f"{profile.id} {date_iso}: unexpected unsettled branch: {unsettled}"
                        )
                    cands = branch.get("candidates") or []
                    if len(cands) != 1:
                        raise CalendarIcsError(
                            f"{profile.id} {date_iso}: expected 1 candidate on oration-owner weekday, got {cands}"
                        )
                    w_key = cands[0]["key"]
                    p_title = _normalize_pc_title(w_key, cands[0]["name"], profile)
                    p_latin = None
                    p_rank = "Weekday"
                    primary_notes.append(
                        tr("Ordinary Time weekday: Mass prayers may be taken from any Ordinary Time Sunday (General Instruction of the Roman Missal, no. 363).",
                            "En esta feria se pueden tomar las oraciones de cualquier domingo del Tiempo Ordinario (Instrucción General del Misal Romano, n. 363).")
                    )
                    p_link = cal_links.get(w_key)
                    p_subjects = list(p_link["subjects"]) if p_link else []
                    p_med_group = p_link["meditation_group"] if p_link else default_med_group

                elif branch.get("choiceRequired"):
                    choice_obj = branch.get("choice") or {}
                    among = choice_obj.get("among") or []
                    # Identify underlying weekday from assembly-model candidate nature (never propers.yaml kind).
                    weekdays = [
                        a for a in among
                        if (cand_by_key.get(a["key"]) or {}).get("nature") == "weekday"
                    ]
                    memorials = [a for a in among if a not in weekdays]
                    primary_item = weekdays[0] if weekdays else among[0]
                    w_key = primary_item["key"]
                    p_title = _normalize_pc_title(w_key, primary_item["name"], profile)
                    p_latin = None
                    p_rank = _rank_label_pc(
                        w_key,
                        primary_item,
                        cand_by_key.get(w_key),
                        (propers_by_key.get(w_key) or {}).get("rank"),
                    )
                    if season_label == "Ordinary Time" and p_rank == "Weekday":
                        primary_notes.append(
                            tr("Ordinary Time weekday: if no optional memorial is kept, Mass prayers may be taken from any Ordinary Time Sunday (General Instruction of the Roman Missal, no. 363).",
                                "Si no se celebra una memoria libre, se pueden tomar las oraciones de cualquier domingo del Tiempo Ordinario (Instrucción General del Misal Romano, n. 363).")
                        )
                    is_coinciding_oblig = "2671/98" in str(choice_obj.get("locus") or "")
                    if is_coinciding_oblig:
                        primary_notes.append(
                            tr("Two obligatory memorials coincide today; both are observed as optional memorials alongside the weekday (Congregation for Divine Worship, Notification Prot. n. 2671/98/L, 8 December 1998).",
                                "Hoy coinciden dos memorias obligatorias. Ambas se celebran como memorias libres y puede elegirse la feria (Congregación para el Culto Divino, notificación 2671/98/L, 8 de diciembre de 1998).")
                        )
                    p_link = cal_links.get(w_key)
                    p_subjects = list(p_link["subjects"]) if p_link else []
                    p_med_group = p_link["meditation_group"] if p_link else default_med_group

                    for mem in memorials:
                        mkey = mem["key"]
                        m_link = cal_links.get(mkey)
                        mem_note = (
                            tr("Observed as an optional memorial today because two obligatory memorials coincide (Congregation for Divine Worship, Notification Prot. n. 2671/98/L, 8 December 1998).",
                                "Al coincidir dos memorias obligatorias, hoy se celebra como memoria libre (Congregación para el Culto Divino, notificación 2671/98/L, 8 de diciembre de 1998).")
                            if is_coinciding_oblig
                            else tr("May be celebrated instead of the weekday Mass.",
                                "Puede celebrarse en lugar de la Misa ferial.")
                        )
                        secondary_specs.append({
                            "key": mkey,
                            "lookup_key": mkey,
                            "summary_prefix": "Optional Memorial",
                            "title": _normalize_pc_title(mkey, mem["name"], profile),
                            "latin": None,
                            "rank": "Optional Memorial",
                            "category": "SECONDARY,OPTIONAL-MEMORIAL",
                            "subjects": list(m_link["subjects"]) if m_link else [],
                            "med_group": m_link["meditation_group"] if m_link else default_med_group,
                            "notes": [mem_note],
                        })

                else:
                    winner = branch["winner"]
                    w_key = winner.get("key")
                    p_title = _normalize_pc_title(w_key, winner["name"], profile)
                    p_latin = None
                    p_rank = _rank_label_pc(
                        w_key,
                        winner,
                        cand_by_key.get(w_key) if w_key else None,
                        (propers_by_key.get(w_key) or {}).get("rank") if w_key else None,
                    )
                    if winner.get("source") == "arrived":
                        primary_notes.append(tr("Transferred to this date under the Universal Norms on the Liturgical Year.",
                            "Celebración trasladada a esta fecha según las Normas universales sobre el año litúrgico."))
                    if w_key == "nativity":
                        primary_notes.append(tr("Four Masses are appointed for the Nativity of the Lord: Vigil (previous evening), Night, Dawn, and Daytime.",
                            "En la Natividad del Señor hay cuatro Misas: vespertina de la vigilia, de la noche, de la aurora y del día."))
                    elif w_key == "advent-december-24":
                        primary_notes.append(tr("Morning Mass of 24 December; the Vigil Mass of the Nativity of the Lord is celebrated this evening.",
                            "Misa matutina del 24 de diciembre. Por la tarde se celebra la vigilia de la Natividad del Señor."))
                    elif w_key == "commemoration-all-faithful-departed-all-souls":
                        primary_notes.append(tr("Priests are permitted to offer up to three Masses for the faithful departed (Benedict XV, Incruentum altaris).",
                        "Los sacerdotes pueden celebrar hasta tres Misas por los fieles difuntos (Benedicto XV, Incruentum altaris)."))
                    p_link = cal_links.get(w_key) if w_key else None
                    p_subjects = list(p_link["subjects"]) if p_link else []
                    p_med_group = p_link["meditation_group"] if p_link else default_med_group

                    transferred_out = []
                    impeded_out = []
                    seen_sec_keys = set()
                    for loser in branch.get("losers") or []:
                        lid = loser.get("id") or ""
                        l_key = loser.get("key") or lid
                        disp = loser.get("disposition")
                        l_meta = propers_by_key.get(l_key) or {}
                        l_title = _normalize_pc_title(l_key, loser.get("name") or l_key, profile)
                        if disp == "reduced":
                            seen_sec_keys.add(lid)
                            l_link = cal_links.get(l_key)
                            lenten = season_key == "lent"
                            secondary_specs.append({
                                "key": lid,
                                "lookup_key": l_key,
                                "summary_prefix": "Optional Commemoration (Lent)" if lenten else "Commemoration",
                                "title": l_title,
                                "latin": None,
                                "rank": "Lenten Commemoration" if lenten else "Commemoration",
                                "category": "SECONDARY,REDUCED-MEMORIAL" if lenten else "SECONDARY,COMMEMORATION",
                                "subjects": list(l_link["subjects"]) if l_link else [],
                                "med_group": l_link["meditation_group"] if l_link else default_med_group,
                                "notes": [tr("Memorial reduced in Lent to an optional commemoration by its Collect (General Instruction of the Roman Missal, no. 355a).",
                                    "En Cuaresma, la memoria se reduce a una conmemoración facultativa con la oración colecta (Instrucción General del Misal Romano, n. 355a).")
                                    if lenten else
                                    tr("The Mass is of the weekday; the Collect of this memorial may be said in it (General Instruction of the Roman Missal, no. 355a).",
                                    "La Misa es de la feria; en ella puede decirse la oración colecta de esta memoria (Instrucción General del Misal Romano, n. 355a).")],
                            })
                        elif disp == "transferred":
                            dest = loser.get("destination") or "another date"
                            transferred_out.append(transfer(l_key, l_title, dest))
                        elif disp == "omitted" and l_meta.get("kind") in {"sanctoral", "marian", "christological"}:
                            impeded_out.append(spanish_title(l_key) if spanish else l_title)

                    for row in branch.get("readable") or []:
                        rkey = row.get("key") or row.get("id")
                        if row.get("state") == "additional" and rkey and rkey not in seen_sec_keys:
                            seen_sec_keys.add(rkey)
                            r_link = cal_links.get(rkey)
                            secondary_specs.append({
                                "key": rkey,
                                "lookup_key": rkey,
                                "summary_prefix": "Additional Mass",
                                "title": row.get("label") or rkey,
                                "latin": None,
                                "rank": "Additional Mass",
                                "category": "SECONDARY,ADDITIONAL-MASS",
                                "subjects": list(r_link["subjects"]) if r_link else [],
                                "med_group": r_link["meditation_group"] if r_link else default_med_group,
                                "notes": [tr("Additional liturgical observance appointed alongside today's principal Mass.",
                                "Celebración adicional junto a la Misa principal de hoy.")],
                            })

                    if transferred_out:
                        primary_notes.append(tr("Transferred from today: ", "Traslados de hoy: ") + "; ".join(transferred_out) + ".")
                    if impeded_out:
                        primary_notes.append(tr("Impeded on this date: ", "Celebraciones impedidas: ") + "; ".join(impeded_out) + ".")

            if spanish:
                season_label = es.SEASONS[season_key]
                if w_key:
                    p_title = spanish_title(w_key)
                for spec in secondary_specs:
                    key = spec.get("lookup_key", spec["key"])
                    if spec["key"] == "commemoration:greater-litanies":
                        key = spec["key"]
                    title = spanish_title(key)
                    if spec["category"] == "SECONDARY,COMMEMORATION":
                        title = title.removeprefix("Conmemoración de ")
                        title = title[0].upper() + title[1:]
                    spec["title"] = title
                    spec["summary_prefix"] = es.RANKS[spec["summary_prefix"]]
            also_today = [f"{s['summary_prefix']}: {s['title']}" for s in secondary_specs]

            # Primary event
            p_avoid = {prev_primary_med_id} if prev_primary_med_id else set()
            p_med_id, p_med = _select_meditation(
                date_iso=date_iso,
                calendar=profile.calendar,
                key=w_key,
                subject_ids=p_subjects,
                meditation_group=p_med_group,
                companions=companions,
                avoid_ids=p_avoid,
            )
            prev_primary_med_id = p_med_id
            uid_key = w_key or ("feria" if spanish else p_title)
            p_slug = re.sub(r"[^a-z0-9-]+", "-", uid_key.lower()).strip("-")[:60] or "day"
            p_include_wd = (
                profile.calendar == "postconciliar"
                and season_key == "ordinary-time"
                and p_rank in PC_WEEKDAY_CYCLE_RANKS
            )
            p_desc = _compose_description(
                profile=profile,
                date_iso=date_iso,
                role_tag="Primary",
                rank_label=p_rank,
                season_label=season_label,
                lectionary=lectionary,
                include_weekday_cycle=p_include_wd,
                latin_title=p_latin,
                also_today=also_today,
                rubrical_notes=primary_notes,
                subject_ids=p_subjects,
                companions=companions,
                meditation=p_med,
            )
            day_events.append({
                "date": date_iso,
                "role": "primary",
                "key": w_key,
                "uid": f"{uid_prefix}-{cur.strftime('%Y%m%d')}-primary-{p_slug}@mystago.gy",
                "summary": p_title,
                "categories": "PRIMARY,LITURGICAL-DAY",
                "url": _day_url(profile, date_iso),
                "description": p_desc,
                "subjects": p_subjects,
                "meditation_id": p_med_id,
            })

            # Secondary events — track all meditations already used on this civil date.
            used_today_meds: set[str] = {p_med_id}
            for idx_sec, sec in enumerate(secondary_specs, start=1):
                s_med_id, s_med = _select_meditation(
                    date_iso=date_iso,
                    calendar=profile.calendar,
                    key=sec.get("lookup_key") or sec["key"],
                    subject_ids=sec["subjects"],
                    meditation_group=sec["med_group"],
                    companions=companions,
                    avoid_ids=used_today_meds,
                )
                used_today_meds.add(s_med_id)
                s_slug = re.sub(r"[^a-z0-9-]+", "-", sec["key"].lower()).strip("-")[:55] or f"sec-{idx_sec}"
                s_include_wd = (
                    profile.calendar == "postconciliar"
                    and season_key == "ordinary-time"
                    and sec["rank"] in PC_WEEKDAY_CYCLE_RANKS
                )
                s_desc = _compose_description(
                    profile=profile,
                    date_iso=date_iso,
                    role_tag="Secondary",
                    rank_label=sec["rank"],
                    season_label=season_label,
                    lectionary=lectionary,
                    include_weekday_cycle=s_include_wd,
                    latin_title=sec["latin"],
                    also_today=[],
                    rubrical_notes=[tr("Primary celebration today: ", "Celebración principal: ") + p_title + "."] + sec["notes"],
                    subject_ids=sec["subjects"],
                    companions=companions,
                    meditation=s_med,
                )
                day_events.append({
                    "date": date_iso,
                    "role": "secondary",
                    "key": sec["key"],
                    "uid": f"{uid_prefix}-{cur.strftime('%Y%m%d')}-secondary-{idx_sec}-{s_slug}@mystago.gy",
                    "summary": f"{sec['summary_prefix']}: {sec['title']}",
                    "categories": sec["category"],
                    "url": _day_url(profile, date_iso),
                    "description": s_desc,
                    "subjects": sec["subjects"],
                    "meditation_id": s_med_id,
                })

            if spanish:
                for event in day_events:
                    event["categories"] = es.CATEGORIES[event["categories"]]
            events_by_year[y].extend(day_events)
            cur += timedelta(days=1)

    return meta, events_by_year


# ----------------------------------------------------------- RFC 5545 writer


def escape_ical_text(value: str) -> str:
    """Escape TEXT values per RFC 5545 section 3.3.11."""
    s = value.replace("\r\n", "\n").replace("\r", "\n")
    s = s.replace("\\", "\\\\")
    s = s.replace(";", "\\;")
    s = s.replace(",", "\\,")
    s = s.replace("\n", "\\n")
    return s


def fold_ical_line(line: str, limit: int = 75) -> str:
    """Fold a content line to <= 75 UTF-8 octets per RFC 5545 section 3.1."""
    encoded = line.encode("utf-8")
    if len(encoded) <= limit:
        return line
    chunks: list[str] = []
    current_chars: list[str] = []
    current_bytes = 0
    max_bytes = limit
    for ch in line:
        ch_bytes = len(ch.encode("utf-8"))
        if current_bytes + ch_bytes > max_bytes and current_chars:
            chunks.append("".join(current_chars))
            current_chars = [ch]
            current_bytes = ch_bytes
            max_bytes = limit - 1  # account for leading single space on folded lines
        else:
            current_chars.append(ch)
            current_bytes += ch_bytes
    if current_chars:
        chunks.append("".join(current_chars))
    return "\r\n ".join(chunks)


def render_ics_bytes(
    *,
    meta: dict[str, Any],
    profile: CalendarProfile,
    span_label: str,
    events: list[dict[str, Any]],
    source_url: str | None = None,
) -> bytes:
    """Serialize events into strict RFC 5545 UTF-8 bytes with CRLF line endings."""
    calname = f"{meta['edition']} — {profile.calname_suffix} ({span_label})"
    spanish = profile.language == "es-US"
    caldesc = profile.description + (es.RIGHTS if spanish else CALENDAR_RIGHTS_NOTICE)
    product = "Calendario litúrgico//ES" if spanish else "Liturgical Calendar//EN"
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        f"PRODID:-//{SITE_NAME}//{product}",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "REFRESH-INTERVAL;VALUE=DURATION:P1D",
        "X-PUBLISHED-TTL:PT24H",
        f"X-WR-CALNAME:{escape_ical_text(calname)}",
        f"X-WR-CALDESC:{escape_ical_text(caldesc)}",
    ]
    if source_url:
        lines.append(f"URL:{source_url}")

    for ev in events:
        start_d = date.fromisoformat(ev["date"])
        end_d = start_d + timedelta(days=1)
        lines.extend([
            "BEGIN:VEVENT",
            f"UID:{ev['uid']}",
            f"DTSTAMP:{DETERMINISTIC_DTSTAMP}",
            f"DTSTART;VALUE=DATE:{start_d.strftime('%Y%m%d')}",
            f"DTEND;VALUE=DATE:{end_d.strftime('%Y%m%d')}",
            "TRANSP:TRANSPARENT",
            f"SUMMARY:{escape_ical_text(ev['summary'])}",
            f"CATEGORIES:{ev['categories']}",
            f"URL:{ev['url']}",
            f"DESCRIPTION:{escape_ical_text(ev['description'])}",
            "END:VEVENT",
        ])

    lines.append("END:VCALENDAR")
    folded = [fold_ical_line(line) for line in lines]
    return ("\r\n".join(folded) + "\r\n").encode("utf-8")


def site_calendar_routes(
    first_year: int = DEFAULT_FIRST_YEAR,
    last_year: int = DEFAULT_LAST_YEAR,
) -> list[str]:
    """Yearly downloads and subscriptions in every published language."""
    return [
        profile.route(year)
        for language in LANGUAGES
        for profile in profiles_for(language)
        for year in range(first_year, last_year + 1)
    ]


def build_site_calendar_payloads(
    repo_root: Path = ROOT,
    *,
    first_year: int = DEFAULT_FIRST_YEAR,
    last_year: int = DEFAULT_LAST_YEAR,
) -> dict[str, dict[str, Any]]:
    """Build every published yearly 12-month .ics payload deterministically."""
    payloads: dict[str, dict[str, Any]] = {}
    for language in LANGUAGES:
        for prof in profiles_for(language):
            meta, by_year = resolve_span_events(prof, first_year, last_year, repo_root=repo_root)
            for year, events in by_year.items():
                route = prof.route(year)
                data = render_ics_bytes(
                    meta=meta, profile=prof, span_label=str(year), events=events,
                    source_url=f"{SITE_ORIGIN}/{route}",
                )
                if len(data) >= 1_000_000:
                    raise CalendarIcsError(f"{route} exceeds 1 MB ({len(data)} bytes)")
                payloads[route] = {
                    "profile": prof.id,
                    "calendar": prof.calendar,
                    "edition": meta["edition"],
                    "span": str(year),
                    "kind": "yearly",
                    "events": len(events),
                    "bytes": data,
                    "sha256": hashlib.sha256(data).hexdigest(),
                }
    return payloads
