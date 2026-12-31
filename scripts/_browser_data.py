"""Deterministic Makefile-driven browser data staging and lookup.

Each browser data family is produced once by its owning deterministic tool into
`BROWSER_DATA_DIR` (default `build/browser-data`, configurable via
`TRIPTYCH_BROWSER_DATA_ROOT`) under `make/browser-data.mk`. No tracked output
hash descriptor or two-cold-build recording pass is maintained.
"""
from __future__ import annotations

import argparse
import ast
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from functools import lru_cache
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import secrets
import shutil
import stat
import subprocess
import sys
from typing import Any, Iterator

DRIVER_RELATIVE = "make/browser-data.mk"
MODULE_RELATIVE = "scripts/_browser_data.py"
STAMPS_DIR = ".stamps"
DELIVERIES = frozenset({"browser-data", "site-build"})

_HELD: ContextVar[dict[str, "BrowserData"]] = ContextVar("browser_data_held", default={})

# Provider review and bookkeeping records that change with publications and are
# never opened by browser-data producers.
_REVIEW_RECORDS = (
    "src/sources/inventories/classification-review-v1.toml",
    "src/sources/inventories/claude-classification-review-v1.toml",
    "src/sources/inventories/claude-publications-v1.toml",
    "src/sources/inventories/gemini-classification-review-v1.toml",
    "src/sources/inventories/gemini-publications-v1.toml",
    "src/sources/inventories/publications-v1.toml",
    "src/sources/inventories/source-family-migration-v1.toml",
)

# Historical research reviews and stage-coverage audits are validated by
# source-library (which act-history, propers, and sources load), but are never
# read by tools/mass-ordinary.
_ORDINARY_EXCLUDES = (
    *_REVIEW_RECORDS,
    "src/sources/inventories/eucharistic-research-reviews",
    "src/sources/inventories/eucharistic-stage-coverage-v1.json",
)

_EVALUATION_ARCHIVES = (
    "src/gpt/**/evaluations",
    "src/claude/**/evaluations",
    "src/gemini/**/evaluations",
)


@lru_cache(maxsize=None)
def _exclusion_pattern(excludes: tuple[str, ...]) -> re.Pattern[str] | None:
    if not excludes:
        return None

    def _pattern(path: str) -> str:
        parts = path.split("/")
        return "".join(
            "(?:[^/]+/)*?" if part == "**" else re.escape(part) + ("/" if i < len(parts) - 1 else "")
            for i, part in enumerate(parts)
        )

    return re.compile("(" + "|".join(_pattern(p) for p in excludes) + ")(?:/|$)")


def excluded_root(name: str, excludes) -> str | None:
    """Return the declared exclusion root at or above `name`, or None."""
    pattern = _exclusion_pattern(tuple(excludes))
    found = pattern.match(name) if pattern is not None else None
    return found.group(1) if found else None

_BROAD = ("src/sources", "src/gpt", "src/claude", "src/gemini", "src/common", "web")
_LIBRARY = ("src/sources", "src/gpt", "src/claude", "src/gemini")
_CALENDAR = ("src/sources/calendars",)
_DESIGNATORS = ("src/sources/inventories/missal-designators-v1.toml",)

_BIBLE_WORKS = (
    "src/sources/works/catholic-church/vulgata-clementina",
    "src/sources/works/church-of-england/king-james-version",
    "src/sources/works/convocation-of-canterbury/revised-version",
    "src/sources/works/ebible-org/world-english-bible",
    "src/sources/works/english-college-of-douay/douay-rheims-bible",
    "src/sources/works/felix-torres-amat/sagrada-biblia",
    "src/sources/works/ronald-conte/catholic-public-domain-version",
)

_ORDINARY_WORKS = (
    "src/sources/works/anonymous/antiphonarium-wroclaw-r503",
    "src/sources/works/anselm-schott/das-vollstandige-romische-messbuch",
    "src/sources/works/archdiocese-of-milan/missale-ambrosianum",
    "src/sources/works/catholic-church/breviarium-romanum",
    "src/sources/works/catholic-church/missale-romanum",
    "src/sources/works/catholic-church/vulgata-clementina",
    "src/sources/works/eugene-cummiskey/roman-missal-english-laity",
    "src/sources/works/francis-xavier-lasance/the-new-roman-missal",
    "src/sources/works/gaspar-lefebvre/daily-missal-with-vespers",
    "src/sources/works/holy-see/notitiae",
    "src/sources/works/international-commission-on-english-in-the-liturgy/music-for-the-roman-missal",
    "src/sources/works/remigio-vilarino/devocionario-completo",
    "src/sources/works/triptych/english-completion-20261029-ordinary-chrism",
    "src/sources/works/triptych/english-completion-20261029-ordinary-joseph",
    "src/sources/works/triptych/english-completion-20261029-ordinary-joseph-preface-may1",
    "src/sources/works/triptych/english-completion-20261030-kyrie-sixfold-study-arrangement",
    "src/sources/works/triptych/ordinary-study-spanish",
    "src/sources/works/triptych/postconciliar-coldrev-2026-11-25-ordinary-qpd",
    "src/sources/works/triptych/postconciliar-coldrev-2026-11-25-prefaces",
    "src/sources/works/triptych/postconciliar-common-communicantes-study-english-20261030",
    "src/sources/works/triptych/postconciliar-kyrie-greek-study-arrangement",
    "src/sources/works/triptych/postconciliar-ordinary-ancient-frames-study-english-20261030",
    "src/sources/works/triptych/postconciliar-ordinary-domine-qui-dixisti-study-english-20261030",
    "src/sources/works/triptych/postconciliar-ordinary-fraction-perceptio-study-english-20261114",
    "src/sources/works/triptych/postconciliar-ordinary-lava-me-study-english-20261112",
    "src/sources/works/triptych/postconciliar-ordinary-peace-invitation-study-english-20261030",
    "src/sources/works/triptych/postconciliar-ordinary-supplices-study-english-20261030",
    "src/sources/works/triptych/roman-1962-ordinary-editorial-projection",
    "src/sources/works/triptych/roman-1962-ordinary-preface-rubrics-study-english-20261114",
    "src/sources/works/triptych/roman-1962-ordinary-study-english-20261223",
)

