#!/usr/bin/env python3
"""The catena's edge from a held commentary fragment to the scripture it is on.

`guidance/catena.md` settles the design; this validates and derives it. The
short version of what was found and what follows:

The container already exists. A `passage` record in the source library holds a
fragment's text, its edition, its rights basis and its locator, and validates
every transcribed segment against hash-pinned bytes. Nothing had to be invented
for L3, and inventing a parallel record would have been a second copy of a
solved problem.

What did not exist is the edge. A passage's `locus` addresses the *commentary*
("11.7" is De civitate Dei XI.7), so no query could return the fragments on
Genesis 1. `src/sources/commentary/fragment-loci.yaml` is that edge, kept beside
the source records rather than inside them: adding a field to a passage would
move its `source_fingerprint`, and 101 tracked binding files pin fingerprints.

Three things this file refuses, because a catena that fakes its refusals is
worth less than an empty page:

* an extent in any numbering but `_projection.CANONICAL`, which is the whole of
  Rule 3 — a fragment stored against a bare "Psalm 9:22" is anchored to nothing;
* a fragment whose work-alias group reaches books its canonical title does not
  name, which is Rule 8 and TASK-100. `guidance/catena.md` records two such
  groups, Aquinas's and Theophylact's Pauline commentaries; both were fixed by a
  re-promoted harvest while this was being written, and one the design never
  recorded survives — Theodoret's commentary covers Jeremiah, Baruch and
  Lamentations and is filed under *Commentarius in Ieremiam*;
* a fragment whose passage record reaches, through its edition, a work that is
  not the work the fragment claims. That is not pedantry: the NPNF volumes are
  tracked as anthologies whose `responsible` is Philip Schaff, so a label
  derived from the container would print Schaff as the author of Augustine.

The author is derived here and stored nowhere. `work_id` names a work record and
its `responsible` is the author. A reviewed `work_alias` reconciles that identity
with the harvest's `work-aliases.yaml`. A source with no corresponding group
records the reason in `no_harvest_alias`.
"""
from __future__ import annotations

import argparse
import atexit
from collections import Counter
from collections.abc import MutableMapping
from concurrent.futures import ThreadPoolExecutor
from contextvars import ContextVar
import bisect
import copy
import csv
import functools
import importlib.machinery
import importlib.util
import json
import os
import pickle
import re
import subprocess
import sys
import tempfile
import tomllib
import zlib
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Iterable, NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

from _browser_data import ProductError, assert_working_output, committed_data_root, working_data_root  # noqa: E402
import _canon  # noqa: E402
import _catena_alignment  # noqa: E402
import _catena_notes  # noqa: E402
import _catena_products  # noqa: E402
import _catena_scope  # noqa: E402
import _catena_search  # noqa: E402
import _catena_snippets  # noqa: E402
import _gzip_packs  # noqa: E402
import _loci  # noqa: E402
import _paragraphs  # noqa: E402
import _parsed_cache  # noqa: E402
import _projection  # noqa: E402
import _psalms  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "triptych-commentary-fragment-loci/v1"

# The edge file, the alias table it references, and the bible whose book tokens
# and chapter counts define the canonical extents. The Clementine is the
# canonical Latin witness and declares `numbering: vulgate`, which is what
# `_projection.CANONICAL` projects into.
EDGES_RELATIVE = Path("src/sources/commentary/fragment-loci.yaml")
ALIASES_RELATIVE = Path("src/sources/commentary/work-aliases.yaml")
INDEX_RELATIVE = Path("src/sources/commentary/passage-commentary-index.yaml")
ABSENCES_RELATIVE = Path("src/sources/commentary/translation-absences.yaml")
ABSENCES_SCHEMA = "triptych-commentary-translation-absences/v1"

# A bounded search can locate an English lead without establishing a usable
# counterpart. Keep that distinct from a claim about publication or rights.
ABSENCE_FINDINGS = {
    "none-published",
    "no-verified-translation",
    "in-copyright",
    "partial-public-domain",
    "not-surveyed",
}

# The language every held work must have an answer about. Not every language:
# demanding a row for each of the world's would be unbounded, and demanding one
# only where somebody felt like it would let the file rot silently. English is
# the one the maintainer named and the one the corpus is measurably short of —
# 1,325 of 1,356 spine rows are in Latin. A work landed in Latin alone cannot
# pass the check without someone answering the English question, even if the
# honest answer is that nobody has looked.
ANSWERABLE_LANGUAGES = ("en",)
CANONICAL_BIBLE = _canon.CANONICAL_BIBLE
BIBLES_RELATIVE = _canon.BIBLES_RELATIVE
MODEL_RELATIVE = Path("src/web/browser/catena/catena-model.js")

FRAGMENT_FIELDS = {
    "passage_id",
    "work_id",
    "numbering",
    "extent",
    "basis",
}
# `constituent_of` is required exactly when the passage's edition belongs to
# another work; see `_passage_errors`. `text_date` and `text_date_basis` are the
# override of a date the work record otherwise supplies, and are required
# when the work states no `composed` year and a numeric date is established;
# see `validate`. An explicit composition_date_unestablished instead records
# the reviewed evidence's limit, mutually exclusive with a usable numeric
# composition date. Numeric overrides are refused when they restate the work.
OPTIONAL_FRAGMENT_FIELDS = {
    "constituent_of", "text_date", "text_date_basis", "composition_date_unestablished",
    "english_versions", "additional_extents", "passage_translators",
    "work_alias", "no_harvest_alias",
}

# Rule 15. One text the library holds under two or more disputed attributions
# is declared once, in `parallels`, and hung once, under the attribution the
# liturgical books and the received tradition use. `received_basis` says why
# that member is hung; `identity_basis` says where the texts are shown to be one.
PARALLEL_FIELDS = {"passage_ids", "hung", "received_basis", "identity_basis"}

# Where a hung row's apparatus must carry the dispute: the two fields that reach
# the page with the fragment's words (`CARRIED_WITH_TEXT`, as `basis` and
# `date_basis`).
DISPUTE_FIELDS = ("text_date_basis", "basis")

# A passage id as it stands in prose. Ids are lowercase and end on a letter or
# a digit, so a sentence's closing period is not read as part of one, and
# `...homilia-10` is not found inside `...homilia-108`.
PASSAGE_REFERENCE = re.compile(r"passage\.[a-z0-9._-]*[a-z0-9]")

EXTENT_FIELDS = {
    "token",
    "first_chapter",
    "first_verse",
    "last_chapter",
    "last_verse",
}

# An artifact may only reach the page under one of these. `rights_status` is
# recorded per artifact rather than per edition — `guidance/catena.md` Rule 9
# says the edition carries the licence, and the library actually puts it one
# level down, on the exact bytes, which is stricter and is why the rule is read
# that way here. Anything else is not hidden at render time: it never enters the
# emitted structure at all, exactly as an unpublishable bible is absent from
# `bibles.json` rather than filtered in the browser.
# What Rule 9 lets onto the page. `public-domain` needs no permission. A
# `licensed` artifact needs one, and `rights_status` alone cannot supply it:
# CC BY-SA 4.0 and CC BY-NC-ND 4.0 carry the same status and opposite answers,
# so the artifact's `license` identifier is read and must be one that permits
# redistribution. This list once read `licensed-for-redistribution`, which is
# not a status the source schema has and could therefore never match — the
# filter looked strict and was inert, which is this repository's one defect in
# its apparatus costume.
PUBLISHABLE_RIGHTS = {"public-domain"}

# WHOSE WORDS THESE ARE. The reader's axis is not `la / grc / en`, and the
# maintainer is right that it should not be. Severian's Greek, Eustathius's
# fifth-century Latin of Basil's Greek, and Jackson's 1895 English of that same
# Greek are three different claims about one page of words, and the middle one
# is INVISIBLE on a language axis: it prints "Latin", indistinguishably from
# Ambrose writing Latin himself.
#
# So a fragment says which it is, and the answer is derived rather than typed:
# `original` where the edition is in a language the work was written in,
# `translation` otherwise.
ORIGINAL = "original"
TRANSLATION = "translation"

# Two ISO code spaces meet at that comparison and neither of them is wrong. An
# edition record names its language in 639-1 where the language has a
# two-letter code (`la`, `en`, `de`) and in 639-3 where it does not (`grc`); a
# work record names its language history in 639-2/B (`lat`, `deu`, `grc`).
# Comparing them raw calls Migne's Latin of a Latin father a TRANSLATION,
# because `lat` != `la` — a fact that resolves successfully and wrongly, and
# silently, since both strings are well-formed and neither side is malformed.
#
# So both sides fold through this one closed table before they are compared,
# and a code the table does not know is an ERROR rather than a guess: an
# unfoldable code compares unequal to everything, which would make every
# edition of that work read as a translation of it. The table is a standard ISO
# equivalence and not a project judgement, which is why it may live in code at
# all; the moment a row here needed an argument it would belong in a record.
LANGUAGE_EQUIVALENTS = {
    "la": "la", "lat": "la",
    "grc": "grc", "gre": "grc", "ell": "grc", "el": "grc",
    "en": "en", "eng": "en",
    "de": "de", "deu": "de", "ger": "de",
    "fr": "fr", "fra": "fr", "fre": "fr",
    "it": "it", "ita": "it",
    "es": "es", "spa": "es",
    "he": "he", "heb": "he",
    "syr": "syr",
    "ar": "ar", "ara": "ar",
    "cop": "cop",
    "hy": "hy", "hye": "hy", "arm": "hy",
    "ka": "ka", "kat": "ka", "geo": "ka",
}

REDISTRIBUTABLE_LICENSES = {
    "CC0-1.0",
    "CC-BY-3.0",
    "CC-BY-4.0",
    "CC-BY-SA-3.0",
    "CC-BY-SA-4.0",
    "OGL-UK-3.0",
}

# Latin forms of the book names that commentary titles actually use. Declared,
# not derived, and the reason is worth stating: the tracked book indexes carry
# English names, tokens and Douay titles, and no tracked artifact in this
# repository holds the Latin accusative and genitive a title declines into. The
# guard against a hand-typed table drifting is that every key must be a token
# the canonical book index knows, which `book_forms` enforces.
LATIN_BOOK_FORMS = {
    "Gen": ("genesim", "genesin", "genesis", "genesi", "hexaemeron", "hexameron"),
    "Ex": ("exodum", "exodi"),
    "Lev": ("leviticum", "levitici"),
    "Num": ("numeros", "numerorum"),
    "Deut": ("deuteronomium", "deuteronomii"),
    "Jos": ("iosue", "josue"),
    "Job": ("iob", "job"),
    "Ps": ("psalmos", "psalmorum", "psalmis", "psalterium", "psalmi"),
    "Prov": ("proverbia", "proverbiorum"),
    "Eccles": ("ecclesiasten", "ecclesiastes"),
    "Cant": ("cantica", "canticum", "canticorum"),
    "Is": ("isaiam", "isaias", "esaiam"),
    "Jer": ("ieremiam", "jeremiam", "ieremias"),
    "Lam": ("lamentationes", "threnos", "threni"),
    "Bar": ("baruch",),
    "Ezech": ("ezechielem", "ezechiel"),
    "Dan": ("danielem", "daniel"),
    "Os": ("osee", "oseam"),
    "Joel": ("ioelem", "joelem"),
    "Amos": ("amos",),
    "Abd": ("abdiam", "abdias"),
    "Jon": ("ionam", "jonam", "ionas"),
    "Mich": ("michaeam", "michaeas", "micheam"),
    "Nah": ("nahum", "naum"),
    "Hab": ("habacuc", "habakkuk"),
    "Soph": ("sophoniam", "sophonias"),
    "Agg": ("aggaeum", "aggaeus"),
    "Zach": ("zachariam", "zacharias"),
    "Mal": ("malachiam", "malachias"),
    "Matt": ("matthaeum", "mattheum", "matthaei"),
    "Mark": ("marcum", "marci"),
    "Luke": ("lucam", "lucae"),
    "John": ("ioannem", "johannem", "iohannis", "ioannis", "johannis"),
    "Acts": ("actus apostolorum", "acta apostolorum"),
    "Rom": ("romanos", "romanis"),
    "1Cor": ("i ad corinthios", "primam ad corinthios", "i corinthios"),
    "2Cor": ("ii ad corinthios", "secundam ad corinthios", "ii corinthios"),
    "Gal": ("galatas", "galatis"),
    "Eph": ("ephesios", "ephesiis"),
    "Phil": ("philippenses", "philippensibus"),
    "Col": ("colossenses", "colossensibus"),
    "1Thess": ("i ad thessalonicenses", "primam ad thessalonicenses", "i thessalonicenses"),
    "2Thess": ("ii ad thessalonicenses", "secundam ad thessalonicenses", "ii thessalonicenses"),
    "1Tim": ("i ad timotheum", "primam ad timotheum", "i timotheum"),
    "2Tim": ("ii ad timotheum", "secundam ad timotheum", "ii timotheum"),
    "Tit": ("titum", "tito"),
    "Philem": ("philemonem", "philemoni"),
    "Heb": ("hebraeos", "hebreos"),
    "Apoc": ("apocalypsim", "apocalypsin", "apocalypsis"),
}

# English forms a title uses that the book index does not spell. Same guard.
ENGLISH_BOOK_FORMS = {
    "Ps": ("psalms", "psalter"),
    "Cant": ("song of songs", "canticle of canticles"),
    "Apoc": ("revelation", "apocalypse"),
    "1Cor": ("first corinthians", "1 corinthians"),
    "2Cor": ("second corinthians", "2 corinthians"),
    "1Thess": ("first thessalonians", "1 thessalonians"),
    "2Thess": ("second thessalonians", "2 thessalonians"),
    "1Tim": ("first timothy", "1 timothy"),
    "2Tim": ("second timothy", "2 timothy"),
}


class CatenaError(RuntimeError):
    """The edge could not be read or derived, with the reason to act on."""


class Extent(NamedTuple):
    """A canonical range. `first` and `last` are (chapter, verse) points."""

    token: str
    first_chapter: int
    first_verse: int
    last_chapter: int
    last_verse: int

    @property
    def start(self) -> tuple[int, int]:
        return self.first_chapter, self.first_verse

    @property
    def end(self) -> tuple[int, int]:
        return self.last_chapter, self.last_verse

    def touches(self, chapter: int) -> bool:
        return self.first_chapter <= chapter <= self.last_chapter

    def spans_chapters(self) -> bool:
        return self.last_chapter > self.first_chapter


def _yaml():
    try:
        import yaml
    except ModuleNotFoundError as error:  # pragma: no cover - environment
        raise CatenaError("PyYAML is required to read the commentary sources") from error
    return yaml


def _yaml_load(data: Any) -> Any:
    yaml = _yaml()
    return yaml.load(data, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))


_COMMAND_YAML: ContextVar[dict | None] = ContextVar("catena_command_yaml", default=None)
_COMMAND_CANDIDATES: ContextVar[dict | None] = ContextVar("catena_command_candidates", default=None)


def _command_yaml(function):
    """Reuse parsed identical bytes only within one structure derivation."""
    @functools.wraps(function)
    def scoped(*args, **kwargs):
        token = _COMMAND_YAML.set({})
        candidates_token = _COMMAND_CANDIDATES.set({})
        try:
            return function(*args, **kwargs)
        finally:
            _COMMAND_CANDIDATES.reset(candidates_token)
            _COMMAND_YAML.reset(token)
    return scoped


def _load_yaml(path: Path) -> Any:
    if not path.is_file():
        raise CatenaError(f"{path}: not found")
    yaml_mod = _yaml()
    loader = getattr(yaml_mod, "CSafeLoader", yaml_mod.SafeLoader)
    cache = _COMMAND_YAML.get()
    # A large file is kept parsed on disk, under its exact bytes, for every process.
    if cache is None or path.stat().st_size >= _parsed_cache.SMALLEST:
        return _parsed_cache.load_yaml(path, ROOT, yaml_mod)
    # Read actual bytes on every access: unchanged mtimes, equal sizes and a
    # reused path are never evidence that a source is unchanged.
    body = path.read_bytes()
    key = path.resolve()
    previous = cache.get(key)
    if previous is not None and previous[0] == body:
        mode, held = previous[1], previous[2]
        if mode == "json":
            return json.loads(held)
        if mode == "pickle":
            return pickle.loads(held)
        return copy.deepcopy(held)
    parsed = yaml_mod.load(body.decode("utf-8"), Loader=loader)
    try:
        encoded = json.dumps(parsed)
        roundtrip = json.loads(encoded)
        if roundtrip == parsed:
            cache[key] = (body, "json", encoded)
            return roundtrip
    except (TypeError, ValueError, RecursionError):
        pass
    try:
        packed = pickle.dumps(parsed, protocol=pickle.HIGHEST_PROTOCOL)
        cache[key] = (body, "pickle", packed)
        return pickle.loads(packed)
    except (pickle.PicklingError, TypeError, AttributeError):
        cache[key] = (body, "obj", parsed)
        return copy.deepcopy(parsed)


# ---------------------------------------------------------------------------
# The canon, enumerated
# ---------------------------------------------------------------------------


def _book_index(root: Path) -> list[dict[str, str]]:
    """The canonical edition's book index. Owned by `scripts/_canon.py`."""
    cache = _COMMAND_YAML.get()
    if cache is None:
        return _canon.book_index(root)
    key = ("_book_index", root.resolve())
    cached = cache.get(key)
    if cached is None:
        cached = _canon.book_index(root)
        cache[key] = cached
    return cached


def canon(root: Path = ROOT) -> list[dict[str, Any]]:
    """Every book of the canon in order. Owned by `scripts/_canon.py`.

    The catena was the first thing in this repository that needed to walk the
    whole Bible, so this was written here. It is not the catena's fact: the order
    of the books is a property of the project's scripture and every section is
    downstream of it. It now lives in `_canon` and this is a consumer.
    """
    return _canon.books(root)


def _chapter_ceiling(root: Path) -> dict[str, int]:
    return {book["token"]: book["last_chapter"] for book in canon(root)}


def _verse_ceiling(root: Path, token: str, chapter: int) -> int | None:
    path = root / BIBLES_RELATIVE / CANONICAL_BIBLE / "chapters" / token / f"{chapter}.json"
    if not path.is_file():
        return None
    verses = json.loads(path.read_text(encoding="utf-8")).get("verses") or {}
    numbers = [int(key) for key in verses if str(key).isdigit()]
    return max(numbers) if numbers else None


# ---------------------------------------------------------------------------
# Rule 8 — a title that does not cover its work
# ---------------------------------------------------------------------------


def book_forms(root: Path = ROOT) -> dict[str, tuple[str, ...]]:
    """Every lowercase name by which a title may call a book, keyed by token."""
    index = {
        (record.get("token") or "").strip(): record for record in _book_index(root)
    }
    forms: dict[str, tuple[str, ...]] = {}
    for token, record in index.items():
        names = {(record.get("modern_name") or "").strip().lower()}
        names.add((record.get("douay_title") or "").strip().lower())
        for alternate in (record.get("alternate_names") or "").split(";"):
            alternate = alternate.strip().lower()
            if len(alternate) > 3 and not alternate.endswith("."):
                names.add(alternate)
        forms[token] = tuple(sorted(name for name in names if len(name) > 3))
    for declared in (LATIN_BOOK_FORMS, ENGLISH_BOOK_FORMS):
        for token, extra in declared.items():
            # A token the index does not carry is skipped rather than refused,
            # because a fixture index carries three books and a typo in the
            # declared table is a defect in this file, not in the caller's
            # root. `undeclared_form_tokens` is what a test asserts on.
            if token not in index:
                continue
            forms[token] = tuple(sorted(set(forms.get(token, ())) | set(extra)))
    return forms


def undeclared_form_tokens(root: Path = ROOT) -> list[str]:
    """Declared book forms naming a token the canonical index does not carry."""
    known = {(record.get("token") or "").strip() for record in _book_index(root)}
    declared = set(LATIN_BOOK_FORMS) | set(ENGLISH_BOOK_FORMS)
    return sorted(declared - known)


# A personal name qualifying another book's title is not a second book. `In
# Apocalypsim Iohannis` names one book and `Expositio in Lamentationes
# Hieremiae` names one book, and reading the qualifier as the Gospel or as the
# prophecy reported six failures where five are real — the plausible-and-wrong
# answer this apparatus exists to catch. Stripped before matching rather than
# subtracted after, so one mechanism covers both.
QUALIFIERS = (
    re.compile(r"\b(apocalyps\w+) (?:beati |sancti )?(?:i|j)o(?:h)?ann\w+"),
    re.compile(r"\b(lamentation\w+|threno\w+|threni) (?:of )?(?:h?ieremia\w*|jeremiah)"),
)


def _books_named(title: str, forms: dict[str, tuple[str, ...]]) -> set[str]:
    lowered = " " + re.sub(r"[^a-z0-9 ]+", " ", title.lower()) + " "
    lowered = re.sub(r"\s+", " ", lowered)
    for qualifier in QUALIFIERS:
        lowered = qualifier.sub(r"\1", lowered)
    named: set[str] = set()
    for token, names in forms.items():
        for name in names:
            if f" {name} " in lowered:
                named.add(token)
                break
    return named


def title_covers_group(group: dict[str, Any], forms: dict[str, tuple[str, ...]]) -> str:
    """Empty when the group's canonical title covers its extent, else the reason.

    Rule 8, and it is cheap exactly as `guidance/catena.md` says: a group's
    canonical title must not name a book that the group's member titles do not
    all share. The failure it catches is a work named after one tenth of itself,
    which on a catena page is a rendered false claim rather than a cataloguing
    infelicity.
    """
    titles = [title for title in group.get("titles") or () if str(title).strip()]
    if not titles:
        return ""
    named = _books_named(str(group.get("work") or ""), forms)
    if not named:
        # A title that names no book claims none, so it cannot claim too few.
        # `Expositio in omnes divi Pauli epistolas` is the right name for a
        # Pauline commentary and `De civitate Dei` names no book at all.
        return ""
    spanned: set[str] = set()
    for title in titles:
        spanned |= _books_named(str(title), forms)
    uncovered = sorted(spanned - named)
    if not uncovered:
        return ""
    return (
        f"the canonical title names {', '.join(sorted(named))} while the group "
        f"also reaches {', '.join(uncovered)}"
    )


def failing_groups(root: Path = ROOT) -> list[tuple[str, str, str]]:
    """Every alias group whose canonical title does not cover its extent."""
    forms = book_forms(root)
    groups = _load_yaml(root / ALIASES_RELATIVE).get("groups") or []
    failures = []
    for group in groups:
        reason = title_covers_group(group, forms)
        if reason:
            failures.append((str(group.get("author")), str(group.get("work")), reason))
    return sorted(failures)