_CHRONOLOGY_AND_BIBLE_WORKS = tuple(sorted({
    *_BIBLE_WORKS,
    "src/sources/works/augustine/de-consensu-evangelistarum",
    "src/sources/works/augustine/enarrationes-in-psalmos",
    "src/sources/works/catholic-encyclopedia/alphabetical-index",
    "src/sources/works/catholic-encyclopedia/volume-1",
    "src/sources/works/catholic-encyclopedia/volume-2",
    "src/sources/works/catholic-encyclopedia/volume-3",
    "src/sources/works/catholic-encyclopedia/volume-4",
    "src/sources/works/catholic-encyclopedia/volume-5",
    "src/sources/works/catholic-encyclopedia/volume-6",
    "src/sources/works/catholic-encyclopedia/volume-7",
    "src/sources/works/catholic-encyclopedia/volume-8",
    "src/sources/works/catholic-encyclopedia/volume-9",
    "src/sources/works/catholic-encyclopedia/volume-10",
    "src/sources/works/catholic-encyclopedia/volume-11",
    "src/sources/works/catholic-encyclopedia/volume-12",
    "src/sources/works/catholic-encyclopedia/volume-13",
    "src/sources/works/catholic-encyclopedia/volume-14",
    "src/sources/works/catholic-encyclopedia/volume-15",
    "src/sources/works/cornelius-a-lapide/commentaria-in-omnes-divi-pauli-epistolas",
    "src/sources/works/eusebius/ecclesiastical-history",
    "src/sources/works/george-leo-haydock/douay-rheims-with-haydock-commentary",
    "src/sources/works/jerome/de-viris-illustribus",
    "src/sources/works/pontifical-biblical-commission/de-auctore-tempore-et-veritate-evangeliorum-marci-et-lucae",
    "src/sources/works/robert-bellarmine/commentary-on-the-book-of-psalms",
    "src/sources/works/united-states-conference-of-catholic-bishops/new-american-bible-revised-edition",
}))

_SANCTUARY_WORKS = (
    "src/sources/works/adrian-fortescue/ceremonies-of-the-roman-rite-described",
    "src/sources/works/benziger-brothers/catalogue-of-vestments-banners-and-regalia",
    "src/sources/works/benziger-brothers/church-goods-catalogue",
    "src/sources/works/catholic-church/caeremoniale-episcoporum",
    "src/sources/works/catholic-church/codex-iuris-canonici-1917",
    "src/sources/works/catholic-church/graduale-romanum",
    "src/sources/works/catholic-church/missale-romanum",
    "src/sources/works/catholic-church/ordo-hebdomadae-sanctae-instauratus",
    "src/sources/works/catholic-church/pontificale-romanum",
    "src/sources/works/catholic-church/rituale-romanum",
    "src/sources/works/catholic-church/rubricae-breviarii-et-missalis-romani",
    "src/sources/works/catholic-encyclopedia/volume-3",
    "src/sources/works/catholic-encyclopedia/volume-4",
    "src/sources/works/catholic-encyclopedia/volume-9",
    "src/sources/works/catholic-encyclopedia/volume-13",
    "src/sources/works/gabriel-chow-hoi-yan/basilicas-historical-and-canonical-development",
    "src/sources/works/gorham-manufacturing-company/ecclesiastical-department",
    "src/sources/works/holy-see/acta-apostolicae-sedis",
    "src/sources/works/immanuel-moses-casanowicz/collections-of-objects-of-religious-ceremonial",
    "src/sources/works/joseph-braun/die-liturgische-gewandung",
    "src/sources/works/joseph-braun/handbuch-der-paramentik",
    "src/sources/works/library-of-congress/roman-catholic-cathedral-of-baltimore-archbishops-throne",
    "src/sources/works/maximilian775/bishop-watterson-bugia-photograph",
    "src/sources/works/metropolitan-museum-of-art/censer-464340",
    "src/sources/works/metropolitan-museum-of-art/chalice-and-paten-463080",
    "src/sources/works/metropolitan-museum-of-art/chasuble-226962",
    "src/sources/works/metropolitan-museum-of-art/chasuble-stole-and-maniple-157834",
    "src/sources/works/metropolitan-museum-of-art/crozier-with-lamb-of-god-471458",
    "src/sources/works/metropolitan-museum-of-art/crucifix-469881",
    "src/sources/works/metropolitan-museum-of-art/cruet-467483",
    "src/sources/works/metropolitan-museum-of-art/faldstool-193332",
    "src/sources/works/metropolitan-museum-of-art/incense-boat-and-spoon-236950",
    "src/sources/works/metropolitan-museum-of-art/lavabo-basin-188520",
    "src/sources/works/metropolitan-museum-of-art/maniple-226963",
    "src/sources/works/metropolitan-museum-of-art/mitre-227306",
    "src/sources/works/metropolitan-museum-of-art/pair-of-altar-cruets-200141",
    "src/sources/works/metropolitan-museum-of-art/stole-226965",
    "src/sources/works/nikolaus-gihr/the-holy-sacrifice-of-the-mass",
    "src/sources/works/papal-documents/1918-08-19-papal-benedict-xv-hf-ben-xv-apl-19180819-molis-amplitudine-26509386",
    "src/sources/works/sailko/pisa-pontifical-sandals-photograph",
    "src/sources/works/thomas-aquinas/summa-theologiae",
    "src/sources/works/united-states-patent-office/patent-717186",
    "src/sources/works/william-durandus/rationale-divinorum-officiorum",
    "src/sources/works/william-j-hirten-company/hirten-church-goods",
)

_PUBLICATION_SOURCES = (
    "src/gpt",
    "src/claude",
    "src/gemini",
    "src/common",
    "src/sources/bibles",
    "src/sources/calendars",
    "src/sources/chronology",
    *sorted({*_CHRONOLOGY_AND_BIBLE_WORKS, *_SANCTUARY_WORKS}),
)

_LATIN_AUTHORITIES = (
    "workflows/reviews/missal-reader-resume-2026-11-12/roman-six/finite-latin-authority-v4.json",
    "workflows/reviews/missal-reader-completion-2026-10-26/gregem-damasus-qualified-rights-adoption.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/pius-secret/finite-latin-authority-v6.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-six/finite-latin-authority.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-six/root-code-adoption.json",
    "workflows/reviews/modern-source-completion-2026-11-13/ordinary-time-six/root-source-admission.json",
    "workflows/reviews/modern-source-completion-2026-11-13/ordinary-time-six/independent-latin-review.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-ten/finite-latin-authority.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-ten/code-runtime-adoption.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-ten/source-contract-adoption.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/postconciliar-ten/body-merits-adoption.json",
)

_EXECUTION_AUTHORITIES = (
    "workflows/reviews/reader-completion-2026-10-26/finite-name-two-authority.json",
    "workflows/reviews/reader-completion-2026-10-26/finite-name-two-root-adoption.json",
    "workflows/reviews/reader-completion-2026-10-26/oration-execution-six-authority.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/authority-v2.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/authority-v4.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/authority-v5.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/authority-v6.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/authority-v7.json",
    "workflows/reviews/missal-english-completion-2026-11-12/postconciliar/lent-two-orations/actor-authority-v1.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/1946-formula-metadata-successor-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/data-source-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/final-authority-successor-delta.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/osp-source-frame-rebindings.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/osp-source-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/osp-spirit-metadata-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/osp-spirit-source-hooks.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/same-witness-formula-derivations.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/same-witness-formula-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/next-cohort/translation-binding-locator-successor-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/pius-secret/independent-family-review.json",
    "workflows/reviews/missal-reader-completion-2026-11-12/oration-conclusions/pius-secret/source-family-proposal.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/ferial-three/evidence/recipient-carrier-english-amendment.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/ferial-three/evidence/recipient-carrier-source-amendment.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/activation-plan.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/holy-name-locator-declaration.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/independent-case-1.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/independent-case-2.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/independent-case-3.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/independent-selected-review.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/latin-correction-declarations.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/root-admission.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/latin-two-holy-name/source-metadata-successor.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/oration-endings/study-conclusions/modern-legacy-26-review.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/oration-endings/study-conclusions/roman-study-3-review.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/pius-secret/expression-merits-admission.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/pius-secret/selected-source-comparison.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/pius-secret/source-and-english-review.json",
    "workflows/reviews/missal-reader-resume-2026-11-12/roman-six/source-and-english-review.json",
)


class DataError(ValueError):
    """Missing, unsafe, or invalid generated browser data."""


ProductError = DataError


@dataclass(frozen=True)
class BrowserData:
    data_root: Path
    files: dict[str, Path]
    delivery_by_path: dict[str, str]
    source_paths: set[str]
    projected_source_paths: set[str]
    identity: str

    @property
    def products_identity(self) -> str:
        return self.identity


VerifiedProducts = BrowserData


def _family(
    identifier: str,
    prefix: str,
    argv: list[str],
    trees: tuple[str, ...],
    files: tuple[str, ...] = (),
    *,
    excludes: tuple[str, ...] = (),
    delivery: str,
    adapter: str | None = None,
) -> dict[str, Any]:
    return {
        "id": identifier,
        "output_prefixes": (prefix,),
        "argv": tuple(argv),
        "input_trees": trees,
        "input_files": files,
        "exclude_paths": excludes,
        "delivery": delivery,
        "adapter": adapter,
    }


FAMILIES: tuple[dict[str, Any], ...] = (
    _family(
        "bibles",
        "bibles.json",
        ["tools/index-bible", "manifest", "--bible-root", "{root}/src/sources/bibles"],
        ("src/sources/bibles",),
        delivery="browser-data",
    ),
    _family(
        "encyclicals",
        "encyclicals",
        ["scripts/_encyclicals.py", "--root", "{root}", "structure"],
        ("src/sources/papal-documents", "release/papal-documents"),
        ("release/papal-documents.json",),
        delivery="browser-data",
    ),
    _family(
        "act-history",
        "structure/act-history",
        ["tools/act-history", "structure"],
        _BROAD,
        ("guidance/liturgical-text-publication-policy.md",),
        excludes=_REVIEW_RECORDS,
        delivery="browser-data",
        adapter="scripts/_act_history_replay.py",
    ),
    _family(
        "calendar",
        "structure/calendar",
        [
            "tools/calendar-days",
            "structure",
            "--root",
            "{root}/src/sources/calendars",
            # Each calendar's own years: `civil_years` in its rubrics.yaml.
        ],
        _CALENDAR,
        _DESIGNATORS,
        delivery="browser-data",
    ),
    _family(
        "catena",
        "structure/catena",
        ["scripts/_catena.py", "--root", "{root}", "structure"],
        ("src/sources/bibles", "src/sources/commentary", "src/sources/works"),
        (
            "src/web/browser/catena/catena-model.js",
            "src/sources/inventories/author-standing-v1.toml",
            "src/sources/inventories/catena-reader-notes-v1.toml",
            "src/sources/inventories/catena-text-marks-v1.toml",
            "src/sources/inventories/catena-work-dates-v1.toml",
            "src/sources/inventories/noncommercial-permissions-v1.json",
        ),
        delivery="browser-data",
    ),
    _family(
        "documents",
        "structure/documents",
        ["tools/document-library", "structure"],
        (*_PUBLICATION_SOURCES, "web", "workflows/fragments", "workflows/pipelines", "workflows/schema", "release/publications"),
        (
            "src/web/browser/texts/catalogue-model.js",
            *_DESIGNATORS,
            "guidance/liturgy/postconciliar-propers-registry.md",
            "release/site-languages.toml",
        ),
        delivery="browser-data",
    ),
    _family(
        "ordinary",
        "structure/ordinary",
        ["tools/mass-ordinary", "structure", "--root", "{root}/src/sources"],
        ("src/sources/calendars", "src/sources/inventories", *_ORDINARY_WORKS),
        excludes=_ORDINARY_EXCLUDES,
        delivery="browser-data",
    ),
    _family(
        "paragraphs",
        "structure/paragraphs",
        ["scripts/_catena.py", "--root", "{root}", "paragraphs"],
        ("src/sources/bibles/clementine-vulgate", *_BIBLE_WORKS),
        delivery="browser-data",
    ),
    _family(
        "propers",
        "structure/propers",
        ["tools/mass-propers", "structure", "--root", "{root}/src/sources/calendars"],
        _LIBRARY,
        (*_LATIN_AUTHORITIES, *_EXECUTION_AUTHORITIES),
        excludes=_REVIEW_RECORDS,
        delivery="browser-data",
    ),
    _family(
        "readings",
        "structure/readings",
        ["tools/reading-plan", "structure", "--root", "{root}/src/sources/reading-plans"],
        ("src/sources/reading-plans", *_BIBLE_WORKS),
        delivery="browser-data",
    ),
    _family(
        "rubrics",
        "structure/rubrics",
        ["tools/calendar-rubrics", "structure", "--root", "{root}/src/sources/calendars"],
        _CALENDAR,
        _DESIGNATORS,
        delivery="browser-data",
    ),
    _family(
        "sources",
        "structure/sources",
        ["tools/source-reader", "structure", "--strict"],
        _BROAD,
        _LATIN_AUTHORITIES,
        excludes=_REVIEW_RECORDS,
        delivery="browser-data",
    ),
    _family(
        "web-editions",
        "web-editions",
        ["tools/web-edition", "products", "--incremental"],
        (*_PUBLICATION_SOURCES, "release/publications"),
        (*_DESIGNATORS, "guidance/liturgy/postconciliar-propers-registry.md", "release/site-languages.toml"),
        delivery="site-build",
    ),
)