# ---------------------------------------------------------------------------
# The source library, read for the few records a fragment reaches
# ---------------------------------------------------------------------------


def _records(root: Path, pattern: str) -> dict[str, dict[str, Any]]:
    found: dict[str, dict[str, Any]] = {}
    for path in sorted((root / "src/sources").glob(pattern)):
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError):
            continue
        identifier = data.get("id")
        if isinstance(identifier, str):
            found[identifier] = data
    return found


_YEAR = re.compile(r"\d{3,4}")


def composed_year(work: dict[str, Any] | None) -> int | None:
    """The year a work's `composed` field orders by, or None if it states none.

    The chain runs oldest first, so what is wanted is one integer. A composition
    date is a range far more often than it is a point — "c. 401-415", "1535-1545"
    — and the ordering key is the FIRST year of the range, the year the writing
    began, because that is when the work entered the world it is being placed in.
    A `composed` that carries no digits at all ("saec. VIII in.") yields nothing,
    and the fragment must then say what dates it.
    """
    found = _YEAR.search(str((work or {}).get("composed") or ""))
    return int(found.group(0)) if found else None


def fragment_year(fragment: dict[str, Any], work: dict[str, Any] | None) -> int | None:
    """The date this fragment orders by: the work's, unless the text departs from it.

    Rule 7 orders by the date of the TEXT, and for almost every fragment the text
    is the work and the work record dates it. `text_date` exists for the case Rule
    7 was written for — a text circulating under a name it was not written under,
    whose date is the text's and not the claimed author's — and for a work whose
    record cannot yet carry `composed`. It is never a second copy of a date the
    work already states: `check` refuses one that agrees.
    """
    stated = fragment.get("text_date")
    if isinstance(stated, int) and not isinstance(stated, bool):
        return stated
    return composed_year(work)


def _date_errors(
    label: str, fragment: dict[str, Any], work_id: str, work: dict[str, Any] | None,
) -> list[str]:
    """A known text date, or an explicit reviewed limit, and never a fallback."""
    errors: list[str] = []
    stated = fragment.get("text_date")
    derived = composed_year(work)
    numeric = isinstance(stated, int) and not isinstance(stated, bool)
    declared = "composition_date_unestablished" in fragment
    reason = fragment.get("composition_date_unestablished")
    unestablished = isinstance(reason, str) and bool(reason.strip())
    if declared:
        if not unestablished:
            errors.append(
                f"{label} composition_date_unestablished must be a nonempty "
                "plain-text statement of the reviewed evidence and its limit"
            )
        if numeric:
            errors.append(
                f"{label} composition_date_unestablished cannot accompany a numeric text_date"
            )
        if derived is not None:
            errors.append(
                f"{label} composition_date_unestablished contradicts {work_id}'s "
                f"composed year {derived}; review and remove the stale declaration"
            )
    if numeric:
        if not str(fragment.get("text_date_basis") or "").strip():
            errors.append(f"{label} needs a text_date_basis for its text_date")
        if stated == derived:
            errors.append(
                f"{label} restates text_date {stated}, which {work_id} already "
                "states in `composed`; delete the restatement (guidance/the-shape.md 2)"
            )
    else:
        if stated is not None:
            errors.append(f"{label} text_date must be an integer year (Rule 7)")
        elif derived is None and not unestablished:
            errors.append(
                f"{label} is dated by nothing: {work_id} states no `composed` year "
                "and the fragment states neither text_date nor an explicit "
                "composition_date_unestablished (Rule 7)"
            )
        if (declared and fragment.get("text_date_basis") is not None) or str(
            fragment.get("text_date_basis") or ""
        ).strip():
            errors.append(
                f"{label} carries a text_date_basis for a text_date it does not have"
            )
    return errors


def _date_text(
    fragment: dict[str, Any], work: dict[str, Any] | None, reviewed: dict[str, Any] | None = None,
) -> dict[str, str]:
    """The record's own words for the date, `ca. 366–384`, for a reader to see.

    `date` is only their first number, taken to sort by. A fragment that departs
    from its work's year states a year and has no other wording. Where the record
    has no words, those of a `reviewed` date of composition are given.
    """
    recorded = str((work or {}).get("composed") or "").strip()
    if recorded.casefold() == "unknown":
        recorded = ""
    if fragment.get("text_date") is not None and (composed_year(work) is not None or not recorded):
        return {}
    shown = recorded or str((reviewed or {}).get("display") or "")
    return {"date_text": shown} if shown else {}