FAMILY_BY_ID: dict[str, dict[str, Any]] = {family["id"]: family for family in FAMILIES}
FAMILY_IDS: tuple[str, ...] = tuple(family["id"] for family in FAMILIES)


# Guard blocking historical papal input originals during generation; producers
# must consume attested input records instead.
_ORIGINAL_INPUT_GUARD = r'''
import os
import sys

_original_root = os.path.join(sys.argv[1], "release", "papal-documents", "inputs")
_original_roots = (os.path.abspath(_original_root), os.path.realpath(_original_root))

def _guard_original(path, directory=None):
    if isinstance(path, int):
        return
    path = os.fsdecode(path)
    if not os.path.isabs(path):
        if directory is None:
            path = os.path.join(os.getcwd(), path)
        else:
            try:
                parent = os.readlink("/proc/self/fd/" + str(directory))
            except OSError as error:
                raise PermissionError("producer cannot resolve a descriptor-relative input") from error
            path = os.path.join(parent, path)
    candidates = (os.path.abspath(path), os.path.realpath(path))
    if any(candidate == root or candidate.startswith(root + os.sep)
           for candidate in candidates for root in _original_roots):
        raise PermissionError("producer may not open historical input originals; use attested input-records")

def _audit_original(event, arguments):
    if event == "open":
        _guard_original(arguments[0])

_system_open = os.open
def _descriptor_open(path, flags, mode=0o777, *, dir_fd=None):
    _guard_original(path, dir_fd)
    return _system_open(path, flags, mode, dir_fd=dir_fd)

os.open = _descriptor_open
sys.addaudithook(_audit_original)
'''


def _absolute(path: Path) -> Path:
    return Path(os.path.abspath(path))


def _is_json_output(name: str) -> bool:
    return name.endswith(".json") or name.endswith(".json.gz")


def _safe_directory(path: Path, *, create: bool = False) -> Path:
    path = _absolute(path)
    descriptor = os.open("/", os.O_RDONLY | os.O_DIRECTORY)
    try:
        for part in path.parts[1:]:
            if create:
                try:
                    os.mkdir(part, dir_fd=descriptor)
                except FileExistsError:
                    pass
            child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=descriptor)
            os.close(descriptor)
            descriptor = child
    except OSError as error:
        raise DataError(f"missing or unsafe browser data directory: {path}: {error.strerror}") from error
    finally:
        os.close(descriptor)
    return path


def browser_data_root(root: Path, *, data_root: Path | str | None = None, cache_root: Path | str | None = None) -> Path:
    """Resolve the Make-managed browser data directory for this repository."""
    root = _absolute(root)
    selected = data_root if data_root is not None else cache_root
    if selected is None:
        env = os.environ.get("TRIPTYCH_BROWSER_DATA_ROOT", "").strip()
        selected = env if env else "build/browser-data"
    path = Path(selected).expanduser()
    path = _absolute(path if path.is_absolute() else root / path)
    tracked_legacy = _absolute(root / "src/web/data")
    if path == tracked_legacy or tracked_legacy in path.parents:
        raise DataError("browser data root must stay outside tracked src/web/data")
    return path


def committed_data_root(root: Path, *, cache_root: Path | str | None = None) -> Path:
    return browser_data_root(root, cache_root=cache_root)


def working_data_root(root: Path, *, cache_root: Path | str | None = None) -> Path:
    return browser_data_root(root, cache_root=cache_root)


current_data_root = committed_data_root
default_data_root = committed_data_root


def assert_working_output(root: Path, target: Path) -> Path:
    """Ensure a producer destination follows no symlinks and avoids tracked src/web/data.

    A relative destination is the caller's: it starts from the working
    directory, as a shell user means it, and never from the repository.
    """
    root = _absolute(root)
    target = _absolute(target)
    existing = target
    while not existing.exists() and not existing.is_symlink():
        existing = existing.parent
    _safe_directory(existing if existing.is_dir() else existing.parent)
    if existing.is_symlink():
        raise DataError("producer output must not follow a symlink")
    tracked_legacy = _absolute(root / "src/web/data")
    if target == tracked_legacy or tracked_legacy in target.parents:
        raise DataError("producer --out must use a working directory outside tracked src/web/data")
    return target


def _rights(body: bytes) -> bytes:
    """Omit only generated SHA table rows; preserve headings and policy prose."""
    text = body.decode("utf-8")
    header = "## Exact approved reader-facing site sources"
    if header not in text:
        return body
    pattern = re.compile(r"(^" + re.escape(header) + r"\s*$)([\s\S]*?)(?=^## |\Z)", re.MULTILINE)
    matches = list(pattern.finditer(text))
    if len(matches) != 1:
        raise DataError("rights record must have exactly one generated site-source section")

    def omit(match):
        lines = []
        for line in match[2].splitlines(keepends=True):
            if re.fullmatch(r"\| `[^`]+` \| `[0-9a-f]{64}` \|\s*", line):
                continue
            lines.append(line)
        return match[1] + "".join(lines)

    return pattern.sub(omit, text).encode("utf-8")