def _date_fields(
    fragment: dict[str, Any], work: dict[str, Any] | None, reviewed: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Project the declared date class; malformed or missing dates cannot emit.

    `reviewed` is the work's row in `catena-work-dates-v1.toml` where that row says
    when it was written. It answers a fragment whose date is unestablished, and
    never one whose work record or whose own text is dated.
    """
    errors = _date_errors(
        str(fragment.get("passage_id") or "fragment"), fragment,
        str(fragment.get("work_id") or "work"), work,
    )
    if errors:
        raise CatenaError("; ".join(errors))
    if "composition_date_unestablished" in fragment and "sort_year" in (reviewed or {}):
        grounds = (reviewed["basis"], reviewed.get("source") or "")
        return {
            "date": reviewed["sort_year"],
            **_date_text(fragment, work, reviewed),
            # A source that is a record of this library is named in the basis.
            "date_basis": " ".join(one for one in grounds if one and not one.startswith("work.")),
        }
    if "composition_date_unestablished" in fragment:
        reason = fragment["composition_date_unestablished"].strip()
        return {
            "date": None,
            **_date_text(fragment, work, reviewed),
            "date_basis": reason,
            "composition_date_status": "unestablished",
            "composition_date_basis": reason,
        }
    return {
        "date": fragment_year(fragment, work),
        **_date_text(fragment, work),
        "date_basis": str(fragment.get("text_date_basis") or (work or {}).get("composed_basis") or ""),
    }


def fold_language(code: Any) -> str | None:
    """One ISO code space, or nothing. Never a guess; see LANGUAGE_EQUIVALENTS."""
    return LANGUAGE_EQUIVALENTS.get(str(code or "").strip().lower())


def work_languages(work: dict[str, Any] | None) -> tuple[set[str], list[str]]:
    """The languages a work was WRITTEN in, folded, and the codes that would not fold.

    Returned as a pair rather than as a set with the failures dropped, because a
    dropped code is exactly the silence this comparison cannot afford: a work
    whose only declared language did not fold would come back as "written in
    nothing", and every edition of it would then read as a translation.
    """
    declared = (work or {}).get("languages")
    if not isinstance(declared, list):
        return set(), []
    spoken: set[str] = set()
    unknown: list[str] = []
    for code in declared:
        folded = fold_language(code)
        if folded is None:
            unknown.append(str(code))
        else:
            spoken.add(folded)
    return spoken, unknown


def voice_of(work: dict[str, Any] | None, edition: dict[str, Any] | None) -> str:
    """Whether this edition carries the author's own words, or someone else's.

    Derived from the work's language history against the edition's language,
    and never from the edition alone: "Latin" is the true language of both
    Ambrose's Hexameron and Eustathius's Latin Basil, and only the work record
    knows that the second is a translation.

    `validate` cross-checks the answer against a SECOND, independent signal —
    whether the edition names translators — and refuses a fragment whose two
    signals disagree. Either signal alone can be wrong and neither announces it;
    together they cannot both be wrong quietly. Nothing is returned here when
    the comparison could not be made, and validation is where that becomes an
    error, so a caller never receives a guess dressed as an answer.
    """
    spoken, unknown = work_languages(work)
    printed = fold_language((edition or {}).get("language"))
    if unknown or printed is None or not spoken:
        return ""
    return ORIGINAL if printed in spoken else TRANSLATION


class Sources(NamedTuple):
    """The records a fragment can reach, loaded once."""

    works: dict[str, dict[str, Any]]
    editions: dict[str, dict[str, Any]]
    artifacts: dict[str, dict[str, Any]]
    segments: dict[str, dict[str, Any]]
    passages: dict[str, dict[str, Any]]


def _resolve_tool(root: Path, relative: str) -> Path:
    tool = Path(root).resolve() / relative
    return tool if tool.is_file() else (ROOT / relative).resolve()


@functools.lru_cache(maxsize=4)
def _load_source_library(tool: Path):
    """The owner of passage controllers, including borrowed anthology bytes."""
    name = "_catena_source_library"
    loader = importlib.machinery.SourceFileLoader(name, str(tool))
    spec = importlib.util.spec_from_loader(name, loader)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    loader.exec_module(module)
    return module


def _source_library(root: Path = ROOT):
    return _load_source_library(_resolve_tool(root, "tools/source-library"))


@functools.lru_cache(maxsize=4)
def _load_source_reader(tool: Path):
    """The owner of the licensed-text acknowledgement rule."""
    name = "_catena_source_reader"
    loader = importlib.machinery.SourceFileLoader(name, str(tool))
    spec = importlib.util.spec_from_loader(name, loader)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    loader.exec_module(module)
    return module


def _source_reader(root: Path = ROOT):
    return _load_source_reader(_resolve_tool(root, "tools/source-reader"))


def _rights_notice(artifact: dict[str, Any], *, root: Path = ROOT) -> dict[str, str]:
    """Carry the controller's actual required notice with its words, verbatim.

    Source Reader already publishes licensed rights_basis as acknowledgement.
    Catena's web and terminal lazy-text readers accept that same field; neither
    a new attribution nor an edition/edge-basis substitute is needed.
    """
    if artifact.get("rights_status") not in _source_reader(root).ATTRIBUTION_REQUIRED:
        return {}
    notice = artifact.get("rights_basis")
    if not isinstance(notice, str) or not notice.strip():
        raise CatenaError(
            f"{artifact.get('id') or 'licensed artifact'} records no nonempty "
            "textual rights_basis for its required acknowledgement"
        )
    return {"acknowledgement": notice}


def passage_edition_id(sources: Sources, passage: dict[str, Any]) -> str:
    """Resolve the passage's edition_id, preferring its segment's edition_id when present."""
    edition_id = str(passage.get("edition_id") or "")
    segment_id = passage.get("segment_id")
    if isinstance(segment_id, str) and segment_id:
        segment = sources.segments.get(segment_id)
        if segment is not None:
            edition_id = str(segment.get("edition_id") or edition_id)
    return edition_id


class _ControllerRecords:
    """The already loaded records in the source-library controller's view.

    The library helper reads only record type and data. Keeping that view lazy
    avoids parsing and validating the whole graph again for every fragment; the
    source-library gate still owns controller and hash validation.
    """

    def __init__(self, sources: Sources) -> None:
        self.sources = sources

    def get(self, identifier: str):
        data = self.sources.artifacts.get(identifier) or self.sources.segments.get(identifier)
        return (
            SimpleNamespace(data=data, record_type=data.get("record_type"))
            if data is not None else None
        )


def controlling_artifact(
    sources: Sources, passage: dict[str, Any], *, root: Path = ROOT
) -> dict[str, Any] | None:
    """Resolve the passage's exact controller through the source-library owner."""
    artifact = _source_library(root)._controlling_artifact(
        SimpleNamespace(records=_ControllerRecords(sources)),
        SimpleNamespace(record_type="passage", data=passage),
    )
    return artifact.data if artifact is not None else None


_SOURCES_CACHE: dict[Path, "Sources"] = {}


def _sources_cache(root: Path) -> "Sources":
    """The source records, read once per root, for the same reason as above."""
    if root not in _SOURCES_CACHE:
        _SOURCES_CACHE[root] = load_sources(root)
    return _SOURCES_CACHE[root]


_DIRECT_PART_RE = re.compile(r"[a-z0-9][a-z0-9-]*\Z")


_RECORDS = _parsed_cache.Records(ROOT)
atexit.register(_RECORDS.close)
_WARMER = _parsed_cache.Warmer()


def _parse_toml_file(path_str: str) -> dict[str, Any] | None:
    return _RECORDS.load(path_str)[0]


class _LazyCatenaRecords(dict):
    """On-demand segment/passage mapping: direct lookup first, full walk only on miss.

    The records together are some 600 MB of text, so only the most recent are held
    (`_parsed_cache.Remembered`). A record must not be changed by its reader.
    """

    def __init__(self, works_root: Path, kind: str, edition_dirs: dict[str, str]):
        super().__init__()
        self._works_root = works_root
        self._kind = kind
        self._sub_name = kind + "s"
        self._edition_dirs = edition_dirs
        self._complete = False
        self._held = _parsed_cache.Remembered(_RECORDS)

    def _direct_load(self, key: str) -> tuple[dict[str, Any], tuple[str, bytes | None]] | None:
        parts = key.split(".")
        if len(parts) < 5 or parts[0] != self._kind or not all(_DIRECT_PART_RE.fullmatch(p) for p in parts):
            return None
        tail = parts[4:]
        file_names = ["-".join(tail) + ".toml"]
        dotted = ".".join(tail) + ".toml"
        if dotted != file_names[0]:
            file_names.append(dotted)
        # 1. Exact edition directory from loaded edition manifests.
        ed_key = "edition." + ".".join(parts[1:4])
        ed_dir = self._edition_dirs.get(ed_key)
        candidate_ed_dirs: list[str] = []
        if ed_dir is not None:
            candidate_ed_dirs.append(ed_dir)
        # 2. Direct path and sibling edition directories under the named work.
        direct_ed = os.path.join(self._works_root, parts[1], parts[2], "editions", parts[3])
        if direct_ed not in candidate_ed_dirs and os.path.isdir(direct_ed):
            candidate_ed_dirs.append(direct_ed)
        work_eds = os.path.join(self._works_root, parts[1], parts[2], "editions")
        if os.path.isdir(work_eds):
            try:
                for entry in os.scandir(work_eds):
                    if entry.is_dir(follow_symlinks=True) and entry.path not in candidate_ed_dirs:
                        candidate_ed_dirs.append(entry.path)
            except OSError:
                pass
        for cand_ed in candidate_ed_dirs:
            sub_dir = os.path.join(cand_ed, self._sub_name)
            for fname in file_names:
                path_str = os.path.join(sub_dir, fname)
                if os.path.isfile(path_str):
                    data, held = _RECORDS.load(path_str)
                    if data is not None and data.get("id") == key:
                        _WARMER.asked(sub_dir)
                        return data, (path_str, held)
        return None

    def _materialize(self) -> None:
        if self._complete:
            return
        self._complete = True
        if not self._works_root.is_dir():
            return
        sub_name = self._sub_name
        paths: list[str] = []
        for ed_dir in sorted(set(self._edition_dirs.values())):
            sub_dir = os.path.join(ed_dir, sub_name)
            if not os.path.isdir(sub_dir):
                continue
            try:
                for entry in os.scandir(sub_dir):
                    if entry.name.endswith(".toml") and entry.is_file(follow_symlinks=True):
                        paths.append(entry.path)
            except OSError:
                continue
        # Also catch any segments/passages under editions lacking an edition.toml.
        if not paths:
            for path in sorted(self._works_root.glob(f"*/*/editions/*/{sub_name}/*.toml")):
                paths.append(str(path))
        paths.sort()
        for path_str, body in _parsed_cache.read_ahead(paths):
            data, held = _RECORDS.load(path_str, body)
            if data is not None:
                ident = data.get("id")
                if isinstance(ident, str) and ident not in self._held:
                    self._held.put(ident, data, path_str, held)

    def _resolve(self, key: str) -> dict[str, Any] | None:
        if key not in self._held and not self._complete:
            direct = self._direct_load(key)
            if direct is not None:
                self._held.put(key, direct[0], *direct[1])
                return direct[0]
            self._materialize()
        return self._held.get(key)

    def __contains__(self, key: object) -> bool:
        if not isinstance(key, str):
            return False
        return key in self._held or self._resolve(key) is not None

    def __getitem__(self, key: str) -> dict[str, Any]:
        value = self._resolve(key)
        if value is None:
            raise KeyError(key)
        return value

    def get(self, key: str, default=None):
        if not isinstance(key, str):
            return default
        value = self._resolve(key)
        return default if value is None else value

    def __len__(self) -> int:
        self._materialize()
        return len(self._held)

    def __iter__(self):
        self._materialize()
        return iter(self._held)

    def keys(self):
        self._materialize()
        return self._held.keys()

    def values(self):
        self._materialize()
        return self._held.values()

    def items(self):
        self._materialize()
        return self._held.items()


def load_sources(root: Path = ROOT) -> Sources:
    """Load work/edition/artifact manifests eagerly and resolve passages/segments lazily."""
    works_root = root / "src/sources/works"
    works: dict[str, dict[str, Any]] = {}
    editions: dict[str, dict[str, Any]] = {}
    artifacts: dict[str, dict[str, Any]] = {}
    edition_dirs: dict[str, str] = {}
    if not works_root.is_dir():
        return Sources(works, editions, artifacts, {}, {})

    def scan_author(author_dir: str) -> list[tuple[str, str, str]]:
        # Returns (kind, path_str, parent_dir) for works, editions, and artifacts only.
        found: list[tuple[str, str, str]] = []
        try:
            work_entries = list(os.scandir(author_dir))
        except OSError:
            return found
        for work in work_entries:
            if not work.is_dir(follow_symlinks=True):
                continue
            work_toml = os.path.join(work.path, "work.toml")
            if os.path.isfile(work_toml):
                found.append(("w", work_toml, work.path))
            editions_dir = os.path.join(work.path, "editions")
            if not os.path.isdir(editions_dir):
                continue
            try:
                ed_entries = list(os.scandir(editions_dir))
            except OSError:
                continue
            for ed in ed_entries:
                if not ed.is_dir(follow_symlinks=True):
                    continue
                ed_toml = os.path.join(ed.path, "edition.toml")
                if os.path.isfile(ed_toml):
                    found.append(("e", ed_toml, ed.path))
                art_root = os.path.join(ed.path, "artifacts")
                if os.path.isdir(art_root):
                    try:
                        for art in os.scandir(art_root):
                            if art.is_dir(follow_symlinks=True):
                                art_toml = os.path.join(art.path, "artifact.toml")
                                if os.path.isfile(art_toml):
                                    found.append(("a", art_toml, art.path))
                    except OSError:
                        pass
        return found

    author_dirs = [
        entry.path
        for entry in sorted(os.scandir(works_root), key=lambda e: e.name)
        if entry.is_dir(follow_symlinks=True)
    ]
    counter = getattr(os, "process_cpu_count", None) or os.cpu_count
    workers = min(8, (counter() if callable(counter) else None) or 4)
    discovered: list[tuple[str, str, str]] = []
    if workers > 1 and len(author_dirs) >= 8:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for chunk in pool.map(scan_author, author_dirs):
                discovered.extend(chunk)
    else:
        for author_dir in author_dirs:
            discovered.extend(scan_author(author_dir))
    discovered.sort(key=lambda item: item[1])

    tables = {"w": works, "e": editions, "a": artifacts}
    bodies = _parsed_cache.read_ahead(path_str for _, path_str, _ in discovered)
    for (kind, path_str, parent_dir), (_, body) in zip(discovered, bodies):
        data = _RECORDS.load(path_str, body)[0]
        if data is None:
            continue
        identifier = data.get("id")
        if isinstance(identifier, str):
            tables[kind][identifier] = data
            if kind == "e":
                edition_dirs[identifier] = parent_dir
    segments = _LazyCatenaRecords(works_root, "segment", edition_dirs)
    passages = _LazyCatenaRecords(works_root, "passage", edition_dirs)
    return Sources(works=works, editions=editions, artifacts=artifacts, segments=segments, passages=passages)


# ---------------------------------------------------------------------------
# The edge itself
# ---------------------------------------------------------------------------


def _resolve_shard_path(root: Path, shard: Any) -> Path:
    if not isinstance(shard, str) or not shard.strip():
        raise CatenaError(f"{EDGES_RELATIVE}: shard path must be a non-empty relative string, got {shard!r}")
    rel = Path(shard)
    if rel.is_absolute() or ".." in rel.parts or not rel.parts:
        raise CatenaError(
            f"{EDGES_RELATIVE}: shard path must stay beneath {EDGES_RELATIVE.parent.as_posix()}: {shard!r}"
        )
    base = (root / EDGES_RELATIVE).parent.resolve()
    full = (base / rel).resolve()
    try:
        full.relative_to(base)
    except ValueError as error:
        raise CatenaError(f"{EDGES_RELATIVE}: shard path escapes commentary directory: {shard!r}") from error
    return EDGES_RELATIVE.parent / rel


def edges_paths(root: Path = ROOT) -> list[Path]:
    """Return EDGES_RELATIVE followed by any declared shard files (repo-relative)."""
    root = Path(root)
    register = root / EDGES_RELATIVE
    if not register.is_file():
        return [EDGES_RELATIVE]
    data = _load_yaml(register)
    if not isinstance(data, dict):
        return [EDGES_RELATIVE]
    shards = data.get("shards")
    if not shards:
        return [EDGES_RELATIVE]
    if not isinstance(shards, list):
        raise CatenaError(f"{EDGES_RELATIVE}: shards must be a list")
    paths = [EDGES_RELATIVE]
    seen: set[Path] = set()
    for shard in shards:
        rel = _resolve_shard_path(root, shard)
        if rel in seen:
            raise CatenaError(f"{EDGES_RELATIVE}: duplicate shard path {shard!r}")
        seen.add(rel)
        paths.append(rel)
    return paths


def load_edges(root: Path = ROOT) -> dict[str, Any]:
    root = Path(root)
    data = _load_yaml(root / EDGES_RELATIVE)
    if not isinstance(data, dict):
        raise CatenaError(f"{EDGES_RELATIVE}: not a mapping")
    if data.get("schema") != SCHEMA:
        raise CatenaError(
            f"{EDGES_RELATIVE}: declares schema {data.get('schema')!r}, expected {SCHEMA!r}"
        )
    shards = data.get("shards")
    if shards is None:
        return data
    if not isinstance(shards, list):
        raise CatenaError(f"{EDGES_RELATIVE}: shards must be a list")
    root_fragments = data.get("fragments")
    if root_fragments is not None and not isinstance(root_fragments, list):
        raise CatenaError(f"{EDGES_RELATIVE}: fragments must be a list")
    merged_fragments = list(root_fragments or [])
    seen: set[Path] = set()
    for shard in shards:
        rel = _resolve_shard_path(root, shard)
        if rel in seen:
            raise CatenaError(f"{EDGES_RELATIVE}: duplicate shard path {shard!r}")
        seen.add(rel)
        shard_data = _load_yaml(root / rel)
        if not isinstance(shard_data, dict):
            raise CatenaError(f"{rel.as_posix()}: not a mapping")
        if shard_data.get("schema") != SCHEMA:
            raise CatenaError(
                f"{rel.as_posix()}: declares schema {shard_data.get('schema')!r}, expected {SCHEMA!r}"
            )
        shard_frags = shard_data.get("fragments")
        if not isinstance(shard_frags, list):
            raise CatenaError(f"{rel.as_posix()}: fragments must be a list")
        merged_fragments.extend(shard_frags)
    return {**data, "fragments": merged_fragments}


_SHARD_ROW = re.compile(rb"^- ", re.M)
_PASSAGE_NAME = re.compile(rb"passage\.[\w.-]+")


class _ShardRows:
    """One shard's rows, each parsed alone and only when a wanted name is in it.

    A shard is a two-key mapping whose `fragments` is a block sequence, so a
    line opening with "- " opens a row. The passage names are listed once, and
    every later question is asked of that list instead of the text: a name made
    only of name characters lies wholly inside one listed token.
    """

    def __init__(self, body: bytes) -> None:
        self._head, marker, self._rows = body.partition(b"\nfragments:\n")
        self._laid_out = bool(marker) and self._rows.startswith(b"- ")
        self._parsed: dict[int, dict[str, Any]] = {}
        self._starts: list[int] | None = None

    def _index(self) -> bool:
        """Index the text on the first question. False: the header is not this schema's."""
        yaml_mod = _yaml()
        header = yaml_mod.load(self._head.decode("utf-8"),
                               Loader=getattr(yaml_mod, "CSafeLoader", yaml_mod.SafeLoader))
        if not isinstance(header, dict) or header.get("schema") != SCHEMA:
            return False
        self._starts = [match.start() for match in _SHARD_ROW.finditer(self._rows)]
        self._places: dict[bytes, list[int]] = {}
        for match in _PASSAGE_NAME.finditer(self._rows):
            self._places.setdefault(match[0], []).append(match.start())
        self._names = sorted(self._places)
        # A name can also begin inside a token, after its first character.
        self._nested = [name for name in self._names if name.find(b"passage.", 1) > 0]
        return True

    def _row_at(self, place: int) -> int:
        return bisect.bisect_right(self._starts, place) - 1

    def _end(self, index: int) -> int:
        return self._starts[index + 1] if index + 1 < len(self._starts) else len(self._rows)

    def _scanned(self, needle: bytes):
        at, last = self._rows.find(needle), -1
        while at >= 0:
            index = self._row_at(at)
            if index != last:
                yield index
            last = index
            at = self._rows.find(needle, at + len(needle))

    def _holding(self, name: bytes) -> set[int]:
        """The rows whose text holds *name*, whole or within a longer name."""
        if _PASSAGE_NAME.fullmatch(name) is None:
            return set(self._scanned(name))
        tokens = [token for token in self._nested if name in token]
        for at in range(bisect.bisect_left(self._names, name), len(self._names)):
            if not self._names[at].startswith(name):
                break
            tokens.append(self._names[at])
        return {self._row_at(place) for token in tokens for place in self._places[token]}

    def _row(self, index: int) -> dict[str, Any]:
        if index not in self._parsed:
            yaml_mod = _yaml()
            one = yaml_mod.load(self._rows[self._starts[index]:self._end(index)].decode("utf-8"),
                                Loader=getattr(yaml_mod, "CSafeLoader", yaml_mod.SafeLoader))
            if not isinstance(one, list) or len(one) != 1 or not isinstance(one[0], dict):
                raise ValueError("a shard row did not parse alone")
            self._parsed[index] = one[0]
        return self._parsed[index]

    def holding(self, names: set[str], works: set[str]) -> dict[int, dict[str, Any]] | None:
        """The rows that hold a wanted name, and all read before, by position.

        `works` asks only whether some row of that work carries a `work_alias`,
        so one is enough. None means the text is not laid out as rows and the
        caller must parse the whole shard.
        """
        if not self._laid_out:
            return None
        try:
            if self._starts is None and not self._index():
                return None
            for name in names:
                for index in self._holding(name.encode("utf-8")):
                    self._row(index)
            for work in works:
                for index in self._scanned(b"work_id: " + work.encode("utf-8")):
                    if self._rows.find(b"\n  work_alias:", self._starts[index], self._end(index)) < 0:
                        continue
                    found = self._row(index)
                    if found.get("work_id") == work and isinstance(found.get("work_alias"), dict):
                        break
        except (ValueError, _yaml().YAMLError):
            # An alias to another row, or anything else a row alone cannot mean.
            return None
        return self._parsed


def edges_naming(root: Path, identifiers: Iterable[str]) -> dict[str, Any]:
    """The register with only the rows that bear on *identifiers*.

    A row prints its passage id, its work id and its English versions
    literally, so text that holds none of the wanted names holds no wanted row.
    The shards are 90 MB of YAML and one leaf admits a few dozen rows. The
    closure follows what validating a wanted row consults in other rows: its
    English versions, the other members of a declared parallel, and, for a row
    that claims no harvest alias, whether another row of its work has one.
    """
    root = Path(root)
    register, *shards = edges_paths(root)
    data = _load_yaml(root / register)
    if not isinstance(data, dict) or data.get("schema") != SCHEMA or not shards:
        return load_edges(root)
    names = {str(one) for one in identifiers}
    works: set[str] = set()
    for entry in data.get("parallels") or ():
        members = entry.get("passage_ids") if isinstance(entry, dict) else None
        if isinstance(members, list) and names & {str(one) for one in members}:
            names.update(str(one) for one in members)
    texts = {rel: _ShardRows((root / rel).read_bytes()) for rel in shards}
    held: dict[Path, dict[int, dict[str, Any]]] = {rel: {} for rel in shards}
    whole: set[Path] = set()
    new_names, new_works = set(names), set()
    while new_names or new_works:
        found: list[dict[str, Any]] = []
        for rel in shards:
            if rel in whole:
                continue
            rows = texts[rel].holding(new_names, new_works)
            if rows is None:
                shard = _load_yaml(root / rel)
                if (not isinstance(shard, dict) or shard.get("schema") != SCHEMA
                        or not isinstance(shard.get("fragments"), list)):
                    return load_edges(root)
                whole.add(rel)
                rows = dict(enumerate(shard["fragments"]))
            held[rel].update(rows)
        for row in (row for rows in held.values() for row in rows.values()):
            if isinstance(row, dict) and row.get("passage_id") in names:
                found.append(row)
        new_names, new_works = set(), set()
        for row in found:
            versions = row.get("english_versions")
            if isinstance(versions, list):
                new_names |= {str(one.get("passage_id")) for one in versions if isinstance(one, dict)}
            if "no_harvest_alias" in row:
                new_works.add(str(row.get("work_id")))
        new_names -= names
        new_works -= works
        names |= new_names
        works |= new_works
    return {**data, "fragments": [*(data.get("fragments") or []),
                                  *(held[rel][at] for rel in shards for at in sorted(held[rel]))]}


class _NamedSourceData(dict):
    """One kind of source record's data, read by id through the source library."""

    def __init__(self, records, kind: str):
        super().__init__()
        self._records, self._kind = records, kind

    def get(self, key, default=None):
        record = self._records.get(key)
        return record.data if record is not None and record.record_type == self._kind else default

    def __contains__(self, key: object) -> bool:
        return self.get(key) is not None

    def __getitem__(self, key: str) -> dict[str, Any]:
        value = self.get(key)
        if value is None:
            raise KeyError(key)
        return value

    def _whole(self, *_):
        raise CatenaError("a named source view cannot be enumerated; use load_sources")

    __iter__ = __len__ = keys = values = items = _whole


def _named_sources(root: Path) -> Sources:
    """`load_sources` for a caller that asks about known records only."""
    records = _source_library(root).named_library(Path(root)).records
    return Sources(*(_NamedSourceData(records, kind)
                     for kind in ("work", "edition", "artifact", "segment", "passage")))


def load_absences(root: Path = ROOT) -> dict[str, Any]:
    """Where a held work does not reach a language, and why."""
    path = root / ABSENCES_RELATIVE
    if not path.exists():
        return {"absences": [], "also_found": []}
    data = _load_yaml(path)
    if not isinstance(data, dict):
        raise CatenaError(f"{ABSENCES_RELATIVE}: not a mapping")
    if data.get("schema") != ABSENCES_SCHEMA:
        raise CatenaError(
            f"{ABSENCES_RELATIVE}: declares schema {data.get('schema')!r}, "
            f"expected {ABSENCES_SCHEMA!r}"
        )
    return data


def held_languages(root: Path, sources: Sources, *, edges=None) -> dict[str, set[str]]:
    """Every language the LIBRARY holds each work in, folded, by both routes.

    A work reaches a language two ways and only one of them is obvious. The
    obvious one is an edition of its own: Migne's PL 34 is an edition of *De
    Genesi ad litteram*. The other is the ordinary shape of a patristic
    translation — Basil's Hexaemeron in English is a passage inside NPNF second
    series volume 8, whose edition belongs to the ANTHOLOGY and not to Basil. A
    walk over editions alone therefore reports Basil as held in no English while
    the page is serving nine English fragments of him, and this file would then
    demand a note saying the English does not exist.

    So the container route is read from the fragments' own `constituent_of`
    declaration, which is the same declaration `_passage_errors` requires and
    checks. Editions are read too, because a work may be held in an edition the
    catena has not cut a fragment from yet.
    """
    found: dict[str, set[str]] = {}
    for edition in sources.editions.values():
        work_id = str(edition.get("work_id") or "")
        folded = fold_language(edition.get("language"))
        if work_id and folded:
            found.setdefault(work_id, set()).add(folded)
    for fragment in (load_edges(root) if edges is None else edges).get("fragments") or ():
        if not isinstance(fragment, dict):
            continue
        container = str(fragment.get("constituent_of") or "")
        work_id = str(fragment.get("work_id") or "")
        if not container or not work_id:
            continue
        folded = fold_language((sources.editions.get(container) or {}).get("language"))
        if folded:
            found.setdefault(work_id, set()).add(folded)
    return found


def absences_by_work(root: Path = ROOT) -> dict[tuple[str, str], dict[str, Any]]:
    """The recorded absences, keyed by work and folded language."""
    rows = load_absences(root).get("absences") or []
    found: dict[tuple[str, str], dict[str, Any]] = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        language = fold_language(row.get("language"))
        if language is None:
            continue
        found[(str(row.get("work_id") or ""), language)] = row
    return found


def absent_by_work(root: Path = ROOT, *, sources=None, edges=None) -> dict[str, list[dict[str, str]]]:
    """What the page is given about a language a work does not reach.

    The apparatus stays behind: the aliases a search used and what would
    overturn the negative belong in the record, where the next lane reads them.
    A reader is owed the finding, the reason, and — where some public-domain
    text of the work does exist without answering the chapter — the offer that
    was found and not taken.
    """
    sources = load_sources(root) if sources is None else sources
    everywhere = held_languages(root, sources, edges=edges)
    served: dict[str, list[dict[str, str]]] = {}
    for (work_id, language), row in sorted(absences_by_work(root).items()):
        if work_id not in sources.works or language in everywhere.get(work_id, set()):
            continue
        entry = {
            "language": language,
            "finding": str(row.get("finding") or ""),
            "reason": " ".join(str(row.get("reason") or "").split()),
        }
        # `partial` IS PROSE OR IT IS NOTHING, and it is prose only under the
        # one finding that can license it. `str(row.get("partial") or "")`
        # coerced a mapping into "{'a': 1}" and a number into "1893", and the
        # browser then rendered whichever it got as "Partly public domain —
        # …" — a rights claim about somebody's text, composed out of a value
        # that was never a sentence. `_absence_errors` refuses both faults at
        # build time; this refuses to emit them even if that check is ever
        # loosened, because the page downstream cannot tell a coerced string
        # from a written one.
        value = row.get("partial")
        partial = " ".join(value.split()) if isinstance(value, str) else ""
        if partial and str(row.get("finding") or "") == "partial-public-domain":
            entry["partial"] = partial
        served.setdefault(work_id, []).append(entry)
    return served


def _absence_errors(root: Path, sources: Sources, standing: set[str]) -> list[str]:
    """That the absence record is well formed, and that it has not gone stale.

    The check that matters is the third: a row declaring a work absent in a
    language the library ALREADY HOLDS AN EDITION IN. That is how this file
    would rot — someone lands the English and nobody deletes the note saying
    there is none, and the page then tells a reader that a text it is at that
    moment serving does not exist. Nothing else in the repository would notice.
    """
    errors: list[str] = []
    where = ABSENCES_RELATIVE.as_posix()
    data = load_absences(root)
    everywhere = held_languages(root, sources)
    seen: set[tuple[str, str]] = set()
    for ordinal, row in enumerate(data.get("absences") or (), start=1):
        label = f"{where}: absences[{ordinal}]"
        if not isinstance(row, dict):
            errors.append(f"{label} must be a mapping")
            continue
        work_id = str(row.get("work_id") or "")
        label = f"{where}: {work_id or '(unnamed)'}"
        if work_id not in sources.works:
            errors.append(f"{label} names no work record")
            continue
        language = fold_language(row.get("language"))
        if language is None:
            errors.append(
                f"{label} is absent in {row.get('language')!r}, which "
                f"`LANGUAGE_EQUIVALENTS` does not know"
            )
            continue
        if (work_id, language) in seen:
            errors.append(f"{label} states its {language} absence twice")
        seen.add((work_id, language))
        finding = str(row.get("finding") or "")
        if finding not in ABSENCE_FINDINGS:
            errors.append(
                f"{label} finding {finding!r} is not one of "
                f"{', '.join(sorted(ABSENCE_FINDINGS))}"
            )
        # The two prose fields are prose. A mapping, a list, a number or a
        # flag here is a malformed record and not a sentence to be coerced
        # into one: `str()` accepts every one of them, and what the reader
        # then meets is a rights statement nobody wrote.
        for name in ("reason", "partial"):
            if name in row and not isinstance(row[name], (str, type(None))):
                errors.append(
                    f"{label} records a {name} that is not text "
                    f"({type(row[name]).__name__}); it would be coerced into one"
                )
        if finding != "not-surveyed" and not str(row.get("reason") or "").strip():
            errors.append(f"{label} records no reason, so the absence explains nothing")
        # `partial` REFINES A FINDING AND NEVER ESTABLISHES ONE. Detached from
        # `partial-public-domain` it is inert in the page and misleading here,
        # so it is refused where it stands rather than silently dropped.
        if (isinstance(row.get("partial"), str) and row["partial"].strip()
                and finding != "partial-public-domain"):
            errors.append(
                f"{label} records a partial beside {finding!r}; only "
                f"partial-public-domain licenses an offer"
            )
        if not str(row.get("checked_on") or "").strip():
            errors.append(f"{label} records no checked_on date")
        if not (row.get("aliases_searched") or []) and finding != "not-surveyed":
            errors.append(
                f"{label} names no aliases_searched; a work looked for under one "
                f"name is a false absence waiting to happen"
            )
        if language in everywhere.get(work_id, set()):
            errors.append(
                f"{label} says the work reaches no {language}, and the library holds "
                f"an edition of it in {language}; delete the row rather than "
                f"publishing a text the page says does not exist"
            )

    # And the other direction: a work the catena renders, in no edition of a
    # language the reader is entitled to an answer about, with nothing here
    # saying so.
    for work_id in sorted(standing):
        holds = everywhere.get(work_id, set())
        for language in ANSWERABLE_LANGUAGES:
            if language in holds or (work_id, language) in seen:
                continue
            errors.append(
                f"{where}: {work_id} stands in the catena, is held in no {language}, "
                f"and no row here says why; absence is data and needs somewhere to "
                f"live (guidance/the-shape.md 4)"
            )
    return errors


def _author_equivalences(
    data: dict[str, Any], where: str, errors: list[str]
) -> dict[str, str]:
    """Declared source-library-name to harvest-name equivalences.

    Two naming conventions meet at this edge and some people are named
    differently in each. Matching them by resemblance is how two people become
    one, so each equivalence is a row with a reason, and an undeclared
    disagreement stays an error.
    """
    pairs: dict[str, str] = {}
    for ordinal, entry in enumerate(data.get("author_aliases") or (), start=1):
        label = f"{where}: author_aliases[{ordinal}]"
        if not isinstance(entry, dict) or set(entry) != {
            "source_library",
            "harvest",
            "reason",
        }:
            errors.append(f"{label} needs source_library, harvest and reason")
            continue
        if not str(entry.get("reason") or "").strip():
            errors.append(f"{label} needs a reason")
        pairs[str(entry["source_library"])] = str(entry["harvest"])
    return pairs


def _extent(value: Any) -> Extent | None:
    if not isinstance(value, dict) or set(value) != EXTENT_FIELDS:
        return None
    if (not isinstance(value["token"], str) or not value["token"]
            or any(type(value[field]) is not int for field in EXTENT_FIELDS - {"token"})):
        return None
    return Extent(**value)


def fragment_extents(fragment: dict) -> tuple[Extent, ...]:
    """The reviewed ranges in source order. Never substitute a hull across gaps."""
    extra = fragment.get("additional_extents", [])
    if not isinstance(extra, list) or ("additional_extents" in fragment and not extra):
        return ()
    extents = tuple(_extent(value) for value in (fragment.get("extent"), *extra))
    if any(value is None for value in extents):
        return ()
    return extents


def _fragment_extent_errors(root, fragment, label, ceilings):
    extents = fragment_extents(fragment)
    if not extents:
        return [f"{label} extent needs exactly {', '.join(sorted(EXTENT_FIELDS))} "
                "with integer coordinates; additional_extents, when supplied, must be a nonempty list of extents"]
    errors = []
    for i, extent in enumerate(extents):
        errors.extend(_extent_errors(root, label, extent, ceilings))
        if any(prior.token == extent.token and prior.start <= extent.end
               and extent.start <= prior.end for prior in extents[:i]):
            errors.append(f"{label}: separately recorded extents overlap")
    return errors


def _extent_fields(extents):
    """Use the current book's first range as the primary display address."""
    first, *extra = extents
    return {"extent": first._asdict(),
            **({"additional_extents": [item._asdict() for item in extra]} if extra else {})}


def _english_version_problems(sources, fragments, *, passage_ids=None, is_english=None):
    """Cross-references identify separately admitted editions of one textual unit.

    `is_english(passage id, expected)` says whether a passage is in English, None
    where its language is not recorded. It is asked of the passage records unless
    the caller has a way that does not read them all.
    """
    by_id = {row["passage_id"]: row for row in fragments
             if isinstance(row, dict) and isinstance(row.get("passage_id"), str)}

    def language(identifier):
        passage = sources.passages.get(identifier) or {}
        edition = sources.editions.get(passage_edition_id(sources, passage)) or {}
        return fold_language(edition.get("language"))

    if is_english is None:
        def is_english(identifier, _expected):
            known = language(identifier)
            return None if known is None else known == "en"

    for identifier, row in by_id.items():
        if "english_versions" not in row or (passage_ids is not None and identifier not in passage_ids):
            continue
        versions = row["english_versions"]
        if not isinstance(versions, list) or not versions:
            yield identifier, (f"{identifier}: english_versions needs a nonempty list")
            continue
        if is_english(identifier, False) is not False:
            yield identifier, (f"{identifier}: only a known non-English passage can link an English version")
        extents = fragment_extents(row)
        seen = set()
        for link in versions:
            if (not isinstance(link, dict) or set(link) - {"book"} != {"passage_id", "basis", "coverage"}
                    or not all(isinstance(value, str) and value.strip() for value in link.values())
                    or link["coverage"] not in ("whole", "excerpt")):
                yield identifier, (f"{identifier}: English version needs an id, a textual basis and whole/excerpt coverage")
                continue
            # Some translations stop before a comparison with another book.
            # The link can appear only where the corresponding text is held.
            advertised = extents
            if "book" in link:
                if (link["coverage"] != "excerpt" or not extents or link["book"] != extents[0].token
                        or all(extent.token == link["book"] for extent in extents)):
                    yield identifier, (f"{identifier}: only an excerpt of a multi-book fragment "
                                       "can name its primary book")
                    continue
                advertised = tuple(extent for extent in extents if extent.token == link["book"])
            target_id = link["passage_id"]
            target = by_id.get(target_id)
            if target_id in seen or not target or target.get("work_id") != row.get("work_id") or is_english(target_id, True) is not True:
                yield identifier, (f"{identifier}: {target_id} must be a distinct admitted English version of the same work")
                continue
            seen.add(target_id)
            others = fragment_extents(target)
            def readable_in_each_chapter(extent):
                overlapping = [other for other in others if other.token == extent.token
                               and other.start <= extent.end and extent.start <= other.end]
                return all(any(other.touches(chapter) for other in overlapping)
                           for chapter in range(extent.first_chapter, extent.last_chapter + 1))

            if not advertised or not all(readable_in_each_chapter(extent) for extent in advertised):
                yield identifier, (f"{identifier}: {target_id} must overlap the locus and be readable in every source chapter")
            elif link["coverage"] == "whole" and not all(any(
                    other.token == extent.token and other.start <= extent.start
                    and other.end >= extent.end for other in others) for extent in extents):
                yield identifier, (f"{identifier}: a whole English version must cover the full source locus")


def _english_version_errors(sources, fragments, *, passage_ids=None, is_english=None) -> list[str]:
    return [message for _, message in _english_version_problems(
        sources, fragments, passage_ids=passage_ids, is_english=is_english)]


def _publication_link_errors(root, sources, fragments, *, passage_ids=None, is_english=None):
    errors = _english_version_errors(sources, fragments, passage_ids=passage_ids, is_english=is_english)
    separated = [row for row in fragments if "additional_extents" in row
                 and (passage_ids is None or row["passage_id"] in passage_ids)]
    if separated:
        ceilings = _chapter_ceiling(root)
        for row in separated:
            errors.extend(_fragment_extent_errors(root, row, row["passage_id"], ceilings))
    return errors


def validate(root: Path = ROOT, *, passage_ids: Iterable[str] | None = None,
             edges: dict[str, Any] | None = None) -> list[str]:
    """Every reason the edge cannot be rendered, in a deterministic order.

    `passage_ids` asks about those rows alone, reading only the rows and source
    records they reach; `edges` is their `edges_naming`, when already read. Each named row meets every row-level rule. The
    rules about the corpus as a whole, such as recorded absences, belong to the
    unscoped call, which `make check-sources` runs.
    """
    selected = None if passage_ids is None else frozenset(str(one) for one in passage_ids)
    errors: list[str] = _catena_scope.validate(root)
    where = EDGES_RELATIVE.as_posix()
    if selected is None:
        data = load_edges(root)
    else:
        data = edges_naming(root, selected) if edges is None else edges

    declared = data.get("numbering")
    if declared != _projection.CANONICAL:
        errors.append(
            f"{where}: numbering is {declared!r}; a fragment anchors to "
            f"{_projection.CANONICAL!r} and to nothing else (Rule 3)"
        )

    sources = load_sources(root) if selected is None else _named_sources(root)
    scope = _catena_scope.Scope(root, works=sources.works)
    forms = book_forms(root)
    equivalent = _author_equivalences(data, where, errors)
    aliases = _load_yaml(root / ALIASES_RELATIVE)
    groups = {
        (str(group.get("author")), str(group.get("work"))): group
        for group in aliases.get("groups") or []
    }
    ceilings = _chapter_ceiling(root)
    covers: dict[int, str] = {}  # one answer per alias group, not one per fragment

    fragments = data.get("fragments")
    if not isinstance(fragments, list) or not fragments:
        errors.append(f"{where}: fragments must be a nonempty list")
        return sorted(errors)

    # Chapter attributions can identify a work before it has a book-harvest group.
    book_group_titles = {
        (author, str(title).casefold())
        for (author, name), group in groups.items()
        for title in [name, *group.get("titles", [])]
    }
    matched_works = {
        entry["work_id"] for entry in (aliases.get("review") or {}).get("canonical_work_ids", [])
        if isinstance(entry, dict) and isinstance(entry.get("work_id"), str)
        and (str(entry.get("author")), str(entry.get("work")).casefold()) in book_group_titles
    }
    matched_works.update(
        row["work_id"] for row in fragments
        if isinstance(row, dict) and isinstance(row.get("work_alias"), dict)
        and isinstance(row.get("work_id"), str)
    )
    seen: set[str] = set()
    for ordinal, fragment in enumerate(fragments, start=1):
        label = f"{where}: fragments[{ordinal}]"
        if selected is not None and (
                not isinstance(fragment, dict) or str(fragment.get("passage_id")) not in selected):
            if isinstance(fragment, dict):
                seen.add(str(fragment.get("passage_id")))
            continue
        if not isinstance(fragment, dict):
            errors.append(f"{label} must be a mapping")
            continue
        unknown = sorted(set(fragment) - FRAGMENT_FIELDS - OPTIONAL_FRAGMENT_FIELDS)
        missing = sorted(FRAGMENT_FIELDS - set(fragment))
        if unknown:
            errors.append(f"{label} has unknown fields: {', '.join(unknown)}")
        if missing:
            errors.append(f"{label} is missing: {', '.join(missing)}")
            continue

        passage_id = str(fragment["passage_id"])
        label = f"{where}: {passage_id}"
        if passage_id in seen:
            errors.append(f"{label} appears twice")
        seen.add(passage_id)

        if fragment.get("numbering") != _projection.CANONICAL:
            errors.append(
                f"{label} declares numbering {fragment.get('numbering')!r}, "
                f"not {_projection.CANONICAL!r} (Rule 3)"
            )

        if not str(fragment.get("basis") or "").strip():
            errors.append(f"{label} needs a basis")

        errors.extend(_fragment_extent_errors(root, fragment, label, ceilings))

        # The work, and the author derived from it once.
        work_id = str(fragment["work_id"])
        work = sources.works.get(work_id)
        decision = scope.work_decision(work_id)
        if not decision["eligible"]:
            errors.append(f"{label}: commentator scope is {decision['status']}: {decision['reason']}")
        if work is None:
            errors.append(f"{label} names work {work_id}, which is not a work record")
        author = str((work or {}).get("responsible") or "").strip()
        if work is not None and not author:
            errors.append(f"{label}: {work_id} has no responsible, so no author is derivable")

        # Rule 7's date, derived from the work and restated nowhere. A fragment
        # may override it, and must then say why in `text_date_basis`; it may not
        # agree with it, because a row that restates agreement is a row that can
        # later contradict it.
        errors.extend(_date_errors(label, fragment, work_id, work))

        alias = fragment.get("work_alias")
        if "no_harvest_alias" in fragment:
            reason = fragment["no_harvest_alias"]
            titles = {str(title).casefold() for title in
                      [(work or {}).get("title", ""), *((work or {}).get("alternate_titles") or [])] if title}
            known_title = any(
                group_author in (author, equivalent.get(author)) and any(
                    title.casefold() in titles for title in [group_title, *group.get("titles", [])])
                for (group_author, group_title), group in groups.items())
            if not isinstance(reason, str) or not reason.strip() or "work_alias" in fragment:
                errors.append(f"{label} needs either a work_alias or a specific no_harvest_alias reason")
            elif work_id in matched_works or known_title:
                errors.append(f"{label} no_harvest_alias contradicts a known harvest group")
        elif not isinstance(alias, dict) or set(alias) != {"author", "work"}:
            errors.append(f"{label} work_alias needs exactly author and work")
        else:
            key = (str(alias["author"]), str(alias["work"]))
            group = groups.get(key)
            if group is None:
                errors.append(
                    f"{label} work_alias {key[0]} / {key[1]} resolves to no group "
                    f"in {ALIASES_RELATIVE.as_posix()}"
                )
            else:
                if author and key[0] != author and equivalent.get(author) != key[0]:
                    errors.append(
                        f"{label}: {work_id} is by {author!r} and the alias group is "
                        f"by {key[0]!r}; the two identity spaces disagree"
                    )
                reason = covers.get(id(group))
                if reason is None:
                    reason = covers[id(group)] = title_covers_group(group, forms)
                if reason:
                    errors.append(
                        f"{label} cannot render: {key[0]} / {key[1]} fails the title "
                        f"check because {reason} (Rule 8, TASK-100)"
                    )

        errors.extend(_passage_errors(sources, label, passage_id, work_id, fragment, root=root))

    if selected is not None:
        def naming(field):
            return {**data, field: [
                entry for entry in data.get(field) or ()
                if isinstance(entry, dict) and isinstance(entry.get("passage_ids"), list)
                and selected & {str(one) for one in entry["passage_ids"]}]}

        # A parallel is read against every blocked entry: its other members
        # are blocked under their own names, not under the selected one.
        errors.extend(_blocked_errors(sources, naming("blocked"), where, seen))
        errors.extend(_parallel_errors(sources, naming("parallels"), where))
        errors.extend(_english_version_errors(sources, fragments, passage_ids=selected))
        errors.extend(_catena_snippets.reviewed(
            root, sources, data, passage_ids=selected, only_selected=True)[1])
        return sorted(errors)

    errors.extend(_blocked_errors(sources, data, where, seen))
    errors.extend(_parallel_errors(sources, data, where))
    errors.extend(_english_version_errors(sources, fragments))
    errors.extend(_catena_snippets.reviewed(root, sources, data)[1])
    if not scope.errors:
        try:
            reader_notes(root, scope, sources, data)
        except CatenaError as error:
            errors.extend(str(error).split("; "))
    errors.extend(_solved_case_errors(data, where, seen))
    errors.extend(
        _absence_errors(
            root,
            sources,
            {
                str(one["work_id"])
                for one in fragments
                if isinstance(one, dict) and one.get("work_id")
            },
        )
    )
    return sorted(errors)


def _blocked_errors(
    sources: Sources, data: dict[str, Any], where: str, rendered: set[str]
) -> list[str]:
    """A recorded refusal must be real, and must not be a place to hide a fragment.

    Every blocked passage has to exist, has to carry both a reason and a fix,
    and must not also stand in the rendered list. Without the last check the
    block would be a second answer to the same question, which is the fault this
    whole file is arranged to avoid.
    """
    errors: list[str] = []
    for ordinal, entry in enumerate(data.get("blocked") or (), start=1):
        label = f"{where}: blocked[{ordinal}]"
        if not isinstance(entry, dict) or set(entry) != {
            "passage_ids",
            "work_alias",
            "numbering",
            "extent",
            "reason",
            "fix",
        }:
            errors.append(
                f"{label} needs passage_ids, work_alias, numbering, extent, reason and fix"
            )
            continue
        # A blocked entry is placed by the same rules as a rendered one, so the
        # page can say "held here and not renderable" under the right chapter
        # rather than under the whole book.
        if entry.get("numbering") != _projection.CANONICAL:
            errors.append(f"{label} declares numbering that is not {_projection.CANONICAL!r}")
        if _extent(entry.get("extent")) is None:
            errors.append(f"{label} extent needs exactly {', '.join(sorted(EXTENT_FIELDS))}")
        for field in ("reason", "fix"):
            if not str(entry.get(field) or "").strip():
                errors.append(f"{label} needs a {field}")
        identifiers = entry.get("passage_ids")
        if not isinstance(identifiers, list) or not identifiers:
            errors.append(f"{label} needs at least one passage_id")
            continue
        for passage_id in identifiers:
            passage_id = str(passage_id)
            if passage_id not in sources.passages:
                errors.append(f"{label} names {passage_id}, which is not a passage record")
            if passage_id in rendered:
                errors.append(
                    f"{label} names {passage_id}, which is also rendered above; a "
                    f"fragment is blocked or held, never both"
                )
    return errors


def _parallel_errors(sources: Sources, data: dict[str, Any], where: str) -> list[str]:
    """Rule 15: one text under several disputed names is hung once, and says so.

    PL 52 prints De paralytico curato as Chrysologus's Sermo 50 and PL 57 prints
    the same text as Maximus of Turin's Homilia CVIII. Hung twice, the chain
    would show one voice as two witnesses. So the identity is declared rather
    than guessed, one member is hung under the received attribution, the
    others stay passage records with no row, and the hung row's own apparatus
    names them, so the page cannot fall silent about the other claimants.

    Four refusals carry the rule: a member not hung that stands in `fragments`
    (or in `blocked`, which also places it on the page); a hung member that is
    not a fragment; a member the library does not hold; and a hung row whose
    `text_date_basis` and `basis` do not name every other member by id. The
    rest refuse an entry too malformed for those four to be asked of it.
    """
    errors: list[str] = []
    rows = {
        str(fragment.get("passage_id")): fragment
        for fragment in data.get("fragments") or ()
        if isinstance(fragment, dict)
    }
    withheld = {
        str(passage_id)
        for entry in data.get("blocked") or ()
        if isinstance(entry, dict) and isinstance(entry.get("passage_ids"), list)
        for passage_id in entry["passage_ids"]
    }
    declared_in: dict[str, int] = {}
    for ordinal, entry in enumerate(data.get("parallels") or (), start=1):
        label = f"{where}: parallels[{ordinal}]"
        if not isinstance(entry, dict) or set(entry) != PARALLEL_FIELDS:
            errors.append(
                f"{label} needs passage_ids, hung, received_basis and identity_basis"
            )
            continue
        for field in ("received_basis", "identity_basis"):
            if not str(entry.get(field) or "").strip():
                errors.append(f"{label} needs its {field}")
        members = entry.get("passage_ids")
        if (
            not isinstance(members, list)
            or len(members) < 2
            or len({str(one) for one in members}) != len(members)
        ):
            errors.append(
                f"{label} needs two or more distinct passage_ids; one record under "
                f"one name is not a parallel"
            )
            continue
        members = [str(one) for one in members]
        for passage_id in members:
            if passage_id not in sources.passages:
                errors.append(
                    f"{label} names {passage_id}, which is not a passage record in "
                    f"the source library"
                )
            if passage_id in declared_in:
                errors.append(
                    f"{label} names {passage_id}, which parallels[{declared_in[passage_id]}] "
                    f"already names; one text is declared once"
                )
            else:
                declared_in[passage_id] = ordinal

        hung = str(entry.get("hung") or "")
        if hung not in members:
            errors.append(
                f"{label} hangs {hung or '(nothing)'}, which is not one of its passage_ids"
            )
            continue
        others = [one for one in members if one != hung]
        for passage_id in others:
            if passage_id in rows:
                errors.append(
                    f"{label}: {passage_id} is also hung as a fragment, so one text "
                    f"stands twice under two names; {hung} is hung and the others "
                    f"stay unmapped (Rule 15)"
                )
            if passage_id in withheld:
                errors.append(
                    f"{label}: {passage_id} also stands in blocked, which places it "
                    f"on the page; {hung} is hung and the others stay unmapped (Rule 15)"
                )
        row = rows.get(hung)
        if row is None:
            errors.append(
                f"{label} hangs {hung}, which is not a fragment above; the received "
                f"attribution is the one the catena renders (Rule 15)"
            )
            continue
        named = set(
            PASSAGE_REFERENCE.findall(
                " ".join(str(row.get(field) or "") for field in DISPUTE_FIELDS)
            )
        )
        silent = [one for one in others if one not in named]
        if silent:
            errors.append(
                f"{label}: the row for {hung} does not carry the dispute; its "
                f"{' and '.join(DISPUTE_FIELDS)} name no {', '.join(silent)} (Rule 15)"
            )
    return errors


def _extent_errors(
    root: Path, label: str, extent: Extent, ceilings: dict[str, int]
) -> list[str]:
    errors: list[str] = []
    if extent.token not in ceilings:
        errors.append(
            f"{label} extent names book {extent.token!r}, which the canonical "
            f"edition does not carry"
        )
        return errors
    if (extent.first_chapter, extent.first_verse) > (
        extent.last_chapter,
        extent.last_verse,
    ):
        errors.append(f"{label} extent ends before it begins")
    for chapter in (extent.first_chapter, extent.last_chapter):
        if chapter < 1 or chapter > ceilings[extent.token]:
            errors.append(
                f"{label} extent names {extent.token} {chapter}, past the "
                f"canonical last chapter {ceilings[extent.token]}"
            )
    for chapter, verse in (
        (extent.first_chapter, extent.first_verse),
        (extent.last_chapter, extent.last_verse),
    ):
        ceiling = _verse_ceiling(root, extent.token, chapter)
        if ceiling is None and 1 <= chapter <= ceilings[extent.token]:
            errors.append(f"{label} extent names {extent.token} {chapter} with no canonical verse bounds")
        elif ceiling is not None and (verse < 1 or verse > ceiling):
            errors.append(
                f"{label} extent names {extent.token} {chapter}:{verse}, past the "
                f"canonical last verse {ceiling}"
            )
    return errors


def _voice_errors(
    sources: Sources,
    label: str,
    work_id: str,
    edition_id: str,
    edition: dict[str, Any],
) -> list[str]:
    """That the page can say whose words these are, and that two signals agree.

    The page offers the reader the author's own language against a translation
    of it, so every fragment must be able to answer which it carries. Two
    independent signals answer it — the work's language history against the
    edition's language, and whether the edition names a translator — and this
    refuses the fragment when they disagree rather than preferring one.

    That has teeth in both directions. An edition in a language the author did
    not write, naming nobody, is a translation whose translator has been lost;
    an edition in the author's own language naming translators is either
    mislabelled or is a version of a version. Each reads perfectly on its own.
    """
    errors: list[str] = []
    work = sources.works.get(work_id) or {}
    if not isinstance(work.get("languages"), list) or not work.get("languages"):
        errors.append(
            f"{label}: {work_id} states no `languages`, so nothing can say whether "
            f"{edition_id} carries the author's own words or a translation of them"
        )
        return errors

    spoken, unknown = work_languages(work)
    if unknown:
        errors.append(
            f"{label}: {work_id} is written in {', '.join(unknown)}, which "
            f"`LANGUAGE_EQUIVALENTS` does not know; add the code there rather than "
            f"letting it compare unequal to every edition of the work"
        )
    stated = str(edition.get("language") or "")
    printed = fold_language(stated)
    if stated and printed is None:
        errors.append(
            f"{label}: {edition_id} is in {stated!r}, which `LANGUAGE_EQUIVALENTS` "
            f"does not know"
        )
    if unknown or printed is None or not spoken:
        return errors

    translators = [str(one) for one in (edition.get("translators") or ())]
    if printed in spoken and translators:
        errors.append(
            f"{label}: {edition_id} is in {stated}, which is a language {work_id} was "
            f"written in, and yet names {', '.join(translators)} as translators; it is "
            f"either an original mislabelled or a version nobody has said it is"
        )
    if printed not in spoken and not translators:
        errors.append(
            f"{label}: {edition_id} is in {stated} and {work_id} was written in "
            f"{', '.join(sorted(spoken))}, so it is a translation, and it names no "
            f"translator; a translation whose translator is unrecorded is one this "
            f"page would publish as though it were the author's own words"
        )
    return errors


def is_container_work(work: dict) -> bool:
    kind = str(work.get("work_type") or "")
    return kind == "collected-volume" or "anthology" in kind or "collection" in kind


def _passage_translators(fragment: dict, edition: dict) -> list[str]:
    """Credit the hands responsible for this passage in a divided translation."""
    roster = list(edition.get("translators") or ())
    if "passage_translators" not in fragment:
        return roster
    names = fragment["passage_translators"]
    if (not isinstance(names, list) or not names
            or any(not isinstance(name, str) or name not in roster for name in names)
            or len(set(names)) != len(names)):
        raise ValueError("passage_translators must name distinct translators credited by the edition")
    return names


def _passage_errors(
    sources: Sources,
    label: str,
    passage_id: str,
    work_id: str,
    fragment: dict[str, Any] | None = None,
    *, root: Path = ROOT,
) -> list[str]:
    errors: list[str] = []
    passage = sources.passages.get(passage_id)
    if passage is None:
        errors.append(f"{label} is not a passage record in the source library")
        return errors
    if not str(passage.get("locator") or passage.get("locus") or "").strip():
        errors.append(f"{label} has no locator, so a reader cannot check it")
    # Rule 1 renders L3, and L3 is the words. A passage with no `text` still
    # derives an author, a date and an extent, so it rendered as a fragment
    # that opens onto nothing: Sermo 50 reached Matthew 9 that way.
    if not str(passage.get("text") or "").strip():
        errors.append(
            f"{label} has no text: its passage record carries no transcription, "
            f"so the page would show a fragment with nothing in it (Rule 1); "
            f"collate the passage's text before hanging it on the edge"
        )

    edition_id = str(passage.get("edition_id") or "")
    segment_id = passage.get("segment_id")
    if isinstance(segment_id, str) and segment_id:
        segment = sources.segments.get(segment_id)
        if segment is None:
            errors.append(f"{label} names segment {segment_id}, which does not resolve")
        else:
            edition_id = str(segment.get("edition_id") or edition_id)
    edition = sources.editions.get(edition_id)
    if edition is None:
        errors.append(f"{label} reaches no edition record through {edition_id}")
        return errors
    reached = str(edition.get("work_id") or "")
    if reached != work_id:
        # The passage sits inside an anthology. That is the ordinary shape of a
        # patristic translation — Basil's Hexaemeron is printed inside NPNF
        # 2-8 — and refusing it outright would refuse most of the corpus. What
        # may not happen is deriving the label from the container, because the
        # container's `responsible` is its editors: NPNF 2-8's is "Philip
        # Schaff and Henry Wace", and a page taking the author from there would
        # publish Schaff as the author of Basil.
        #
        # So the relationship is declared instead of inferred. The fragment
        # names the container it is printed in, the container must actually be
        # an anthology, and the author still comes from the work record the
        # fragment names. A mismatch that is not declared, or a declaration
        # against something that is not a container, is still an error.
        declared = str((fragment or {}).get("constituent_of") or "")
        container_work = sources.works.get(reached) or {}
        kind = str(container_work.get("work_type") or "")
        if not declared:
            errors.append(
                f"{label} claims {work_id} but its edition belongs to {reached}; "
                f"declare constituent_of = {edition_id!r} if it is printed inside a "
                f"container, because a label derived from the container would name "
                f"the wrong author"
            )
        elif declared != edition_id:
            errors.append(
                f"{label} declares constituent_of {declared}, but the passage's "
                f"edition is {edition_id}"
            )
        elif not is_container_work(container_work):
            errors.append(
                f"{label} declares constituent_of {declared}, whose work {reached} "
                f"is {kind!r} and not a container"
            )
    if not str(edition.get("language") or "").strip():
        errors.append(f"{label}: {edition_id} declares no language")
    errors.extend(_voice_errors(sources, label, work_id, edition_id, edition))
    try:
        _passage_translators(fragment or {}, edition)
    except ValueError as error:
        errors.append(f"{label}: {error}")

    artifact = controlling_artifact(sources, passage, root=root)
    artifact_id = str((artifact or {}).get("id") or passage.get("segment_id")
                      or passage.get("artifact_id") or "")
    if artifact is None:
        errors.append(
            f"{label} reaches no artifact through {artifact_id or '(none)'}, so it "
            f"carries no licence (Rule 9)"
        )
        return errors
    errors.extend(_licence_errors(root, label, artifact, passage))
    basis = artifact.get("rights_basis")
    if (artifact.get("rights_status") == "licensed" and not isinstance(basis, str)) or not str(basis or "").strip():
        errors.append(f"{label}: {artifact_id} records no rights_basis")
    return errors


def _licence_errors(root: Path, label: str, artifact: dict[str, Any], passage: dict[str, Any]) -> list[str]:
    """Why this text may not be published (Rule 9). The check and the build both ask here."""
    import _reviewed_permissions
    errors = list(_reviewed_permissions.problems(root, artifact, passage))
    rights = str(artifact.get("rights_status") or "")
    identifier = str(artifact.get("license") or "")
    if rights not in PUBLISHABLE_RIGHTS and not _reviewed_permissions.allowed(root, artifact, passage) and not (
        rights == "licensed" and identifier in REDISTRIBUTABLE_LICENSES
    ):
        errors.append(
            f"{label}: {artifact.get('id') or 'its artifact'} is {rights or 'unstated'}"
            + (f" under {identifier}" if identifier else "")
            + ", which may not be published (Rule 9)"
        )
    return errors


def _solved_case_errors(data: dict[str, Any], where: str, known: set[str]) -> list[str]:
    errors: list[str] = []
    for ordinal, case in enumerate(data.get("solved_chapters") or (), start=1):
        if not isinstance(case, dict) or set(case) != {"token", "chapter", "passage_ids"}:
            errors.append(
                f"{where}: solved_chapters[{ordinal}] needs token, chapter and passage_ids"
            )
            continue
        for passage_id in case["passage_ids"] or ():
            if str(passage_id) not in known:
                errors.append(
                    f"{where}: solved_chapters[{ordinal}] names {passage_id}, which is "
                    f"not a fragment above"
                )
    return errors


# ---------------------------------------------------------------------------
# Additive UTF-16 text_structure projection (never alters verbatim `text`)
# ---------------------------------------------------------------------------

CATENA_AUREA_WORK_PREFIX = "work.thomas-aquinas.catena-aurea-"
_CANDIDATES_SCHEMA = "triptych-catena-aurea-candidates/v1"
_TERMINAL_PUNCTUATION = frozenset('.?!:;"”’)]')
_SUPERSCRIPT_DIGITS = "⁰¹²³⁴⁵⁶⁷⁸⁹"
_PARAGRAPH_BREAK = re.compile(r"(?:\r?\n[ \t]*){2,}")
_ED_NOTE_RE = re.compile(r"\[ed\.?\s*note(?:,\s*[^:\]]+)?\s*:[^\]]*\]", re.I)
_CATENA_AUREA_LEMMA_LEADER_RE = re.compile(r"^(?:Ver\.?\s*\d+|\d+|\[[0-9]+\]|[lI]\.\s|\d+[lI]\.)")

# Closed allowlist of patristic, gloss, and conciliar speaker heads verified
# across Catena Aurea in Marcum and in Matthaeum (plus standard Fathers for
# future CCEL Gospel witnesses). Longest forms come first for prefix safety.
_CATENA_AUREA_SPEAKER_HEADS = (
    "Second Council of Constantinople",
    "The Council of Ephesus",
    "Cyril of Alexandria",
    "Pseudo-Augustine",
    "Pseudo-Dionysius",
    "Pseudo-Jerome",
    "Pseudo-Origen",
    "Pseudo-Chrys.",
    "Pseudo-Chrys",
    "Psuedo-Chrys.",
    "Pseudo-Chyrs.",
    "Pseudo-Athan.",
    "Pseudo-Athan",
    "Pseudo-Dionys.",
    "Pseudo-Aug.",
    "Pseudo-Aug",
    "Psuedo-Aug.",
    "Petrus Alfonsus",
    "Greek Catena",
    "Cat. Gr.",
    "Greg. Nyss.",
    "Gregory Nyss.",
    "Ambrosiaster",
    "Chrysologus",
    "Chrysostom",
    "Severianus",
    "Cassiodorus",
    "Athanasius",
    "Epiphanius",
    "Fulgentius",
    "Lactantius",
    "Tertullian",
    "Theophylact",
    "Theophlyact",
    "Theophyact",
    "Damascenus",
    "Paschasius",
    "Augustine",
    "Dionysius",
    "Euthymius",
    "Gennadius",
    "Theodoret",
    "Theodotus",
    "Eusebius",
    "Irenaeus",
    "Lanfranc",
    "Nemesius",
    "Remigius",
    "Ambrose.",
    "Ambrose",
    "Bernard",
    "Cassian",
    "Clement",
    "Cyprian",
    "Gregory",
    "Isidore",
    "Josephus",
    "Maximus",
    "Prosper",
    "Rabanus",
    "Rufinus",
    "Chrysol.",
    "Chrysol",
    "Damasc.",
    "Damasc",
    "Dionys.",
    "Euthym.",
    "Cassiod.",
    "Faustus",
    "Glossa",
    "Gloss.",
    "Gloss",
    "Hilary",
    "Jerome",
    "Origen",
    "Origin",
    "Victor",
    "Alcuin",
    "Anselm",
    "Athan.",
    "Basil.",
    "Basil",
    "Chrys.",
    "Chrys",
    "Chyrs.",
    "Damas.",
    "Epiph.",
    "Euseb.",
    "Haymo",
    "Raban.",
    "Raban",
    "Remig.",
    "Remig",
    "Theod.",
    "Titus",
    "Ambr.",
    "Bede",
    "Clem.",
    "Cypr.",
    "Cyril",
    "Fulg.",
    "Greg.",
    "Greg",
    "Iren.",
    "Isid.",
    "Lact.",
    "Tert.",
    "Vict.",
    "Aug.",
    "Aug",
    "Hil.",
    "Leo",
    "Max.",
)

_CATENA_AUREA_SPEAKER_RE = re.compile(
    rf"^(?P<label>(?:{'|'.join(re.escape(head) for head in _CATENA_AUREA_SPEAKER_HEADS)})(?![A-Za-z])"
    rf"(?:(?:\s*[,;.]\s*|\s+)(?:[^:\[\n]|(?<=\d):(?=\d)){{1,80}})?\s*,?)"
    rf"(?:(?P<ednote>\s*\[(?:ed\.?\s*note|marg(?:in|\.)?\s*note)[^\]]*\])\s*:|\s*:)(?=\s|\.|$)"
)

# The 1843-1874 Oxford volumes on Luke and John set one name before each comment,
# in full or shortened as in this list, and never a colon: "Chrys. For", "Ambrose;
# He". The names are all those the two volumes print; nearly every one stands at
# the head of its own printed paragraph. One opens a comment only where a sentence
# has just ended and another begins, which is what keeps "against the followers of
# Origen, who say" and "Thomas called Didymus" in their sentences.
_CATENA_AUREA_OXFORD_EDITIONS = frozenset({
    "edition.thomas-aquinas.catena-aurea-in-lucam.1843-1865-english-oxford-composite-ia",
    "edition.thomas-aquinas.catena-aurea-in-ioannem.1874-english-oxford-checked-ia",
})
_CATENA_AUREA_OXFORD_NAMES = (
    "Ex Gestis Concilii Ephesini", "Ex Gestis Conc. Eph.",
    "Titus Bostrensis", "Isidore Peleus", "Dionysius Ar.", "Clem. Alex.", "Dion. Alex.",
    "Greek Expositor", "Greek Ex.", "Cyril of Jerus.", "Greg. Nyss.", "Greg. Naz.",
    "Titus Bost.", "Titus Bos.", "Titus Bos", "Tit. Bost.", "Tit. Bos.",
    "Pseudo-Chrys.", "Pseudo-Aug.", "Pseudo-Basil",
    "Theophylact", "Theophyl.", "Theophyl", "Chrysostom", "Athanasius", "Augustine", "Damascene",
    "Eusebius", "Epiphan.", "Athanas.", "Didymus", "Maximus", "Ambrose", "Cyprian", "Isidore",
    "Dionys.", "Damasc.", "Hilary", "Alcuin", "Jerome", "Origen", "Damas.", "Euseb.", "Epiph.",
    "Athan.", "Maxim.", "Chrys.", "Cyril", "Haymo", "Titus", "Basil", "Gloss", "Greg.", "Isid.",
    "Orig.", "Bede", "Aug.", "Max.", "Id.",
)
_CATENA_AUREA_OXFORD_SPEAKER_RE = re.compile(
    r"(?:^|(?<=[.!?:;] )|(?<=[.!?:;][’”)\]] )|(?<=[.!?:;][’”)\]]{2} ))(?<!St\. )"
    rf"(?P<label>(?:{'|'.join(map(re.escape, _CATENA_AUREA_OXFORD_NAMES))})(?:(?<=\.)|[.;:,]))"
    r"(?= (?:[A-Z“‘(\[]|i\. e\.|viz\.))"
)

_CATENA_AUREA_TRANSITION_RE = re.compile(
    r"(?P<label>(?:(?:And\s+)?(?:Wherefore|Whence|For|But|And|Hence|Therefore)\s+)?"
    r"(?:(?:therefore\s+)?(?:it|there)\s+(?:also\s+)?(?:goes\s+on|follows|continues|is\s+said|is\s+added|comes\s+after|subjoins)"
    r"|I\s+goes\s+on"
    r"|Again"
    r"|And\s+this\s+is\s+(?:that\s+which|what)\s+is\s+added"
    r"|Where\s+it\s+is\s+said)"
    r"\s*:)(?=\s|$)",
    re.I,
)


def _utf16_converter(text: str):
    """Map Unicode code-point offsets in `text` to UTF-16 code units in O(N)."""
    utf16_len = len(text.encode("utf-16-le")) // 2
    if utf16_len == len(text):
        return (lambda idx: idx), utf16_len
    offsets = [0] * (len(text) + 1)
    pos = 0
    for idx, ch in enumerate(text):
        pos += 2 if ord(ch) > 0xFFFF else 1
        offsets[idx + 1] = pos
    return offsets.__getitem__, utf16_len


def _trimmed_span(text: str, start: int, end: int) -> tuple[int, int] | None:
    while start < end and text[start].isspace():
        start += 1
    while end > start and text[end - 1].isspace():
        end -= 1
    return (start, end) if start < end else None


def _catena_aurea_candidates(
    root: Path, artifact: dict[str, Any] | None
) -> tuple[bool, frozenset[int]]:
    """Load sibling CCEL `candidates*.json` scripture line numbers, if present."""
    if not isinstance(artifact, dict):
        return False, frozenset()
    rel_path = artifact.get("path")
    if not isinstance(rel_path, str) or not rel_path.strip():
        return False, frozenset()
    artifact_id = str(artifact.get("id") or "")
    resolved_root = Path(root).resolve()
    art_path = resolved_root / rel_path
    artifacts_dir = art_path.parent.parent
    cache = _COMMAND_CANDIDATES.get()
    cache_key = (resolved_root, str(artifacts_dir), artifact_id)
    if cache is not None and cache_key in cache:
        return cache[cache_key]
    candidate_paths: list[Path] = []
    if artifacts_dir.is_dir():
        candidate_paths.extend(sorted(artifacts_dir.glob("candidates*/candidates*.json")))
    if not candidate_paths and art_path.parent.is_dir():
        candidate_paths.extend(sorted(art_path.parent.glob("candidates*.json")))
    result: tuple[bool, frozenset[int]] = (False, frozenset())
    for candidate_path in candidate_paths:
        if not candidate_path.is_file():
            continue
        try:
            payload = json.loads(candidate_path.read_bytes().decode("utf-8"))
        except (OSError, UnicodeError, ValueError):
            continue
        if not isinstance(payload, dict) or payload.get("schema") != _CANDIDATES_SCHEMA:
            continue
        declared_artifact = payload.get("artifact_id")
        if declared_artifact and artifact_id and declared_artifact != artifact_id:
            continue
        scripture = frozenset(
            int(row["line"])
            for row in payload.get("paragraphs") or ()
            if isinstance(row, dict)
            and row.get("source_class") == "scripture"
            and type(row.get("line")) is int
        )
        result = (True, scripture)
        break
    if cache is not None:
        cache[cache_key] = result
    return result


def _segment_paragraph_spans(
    text: str, segments: list[Any], *, is_ccel: bool
) -> list[tuple[int, int, int | None]] | None:
    """Recover paragraph code-point spans from collapsed `transcription_segments`."""
    if len(segments) < 2 or not all(isinstance(seg, dict) for seg in segments):
        return None
    raw_texts = [str(seg.get("text") or "") for seg in segments]
    if any(not piece for piece in raw_texts):
        return None
    spans: list[tuple[int, int, int | None]] = []
    if " ".join(raw_texts) == text:
        if not is_ccel:
            avg_len = sum(len(piece) for piece in raw_texts) / len(raw_texts)
            term_frac = (
                sum(
                    1 for piece in raw_texts
                    if piece.rstrip().rstrip(_SUPERSCRIPT_DIGITS)[-1:] in _TERMINAL_PUNCTUATION
                )
                / len(raw_texts)
            )
            if avg_len < 220 or term_frac < 0.75:
                return None
        pos = 0
        for seg, piece in zip(segments, raw_texts):
            end = pos + len(piece)
            trimmed = _trimmed_span(text, pos, end)
            if trimmed is not None:
                line_num = seg.get("line") if type(seg.get("line")) is int else None
                spans.append((trimmed[0], trimmed[1], line_num))
            pos = end + 1
        return spans if spans else None
    # Some witnesses (e.g. Pearse's Severian) normalize NBSP or runs of spaces
    # between `transcription_segments` and `text` while keeping identical words.
    text_tokens = list(re.finditer(r"\S+", text))
    seg_words = [piece.split() for piece in raw_texts]
    if any(not words for words in seg_words):
        return None
    flat_words = [word for words in seg_words for word in words]
    if len(flat_words) != len(text_tokens) or any(
        tok.group(0) != word for tok, word in zip(text_tokens, flat_words)
    ):
        return None
    cursor = 0
    candidate_spans: list[tuple[int, int, int | None]] = []
    for seg, words in zip(segments, seg_words):
        first_tok = text_tokens[cursor]
        last_tok = text_tokens[cursor + len(words) - 1]
        cursor += len(words)
        line_num = seg.get("line") if type(seg.get("line")) is int else None
        candidate_spans.append((first_tok.start(), last_tok.end(), line_num))
    if not is_ccel:
        avg_len = sum(end - start for start, end, _ in candidate_spans) / len(candidate_spans)
        term_frac = (
            sum(
                1 for start, end, _ in candidate_spans
                if text[start:end].rstrip().rstrip(_SUPERSCRIPT_DIGITS)[-1:] in _TERMINAL_PUNCTUATION
            )
            / len(candidate_spans)
        )
        if avg_len < 220 or term_frac < 0.75:
            return None
    return candidate_spans if candidate_spans else None


def _validate_text_structure(structure: dict[str, Any], utf16_len: int) -> None:
    """Verify every UTF-16 offset invariant before emitting `text_structure`."""
    if structure.get("version") != 1:
        raise CatenaError("text_structure version must be 1")
    paragraphs = structure.get("paragraphs")
    if not isinstance(paragraphs, list) or not paragraphs:
        raise CatenaError("text_structure paragraphs must be a nonempty list")
    prev_end = 0
    for para in paragraphs:
        start, end = para.get("start"), para.get("end")
        if (
            type(start) is not int
            or type(end) is not int
            or not (prev_end <= start < end <= utf16_len)
        ):
            raise CatenaError(f"text_structure paragraph bounds invalid: {start}..{end} (len {utf16_len})")
        if para.get("kind") not in {"lemma", "commentary", "plain"}:
            raise CatenaError(f"text_structure unsupported paragraph kind: {para.get('kind')!r}")
        speaker_end = start
        if "speaker" in para:
            sp = para["speaker"]
            if (
                not isinstance(sp, list)
                or len(sp) != 2
                or any(type(v) is not int for v in sp)
                or not (start <= sp[0] < sp[1] <= end)
            ):
                raise CatenaError(f"text_structure invalid speaker span: {sp!r}")
            speaker_end = sp[1]
        if "transition" in para:
            tr = para["transition"]
            if (
                not isinstance(tr, list)
                or len(tr) != 2
                or any(type(v) is not int for v in tr)
                or not (speaker_end <= tr[0] < tr[1] <= end)
            ):
                raise CatenaError(f"text_structure invalid transition span: {tr!r}")
        if "notes" in para:
            notes = para["notes"]
            if not isinstance(notes, list) or not notes:
                raise CatenaError("text_structure notes must be a nonempty list when present")
            note_prev = start
            for note in notes:
                if (
                    not isinstance(note, list)
                    or len(note) != 2
                    or any(type(v) is not int for v in note)
                    or not (note_prev <= note[0] < note[1] <= end)
                ):
                    raise CatenaError(f"text_structure invalid note span: {note!r}")
                note_prev = note[1]
        prev_end = end


def text_structure_for_passage(
    root: Path,
    passage: dict[str, Any],
    text: str,
    *,
    work_id: str = "",
    artifact: dict[str, Any] | None = None,
) -> dict[str, Any] | None:
    """Derive deterministic UTF-16 `text_structure` sidecar without altering `text`.

    Shared by static `_structure_files` and indexed `_reader_commentary_products`
    so both surfaces emit byte-identical text payloads.
    """
    if not isinstance(text, str) or not text.strip():
        return None
    is_catena_aurea = str(work_id or "").startswith(CATENA_AUREA_WORK_PREFIX)
    is_ccel, scripture_lines = (
        _catena_aurea_candidates(root, artifact) if is_catena_aurea else (False, frozenset())
    )
    segments = passage.get("transcription_segments") if isinstance(passage, dict) else None

    raw_spans: list[tuple[int, int, int | None]] = []
    if "\n\n" in text:
        cursor = 0
        for match in _PARAGRAPH_BREAK.finditer(text):
            trimmed = _trimmed_span(text, cursor, match.start())
            if trimmed is not None:
                raw_spans.append((trimmed[0], trimmed[1], None))
            cursor = match.end()
        trimmed = _trimmed_span(text, cursor, len(text))
        if trimmed is not None:
            raw_spans.append((trimmed[0], trimmed[1], None))
    elif "\n" not in text and isinstance(segments, list) and len(segments) >= 2:
        recovered = _segment_paragraph_spans(text, segments, is_ccel=is_ccel)
        if recovered is not None:
            raw_spans = recovered
    if not raw_spans:
        trimmed = _trimmed_span(text, 0, len(text))
        if trimmed is None:
            return None
        line_num = (
            segments[0].get("line")
            if isinstance(segments, list)
            and len(segments) == 1
            and isinstance(segments[0], dict)
            and type(segments[0].get("line")) is int
            else None
        )
        raw_spans = [(trimmed[0], trimmed[1], line_num)]

    in_oxford = isinstance(passage, dict) and passage.get("edition_id") in _CATENA_AUREA_OXFORD_EDITIONS
    if in_oxford:
        # Ten comments of some 6,400 begin inside the paragraph of the one before.
        starts = {match.start() for match in _CATENA_AUREA_OXFORD_SPEAKER_RE.finditer(text)}
        cuts = sorted(starts | {bound for start, end, _ in raw_spans for bound in (start, end)})
        raw_spans = [
            (*trimmed, None) for start, end in zip(cuts, cuts[1:])
            if (trimmed := _trimmed_span(text, start, end)) is not None
        ]

    to_u16, utf16_len = _utf16_converter(text)
    paragraphs: list[dict[str, Any]] = []
    for start, end, line_num in raw_spans:
        chunk = text[start:end]
        notes = [[to_u16(start + m.start()), to_u16(start + m.end())] for m in _ED_NOTE_RE.finditer(chunk)]
        speaker: list[int] | None = None
        transition: list[int] | None = None
        if is_catena_aurea:
            m_sp = (_CATENA_AUREA_OXFORD_SPEAKER_RE if in_oxford else _CATENA_AUREA_SPEAKER_RE).match(chunk)
            if in_oxford:
                # A section is its verses and then the comments on them.
                verses = starts and not any("speaker" in one for one in paragraphs)
                kind = ("commentary" if m_sp else
                        "lemma" if verses or _CATENA_AUREA_LEMMA_LEADER_RE.match(chunk) else "plain")
            elif is_ccel and line_num in scripture_lines:
                if (
                    not m_sp
                    and chunk != "Amen."
                    and _CATENA_AUREA_LEMMA_LEADER_RE.match(chunk)
                ):
                    kind = "lemma"
                elif chunk == "Amen.":
                    kind = "plain"
                else:
                    kind = "commentary"
            elif is_ccel:
                kind = "plain" if chunk == "Amen." else "commentary"
            else:
                kind = "commentary" if m_sp else "plain"
            if kind == "commentary":
                if m_sp:
                    ednote = not in_oxford and m_sp.group("ednote")
                    sp_end = len(m_sp.group("label").rstrip()) if ednote else m_sp.end()
                    speaker = [to_u16(start), to_u16(start + sp_end)]
                    rest_off = m_sp.end()
                    while rest_off < len(chunk) and chunk[rest_off].isspace():
                        rest_off += 1
                    m_tr = _CATENA_AUREA_TRANSITION_RE.match(chunk, rest_off)
                    if m_tr:
                        transition = [to_u16(start + rest_off), to_u16(start + m_tr.end())]
                else:
                    m_tr = _CATENA_AUREA_TRANSITION_RE.match(chunk)
                    if m_tr:
                        transition = [to_u16(start), to_u16(start + m_tr.end())]
        else:
            kind = "plain"
        entry: dict[str, Any] = {
            "start": to_u16(start),
            "end": to_u16(end),
            "kind": kind,
        }
        if speaker is not None:
            entry["speaker"] = speaker
        if transition is not None:
            entry["transition"] = transition
        if notes:
            entry["notes"] = notes
        paragraphs.append(entry)

    if not (
        len(paragraphs) > 1
        or any(p["kind"] == "lemma" or "speaker" in p or "notes" in p for p in paragraphs)
    ):
        return None
    result = {"version": 1, "paragraphs": paragraphs}
    _validate_text_structure(result, utf16_len)
    return result


# ---------------------------------------------------------------------------
# What the browser is given
# ---------------------------------------------------------------------------


def _english_versions_for_book(fragment: dict, token: str) -> list[dict]:
    """Publish the checked links for this book in the reader's existing format."""
    return [
        {key: value for key, value in link.items() if key != "book"}
        for link in fragment.get("english_versions", []) if link.get("book", token) == token
    ]


def _noted(ask, *given):
    """What `_catena_notes` answers, with its refusal as this module's own."""
    try:
        return ask(*given)
    except _catena_notes.NotesError as error:
        raise CatenaError(str(error)) from error


def reader_notes(
    root: Path, scope: "_catena_scope.Scope", sources: Sources, edges: dict[str, Any],
) -> _catena_notes.ReaderNotes:
    """The three inventories, for a build: a row on nothing held is a typing error, and stops it."""
    if scope.errors:
        raise CatenaError("the author-standing registry is invalid: " + "; ".join(scope.errors))
    notes = _noted(_catena_notes.load, root)
    published = {str(one.get("passage_id")) for one in edges.get("fragments") or () if isinstance(one, dict)}
    errors = _catena_notes.problems(
        notes, persons=scope.registry.by_id, works=sources.works, editions=sources.editions, passages=published)
    if errors:
        raise CatenaError("; ".join(errors))
    return notes.without_pairs(published)


def fragments_for_book(
    root: Path,
    token: str,
    *,
    scope=None,
    sources=None,
    edges=None,
    passage_ids=None,
    include_text_structure: bool = True,
    snippets=None,
    validated_links: bool = False,
    notes: _catena_notes.ReaderNotes | None = None,
) -> list[dict[str, Any]]:
    """Every held fragment on a book, at its own extent, in chronological order.

    Chapter-keyed nothing: Rule 5 stores the extent and derives the view, and
    Rule 6 wants a fragment that spans chapters to appear under each of them
    once rather than be cut at the boundary. Both are properties of a reader's
    question, so both are answered in the browser from this, and no chapter
    table is written to disk for anything to disagree with.

    Rule 7's order is by the date of the text, then by author, work and extent,
    then by locator read as numbers, so that a tie and a missing year both sort
    the same way on every build.
    """
    data = load_edges(root) if edges is None else edges
    sources = _sources_cache(root) if sources is None else sources
    scope = scope or _catena_scope.Scope(root, works=sources.works)
    if scope.errors:
        raise CatenaError("the author-standing registry is invalid: " + "; ".join(scope.errors))
    if notes is None:
        notes = _noted(_catena_notes.load, root).without_pairs(
            {str(one.get("passage_id")) for one in data.get("fragments") or ()})
    if snippets is None:
        snippets, snippet_errors = _catena_snippets.reviewed(
            root, sources, data, passage_ids=passage_ids)
    else:
        snippet_errors = []
    link_errors = ([] if validated_links else _publication_link_errors(
        root, sources, data.get("fragments") or [], passage_ids=passage_ids))
    if snippet_errors or link_errors:
        raise CatenaError("\n".join(snippet_errors + link_errors))
    rows: list[dict[str, Any]] = []
    for fragment in data.get("fragments") or ():
        if passage_ids is not None and fragment.get("passage_id") not in passage_ids:
            continue
        extents = fragment_extents(fragment)
        if not extents:
            raise CatenaError(f"{fragment.get('passage_id')}: invalid fragment extents")
        local = [extent for extent in extents if extent.token == token]
        if not local:
            continue
        versions = _english_versions_for_book(fragment, token)
        passage = sources.passages.get(str(fragment["passage_id"])) or {}
        work_id = str(fragment["work_id"])
        # Every edge is published or the build stops. A row passed over here once
        # left a page that had lost an author and said nothing about it.
        decision = scope.work_decision(work_id)
        if not decision["eligible"]:
            raise CatenaError(f"{fragment['passage_id']}: {work_id} may not be published here: {decision['reason']}")
        work = sources.works.get(work_id) or {}
        edition_id = passage_edition_id(sources, passage)
        edition = sources.editions.get(edition_id) or {}
        if not passage.get("text") or not edition:
            raise CatenaError(f"{fragment['passage_id']}: commentary requires a held passage text and edition")
        artifact = controlling_artifact(sources, passage, root=root)
        if artifact is None:
            raise CatenaError(f"{fragment['passage_id']}: reaches no artifact, so it carries no licence (Rule 9)")
        licence_problems = _licence_errors(root, str(fragment["passage_id"]), artifact, passage)
        if licence_problems:
            raise CatenaError("; ".join(licence_problems))
        voice = voice_of(work, edition)
        translators = _passage_translators(fragment, edition)
        kind = _catena_products.translation_kind(edition, translators) if voice == TRANSLATION else None
        published = _noted(notes.published, str(fragment["passage_id"]), passage)
        if published is not passage and fragment["passage_id"] in snippets:
            raise CatenaError(f"{fragment['passage_id']}: its reviewed snippets count from a heading left out here")
        passage_text = str(published["text"])
        structure_sidecar = (
            text_structure_for_passage(
                root, published, passage_text, work_id=work_id, artifact=artifact
            )
            if include_text_structure else None
        )
        rows.append(
            {
                "id": str(fragment["passage_id"]),
                # The source-library identity, carried so that a consumer can
                # join this fragment to what is recorded ABOUT its work — which
                # languages the work does not reach, and why — without matching
                # on a displayed author and title, two strings that exist to be
                # read rather than to be keys.
                "work_id": work_id,
                # Derived, never stored beside the work reference.
                "author": scope.shown_name(str(work.get("responsible") or "")),
                "person": str(decision["person_id"] or ""),
                "work": str(work.get("title") or ""),
                **_date_fields(fragment, work, notes.composition(work_id)),
                "language": str(edition.get("language") or ""),
                # Whose words, on the axis the reader actually chooses along.
                # Derived from the work and the edition together, because the
                # edition alone cannot tell Ambrose's Latin from Eustathius's.
                "voice": voice,
                # Whether a person or a machine made the version, where the record
                # says. Absent on a translation, it is not established, and
                # `check` names the edition.
                **({"translation_kind": kind} if kind else {}),
                "edition": str(edition.get("title") or ""),
                "edition_published": str(edition.get("publication") or ""),
                # What a reader should know of the author's standing, of the state
                # of this text and of its first printing, where `_catena_notes` has it.
                **notes.fields(str(decision["person_id"] or ""), work_id, edition_id, str(fragment["passage_id"])),
                "translators": translators,
                "locator": str(passage.get("locus") or ""),
                **({"english_versions": versions} if versions else {}),
                "rights": str(artifact.get("rights_status") or ""),
                **_rights_notice(artifact, root=root),
                # Shown truthfully or not at all. `inspected` means someone read
                # it; `verified` means it was collated against the controlling
                # witness. Two agreeing web transcriptions are the first and not
                # the second, and a page that printed them alike would be
                # claiming a check nobody performed.
                "review": (
                    "verified" if "verified" in (passage.get("states") or ())
                    else "inspected" if "inspected" in (passage.get("states") or ())
                    else "acquired"
                ),
                # The container a fragment is printed inside, where it is not
                # printed under its own work's edition. Named so the source line
                # can say where a reader would actually find it.
                "container": str((fragment.get("constituent_of") or "")),
                "basis": str(fragment.get("basis") or ""),
                "text": passage_text,
                "source_record": _catena_snippets.source_record(passage, artifact, edition_id),
                **({"snippets": _catena_snippets.project(
                    passage["text"], snippets[fragment["passage_id"]])}
                   if fragment["passage_id"] in snippets else {}),
                **({"text_structure": structure_sidecar} if structure_sidecar is not None else {}),
                **_extent_fields([local[0], *(e for e in extents if e != local[0])]),
            }
        )
    rows.sort(key=_catena_products.reading_key)
    return rows


_INDEX_CACHE: dict[Path, Any] = {}


def _commentary_index(root: Path) -> Any:
    """The harvested index, read once per root.

    It is a megabyte of YAML and the canon has seventy-three books; reading it
    per book turned one derivation into seventy-three and took the emit past two
    minutes.
    """
    if root not in _INDEX_CACHE:
        _INDEX_CACHE[root] = _load_yaml(root / INDEX_RELATIVE)
    return _INDEX_CACHE[root]


def leads_for_book(root: Path, token: str, name: str, *, scope=None, discovery=None) -> dict[str, list[dict[str, str]]]:
    """L1 rows for a book, keyed by chapter, with the confidence removed.

    Rule 2 is enforced here rather than in the page. Once a work's fragments are
    held its L1 confidence is irrelevant for presence, and a confidence printed
    beside a real excerpt invites a reader to discount a text that is simply
    there. Dropping the column at generation is the same guard `bibles.json`
    uses against a licensed edition: a page cannot show what it was never sent.
    """
    index = _commentary_index(root) if discovery is None else discovery
    scope = scope or _catena_scope.Scope(root, works=_sources_cache(root).works)
    prefix = f"{name} "
    leads: dict[str, list[dict[str, str]]] = {}
    for entry in index.get("passages") or ():
        passage = str(entry.get("passage") or "")
        if not passage.startswith(prefix):
            continue
        rest = passage[len(prefix):]
        if not rest.isdigit():
            continue
        # A row that declares its own numbering is declaring a DIFFERENT one:
        # the index carries a file-level system and marks only the exceptions.
        # Three such rows exist — Joel 3, Esther 4 and Isaiah 8 — reached only
        # by Lectionary-numbered citations that mean Vulgate Joel 2:28-32,
        # Esther 13:9-11 and Isaiah 9:1-4. Serving them under a Vulgate chapter
        # of the same number attaches real commentary to text it was never about,
        # which is Rule 3's failure wearing a chapter number instead of a verse.
        if entry.get("numbering"):
            continue
        works = []
        for work in entry.get("works") or ():
            if not scope.lead_decision(work)["eligible"]:
                continue
            works.append(
                {
                    "author": scope.shown_name(str(work.get("author") or "Unknown")),
                    "title": str(work.get("title") or ""),
                    "date": _catena_products.lead_year(work.get("date")),
                }
            )
        works.sort(key=lambda row: (
            row["date"] is None,
            row["date"] or 0,
            row["author"],
            row["title"],
        ))
        # A harvest can cite one work twice, under two forms of its author's name.
        cited: dict[tuple[str, str], dict[str, str]] = {}
        for row in works:
            cited.setdefault((row["author"], row["title"]), row)
        leads[rest] = list(cited.values())
    return leads


def _load_yaml_header(path: Path) -> Any:
    """Parse top-level Bible index metadata without parsing megabytes of passages."""
    if not path.is_file():
        raise CatenaError(f"{path}: not found")
    try:
        size = path.stat().st_size
    except OSError:
        return _load_yaml(path)
    if size <= 16384:
        return _load_yaml(path)
    lines: list[bytes] = []
    with path.open("rb") as handle:
        for raw in handle:
            if raw.startswith(b"passages:"):
                break
            lines.append(raw)
    yaml_mod = _yaml()
    loader = getattr(yaml_mod, "CSafeLoader", yaml_mod.SafeLoader)
    return yaml_mod.load(b"".join(lines).decode("utf-8"), Loader=loader) or {}


def offered_editions(root: Path) -> list[dict[str, str]]:
    """The publishable editions and the numbering each declares."""
    editions = []
    for path in sorted((root / BIBLES_RELATIVE).glob("*/index.yaml")):
        index = _load_yaml_header(path)
        if not index.get("publishable"):
            continue
        editions.append(
            {
                "id": path.parent.name,
                "numbering": str(index.get("numbering") or ""),
                "psalter": str(index.get("psalter") or ""),
            }
        )
    return editions


def _scripture_editions(root: Path) -> list[tuple[_loci.EditionReader, Any]]:
    """The offered editions, through the Bible resolver that owns their loci."""
    offered = {edition["id"] for edition in offered_editions(root)}
    if not offered:
        return []
    register = _index_bible(root)
    readers = []
    for name, edition in sorted(register.EDITIONS.items()):
        if name not in offered or not edition["publishable"]:
            continue
        artifacts = root / "src/sources/works" / str(edition["artifacts"])
        bible = register.Bible(artifacts)
        carried = {
            tuple(point): (
                None if target is None else tuple(target),
                bible.alias_notes.get(".".join(map(str, point)), ""),
            )
            for point, target in bible.aliases.items()
        }
        reader = _loci.EditionReader(
            name,
            _psalms.addressing(str(edition["numbering"]), str(edition["psalm_titles"])),
            carried,
            frozenset((token, chapter) for token, chapter, _ in carried),
        )
        readers.append((reader, bible))
    return readers


def scripture_for_book(
    root: Path, book: dict[str, Any], editions: list[tuple[_loci.EditionReader, Any]] | None = None,
) -> dict[str, Any]:
    """Every canonical chapter's citation, independent of commentary coverage.

    Only addresses enter this lazy book file. Psalm splitting and title
    treatment stay with _psalms; which printed verses make up the chapter in each
    edition, and which canonical verses each of them carries, is
    `_catena_alignment`'s answer; and the browser fetches unaltered native chapters.
    """
    editions = _scripture_editions(root) if editions is None else editions
    token, name = str(book["token"]), str(book["name"])
    chapters: dict[str, dict[str, Any]] = {}
    canonical: dict[int, tuple[int, ...]] = {}
    for chapter in range(1, int(book["last_chapter"]) + 1):
        path = root / BIBLES_RELATIVE / CANONICAL_BIBLE / "chapters" / token / f"{chapter}.json"
        verses = json.loads(path.read_text(encoding="utf-8")).get("verses") or {}
        canonical[chapter] = tuple(sorted(int(key) for key in verses if str(key).isdigit()))
        if not canonical[chapter]:
            raise CatenaError(f"{path}: canonical chapter carries no numbered verses")
    placed = {
        reader.id: _catena_alignment.book(token, canonical, reader, bible) for reader, bible in editions
    }
    for chapter, numbers in canonical.items():
        citation: dict[str, Any] = {
            "ref": f"{'Psalm' if name == _psalms.PSALMS else name} {chapter}",
            "book": name,
            "token": token,
            "numbering": _projection.CANONICAL,
            "loci": {},
            "unresolved": None,
        }
        begin, end = {"chapter": chapter}, {"chapter": chapter}
        if token == _psalms.PSALMS_TOKEN:
            # Whole-psalm mappings must retain their open bounds through recasting.
            # The verse picker separately needs the canonical printed endpoints.
            citation["canonical_bounds"] = {"first": numbers[0], "last": numbers[-1]}
        else:
            begin["verse"], end["verse"] = numbers[0], numbers[-1]
        try:
            converted = {
                system: _psalms.convert_range_whole(name, begin, end, _projection.CANONICAL, system)
                for system in _psalms.SYSTEMS
            }
            addressed, refused = _psalms.addressed(name, converted)
        except _psalms.NumberingError as error:
            citation["unresolved"] = str(error)
            chapters[str(chapter)] = citation
            continue
        citation["loci"] = {
            key: [locus for piece in pieces
                  for locus in _loci.range_to_loci(piece["begin"], piece.get("end") or piece["begin"])]
            for key, pieces in addressed.items()
        }
        departures, links = {}, {"*": _catena_alignment.IDENTITY}
        for reader, _ in editions:
            here = placed[reader.id][chapter]
            if here.refused:
                refused[reader.id] = f"{reader.id}: {here.refused}"
                continue
            if list(here.loci) != citation["loci"].get(reader.addressing):
                departures[reader.id] = list(here.loci)
            carried = _catena_alignment.links(token, chapter, here, numbers)
            if carried != links["*"]:
                links[reader.id] = carried
        citation["links"] = links
        if departures:
            citation["edition_loci"] = departures
        if refused:
            citation["refused"] = refused
        chapters[str(chapter)] = citation
    return {"schema": "triptych-catena-scripture/v1", "token": token, "chapters": chapters}


def refusals_for_book(root: Path, token: str, *, offered: list[dict[str, str]] | None = None) -> dict[str, list[dict[str, Any]]]:
    """Where the projection declines to place a canonical locus in an edition.

    Rule 4: where the projection refuses, the page refuses. It must not fall
    back to the same verse number, which is the wrong answer wearing the right
    one's clothes. The refusals are computed here and shipped as data because
    `guidance/web-data.md` keeps numbering logic out of the browser entirely —
    the page reads a list, it does not resolve anything.

    Genesis reaches no refusal, and that is not a reason to leave the path
    untested: the psalter is where they live. The concordance records sixteen
    psalms as `displaced`, meaning that English Bibles divide their bodies
    differently from the Hebrew numbering. That is a fact about those Bibles and
    not about the psalm: an edition whose verses `_catena_alignment` places owes
    no refusal here, whichever numbering it prints.
    """
    refusals: dict[str, list[dict[str, Any]]] = {}
    for edition in (offered_editions(root) if offered is None else offered):
        rows: list[dict[str, Any]] = []
        if token == "Ps":
            for row in _projection.displaced_psalms():
                # The row names the psalm by the Hebrew numbering's number.
                psalm = _psalms.convert_point(
                    int(row.cited_locus.split(".")[1]), None, "hebrew", _projection.CANONICAL)[0]
                if _catena_alignment.places_psalm(edition["id"], psalm):
                    continue
                rows.append(
                    {
                        "chapter": psalm,
                        "verse": None,
                        "kind": row.kind,
                        "note": row.note,
                    }
                )
            if edition["numbering"] != _projection.CANONICAL:
                for row in _projection.psalm_rows(edition["numbering"]):
                    if row.kind != "unrecorded":
                        continue
                    _, chapter, verse = row.cited_locus.split(".")
                    rows.append(
                        {
                            "chapter": int(chapter),
                            "verse": int(verse),
                            "kind": row.kind,
                            "note": row.note,
                        }
                    )
        if rows:
            refusals[edition["id"]] = sorted(
                rows, key=lambda row: (row["chapter"], row["verse"] or 0, row["kind"])
            )
    return refusals


def blocked_for_book(root: Path, token: str, *, scope=None, edges=None) -> list[dict[str, Any]]:
    """Held fragments a book carries that may not render, with the reason.

    The label here comes from the harvest identity rather than from a work
    record, which is the whole reason the entry is blocked: there is no work
    record to derive an author from. That is safe only because nothing in this
    list is a text — an entry states that a fragment exists and is withheld,
    and states why.
    """
    data = load_edges(root) if edges is None else edges
    scope = scope or _catena_scope.Scope(root, works=_sources_cache(root).works)
    rows: list[dict[str, Any]] = []
    for entry in data.get("blocked") or ():
        extent = _extent(entry.get("extent"))
        if extent is None or extent.token != token:
            continue
        alias = entry.get("work_alias") or {}
        if not scope.lead_decision({"author": str(alias.get("author") or ""),
                                    "work_id": entry.get("work_id")})["eligible"]:
            continue
        rows.append(
            {
                "author": scope.shown_name(str(alias.get("author") or "")),
                "work": str(alias.get("work") or ""),
                "reason": str(entry.get("reason") or ""),
                "extent": {
                    "token": extent.token,
                    "first_chapter": extent.first_chapter,
                    "first_verse": extent.first_verse,
                    "last_chapter": extent.last_chapter,
                    "last_verse": extent.last_verse,
                },
            }
        )
    return rows


TEXT_DIRECTORY = "text"
WORK_EXTENTS_RELATIVE = Path("src/sources/commentary/work-extents.yaml")

# A fragment's text file is named by its passage id, so the name is checked
# rather than trusted: these ids reach a URL the browser builds, and a `..` or a
# slash arriving from a source record would leave the data root.
SAFE_ID = re.compile(r"[a-z0-9][a-z0-9._-]*\Z")

# What moves out of the chapter spine and into the fragment's own file: the
# prose itself, and the two paragraphs of apparatus that explain it. Both are
# reasoning about ONE fragment — why its extent was drawn where it was, and on
# what ground its date rests — and together they were 6.7 KB of the 18 KB of
# Genesis fragment metadata, read by nobody who had not opened the fragment.
CARRIED_WITH_TEXT = ("text", "basis", "date_basis")

# Licence notices and reviewed source linkage travel with the lazy body.
# Unlicensed payloads still gain no acknowledgement.
OPTIONAL_CARRIED_WITH_TEXT = ("acknowledgement", "snippets", "source_record", "text_structure")

# What a fragment says about its EDITION rather than about itself. Written once
# per chapter file under `sources` and referenced by key, because the alternative
# is writing "Patrologia Latina, tomus 23, Paris: J.-P. Migne, 1845, coll.
# 935-1010, reprinting Vallarsi and Maffei's Verona edition of 1767" two hundred
# and nineteen times into one book's spines. It is the same rule as the
# projection's: state a fact once and read it from there.
SHARED_WITH_EDITION = (
    "work_id",
    "author",
    "person",
    "standing_note",
    "work",
    "date",
    "date_text",
    "first_published",
    "language",
    "voice",
    "translation_kind",
    "edition",
    "edition_published",
    "quality_note",
    "translators",
    "container",
    "rights",
    "composition_date_status",
    "composition_date_basis",
)

# Optional only for the explicit unestablished class. Dated source groups keep
# their exact prior shape, while the browser's typed shared-field allowlist can
# still name the complete contract in one tuple above.
OPTIONAL_DATE_FIELDS = frozenset({"composition_date_status", "composition_date_basis"})
OPTIONAL_SHARED_FIELDS = OPTIONAL_DATE_FIELDS | {
    "date_text", "first_published", "quality_note", "standing_note", "translation_kind"}

# The path a book and a chapter take. Derived in `scripts/_canon.py`, which owns
# the canon and therefore owns everything derived from it; see its header for
# the four conventions and the reason behind each.
path_forms = _canon.path_forms


def _serialise(payload: Any) -> str:
    """The bytes one generated file holds.

    ONE definition, shared by the write and by `--check`. Two serialisers that
    agree today diverge the first time one gains a separator, an indent or a
    sort, and the check that used the other then reports drift no generator
    caused — or misses the drift a generator did.
    """
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n"


def _gzip_json(payload: Any) -> bytes:
    """Canonical compact JSON compressed deterministically for packed browser files."""
    return _gzip_packs.gzip_bytes(_gzip_packs.canonical_json_bytes(payload))


def _as_bytes(body: str | bytes) -> bytes:
    return bytes(body) if isinstance(body, (bytes, bytearray)) else body.encode("utf-8")


def _orphans(directory: Path, files: dict[Path, str | bytes]) -> list[Path]:
    """Tracked JSON or gzipped JSON under this directory that the pass did not produce.

    An emit owns its whole directory. A file left behind after the record that
    produced it stopped being derived is the failure that looks like success:
    the page never asks for it, so nothing ever notices it is wrong. The write
    deletes them; `--check` reports them, because a file the sources no longer
    produce is drift whether or not any surviving file moved.
    """
    if not directory.is_dir():
        return []
    kept = {path.resolve() for path in files}
    found = sorted({*directory.rglob("*.json"), *directory.rglob("*.json.gz")})
    return [path for path in found if path.resolve() not in kept]


def _emit(directory: Path, files: dict[Path, str | bytes]) -> None:
    """Write what was built, then remove what this pass did not write."""
    for path, body in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(body, (bytes, bytearray)):
            path.write_bytes(body)
        else:
            path.write_text(body, encoding="utf-8")
    for stale in _orphans(directory, files):
        stale.unlink()
    for empty in sorted(directory.rglob("*"), reverse=True):
        if empty.is_dir() and not any(empty.iterdir()):
            empty.rmdir()


def _drift(directory: Path, files: dict[Path, str | bytes]) -> tuple[list[Path], list[Path]]:
    """Compare the selected output with current sources: (checked, drifted).

    BYTES, NOT A SUMMARY, and nothing written — not even a directory, because a
    check that writes is not a check. The browser-product descriptor binds
    generated files by exact SHA-256. This explicit research audit also replays
    their derivation rather than relying on the descriptor's cached proof.
    """
    drifted = [
        path
        for path, body in files.items()
        if not path.is_file() or path.read_bytes() != _as_bytes(body)
    ]
    orphans = _orphans(directory, files)
    return (sorted({*files, *orphans}), sorted({*drifted, *orphans}))


# The chapter derivation, run by THE MODEL rather than beside it. See
# `chapters_touched`.
MEMBERSHIP_HARNESS = """
const fs = require('fs');
const path = process.argv[1];
const source = fs.readFileSync(path, 'utf8');
const module_ = { exports: {} };
new Function('module', 'exports', source)(module_, module_.exports);
const input = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const answer = {};
for (const chapter of input.chapters) {
  answer[chapter] = module_.exports.fragmentsOnChapter(input.items, chapter).map(
    function (item) { return item.id; }
  );
}
process.stdout.write(JSON.stringify(answer));
"""


MEMBERSHIP_BATCH_HARNESS = """
const fs = require('fs');
const path = process.argv[1];
const source = fs.readFileSync(path, 'utf8');
const module_ = { exports: {} };
new Function('module', 'exports', source)(module_, module_.exports);
const requests = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const answers = requests.map(function (input) {
  const answer = {};
  for (const chapter of input.chapters) {
    answer[chapter] = module_.exports.fragmentsOnChapter(input.items, chapter).map(
      function (item) { return item.id; }
    );
  }
  return answer;
});
process.stdout.write(JSON.stringify(answers));
"""


def _chapters_touched_batch(
    root: Path, requests: list[tuple[list[dict[str, Any]], list[int]]]
) -> list[dict[int, list[str]]]:
    """Run `catena-model.js` once across all non-empty chapter membership requests."""
    if not requests:
        return []
    model = root / MODEL_RELATIVE
    if not model.is_file():
        raise CatenaError(f"{MODEL_RELATIVE.as_posix()}: not found")
    results: list[dict[int, list[str]] | None] = [None] * len(requests)
    non_empty_indices: list[int] = []
    payload_rows: list[dict[str, Any]] = []
    for index, (items, chapters) in enumerate(requests):
        if not items:
            results[index] = {chapter: [] for chapter in chapters}
        else:
            non_empty_indices.append(index)
            payload_rows.append({"items": items, "chapters": list(chapters)})
    if payload_rows:
        with tempfile.NamedTemporaryFile(
            "w", suffix=".json", encoding="utf-8", delete=False
        ) as handle:
            json.dump(payload_rows, handle, ensure_ascii=False)
            payload = Path(handle.name)
        try:
            finished = subprocess.run(
                ["node", "-e", MEMBERSHIP_BATCH_HARNESS, str(model), str(payload)],
                capture_output=True,
                text=True,
                check=False,
            )
        except FileNotFoundError as error:
            raise CatenaError(
                "node is required to emit the catena structure: the chapter view is "
                "derived by src/web/browser/catena/catena-model.js and is not "
                "reimplemented here"
            ) from error
        finally:
            payload.unlink(missing_ok=True)
        if finished.returncode != 0:
            raise CatenaError(f"the chapter derivation failed: {finished.stderr.strip()}")
        for index, raw in zip(non_empty_indices, json.loads(finished.stdout)):
            results[index] = {int(key): list(value) for key, value in raw.items()}
    return [result for result in results if result is not None]


def chapters_touched(
    root: Path, items: list[dict[str, Any]], chapters: Iterable[int]
) -> dict[int, list[str]]:
    """Which of these fragments stand under each chapter — asked of the model.

    `guidance/catena.md` Rule 5 stores a fragment at its natural extent and
    derives the chapter view; Rule 6 puts a fragment that crosses a boundary
    under every chapter it touches, once, at its full extent. The derivation of
    both lives in `src/web/browser/catena/catena-model.js` and it lives there
    ONCE — so this does not reimplement it in Python, it runs that file.

    Writing `first <= n <= last` here as well would be the second copy this
    repository keeps being bitten by, and it would be the dangerous kind: the
    emitted chapter files would be derived by one rule and the page's own
    footer would promise another. `catena check` replays the same file against
    the solved cases in the source, so the rule is stated once and proved once.

    Node is required rather than optional. Where the check may say which
    verification it did not perform, an emit may not: a chapter table derived by
    a fallback nobody proved would be a claim about who comments where.
    """
    model = root / MODEL_RELATIVE
    if not model.is_file():
        raise CatenaError(f"{MODEL_RELATIVE.as_posix()}: not found")
    chapters = list(chapters)
    if not items:
        return {chapter: [] for chapter in chapters}
    with tempfile.NamedTemporaryFile(
        "w", suffix=".json", encoding="utf-8", delete=False
    ) as handle:
        json.dump({"items": items, "chapters": chapters}, handle, ensure_ascii=False)
        payload = Path(handle.name)
    try:
        result = subprocess.run(
            ["node", "-e", MEMBERSHIP_HARNESS, str(model), str(payload)],
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError as error:
        raise CatenaError(
            "node is required to emit the catena structure: the chapter view is "
            "derived by src/web/browser/catena/catena-model.js and is not "
            "reimplemented here"
        ) from error
    finally:
        payload.unlink(missing_ok=True)
    if result.returncode != 0:
        raise CatenaError(f"the chapter derivation failed: {result.stderr.strip()}")
    return {int(key): list(value) for key, value in json.loads(result.stdout).items()}


def _fold_shared(rows: list[dict[str, Any]]) -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]:
    """Split a chapter's fragments into what they share and what is their own.

    Two fragments of one edition agree about the author, the work, the date, the
    language, the printing, the translators and the rights, and the spine used to
    write all seven out for each of them. On Genesis 1 that was 107 copies of ten
    fields; across Genesis it was 2.1 MB of spine for 1,351 fragments.

    So the agreements are written once under `sources` and referenced by an
    ordinal key. The grouping is by the exact values, not by the edition id, so a
    fragment that departs from its edition in any of them — a text dated other
    than its work, which is what `text_date` is for — gets a key of its own
    instead of being quietly folded into a claim it does not make.
    """
    groups: dict[tuple, str] = {}
    shared: dict[str, dict[str, Any]] = {}
    slim: list[dict[str, Any]] = []
    for row in rows:
        signature = tuple(
            json.dumps(row.get(name), sort_keys=True) for name in SHARED_WITH_EDITION
        )
        key = groups.get(signature)
        if key is None:
            key = str(len(groups))
            groups[signature] = key
            shared[key] = {
                name: row.get(name) for name in SHARED_WITH_EDITION
                if name not in OPTIONAL_SHARED_FIELDS or name in row
            }
        rest = {name: value for name, value in row.items() if name not in SHARED_WITH_EDITION}
        rest["source"] = key
        slim.append(rest)
    return shared, slim


def _home_extent(fragment: dict[str, Any]) -> Extent:
    """The first recorded extent, whatever book a reader comes from."""
    extents = fragment_extents(fragment)
    if not extents:
        raise CatenaError(f"{fragment.get('passage_id')}: invalid fragment extents")
    return extents[0]


def work_subjects(root: Path, sources: Sources, edges: dict[str, Any]) -> dict[str, frozenset[str]]:
    """The books each held work is about, once per work (`_catena_products.subject_books`)."""
    homes: dict[str, Counter] = {}
    for fragment in edges.get("fragments") or ():
        homes.setdefault(str(fragment["work_id"]), Counter())[_home_extent(fragment).token] += 1
    recorded: dict[str, set[str]] = {}
    path = root / WORK_EXTENTS_RELATIVE
    for row in (_load_yaml(path).get("extents") or ()) if path.is_file() else ():
        if row.get("within") == "continuous":
            recorded.setdefault(str(row.get("work_id")), set()).add(str(row.get("token")))
    forms = book_forms(root)
    order = [book["token"] for book in canon(root)]
    subjects = {}
    for work_id, counted in homes.items():
        work = sources.works.get(work_id) or {}
        titles = [str(one) for one in (work.get("title"), *(work.get("alternate_titles") or ())) if one]
        subjects[work_id] = _catena_products.subject_books(
            titles, counted, recorded.get(work_id, ()), order, lambda title: _books_named(title, forms))
    return subjects


class _Finished(MutableMapping):
    """The files of a build that are done, kept on disk until all of them are.

    They are 180 MB compressed, and nothing is written in its place before the
    whole build has succeeded.
    """

    def __init__(self, out: Path) -> None:
        # Beside the output, not in the default directory, which is often held in
        # memory itself. The file has no name, so a check still leaves nothing.
        beside = next(place for place in (out, *out.parents) if place.is_dir())
        try:
            self._kept = tempfile.TemporaryFile(dir=beside)
        except OSError:  # a check of a tree that cannot be written to
            self._kept = tempfile.TemporaryFile()
        self._places: dict[Path, tuple[int, int, bool]] = {}

    def __setitem__(self, path: Path, body: str | bytes) -> None:
        content = _as_bytes(body)
        self._places[path] = self._kept.seek(0, os.SEEK_END), len(content), isinstance(body, str)
        self._kept.write(content)

    def __getitem__(self, path: Path) -> str | bytes:
        start, size, is_text = self._places[path]
        self._kept.seek(start)
        content = self._kept.read(size)
        return content.decode("utf-8") if is_text else content

    def __contains__(self, path: object) -> bool:
        return path in self._places

    def __delitem__(self, path: Path) -> None:
        del self._places[path]

    def __iter__(self):
        return iter(self._places)

    def __len__(self) -> int:
        return len(self._places)


class TextParts:
    """Which part of which chapter holds each passage's words.

    Asked by this module, which writes the parts, and by `source-reader`, which
    leaves a stub naming one. Both ask it of the same records, so neither has to
    read what the other wrote. It can be asked about some chapters at a time, and
    then reads the passages of those alone.
    """

    def __init__(self, works: dict[str, dict[str, Any]], passages: dict[str, dict[str, Any]],
                 edges: dict[str, Any], notes: _catena_notes.ReaderNotes) -> None:
        self.works, self.passages, self.notes = works, passages, notes
        self.fragments = {str(one["passage_id"]): one for one in edges.get("fragments") or ()}
        self.links = {
            one: [str(link["passage_id"]) for link in fragment.get("english_versions") or ()]
            for one, fragment in self.fragments.items()
        }
        self.order = {one: at for at, one in enumerate(self.fragments)}
        self.known: dict[str, tuple[str, int]] = {}
        self.home: dict[str, tuple[str, int]] = {}
        self.group = _catena_products.components(self.links.items())
        self.members: dict[str, list[str]] = {}
        self.groups_at: dict[tuple[str, int], set[str]] = {}
        for one, fragment in self.fragments.items():
            extent = _home_extent(fragment)
            self.home[one] = extent.token, extent.first_chapter
            self.members.setdefault(self.group[one], []).append(one)
            self.groups_at.setdefault(self.home[one], set()).add(self.group[one])

    def homes_of(self, identifiers: Iterable[str]) -> set[tuple[str, int]]:
        """Every chapter that may hold one of these: a group stands where its first member does."""
        return {self.home[one] for group in {self.group[name] for name in identifiers}
                for one in self.members[group]}

    def know(self, identifier: str, locus: str, text: str) -> tuple[str, int]:
        """What the plan needs of one passage, from a caller that has it open already."""
        return self.known.setdefault(identifier, (locus, _catena_products.part_weight(text)))

    def _known(self, identifier: str) -> tuple[str, int]:
        if identifier not in self.known:
            passage = self.passages[identifier]
            self.know(
                identifier, str(passage.get("locus") or ""), self.notes.words(identifier, str(passage["text"])))
        return self.known[identifier]

    def places(self, homes: Iterable[tuple[str, int]] | None = None) -> dict[str, tuple[str, int, int]]:
        homes = set(self.groups_at if homes is None else homes)
        groups = set().union(*(self.groups_at.get(home, ()) for home in homes))
        rows = []
        for identifier in sorted((one for group in groups for one in self.members[group]), key=self.order.__getitem__):
            fragment = self.fragments[identifier]
            work = self.works.get(str(fragment["work_id"])) or {}
            rows.append({
                "id": identifier,
                "home": self.home[identifier],
                "links": self.links[identifier],
                "date": _date_fields(
                    fragment, work, self.notes.composition(str(fragment["work_id"])))["date"],
                "author": str(work.get("responsible") or ""),
                "work": str(work.get("title") or ""),
                "locator": self._known(identifier)[0],
                "extent": _home_extent(fragment)._asdict(),
            })
        rows.sort(key=_catena_products.reading_key)
        return _catena_products.part_plan(rows, lambda one: self._known(one)[1], homes)


def text_part_paths(root: Path, passages: Iterable[tuple[str, str, str]]) -> dict[str, str]:
    """`{passage id: path of its text part}` for every passage the Catena publishes.

    `passages` gives each one's id, locus and text, from a caller that has
    decided they may be published. They are taken one at a time and no text is
    kept: the library is larger than the plan needs to be.
    """
    edges, notes = load_edges(root), _noted(_catena_notes.load, root)
    works: dict[str, dict[str, Any]] = {}
    parts = TextParts(works, {}, edges, notes)
    for identifier, locus, text in passages:
        if identifier in parts.fragments:
            parts.know(identifier, locus, notes.words(identifier, text))
    for identifier, fragment in parts.fragments.items():
        if identifier not in parts.known:
            raise CatenaError(f"{identifier}: published in the Catena and not readable in the library")
        work_id = str(fragment["work_id"])
        if work_id not in works:
            path = (root / "src/sources/works").joinpath(*work_id.split(".")[1:]) / "work.toml"
            work = _parse_toml_file(str(path))
            if work is None or work.get("id") != work_id:
                # Ids usually match paths, but a path is not a source identity.
                work = _records(root, "works/*/*/work.toml").get(work_id)
            if work is None:
                raise CatenaError(f"{work_id}: no work record")
            works[work_id] = work
    folders, width = path_forms(root), _canon.chapter_width(root)
    return {
        identifier: _catena_products.part_path(_catena_products.part_name(place, folders, width))
        for identifier, place in parts.places().items()
    }


@_command_yaml
def _structure_files(
    root: Path = ROOT, out: Path | None = None, only: set[str] | None = None,
) -> tuple[Path, MutableMapping[Path, str | bytes], list[Path]]:
    """Build what the browser fetches: chapter shards, text parts and the author index.

    YOU PAY FOR WHAT YOU READ, and a reader reads one chapter and then one
    passage of it:

      `chapters/<NN-book>/<CCC>.json.gz`   ONE CHAPTER'S SPINE. Fragment metadata
                                           with each English row's opening words,
                                           shared edition sources, leads,
                                           refusals, blocked holdings.
      `parts/<NN-book>/<CCC>-<n>.json.gz`  THE WORDS AND THEIR APPARATUS, for the
                                           passages whose first recorded extent
                                           begins in this chapter, the versions of
                                           one passage together. A row's `part`
                                           names its file.
      `authors.json.gz`                    EVERY AUTHOR, their works, and where in
                                           Scripture each is held.
      `scripture/<NN-book>.json`           PER-BOOK CANONICAL SCRIPTURE CITATIONS.

    `index.json` stays plain JSON and declares `chapter_packs`, `text_parts` and
    `authors` beside `canon`, `held`, `voices`, `absences`, and `chapter_digits`.
    How a chapter and a passage are cut up is `_catena_products`' business.

    `only` builds some books for development, into a directory the caller names.
    Every file it writes for them is complete but the parts, which hold just the
    passages those books show.

    Nothing is written into `out` here, so `--check` can hold the tracked bytes
    against what the sources produce now — and so the write cannot serialise by
    one rule and the check by another. Finished files wait in `_Finished`. The
    words they are made from are the corpus itself, so they are held for one book
    at a time.
    """
    out = out or working_data_root(root)
    written: list[Path] = []
    files = _Finished(out)
    directory = out / "structure" / "catena"
    books = canon(root)
    folders = path_forms(root)
    width = _canon.chapter_width(root)
    unknown = sorted((only or set()) - set(folders))
    if unknown:
        raise CatenaError(f"no such book: {', '.join(unknown)}")
    index: list[dict[str, Any]] = []
    # The exact voice keys the corpus holds, composed the way the page composes
    # them (`catena-model.js`'s `voiceKey`), so the browser compares a whole key
    # against a whole key. A LANGUAGE is not a voice: Greek stands here only as
    # an original, so `grc` belongs to `original` and there is no
    # `translation:grc` to offer. Counting the pairs is the only way to know
    # that; inferring support from the language alone invents a holding.
    voices: set[str] = set()
    sources = _sources_cache(root)
    edges = load_edges(root)
    discovery = _commentary_index(root)
    offered = offered_editions(root)
    shown = None if only is None else {
        str(fragment["passage_id"]) for fragment in edges.get("fragments") or ()
        if any(extent.token in only for extent in fragment_extents(fragment))
    }
    snippets, snippet_errors = _catena_snippets.reviewed(root, sources, edges, passage_ids=shown)
    # Every passage is read once, for its row. Whether the two ends of a link are
    # in the languages the link needs is therefore noted here and settled below.
    supposed: list[tuple[str, bool]] = []
    link_errors = _publication_link_errors(
        root, sources, edges.get("fragments") or [], passage_ids=shown,
        is_english=lambda one, expected: supposed.append((one, expected)) or expected)
    if snippet_errors or link_errors:
        raise CatenaError("\n".join(snippet_errors + link_errors))
    scope = _catena_scope.Scope(root, works=sources.works)
    scripture_editions = _scripture_editions(root)
    subjects = work_subjects(root, sources, edges)
    notes = reader_notes(root, scope, sources, edges)
    active_books: list[tuple[dict[str, Any], str, str, list[int], bytes, dict[str, Any], list[dict[str, Any]]]] = []
    batch_requests: list[tuple[list[dict[str, Any]], list[int]]] = []
    planned = TextParts(sources.works, sources.passages, edges, notes)
    canon_order = {book["token"]: number for number, book in enumerate(books)}
    # What one opened passage needs and the chapter does not: its words, the
    # apparatus that explains it, and the ground of each English correspondence.
    # A passage waits here from its first book until its home chapter is written.
    waiting: dict[str, dict[str, Any]] = {}
    part_of: dict[str, str] = {}
    in_english: dict[str, bool | None] = {}

    def body_of(row: dict[str, Any]) -> dict[str, Any]:
        body = {
            "id": row["id"],
            **{name: row.get(name, "") for name in CARRIED_WITH_TEXT},
            **{name: row[name] for name in OPTIONAL_CARRIED_WITH_TEXT if name in row},
        }
        # A link can be shown under one of the passage's books and not another;
        # the words are stored once, with the ground of every link shown.
        fragment = planned.fragments[row["id"]]
        tokens = sorted({extent.token for extent in fragment_extents(fragment)}, key=canon_order.__getitem__)
        grounds: list[dict[str, Any]] = []
        for link in (one for token in tokens for one in _english_versions_for_book(fragment, token)):
            ground = {"passage_id": link["passage_id"], "basis": link["basis"]}
            if ground not in grounds:
                grounds.append(ground)
        return {**body, **({"english_versions": grounds} if grounds else {})}

    def write_parts(homes: Iterable[tuple[str, int]]) -> None:
        places = {one: place for one, place in planned.places(homes).items() if shown is None or one in shown}
        # An English version may stand in no chapter of the book its original
        # opens in, and its words are still stored beside that original.
        strays: dict[str, set[str]] = {}
        for one in set(places) - set(waiting):
            strays.setdefault(planned.home[one][0], set()).add(one)
        for token, some in strays.items():
            for row in fragments_for_book(
                root, token, scope=scope, sources=sources, edges=edges, passage_ids=some,
                snippets=snippets, validated_links=True, notes=notes,
            ):
                waiting[row["id"]] = body_of(row)
        parts: dict[str, list[tuple[str, dict[str, Any]]]] = {}
        for one, place in places.items():
            part_of[one] = _catena_products.part_name(place, folders, width)
            parts.setdefault(part_of[one], []).append((one, waiting.pop(one)))
        for name, entries in parts.items():
            path = out / _catena_products.part_path(name)
            files[path] = _catena_products.part_bytes(name, entries)
            written.append(path)

    for book in books:
        token = book["token"]
        if only is not None and token not in only:
            continue
        folder = folders[token]
        chapters = list(range(1, int(book["last_chapter"]) + 1))
        scripture_path = directory / "scripture" / f"{folder}.json"
        files[scripture_path] = _serialise(scripture_for_book(root, book, scripture_editions))
        written.append(scripture_path)
        rows = fragments_for_book(
            root, token, scope=scope, sources=sources, edges=edges, passage_ids=shown,
            snippets=snippets, validated_links=True, notes=notes,
        )
        leads = leads_for_book(root, token, book["name"], scope=scope, discovery=discovery)
        held_back = blocked_for_book(root, token, scope=scope, edges=edges)
        if not rows and not leads and not held_back:
            continue

        for row in rows:
            if row.get("voice") == ORIGINAL:
                voices.add(ORIGINAL)
            elif row.get("voice") == TRANSLATION:
                voices.add(f"{TRANSLATION}:{row.get('language') or ''}")

        metadata: dict[str, dict[str, Any]] = {}
        openings: dict[str, str] = {}
        for row in rows:
            identifier = row["id"]
            if not SAFE_ID.fullmatch(identifier):
                raise CatenaError(f"passage id is not safe as a filename: {identifier!r}")
            if identifier not in part_of and identifier not in waiting:
                waiting[identifier] = body_of(row)
            planned.know(identifier, row["locator"], row["text"])
            tongue = fold_language(row["language"] or None)
            in_english[identifier] = None if tongue is None else tongue == "en"
            fragment = {
                name: value for name, value in row.items()
                if name not in CARRIED_WITH_TEXT and name not in OPTIONAL_CARRIED_WITH_TEXT
            }
            if "english_versions" in fragment:
                fragment["english_versions"] = [
                    {name: value for name, value in link.items() if name != "basis"}
                    for link in fragment["english_versions"]
                ]
            # What the reader is about to fetch, said before they fetch it, and
            # in words rather than bytes: a reader chooses by length of reading.
            fragment["text_words"] = len(row["text"].split())
            metadata[identifier] = fragment
            if _catena_products.carries_opening(fragment):
                openings[identifier] = _catena_products.opening_words(row["text"])

        batch_requests.append(([{"id": row["id"], **_extent_fields(fragment_extents(row))} for row in rows], chapters))
        batch_requests.append((
            [{"id": str(number), "extent": entry["extent"]} for number, entry in enumerate(held_back)],
            chapters,
        ))
        del rows
        write_parts({(token, chapter) for chapter in chapters})
        # The rows are needed once more, when every part has its number.
        active_books.append((
            book, token, folder, chapters, zlib.compress(pickle.dumps((metadata, openings), 5), 1), leads, held_back))
        del metadata, openings

    if waiting and only is not None:
        write_parts(planned.homes_of(waiting))
    if any(in_english.get(one, not expected) is not expected for one, expected in supposed):
        link_errors = _publication_link_errors(root, sources, edges.get("fragments") or [], passage_ids=shown)
        if link_errors:
            raise CatenaError("\n".join(link_errors))
    missing = sorted((set(planned.fragments) if shown is None else shown) - set(part_of))
    if missing:
        raise CatenaError(f"{len(missing)} passage(s) held but not published, first {missing[0]}")

    batch_answers = _chapters_touched_batch(root, batch_requests)
    authors = _catena_products.AuthorIndex()
    for book_idx, (book, token, folder, chapters, kept, leads, held_back) in enumerate(active_books):
        metadata, openings = pickle.loads(zlib.decompress(kept))
        rows = list(metadata.values())
        standing = batch_answers[book_idx * 2]
        blocked_standing = batch_answers[book_idx * 2 + 1]
        refusals = refusals_for_book(root, token, offered=offered)
        last_chapter = int(book["last_chapter"])
        last_verse = _verse_ceiling(root, token, last_chapter)
        authors.add(token, rows, {
            chapter: list(standing.get(chapter, ())) for chapter in chapters if standing.get(chapter)})

        present: list[int] = []
        commentary_chapters = []
        for chapter in chapters:
            here = [
                {
                    **metadata[one],
                    "part": part_of[one],
                    "relation": _catena_products.relation(
                        [extent._asdict() for extent in fragment_extents(metadata[one])],
                        token, chapter, subjects[metadata[one]["work_id"]], last_chapter, last_verse),
                }
                for one in standing.get(chapter, ())
            ]
            leads_here = leads.get(str(chapter)) or []
            blocked_here = [held_back[int(one)] for one in blocked_standing.get(chapter, ())]
            refused_here = {
                edition: [one for one in entries if int(one["chapter"]) == chapter]
                for edition, entries in refusals.items()
            }
            refused_here = {key: value for key, value in refused_here.items() if value}
            if not (here or leads_here or blocked_here or refused_here):
                continue
            present.append(chapter)
            passages = _catena_products.passages_among(here)
            if here:
                commentary_chapters.append({
                    "chapter": chapter, "fragments": len(here), "passages": passages,
                    "english": sum(fold_language(row["language"]) == "en" for row in here),
                })
            shared, slim = _fold_shared(here)
            withdrawn = notes.replaced({row["id"] for row in here}) if notes.withdrawn else []
            shard_path = directory / _catena_products.CHAPTERS_DIRECTORY / folder / f"{chapter:0{width}d}.json.gz"
            files[shard_path] = _catena_products.chapter_bytes({
                "token": token,
                "name": book["name"],
                "chapter": chapter,
                "chapters": book["last_chapter"],
                "numbering": _projection.CANONICAL,
                # Where a fragment's words are logically addressed, kept for
                # E1 namespace containment and direct-mode parity.
                "text_prefix": f"structure/catena/{TEXT_DIRECTORY}/",
                # Rows are versions; a passage in three languages is three of
                # them. This is how many passages the chapter really has.
                "passages": passages,
                "sources": shared,
                "fragments": slim,
                "leads": leads_here,
                "refusals": refused_here,
                "blocked": blocked_here,
                # A saved link to a translation that was withdrawn opens the one
                # in its place. Most chapters have none, and do not say so.
                **({"withdrawn": withdrawn} if withdrawn else {}),
                # Which languages this chapter is actually held in. The
                # selector on the page reads this, and it is counted rather
                # than assumed so that a chapter held in Latin alone says so
                # instead of offering an English that is not there.
                "languages": sorted(
                    {str(one["language"]) for one in here if one.get("language")}
                ),
            }, {one["id"]: openings[one["id"]] for one in here if one["id"] in openings})
            written.append(shard_path)

        index.append(
            {
                "token": token,
                "name": book["name"],
                "chapters": book["last_chapter"],
                "fragments": len(rows),
                "passages": _catena_products.passages_among(rows),
                # The path form is derived once, in `path_forms`, and written
                # down here so no consumer derives it a second time.
                "path": f"structure/catena/{folder}/",
                # Which chapters have a file. A chapter absent from this list is
                # a chapter with nothing held, nothing led to and nothing
                # refused, and the page says so without a fetch.
                "present": present,
                "commentary_chapters": commentary_chapters,
                "languages": sorted(
                    {str(row["language"]) for row in rows if row.get("language")}
                ),
            }
        )

    authors_path = directory / _catena_products.AUTHORS_NAME
    files[authors_path] = _gzip_json(authors.record(sources.works, scope.registry.for_name))
    written.append(authors_path)

    path = directory / "index.json"
    files[path] = _serialise(
        {
            "numbering": _projection.CANONICAL,
            # Every book of the canon, each carrying the path component derived
            # for it. A consumer that needs a book's folder — this page's
            # paragraph layer does, for books the catena itself holds nothing on
            # — reads it here rather than composing one.
            "canon": [dict(book, path=folders[book["token"]]) for book in books],
            "held": index,
            # Every voice key the corpus actually holds, whole. The page judges
            # an address against this and refuses a well-formed key that is not
            # in it, rather than deciding support from `held[].languages` — a
            # language inventory, which cannot tell an original apart from a
            # translation and so accepted a Greek translation nobody holds.
            "voices": sorted(voices),
            "texts": f"structure/catena/{TEXT_DIRECTORY}/",
            "scripture": "structure/catena/scripture/",
            "chapter_packs": {
                "schema": _catena_products.CHAPTER_PACKS_SCHEMA,
                "prefix": _catena_products.CHAPTERS_PREFIX,
                "suffix": _catena_products.SUFFIX,
            },
            "text_parts": {
                "schema": _catena_products.TEXT_PARTS_SCHEMA,
                "prefix": _catena_products.PARTS_PREFIX,
                "suffix": _catena_products.SUFFIX,
            },
            "authors": f"structure/catena/{_catena_products.AUTHORS_NAME}",
            # Which held works do not reach a language, and why. Written ONCE
            # for the whole catena and keyed by the work id every chapter
            # spine's `sources` entry carries, rather than repeated into each
            # chapter a work appears in: Bede stands on 21 chapters of Genesis
            # and the sentence explaining that his commentary waited until 2008
            # for an English is the same sentence 21 times.
            #
            # The page reads it when a reader asks for a translation and is
            # shown less than the chapter holds. Absence with its reason, in the
            # only place a reader can act on it.
            "absences": absent_by_work(root, sources=sources, edges=edges),
            # How a chapter number becomes a filename. Derived from the longest
            # book of the canon and written down here so the page pads the way
            # the emit padded, rather than knowing the width by heart.
            "chapter_digits": width,
        }
    )
    written.append(path)
    return directory, files, written


def structure(
    root: Path = ROOT, out: Path | None = None, only: set[str] | None = None, *, search: bool = True
) -> list[Path]:
    """Write what the browser fetches; `_structure_files` says what, and why.

    The word index is made last, from the files just written. `_emit` has by then
    removed the one before it, so a build without `search`, or one that stops,
    leaves no index and never an old one; the release check asks for it.
    """
    if only is not None and out is None:
        raise CatenaError("a build of some books replaces the whole directory; name one with --out")
    out = assert_working_output(root, out or working_data_root(root))
    directory, files, written = _structure_files(root, out, only)
    _emit(directory, files)
    if search and only is None:
        index = _catena_search.build(out)
        _catena_search.write(out, index)
        written += [out / name for name in index]
    return written


def structure_drift(
    root: Path = ROOT, out: Path | None = None
) -> tuple[list[Path], list[Path]]:
    """Is the tracked `structure/catena` what these sources produce? Writes nothing."""
    out = out or committed_data_root(root)
    directory, files, _written = _structure_files(root, out)
    checked, drifted = _drift(directory, files)
    # The word index is made from the other files here, so it is current only if
    # they are and it is what they give. It is compared byte for byte: its digest
    # would not notice that the generator itself had changed.
    home = out / _catena_search.DIRECTORY
    held = {path for path in checked if home in path.parents}
    checked, drifted = ([path for path in paths if path not in held] for paths in (checked, drifted))
    if drifted:
        return [*checked, home / "index.json"], [*drifted, home / "index.json"]
    index = {out / name: body for name, body in _catena_search.build(out).items()}
    checked_index, drifted_index = _drift(home, index)
    return [*checked, *checked_index], drifted_index


# ---------------------------------------------------------------------------
# Where a paragraph opens — an EDITION's property, emitted here for now
# ---------------------------------------------------------------------------
#
# This layer is not the catena's. Where a bible edition opens a paragraph is a
# property of that edition, and `index-bible build` is where it belongs beside
# the verse fragments it divides. It is emitted here because the catena is its
# first consumer and `index-bible` is live in another lane — exactly the shape
# `canon()` had before it was lifted into `scripts/_canon.py`, and it should be
# moved the same way as soon as that file is free. `guidance/web-data.md` says so
# too, so the next pass has a note rather than a search.
#
# The derivation itself is NOT reimplemented: `scripts/_paragraphs.py` owns it,
# including the distinction this layer exists to carry. A mark the edition's own
# printing carries is the edition's; a projected break is this project's
# inference from concurring witnesses. They are different claims and the page
# says which is which.

PARAGRAPHS_DIRECTORY = "paragraphs"
PARAGRAPHS_PACK_MODE = "edition-gzip"
PARAGRAPHS_PACK_PREFIX = f"structure/{PARAGRAPHS_DIRECTORY}/"
PARAGRAPHS_PACK_SUFFIX = ".json.gz"


def _index_bible(root: Path = ROOT) -> Any:
    """The source-owned Bible edition registry and resolver (`_bible_reader`)."""
    import _bible_reader
    return _bible_reader


def _paragraph_files(
    root: Path = ROOT, out: Path | None = None
) -> tuple[Path, dict[Path, str | bytes], list[Path]]:
    """One gzipped pack per edition holding every chapter that opens a paragraph.

    `<edition>.json.gz` maps `"<NN-book>/<CCC>"` to that chapter's paragraph
    payload (`edition`, `token`, `chapter`, `breaks`), carrying the verses at
    which a paragraph opens and whether the EDITION prints the mark or this
    project projected it. `index.json` stays plain JSON and declares
    `pack_mode: "edition-gzip"` beside each edition's chapter inventory.

    Built in memory and written by `paragraph_structure`, for the reason
    `_structure_files` gives: one serialisation, shared by the write and the
    check.
    """
    out = out or working_data_root(root)
    module = _index_bible(root)
    books = canon(root)
    folders = {
        book["token"]: f"{number:0{_canon.BOOK_NUMBER_WIDTH}d}-{_canon._name_form(book['token'])}"
        for number, book in enumerate(books, start=1)
    }
    width = len(str(max(int(book["last_chapter"]) for book in books)))
    directory = out / "structure" / PARAGRAPHS_DIRECTORY
    written: list[Path] = []
    files: dict[Path, str | bytes] = {}
    editions: dict[str, Any] = {}
    for identifier, record in module.EDITIONS.items():
        if not record.get("publishable"):
            continue
        if not SAFE_ID.fullmatch(identifier):
            raise CatenaError(f"edition id is not safe as a filename: {identifier!r}")
        artifacts = root / "src/sources/works" / str(record["artifacts"])
        if not artifacts.is_dir():
            continue
        found = _paragraphs.breaks(artifacts, module.Bible(artifacts))
        by_chapter: dict[tuple[str, int], dict[str, str]] = {}
        for (token, chapter, verse), kind in found.items():
            by_chapter.setdefault((token, chapter), {})[str(verse)] = kind
        chapters_by_book: dict[str, list[int]] = {}
        pack: dict[str, dict[str, Any]] = {}
        for (token, chapter), marks in sorted(by_chapter.items()):
            folder = folders.get(token)
            if folder is None:
                continue
            chapters_by_book.setdefault(token, []).append(chapter)
            key = f"{folder}/{int(chapter):0{width}d}"
            pack[key] = {
                "edition": identifier,
                "token": token,
                "chapter": chapter,
                "breaks": dict(sorted(marks.items(), key=lambda one: int(one[0]))),
            }
        pack_path = directory / f"{identifier}{PARAGRAPHS_PACK_SUFFIX}"
        files[pack_path] = _gzip_json(pack)
        written.append(pack_path)
        editions[identifier] = dict(
            _paragraphs.counts(found),
            path=f"structure/{PARAGRAPHS_DIRECTORY}/{identifier}/",
            chapters={token: sorted(nums) for token, nums in sorted(chapters_by_book.items())},
        )
    concurring, positions = _paragraphs.disagreement()
    path = directory / "index.json"
    files[path] = _serialise(
        {
            "editions": editions,
            "witnesses": _paragraphs.witnesses(),
            # Counted from the table rather than restated beside it. The page
            # prints the figure, and a figure typed into a renderer is a second
            # source of truth that will eventually disagree with its table.
            "concurring": concurring,
            "positions": positions,
            "chapter_digits": width,
            "pack_mode": PARAGRAPHS_PACK_MODE,
            "pack_prefix": PARAGRAPHS_PACK_PREFIX,
            "pack_suffix": PARAGRAPHS_PACK_SUFFIX,
        }
    )
    written.append(path)
    return directory, files, written


def paragraph_structure(root: Path = ROOT, out: Path | None = None) -> list[Path]:
    """Write where each edition opens a paragraph; `_paragraph_files` builds it."""
    out = assert_working_output(root, out or working_data_root(root))
    directory, files, written = _paragraph_files(root, out)
    _emit(directory, files)
    return written


def paragraph_drift(
    root: Path = ROOT, out: Path | None = None
) -> tuple[list[Path], list[Path]]:
    """Is the tracked `structure/paragraphs` what these editions produce? Writes nothing."""
    directory, files, _written = _paragraph_files(root, out or committed_data_root(root))
    return _drift(directory, files)


# ---------------------------------------------------------------------------
# The chapter derivation, replayed where node exists
# ---------------------------------------------------------------------------

HARNESS = """
const fs = require('fs');
const path = process.argv[1];
const source = fs.readFileSync(path, 'utf8');
const module_ = { exports: {} };
new Function('module', 'exports', source)(module_, module_.exports);
const cases = JSON.parse(fs.readFileSync(0, 'utf8'));
const answers = cases.cases.map(function (one) {
  return module_.exports.fragmentsOnChapter(cases.fragments, one.chapter, one.token).map(
    function (fragment) { return fragment.id; }
  );
});
process.stdout.write(JSON.stringify(answers));
"""


def replay_solved_chapters(root: Path = ROOT) -> tuple[list[str], str]:
    """Run the browser's own chapter derivation over the declared cases.

    The derivation exists once, in the page's model, because the page is what
    performs it. Re-deriving it here in Python would be the second copy this
    repository keeps being bitten by, so this runs the same file instead —
    `calendar-rubrics check` does exactly this for the liturgy assembly model.
    Where node is absent the check says which verification it did not perform
    rather than passing quietly.
    """
    model = root / MODEL_RELATIVE
    if not model.is_file():
        return ([f"{MODEL_RELATIVE.as_posix()}: not found"], "")
    data = load_edges(root)
    cases = list(data.get("solved_chapters") or ())
    fragments = [
        {"id": str(fragment["passage_id"]), **_extent_fields(extents)}
        for fragment in data.get("fragments") or ()
        if (extents := fragment_extents(fragment))
    ]
    # On stdin, not in argv. The payload carries every fragment's extent, and
    # at 1,351 fragments an argv of it exceeds the kernel's limit and the check
    # dies with `Argument list too long` — a check that stops working once the
    # corpus it checks grows is worse than none.
    payload = json.dumps({"fragments": fragments, "cases": cases})
    try:
        result = subprocess.run(
            ["node", "-e", HARNESS, str(model)],
            input=payload,
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError:
        return ([], "node is not installed; the chapter derivation was not replayed")
    if result.returncode != 0:
        return ([f"the chapter derivation failed: {result.stderr.strip()}"], "")
    answers = json.loads(result.stdout)
    errors = []
    for case, answer in zip(cases, answers):
        expected = [str(one) for one in case.get("passage_ids") or ()]
        if sorted(answer) != sorted(expected):
            errors.append(
                f"{case.get('token')} {case.get('chapter')}: the derivation returned "
                f"{sorted(answer)}, the solved case says {sorted(expected)}"
            )
    return (errors, "")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _check(root: Path) -> int:
    errors = validate(root)
    replay_errors, skipped = replay_solved_chapters(root)
    errors.extend(replay_errors)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        print(f"catena invalid: {len(errors)} error(s)", file=sys.stderr)
        return 1
    data = load_edges(root)
    held = len(data.get("fragments") or ())
    books = {
        extent.token for fragment in data.get("fragments") or () for extent in fragment_extents(fragment)
    }
    print(f"catena valid: fragments={held} books={len(books)} canon={len(canon(root))}")
    unknown = undecided_translations(root)
    if unknown:
        # A fact about the records, not a fault in them: the page says the
        # translator is not recorded. Named so that a record can be improved.
        print(f"translation kind not established: {sum(unknown.values())} passage(s) "
              f"in {len(unknown)} edition(s)")
        for edition_id, count in sorted(unknown.items(), key=lambda pair: (-pair[1], pair[0])):
            print(f"  {count} {edition_id}")
    if skipped:
        print(skipped)
    return 0


def undecided_translations(root: Path = ROOT) -> dict[str, int]:
    """Editions whose record does not say whether a person or a machine translated them."""
    sources = _sources_cache(root)
    found: dict[str, int] = {}
    for fragment in load_edges(root).get("fragments") or ():
        passage = sources.passages.get(str(fragment["passage_id"])) or {}
        edition_id = passage_edition_id(sources, passage)
        edition = sources.editions.get(edition_id) or {}
        work = sources.works.get(str(fragment["work_id"])) or {}
        if voice_of(work, edition) == TRANSLATION and _catena_products.translation_kind(
                edition, _passage_translators(fragment, edition)) is None:
            found[edition_id] = found.get(edition_id, 0) + 1
    return found


def _shown(path: Path, root: Path) -> str:
    return str(path.relative_to(root) if path.is_relative_to(root) else path)


def _drift_report(
    verb: str, root: Path, checked: list[Path], drifted: list[Path]
) -> int:
    """Name the tracked file that is not what the sources produce, and the fix.

    Named individually, not counted. "3 files have drifted" sends a reader off
    to regenerate and diff the whole tree; a path sends them to the one file,
    and the first line of its diff usually says which source moved.
    """
    for path in drifted:
        print(f"  stale {_shown(path, root)}")
    if drifted:
        print(
            f"catena {verb}: {len(drifted)} of {len(checked)} tracked file(s) are "
            "not what the sources produce; rerun "
            f"`python3 scripts/_catena.py {verb}` and commit the result",
            file=sys.stderr,
        )
        return 1
    print(f"catena {verb}: {len(checked)} tracked file(s) are current")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="catena", description="Validate and derive the catena's scripture edge."
    )
    parser.add_argument("--root", type=Path, default=ROOT)
    verbs = parser.add_subparsers(dest="verb", required=True)
    verbs.add_parser("check", help="validate the edge and replay the chapter cases")
    verbs.add_parser("canon", help="print the enumerated canon as JSON")
    verbs.add_parser("titles", help="print the alias groups failing the title check")
    linkage = verbs.add_parser("linkage", help="audit exact source links and reviewed snippet coverage")
    linkage.add_argument("--json", action="store_true")
    linkage.add_argument("--minimum-words", type=int, default=1000,
                         help="reading-length threshold for the remaining boundary-review worklist")
    emit = verbs.add_parser("structure", help="write what the browser fetches")
    emit.add_argument("--out", type=Path, default=None)
    emit.add_argument("--book", action="append", metavar="TOKEN",
                      help="build only this book, without the search index, for development; "
                           "needs --out, repeatable")
    emit.add_argument("--no-search", action="store_true",
                      help="leave out the search index, for development; a release is refused without it")
    # The tracked emit is bound file by file to a SHA-256 in
    # `release/public-alpha.json`, so it has to be possible to ASK whether it is
    # still what the sources produce, rather than only to rewrite it and read a
    # diff.
    emit.add_argument(
        "--check",
        action="store_true",
        help="exit 1 naming any tracked file the sources no longer produce, writing nothing",
    )
    marks = verbs.add_parser(
        "paragraphs", help="write where each edition opens a paragraph"
    )
    marks.add_argument("--out", type=Path, default=None)
    marks.add_argument(
        "--check",
        action="store_true",
        help="exit 1 naming any tracked file the editions no longer produce, writing nothing",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        if args.verb == "check":
            return _check(root)
        if args.verb == "linkage":
            if args.minimum_words < 1:
                raise CatenaError("minimum words must be positive")
            report = _catena_snippets.audit(root, minimum_words=args.minimum_words)
            report["errors"] = sorted(set(report["errors"] + validate(root)))
            if args.json:
                print(json.dumps(report, ensure_ascii=False, indent=2))
            else:
                counts = report["counted"]
                print(f"catena linkage: {counts['fragments']} source-linked fragments; "
                      f"{counts['snippets']} reviewed snippets in {counts['parents_with_snippets']} parents")
                coverage = counts["english_coverage"]
                print(f"English: {coverage.get('english-text', 0)} passages in English; "
                      f"non-English passages with a whole counterpart: {coverage.get('whole', 0)}, "
                      f"excerpt only: {coverage.get('excerpt', 0)}, no checked link: {coverage.get('unlinked', 0)}")
                print(f"{counts['large_parents_without_snippets']} of {counts['large_parents']} parents "
                      f"with at least {args.minimum_words} words have no narrower reviewed snippets:")
                for identifier in report["large_parents_without_snippets"]:
                    print(identifier)
                for error in report["errors"]:
                    print(error, file=sys.stderr)
            return 1 if report["errors"] else 0
        if args.verb == "canon":
            print(json.dumps(canon(root), ensure_ascii=False, indent=1))
            return 0
        if args.verb == "titles":
            for author, work, reason in failing_groups(root):
                print(f"{author}\t{work}\t{reason}")
            return 0
        if args.verb == "paragraphs":
            if args.check:
                return _drift_report(
                    "paragraphs", root, *paragraph_drift(root, args.out)
                )
            for path in paragraph_structure(root, args.out):
                print(_shown(path, root))
            return 0
        if args.check:
            if args.book:
                raise CatenaError("--check compares the whole directory; leave out --book")
            return _drift_report("structure", root, *structure_drift(root, args.out))
        only = set(args.book) if args.book else None
        for path in structure(root, args.out, only, search=not args.no_search):
            print(_shown(path, root))
        return 0
    except (CatenaError, ProductError, _catena_products.ProductsError, _catena_search.SearchError) as error:
        print(f"catena: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