def _excluded_path(path: str, excludes: tuple[str, ...]) -> bool:
    if (
        path == "src/web/data"
        or path.startswith("src/web/data/")
        or path == "src/index"
        or path.startswith("src/index/")
        or path == "release/papal-documents/inputs"
        or path.startswith("release/papal-documents/inputs/")
        or path.startswith("tools/tests/")
        or "/__pycache__/" in path
        or path.endswith((".pyc", ".pyo"))
    ):
        return True
    parts = path.split("/")
    if len(parts) >= 3 and parts[0] == "src" and parts[1] in {"gpt", "claude", "gemini"} and "evaluations" in parts[2:]:
        return True
    return any(path == exc or path.startswith(exc + "/") for exc in excludes)


_DYNAMIC_CODE_EDGES: dict[str, tuple[str, ...]] = {
    "scripts/_act_history_replay.py": ("tools/act-history",),
    "scripts/_catena.py": ("tools/source-library", "tools/source-reader"),
    "scripts/_eucharistic_texts.py": ("tools/source-library",),
    "scripts/_proper_latin.py": ("tools/source-library",),
    "scripts/_document_schema.py": ("tools/source-library", "scripts/document_schema_checks"),
    "scripts/_document_types.py": ("scripts/document_projections",),
    "scripts/_edition_revision.py": ("tools/render-sanctuary-dictionary",),
    "scripts/_proper_chronology_inputs.py": ("tools/citations",),
    "scripts/_native_print_artwork.py": ("tools/render-sanctuary-dictionary", "tools/web-edition"),
    "scripts/document_schema_checks/liturgy.py": (
        "tools/check-curriculum-structure",
        "tools/check-proper-components",
        "tools/check-content-preflight",
        "tools/calendar-spine",
    ),
    "tools/index-bible": ("tools/mass-propers", "tools/citations"),
    "tools/mass-propers": ("tools/calendar-rubrics", "tools/citations"),
    "tools/source-reader": ("tools/source-library",),
    "tools/web-edition": ("scripts/web-shim.tex",),
}


def _is_family_lock_file(path: str) -> bool:
    return (
        "/" not in path
        and path != "requirements-tui.txt"
        and (
            (path.startswith("requirements") and path.endswith(".txt"))
            or path.endswith((".lock", "-lock.json"))
        )
    )


def _is_python_code_path(rel: str) -> bool:
    if rel.endswith(".py"):
        return True
    parts = PurePosixPath(rel).parts
    return len(parts) == 2 and parts[0] == "tools" and "." not in parts[1]


def _resolve_module_candidates(root: Path, base: PurePosixPath, parts: tuple[str, ...], names: tuple[str, ...] = ()) -> list[str]:
    hits: list[str] = []
    # Include enclosing package __init__.py files when present.
    cur = base
    for part in parts[:-1]:
        cur = cur / part
        init_rel = (cur / "__init__.py").as_posix()
        if (root / init_rel).is_file():
            hits.append(init_rel)
    target = base.joinpath(*parts) if parts else base
    for suffix in (".py", "/__init__.py"):
        rel = (target.as_posix() + suffix).lstrip("/")
        if rel and (root / rel).is_file():
            hits.append(rel)
    for name in names:
        if not name or name == "*":
            continue
        sub = target / name
        for suffix in (".py", "/__init__.py"):
            rel = (sub.as_posix() + suffix).lstrip("/")
            if rel and (root / rel).is_file():
                hits.append(rel)
    return hits


def _family_code_files(root: Path, family: dict[str, Any]) -> frozenset[str]:
    """Resolve the local producer code closure for one browser-data family."""
    seeds: list[str] = [MODULE_RELATIVE, DRIVER_RELATIVE]
    if family.get("argv"):
        seeds.append(family["argv"][0])
    if family.get("adapter"):
        seeds.append(family["adapter"])

    found: set[str] = set()
    queue: list[str] = []

    def enqueue(rel: str) -> None:
        rel = PurePosixPath(rel).as_posix()
        if rel in found or _excluded_path(rel, family["exclude_paths"]):
            return
        full = root / rel
        if full.is_symlink() or not full.exists():
            return
        if full.is_dir():
            for child in sorted(full.rglob("*.py")):
                if not child.is_symlink() and child.is_file():
                    enqueue(child.relative_to(root).as_posix())
            return
        if full.is_file():
            found.add(rel)
            queue.append(rel)

    for seed in seeds:
        enqueue(seed)

    while queue:
        rel = queue.pop()
        for edge in _DYNAMIC_CODE_EDGES.get(rel, ()):
            enqueue(edge)
        if not _is_python_code_path(rel):
            continue
        try:
            tree = ast.parse((root / rel).read_text(encoding="utf-8"), filename=rel)
        except (OSError, UnicodeDecodeError, SyntaxError):
            continue
        current_dir = PurePosixPath(rel).parent
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    parts = tuple(p for p in alias.name.split(".") if p)
                    for base in (PurePosixPath(""), PurePosixPath("scripts"), PurePosixPath("tools")):
                        for hit in _resolve_module_candidates(root, base, parts):
                            enqueue(hit)
            elif isinstance(node, ast.ImportFrom):
                names = tuple(alias.name for alias in node.names)
                parts = tuple(p for p in (node.module or "").split(".") if p)
                if node.level > 0:
                    base = current_dir
                    for _ in range(node.level - 1):
                        base = base.parent
                    for hit in _resolve_module_candidates(root, base, parts, names):
                        enqueue(hit)
                else:
                    for base in (PurePosixPath(""), PurePosixPath("scripts"), PurePosixPath("tools")):
                        for hit in _resolve_module_candidates(root, base, parts, names):
                            enqueue(hit)

    return frozenset(found)


def _matches_family(path: str, family: dict[str, Any], code_files: frozenset[str]) -> bool:
    if _excluded_path(path, family["exclude_paths"]):
        return False
    if path in family["input_files"] or path in code_files:
        return True
    if any(path == tree or path.startswith(tree + "/") for tree in family["input_trees"]):
        return True
    return _is_family_lock_file(path)


def _family_pathspecs(root: Path, family: dict[str, Any], code_files: frozenset[str]) -> list[str]:
    specs: list[str] = []
    seen: set[str] = set()
    candidates = [
        *family["input_trees"],
        *family["input_files"],
        *sorted(code_files),
    ]
    for entry in os.scandir(root):
        if entry.is_file(follow_symlinks=False) and _is_family_lock_file(entry.name):
            candidates.append(entry.name)
    for item in candidates:
        if item not in seen and (root / item).exists():
            seen.add(item)
            specs.append(item)
    return specs


def _git_snapshot(root: Path, pathspecs: list[str] | None = None) -> tuple[dict[str, str], set[str], set[str]] | None:
    """Return (tracked_oids, dirty_or_untracked, deleted) from Git index."""
    if not (root / ".git").exists():
        return None
    tail = ["--", *pathspecs] if pathspecs else []
    ls = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-s", "-z", *tail],
        capture_output=True,
        check=False,
    )
    if ls.returncode != 0:
        return None
    tracked: dict[str, str] = {}
    for record in ls.stdout.split(b"\0"):
        if not record:
            continue
        meta, _, raw_path = record.partition(b"\t")
        parts = meta.split(b" ")
        if len(parts) < 2 or not raw_path:
            continue
        tracked[raw_path.decode("utf-8", "surrogateescape")] = parts[1].decode("ascii")
    status = subprocess.run(
        ["git", "-C", str(root), "status", "--porcelain=v1", "-z", "--untracked-files=all", *tail],
        capture_output=True,
        check=False,
    )
    if status.returncode != 0:
        return None
    dirty: set[str] = set()
    deleted: set[str] = set()
    entries = status.stdout.split(b"\0")
    i = 0
    while i < len(entries):
        item = entries[i]
        i += 1
        if len(item) < 4:
            continue
        xy = item[:2].decode("ascii", "replace")
        rel = item[3:].decode("utf-8", "surrogateescape")
        if "R" in xy or "C" in xy:
            if i < len(entries):
                orig = entries[i].decode("utf-8", "surrogateescape")
                i += 1
                deleted.add(orig)
        if xy[1] == "D" or (xy[0] == "D" and xy[1] == " "):
            deleted.add(rel)
        else:
            dirty.add(rel)
    return tracked, dirty, deleted


def _hash_working_file(root: Path, rel: str) -> str:
    path = root / rel
    if path.is_symlink() or not path.is_file():
        raise DataError(f"canonical input must be a regular file: {rel}")
    data = path.read_bytes()
    if rel.startswith("release/rights/"):
        data = _rights(data)
    return hashlib.sha256(data).hexdigest()


def _walk_matching_paths(root: Path, family: dict[str, Any], code_files: frozenset[str]) -> set[str]:
    found: set[str] = set()
    for tree in family["input_trees"]:
        base = root / tree
        if not base.exists():
            continue
        for current, dirs, files in os.walk(base, followlinks=False):
            rel_dir = Path(current).relative_to(root).as_posix()
            dirs[:] = sorted(
                d for d in dirs
                if not _excluded_path(f"{rel_dir}/{d}", family["exclude_paths"])
                and not (Path(current) / d).is_symlink()
            )
            for name in files:
                rel = f"{rel_dir}/{name}"
                if _matches_family(rel, family, code_files):
                    found.add(rel)
    for rel in (*family["input_files"], *sorted(code_files)):
        if (root / rel).is_file() and _matches_family(rel, family, code_files):
            found.add(rel)
    for entry in os.scandir(root):
        if _matches_family(entry.name, family, code_files) and entry.is_file(follow_symlinks=False):
            found.add(entry.name)
    return found


def family_fingerprint(root: Path, family: dict[str, Any]) -> str:
    """Deterministic SHA-256 fingerprint of a family's current canonical inputs."""
    root = _safe_directory(root)
    digest = hashlib.sha256()
    spec = {
        "id": family["id"],
        "output_prefixes": family["output_prefixes"],
        "argv": family["argv"],
        "delivery": family["delivery"],
        "adapter": family["adapter"],
    }
    digest.update(json.dumps(spec, sort_keys=True, separators=(",", ":")).encode("utf-8"))
    digest.update(b"\n")
    code_files = _family_code_files(root, family)
    snapshot = _git_snapshot(root, _family_pathspecs(root, family, code_files))
    if snapshot is not None:
        tracked, dirty, deleted = snapshot
        candidates = (set(tracked) | dirty) - deleted
        rows = []
        for rel in sorted(p for p in candidates if _matches_family(p, family, code_files)):
            if rel in dirty or rel not in tracked or rel.startswith("release/rights/"):
                if not (root / rel).exists():
                    continue
                token = "sha256:" + _hash_working_file(root, rel)
            else:
                token = "git:" + tracked[rel]
            rows.append(f"{rel}\t{token}\n")
        for row in rows:
            digest.update(row.encode("utf-8"))
    else:
        for rel in sorted(_walk_matching_paths(root, family, code_files)):
            token = "sha256:" + _hash_working_file(root, rel)
            digest.update(f"{rel}\t{token}\n".encode("utf-8"))
    return digest.hexdigest()


def _is_generator_or_lock(rel: str) -> bool:
    if (
        rel.startswith("tools/tests/")
        or "/__pycache__/" in rel
        or rel.endswith((".pyc", ".pyo"))
    ):
        return False
    if rel == "Makefile" or rel.startswith(("make/", "scripts/", "tools/")):
        return True
    if "/" not in rel and (
        (rel.startswith("requirements") and rel.endswith(".txt"))
        or rel.endswith((".lock", "-lock.json"))
    ):
        return True
    return False


def canonical_source_paths(root: Path) -> set[str]:
    """Generator, Make, and lock paths feeding the Make-driven browser data stages."""
    root = _safe_directory(root)
    paths: set[str] = set()
    for tree in ("make", "scripts", "tools"):
        base = root / tree
        if not base.is_dir() or base.is_symlink():
            continue
        for current, dirs, files in os.walk(base, followlinks=False):
            rel_dir = Path(current).relative_to(root).as_posix()
            dirs[:] = sorted(
                d for d in dirs
                if d != "__pycache__"
                and f"{rel_dir}/{d}" != "tools/tests"
                and not (Path(current) / d).is_symlink()
            )
            for name in files:
                rel = f"{rel_dir}/{name}"
                if _is_generator_or_lock(rel) and not (Path(current) / name).is_symlink():
                    paths.add(rel)
    for entry in os.scandir(root):
        if _is_generator_or_lock(entry.name) and entry.is_file(follow_symlinks=False):
            paths.add(entry.name)
    return paths


def _projected_source_paths(root: Path) -> set[str]:
    projected: set[str] = set()
    if (root / "release/public-alpha.json").is_file():
        projected.add("release/public-alpha.json")
    rights_dir = root / "release/rights"
    if rights_dir.is_dir() and not rights_dir.is_symlink():
        for entry in os.scandir(rights_dir):
            if entry.is_file(follow_symlinks=False):
                projected.add(f"release/rights/{entry.name}")
    return projected


def _scan_prefix(data_root: Path, prefix: str) -> dict[str, Path]:
    target = data_root / prefix
    if target.is_symlink():
        raise DataError(f"browser data output is a symlink: {prefix}")
    if not target.exists():
        raise DataError(f"missing browser data output: {prefix}")
    files: dict[str, Path] = {}
    if target.is_file():
        if not _is_json_output(target.name):
            raise DataError(f"browser data output is not JSON: {prefix}")
        files[prefix] = target
        return files
    if not target.is_dir():
        raise DataError(f"browser data output is neither file nor directory: {prefix}")
    for current, dirs, names in os.walk(target, followlinks=False):
        dirs.sort()
        for d in dirs:
            if (Path(current) / d).is_symlink():
                raise DataError(f"browser data directory contains symlink: {Path(current, d).relative_to(data_root)}")
        for name in sorted(names):
            full = Path(current) / name
            rel = full.relative_to(data_root).as_posix()
            if full.is_symlink() or not full.is_file() or not _is_json_output(name):
                raise DataError(f"invalid browser data member: {rel}")
            files[rel] = full
    if not files:
        raise DataError(f"browser data output directory is empty: {prefix}")
    return files


def _family_present(data_root: Path, family: dict[str, Any]) -> bool:
    try:
        for prefix in family["output_prefixes"]:
            _scan_prefix(data_root, prefix)
        return True
    except DataError:
        return False


def _replace_prefix(stage: Path, data_root: Path, prefix: str) -> None:
    src = stage / prefix
    dst = data_root / prefix
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_file():
        if dst.is_dir() and not dst.is_symlink():
            shutil.rmtree(dst)
        os.replace(src, dst)
        return
    backup = dst.with_name(f".old-{dst.name}-{os.getpid()}-{secrets.token_hex(4)}")
    moved_old = False
    try:
        if dst.exists() or dst.is_symlink():
            os.replace(dst, backup)
            moved_old = True
        os.replace(src, dst)
    except Exception:
        if moved_old and not dst.exists() and backup.exists():
            os.replace(backup, dst)
        raise
    finally:
        if moved_old and backup.exists():
            if backup.is_dir() and not backup.is_symlink():
                shutil.rmtree(backup)
            else:
                backup.unlink(missing_ok=True)


def _run_producer(root: Path, out: Path, family: dict[str, Any], *, jobs: int | None = None) -> None:
    env = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "TRIPTYCH_BROWSER_DATA_ROOT": str(out),
    }
    if family["adapter"]:
        adapter = Path(family["adapter"])
        program = _ORIGINAL_INPUT_GUARD + "\n" + (
            "from pathlib import Path; import sys; "
            f"sys.path.insert(0, str(Path(sys.argv[1]) / {adapter.parent.as_posix()!r})); "
            f"from {adapter.stem} import _replay; "
            "_replay(Path(sys.argv[1]), Path(sys.argv[2]))"
        )
        command = [sys.executable, "-B", "-c", program, str(root), str(out)]
    else:
        args = [
            token.replace("{root}", str(root)).replace("{out}", str(out))
            for token in family["argv"]
        ]
        args[0] = str(root / args[0])
        if jobs is not None and family["id"] == "web-editions":
            args.extend(["--jobs", str(jobs)])
        if "--out" not in args:
            args.extend(["--out", str(out)])
        program = _ORIGINAL_INPUT_GUARD + (
            "\nimport runpy\n"
            "tool_arguments = sys.argv[2:]\n"
            "sys.path.insert(0, os.path.dirname(tool_arguments[0]))\n"
            "sys.argv = tool_arguments\n"
            "runpy.run_path(tool_arguments[0], run_name='__main__')\n"
        )
        command = [sys.executable, "-B", "-c", program, str(root), *args]
    result = subprocess.run(command, cwd=root, env=env, text=True, capture_output=True, check=False)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        raise DataError(f"{family['id']} producer failed (exit {result.returncode}): {detail[-3000:]}")


def build_family(
    root: Path,
    family_id: str,
    *,
    data_root: Path | str | None = None,
    jobs: int | None = None,
    force: bool = False,
) -> dict[str, Any]:
    """Deterministically build one browser data family if stale or absent."""
    if family_id not in FAMILY_BY_ID:
        raise DataError(f"unknown browser data family: {family_id}")
    root = _safe_directory(root)
    family = FAMILY_BY_ID[family_id]
    dest = _safe_directory(browser_data_root(root, data_root=data_root), create=True)
    stamps = _safe_directory(dest / STAMPS_DIR, create=True)
    fp_path = stamps / f"{family_id}.fingerprint"
    stamp_path = stamps / f"{family_id}.stamp"
    fp = family_fingerprint(root, family)
    if not force and fp_path.is_file() and stamp_path.is_file():
        if fp_path.read_text(encoding="ascii").strip() == fp and _family_present(dest, family):
            return {"family": family_id, "status": "current", "fingerprint": fp}

    if family_id == "web-editions":
        _run_producer(root, dest, family, jobs=jobs)
        for prefix in family["output_prefixes"]:
            _scan_prefix(dest, prefix)
    else:
        stage = dest / f".stage-{family_id}-{os.getpid()}-{secrets.token_hex(4)}"
        stage.mkdir(parents=True, exist_ok=False)
        try:
            _run_producer(root, stage, family, jobs=jobs)
            emitted: set[str] = set()
            for current, _, names in os.walk(stage, followlinks=False):
                for name in names:
                    emitted.add(Path(current, name).relative_to(stage).as_posix())
            owned: set[str] = set()
            for prefix in family["output_prefixes"]:
                owned.update(_scan_prefix(stage, prefix))
            extra = emitted - owned
            if extra:
                raise DataError(f"{family_id} producer wrote outside its prefix: {sorted(extra)[:4]}")
            for prefix in family["output_prefixes"]:
                _replace_prefix(stage, dest, prefix)
        finally:
            if stage.exists():
                shutil.rmtree(stage, ignore_errors=True)

    tmp_fp = stamps / f".{family_id}.fingerprint.{os.getpid()}"
    tmp_fp.write_text(fp + "\n", encoding="ascii")
    os.replace(tmp_fp, fp_path)
    stamp_path.write_text(fp + "\n", encoding="ascii")
    return {"family": family_id, "status": "built", "fingerprint": fp}


def _select_families(families: tuple[str, ...] | list[str] | set[str] | None) -> tuple[dict[str, Any], ...]:
    if families is None:
        return FAMILIES
    unknown = set(families) - set(FAMILY_BY_ID)
    if unknown:
        raise DataError(f"unknown browser data families: {sorted(unknown)}")
    selected = set(families)
    return tuple(f for f in FAMILIES if f["id"] in selected)


def load_browser_data(
    root: Path,
    *,
    families: tuple[str, ...] | list[str] | set[str] | None = None,
    data_root: Path | str | None = None,
    include_source_paths: bool = True,
) -> BrowserData:
    """Load Make-built browser data directly without descriptor checks or copying."""
    root = _safe_directory(root)
    dest = browser_data_root(root, data_root=data_root)
    if not dest.is_dir() or dest.is_symlink():
        raise DataError(
            f"browser data is absent at {dest}; run `make prepare-browser-data` first"
        )
    selected = _select_families(families)
    files: dict[str, Path] = {}
    delivery_by_path: dict[str, str] = {}
    stamps = dest / STAMPS_DIR
    identity_hash = hashlib.sha256()
    for family in selected:
        for prefix in family["output_prefixes"]:
            try:
                found = _scan_prefix(dest, prefix)
            except DataError as error:
                raise DataError(
                    f"{error}; run `make browser-data-{family['id']}` or `make prepare-browser-data`"
                ) from error
            for rel, full in found.items():
                files[rel] = full
                delivery_by_path[rel] = family["delivery"]
        fp_file = stamps / f"{family['id']}.fingerprint"
        if fp_file.is_file():
            identity_hash.update(f"{family['id']}:{fp_file.read_text(encoding='ascii').strip()}\n".encode("ascii"))
        else:
            for rel in sorted(p for p in files if any(p == pref or p.startswith(pref + "/") for pref in family["output_prefixes"])):
                identity_hash.update(f"{rel}:{files[rel].stat().st_size}\n".encode("utf-8"))
    source_paths = canonical_source_paths(root) if include_source_paths else set()
    return BrowserData(
        data_root=dest,
        files=files,
        delivery_by_path=delivery_by_path,
        source_paths=source_paths,
        projected_source_paths=_projected_source_paths(root),
        identity=identity_hash.hexdigest(),
    )


def require_browser_data(root: Path) -> BrowserData:
    key = str(_safe_directory(root))
    held = _HELD.get().get(key)
    if held is None:
        raise DataError("browser data requires an active open_browser_data context")
    return held


require_products = require_browser_data


@contextmanager
def open_browser_data(
    root: Path,
    *,
    families: tuple[str, ...] | list[str] | set[str] | None = None,
    product_ids: tuple[str, ...] | list[str] | set[str] | None = None,
    data_root: Path | str | None = None,
    cache_root: Path | str | None = None,
    include_source_paths: bool = True,
) -> Iterator[BrowserData]:
    """Open Make-built browser data for one operation (zero temp copying)."""
    selected = families if families is not None else product_ids
    chosen_root = data_root if data_root is not None else cache_root
    data = load_browser_data(
        root,
        families=selected,
        data_root=chosen_root,
        include_source_paths=include_source_paths,
    )
    key = str(_safe_directory(root))
    previous = _HELD.get()
    token = _HELD.set({**previous, key: data})
    try:
        yield data
    finally:
        _HELD.reset(token)


verified_products = open_browser_data


def prepare_via_make(
    root: Path,
    *,
    families: tuple[str, ...] | list[str] | None = None,
    data_root: Path | str | None = None,
) -> None:
    """Invoke Make to build the requested browser-data target(s)."""
    root = _safe_directory(root)
    dest = browser_data_root(root, data_root=data_root)
    targets = (
        [f"browser-data-{fid}" for fid in families]
        if families is not None
        else ["prepare-browser-data"]
    )
    make_bin = shutil.which("make") or "make"
    command = [
        make_bin,
        "--no-print-directory",
        "-C",
        str(root),
        f"BROWSER_DATA_DIR={dest}",
        *targets,
    ]
    result = subprocess.run(command, check=False)
    if result.returncode != 0:
        raise DataError(f"make {' '.join(targets)} failed with exit code {result.returncode}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Make-driven deterministic browser-data stage runner.")
    sub = parser.add_subparsers(dest="verb", required=True)
    build_cmd = sub.add_parser("build", help="Build one browser-data family into --out when stale.")
    build_cmd.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    build_cmd.add_argument("--family", required=True, choices=FAMILY_IDS)
    build_cmd.add_argument("--out", type=Path, default=None)
    build_cmd.add_argument("--jobs", type=int, default=None)
    build_cmd.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.verb == "build":
            report = build_family(
                args.root,
                args.family,
                data_root=args.out,
                jobs=args.jobs,
                force=args.force,
            )
            print(f"browser-data {report['family']}: {report['status']}", flush=True)
            return 0
    except DataError as error:
        print(f"browser-data: {error}", file=sys.stderr)
        return 1
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
