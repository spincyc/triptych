"""The Catena page: what it may say, what it may ask for, and what it may cost.

The page is replayed under node, with its real index.html, scripts and data
(_catena_replay.cjs; the document it runs in is _catena_dom.cjs). SCENARIOS
holds each visit: an address, the files that differ from the published ones,
and the steps a reader takes. A test reads the report of a visit, which is
made when a test first asks for it.

The set began as the production subset of the V16 wave-1 suite
(tools/tests/test_catena_wave_1.py at cc1f2fb8625f044558c26edd358b99cd7dcc7646):
publication atomicity, owner and completion identity, late answers, exact
voices, refusal, absence and provenance, the closed text namespace, malformed
records, and the budgets. When the page was redesigned on 2026-12-23 every one
of those protections was carried over to what the new page shows; tests of a
part that is gone went with it. The classes at the end cover what is new:
passages with their versions, tiers, authors, dates, the reference box, the
address, the start page, and the search page.

WHAT IS DELIBERATELY NOT HERE
-----------------------------
No synthetic hostile machinery: no planted prototypes, accessors, `Proxy`
walkers, thenables or realm pollution, and no candidate or source identity
pin. The one bounded exception is `E1HardeningBacklogTest`, which plants
exactly the shapes its three findings name, against the model alone.
`V7SharedFieldDriftTest` reads `scripts/_catena.py` itself for the generator
contract. The search's own tests are in test_catena_search.py.
"""

from __future__ import annotations

import gzip
import importlib.util
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from collections import Counter
from collections.abc import Mapping

from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import _catena_search
import _gzip_packs
from _product_data import browser_data_root
from test_catena_search import Library

ROOT = Path(__file__).resolve().parents[2]
BROWSER = ROOT / "src/web/browser"
CATENA = BROWSER / "catena"
NODE = shutil.which("node")

# The page under node: the real index.html, scripts and data; see that file.
REPLAY = ROOT / "tools/tests/_catena_replay.cjs"

# WHAT A VISIT DOWNLOADS OF THE PAGE ITSELF: gzip -9, whole file, mtime pinned
# to zero. Measured 2026-12-23 and given about a tenth more. The model is shared
# with the terminal reader and carries most of the comments in the tree.
# The two files of the search are asked for with the first search, not with the page.
SIZE_GZ = {
    "index.html": 3_000,
    "catena.css": 7_500,
    "catena.js": 14_900,
    "catena-list.js": 6_700,
    "catena-model.js": 69_000,
    "catena-passage.js": 6_200,
    "catena-passages.js": 7_500,
    "catena-reference.js": 10_200,
    "catena-scripture.js": 3_600,
    "catena-store.js": 2_800,
}

SEARCH_GZ = {"catena-search.js": 18_000, "catena-search.css": 2_300}

# How large the page may grow, in elements, when a chapter is opened: Genesis 1
# is the largest chapter of commentary. The page it replaced held 63,000.
NODE_BUDGET = 1_500

# Lines drawn before a reader asks for more, in a tier.
ROW_BUDGET = 60


def held(path: Path) -> str:
    return path.read_text(encoding="utf-8")

def browser_binary() -> str | None:
    """A Chromium the correction's focus proof can be observed in.

    The repository's own installer deliberately omits the browser, so a host
    without one skips the live run with a reason that names the variable which
    would enable it rather than reporting a pass nobody observed. The candidate
    list matches `test_corpus_browser_gate.py`.
    """
    named = os.environ.get("TRIPTYCH_CHROME")
    if named:
        return named if Path(named).is_file() else None
    for candidate in ("/usr/bin/chromium", "/usr/bin/chromium-browser",
                      "/usr/bin/google-chrome-stable", "/usr/bin/google-chrome"):
        if Path(candidate).is_file():
            return candidate
    return shutil.which("chromium") or shutil.which("google-chrome-stable")

def without_comments(text: str, *, script: bool = False) -> str:
    stripped = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    if script:
        stripped = re.sub(r"^\s*//.*$", "", stripped, flags=re.M)
    return stripped

def gz(text: str) -> int:
    return len(gzip.compress(text.encode("utf-8"), 9, mtime=0))

def declarations_for(css: str, selector: str) -> list[str]:
    """Every declaration block whose selector list names this exact selector."""
    found: list[str] = []
    for block in re.finditer(r"([^{}]+)\{([^{}]*)\}", without_comments(css)):
        names = [one.strip() for one in block.group(1).split(",")]
        if any(name == selector or name.endswith(" " + selector) for name in names):
            found.append(block.group(2))
    return found

def media_block(css: str, prelude: str) -> str:
    """The body of one `@media` block, brace-balanced."""
    start = css.index(prelude)
    open_at = css.index("{", start)
    depth = 0
    for at in range(open_at, len(css)):
        if css[at] == "{":
            depth += 1
        elif css[at] == "}":
            depth -= 1
            if depth == 0:
                return css[open_at + 1:at]
    raise AssertionError(f"unbalanced media block at {prelude!r}")

# A chapter file carrying a `blocked` entry. EXPLICITLY SYNTHETIC: every
# tracked chapter file carries an empty `blocked` array, so the renderer has
# never fired on real data. It is tested anyway — defensively — because the
# distinction between "never acquired" and "held, and not renderable" is one
# the review protected; the real fixture is the generator's to supply, and
# this one is never served.
BLOCKED_FIXTURE = {
    "book": "Gen",
    "chapter": 1,
    "fragments": [],
    "sources": {},
    # The second lead row is LOW-INFORMATION on purpose: no author, no
    # date. A row this thin must render only what it carries and never a
    # stronger claim.
    "leads": [{"author": "Origen", "title": "Homiliae in Genesim", "date": 240},
              {"title": "Fragmenta incerta"}],
    "blocked": [
        {
            "author": "Anonymous",
            "work": "Catena in Genesim",
            "reason": "the witness is held only as page images, and no text has been read off them",
        }
    ],
    "refusals": {},
}

# EXPLICITLY SYNTHETIC licence fixture. These combinations exercise the
# renderer's acknowledgement / attribution / rights_basis handling, including
# duplicate channels and malformed values beyond the held corpus's shapes.
LICENCE_FIXTURE = {
    "book": "Gen",
    "chapter": 1,
    "text_prefix": "structure/catena/text/",
    "sources": {
        "0": {
            "author": "Synthetic Author",
            "work": "Synthetic Work",
            "work_id": "work.synthetic",
            "date": 401,
            "language": "grc",
            "voice": "original",
            "rights": "CC BY-SA 4.0",
            "edition": "Synthetic Edition",
            "edition_published": "Synthetic Press, 2018",
            "translators": [],
            "container": "",
            "acknowledgement": "Greek text by A. Editor, CC BY-SA 4.0; share alike.",
            "attribution": "Attribution: A. Editor, Synthetic Academy",
            "rights_basis": "Recorded basis, rendered beside the acknowledgement.",
        },
        "1": {
            "author": "Second Author",
            "work": "Second Work",
            "work_id": "work.second",
            "date": 500,
            "language": "la",
            "voice": "original",
            "rights": "licensed",
            "edition": "Second Edition",
            "edition_published": "",
            "translators": [],
            "container": "",
            "rights_basis": "printed because no acknowledgement is recorded",
        },
        "2": {
            "author": "Third Author",
            "work": "Third Work",
            "work_id": "work.third",
            "date": 600,
            "language": "la",
            "voice": "original",
            "rights": "licensed",
            "edition": "Third Edition",
            "edition_published": "",
            "translators": [],
            "container": "",
            "acknowledgement": "Only an acknowledgement, no basis.",
        },
        # Malformed typed values: a numeric basis, an object acknowledgement
        # and a whitespace attribution must fail safely — never guessed into
        # a legal status, never printed as facts, never hiding `rights`.
        "3": {
            "author": "Fourth Author",
            "work": "Fourth Work",
            "work_id": "work.fourth",
            "date": 700,
            "language": "la",
            "voice": "original",
            "rights": "licensed",
            "edition": "Fourth Edition",
            "edition_published": "",
            "translators": [],
            "container": "",
            "rights_basis": 12345,
            "acknowledgement": {"broken": True},
            "attribution": "   ",
        },
    },
    "fragments": [
        {
            "id": "synthetic-ack",
            "locator": "1",
            "source": "0",
            "review": "inspected",
            "text_words": 4,
            "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 1,
                       "last_chapter": 1, "last_verse": 1},
        },
        {
            "id": "synthetic-late",
            "locator": "2",
            "source": "1",
            "review": "inspected",
            "text_words": 2,
            "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 2,
                       "last_chapter": 1, "last_verse": 2},
        },
        {
            "id": "synthetic-ack-only",
            "locator": "3",
            "source": "2",
            "review": "inspected",
            "text_words": 2,
            "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 3,
                       "last_chapter": 1, "last_verse": 3},
        },
        {
            "id": "synthetic-malformed",
            "locator": "4",
            "source": "3",
            "review": "inspected",
            "text_words": 2,
            "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 4,
                       "last_chapter": 1, "last_verse": 4},
        },
    ],
    "leads": [],
    "blocked": [],
    "refusals": {},
}

# EXPLICITLY SYNTHETIC malformed-record fixture, for the adversarial audit's
# defensive-rendering findings (R2 F3/F4/F5). Every tracked lead and blocked
# array is either empty or well typed, and no tracked payload is malformed, so
# these shapes can only be driven from a labelled fixture. A sound row stands
# beside the broken ones in each list: the guards must withhold garbage without
# withholding what the record really carries.
MALFORMED_RECORD_FIXTURE = {
    "book": "Gen",
    "chapter": 1,
    "text_prefix": "structure/catena/text/",
    "sources": {
        "0": {
            "author": "Sound Author", "work": "Sound Work",
            "work_id": "work.sound", "date": 401, "language": "la",
            "voice": "original", "rights": "public-domain",
            "edition": "Sound Edition", "edition_published": "",
            "translators": [], "container": "",
        },
    },
    "fragments": [
        {
            "id": "malformed-payload", "locator": "1", "source": "0",
            "review": "inspected", "text_words": 3,
            "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 1,
                       "last_chapter": 1, "last_verse": 1},
        },
    ],
    "leads": [
        {"author": 42, "title": {"broken": True}, "date": [1, 2]},
        {"title": None},
        {"author": "Origen", "title": "Homiliae in Genesim", "date": 240},
    ],
    "blocked": [
        {"author": None, "work": 42},
        {"reason": {"broken": True}},
        {"author": "Anonymous", "work": "Catena in Genesim",
         "reason": "held only as page images"},
    ],
    "refusals": {},
}

# EXPLICITLY SYNTHETIC acknowledgement-order fixture (adversarial audit R2,
# observation O1). Two fragments, each with a spine acknowledgement and a
# payload acknowledgement of opposite soundness: a malformed note may be said
# to be broken, once, without claiming the one channel and erasing the valid
# note the other supply carries — and a valid note already rendered is never
# displaced by a malformed one arriving later.
ACK_ORDER_FIXTURE = {
    "book": "Gen",
    "chapter": 1,
    "text_prefix": "structure/catena/text/",
    "sources": {
        "0": {
            "author": "Broken Spine Author", "work": "First Work",
            "work_id": "work.broken-spine", "date": 401, "language": "la",
            "voice": "original", "rights": "licensed",
            "edition": "First Edition", "edition_published": "",
            "translators": [], "container": "",
            "acknowledgement": {"broken": True},
        },
        "1": {
            "author": "Sound Spine Author", "work": "Second Work",
            "work_id": "work.sound-spine", "date": 500, "language": "la",
            "voice": "original", "rights": "licensed",
            "edition": "Second Edition", "edition_published": "",
            "translators": [], "container": "",
            "acknowledgement": "Spine licence note, share alike.",
        },
    },
    "fragments": [
        {
            "id": "ack-payload-valid", "locator": "1", "source": "0",
            "review": "inspected", "text_words": 2,
            "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 1,
                       "last_chapter": 1, "last_verse": 1},
        },
        {
            "id": "ack-payload-broken", "locator": "2", "source": "1",
            "review": "inspected", "text_words": 3,
            "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 2,
                       "last_chapter": 1, "last_verse": 2},
        },
    ],
    "leads": [],
    "blocked": [],
    "refusals": {},
}

def _catena_spine(rel: str) -> dict:
    root = browser_data_root(ROOT)
    direct = root / rel
    if direct.is_file():
        return json.loads(direct.read_text(encoding="utf-8"))
    match = re.fullmatch(r"structure/catena/([0-9]+-[a-z0-9-]+)/([0-9]+)\.json", rel)
    if match:
        return _gzip_packs.read_json_or_gz(
            root / "structure/catena/chapters" / match.group(1) / f"{match.group(2)}.json.gz")
    raise FileNotFoundError(direct)


def _catena_text(passage_id: str) -> dict:
    root = browser_data_root(ROOT)
    direct = root / "structure/catena/text" / f"{passage_id}.json"
    if direct.is_file():
        return json.loads(direct.read_text(encoding="utf-8"))
    # The Source Library's entry names the part that holds the words.
    packs = json.loads((root / "structure/sources/index.json").read_text(encoding="utf-8"))["text_packs"]
    bucket = _gzip_packs.bucket_name(passage_id, packs["buckets"])
    pointer = _gzip_packs.read_json_or_gz(root / f"{packs['prefix']}{bucket}{packs['suffix']}")[passage_id]
    return _gzip_packs.read_json_or_gz(root / pointer["part"])[passage_id]


def _source_edition(logical_path: str) -> dict:
    root = browser_data_root(ROOT)
    direct = root / logical_path
    if direct.is_file():
        return json.loads(direct.read_text(encoding="utf-8"))
    index = json.loads((root / "structure/sources/index.json").read_text(encoding="utf-8"))
    ed_spec = index["edition_packs"]
    bucket = _gzip_packs.bucket_name(logical_path, ed_spec["buckets"])
    return _gzip_packs.read_json_or_gz(root / f"{ed_spec['prefix']}{bucket}{ed_spec['suffix']}")[logical_path]


def _all_catena_spines():
    """Every chapter of commentary, one at a time, for together they are large."""
    root = browser_data_root(ROOT)
    shards = sorted((root / "structure/catena/chapters").glob("*/*.json.gz"))
    if shards:
        yield from (_gzip_packs.read_json_or_gz(path) for path in shards)
        return
    for path in sorted((root / "structure/catena").glob("*/[0-9]*.json")):
        yield json.loads(path.read_text(encoding="utf-8"))


SEVERIAN_GREEK_PREFIX = (
    "passage.severian-of-gabala.in-cosmogoniam-homiliae.pta-grc1-2018.")
SEVERIAN_ENGLISH_ID = (
    "passage.severian-of-gabala.in-cosmogoniam-homiliae."
    "2010-pearse-bareille-sermon-1.homilia-1")


def _rows(spine: dict) -> list[dict]:
    """Every record of a chapter with its edition's facts."""
    return [{**spine["sources"].get(one.get("source"), {}), **one} for one in spine["fragments"]]


def _passages(spine: dict, voice: str | None = None, language: str | None = None) -> list[list[dict]]:
    """The passages a chapter's records make, found here without the page's code.

    Only a `whole` link joins rows into one passage. A version tied by `excerpt` is
    shown under every original it serves, never joins them, and is not counted as a
    passage of its own when at least one of its originals is in the chapter. With a
    voice or a language, only passages that have such a version.
    """
    rows = _rows(spine)
    at = {one.get("id"): n for n, one in reversed(list(enumerate(rows)))}
    group = list(range(len(rows)))

    def root(n: int) -> int:
        while group[n] != n:
            n = group[n]
        return n

    serves: dict[int, list[int]] = {}
    for n, one in enumerate(rows):
        for link in one.get("english_versions") or []:
            other = at.get(link["passage_id"])
            if other is None or rows[other].get("work_id") != one.get("work_id"):
                continue
            if link["coverage"] == "whole":
                group[root(max(root(n), root(other)))] = min(root(n), root(other))
            else:
                serves.setdefault(other, []).append(n)
    made: dict[int, list[dict]] = {}
    for n, one in enumerate(rows):
        made.setdefault(root(n), []).append(one)
    alone = {root(n) for n in serves if len(made[root(n)]) == 1}
    for version, originals in serves.items():
        for original in {root(n) for n in originals} - {root(version)}:
            made[original].append(rows[version])
    made = {n: one for n, one in made.items() if n not in alone}
    return [one for one in made.values() if any(
        voice in (None, row.get("voice")) and language in (None, row.get("language")) for row in one)]


def _many(n: int, one: str) -> str:
    return f"{n:,} {one}" + ("" if n == 1 else "s")


def _tally(passages: list[list[dict]]) -> str:
    """What the column's heading says of these passages."""
    works = {one[0].get("work_id") or one[0].get("author", "") + one[0].get("work", "") for one in passages}
    return _many(len(works), "work") + " · " + _many(len(passages), "passage")


def _spoken(place: str, passages: list[list[dict]]) -> str:
    """The one line announced when a chapter has been drawn."""
    return f"{place}. {_many(len(passages), 'passage')} of commentary."


def words_in(value) -> list[str]:
    """Every string in a report, however deep."""
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        value = list(value.values())
    return [one for part in value for one in words_in(part)] if isinstance(value, list) else []


def _voice_labels(spine: dict, asked: str) -> list[str]:
    """The languages offered on a chapter: those its own records are in, and the one asked for."""
    rows = _rows(spine)
    names = {"translation:en": "English translation", "translation:es": "Spanish translation",
             "translation:la": "Latin translation"}
    held = {f"translation:{row['language']}" for row in rows if row.get("voice") == "translation"}
    labels = ["All languages"]
    if any(row.get("language") == "en" for row in rows):
        labels.append("English")
    if any(row.get("language") == "en" and (row.get("translation_kind") == "human" or row.get("voice") == "original")
           for row in rows):
        labels.append("English, no machine translation")
    if any(row.get("voice") == "original" for row in rows):
        labels.append("The author’s own language")
    labels += [names[one] for one in sorted(held - {"translation:en"})]
    if names[asked] not in labels:
        labels.append(names[asked] + ("" if asked in held else " (none here)"))
    return labels


VOICE_EMPTY_PATH = "structure/catena/02-ex/039.json"
VOICE_EMPTY_LABEL = "Exodus 39"
VOICE_EMPTY_HASH = "#book=Ex&chapter=39&bible=douay-rheims&voice=translation:en"
ACQUISITION_ONLY_PATH = "structure/catena/51-acts/005.json"
ACQUISITION_ONLY_HASH = "#book=Acts&chapter=5&bible=douay-rheims"

# THE TWO TERMINAL SENTENCES, AND THEY ARE DIFFERENT CLAIMS. V10, the V9
# review: absence — no text reference stated — and refusal — a reference
# stated and declined — collapsed into the first sentence, which is false of
# a fragment whose spine stated a reference. The refused sentence is pinned
# here byte-exactly against `M.TEXT_REFUSED`, the model's own export, so the
# page and the suite cannot drift apart.
#
# V11, the V10 review: there are THREE no-text claims, not two. The refused
# sentence asserts that a reference WAS SUPPLIED and is unusable AS WRITTEN,
# and the V10 lane gave that sentence to every malformed state — a spine whose
# `text_prefix` was `null`, a record, a list, a number, a flag, '' or
# whitespace, and a direct claim that was bare, contradictory, inherited or
# accessor-backed. None of those establishes either fact. The third sentence
# is what is left when the state cannot truthfully say more.
#
# The page says it in two sentences where the model keeps three. The second and
# third differ in whether a reference was supplied at all, which is a fact about
# our files; "gives no usable place" is true of both and tells a reader as much.
NO_TEXT_SAID = "No text of this passage is recorded, so nothing of it can be shown."

REFUSED_SAID = "The words of this passage cannot be shown: its record gives no usable place to find them."

UNREADABLE_SAID = "The words of this passage could not be read."

NOT_LOADED_SAID = "The words of this passage did not load. Try again"

CHAPTER_FAILED_SAID = ("The commentary on Genesis 1 did not load. It is recorded here, so this is a fault in the"
                       " connection or the file, not an empty chapter.")

# THE OWNED REQUEST JOURNAL, WRITTEN FROM THIS SIDE. V11, the V10 review:
# the live harness recorded ownership and the packaged dump kept only the
# flat path list, so the ownership claim could not be reproduced from the
# package. A journal row is now the five facts a reader needs without the
# harness — WHICH request, WHERE it went, WHAT KIND of record it asks for,
# WHOSE step issued it, and WHAT BECAME of it — and this is the expected
# side of the same rule the replay's `kindOf` states in JavaScript.
def _request_kind(path):
    if path == "bibles.json":
        return "editions"
    if path == "structure/catena/index.json":
        return "catena-index"
    if path == "structure/paragraphs/index.json":
        return "paragraph-index"
    if path.startswith("structure/catena/text/"):
        return "text"
    if path.startswith("structure/catena/"):
        return "spine"
    if path.startswith("structure/paragraphs/"):
        return "paragraphs"
    return "scripture"

def request_journal(entries):
    """Expected journal rows from `(path, phase)` or `(path, phase, outcome)`.

    `completed` is the ordinary outcome; a parked request reads `held` until
    it is let go and `released` afterwards, so a snapshot taken either side
    of a release says which one it is.
    """
    return [{"seq": seq, "path": entry[0], "kind": _request_kind(entry[0]),
             "phase": entry[1],
             "outcome": entry[2] if len(entry) > 2 else "completed"}
            for seq, entry in enumerate(entries)]

GEN1 = "#book=Gen&chapter=1&bible=douay-rheims"
GEN1_TRANSLATION_RESEARCH = (
    "One work standing here has no English this project may publish"
)

GEN2 = "#book=Gen&chapter=2&bible=douay-rheims"

GEN3 = "#book=Gen&chapter=3&bible=douay-rheims"

GEN36 = "#book=Gen&chapter=36&bible=douay-rheims"

GEN42 = "#book=Gen&chapter=42&bible=douay-rheims"

# Genesis 10 holds 74 fragments, every one in its author's own Latin.
GEN10_ENGLISH = "#book=Gen&chapter=10&bible=douay-rheims&voice=translation:en"

# EXPLICITLY SYNTHETIC malformed-STRUCTURE fixture (V4, the V3 review's
# remaining typed-presentation findings). The tracked corpus types everything
# it carries, so these shapes can only be driven from a labelled fixture. Each
# malformed value stands beside a sound one: withholding garbage must cost no
# valid fact, and must not strand the render.
MALFORMED_STRUCTURE_FIXTURE = {
    "book": "Gen",
    "chapter": 1,
    "text_prefix": "structure/catena/text/",
    "sources": {
        # The control. Every field sound, and the work whose absence rows the
        # scenario patches into the index.
        "0": {"author": "Sound Author", "work": "Sound Work",
              "work_id": "work.sound", "date": 401, "language": "en",
              "voice": "translation", "rights": "public-domain",
              "edition": "Sound Edition", "edition_published": "1899",
              "translators": ["Sound Hand"], "container": ""},
        # A TRANSLATED LANGUAGE that is not text. It must never become a voice
        # key, a control value, a `lang` attribute, or a URL the page then
        # refuses on the way back in.
        "1": {"author": "Language Author", "work": "Language Work",
              "work_id": "work.language", "date": 402, "language": {"code": "en"},
              "voice": "translation", "rights": "public-domain",
              "edition": "Language Edition", "edition_published": "",
              "translators": [], "container": ""},
        # A SCALAR translator container. A string is not a one-item list, and
        # was widened into a validated-looking attribution of translation.
        "2": {"author": "Scalar Author", "work": "Scalar Work",
              "work_id": "work.scalar", "date": 403, "language": "en",
              "voice": "translation", "rights": "public-domain",
              "edition": "Scalar Edition", "edition_published": "",
              "translators": "Not A List", "container": ""},
        # An AUTHOR that cannot be named. Two of these are not one man, and the
        # filter key they collapsed into was shared across every chapter.
        "3": {"author": {"name": "not text"}, "work": "Nameless Work One",
              "work_id": "work.nameless1", "date": 404, "language": "en",
              "voice": "translation", "rights": "public-domain",
              "edition": "Nameless Edition", "edition_published": "",
              "translators": [], "container": ""},
        "4": {"author": ["also", "not text"], "work": "Nameless Work Two",
              "work_id": "work.nameless2", "date": 404, "language": "en",
              "voice": "translation", "rights": "public-domain",
              "edition": "Nameless Edition", "edition_published": "",
              "translators": [], "container": ""},
    },
    "fragments": [
        {"id": "shape-control", "locator": "1", "source": "0",
         "review": "inspected", "text_words": 2,
         "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 1,
                    "last_chapter": 1, "last_verse": 1}},
        {"id": "shape-language", "locator": "2", "source": "1",
         "review": "inspected", "text_words": 2,
         "extent": {"token": "Gen", "first_chapter": 1, "first_verse": 2,
                    "last_chapter": 1, "last_verse": 2}},
        # STRUCTURED EXTENT MEMBERS. Objects stringified into a locus; two
        # arrays are never `===`, so they also claimed a chapter crossing.
        {"id": "shape-extent-object", "locator": "3", "source": "2",
         "review": "inspected", "text_words": 2,
         "extent": {"token": "Gen", "first_chapter": {"n": 1}, "first_verse": 1,
                    "last_chapter": {"n": 1}, "last_verse": 2}},
        {"id": "shape-extent-list", "locator": "4", "source": "3",
         "review": "inspected", "text_words": 2,
         "extent": {"token": "Gen", "first_chapter": [1], "first_verse": [1],
                    "last_chapter": [1], "last_verse": [2]}},
        {"id": "shape-extent-absent", "locator": "5", "source": "4",
         "review": "inspected", "text_words": 2, "extent": {}},
    ],
    # CONTAINERS THAT ARE NOT LISTS. A string satisfied `.length`, so the tally
    # counted characters as works and the refusal claimed a boundary.
    "leads": "not a list",
    "blocked": {"length": 2},
    "refusals": {"douay-rheims": "not a list"},
}

# Absence rows for the same works, every displayed field malformed in turn.
#
# V5 REBUILT THIS FIXTURE AROUND `finding`, because the V4.1 review proved the
# old one was proving the wrong thing. Not one of these rows carried a
# `finding` — the field the generator ALWAYS writes, from a list closed at
# four values in `scripts/_catena.py` — and the page classified a row by
# whether a `partial` string happened to be attached. So five malformed
# neighbours were being counted into "N works standing here have no English
# this project may publish": a closed claim about somebody's publishing
# rights, manufactured out of records that said nothing of the kind.
#
# The rows below now put a real typed finding beside malformed siblings, and
# malformed findings beside sound siblings, so the two questions are separable.
MALFORMED_ABSENCES = {
    "absences": {
        # The control: a valid typed finding, sound siblings.
        "work.sound": [{"language": "en", "finding": "partial-public-domain",
                        "reason": "A sound recorded reason.",
                        "partial": "a sound partial offer"}],
        # A VALID TYPED FINDING WITH MALFORMED NEIGHBOURS. `in-copyright` is a
        # fact about the law and survives an unreadable reason beside it; the
        # unreadable reason is withheld, and takes the finding with it nowhere.
        "work.language": [{"language": "en", "finding": "in-copyright",
                           "reason": {"text": "not text"},
                           "partial": {"offer": "not text"}}],
        # A finding that is not text at all.
        "work.scalar": [{"language": "en", "finding": ["not", "text"],
                         "reason": ["not", "text"], "partial": 42}],
        # Well-formed text naming no finding this project defines. It must not
        # be answered with the nearest finding that IS defined.
        "work.nameless1": [{"language": "en", "finding": "no-such-finding",
                            "reason": "   ", "partial": True}],
        # No finding at all, beside a blank `partial` — the exact pair the
        # untyped classification read as a closed publishing negative.
        "work.nameless2": [{"language": "en", "reason": None, "partial": "   "}],
    }
}

def _voice_source(n, **over):
    """One well-formed source record, so a fixture varies ONE field at a time."""
    record = {"author": "Author %d" % n, "work": "Work %d" % n,
              "work_id": "typed.work%d" % n, "date": 300 + n, "language": "la",
              "voice": "original", "rights": "public-domain",
              "edition": "Edition %d" % n, "edition_published": "1900",
              "translators": [], "container": ""}
    record.update(over)
    return record

def _voice_fragment(n, **over):
    """One well-formed fragment on Genesis 1, at its own verse."""
    record = {"id": "typed-%d" % n, "locator": str(n), "source": str(n),
              "review": "verified", "text_words": 4,
              "extent": {"token": "Gen", "first_chapter": 1, "first_verse": n,
                         "last_chapter": 1, "last_verse": n}}
    record.update(over)
    return record

# --------------------------------------------------------------------------
# V5 §5 — a language that is not a language, under EVERYTHING HELD
#
# The V4.1 review replayed exactly this in real Chromium and got
# `lang="[object Object]"` on an otherwise complete page. The committed
# malformed-language scenario could not see it: it FILTERED the offending
# fragment out under a translation selection, so the attribute was never
# rendered, and the shim did not reflect `lang` in any case. Everything held
# renders every one of these side by side.
MALFORMED_LANGUAGE_FIXTURE = {
    "token": "Gen", "chapter": 1, "text_prefix": "structure/catena/text/",
    "sources": {
        "1": _voice_source(1, language="la"),
        "2": _voice_source(2, language={"code": "la"}),
        "3": _voice_source(3, language=["la"]),
        "4": _voice_source(4, language=42),
        "5": _voice_source(5, language=True),
        "6": _voice_source(6, language="   "),
        "7": _voice_source(7, language=""),
        "8": _voice_source(8, language=None),
        # Sound text, and still not a language code. `sound()` passed it and
        # the shared namer printed it back as a language, uppercased.
        "9": _voice_source(9, language="not a language code"),
    },
    "fragments": [_voice_fragment(n) for n in range(1, 10)],
    "leads": [], "blocked": [], "refusals": {},
}

# --------------------------------------------------------------------------
# V5 §6 — the required mixed collection, applied to every collection at once
#
# valid member, malformed record, scalar, null, valid member. The questions
# are the same for each: do the valid siblings survive, is the count of the
# valid members alone, and can a malformed member manufacture a refusal.
MIXED_COLLECTION_FIXTURE = {
    "token": "Gen", "chapter": 1, "text_prefix": "structure/catena/text/",
    "sources": {
        "1": _voice_source(1, author="First Author", work="First Work"),
        "5": _voice_source(5, author="Last Author", work="Last Work"),
    },
    "fragments": [
        _voice_fragment(1, id="mixed-first"),
        # A RECORD whose id is not one. It is a fragment — it counts, it
        # renders, it names its author — but it addresses no text file, and
        # `[object Object].json` is never requested for it.
        _voice_fragment(2, id={"not": "an id"}, source="1"),
        7,
        None,
        _voice_fragment(5, id="mixed-last"),
    ],
    "leads": [
        {"author": "Lead One", "title": "Lead Work One", "date": "500"},
        {"author": {"n": 1}, "title": ["x"], "date": {}},
        13,
        None,
        {"author": "Lead Two", "title": "Lead Work Two", "date": "600"},
    ],
    "blocked": [
        {"author": "Blocked One", "work": "Blocked Work One", "reason": "rights"},
        {"author": 5, "work": [], "reason": {}},
        21,
        None,
        {"author": "Blocked Two", "work": "Blocked Work Two", "reason": "rights"},
    ],
    # One valid refusal record among three malformed members: the boundary
    # note is the valid record's, said once, not four times.
    "refusals": {"douay-rheims": [
        None, 4, "not a record",
        {"chapter": 1, "verse": None, "kind": "displaced",
         "note": "the numbering of this chapter is displaced in this edition"},
    ]},
}

# The same chapter with NO valid refusal record at all. Three malformed
# members satisfied `.length` and made the page claim a boundary the
# projection never refused.
MIXED_NO_REFUSAL_FIXTURE = dict(
    MIXED_COLLECTION_FIXTURE,
    refusals={"douay-rheims": [None, 4, "not a record"]})

# --------------------------------------------------------------------------
# V5 §7 — the five absence cases, each a different way a record can fail to
# support the negative this page used to print regardless.
TYPED_ABSENCE_FIXTURE = {
    "token": "Gen", "chapter": 1, "text_prefix": "structure/catena/text/",
    # Every work stands here in its author's own Latin, so English is empty
    # and the absence view carries the whole claim.
    "sources": {str(n): _voice_source(n) for n in range(1, 6)},
    "fragments": [_voice_fragment(n) for n in range(1, 6)],
    "leads": [], "blocked": [], "refusals": {},
}

TYPED_ABSENCE_INDEX = {
    "absences": {
        # 1. A valid typed absence that DOES support a closed negative.
        "typed.work1": [{"language": "en", "finding": "none-published",
                         "reason": "No English translation has been published."}],
        # 2. A malformed finding TYPE, beside a sound reason. The reason is a
        #    fact the record states and survives; the finding supports nothing,
        #    so no count and no claim may be drawn from this row.
        "typed.work2": [{"language": "en", "finding": {"kind": "in-copyright"},
                         "reason": "A reason that outlives its finding."}],
        # 3. A valid finding beside malformed siblings. `in-copyright` is a
        #    fact about the law and is not discarded because its neighbour is
        #    unreadable.
        "typed.work3": [{"language": "en", "finding": "in-copyright",
                         "reason": ["not", "text"], "partial": 3}],
        # 4. `not-surveyed` — the finding whose entire content is that NOBODY
        #    HAS LOOKED. Classified by `partial` truthiness it became "no
        #    English this project may publish": a closed claim about publishing
        #    rights, manufactured out of an admission of ignorance.
        "typed.work4": [{"language": "en", "finding": "not-surveyed",
                         "reason": ""}],
        # 5. A LIST mixing malformed members with a valid typed absence.
        "typed.work5": [None, 11, "not a record",
                        {"language": "en", "finding": "partial-public-domain",
                         "reason": "Only part of it is out of copyright.",
                         "partial": "the 1893 selection"}],
    }
}

# --------------------------------------------------------------------------
# V5 §8 — numeric, verse, path and bootstrap metadata
#
# The chapter TEXT, malformed: keys that `Number()` would take for verses the
# chapter never numbered, and values that concatenation would print as
# Scripture.
MALFORMED_VERSES = {
    "book": "Gen", "chapter": 1,
    "verses": {
        "1": "The first verse, sound.",
        "2": {"text": "not text"},
        "3": ["also", "not text"],
        "4": None,
        "5": "   ",
        "6": 6,
        " 7 ": "A verse this chapter never numbered.",
        "8.0": "Nor this one.",
        "1e3": "Nor this.",
        "0": "Nor a verse zero.",
        "-2": "Nor a negative verse.",
        "9": "The last verse, sound.",
    },
}

# Paragraph marks that are not marks. Any truthy value opened a paragraph
# while counting as neither kind, so the page printed paragraphs and, beneath
# them, the note saying no paragraph division is held for this chapter.
MALFORMED_BREAKS = {
    "edition": "douay-rheims", "token": "Gen", "chapter": 1,
    "breaks": {"9": "guessed", "1": {"kind": "printed"}, "3": 1},
}

# Numbers that are not the numbers this corpus counts by, and paths that are
# not paths. `Number(x) > 0` printed "1 words" for a boolean; a record in a
# path composed a URL the page then requested.
MALFORMED_NUMBER_FIXTURE = {
    "token": "Gen", "chapter": 1, "text_prefix": "structure/catena/text/",
    "sources": {str(n): _voice_source(n) for n in range(1, 8)},
    "fragments": [
        _voice_fragment(1, text_words=1200),
        _voice_fragment(2, text_words="1200"),
        _voice_fragment(3, text_words=[1200]),
        _voice_fragment(4, text_words=True),
        _voice_fragment(5, text_words=12.5),
        _voice_fragment(6, text_words=0),
        _voice_fragment(7, text_words=-3),
    ],
    "leads": [], "blocked": [], "refusals": {},
}

# The index itself, malformed — the record the page reads BEFORE it can say
# anything at all, and the one whose failure used to leave "Loading…" standing.
def _broken_index(**over):
    base = {
        "numbering": "vulgate",
        "scripture": "structure/catena/scripture/",
        "canon": [{"token": "Gen", "name": "Genesis", "chapters": 50,
                   "testament": "old", "path": "01-gen"}],
        "held": [{"token": "Gen", "name": "Genesis", "chapters": 50,
                  "fragments": 1, "path": "structure/catena/01-gen/",
                  "present": [1], "languages": ["la"]}],
        "voices": ["original"],
        "absences": {},
        "chapter_digits": 3,
    }
    base.update(over)
    return base

# --------------------------------------------------------------------------
# V6 — the fixtures below are self-labeling, and that is a requirement rather
# than a courtesy.
#
# The V5 review found that the package's fabricated data was disclosed in
# prose alone: every JSON dump, every probe row and every capture read, on its
# own, as a record of this corpus. Detached from the Markdown that disclaimed
# them they were indistinguishable from real holdings of the project. So every
# V6 fixture root carries the banner below, inertly — no reader of this page
# looks at the key, and any artifact captured from one of these fixtures
# carries its own denial with it.
ADVERSARIAL = "ADVERSARIAL TEST FIXTURE — NOT REAL CORPUS DATA"

def _fixture(record):
    """One fabricated file root, stamped as fabricated."""
    stamped = dict(record)
    stamped["_adversarial"] = ADVERSARIAL
    return stamped

def _edition(id_, label, language):
    """One published-edition record, varying only its language."""
    return {"id": id_, "label": label, "language": language,
            "numbering": "vulgate", "psalter": "gallican",
            "psalm_titles": "numbered", "edition": "Synthetic edition record",
            "rights": "public-domain"}

# V6 §5 — the ROOT language record, which is where the review found
# `Douay-Rheims ([object Object])` still reaching a reader. Every malformed
# form stands beside two sound ones, and the sound ones must keep their claim.
V6_BIBLE_LANGUAGES = _fixture({"bibles": [
    _edition("douay-rheims", "Douay-Rheims", {"code": "en"}),
    _edition("list-language", "List Language", ["en"]),
    _edition("number-language", "Number Language", 42),
    _edition("boolean-language", "Boolean Language", True),
    _edition("null-language", "Null Language", None),
    _edition("empty-language", "Empty Language", ""),
    _edition("blank-language", "Blank Language", "   "),
    _edition("prose-language", "Prose Language", "not a language code"),
    _edition("clementine-vulgate", "Clementine Vulgate", "la"),
]})

# An edition record that cannot name ITSELF is not an edition: it can be no
# option, no route value and no fetched directory. One sound edition stands
# behind each, so refusing the broken one must not empty the control.
V6_BIBLE_IDENTITIES = _fixture({"bibles": [
    _edition("douay-rheims", "Douay-Rheims", "en"),
    _edition("../../escape", "Escaping Edition", "en"),
    _edition("has space", "Spaced Edition", "en"),
    _edition("", "Nameless Edition", "en"),
    dict(_edition("no-label", "", "en")),
    _edition("clementine-vulgate", "Clementine Vulgate", "la"),
]})

# V6 §11 — textual identities that are sound TEXT and no identity of this
# corpus. Each becomes a fetched path, a link href or a property lookup.
V6_UNSAFE_IDENTITY_FIXTURE = _fixture({
    "token": "Gen", "chapter": 1, "text_prefix": "structure/catena/text/",
    "sources": {str(n): _voice_source(n) for n in range(1, 11)},
    "fragments": [
        _voice_fragment(1, id="safe-first"),
        _voice_fragment(2, id="../../../etc/passwd"),
        _voice_fragment(3, id="a space is not an id"),
        _voice_fragment(4, id="Upper.Case"),
        _voice_fragment(5, id="   "),
        _voice_fragment(6, id="trailing/"),
        _voice_fragment(7, id="%2e%2e%2fsecret"),
        # A SOURCE KEY THAT IS NOT A STRING. `sources[["1"]]` is `sources["1"]`
        # — a one-member list is coerced by the lookup itself, so this
        # fragment took a real edition's author, rights and language while
        # naming no edition at all.
        _voice_fragment(8, id="coerced-source", source=["1"]),
        # And a key that is not a member of the record but of every object.
        _voice_fragment(9, id="proto-source", source="constructor"),
        _voice_fragment(10, id="safe-last"),
    ],
    "leads": [], "blocked": [], "refusals": {},
})

V7_TEXT_PATH_FIXTURE = _fixture({
    "token": "Gen", "chapter": 1, "text_prefix": "structure/catena/text/",
    "sources": {str(n): _voice_source(n) for n in range(1, 13)},
    "fragments": [
        _voice_fragment(1, id="path-valid"),
        _voice_fragment(2, id="path-object", text_path={"a": "b"}),
        _voice_fragment(3, id="path-array",
                        text_path=["structure/catena/text/path-valid.json"]),
        _voice_fragment(4, id="path-number", text_path=7),
        _voice_fragment(5, id="path-null", text_path=None),
        _voice_fragment(6, id="path-empty", text_path=""),
        _voice_fragment(7, id="path-space", text_path="   "),
        _voice_fragment(8, id="path-traversal", text_path="../../../etc/passwd.json"),
        _voice_fragment(9, id="path-absolute", text_path="/etc/passwd.json"),
        _voice_fragment(10, id="path-encoded", text_path="%2e%2e%2fsecret.json"),
        _voice_fragment(11, id="path-boolean", text_path=True),
        # THE V6 HOLE, EXACTLY AS THE REVIEW PROVED IT. The id is a record, so
        # V6 composed nothing and left the record's own `text_path` standing,
        # and the page then requested it. Its author still names it, so it is
        # still a fragment and still opens.
        _voice_fragment(12, id={"not": "an id"},
                        text_path="../../../etc/shadow.json"),
    ],
    "leads": [], "blocked": [], "refusals": {},
})

# The SAMPLE-CORPUS shape: a spine that states no `text_prefix`, so nothing can
# be composed and a carried `text_path` is the only candidate there is. It is
# accepted, and only when it is a relative JSON file of this data root's own
# grammar whose stem is this fragment's own validated id — so the one thing it
# can address is the text of the fragment that carried it.
V7_TEXT_PATH_NO_PREFIX = _fixture({
    "token": "Gen", "chapter": 1,
    "sources": {str(n): _voice_source(n) for n in range(1, 11)},
    "fragments": [
        _voice_fragment(1, id="carried-valid",
                        text_path="structure/catena/text/carried-valid.json"),
        # Sound, relative, of the right grammar — and it names SOME OTHER
        # file. A path that is not this fragment's text is not this fragment's
        # text however well formed it is.
        _voice_fragment(2, id="carried-other",
                        text_path="structure/catena/text/somebody-else.json"),
        _voice_fragment(3, id="carried-object", text_path={"a": "b"}),
        _voice_fragment(4, id="carried-array",
                        text_path=["structure/catena/text/carried-array.json"]),
        _voice_fragment(5, id="carried-number", text_path=7),
        _voice_fragment(6, id="carried-traversal",
                        text_path="../../../etc/passwd.json"),
        _voice_fragment(7, id="carried-absolute",
                        text_path="/structure/catena/text/carried-absolute.json"),
        _voice_fragment(8, id="carried-encoded",
                        text_path="structure/%2e%2e/carried-encoded.json"),
        _voice_fragment(9, id="carried-space", text_path="   "),
        # A directory, not a file: `trail`'s grammar is not `leaf`'s.
        _voice_fragment(10, id="carried-dir",
                        text_path="structure/catena/text/"),
    ],
    "leads": [], "blocked": [], "refusals": {},
})

# The reviewer's first vector: a well-formed directory of this data root that
# is not this route's. Every fragment id is readable, so V7 composed and
# fetched `structure/paragraphs/<id>.json` for each.
V8_WRONG_NAMESPACE_PREFIX = _fixture({
    "token": "Gen", "chapter": 1, "text_prefix": "structure/paragraphs/",
    "sources": {str(n): _voice_source(n) for n in range(1, 4)},
    "fragments": [
        _voice_fragment(1, id="same-stem-1"),
        _voice_fragment(2, id="same-stem-2"),
        _voice_fragment(3, id="same-stem-3"),
    ],
    "leads": [], "blocked": [], "refusals": {},
})

# The byte-exact question, asked of the prefix: the RIGHT namespace wrapped in
# whitespace was trimmed into validity, which is the page deciding what the
# record meant and then requesting it.
V8_PADDED_PREFIX = _fixture(dict(
    V8_WRONG_NAMESPACE_PREFIX, text_prefix="  structure/catena/text/  "))

# A text body PLANTED at the same-stem wrong-namespace address the reviewer's
# reproduction fetched. If the closure leaks, this is served, rendered, and
# caught by content as well as by the journal.
V8_PLANTED_TEXT = _fixture({
    "id": "same-stem-1",
    "text": "PLANTED WRONG-NAMESPACE BODY — not this route's text."})

# The reviewer's second vector and its family: carried paths whose tail looks
# like an identity of this corpus while the namespace is someone else's. Only
# the first fragment's path is inside `structure/catena/text/` byte-exactly.
V8_WRONG_NAMESPACE_CARRIED = _fixture({
    "token": "Gen", "chapter": 1,
    "sources": {str(n): _voice_source(n) for n in range(1, 11)},
    "fragments": [
        _voice_fragment(1, id="ns-valid",
                        text_path="structure/catena/text/ns-valid.json"),
        # THE V7 REPRODUCTION EXACTLY: same stem, under the Paragraphs text
        # directory, with no prefix to displace it.
        _voice_fragment(2, id="ns-paragraphs-text",
                        text_path="structure/paragraphs/text/ns-paragraphs-text.json"),
        _voice_fragment(3, id="ns-paragraphs",
                        text_path="structure/paragraphs/ns-paragraphs.json"),
        _voice_fragment(4, id="ns-parent",
                        text_path="structure/catena/ns-parent.json"),
        _voice_fragment(5, id="ns-root",
                        text_path="structure/ns-root.json"),
        _voice_fragment(6, id="ns-sibling",
                        text_path="douay-rheims/chapters/gen/ns-sibling.json"),
        _voice_fragment(7, id="ns-traversal-in",
                        text_path="../structure/catena/text/ns-traversal-in.json"),
        _voice_fragment(8, id="ns-absolute",
                        text_path="/structure/catena/text/ns-absolute.json"),
        # `structure/catena/textual/` is another namespace, not a longer
        # spelling of this one: the boundary is the closing slash.
        _voice_fragment(9, id="ns-boundary",
                        text_path="structure/catena/textual/ns-boundary.json"),
        # The RIGHT namespace, wrapped in whitespace. Trimmed into validity is
        # repair, and repair is the page deciding what the record meant.
        _voice_fragment(10, id="ns-padded",
                        text_path="  structure/catena/text/ns-padded.json  "),
    ],
    "leads": [], "blocked": [], "refusals": {},
})

V9_REFUSED_PREFIX_WITH_CARRIED = _fixture({
    "token": "Gen", "chapter": 1, "text_prefix": "structure/paragraphs/",
    "sources": {"1": _voice_source(1)},
    "fragments": [
        _voice_fragment(1, id="fallback-owned",
                        text_path="structure/catena/text/fallback-owned.json"),
    ],
    "leads": [], "blocked": [], "refusals": {},
})

# The RIGHT namespace wrapped in whitespace, beside the same valid carried
# path: a statement refused for needing repair is still a statement, and it
# opens no carried door either.
V9_PADDED_PREFIX_WITH_CARRIED = _fixture(dict(
    V9_REFUSED_PREFIX_WITH_CARRIED, text_prefix="  structure/catena/text/  "))

# The same fragment under NO prefix at all — the one state whose carried
# path may stand, so the closure is measured against the door it must not
# close.
V9_ABSENT_PREFIX_WITH_CARRIED = _fixture({
    key: value for key, value in V9_REFUSED_PREFIX_WITH_CARRIED.items()
    if key != "text_prefix"})

# A VALID prefix beside the same valid same-stem carried path: the prefix
# already determines text identity, so the carried address is never asked —
# and a planted body waits there to catch the page if it is.
V9_VALID_PREFIX_WITH_CARRIED = _fixture(dict(
    V9_REFUSED_PREFIX_WITH_CARRIED,
    text_prefix="structure/catena/text/deeper/"))

# The refused spine again, on Genesis 2, so a prewarmed or held chapter 1
# can walk into it: same carried path, same planted body, other chapter.
V9_REFUSED_PREFIX_GEN2 = _fixture({
    "token": "Gen", "chapter": 2, "text_prefix": "structure/paragraphs/",
    "sources": {"1": _voice_source(1)},
    "fragments": [
        _voice_fragment(1, id="fallback-owned",
                        text_path="structure/catena/text/fallback-owned.json",
                        extent={"token": "Gen", "first_chapter": 2,
                                "first_verse": 1, "last_chapter": 2,
                                "last_verse": 1}),
    ],
    "leads": [], "blocked": [], "refusals": {},
})

# The body PLANTED at the carried address: reachable through genuine absence
# and through nothing else. If refusal, repair, prewarming or late work ever
# serves it, content catches what the journal catches.
V9_PLANTED_FALLBACK = _fixture({
    "id": "fallback-owned",
    "text": "PLANTED FALLBACK BODY — reachable only through genuine absence."})

# What the VALID prefix composes for the same fragment, so the valid route
# stays a rendering route while the carried address goes unasked.
V9_COMPOSED_DEEPER = _fixture({
    "id": "fallback-owned",
    "text": "Composed from the stated prefix and the fragment's own id."})


# TWO ROWS, ONE ADDRESS. Both fragments carry the same own id, so both
# resolve the same carried address through genuine absence — and they are
# two different projected row objects standing at two different verses. A
# request owned by its path cannot tell them apart; a request owned by the
# row it came off can.
V14_SAME_PATH_SPINE = _fixture({
    "token": "Gen", "chapter": 1,
    "sources": {"1": _voice_source(1), "2": _voice_source(2)},
    "fragments": [
        _voice_fragment(1, id="fallback-owned", locator="first",
                        text_path="structure/catena/text/fallback-owned.json"),
        _voice_fragment(2, id="fallback-owned", locator="second", source="2",
                        text_path="structure/catena/text/fallback-owned.json",
                        extent={"token": "Gen", "first_chapter": 1,
                                "first_verse": 2, "last_chapter": 1,
                                "last_verse": 2}),
    ],
    "leads": [], "blocked": [], "refusals": {},
})

# THE SAME ADDRESS AGAIN, ON ANOTHER CHAPTER. A second chapter is a second
# projection: the request must stay with the projection and the row that
# initiated it, and must not collapse onto the address the two share.
V14_SAME_PATH_GEN2 = _fixture({
    "token": "Gen", "chapter": 2,
    "sources": {"1": _voice_source(1)},
    "fragments": [
        _voice_fragment(1, id="fallback-owned", locator="second-chapter",
                        text_path="structure/catena/text/fallback-owned.json",
                        extent={"token": "Gen", "first_chapter": 2,
                                "first_verse": 1, "last_chapter": 2,
                                "last_verse": 1}),
    ],
    "leads": [], "blocked": [], "refusals": {},
})

# ================================================================ V15 §§9-11
# TWO DISTINGUISHABLE ANSWERS AT ONE ADDRESS.
#
# The V14 review's decisive finding: the late proof planted ONE body at ONE
# path, so "B rendered the words it asked for" and "B rendered the words A
# asked for" were the same sentence, and the green oracle required the leak.
# Two documents served in turn at one address separate them, and nothing
# else can: a body is the only thing a reader sees, and a proof that reads
# only the journal proves only what the journal was told.
V15_BODY_A = _fixture({
    "id": "fallback-owned", "language": "la",
    "text": "PLANTED BODY A — the answer the row in projection A asked for."})

V15_BODY_B = _fixture({
    "id": "fallback-owned", "language": "la",
    "text": "PLANTED BODY B — the answer the row in projection B asked for."})


# A CHAPTER WHOSE SPINE IS A DOCUMENT AND NOT A SPINE, on two chapters, so a
# reader can walk from one to the other and back. The page substitutes a
# record of its own for a spine it cannot read; under V14 it minted a fresh
# literal every time it was asked, and a fresh record is a fresh authority.
V15_NOT_A_SPINE = ["not", "a", "spine"]


# ==========================================================================
# V7 §7 — an absence row about a work the record cannot name
#
# `absenceRows` deduplicated on `work_id` and read the author and the work
# afterwards, so a source stating neither took the row for that work — a blank
# `<li>` under a summary counting it as a work standing here — and the valid
# sibling carrying the same work id and both its names was skipped behind it.
V7_ABSENCE_SLOT_FIXTURE = _fixture({
    "token": "Gen", "chapter": 1, "text_prefix": "structure/catena/text/",
    "sources": {
        # The hollow source stands FIRST, which is what made it the winner.
        "1": {"work_id": "typed.work1", "language": "la", "voice": "original",
              "rights": "public-domain", "translators": [], "container": "",
              "edition": "Edition 1", "edition_published": "1900", "date": 301},
        "2": _voice_source(1),
    },
    "fragments": [_voice_fragment(1, source="1"), _voice_fragment(2, source="2")],
    "leads": [], "blocked": [], "refusals": {},
})

V7_ABSENCE_SLOT_INDEX = _fixture({"absences": {
    "typed.work1": [{"language": "en", "finding": "none-published",
                     "reason": "No English translation has been published."}],
}})

# The absence members themselves, hollow: a record naming no language is about
# nothing, and a scalar and a null are not records at all. None of them may
# make a row, take a slot, or enter a count.
V7_ABSENCE_MEMBER_INDEX = _fixture({"absences": {
    "typed.work1": [{}, None, 4, "not a record",
                    {"language": "en", "finding": "in-copyright",
                     "reason": "The only rendering is in copyright."}],
    "typed.work2": [{}, None, 9],
}})

# ==========================================================================
# V7 §8 — a refusal that states no locus
#
# "Boundary not established" is the strongest sentence this page says about a
# text it did not write. V6 required only a nonempty `note`, so a note filed
# under any chapter, carrying no recognized `kind`, established it.
V7_REFUSAL_FIXTURE = _fixture({
    "token": "Gen", "chapter": 2, "text_prefix": "structure/catena/text/",
    "sources": {"1": _voice_source(1)},
    "fragments": [_voice_fragment(1, id="refusal-sibling",
                                  extent={"token": "Gen", "first_chapter": 2,
                                          "first_verse": 1, "last_chapter": 2,
                                          "last_verse": 1})],
    "leads": [], "blocked": [],
    "refusals": {"douay-rheims": [
        # A note about ANOTHER chapter.
        {"chapter": 1, "verse": None, "kind": "displaced",
         "note": "a note about the chapter before this one"},
        # A note with no kind the projection ever recorded.
        {"chapter": 2, "verse": None, "note": "a note carrying no kind"},
        # A kind that is not one of the two.
        {"chapter": 2, "verse": None, "kind": "invented",
         "note": "a note carrying a kind this projection never wrote"},
        # A chapter that is not a number.
        {"chapter": "2", "verse": None, "kind": "displaced",
         "note": "a note whose chapter is text"},
        # Hollow, and a note that is only whitespace.
        {}, {"kind": "displaced", "chapter": 2, "note": "   "},
    ]},
})

# The same chapter with ONE well-formed record among the malformed ones, last,
# so a valid refusal is still found however the broken members are arranged.
V7_REFUSAL_VALID = _fixture(dict(
    V7_REFUSAL_FIXTURE,
    refusals={"douay-rheims": list(
        V7_REFUSAL_FIXTURE["refusals"]["douay-rheims"]) + [
            {"chapter": 2, "verse": None, "kind": "displaced",
             "note": "the numbering of this chapter is displaced in this edition"}]}))

# ==========================================================================
# V7 §10 — `partial`, and the rights prose it may license
#
# `partial` is prose or it is nothing: the generator writes it as a
# whitespace-collapsed string and omits it when empty. Every form below is a
# malformed value or a value detached from the one finding that can license
# it, and none may reach "Partly public domain — …".
V7_PARTIAL_INDEX = _fixture({"absences": {
    "typed.work1": [{"language": "en", "finding": "partial-public-domain",
                     "reason": "Some of it is out of copyright.",
                     "partial": {"offer": "a record, not prose"}}],
    "typed.work2": [{"language": "en", "finding": "partial-public-domain",
                     "reason": "Some of it is out of copyright.",
                     "partial": ["a", "list"]}],
    "typed.work3": [{"language": "en", "finding": "partial-public-domain",
                     "reason": "Some of it is out of copyright.",
                     "partial": 1893}],
    "typed.work4": [{"language": "en", "finding": "partial-public-domain",
                     "reason": "Some of it is out of copyright.",
                     "partial": True}],
    "typed.work5": [{"language": "en", "finding": "partial-public-domain",
                     "reason": "Some of it is out of copyright.",
                     "partial": None}],
}})

# A `partial` that IS prose, attached to a parent that cannot license it, and
# one attached to a contradiction — so the offer is refused by the parent's
# state rather than by its own type.
V7_PARTIAL_PARENT_INDEX = _fixture({"absences": {
    "typed.work1": [{"language": "en", "finding": "in-copyright",
                     "reason": "The only rendering is in copyright.",
                     "partial": "an offer beside a closed finding"}],
    "typed.work2": [{"language": "en", "partial": "an offer beside no finding"}],
    "typed.work3": [
        {"language": "en", "finding": "partial-public-domain",
         "reason": "Some of it is out of copyright.",
         "partial": "an offer on one side of a contradiction"},
        {"language": "en", "finding": "none-published",
         "reason": "No English translation has been published."}],
    "typed.work4": [{"language": "en", "finding": "partial-public-domain",
                     "reason": "Some of it is out of copyright.",
                     "partial": "the offer that is genuinely licensed"}],
    "typed.work5": [{"language": "en", "finding": "not-surveyed",
                     "partial": "an offer beside an admission"}],
}})

# `held` is not a list at all: V6 read it as this index holding nothing in any
# book, and said `Nothing held here` of every chapter.
V7_HELD_NOT_A_LIST = _broken_index(held={"Gen": [1]})

# `held` is a list whose one member cannot say which book it is about. It might
# have been this one, so no emptiness may be drawn from the list carrying it.
V7_HELD_UNREADABLE_MEMBER = _broken_index(held=[{"path": "structure/catena/01-gen/",
                                                "present": [1]}])

# A digit width nobody can read composed the WRONG path and reported the 404
# it caused as a broken record — a real request against a file that cannot be.
V7_HELD_BAD_DIGITS = _broken_index(chapter_digits={"width": 3})

# A canon that states one book readably and one not. The readable book still
# serves; what the incomplete list may not do is prove a token is outside it.
V7_PARTIAL_CANON = _broken_index(canon=[
    {"token": "Gen", "name": "Genesis", "chapters": 50,
     "testament": "old", "path": "01-gen"},
    {"name": "A book whose token nobody can read", "chapters": 12},
])

# A voices list carrying a member outside the published route grammar. It is
# not a key this page could ever match an address against, so the list is not
# ground for saying an address names a voice this corpus does not hold.
V7_PARTIAL_VOICES = _broken_index(voices=["original", {"key": "translation:en"}])

# The paragraph LAYER root, unreadable. `bag()` made it `{}`, no path was
# composed, and no path composed was printed as this edition opening no
# paragraph here.
V7_PARAGRAPH_ROOT_SCALAR = "not a paragraph index"

# The paragraph file for ONE chapter, unreadable in three ways.
V7_PARAGRAPH_FILE_SCALAR = "not a paragraph file"

V7_PARAGRAPH_FILE_BREAKS = _fixture({"token": "Gen", "chapter": 1,
                                     "edition": "douay-rheims",
                                     "breaks": "not a break record"})

# A verses container that is a LIST. `loadChapter` admits it — `typeof [] ===
# "object"` — so the page received `{ok: true}` and then reported a chapter of
# Scripture as carrying no verses.
V7_VERSES_LIST = {"book": "Gen", "chapter": 1,
                  "verses": ["In principio", "Terra autem erat inanis"]}

# And one that is a record with keys the page cannot read: genuinely
# unreadable, and already distinguished — pinned here so the two answers stay
# apart under V7's reading.
V7_VERSES_UNREADABLE = {"book": "Gen", "chapter": 1,
                        "verses": {"first": "In principio", "01": "padded"}}

# V6 §9 — one verse, written more than one way. `^[0-9]+$` admitted `"01"`
# beside `"1"` and `Number()` folded them together, so verse 1 rendered twice.
V6_PADDED_VERSES = _fixture({
    "book": "Gen", "chapter": 1,
    "verses": {
        "1": "The first verse, sound.",
        "2": "The second verse, sound.",
        "01": "A padded encoding of verse one.",
        "001": "A twice-padded encoding of verse one.",
        "0002": "A padded encoding of verse two.",
        # A padded key with NO canonical sibling: it is not a third verse
        # arriving under an unusual name, it is a key this chapter never wrote.
        "03": "A padded verse three, with no canonical sibling.",
    },
})

# The remaining verse identities, none of which numbers a verse.
V6_UNSAFE_VERSES = _fixture({
    "book": "Gen", "chapter": 1,
    "verses": {
        "1": "The only verse this chapter numbers.",
        "0": "Verse zero.",
        "-2": "A negative verse.",
        "1.5": "A fractional verse.",
        "1e3": "An exponent.",
        " 4 ": "A verse with whitespace in its number.",
        "": "A verse with no number at all.",
        "../5": "A verse whose number is a path.",
        "true": "A verse whose number is a flag.",
    },
})

# V6 §7 — the SAME finding set, listed two ways. The review proved selection
# was first-match, so these two scenarios rendered different rights claims
# about the same works.
_CLOSED_ROW = {"language": "en", "finding": "none-published",
               "reason": "No English translation has been published."}

_PARTIAL_ROW = {"language": "en", "finding": "partial-public-domain",
                "reason": "Only part of it is out of copyright.",
                "partial": "the 1893 selection"}

_UNSURVEYED_ROW = {"language": "en", "finding": "not-surveyed", "reason": ""}

_MALFORMED_ROW = {"language": "en", "finding": {"kind": "in-copyright"},
                  "reason": "A reason standing beside an unreadable finding."}

_UNKNOWN_ROW = {"language": "en", "finding": "no-such-finding",
                "reason": "A finding this project does not define."}

def _finding_order(flip):
    """Every required §7 permutation, in one order or the other."""
    def pair(first, second):
        return [second, first] if flip else [first, second]
    return _fixture({"absences": {
        # a valid absence beside a malformed record
        "typed.work1": pair(_CLOSED_ROW, _MALFORMED_ROW),
        # a valid partial beside a malformed record
        "typed.work2": pair(_PARTIAL_ROW, _MALFORMED_ROW),
        # a valid unsurveyed beside a malformed record
        "typed.work3": pair(_UNSURVEYED_ROW, _MALFORMED_ROW),
        # TWO valid typed findings that say different things. Neither may be
        # chosen over the other by position, and the harsher may not be
        # chosen at all: the record contradicts itself and the page says so.
        "typed.work4": pair(_CLOSED_ROW, _PARTIAL_ROW),
        # an unknown finding beside a valid typed one
        "typed.work5": pair(_UNKNOWN_ROW, _CLOSED_ROW),
    }})

# V6 §8 — `partial` detached from any finding that could license it.
V6_STRAY_PARTIAL_INDEX = _fixture({"absences": {
    "typed.work1": [{"language": "en", "finding": "not-surveyed",
                     "partial": "a stray offer beside an admission"}],
    "typed.work2": [{"language": "en", "finding": "no-such-finding",
                     "partial": "a stray offer beside an unknown finding"}],
    "typed.work3": [{"language": "en",
                     "partial": "a stray offer beside no finding at all"}],
    "typed.work4": [_PARTIAL_ROW],
    "typed.work5": [{"language": "en", "finding": "in-copyright",
                     "reason": "A living author's rendering.",
                     "partial": "a stray offer beside a closed finding"}],
}})

# V6 §6 — a malformed HELD record standing before the valid one, and after it.
# `find` stopped at the first and made the whole book unreadable.
def _held_order(flip):
    broken = {"token": "Gen", "path": "../../escape/", "present": [1]}
    sound_ = {"token": "Gen", "name": "Genesis", "chapters": 50, "fragments": 1,
              "path": "structure/catena/01-gen/", "present": [1],
              "languages": ["la"]}
    return _broken_index(held=[sound_, broken] if flip else [broken, sound_])

# V6 §6 — the required mixed collection with the malformed members MOVED. The
# same set of members in a different order must produce the same page.
V6_MIXED_REORDERED = _fixture({
    "token": "Gen", "chapter": 1, "text_prefix": "structure/catena/text/",
    "sources": {
        "1": _voice_source(1, author="First Author", work="First Work"),
        "5": _voice_source(5, author="Last Author", work="Last Work"),
    },
    "fragments": [
        None,
        _voice_fragment(1, id="mixed-first"),
        7,
        _voice_fragment(2, id={"not": "an id"}, source="1"),
        _voice_fragment(5, id="mixed-last"),
    ],
    "leads": [
        13,
        {"author": "Lead One", "title": "Lead Work One", "date": "500"},
        None,
        {"author": "Lead Two", "title": "Lead Work Two", "date": "600"},
        {"author": {"n": 1}, "title": ["x"], "date": {}},
    ],
    "blocked": [
        {"author": 5, "work": [], "reason": {}},
        None,
        {"author": "Blocked One", "work": "Blocked Work One", "reason": "rights"},
        21,
        {"author": "Blocked Two", "work": "Blocked Work Two", "reason": "rights"},
    ],
    # The valid refusal record LAST, behind three that state nothing.
    "refusals": {"douay-rheims": [
        {}, {"note": {"broken": True}}, {"kind": "displaced"},
        {"chapter": 1, "verse": None, "kind": "displaced",
         "note": "the numbering of this chapter is displaced in this edition"},
    ]},
})

# The same chapter whose refusal list holds only records that state nothing.
# `{}` satisfied the record shape and manufactured "Boundary not established"
# — a claim about Scripture's own numbering, made by an empty object.
V6_EMPTY_REFUSAL = _fixture(dict(
    V6_MIXED_REORDERED,
    refusals={"douay-rheims": [{}, {"note": "   "}, {"kind": "displaced"}]}))

# The replay plan: only the scenarios the curated classes read.
# Verse-shape fixtures intentionally replace the whole chapter with one or two
# readable verses. Their projection must describe that fixture, independently
# of the real Genesis chapter's finite 1-31 extent.
GENESIS_FIXTURE_PROJECTION = {
    "schema": "triptych-catena-scripture/v1", "token": "Gen",
    "chapters": {"1": {"token": "Gen", "numbering": "vulgate", "unresolved": None,
        "links": {"*": "identity"},
        "loci": {"vulgate": [{"chapter": 1, "first": None, "last": None}]}}},
}

def _search_files(search_ids: list[str] | None = None) -> dict:
    """A search index as the generator makes it, over a few of Genesis 1's own passages."""
    ids = SEARCH_IDS if search_ids is None else search_ids
    library = Library()
    for n, one in enumerate(ids):
        library.add(one, f"The firmament divided the waters, {'and again ' * n}as it is written.",
                    book="Gen", verse=n + 1, kind="human" if n % 2 else "machine")
    base = library.index().data
    return {path.relative_to(base).as_posix(): _gzip_packs.read_json_or_gz(path)
            for part in ("search", "parts")
            for path in sorted((base / "structure/catena" / part).rglob("*.json*"))}


def _minimal_search_files(passage_id: str) -> dict:
    """Minimal pure-Python search index over one passage (no deflate pack write needed)."""
    total_places = 6
    bits = _catena_search.pack_places([1], total_places)
    return {
        "structure/catena/search/index.json": {
            "schema": "triptych-catena-search/v1",
            "documents": 1,
            "places": total_places,
            "document_run": 100,
            "function_words": ["the"],
            "words": ["firmament"],
        },
        "structure/catena/search/documents.json.gz": {
            "steps": [total_places],
            "length": "!",
            "again": [],
            "elsewhere": {},
            "sources": [["basil", "Basil, Saint", "Homilies", 370, "en", "human"]],
            "people": {"basil": "Basil, Saint"},
            "books": [["Gen", "Genesis", "old"]],
            "source": [0, 1],
            "book": ["Gen", 1],
            "relation": ["direct", 1],
        },
        "structure/catena/search/documents/00.json.gz": {
            "id": [passage_id],
            "part": ["01-gen/001-1", 1],
            "extent": [[1, 1, 2]],
            "more": [[]],
        },
        "structure/catena/search/words/000.json.gz": {
            "words": "firmament",
            "counts": [1],
            "places": _catena_search.letters(bits),
        },
        "structure/catena/parts/01-gen/001-1.json.gz": {
            passage_id: {"id": passage_id, "text": "The firmament divided the waters above."},
        },
    }


_SEARCH_FILES_LAZY = object()

_LAZY_FIXTURES = frozenset({
    "SEVERIAN_EDITION", "SEVERIAN_BASIS", "SOLE_AUTHOR_FIXTURE",
    "GEN1_SPINE", "GEN1_TOTAL", "GEN1_EN", "GEN1_LA", "GEN1_LEADS",
    "GEN2_SPINE", "GEN2_TOTAL", "GEN3_SPINE", "GEN3_TOTAL",
    "GEN36_SPINE", "GEN42_SPINE", "GEN42_TOTAL",
    "_VOICE_EMPTY_LIVE", "VOICE_EMPTY_FIXTURE", "VOICE_EMPTY_SPINE", "VOICE_EMPTY_TOTAL",
    "_LIVE_INDEX", "NOTHING_HELD_INDEX",
    "ACQUISITION_ONLY_FIXTURE", "ACQUISITION_ONLY_LEADS",
    "SEARCH_IDS", "SEARCH_FILES", "SCENARIOS",
})

_FIXTURES_LOADED = False


def _ensure_fixtures() -> dict[str, object]:
    """Load browser-data-backed fixtures lazily rather than at module import time."""
    global _FIXTURES_LOADED
    if _FIXTURES_LOADED:
        return globals()
    severian_edition = _source_edition(
        "structure/sources/editions/severian-of-gabala/"
        "in-cosmogoniam-homiliae/2018-pta-grc1-2018.json")
    severian_basis = next(
        artifact["rights_basis"] for artifact in severian_edition["artifacts"]
        if ".homilia-1-greek-text-" in artifact["id"])
    sole_author = dict(_catena_spine("structure/catena/01-gen/042.json"))
    sole_author["_fixture"] = "Synthetic sole-author recovery; not corpus evidence"
    sole_author["fragments"] = [one for one in sole_author["fragments"]
        if sole_author["sources"][one["source"]]["author"] == "Haimo of Auxerre"]

    gen1_spine = _catena_spine("structure/catena/01-gen/001.json")
    gen2_spine = _catena_spine("structure/catena/01-gen/002.json")
    gen3_spine = _catena_spine("structure/catena/01-gen/003.json")
    gen36_spine = _catena_spine("structure/catena/01-gen/036.json")
    gen42_spine = _catena_spine("structure/catena/01-gen/042.json")

    voice_empty_live = _catena_spine(VOICE_EMPTY_PATH)
    voice_empty_fixture = dict(
        voice_empty_live,
        _fixture="Synthetic voice-empty chapter; not corpus evidence",
        sources={
            key: src for key, src in voice_empty_live["sources"].items()
            if src.get("voice") != "translation"
        },
        fragments=[
            f for f in voice_empty_live["fragments"]
            if voice_empty_live["sources"][f["source"]].get("voice") != "translation"
        ],
    )
    live_index = {
        k: v for k, v in _catena_spine("structure/catena/index.json").items()
        if k not in ("chapter_packs", "text_parts")
    }
    nothing_held_index = dict(
        live_index,
        held=[
            (
                dict(
                    book,
                    present=[ch for ch in book["present"] if ch != 37],
                    commentary_chapters=[
                        c for c in book.get("commentary_chapters", [])
                        if c.get("chapter") != 37
                    ],
                )
                if book.get("token") == "Ex" else book
            )
            for book in live_index["held"]
        ],
    )
    acquisition_only_fixture = dict(
        _catena_spine(ACQUISITION_ONLY_PATH),
        _fixture="Synthetic acquisition-only chapter; not corpus evidence",
        fragments=[],
    )
    search_ids = [one[0]["id"] for one in _passages(gen1_spine) if one[0]["extent"]["first_chapter"] == 1][:14]

    globals().update({
        "SEVERIAN_EDITION": severian_edition,
        "SEVERIAN_BASIS": severian_basis,
        "SOLE_AUTHOR_FIXTURE": sole_author,
        "GEN1_SPINE": gen1_spine,
        "GEN1_TOTAL": len(_passages(gen1_spine)),
        "GEN1_EN": len(_passages(gen1_spine, "translation", "en")),
        "GEN1_LA": len(_passages(gen1_spine, "translation", "la")),
        "GEN1_LEADS": len(gen1_spine["leads"]),
        "GEN2_SPINE": gen2_spine,
        "GEN2_TOTAL": len(_passages(gen2_spine)),
        "GEN3_SPINE": gen3_spine,
        "GEN3_TOTAL": len(_passages(gen3_spine)),
        "GEN36_SPINE": gen36_spine,
        "GEN42_SPINE": gen42_spine,
        "GEN42_TOTAL": len(_passages(gen42_spine)),
        "_VOICE_EMPTY_LIVE": voice_empty_live,
        "VOICE_EMPTY_FIXTURE": voice_empty_fixture,
        "VOICE_EMPTY_SPINE": voice_empty_fixture,
        "VOICE_EMPTY_TOTAL": len(_passages(voice_empty_fixture)),
        "_LIVE_INDEX": live_index,
        "NOTHING_HELD_INDEX": nothing_held_index,
        "ACQUISITION_ONLY_FIXTURE": acquisition_only_fixture,
        "ACQUISITION_ONLY_LEADS": len(acquisition_only_fixture["leads"]),
        "SEARCH_IDS": search_ids,
    })
    globals()["SEARCH_FILES"] = _search_files(search_ids) if importlib.util.find_spec("deflate") else _SEARCH_FILES_LAZY
    globals()["SCENARIOS"] = _build_scenarios()
    _FIXTURES_LOADED = True
    return globals()


def __getattr__(name: str):
    if name in _LAZY_FIXTURES:
        value = _ensure_fixtures()[name]
        if name == "SEARCH_FILES" and value is _SEARCH_FILES_LAZY:
            value = _search_files(globals()["SEARCH_IDS"])
            globals()["SEARCH_FILES"] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

def _reading_chapter() -> dict:
    """Genesis 1 as a chapter file, small enough to say in full what the page must show.

    SYNTHETIC. One homily in Greek with a human and a machine English; a long
    run of notes by one author; a passage in passing; one on the whole book;
    one with no year established.
    """
    def source(author, work, number, **over):
        return {"author": author, "work": work, "work_id": "reading." + work.split()[0].lower(), "language": "la",
                "voice": "original", "date": number, "edition": "Edition of " + work, "rights": "public-domain",
                "translators": [], "review": "verified", **over}

    def passage(name, number, verses, **over):
        first, last = verses
        return {"id": "reading." + name, "source": number, "locator": over.pop("locator", ""), "text_words": 40,
                "extent": {"token": "Gen", "first_chapter": 1, "first_verse": first, "last_chapter": 1, "last_verse": last},
                **over}

    whole = [{"passage_id": "reading.homily-human", "coverage": "whole"},
             {"passage_id": "reading.homily-machine", "coverage": "whole"}]
    return {
        "book": "Gen", "chapter": 1, "text_prefix": "structure/catena/text/",
        "sources": {
            "greek": source("Basil, Saint", "Homilies", 370, language="grc", date_text="ca. 370-379"),
            "human": source("Basil, Saint", "Homilies", 370, voice="translation", language="en", date_text="ca. 370-379",
                            translators=["Blomfield Jackson"], translation_kind="human"),
            "machine": source("Basil, Saint", "Homilies", 370, voice="translation", language="en", date_text="ca. 370-379",
                              translators=["Claude"], translation_kind="machine"),
            "notes": source("Bede", "Notes", 720, date_text="370/378"),
            "letter": source("Isidore", "Letter", 450, date_text="saec. V",
                             standing_note="He wrote this before his condemnation.", quality_note="Printed from one damaged copy."),
            "preface": source("Jerome", "Preface", 398),
            "undated": source("Anonymous", "Catena", None, voice="translation", language="en", translation_kind="machine",
                              translators=["Claude"], composition_date_status="unestablished", first_published="1614",
                              quality_note="The Latin published with this translation is not shown.",
                              composition_date_basis="The manuscripts do not agree."),
        },
        "fragments": [
            passage("homily-greek", "greek", (1, 2), english_versions=whole, opening="Ἐν ἀρχῇ ἐποίησεν ὁ Θεός."),
            passage("homily-human", "human", (1, 2), opening="It is right that any one beginning to narrate " + "the formation of the world " * 9),
            passage("homily-machine", "machine", (1, 2), opening="In the beginning God made."),
            *(passage(f"note-{n}", "notes", (n % 31 + 1, n % 31 + 1), locator=str(n), opening=f"Note {n}.") for n in range(90)),
            passage("letter", "letter", (3, 3), relation="passing", opening="As it is written."),
            passage("preface", "preface", (1, 31), relation="bookwide", opening="The book of Genesis."),
            passage("undated", "undated", (1, 5), opening="Of the first day."),
        ],
        "leads": [], "blocked": [], "refusals": {},
    }


#: What each of those passages says when it is opened.
READING_FILES = {"structure/catena/01-gen/001.json": _fixture(_reading_chapter()), **{
    f"structure/catena/text/reading.{name}.json": _fixture({"id": "reading." + name, "text": said}) for name, said in {
        "homily-greek": "Ἐν ἀρχῇ ἐποίησεν ὁ Θεός.", "homily-human": "It is right that any one beginning.",
        "homily-machine": "In the beginning God made.", "note-31": "Note 31, in full.", "note-0": "Note 0, in full.",
        "letter": "As it is written.", "undated": "Of the first day."}.items()}}
READ1 = "#book=Gen&chapter=1&bible=douay-rheims"


def _withdrawn(table) -> dict:
    """The same chapter, with this for its table of withdrawn translations."""
    return {**READING_FILES, "structure/catena/01-gen/001.json": _fixture({**_reading_chapter(), "withdrawn": table})}


WITHDRAWN = {"passage_id": "reading.homily-wrong", "replaced_by": "reading.homily-machine",
             "reason": "Withdrawn because it reverses the meaning: God made heaven first."}
AT_WITHDRAWN = "&at=reading.homily-wrong"
#: Tables that replace nothing: no list, no records, and records that leave one of the three out or name no passage.
WITHDRAWN_BROKEN = ("reading.homily-machine", {"0": WITHDRAWN}, [None, "x", [WITHDRAWN], {}],
                    [{**WITHDRAWN, "reason": " "}, {**WITHDRAWN, "replaced_by": "../x"}, {**WITHDRAWN, "passage_id": ["reading.homily-wrong"]}],
                    [{**WITHDRAWN, "replaced_by": "reading.not-held"}])



def _excerpt_chapter() -> dict:
    """Two Latin sections; one English version of the first alone, reaching a verse
    further, and one that covers part of both; one English passage with no original here."""
    def source(language, voice, **over):
        return {"author": "Cornelius a Lapide", "person": "lapide", "work": "On Genesis", "work_id": "work.lapide",
                "voice": voice, "language": language, "date": 1625, "rights": "public-domain", "edition": "Edition of 1625",
                "translators": [], "review": "verified", **over}

    def passage(name, number, first, last, *links):
        return {"id": "excerpt." + name, "source": number, "locator": "", "text_words": 40, "opening": name + ".",
                "extent": {"token": "Gen", "first_chapter": 1, "first_verse": first, "last_chapter": 1, "last_verse": last},
                **({"english_versions": [{"passage_id": "excerpt." + one, "coverage": how} for one, how in links]} if links else {})}

    return {
        "book": "Gen", "chapter": 1, "text_prefix": "structure/catena/text/",
        "sources": {
            "latin": source("la", "original"),
            "machine": source("en", "translation", translators=["Claude"], translation_kind="machine"),
            "human": source("en", "translation", translators=["A. Mossman"], translation_kind="human"),
        },
        "fragments": [
            passage("first", "latin", 1, 2, ("whole", "whole"), ("part", "excerpt")),
            passage("second", "latin", 4, 4, ("part", "excerpt")),
            passage("whole", "machine", 1, 3),
            passage("part", "human", 2, 4),
            passage("alone", "human", 9, 9),
        ],
        "leads": [], "blocked": [], "refusals": {},
    }


EXCERPT_FILES = {"structure/catena/01-gen/001.json": _fixture(_excerpt_chapter()), **{
    f"structure/catena/text/excerpt.{name}.json": _fixture({"id": "excerpt." + name, "text": "The words of " + name + "."})
    for name in ("first", "second", "whole", "part", "alone")}}

#: A chapter whose only human translation is into Latin.
LATIN_ONLY = _excerpt_chapter()
LATIN_ONLY["sources"]["human"]["language"] = "la"
LATIN_ONLY["fragments"] = LATIN_ONLY["fragments"][2:]

#: Augustine writes on Genesis 1 and not in the sole-author Genesis 42.
AUGUSTINE = "augustine"

def _build_scenarios() -> list[dict]:
    return [
    {"name": "projected-miserere", "hash": "#book=Ps&chapter=50&bible=king-james-version",
     "files": {"king-james-version/chapters/Ps/51.json": json.loads(
         (ROOT / "src/sources/bibles/king-james-version/chapters/Ps/51.json").read_text())}},
    {"name": "projected-psalm-9", "hash": "#book=Ps&chapter=9&bible=king-james-version",
     "files": {f"king-james-version/chapters/Ps/{chapter}.json": json.loads(
         (ROOT / f"src/sources/bibles/king-james-version/chapters/Ps/{chapter}.json").read_text())
         for chapter in (9, 10)}},
    {"name": "projected-daniel-13", "hash": "#book=Dan&chapter=13&bible=king-james-version",
     "files": {f"king-james-version/chapters/{token}/1.json": json.loads(
         (ROOT / f"src/sources/bibles/king-james-version/chapters/{token}/1.json").read_text())
         for token in ("Sus", "Bel")}},
    {"name": "projected-esther-refusal",
     "hash": "#book=Esth&chapter=1&bible=catholic-public-domain-version"},
    {"name": "default", "hash": GEN1,
     "steps": [{"do": "openFirstFragment", "label": "opened"}]},
    {"name": "voice-held", "hash": GEN1 + "&voice=translation:en"},
    # THE V3 DEFECT, pinned as its correction. Greek stands in this corpus
    # only as `original:grc`; there are zero Greek translations. A language
    # inventory cannot tell those apart, so V3 read "Genesis holds Greek" and
    # offered a Greek translation nobody has. The exact key is unsupported.
    {"name": "unsupported-voice-greek", "hash": GEN1 + "&voice=translation:grc"},
    # Well formed, and in a language the corpus holds NOTHING in. `zz` is
    # unassigned; `de` is a real ISO code this project has never held a
    # fragment in. Grammar admits both; support must admit neither.
    {"name": "unsupported-voice", "hash": GEN1 + "&voice=translation:zz"},
    # The second supported translation, so "supported" is not a synonym for
    # English: `translation:la` is one source entry in the whole corpus.
    {"name": "voice-latin", "hash": GEN1 + "&voice=translation:la"},
    # Well formed by shape but naming NO language, and one carrying a second
    # delimiter: both are malformed, and must not reach the support question.
    {"name": "voice-empty-language", "hash": GEN1 + "&voice=translation:"},
    {"name": "voice-extra-delimiter", "hash": GEN1 + "&voice=translation:en:extra"},
    # The refused Greek key over a live document, and back again: the refusal
    # must not strand the page or lose the reader's supported voice.
    {"name": "unsupported-greek-change", "hash": GEN1 + "&voice=translation:en",
     "steps": [{"do": "hash", "value": GEN1 + "&voice=translation:grc",
                "label": "greek"},
               {"do": "hash", "value": GEN1 + "&voice=translation:en",
                "label": "supported-again"}]},
    # Every remaining typed sink at once, under a supported translation so the
    # absence view renders beside the chapter.
    {"name": "malformed-structure", "hash": GEN1 + "&voice=translation:en",
     "files": {"structure/catena/01-gen/001.json": MALFORMED_STRUCTURE_FIXTURE},
     "patch": {"structure/catena/index.json": MALFORMED_ABSENCES}},
    # Case is part of the closed grammar, so an upper-case code is MALFORMED
    # and not merely unsupported: the two refusals must not collapse.
    {"name": "invalid-voice-upper", "hash": GEN1 + "&voice=translation:EN"},
    {"name": "unsupported-voice-real-code", "hash": GEN1 + "&voice=translation:de"},
    # Supported -> unsupported -> supported over a live document: the refusal
    # must not strand the page in the error state or lose the reader's voice.
    {"name": "unsupported-voice-change", "hash": GEN1 + "&voice=translation:en",
     "steps": [{"do": "hash", "value": GEN1 + "&voice=translation:zz",
                "label": "unsupported"},
               {"do": "hash", "value": GEN1 + "&voice=translation:en",
                "label": "supported-again"}]},
    # Synthetic voice-empty chapter: real Exodus 39 original-Latin fragments
    # only, with no English translation, so finding 8 stays tested after Wave 10.
    {"name": "voice-empty-chapter", "hash": VOICE_EMPTY_HASH,
     "files": {VOICE_EMPTY_PATH: VOICE_EMPTY_FIXTURE}},
    {"name": "numbering-refusal", "hash": "#book=Ps&chapter=13&bible=king-james-version"},
    {"name": "acquisition-only", "hash": ACQUISITION_ONLY_HASH,
     "files": {ACQUISITION_ONLY_PATH: ACQUISITION_ONLY_FIXTURE}},
    # Synthetic nothing-held chapter: Exodus 37 removed from `present` so
    # plain-absence rendering stays tested after 1,334/1,334 coverage.
    {"name": "nothing-held", "hash": "#book=Ex&chapter=37&bible=douay-rheims",
     "files": {"structure/catena/index.json": NOTHING_HELD_INDEX}},
    {"name": "narrow", "hash": GEN1, "narrow": True},
    {"name": "one-commentator", "hash": GEN42},
    {"name": "sole-author-fixture", "hash": GEN42,
     "files": {"structure/catena/01-gen/042.json": SOLE_AUTHOR_FIXTURE}},
    {"name": "held-unrenderable", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": BLOCKED_FIXTURE}},
    # The real licensed source: five Genesis 1 Severian/PTA fragments under rights
    # "licensed", their attribution carried today in edition_published.
    {"name": "severian-open", "hash": GEN1,
     "steps": [{"do": "openFragmentOf", "id": SEVERIAN_GREEK_PREFIX + "homilia-1"},
               {"do": "press", "label_of": "Greek", "last": True, "label": "opened"}]},
    {"name": "synthetic-licence", "hash": GEN1,
     "files": {
         "structure/catena/01-gen/001.json": LICENCE_FIXTURE,
         # The first source's payload carries a SECOND acknowledgement: the
         # one canonical channel must render exactly one block, the spine's.
         "structure/catena/text/synthetic-ack.json":
             {"id": "synthetic-ack", "text": "Synthetic words one.",
              "acknowledgement": "Payload duplicate that must not render twice."},
         "structure/catena/text/synthetic-late.json":
             {"id": "synthetic-late", "text": "Late words.",
              "acknowledgement": "Text-file licence note, CC BY-SA 4.0."},
         **{f"structure/catena/text/{one}.json": {"id": one, "text": "Synthetic words."}
            for one in ("synthetic-ack-only", "synthetic-malformed")},
     },
     "steps": [
         {"do": "openFragmentOf", "author": "Synthetic Author", "label": "first-open"},
         {"do": "openFragmentOf", "author": "Second Author", "label": "second-open"},
         {"do": "openFragmentOf", "author": "Third Author"},
         {"do": "openFragmentOf", "author": "Fourth Author", "label": "all-open"},
     ]},
    # The same blocked row standing BESIDE held fragments: one typed truth
    # counts both and contradicts neither.
    {"name": "blocked-with-held", "hash": GEN1,
     "patch": {"structure/catena/01-gen/001.json":
               {"blocked": BLOCKED_FIXTURE["blocked"]}}},
    # An expected spine 404 with a voice cited: the integrity state may not
    # manufacture a "none here" option or a "none in" tally clause.
    {"name": "integrity-404-voice", "hash": GEN1 + "&voice=translation:en",
     "files": {"structure/catena/01-gen/001.json": None}},
    # Read all five real Severian Gen 1 fragments lazily. Their generated text
    # files supply the central licence notice; no scenario injects a notice.
    {"name": "severian-projected", "hash": GEN1,
     "steps": [
         step for index in range(5) for step in (
             {"do": "openFragmentOf", "id": SEVERIAN_GREEK_PREFIX + f"homilia-{index + 1}"},
             {"do": "press", "label_of": "Greek", "last": True,
              "label": "opened" if index == 0 else "all-opened"})
     ]},
    {"name": "severian-english", "hash": GEN1 + "&voice=translation:en",
     "steps": [{"do": "openFragmentOf", "id": SEVERIAN_ENGLISH_ID, "label": "opened"}]},
    # An expected spine that 404s: an integrity error, never "nothing held".
    {"name": "integrity-404", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": None}},
    # Fail-closed typed validation, one scenario per key, cold load.
    {"name": "invalid-book", "hash": "#book=Foo&chapter=1&bible=douay-rheims"},
    {"name": "invalid-chapter", "hash": "#book=Gen&chapter=99&bible=douay-rheims"},
    {"name": "invalid-bible", "hash": "#book=Gen&chapter=1&bible=nope"},
    {"name": "invalid-voice", "hash": GEN1 + "&voice=klingon"},
    {"name": "invalid-voice-colon", "hash": GEN1 + "&voice=translation:"},
    # `original:x` parses to an original VOICE without being the literal key;
    # honouring it self-contradicted (an "original — none here" option beside
    # the held original). The whole key must be sound.
    {"name": "invalid-voice-original-lang", "hash": GEN1 + "&voice=original:x"},
    # An out-of-range chapter with no book cited: ranged against the default.
    {"name": "chapter-only-cold", "hash": "#chapter=999"},
    # The same arriving by hashchange: ranged against the book the ADDRESS
    # resolves to (the default), exactly as it is cold — never the book the
    # reader happened to be on.
    {"name": "chapter-only-change", "hash": "#book=Ex&chapter=3&bible=douay-rheims",
     "steps": [{"do": "hash", "value": "#chapter=999", "label": "broken"}]},
    # Structural grammar: duplicate recognized keys — identical or
    # contradictory — and chapter values off the closed numeral grammar.
    {"name": "duplicate-key-identical",
     "hash": "#book=Gen&book=Gen&chapter=1&bible=douay-rheims"},
    {"name": "duplicate-key-conflicting",
     "hash": "#book=Gen&chapter=1&bible=douay-rheims&book=Foo"},
    # A malformed percent sequence stays literal in URLSearchParams and must
    # fail the closed value grammar rather than pass through.
    {"name": "malformed-encoding", "hash": "#book=G%ZZen&chapter=1&bible=douay-rheims"},
    {"name": "invalid-voice-suffix", "hash": GEN1 + "&voice=translation:en:extra"},
    {"name": "invalid-voice-space", "hash": GEN1 + "&voice=translation:%20en"},
    {"name": "chapter-zero", "hash": "#book=Gen&chapter=0&bible=douay-rheims"},
    {"name": "chapter-negative", "hash": "#book=Gen&chapter=-1&bible=douay-rheims"},
    {"name": "chapter-nonnumeric", "hash": "#book=Gen&chapter=two&bible=douay-rheims"},
    # History independence: the same invalid address arriving over a live
    # valid page, and bounced through Back/Forward, must render the page the
    # cold arrival renders.
    {"name": "invalid-after-navigation", "hash": GEN2,
     "steps": [{"do": "hash", "value": "#book=Gen&chapter=99&bible=douay-rheims",
                "label": "broken"}]},
    {"name": "invalid-back-forward", "hash": GEN1,
     "steps": [
         {"do": "hash", "value": "#book=Foo&chapter=1&bible=douay-rheims", "label": "broken"},
         {"do": "hash", "value": GEN1, "label": "back"},
         {"do": "hash", "value": "#book=Foo&chapter=1&bible=douay-rheims", "label": "forward"},
     ]},
    # Recovery with focus: the reader stands ON the recovery link (keyboard),
    # follows it, and must not be stranded when the link is rebuilt away.
    {"name": "keyboard-recovery", "hash": "#book=Foo&chapter=1&bible=douay-rheims",
     "steps": [{"do": "recoverByLink", "label": "recovered"}]},
    {"name": "control-recovery", "hash": "#book=Foo&chapter=1&bible=douay-rheims",
     "steps": [{"do": "selectChapter", "value": "2", "label": "recovered"}]},
    # Bootstrap failures: no permanent "Loading…", a truthful failure state.
    {"name": "bootstrap-failure", "hash": GEN1,
     "files": {"structure/catena/index.json": None}},
    {"name": "bootstrap-bibles-failure", "hash": GEN1,
     "files": {"bibles.json": None}},
    {"name": "bootstrap-retried", "hash": GEN1, "defer": ["structure/catena/index.json"],
     "steps": [
         {"do": "release", "path": "structure/catena/index.json", "outcome": "fail", "label": "failed"},
         {"do": "press", "label_of": "Try again"},
         {"do": "release", "path": "structure/catena/index.json", "label": "loaded"},
     ]},
    # Async transactions, on deferred requests. A = Gen 1 (spine parked),
    # B = Gen 2: B commits, then A completes or fails STALE.
    {"name": "race-stale-success", "hash": GEN1, "defer": ["01-gen/001.json"],
     "steps": [
         {"do": "hash", "value": GEN2, "label": "b-committed"},
         {"do": "release", "path": "01-gen/001.json", "label": "a-late"},
     ]},
    {"name": "race-stale-failure", "hash": GEN1, "defer": ["01-gen/001.json"],
     "steps": [
         {"do": "hash", "value": GEN2, "label": "b-committed"},
         {"do": "release", "path": "01-gen/001.json", "outcome": "fail", "label": "a-late"},
     ]},
    # B itself fails — by reader action and by arrival: the error belongs to
    # B and the URL still describes B.
    {"name": "race-b-fails", "hash": GEN1, "defer": ["01-gen/002.json"],
     "steps": [
         {"do": "selectChapter", "value": "2", "label": "b-pending"},
         {"do": "release", "path": "01-gen/002.json", "outcome": "fail", "label": "b-failed"},
     ]},
    {"name": "race-b-fails-arrival", "hash": GEN1, "defer": ["01-gen/002.json"],
     "steps": [
         {"do": "hash", "value": GEN2, "label": "b-pending"},
         {"do": "release", "path": "01-gen/002.json", "outcome": "fail", "label": "b-failed"},
     ]},
    # Rapid A -> B -> C: only C commits, whether the overtaken B later
    # resolves or fails.
    {"name": "race-rapid", "hash": GEN1, "defer": ["01-gen/002.json"],
     "steps": [
         {"do": "hash", "value": GEN2, "label": "b-pending"},
         {"do": "hash", "value": GEN42, "label": "c-committed"},
         {"do": "release", "path": "01-gen/002.json", "label": "b-late"},
     ]},
    {"name": "race-rapid-failure", "hash": GEN1, "defer": ["01-gen/002.json"],
     "steps": [
         {"do": "hash", "value": GEN2, "label": "b-pending"},
         {"do": "hash", "value": GEN42, "label": "c-committed"},
         {"do": "release", "path": "01-gen/002.json", "outcome": "fail", "label": "b-late"},
     ]},
    # Evicted rejections: a failed spine or fragment text is really re-asked
    # on the next visit or retry, and recovers.
    {"name": "spine-retry", "hash": GEN1, "defer": ["01-gen/001.json"],
     "steps": [
         {"do": "release", "path": "01-gen/001.json", "outcome": "fail", "label": "failed"},
         {"do": "hash", "value": GEN2, "label": "away"},
         {"do": "hash", "value": GEN1, "label": "returned"},
         {"do": "release", "path": "01-gen/001.json", "label": "recovered"},
     ]},
    {"name": "fragment-retry", "hash": GEN1, "defer": ["structure/catena/text/"],
     "steps": [
         {"do": "openFirstFragment", "label": "opened"},
         {"do": "release", "path": "structure/catena/text/", "outcome": "fail",
          "label": "failed"},
         {"do": "openFirstFragment", "label": "shut"},
         {"do": "openFirstFragment", "label": "reopened"},
         {"do": "release", "path": "structure/catena/text/", "label": "recovered"},
     ]},
    {"name": "fragment-try-again", "hash": GEN1, "defer": ["structure/catena/text/"],
     "steps": [
         {"do": "openFirstFragment", "label": "opened"},
         {"do": "release", "path": "structure/catena/text/", "outcome": "fail",
          "label": "failed"},
         {"do": "press", "label_of": "Try again", "label": "asked"},
         {"do": "release", "path": "structure/catena/text/", "label": "recovered"},
     ]},
    {"name": "spine-try-again", "hash": GEN1, "defer": ["structure/catena/01-gen/001.json"],
     "steps": [
         {"do": "release", "path": "structure/catena/01-gen/001.json", "outcome": "fail", "label": "failed"},
         {"do": "press", "label_of": "Try again", "label": "asked"},
         {"do": "release", "path": "structure/catena/01-gen/001.json", "label": "again"},
     ]},
    # A fragment-text completion landing after the page moved on: the
    # detached fragment takes nothing and the new page is untouched.
    {"name": "fragment-toggle-race", "hash": GEN1, "defer": ["structure/catena/text/"],
     "steps": [
         {"do": "openFirstFragment", "label": "opened"},
         {"do": "hash", "value": GEN2, "label": "moved"},
         {"do": "release", "path": "structure/catena/text/", "label": "late"},
     ]},
    # A broken book beside a sound voice: the seeded control keeps the voice.
    {"name": "invalid-book-with-voice",
     "hash": "#book=Foo&chapter=1&bible=douay-rheims&voice=translation:en"},
    # Value-identical but non-canonical: scrambled order, a leading zero, a
    # percent-encoded colon. Arrival must not rewrite it.
    {"name": "noncanonical-arrival",
     "hash": "#chapter=01&book=Gen&bible=douay-rheims&voice=translation%3Aen"},
    # Partial but valid: completed in place, never by pushing an entry.
    {"name": "partial-arrival", "hash": "#book=Gen"},
    {"name": "no-hash-arrival", "hash": ""},
    {"name": "invalid-recovery", "hash": "#book=Foo&chapter=1&bible=douay-rheims",
     "steps": [{"do": "hash", "value": GEN1, "label": "recovered"}]},
    {"name": "hashchange-invalid", "hash": GEN1,
     "steps": [{"do": "hash", "value": "#book=Gen&chapter=99&bible=douay-rheims",
                "label": "broken"}]},
    # Back and Forward, simulated as the browser fires them.
    {"name": "back-forward", "hash": GEN1,
     "steps": [
         {"do": "selectChapter", "value": "2", "label": "stepped"},
         {"do": "hash", "value": GEN1, "label": "back"},
         {"do": "hash", "value": GEN2, "label": "forward"},
     ]},
    {"name": "only-author-carry", "hash": GEN1,
     "files": {"structure/catena/01-gen/042.json": SOLE_AUTHOR_FIXTURE},
     "steps": [
         {"do": "selectAuthor", "value": AUGUSTINE, "label": "only"},
         {"do": "selectChapter", "value": "42", "label": "gen42"},
         {"do": "press", "label_of": "Show all authors", "label": "restored"},
     ]},
    # ------------------------------------------------------------------------
    # The adversarial audits of 2026-08-11 (R1 and R2, over this candidate).
    # Each scenario is the audit's own repro, driven here so the repair cannot
    # be undone silently.
    # ------------------------------------------------------------------------
    # R1-F1: keyboard recovery whose recovered route then FAILS to load. The
    # link the reader stood on is removed by the failure arm, which used to
    # restore no focus at all.
    {"name": "recovery-load-fails",
     "hash": "#book=Gen&chapter=99&bible=douay-rheims&voice=translation:en",
     "defer": ["01-gen/001.json"],
     "steps": [
         {"do": "recoverByLink", "label": "pending"},
         {"do": "release", "path": "01-gen/001.json", "outcome": "fail",
          "label": "failed"},
     ]},
    # R1-F2: an arrival's parked deep-link voice, superseded by a reader
    # action before its spine lands. The reader's own render must not adopt
    # the abandoned route's voice, in the page or in the address.
    {"name": "parked-voice-superseded", "hash": GEN1, "defer": ["01-gen/002.json"],
     "steps": [
         {"do": "hash", "value": GEN2 + "&voice=translation:la", "label": "parked"},
         {"do": "selectChapter", "value": "36", "label": "reader"},
         {"do": "release", "path": "01-gen/002.json", "label": "late"},
     ]},
    # R2-F1: the page's own hash write, echoed back by the browser one task
    # later — after the reader has moved again. The echo must be consumed, not
    # read as a navigation back to the route it names.
    {"name": "echo-after-action", "hash": GEN1, "defer": ["01-gen/003.json"],
     "steps": [
         {"do": "selectChapter", "value": "2", "label": "committed"},
         {"do": "selectChapter", "value": "3", "label": "pending"},
         {"do": "echo", "label": "echo"},
         {"do": "release", "path": "01-gen/003.json", "label": "released"},
     ]},
    # The same echo with the controls unmoved: the quiet case must stay inert.
    {"name": "echo-unmoved", "hash": GEN1,
     "steps": [
         {"do": "selectChapter", "value": "2", "label": "committed"},
         {"do": "echo", "label": "echo"},
     ]},
    # R2-F2 / R1-F4: a blocked-only chapter with a voice cited by the address.
    {"name": "blocked-voice-link", "hash": GEN1 + "&voice=translation:en",
     "files": {"structure/catena/01-gen/001.json": BLOCKED_FIXTURE}},
    # The same claim reached by CONTROL rather than by address: the reader
    # chooses English where it is held, then moves to a blocked-only chapter,
    # so the kept selection arrives without an arrival's reseeding.
    {"name": "blocked-voice-control", "hash": GEN1,
     "files": {"structure/catena/01-gen/002.json": BLOCKED_FIXTURE},
     "steps": [
         {"do": "selectVoice", "value": "english", "label": "chosen"},
         {"do": "selectChapter", "value": "2", "label": "moved"},
     ]},
    # R2-F2 variant (b): renderable fragments in ANOTHER voice beside a
    # blocked row. The absence claim may cover the renderable rows only.
    {"name": "blocked-beside-unshown-voice", "hash": VOICE_EMPTY_HASH,
     "files": {VOICE_EMPTY_PATH: dict(VOICE_EMPTY_FIXTURE, blocked=BLOCKED_FIXTURE["blocked"])}},
    # R2-F3/F4/F5: malformed payload body, lead rows and blocked rows, each
    # beside a sound row of the same kind.
    {"name": "malformed-record", "hash": GEN1,
     "files": {
         "structure/catena/01-gen/001.json": MALFORMED_RECORD_FIXTURE,
         "structure/catena/text/malformed-payload.json":
             {"id": "malformed-payload", "text": {"broken": True},
              "basis": {"also": "broken"}, "date_basis": 42},
     },
     "steps": [{"do": "openFirstFragment", "label": "opened"}]},
    # R2-O1: a malformed spine acknowledgement beside a VALID payload one,
    # and a valid spine acknowledgement beside a malformed payload one.
    {"name": "acknowledgement-order", "hash": GEN1,
     "files": {
         "structure/catena/01-gen/001.json": ACK_ORDER_FIXTURE,
         "structure/catena/text/ack-payload-valid.json":
             {"id": "ack-payload-valid", "text": "Payload words.",
              "acknowledgement": "Payload licence note, CC BY-SA 4.0."},
         "structure/catena/text/ack-payload-broken.json":
             {"id": "ack-payload-broken", "text": "Second payload words.",
              "acknowledgement": {"broken": True}},
     },
     "steps": [
         {"do": "openFragmentOf", "author": "Broken Spine Author",
          "label": "broken-spine-open"},
         {"do": "openFragmentOf", "author": "Sound Spine Author",
          "label": "sound-spine-open"},
     ]},
    # ---------------------------------------------------------------- V5 §5
    # Everything held, which is the selection the review's own replay used.
    {"name": "malformed-language-held", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": MALFORMED_LANGUAGE_FIXTURE,
               **{f"structure/catena/text/typed-{n}.json": _fixture({"id": f"typed-{n}", "text": f"Words {n}."})
                  for n in range(1, 10)}},
     "steps": [{"do": "openEveryFragment", "label": "opened"}]},
    # And a Bible whose own language is a record, which reached the passage
    # element's `lang` by the same route and was never under test at all.
    {"name": "malformed-bible-language", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": MALFORMED_LANGUAGE_FIXTURE},
     "patch": {"bibles.json": {"bibles": [
         {"id": "douay-rheims", "label": "Douay-Rheims", "language": {"code": "en"},
          "numbering": "vulgate", "psalter": "vulgate", "psalm_titles": "included",
          "edition": "1899", "rights": "public-domain"}]}}},
    # ---------------------------------------------------------------- V5 §6
    {"name": "mixed-collection", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": MIXED_COLLECTION_FIXTURE}},
    {"name": "mixed-no-refusal", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": MIXED_NO_REFUSAL_FIXTURE}},
    # ---------------------------------------------------------------- V5 §7
    {"name": "typed-absence", "hash": GEN1 + "&voice=translation:en",
     "files": {"structure/catena/01-gen/001.json": TYPED_ABSENCE_FIXTURE},
     "patch": {"structure/catena/index.json": TYPED_ABSENCE_INDEX}},
    # ---------------------------------------------------------------- V5 §8
    {"name": "malformed-verses", "hash": GEN1,
     "files": {"douay-rheims/chapters/Gen/1.json": MALFORMED_VERSES,
               "structure/catena/scripture/01-gen.json": GENESIS_FIXTURE_PROJECTION,
               "structure/paragraphs/douay-rheims/01-gen/001.json": MALFORMED_BREAKS}},
    {"name": "malformed-marks", "hash": GEN1,
     "files": {"structure/paragraphs/douay-rheims/01-gen/001.json": MALFORMED_BREAKS}},
    # Every verse unreadable, but verses DID arrive. "carries no verses" is a
    # claim about the edition and this page may not make it from a parse
    # failure.
    {"name": "unreadable-verses", "hash": GEN1,
     "files": {"douay-rheims/chapters/Gen/1.json":
               {"book": "Gen", "chapter": 1, "verses": {"1": {}, "2": ["x"]}}}},
    {"name": "malformed-numbers", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": MALFORMED_NUMBER_FIXTURE}},
    # A held path that is not text. Composed raw it became a fetched URL.
    {"name": "malformed-held-path", "hash": GEN1,
     "files": {"structure/catena/index.json": _broken_index(
         held=[{"token": "Gen", "path": {"at": "somewhere"}, "present": [1]}])}},
    # A `present` list this page cannot read. Absence from an unreadable list
    # proves nothing, so it may not become "Nothing held here".
    {"name": "unreadable-present", "hash": GEN1,
     "files": {"structure/catena/index.json": _broken_index(
         held=[{"token": "Gen", "path": "structure/catena/01-gen/",
                "present": [1, {"chapter": 2}]}])}},
    # Bootstrap: a canon whose members are not books. This threw between the
    # last fetch and the first render, outside every funnel, and left the page
    # saying "Loading…" for ever with its controls disabled.
    {"name": "malformed-canon", "hash": "",
     "files": {"structure/catena/index.json": _broken_index(
         canon=[None, 7, "Gen", {"token": "Gen"}])}},
    # An index that is not a record at all.
    {"name": "scalar-index", "hash": "",
     "files": {"structure/catena/index.json": "not an index"}},
    # ---------------------------------------------------------------- V5 §9
    # Route completion, not parse rejection. Each of these begins CANONICAL
    # and meets malformed data afterwards, because the committed scenarios all
    # began malformed and therefore proved nothing about a page that had
    # already established a route and a history.
    #
    # 1 + 4 + 6. A valid bootstrap, a real route, then a chapter whose
    # collection members are malformed — reached by a reader action, so the
    # push/replace question is live.
    {"name": "arrival-then-malformed-member", "hash": GEN1,
     "files": {"structure/catena/01-gen/002.json": MIXED_COLLECTION_FIXTURE},
     "steps": [{"do": "selectChapter", "value": "2", "label": "moved"}]},
    # The same, arriving by address rather than by action: an arrival may
    # complete in place but may never push.
    {"name": "hash-then-malformed-member", "hash": GEN1,
     "files": {"structure/catena/01-gen/002.json": MIXED_COLLECTION_FIXTURE},
     "steps": [{"do": "hash", "value": GEN2, "label": "moved"}]},
    # 2. PARTIAL ARRIVAL. The spine is parked in flight while the chapter text
    # and the paragraph layer land; the malformed spine arrives last.
    {"name": "partial-arrival-malformed", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": MIXED_COLLECTION_FIXTURE},
     "defer": ["structure/catena/01-gen/"],
     "steps": [
         # Releasing nothing: the label is how a snapshot is taken WHILE the
         # spine is still in flight, which is the state under test.
         {"do": "release", "path": "nothing-matches-this", "label": "pending"},
         {"do": "release", "path": "structure/catena/01-gen/001.json",
          "label": "arrived"}]},
    # 3 + 5 + 7. A malformed ACTION payload on an otherwise valid route, then
    # a retry that succeeds. Opening a fragment must complete its own state
    # and touch the route not at all.
    {"name": "malformed-action-then-retry", "hash": GEN1,
     "files": {"structure/catena/text/mixed-first.json":
               {"id": "mixed-first", "text": {"not": "text"},
                "basis": ["not", "text"], "date_basis": 5},
               "structure/catena/01-gen/001.json": MIXED_COLLECTION_FIXTURE},
     "defer": ["structure/catena/text/"],
     "steps": [
         {"do": "openFirstFragment", "label": "opened"},
         {"do": "release", "path": "structure/catena/text/mixed-first.json",
          "label": "malformed-arrived"},
         {"do": "selectChapter", "value": "2", "label": "moved-after"},
     ]},
    # ---------------------------------------------------------------- §5
    # THE ROOT LANGUAGE RECORD. The review read `Douay-Rheims ([object
    # Object])` out of the edition control in real Chromium; nothing here
    # could see it, because the control was never projected and because the
    # page guessed `en` wherever it rejected a language.
    {"name": "bible-language-forms", "hash": GEN1,
     "files": {"bibles.json": V6_BIBLE_LANGUAGES}},
    # The same page under a supported translation, so the fragment sink, the
    # passage sink, the chip, the filter and the absence view all render.
    {"name": "bible-language-forms-voice", "hash": GEN1 + "&voice=translation:en",
     "files": {"bibles.json": V6_BIBLE_LANGUAGES}},
    # An edition that cannot name itself is no edition; the sound ones stand.
    {"name": "bible-identity-forms", "hash": GEN1,
     "files": {"bibles.json": V6_BIBLE_IDENTITIES}},
    # ---------------------------------------------------------------- §6
    # The required mixed collection with every malformed member MOVED, and
    # the valid refusal record standing last behind three that state nothing.
    {"name": "mixed-reordered", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V6_MIXED_REORDERED}},
    # Refusal records that satisfy the shape and state nothing at all.
    {"name": "empty-refusal-records", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V6_EMPTY_REFUSAL}},
    # A malformed HELD record before the valid one, and after it.
    {"name": "held-malformed-first", "hash": GEN1,
     "files": {"structure/catena/index.json": _held_order(False)}},
    {"name": "held-malformed-last", "hash": GEN1,
     "files": {"structure/catena/index.json": _held_order(True)}},
    # ---------------------------------------------------------------- §7
    # THE SAME FINDING SET, LISTED TWO WAYS.
    {"name": "finding-order", "hash": GEN1 + "&voice=translation:en",
     "files": {"structure/catena/01-gen/001.json": TYPED_ABSENCE_FIXTURE},
     "patch": {"structure/catena/index.json": _finding_order(False)}},
    {"name": "finding-order-reversed", "hash": GEN1 + "&voice=translation:en",
     "files": {"structure/catena/01-gen/001.json": TYPED_ABSENCE_FIXTURE},
     "patch": {"structure/catena/index.json": _finding_order(True)}},
    # ---------------------------------------------------------------- §8
    # `partial` detached from every finding that could license the words.
    {"name": "stray-partial", "hash": GEN1 + "&voice=translation:en",
     "files": {"structure/catena/01-gen/001.json": TYPED_ABSENCE_FIXTURE},
     "patch": {"structure/catena/index.json": V6_STRAY_PARTIAL_INDEX}},
    # ---------------------------------------------------------------- §9
    # ONE VERSE, WRITTEN MORE THAN ONE WAY.
    {"name": "padded-verses", "hash": GEN1,
     "files": {"douay-rheims/chapters/Gen/1.json": V6_PADDED_VERSES,
               "structure/catena/scripture/01-gen.json": GENESIS_FIXTURE_PROJECTION}},
    {"name": "unsafe-verses", "hash": GEN1,
     "files": {"douay-rheims/chapters/Gen/1.json": V6_UNSAFE_VERSES,
               "structure/catena/scripture/01-gen.json": GENESIS_FIXTURE_PROJECTION}},
    # THE SAME FIXTURE WITH EVERY REFUSED FRAGMENT ACTUALLY OPENED. Opening
    # is what turns an id into a URL, so a scenario that opens only the safe
    # one proves nothing about the six it refused: the assertion that no
    # unsafe path was requested would hold because nothing asked.
    {"name": "unsafe-identities-opened", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V6_UNSAFE_IDENTITY_FIXTURE},
     "steps": [
         {"do": "openFragmentOf", "author": "Author 2", "label": "traversal"},
         {"do": "openFragmentOf", "author": "Author 3", "label": "spaced"},
         {"do": "openFragmentOf", "author": "Author 4", "label": "uppercase"},
         {"do": "openFragmentOf", "author": "Author 5", "label": "blank"},
         {"do": "openFragmentOf", "author": "Author 6", "label": "trailing"},
         {"do": "openFragmentOf", "author": "Author 7", "label": "encoded"},
         {"do": "openFragmentOf", "author": "Author 1", "label": "safe"},
     ]},
    # AN EDITION ID CITED BY THE ADDRESS. An id becomes a directory in the
    # chapter request, so an edition record that cannot name itself must not
    # be routable: admitted to the manifest it was a published edition so far
    # as the address grammar could tell, and the page fetched through it.
    {"name": "unsafe-bible-route", "hash": "#book=Gen&chapter=1&bible=../../escape",
     "files": {"bibles.json": V6_BIBLE_IDENTITIES}},
    {"name": "null-index", "hash": GEN1,
     "raw": {"structure/catena/index.json": None}},
    {"name": "null-index-cold", "hash": "",
     "raw": {"structure/catena/index.json": None}},
    {"name": "null-bibles", "hash": GEN1, "raw": {"bibles.json": None}},
    {"name": "list-index", "hash": GEN1,
     "raw": {"structure/catena/index.json": [1, 2, 3]}},
    # --------------------------------------------------------------- §13
    # GENUINELY LATE STALE WORK. A is started and HELD; B is begun and
    # allowed to settle completely; only then does A complete. The V5 §9
    # scenarios released before navigating, so no late work ever existed.
    {"name": "genuinely-late-action", "hash": GEN1,
     "defer": ["structure/catena/text/"],
     "steps": [
         {"do": "openFirstFragment", "label": "a-held"},
         {"do": "selectChapter", "value": "2", "label": "b-settled"},
         {"do": "release", "path": "structure/catena/text/", "label": "a-late"},
     ]},
    {"name": "genuinely-late-action-failure", "hash": GEN1,
     "defer": ["structure/catena/text/"],
     "steps": [
         {"do": "openFirstFragment", "label": "a-held"},
         {"do": "selectChapter", "value": "2", "label": "b-settled"},
         {"do": "release", "path": "structure/catena/text/", "outcome": "fail",
          "label": "a-late"},
     ]},
    # The same shape over a MALFORMED payload, which is where the V5 class
    # made its claim without ever creating late work.
    {"name": "genuinely-late-malformed", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": MIXED_COLLECTION_FIXTURE,
               "structure/catena/text/mixed-first.json":
                   {"id": "mixed-first", "text": {"not": "text"},
                    "basis": ["not", "text"], "date_basis": 5}},
     "defer": ["structure/catena/text/"],
     "steps": [
         {"do": "openFirstFragment", "label": "a-held"},
         {"do": "selectChapter", "value": "2", "label": "b-settled"},
         {"do": "release", "path": "structure/catena/text/", "label": "a-late"},
     ]},
    # A spine held while the reader walks into an INVALID address, which is a
    # terminal state of its own: the held work must not repaint the refusal.
    {"name": "late-after-invalidation", "hash": GEN1, "defer": ["01-gen/001.json"],
     "steps": [
         {"do": "hash", "value": "#book=Foo&chapter=1&bible=douay-rheims",
          "label": "invalid"},
         {"do": "release", "path": "01-gen/001.json", "label": "late"},
     ]},
    # =============================================================== V7 §5
    # `text_path` at the REQUEST SINK. Every fragment is opened, so every
    # request the chapter can cause has been made by the time `fetched` is
    # read; a scenario that opens one fragment proves nothing about the ten
    # beside it.
    {"name": "v7-text-path", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V7_TEXT_PATH_FIXTURE},
     "steps": [{"do": "openEveryFragment", "label": "opened"}]},
    {"name": "v7-text-path-no-prefix", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V7_TEXT_PATH_NO_PREFIX},
     "steps": [{"do": "openEveryFragment", "label": "opened"}]},
    # =============================================================== V8 §1
    # The NAMESPACE at the request sink. A body is PLANTED at the same-stem
    # wrong-namespace address in each scenario, so a leak would be served and
    # rendered rather than quietly 404ing — the journal and the content both
    # have to stay clean.
    {"name": "v8-wrong-namespace-prefix", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V8_WRONG_NAMESPACE_PREFIX,
               "structure/paragraphs/same-stem-1.json": V8_PLANTED_TEXT},
     "steps": [{"do": "openEveryFragment", "label": "opened"}]},
    {"name": "v8-padded-prefix", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V8_PADDED_PREFIX,
               "structure/catena/text/same-stem-1.json": V8_PLANTED_TEXT},
     "steps": [{"do": "openEveryFragment", "label": "opened"}]},
    {"name": "v8-wrong-namespace-carried", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V8_WRONG_NAMESPACE_CARRIED,
               "structure/paragraphs/text/ns-paragraphs-text.json":
                   V8_PLANTED_TEXT},
     "steps": [{"do": "openEveryFragment", "label": "opened"}]},
    # =============================================================== V9 §1
    # The composed escape, cold: a REFUSED prefix beside a valid carried
    # path composes nothing — not the refused form, not the carried form.
    {"name": "v9-refused-prefix-carried", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json":
                   V9_REFUSED_PREFIX_WITH_CARRIED,
               "structure/catena/text/fallback-owned.json":
                   V9_PLANTED_FALLBACK},
     "steps": [{"do": "openEveryFragment", "label": "opened"}]},
    {"name": "v9-padded-prefix-carried", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json":
                   V9_PADDED_PREFIX_WITH_CARRIED,
               "structure/catena/text/fallback-owned.json":
                   V9_PLANTED_FALLBACK},
     "steps": [{"do": "openEveryFragment", "label": "opened"}]},
    # The door itself, from the two sides that keep it: genuine absence
    # opens it, and a valid prefix never needs it.
    {"name": "v9-absent-prefix-carried", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json":
                   V9_ABSENT_PREFIX_WITH_CARRIED,
               "structure/catena/text/fallback-owned.json":
                   V9_PLANTED_FALLBACK},
     "steps": [{"do": "openEveryFragment", "label": "opened"}]},
    {"name": "v9-valid-prefix-carried", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json":
                   V9_VALID_PREFIX_WITH_CARRIED,
               "structure/catena/text/deeper/fallback-owned.json":
                   V9_COMPOSED_DEEPER,
               "structure/catena/text/fallback-owned.json":
                   V9_PLANTED_FALLBACK},
     "steps": [{"do": "openEveryFragment", "label": "opened"}]},
    # PREWARMED: chapter 1 loads the carried body legitimately, under no
    # prefix; chapter 2 states a prefix this page refuses while carrying the
    # SAME path. The cached body must not be substituted, and the refused
    # route must cause no new request.
    {"name": "v9-prewarmed-fallback", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json":
                   V9_ABSENT_PREFIX_WITH_CARRIED,
               "structure/catena/01-gen/002.json": V9_REFUSED_PREFIX_GEN2,
               "structure/catena/text/fallback-owned.json":
                   V9_PLANTED_FALLBACK},
     "steps": [
         {"do": "openEveryFragment", "label": "prewarmed"},
         {"do": "selectChapter", "value": "2", "label": "refused"},
         {"do": "openEveryFragment", "label": "opened"},
     ]},
    # GENUINELY LATE: A opens the carried body under genuine absence and is
    # HELD; B walks into the refused chapter, opens its rows and settles
    # terminal; only then does A complete. The refused route owns nothing A
    # can move.
    {"name": "v9-late-fallback", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json":
                   V9_ABSENT_PREFIX_WITH_CARRIED,
               "structure/catena/01-gen/002.json": V9_REFUSED_PREFIX_GEN2,
               "structure/catena/text/fallback-owned.json":
                   V9_PLANTED_FALLBACK},
     "defer": ["structure/catena/text/"],
     "steps": [
         {"do": "openFirstFragment", "label": "a-held"},
         {"do": "selectChapter", "value": "2", "label": "b-settled"},
         {"do": "openEveryFragment", "label": "b-opened"},
         {"do": "release", "path": "structure/catena/text/",
          "label": "a-late"},
     ]},
    # ============================================================= V14 §10-13
    # TWO ROWS, ONE ADDRESS. Ownership by path string cannot say which of two
    # projected rows asked; ownership by the row object can.
    {"name": "v14-same-path-rows", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V14_SAME_PATH_SPINE,
               "structure/catena/text/fallback-owned.json":
                   V9_PLANTED_FALLBACK},
     "steps": [{"do": "openFirstFragment", "label": "first"},
               {"do": "openEveryFragment", "label": "both"}]},
    # TWO PROJECTIONS, ONE ADDRESS. A second chapter is a second projection
    # carrying the same text address; the request stays with the projection
    # and the row that made it.
    {"name": "v14-two-projections-one-path", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V14_SAME_PATH_SPINE,
               "structure/catena/01-gen/002.json": V14_SAME_PATH_GEN2,
               "structure/catena/text/fallback-owned.json":
                   V9_PLANTED_FALLBACK},
     "steps": [{"do": "openFirstFragment", "label": "first"},
               {"do": "selectChapter", "value": "2", "label": "second"},
               {"do": "openEveryFragment", "label": "opened"}]},
    # A GENUINELY LATE COMPLETION ON A SHARED ADDRESS. Projection A's row
    # starts the request; the request is held; projection B becomes the page
    # and carries the same address; then A completes.
    {"name": "v14-late-same-path", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V14_SAME_PATH_SPINE,
               "structure/catena/01-gen/002.json": V14_SAME_PATH_GEN2,
               "structure/catena/text/fallback-owned.json":
                   V9_PLANTED_FALLBACK},
     "defer": ["structure/catena/text/fallback-owned.json"],
     "steps": [{"do": "openFirstFragment", "label": "asked"},
               {"do": "selectChapter", "value": "2", "label": "moved"},
               {"do": "openEveryFragment", "label": "reopened"},
               {"do": "release",
                "path": "structure/catena/text/fallback-owned.json",
                "label": "late"}]},
    # =============================================================== V15 §§9-19
    # A HELD, B SETTLED, A LATE — with two documents at one address, and only
    # the FIRST ask of that address parked. B's own request goes through while
    # A's is still in the air. Under V14 there is no second request to let
    # through: B joins A's unresolved promise, stands at `Loading…` until A is
    # released, and then renders A's body.
    {"name": "v15-late-same-path", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V14_SAME_PATH_SPINE,
               "structure/catena/01-gen/002.json": V14_SAME_PATH_GEN2},
     "bodies": {"structure/catena/text/fallback-owned.json":
                [V15_BODY_A, V15_BODY_B]},
     "deferTurn": {"structure/catena/text/fallback-owned.json": [0]},
     "steps": [{"do": "openFirstFragment", "label": "a-held"},
               {"do": "selectChapter", "value": "2", "label": "moved"},
               {"do": "openEveryFragment", "label": "b-settled"},
               {"do": "release",
                "path": "structure/catena/text/fallback-owned.json",
                "label": "a-late"}]},
    # THE SAME SEQUENCE WITH ONE ADDRESS AND ONE BODY, so the discriminator
    # above is not the two documents doing the work on their own: the route,
    # the row and the projection move exactly as before.
    {"name": "v15-late-same-path-control", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V14_SAME_PATH_SPINE,
               "structure/catena/01-gen/002.json": V14_SAME_PATH_GEN2},
     "bodies": {"structure/catena/text/fallback-owned.json": [V15_BODY_B]},
     "deferTurn": {"structure/catena/text/fallback-owned.json": [0]},
     "steps": [{"do": "openFirstFragment", "label": "a-held"},
               {"do": "selectChapter", "value": "2", "label": "moved"},
               {"do": "openEveryFragment", "label": "b-settled"},
               {"do": "release",
                "path": "structure/catena/text/fallback-owned.json",
                "label": "a-late"}]},
    # TWO ROWS, ONE ADDRESS, ONE TURN. Both ask before either answer arrives,
    # so neither can be served from a value that has settled: this is the
    # pending case, and under V14 the second row joined the first's request.
    {"name": "v15-same-path-together", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V14_SAME_PATH_SPINE},
     "bodies": {"structure/catena/text/fallback-owned.json":
                [V15_BODY_A, V15_BODY_B]},
     "steps": [{"do": "openEveryFragment", "label": "both"}]},
    # ONE OWNER'S FAILURE IS NOT ANOTHER'S. The first ask of the shared
    # address is answered 404 and the second a document, in the same turn.
    # Under a path-keyed pending cache the second row joins the first row's
    # rejection and reports a text that was never asked for on its behalf.
    {"name": "v15-same-path-one-fails", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V14_SAME_PATH_SPINE},
     "bodies": {"structure/catena/text/fallback-owned.json":
                [None, V15_BODY_B]},
     "steps": [{"do": "openEveryFragment", "label": "both"}]},
    # THE SETTLED VALUE, SHARED SAFELY. Row one asks and settles; row two
    # asks afterwards and is answered from what settled, with no request of
    # its own — and applies it as ITSELF.
    {"name": "v15-settled-then-shared", "hash": GEN1,
     "files": {"structure/catena/01-gen/001.json": V14_SAME_PATH_SPINE},
     "bodies": {"structure/catena/text/fallback-owned.json":
                [V15_BODY_A, V15_BODY_B]},
     "steps": [{"do": "openFirstFragment", "label": "first"},
               {"do": "openEveryFragment", "label": "second"}]},
    # AN UNREADABLE SPINE, RENDERED TWICE. The page substitutes a record for a
    # spine that is a document and not a spine. Under V14 it made a fresh
    # literal on every ask, so one unreadable chapter became a new authority
    # per render and the projection count climbed with the reader's steps.
    {"name": "v15-unreadable-rerendered", "hash": GEN1,
     "raw": {"structure/catena/01-gen/001.json": V15_NOT_A_SPINE},
     "steps": [{"do": "selectChapter", "value": "2", "label": "away"},
               {"do": "selectChapter", "value": "1", "label": "back"}]},
    # ================================================================ V16 §G
    # EVERY CONSUMER OF ONE CHAPTER, ON ONE PAGE. The provenance line is
    # drawn only where a reader asks for a translation that is not held, and
    # no committed scenario asked for one AND opened a body — so provenance
    # and the three ownership consumers had never met on one authority.
    {"name": "v16-whole-roster", "hash": GEN1 + "&voice=translation:en",
     "steps": [{"do": "openFirstFragment", "label": "opened"}]},
    # =============================================================== V7 §7
    {"name": "v7-absence-slot", "hash": GEN10_ENGLISH,
     "files": {"structure/catena/01-gen/010.json": V7_ABSENCE_SLOT_FIXTURE,
               "structure/catena/index.json": _broken_index(
                   absences=V7_ABSENCE_SLOT_INDEX["absences"],
                   voices=["original", "translation:en"],
                   held=[{"token": "Gen", "name": "Genesis", "chapters": 50,
                          "fragments": 2, "path": "structure/catena/01-gen/",
                          "present": [10], "languages": ["la"]}])}},
    {"name": "v7-absence-members", "hash": GEN10_ENGLISH,
     "files": {"structure/catena/01-gen/010.json": TYPED_ABSENCE_FIXTURE,
               "structure/catena/index.json": _broken_index(
                   absences=V7_ABSENCE_MEMBER_INDEX["absences"],
                   voices=["original", "translation:en"],
                   held=[{"token": "Gen", "name": "Genesis", "chapters": 50,
                          "fragments": 5, "path": "structure/catena/01-gen/",
                          "present": [10], "languages": ["la"]}])}},
    # =============================================================== V7 §8
    {"name": "v7-refusal-locus", "hash": "#book=Gen&chapter=2&bible=douay-rheims",
     "files": {"structure/catena/01-gen/002.json": V7_REFUSAL_FIXTURE,
               "structure/catena/index.json": _broken_index(
                   held=[{"token": "Gen", "name": "Genesis", "chapters": 50,
                          "fragments": 1, "path": "structure/catena/01-gen/",
                          "present": [2], "languages": ["la"]}])}},
    {"name": "v7-refusal-valid", "hash": "#book=Gen&chapter=2&bible=douay-rheims",
     "files": {"structure/catena/01-gen/002.json": V7_REFUSAL_VALID,
               "structure/catena/index.json": _broken_index(
                   held=[{"token": "Gen", "name": "Genesis", "chapters": 50,
                          "fragments": 1, "path": "structure/catena/01-gen/",
                          "present": [2], "languages": ["la"]}])}},
    # ============================================================== V7 §10
    {"name": "v7-partial-values", "hash": GEN10_ENGLISH,
     "files": {"structure/catena/01-gen/010.json": TYPED_ABSENCE_FIXTURE,
               "structure/catena/index.json": _broken_index(
                   absences=V7_PARTIAL_INDEX["absences"],
                   voices=["original", "translation:en"],
                   held=[{"token": "Gen", "name": "Genesis", "chapters": 50,
                          "fragments": 5, "path": "structure/catena/01-gen/",
                          "present": [10], "languages": ["la"]}])}},
    {"name": "v7-partial-parents", "hash": GEN10_ENGLISH,
     "files": {"structure/catena/01-gen/010.json": TYPED_ABSENCE_FIXTURE,
               "structure/catena/index.json": _broken_index(
                   absences=V7_PARTIAL_PARENT_INDEX["absences"],
                   voices=["original", "translation:en"],
                   held=[{"token": "Gen", "name": "Genesis", "chapters": 50,
                          "fragments": 5, "path": "structure/catena/01-gen/",
                          "present": [10], "languages": ["la"]}])}},
    # ============================================================== V7 §11
    # Roots that cannot support the claim V6 drew from them. Each is read at
    # the sinks a reader actually meets: the tally, the announcement, the
    # notice, and what was requested.
    {"name": "v7-held-not-a-list", "hash": GEN1,
     "files": {"structure/catena/index.json": V7_HELD_NOT_A_LIST}},
    {"name": "v7-held-unreadable-member", "hash": GEN1,
     "files": {"structure/catena/index.json": V7_HELD_UNREADABLE_MEMBER}},
    {"name": "v7-held-bad-digits", "hash": GEN1,
     "files": {"structure/catena/index.json": V7_HELD_BAD_DIGITS}},
    {"name": "v7-partial-canon", "hash": "#book=Zzz&chapter=1&bible=douay-rheims",
     "files": {"structure/catena/index.json": V7_PARTIAL_CANON}},
    {"name": "v7-partial-voices", "hash": "#book=Gen&chapter=1&bible=douay-rheims"
                                          "&voice=translation:en",
     "files": {"structure/catena/index.json": V7_PARTIAL_VOICES}},
    # A paragraph record this page reads perfectly, which records no break.
    # That is the one shape that may say the edition holds no division here.
    {"name": "v7-empty-breaks", "hash": GEN1,
     "files": {"structure/paragraphs/douay-rheims/01-gen/001.json":
               {"edition": "douay-rheims", "token": "Gen", "chapter": 1,
                "breaks": {}}}},
    {"name": "v7-paragraph-root", "hash": GEN1,
     "raw": {"structure/paragraphs/index.json": V7_PARAGRAPH_ROOT_SCALAR}},
    {"name": "v7-paragraph-file", "hash": GEN1,
     "raw": {"structure/paragraphs/douay-rheims/01-gen/001.json":
             V7_PARAGRAPH_FILE_SCALAR}},
    {"name": "v7-paragraph-breaks", "hash": GEN1,
     "files": {"structure/paragraphs/douay-rheims/01-gen/001.json":
               V7_PARAGRAPH_FILE_BREAKS}},
    {"name": "v7-verses-list", "hash": GEN1,
     "files": {"douay-rheims/chapters/Gen/1.json": V7_VERSES_LIST}},
    {"name": "v7-verses-unreadable", "hash": GEN1,
     "files": {"douay-rheims/chapters/Gen/1.json": V7_VERSES_UNREADABLE}},
    # Packed-mode end-to-end replay scenarios exercising real gzipped packs
    # (chapter shards, text parts, edition-gzip paragraphs).
    {"name": "packed-default", "packed": True, "hash": GEN1,
     "steps": [{"do": "openFirstFragment", "label": "opened"}]},
    {"name": "packed-severian", "packed": True, "hash": GEN1,
     "steps": [
         {"do": "openFragmentOf", "id": SEVERIAN_GREEK_PREFIX + "homilia-1"},
         {"do": "press", "label_of": "Greek", "last": True, "label": "opened"},
     ]},
    {"name": "packed-chapter-reuse", "packed": True, "hash": GEN1,
     "steps": [
         {"do": "hash", "value": GEN2, "label": "gen2"},
     ]},
    # The search, over fourteen passages of Genesis 1 with words of this file's own.
    {"name": "search-page", "search": True, "hash": "#find=firmament", "files": SEARCH_FILES,
     "steps": [
         {"do": "press", "label_of": "Show more passages", "label": "more"},
         {"do": "scroll", "to": 700},
         {"do": "follow", "link": "search-link", "index": 11, "label": "opened"},
         {"do": "back", "label": "returned"},
         {"do": "forward", "label": "again"},
     ]},
    {"name": "search-offer", "search": True, "hash": GEN1, "files": SEARCH_FILES,
     "steps": [
         {"do": "type", "value": "John 3:16", "label": "a-reference"},
         {"do": "type", "value": "Genisis", "label": "nearly-a-book"},
         {"do": "type", "value": "firmament above", "label": "words"},
         {"do": "pick", "index": 0, "label": "searched"},
         {"do": "back", "label": "returned"},
         {"do": "refer", "value": "waters", "label": "typed-straight"},
     ]},
    {"name": "search-filter", "search": True, "hash": "#find=firmament", "files": SEARCH_FILES,
     "steps": [
         {"do": "choose", "name": "text", "value": "made:human", "label": "human"},
         {"do": "back", "label": "back"},
     ]},
    {"name": "search-unavailable", "search": True, "hash": "#find=firmament", "files": SEARCH_FILES,
     "without": ["catena-search.js"],
     "steps": [
         {"do": "mend", "label": "failed"},
         {"do": "press", "label_of": "Try again", "label": "recovered"},
     ]},
    # A passage is open, its verses are ruled, and a search takes the chapter's place.
    {"name": "search-over-a-chapter", "search": True, "hash": GEN1 + "&at=" + SEARCH_IDS[0], "files": SEARCH_FILES,
     "steps": [{"do": "hash", "value": "#find=firmament", "label": "searched"}]},
    {"name": "search-left", "search": True, "hash": "#find=firmament", "files": SEARCH_FILES,
     "defer": ["structure/catena/search/words/"],
     "steps": [
         {"do": "hash", "value": GEN2, "label": "left"},
         {"do": "release", "path": "structure/catena/search/words/", "label": "late"},
     ]},
    # THE READING PAGE, over a small chapter whose every line is known here.
    {"name": "reading", "hash": READ1, "files": READING_FILES,
     "steps": [
         {"do": "openFragmentOf", "author": "Basil, Saint", "label": "homily"},
         {"do": "press", "label_of": "Both", "label": "both"},
         {"do": "press", "label_of": "Greek", "last": True, "label": "greek"},
         {"do": "openTier", "tier": "passing", "label": "passing"},
         {"do": "openFragmentOf", "author": "Isidore", "label": "letter"},
     ]},
    {"name": "reading-undated", "hash": READ1, "files": READING_FILES,
     "steps": [{"do": "openFragmentOf", "author": "Anonymous", "label": "opened"}]},
    {"name": "reading-verse", "hash": READ1, "files": READING_FILES,
     "steps": [
         {"do": "openFragmentOf", "author": "Bede", "label": "opened"},
         {"do": "scroll", "to": 900},
         {"do": "verse", "value": "5", "label": "verse"},
         {"do": "press", "label_of": "Commentary on the verse after", "label": "after"},
         {"do": "back", "label": "verse-again"},
         {"do": "back", "label": "chapter-again"},
         {"do": "forward", "label": "forward"},
         {"do": "press", "label_of": "Whole chapter", "label": "whole"},
     ]},
    {"name": "reading-more", "hash": READ1, "files": READING_FILES,
     "steps": [{"do": "press", "label_of": "Show 50 more", "label": "more"}]},
    {"name": "reading-at", "hash": READ1 + "&at=reading.note-31", "files": READING_FILES,
     "steps": [{"do": "press", "label_of": "Close", "last": True, "label": "closed"}]},
    {"name": "reading-at-hidden", "hash": READ1 + "&verses=9&at=reading.note-31", "files": READING_FILES,
     "steps": [{"do": "press", "label_of": "Show it", "label": "shown"}]},
    {"name": "reading-at-elsewhere", "hash": READ1 + "&at=reading.of-another-chapter", "files": READING_FILES},
    {"name": "reading-at-withdrawn", "hash": READ1 + AT_WITHDRAWN, "files": _withdrawn([WITHDRAWN])},
    {"name": "reading-at-withdrawn-hidden", "hash": READ1 + "&verses=9" + AT_WITHDRAWN, "files": _withdrawn([WITHDRAWN]),
     "steps": [{"do": "press", "label_of": "Show it", "label": "shown"}]},
    {"name": "reading-at-withdrawn-no-table", "hash": READ1 + AT_WITHDRAWN, "files": READING_FILES},
    *({"name": f"reading-at-withdrawn-broken-{n}", "hash": READ1 + AT_WITHDRAWN, "files": _withdrawn(table)}
      for n, table in enumerate(WITHDRAWN_BROKEN)),
    {"name": "arrangement", "hash": READ1, "files": READING_FILES,
     "steps": [
         {"do": "arrange", "name": "order", "value": "verse", "label": "by-verse"},
         {"do": "arrange", "name": "layout", "value": "scripture", "label": "scripture-only"},
         {"do": "selectChapter", "value": "2", "label": "next-chapter"},
         {"do": "back", "label": "returned"},
         {"do": "arrange", "name": "order", "value": "work"},
         {"do": "arrange", "name": "layout", "value": "split", "label": "as-it-was"},
     ]},
    {"name": "reading-only", "hash": READ1, "files": READING_FILES,
     "steps": [
         {"do": "openFragmentOf", "author": "Basil, Saint"},
         {"do": "press", "label_of": "Only Basil", "label": "only"},
         {"do": "back", "label": "all"},
     ]},
    {"name": "reading-share", "hash": READ1 + "&order=verse&at=reading.homily-human", "files": READING_FILES,
     "steps": [
         {"do": "press", "label_of": "Link", "label": "link"},
         {"do": "press", "label_of": "Cite", "label": "cite"},
     ]},
    {"name": "choices-in-links", "hash": READ1, "files": READING_FILES,
     "steps": [{"do": "selectBible", "value": "clementine-vulgate"},
               {"do": "selectVoice", "value": "english:human", "label": "chosen"}]},
    {"name": "verse-past-the-end", "hash": READ1, "files": READING_FILES,
     "steps": [{"do": "hash", "value": READ1 + "&verses=99", "label": "refused"}]},
    {"name": "excerpts", "hash": READ1, "files": EXCERPT_FILES,
     "steps": [
         {"do": "openFragmentOf", "id": "excerpt.second", "label": "second"},
         {"do": "press", "label_of": "Link", "last": True, "label": "link"},
         {"do": "selectVoice", "value": "english:human", "label": "human"},
         {"do": "openFragmentOf", "id": "excerpt.first", "label": "first"},
         {"do": "selectVoice", "value": "", "label": "all"},
         {"do": "verse", "value": "3", "label": "verse"},
     ]},
    {"name": "excerpt-link", "hash": READ1 + "&at=excerpt.part", "files": EXCERPT_FILES},
    {"name": "human-into-latin", "hash": READ1,
     "files": dict(EXCERPT_FILES, **{"structure/catena/01-gen/001.json": _fixture(LATIN_ONLY)})},
    {"name": "copying", "hash": READ1, "files": READING_FILES, "defer": ["text/reading.homily"],
     "steps": [
         {"do": "openFragmentOf", "author": "Basil, Saint"},
         {"do": "press", "label_of": "Copy text", "label": "too-soon"},
         {"do": "release", "path": "text/reading.homily"},
         {"do": "press", "label_of": "Copy text", "label": "copied"},
     ]},
    {"name": "author-focus", "hash": READ1, "files": READING_FILES,
     "steps": [
         {"do": "selectAuthor", "value": "bede", "label": "chosen"},
         {"do": "selectVoice", "value": "english"},
         {"do": "press", "label_of": "Show all authors", "label": "undone"},
         {"do": "press", "label_of": "Show all", "label": "widened"},
     ]},
    {"name": "place-kept", "hash": READ1, "files": READING_FILES,
     "steps": [
         {"do": "measure", "line": 100},
         {"do": "openFragmentOf", "author": "Bede"},
         {"do": "scroll", "to": 1530, "label": "left"},
         {"do": "selectChapter", "value": "2"},
         {"do": "measure", "line": 60},
         {"do": "back", "label": "returned"},
     ]},
    {"name": "newest-reference", "hash": READ1, "files": READING_FILES, "defer": ["scripture/02-ex"],
     "steps": [
         {"do": "refer", "value": "Ex 3:5"},
         {"do": "refer", "value": "Gen 1:7", "label": "newer"},
         {"do": "release", "path": "scripture/02-ex", "label": "late"},
     ]},
    {"name": "printing-between-bibles", "hash": READ1, "files": READING_FILES, "defer": ["clementine-vulgate"],
     "steps": [
         {"do": "print", "label": "ready"},
         {"do": "selectBible", "value": "clementine-vulgate"},
         {"do": "print", "label": "between"},
         {"do": "release", "path": "clementine-vulgate"},
         {"do": "print", "label": "after"},
     ]},
    {"name": "verses-after-passage", "hash": READ1 + "&at=reading.note-31", "files": READING_FILES, "defer": ["douay-rheims/"],
     "steps": [{"do": "release", "path": "douay-rheims/", "label": "both"}]},
    {"name": "author-late", "hash": GEN42 + "&only=bede", "defer": ["catena/authors"],
     "files": dict(READING_FILES, **{
         "structure/catena/01-gen/042.json": SOLE_AUTHOR_FIXTURE,
         "structure/catena/authors.json.gz": {"authors": [{"person_id": "bede", "name": "Bede", "works": [
             {"books": [{"token": "Gen", "chapters": [[1, 90]]}]}]}]}}),
     "steps": [
         {"do": "selectChapter", "value": "1"},
         {"do": "release", "path": "catena/authors", "label": "late"},
     ]},
    {"name": "close-all", "hash": READ1 + "&at=reading.note-31", "files": READING_FILES,
     "steps": [
         {"do": "openFragmentOf", "author": "Basil, Saint", "label": "opened"},
         {"do": "press", "id": "close-all", "label": "closed"},
     ]},
    {"name": "reference-box", "hash": READ1, "files": READING_FILES,
     "steps": [
         {"do": "type", "value": "Ps 22", "label": "two-numberings"},
         {"do": "pick", "index": 0, "label": "picked"},
         {"do": "refer", "value": "Gen 1:99", "label": "past-the-end"},
         {"do": "refer", "value": "Genisis 1", "label": "misspelled"},
         {"do": "refer", "value": "v5", "label": "psalm-verse"},
         {"do": "refer", "value": "Gen 1:3-5", "label": "a-range"},
         {"do": "refer", "value": "7", "label": "own-verse"},
     ]},
    {"name": "reference-link", "hash": "#Gen 1:3", "files": READING_FILES},
    {"name": "start-page", "hash": "", "steps": [
         {"do": "refer", "value": "Gen 2", "label": "opened"},
         {"do": "back", "label": "returned"}]},
    {"name": "parked-voice-waited", "hash": GEN1, "steps": [
         {"do": "hash", "value": GEN2 + "&voice=translation:la"},
         {"do": "selectChapter", "value": "36", "label": "reader"}]},
    {"name": "legacy-language", "hash": GEN1 + "&language=en"},
    {"name": "misspelt-key", "hash": "#Book=John&chapter=3"},
    # SYNTHETIC: every chapter now has a settled correspondence.
    {"name": "numbering-unsettled", "hash": "#book=Gen&chapter=2&bible=king-james-version",
     "files": {"structure/catena/01-gen/002.json": _fixture(dict(V7_REFUSAL_VALID, refusals={
         "king-james-version": [{"chapter": 2, "verse": None, "kind": "displaced", "note": "displaced here"}]}))}},
    # Cold-review remediation regressions (Both primary English, search layout reset, hash refusals).
    {"name": "reading-both-share", "hash": READ1 + "&order=verse&at=reading.homily-human", "files": READING_FILES,
     "steps": [
         {"do": "press", "label_of": "Both", "label": "both"},
         {"do": "press", "label_of": "Link", "label": "link"},
         {"do": "press", "label_of": "Cite", "label": "cite"},
     ]},
    {"name": "search-from-scripture", "search": True, "hash": READ1 + "&layout=scripture",
     "files": {**READING_FILES, **_minimal_search_files("reading.homily-human")},
     "steps": [
         {"do": "hash", "value": "#find=firmament", "label": "searched"},
         {"do": "follow", "link": "search-link", "index": 0, "label": "opened"},
     ]},
    {"name": "search-invalid-key", "hash": "#find=firmament&bogus=1"},
    {"name": "search-invalid-made", "hash": "#find=firmament&made=robot"},
    {"name": "search-duplicate-key", "hash": "#find=firmament&in=Gen&in=Ex"},
    {"name": "reference-invalid-book", "hash": "#ref=NotABook%203", "files": READING_FILES},
    {"name": "reference-invalid-verse", "hash": "#ref=Gen%201:99", "files": READING_FILES},
    {"name": "reference-valid-ref", "hash": "#ref=Gen%201:3", "files": READING_FILES},
]


class Pages(Mapping):
    """The report of each scenario, replayed when a test first asks for it.

    One node process answers them in turn, so a class run alone costs only its
    own scenarios. Reports are kept compressed and the last few unpacked: whole,
    they take more memory than the rest of the suite.
    """

    def __init__(self, scenarios) -> None:
        self._scenarios_source = scenarios
        self._scenarios: list[dict] | None = None
        self._names: list[str] | None = None
        self.kept: dict[str, bytes] = {}
        self.open: dict[str, dict] = {}
        self.node: subprocess.Popen | None = None

    @property
    def scenarios(self) -> list[dict]:
        if self._scenarios is None:
            self._scenarios = self._scenarios_source() if callable(self._scenarios_source) else self._scenarios_source
            self._names = [one["name"] for one in self._scenarios]
        return self._scenarios

    @property
    def names(self) -> list[str]:
        if self._names is None:
            _ = self.scenarios
        return self._names

    def __iter__(self):
        return iter(self.names)

    def __len__(self) -> int:
        return len(self.names)

    def __getitem__(self, name: str) -> dict:
        if name not in self.open:
            if name not in self.kept:
                self.kept[name] = gzip.compress(self.ask(name), 1)
            if len(self.open) == 4:
                del self.open[next(iter(self.open))]
            self.open[name] = json.loads(gzip.decompress(self.kept[name]))
        return self.open[name]

    def ask(self, name: str) -> bytes:
        if name not in self.names:
            raise KeyError(name)
        target = next(one for one in self.scenarios if one["name"] == name)
        if target.get("files") is _SEARCH_FILES_LAZY:
            built = _search_files(globals()["SEARCH_IDS"])
            globals()["SEARCH_FILES"] = built
            for one in self.scenarios:
                if one.get("files") is _SEARCH_FILES_LAZY:
                    one["files"] = built
            self.close()
        if self.node is None:
            ready = [one for one in self.scenarios if one.get("files") is not _SEARCH_FILES_LAZY]
            with tempfile.NamedTemporaryFile("w", suffix=".json", prefix="catena-plan-", delete=False) as plan:
                json.dump(ready, plan)
            self.plan = Path(plan.name)
            self.node = subprocess.Popen([NODE, str(REPLAY), str(ROOT), plan.name], cwd=ROOT,
                                         stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.node.stdin.write(name.encode() + b"\n")
        self.node.stdin.flush()
        line = self.node.stdout.readline()
        if not line:
            raise AssertionError(f"the replay stopped at {name}")
        return line

    def close(self) -> None:
        if self.node is not None:
            self.node.communicate()
            self.plan.unlink()
            self.node = None


PAGES = Pages(lambda: _ensure_fixtures()["SCENARIOS"])


def tearDownModule() -> None:
    PAGES.close()


def settled_on_one_passage(said: str, *, missing: bool = False,
                           first: str = "Genesis 1. 1 passage of commentary.") -> dict:
    """Genesis 2 at rest, with its one passage open and saying `said`.

    A value for every field a late answer could move, so that a field wrong
    both before and after is caught as surely as one that moved.
    """
    return {
        "hash": GEN2, "hashWrites": [GEN2],
        # The one passage opened in Genesis 1 went into its own address, before the move.
        "replaced": [GEN1 + "&at=fallback-owned"], "historyState": "numbered", "replacedStates": ["numbered"],
        "statusWrites": [first, "Genesis 2. 1 passage of commentary."],
        "statusText": "Genesis 2. 1 passage of commentary.",
        "tallyText": "1 work · 1 passage", "commentaryTitle": "Commentary",
        "busy": "false", "activeElement": "chapter-select",
        "referenceText": "Genesis 2",
        "selectValues": {"book": "Gen", "chapter": "2", "bible": "douay-rheims"},
        "layout": "split", "stepButtons": [False, False],
        "voice": "", "voiceLabels": ["All languages", "The author’s own language"], "authorOptions": [],
        "reference": {"value": "", "open": False, "message": "", "invalid": None, "active": None,
                      "placeholder": "Reference, or words to find", "options": []},
        # The harness opened it, and did not press this.
        "openAll": ["Open the passage", ""],
        "fragmentCount": 1, "fragmentIds": ["fallback-owned"], "openIds": ["fallback-owned"],
        "fragmentTexts": [said],
        "works": [{"author": "Author 1", "work": "Work 1", "date": "301", "printed": None, "count": "1 passage",
                   "languages": ["Latin"], "rows": 1, "more": None}],
        "tiers": [{"id": "direct", "name": "On this chapter", "count": "1 passage in 1 work", "open": True, "rows": 1}],
        "errorSections": [], "failed": [], "failureText": None, "waiting": [], "notices": [], "notes": [],
        "dataStates": [], "empty": None, "refusalCount": 0, "refusal": None,
        "absenceSummary": None, "absenceReasons": [], "absencePartials": [],
        "leads": [], "blocked": [], "sections": {}, "licences": [],
        "langAttributes": ["passage=en"] + ([] if missing else ["fragment-text=la"]),
        "paragraphNote": "Douay-Rheims (Challoner). Paragraphs: 2, marked ¶, supplied where other editions agree.",
        "verseNumbers": [str(n) for n in range(1, 26)], "versesChosen": [],
    }


class ReplayTest(unittest.TestCase):
    """Base for every test that reads the replayed page."""

    @classmethod
    def setUpClass(cls) -> None:
        _ensure_fixtures()
        cls.pages = PAGES

    def page(self, name: str) -> dict:
        one = self.pages[name]
        self.assertNotIn("error", one, one.get("error", ""))
        return one

    def snapshot(self, name: str, label: str) -> dict:
        return self.page(name)["snapshots"][label]

    def assert_failed_closed(self, name: str, written: str, named: str):
        page = self.page(name)
        self.assertEqual(page["hash"], written, "the URL keeps the reader's own text")
        self.assertTrue(page["errorSections"], "a visible error state is owed")
        error = page["errorSections"][0]
        self.assertEqual(error["heading"], "This address cannot be used as written")
        self.assertEqual(error["state"], "error")
        self.assertTrue(any(named in one for one in error["details"]),
                        f"{named!r} not named in {error['details']}")
        self.assertTrue(error["recoveryHref"], "recovery must be offered")
        self.assertEqual(page["referenceText"], "Address not used")
        self.assertEqual(page["fragmentCount"], 0, "no content may render under the error")
        self.assertFalse([one for one in page["fetched"] if "/chapters/" in one],
                         "no chapter may be fetched for an invalid address")

    @staticmethod
    def rendered_state(snap: dict) -> dict:
        """The rendered state alone — the projections that must be identical
        for one URL + data whatever the arrival path — with the per-session
        history/network journals left out."""
        journals = {"fetched", "hashWrites", "replaced", "statusWrites",
                    "snapshots", "released", "requests", "replacedStates",
                    "ownership", "projectionIds", "projectionPasses",
                    # V14: the identity and ownership journals are
                    # per-session records of HOW the page was reached, never
                    # of what it rendered.
                    "consumerRefs", "authoritativeRefs", "projectionRowRefs",
                    "witness", "asks",
                    # V15: the transport-owner and body-application journals
                    # are per-session records of WHO asked and who wrote, not
                    # of what stands on the page.
                    "transports", "applied", "escaped",
                    # Where this visit stands in the browser's history, and
                    # what it scrolled to and copied on the way.
                    "historyState", "historyLength", "scrolls", "copied",
                    # A measurement, taken before the shut sections are read.
                    "nodes"}
        return {key: value for key, value in snap.items() if key not in journals}


class CanonicalChapterScriptureTest(ReplayTest):
    def test_miserere_uses_the_projected_native_chapter(self):
        page = self.page("projected-miserere")
        self.assertEqual(page["referenceText"], "Psalm 50")
        self.assertEqual(page["notes"], [
            "Shown as Psalm 51 in this edition's Hebrew numbering, psalm titles unnumbered."])
        self.assertEqual(page["notices"], [], "a successful projection is shown, not a refusal")
        self.assertEqual(page["failed"], [])
        self.assertEqual(len(page["verseTexts"]), 19)
        self.assertIn("Have mercy upon me", page["verseTexts"][0])
        self.assertIn("king-james-version/chapters/Ps/51.json", page["fetched"])
        self.assertNotIn("king-james-version/chapters/Ps/50.json", page["fetched"])

    def test_a_joined_canonical_psalm_reads_two_native_psalms(self):
        page = self.page("projected-psalm-9")
        self.assertEqual(page["partHeads"], ["Psalm 9", "Psalm 10"])
        self.assertEqual(len(page["verseTexts"]), 38)

    def test_daniel_redirects_across_books_without_losing_its_last_verse(self):
        page = self.page("projected-daniel-13")
        self.assertEqual(page["partHeads"], ["Susanna 1:1-64", "Bel and the Dragon 1:1"])
        self.assertEqual(len(page["verseTexts"]), 65)
        self.assertIn("king Astyages", page["verseTexts"][-1])
        self.assertNotIn("king-james-version/chapters/Dan/13.json", page["fetched"])

    def test_a_refused_correspondence_never_fetches_a_same_number(self):
        page = self.page("projected-esther-refusal")
        self.assertFalse([path for path in page["fetched"] if "/chapters/" in path])
        self.assertEqual(page["verseTexts"], [])
        self.assertEqual([one["column"] for one in page["failed"]], ["scripture"])
        self.assertIn("is not established", page["failed"][0]["said"])
        self.assertFalse(page["failed"][0]["retry"],
                         "asking again cannot settle what is not established")


class ChronologyTest(ReplayTest):
    """Finding 2 — the chronology survives grouping.

    The first page coalesced every work by author, so Genesis 1 rendered
    Augustine 401, Augustine 413 and Severian 401 under one Augustine heading
    labelled 401. A heading is now one WORK with its own date: an author stands
    again wherever a work of theirs falls.
    """

    @staticmethod
    def years():
        """Each work of Genesis 1 with the earliest year recorded for it."""
        out = {}
        for passage in _passages(_catena_spine("structure/catena/01-gen/001.json")):
            row = passage[0]
            year = None if row.get("composition_date_status") else row.get("date")
            out.setdefault((row["author"], row["work"]), year)
        return out

    def test_each_part_of_the_list_runs_by_date_and_ends_with_the_undated(self):
        page = self.snapshot("default", "start")
        years = self.years()
        works = [(one["author"], one["work"]) for one in page["works"]]
        self.assertEqual(len(set(works)), len(works), "one heading for each work")
        dated = [one for one in works if years[one] is not None]
        self.assertGreater(len(dated), 20)
        self.assertEqual([years[one] for one in dated], sorted(years[one] for one in dated))
        self.assertEqual(works, dated + [one for one in works if years[one] is None],
                         "a work with no year of writing stands after every dated one")
        self.assertEqual(page["undatedHeads"], ["Year of writing not established"])

    def test_augustine_severian_augustine_stand_as_three_headings(self):
        works = [one["author"] for one in self.snapshot("default", "start")["works"]]
        severian = works.index("Severian of Gabala")
        self.assertIn("Augustine of Hippo", works[:severian])
        self.assertIn("Augustine of Hippo", works[severian:])

    def test_the_headings_count_every_passage_exactly_once(self):
        page = self.snapshot("default", "start")
        first = page["tiers"][0]
        self.assertEqual(first["id"], "direct")
        counts = [int(one["count"].split()[0]) for one in page["works"]]
        self.assertEqual(first["count"], f"{sum(counts)} passages in {len(counts)} works")
        in_all = sum(int(one["count"].split()[0]) for one in page["tiers"])
        self.assertEqual(in_all, page["fragmentCount"])
        self.assertEqual(in_all, GEN1_TOTAL)

    def test_every_expected_fragment_id_is_listed_exactly_once(self):
        # Proved by IDENTITY, not by counts: every record the generated file
        # carries stands in the list once, none lost in joining versions.
        expected = sorted(one["id"] for one in GEN1_SPINE["fragments"])
        self.assertEqual(len(set(expected)), len(expected),
                         "the spine itself must not repeat an id")
        self.assertEqual(sorted(self.page("default")["fragmentIds"]), expected)

    def test_the_versions_of_a_passage_stand_together(self):
        for name, spine in (("default", GEN1_SPINE), ("one-commentator", GEN42_SPINE)):
            with self.subTest(scenario=name):
                listed = self.page(name)["fragmentIds"]
                at = {one: n for n, one in enumerate(listed)}
                self.assertEqual(set(at), {one["id"] for one in spine["fragments"]})
                passages = [{row["id"] for row in passage} for passage in _passages(spine)]
                held = Counter(one for passage in passages for one in passage)
                for passage in passages:
                    # An excerpt under several originals is listed here with the first of them.
                    places = sorted(at[one] for one in passage if held[one] == 1)
                    if places:
                        self.assertLessEqual(set(listed[places[0]:places[-1] + 1]), passage)


class VoiceCountTruthTest(ReplayTest):
    """Finding 8a — a choice of language never reads as an empty chapter.

    Selecting English where only Latin stands used to headline "Nothing held
    here". The page now counts what the choice shows, and beside it says what
    the other languages hold.
    """

    def test_an_empty_voice_selection_never_reads_as_an_empty_chapter(self):
        page = self.page("voice-empty-chapter")
        self.assertIsNone(page["tallyText"], "nothing is shown, so nothing is counted")
        self.assertTrue(page["empty"].startswith(
            f"Nothing on {VOICE_EMPTY_LABEL} in this choice of language: English translation."
            f" In other languages there are {VOICE_EMPTY_TOTAL} passages."), page["empty"])
        self.assertEqual(page["emptyActions"], ["Show all languages"])
        self.assertIn(f"In other languages there are {VOICE_EMPTY_TOTAL} passages.", page["statusText"])
        self.assertNotIn("We have no commentary", page["empty"] + page["statusText"])

    def test_the_unfiltered_tally_counts_the_corpus(self):
        self.assertEqual(self.page("default")["tallyText"], _tally(_passages(GEN1_SPINE)))

    def test_a_voice_showing_a_subset_says_what_it_leaves_out(self):
        page = self.page("voice-held")
        self.assertEqual(page["tallyText"], _tally(_passages(GEN1_SPINE, "translation", "en")))
        self.assertIn(f"English translation only: {_many(GEN1_TOTAL - GEN1_EN, 'more passage')}"
                      " in other languages. Show all", page["notes"])

    def test_a_chapter_with_nothing_says_so(self):
        page = self.page("nothing-held")
        self.assertIsNone(page["tallyText"])
        self.assertEqual(page["empty"], "We have no commentary on Exodus 37 yet.")


class AbsenceCountTest(ReplayTest):
    """Finding 8b — partial-public-domain findings are counted apart.

    Closed, partial-public-domain, unsurveyed, and unreadable absence findings
    stay distinct in both the live Genesis 1 translation research view and the
    multi-class typed-absence fixture.
    """

    def test_the_heading_counts_closed_partial_and_surveyed_findings_apart(self):
        page = self.page("voice-held")
        self.assertEqual(
            page["absenceSummary"],
            GEN1_TRANSLATION_RESEARCH)
        typed = self.page("typed-absence")
        self.assertIn("2 works standing here have no English this project may publish",
                      typed["absenceSummary"])
        self.assertIn("1 has only a partly public domain English, not yet taken",
                      typed["absenceSummary"])
        self.assertIn("1 has not been surveyed for English", typed["absenceSummary"])

    def test_every_absence_still_carries_its_reason_and_partials_their_offer(self):
        page = self.page("voice-held")
        self.assertEqual(len(page["absenceReasons"]), 1)
        self.assertTrue(all(one.strip() for one in page["absenceReasons"]))
        typed = self.page("typed-absence")
        self.assertEqual(len(typed["absencePartials"]), 1)
        self.assertTrue(all(one.startswith("Partly public domain — ")
                            for one in typed["absencePartials"]))


class ParagraphCountTest(ReplayTest):
    """Finding 8c — the paragraph chip counts paragraphs, not breaks.

    Genesis 1 in the Douay edition carries seven projected BREAKS, which open
    eight PARAGRAPHS; the chip used to print the break count under the word
    "paragraphs".
    """

    def test_a_chapter_with_no_paragraph_data_says_it_runs_on(self):
        self.assertEqual(
            self.page("numbering-refusal")["paragraphNote"],
            "King James, with Apocrypha. No paragraphs are recorded for this edition here,"
            " so the chapter runs on.")

    def test_the_note_counts_the_supplied_marks_not_the_paragraphs(self):
        # Eight blocks stand on the page and seven carry a supplied mark: the
        # first paragraph opens with the chapter and is nobody's inference.
        page = self.page("default")
        self.assertEqual(page["projected"], 7)
        self.assertEqual(page["paragraphs"], 8)
        self.assertEqual(
            page["paragraphNote"],
            "Douay-Rheims (Challoner). Paragraphs: 7, marked ¶, supplied where other editions agree.")


class AuthorFilterRecoveryTest(ReplayTest):
    """Finding 8d — a choice of author can never strand the reader.

    The page used to switch authors off, and a switch carried to a chapter of
    one author hid it whole. The choice is now of ONE author, it is in the
    address, and a chapter that author never wrote on says so and offers the
    way out.
    """

    def test_a_single_author_chapter_grows_no_filter(self):
        page = self.page("sole-author-fixture")
        self.assertEqual(page["fragmentCount"], len(_passages(SOLE_AUTHOR_FIXTURE)))
        self.assertEqual({one["author"] for one in page["works"]}, {"Haimo of Auxerre"})
        self.assertEqual(page["authorOptions"], [])

    def test_choosing_an_author_shows_that_author_and_is_an_address(self):
        only = self.snapshot("only-author-carry", "only")
        theirs = [one for one in _passages(GEN1_SPINE) if one[0]["person"] == AUGUSTINE]
        self.assertGreater(len(theirs), 100)
        self.assertEqual(only["tallyText"], _tally(theirs))
        self.assertEqual(only["fragmentCount"], len(theirs))
        self.assertEqual(only["hash"], GEN1 + "&only=" + AUGUSTINE)
        self.assertIn(f"Augustine of Hippo ({len(theirs)})", only["authorOptions"],
                      "what the choice says it will show is what it shows")

    def test_a_chapter_the_chosen_author_never_wrote_on_says_so_and_offers_the_rest(self):
        gen42 = self.snapshot("only-author-carry", "gen42")
        others = len(_passages(SOLE_AUTHOR_FIXTURE))
        self.assertEqual(gen42["fragmentCount"], 0)
        self.assertTrue(gen42["empty"].startswith(
            f"Nothing here by Augustine of Hippo on Genesis 42. Others wrote {others} passages."),
            gen42["empty"])
        self.assertEqual(gen42["emptyActions"], ["Show all authors"])
        self.assertEqual(gen42["authorChosen"], AUGUSTINE)
        self.assertIn("Augustine of Hippo (none here)", gen42["authorOptions"])

    def test_the_way_out_shows_the_chapter(self):
        restored = self.snapshot("only-author-carry", "restored")
        self.assertEqual(restored["tallyText"], _tally(_passages(SOLE_AUTHOR_FIXTURE)))
        self.assertEqual(restored["hash"], GEN42)


class IntegrityErrorTest(ReplayTest):
    """Finding 8e — an expected spine that 404s is an error, not an absence.

    The index lists Genesis 1 as present; when its record cannot be fetched
    the page must not say "nothing is held here", which the record proves
    false.
    """

    def test_a_missing_expected_record_renders_as_an_error(self):
        page = self.page("integrity-404")
        self.assertEqual(page["failed"], [{
            "column": "commentary",
            "said": "The commentary on Genesis 1 did not load. It is recorded here, so this is a"
                    " fault in the connection or the file, not an empty chapter.",
            "retry": True}])

    def test_the_error_never_claims_emptiness(self):
        page = self.page("integrity-404")
        self.assertIsNone(page["empty"])
        self.assertIsNone(page["tallyText"])
        self.assertEqual(page["waiting"], [], "and it is not still loading")
        self.assertEqual(page["statusText"], "Genesis 1. The commentary did not load.")

    def test_the_scripture_itself_still_renders(self):
        page = self.page("integrity-404")
        self.assertTrue(page["scriptureShown"])
        self.assertEqual(len(page["verseNumbers"]), 31)

    def test_a_chapter_the_index_omits_is_still_a_plain_absence(self):
        page = self.page("nothing-held")
        self.assertEqual(page["errorSections"], [])
        self.assertEqual(page["failed"], [])
        self.assertEqual(page["empty"], "We have no commentary on Exodus 37 yet.")
        self.assertFalse(
            [one for one in page["fetched"] if one.startswith("structure/catena/02-ex/")],
            "a chapter the index does not list must not be asked for")


class LeadsCopyTest(ReplayTest):
    """Finding 3, page half — a lead is a work to look for, and no more.

    The generated leads overlap commentary shown on real chapters and carry no
    confidence, so the page may not say that a lead is missing here, nor that
    it does comment on the chapter. Every row renders, by exact identity.
    """

    def test_the_heading_and_note_claim_only_the_record(self):
        for name in ("acquisition-only", "default", "held-unrenderable"):
            with self.subTest(scenario=name):
                section = self.page(name)["sections"]["lead"]
                self.assertEqual(section["label"], self.LABEL)
                self.assertEqual(section["note"], self.NOTE)
                self.assertEqual(section["commentary"], 0, "a lead is never a passage")
                self.assertFalse(section["open"])

    def test_the_old_overclaims_are_gone(self):
        script = held(CATENA / "catena.js")
        page_source = held(CATENA / "index.html")
        for overclaim in ("not yet acquired", "no text of any",
                          "printed as recorded"):
            self.assertNotIn(overclaim, script)
            self.assertNotIn(overclaim, page_source)
        # No route copy may call a lead row a confirmed work.
        self.assertNotIn("works the acquisition record", script)
        self.assertNotIn("works on the acquisition list", script)

    def test_the_rows_render_unhidden(self):
        page = self.page("acquisition-only")
        self.assertEqual(page["fragmentCount"], 0)
        self.assertEqual(len(page["leads"]), ACQUISITION_ONLY_LEADS)
        # Genesis 1's rows include held works; they are not hidden here.
        self.assertEqual(len(self.page("default")["leads"]), GEN1_LEADS)

    def test_a_low_information_lead_row_claims_nothing_stronger(self):
        page = self.page("held-unrenderable")
        self.assertIn("Fragmenta incerta", page["leads"])
        self.assertNotIn("undefined", " ".join(page["leads"]))
        self.assertEqual(page["sections"]["lead"]["count"], "2")

    LABEL = "Believed to comment here; not checked"

    # The list is of works to look for. The page may not say more of it than
    # that: not that they are missing (some have since been taken), and not
    # that they do comment here.
    NOTE = ("These come from a list of works to look for. Nothing here vouches for them, and the"
            " list has not been checked against the commentary above, so some may be there already.")

    def test_the_rows_render_exact_identity(self):
        leads = _catena_spine('structure/catena/01-gen/001.json')["leads"]
        # Basil and Bede stood here twice, each under two forms of his name.
        self.assertEqual(len(leads), 28)
        shown = self.page("default")["leads"]
        self.assertEqual(self.page("default")["sections"]["lead"]["count"], "28")
        self.assertEqual(sorted(shown), sorted(
            (lead["author"] + ", " if lead.get("author") else "") + (lead.get("title") or "")
            + (" " + str(lead["date"]) if lead.get("date") else "")
            for lead in leads))
        years = [int(one.rsplit(" ", 1)[1]) for one in shown if one[-3:].isdigit()]
        self.assertEqual(years, sorted(years))

    def test_no_count_of_commentary_includes_the_list(self):
        page = self.page("default")
        self.assertEqual(page["tallyText"], _tally(_passages(GEN1_SPINE)))
        self.assertEqual(page["statusText"], _spoken("Genesis 1", _passages(GEN1_SPINE)))


class RightsRenderingTest(ReplayTest):
    """Finding 4, route half — every rights fact the payload supplies renders.

    The Severian chapter spine carries rights and edition credits; its lazy
    text payload carries the controller's licence acknowledgement. The page
    renders every supplied, valid, nonempty typed field through ONE
    point-of-use acknowledgement channel. A malformed value fails safely
    rather than becoming a guessed status.
    """

    def test_the_severian_provenance_prints_everything_the_spine_carries(self):
        opened = self.snapshot("severian-projected", "all-opened")
        self.assertEqual(len(opened["openPassages"]), 5,
                         "five Severian homilies stand on Genesis 1")
        for n in range(5):
            facts = self.source(opened, n)
            self.assertIn("In cosmogoniam homiliae 1-6, Patristic Text Archive edition pta-grc1",
                          facts["Edition"])
            self.assertIn("Berlin-Brandenburgische Akademie der Wissenschaften, 2018", facts["Edition"])
            self.assertIn("Sever J. Voicu", facts["Edition"])
            self.assertEqual(facts["Rights"], "Used under licence")
            self.assertNotIn("not collated", json.dumps(facts))

    def test_provenance_stands_whether_or_not_the_text_loads(self):
        self.assertEqual(len(self.snapshot("voice-held", "start")["fetched"]), 7,
                         "nothing of a passage is asked for before it is opened")
        failed = self.snapshot("fragment-retry", "failed")
        self.assertEqual(failed["fragmentTexts"], [NOT_LOADED_SAID])
        self.assertTrue(self.source(failed)["Edition"])

    def test_no_acknowledgement_suppresses_a_supplied_rights_basis(self):
        """CHANGED PIN: the 2026-08-11 review found the route suppressed a
        recorded rights basis wherever an acknowledgement stood. The record
        supplies both; both print."""
        page = self.snapshot("synthetic-licence", "second-open")
        self.assertEqual(self.source(page, 0)["Basis"],
                         "Recorded basis, rendered beside the acknowledgement.")
        self.assertEqual(self.source(page, 1)["Basis"],
                         "printed because no acknowledgement is recorded")

    def test_a_valid_rights_basis_alone_renders_and_a_late_payload_joins_it(self):
        page = self.snapshot("synthetic-licence", "second-open")
        facts = self.source(page, 1)
        self.assertEqual(facts["Basis"], "printed because no acknowledgement is recorded")
        self.assertEqual(facts["Licence"], "Text-file licence note, CC BY-SA 4.0.")
        self.assertEqual(page["credits"][1], "Latin, the author’s own language · CC BY-SA 4.0")

    def test_a_valid_acknowledgement_alone_renders_alone(self):
        page = self.snapshot("synthetic-licence", "all-open")
        facts = self.source(page, 2)
        self.assertEqual(facts["Licence"], "Only an acknowledgement, no basis.")
        self.assertNotIn("Basis", facts)
        self.assertEqual(facts["Rights"], "Used under licence")
        self.assertIn("Third Edition", facts["Edition"])
        self.assertEqual(page["credits"][2], "Latin, the author’s own language · Licence terms",
                         "terms with no name this page knows are still pointed to")

    def test_two_supplies_render_exactly_one_acknowledgement(self):
        for label in ("first-open", "second-open", "all-open"):
            page = self.snapshot("synthetic-licence", label)
            spine_note = "Greek text by A. Editor, CC BY-SA 4.0; share alike."
            self.assertEqual(page["licences"].count(spine_note), 1, label)
            self.assertNotIn("Payload duplicate that must not render twice.",
                             " ".join(page["licences"]))

    def test_malformed_values_fail_safely_and_hide_nothing_valid(self):
        facts = self.source(self.snapshot("synthetic-licence", "all-open"), 3)
        self.assertEqual(facts["Rights"], "Used under licence")
        self.assertIn("Fourth Edition", facts["Edition"])
        self.assertNotIn("Basis", facts)
        self.assertNotIn("Attribution", facts)
        self.assertNotIn("12345", json.dumps(facts))
        self.assertNotIn("[object Object]", json.dumps(facts))
        self.assertEqual(facts["Licence"], "The recorded licence notice could not be read.")

    def test_absent_metadata_invents_nothing(self):
        # The chapter file supplies no notice. Opening a passage receives
        # exactly its own, and invents no other.
        page = self.snapshot("severian-open", "start")
        self.assertEqual(page["licences"], [])
        opened = self.snapshot("severian-open", "opened")
        self.assertEqual(opened["licences"], [SEVERIAN_BASIS])
        self.assertNotIn("could not be read", json.dumps(self.source(opened)))

    def source(self, page, n=0, version=0):
        return page["openPassages"][n]["sources"][version]["facts"]

    def test_no_terms_are_shown_before_the_words_they_cover(self):
        page = self.snapshot("severian-open", "start")
        self.assertEqual(page["openPassages"], [])
        self.assertEqual(page["licences"], [])
        self.assertEqual(page["credits"], [])

    def test_an_open_passage_prints_its_edition_and_printing(self):
        facts = self.source(self.snapshot("default", "opened"))
        row = next(one for one in _rows(GEN1_SPINE)
                   if one["id"] == self.snapshot("default", "opened")["openIds"][0])
        self.assertTrue(row["edition_published"])
        self.assertEqual(facts["Edition"], row["edition"] + ". " + row["edition_published"])
        self.assertEqual(facts["Rights"], {"licensed": "Used under licence", "public-domain": "Public domain"}[row["rights"]])

    def test_a_recorded_acknowledgement_is_named_above_the_prose(self):
        # Two places: the terms by name in the line above the words, and in
        # full with the edition below them.
        start = self.snapshot("synthetic-licence", "first-open")
        self.assertEqual(start["credits"], ["Greek, the author’s own language · CC BY-SA 4.0"])
        facts = self.source(start)
        self.assertEqual(facts["Licence"], "Greek text by A. Editor, CC BY-SA 4.0; share alike.")
        self.assertEqual(facts["Attribution"], "Attribution: A. Editor, Synthetic Academy")


class HashValidationTest(ReplayTest):
    """Finding 5 — the cited state fails closed, cold and on hashchange.

    Every invalid value is retained in the URL exactly as written, named in a
    visible error state, and answered with recovery; no default is silently
    selected and no stale chapter stands under a broken address.
    """

    def test_an_unknown_book_fails_closed(self):
        self.assert_failed_closed(
            "invalid-book", "#book=Foo&chapter=1&bible=douay-rheims",
            "book=Foo is not a book of this canon")
        self.assertEqual(self.page("invalid-book")["errorSections"][0]["recoveryHref"],
                         "#book=Gen&chapter=1&bible=douay-rheims")

    def test_a_chapter_out_of_range_fails_closed(self):
        self.assert_failed_closed(
            "invalid-chapter", "#book=Gen&chapter=99&bible=douay-rheims",
            "chapter=99 is not a chapter of Genesis, which has 50")

    def test_an_unknown_bible_fails_closed(self):
        self.assert_failed_closed(
            "invalid-bible", "#book=Gen&chapter=1&bible=nope",
            "bible=nope is not a published edition")

    def test_a_malformed_voice_fails_closed(self):
        self.assert_failed_closed(
            "invalid-voice", "#book=Gen&chapter=1&bible=douay-rheims&voice=klingon",
            "voice=klingon is not a voice")

    def test_a_voice_with_no_language_fails_closed(self):
        self.assert_failed_closed(
            "invalid-voice-colon", "#book=Gen&chapter=1&bible=douay-rheims&voice=translation:",
            "voice=translation: is not a voice")

    def test_an_original_carrying_a_language_fails_closed(self):
        # `parseVoiceKey('original:x')` yields voice === original; honouring
        # the fragment of a key rendered a self-contradicting page.
        self.assert_failed_closed(
            "invalid-voice-original-lang",
            "#book=Gen&chapter=1&bible=douay-rheims&voice=original:x",
            "voice=original:x is not a voice")

    def test_a_bookless_out_of_range_chapter_fails_closed_cold(self):
        self.assert_failed_closed(
            "chapter-only-cold", "#chapter=999",
            "chapter=999 is not a chapter of Genesis, which has 50")

    def test_an_out_of_range_chapter_is_ranged_history_independently(self):
        # The correction review found the anchor history-dependent: this
        # address used to be judged against the book the reader was on. It
        # is now judged against the book the ADDRESS resolves to, so the
        # hashchange arrival renders exactly what the cold arrival renders.
        broken = self.snapshot("chapter-only-change", "broken")
        self.assertEqual(broken["hash"], "#chapter=999")
        self.assertTrue(broken["errorSections"])
        self.assertTrue(any(
            "chapter=999 is not a chapter of Genesis, which has 50" in one
            for one in broken["errorSections"][0]["details"]))
        self.assertEqual(broken["fragmentCount"], 0,
                         "the stale Exodus 3 chain must not stand under the broken address")
        self.assertEqual(self.rendered_state(broken),
                         self.rendered_state(self.page("chapter-only-cold")))

    def test_the_invalid_path_seeds_the_voice_control(self):
        self.assertEqual(self.page("invalid-book")["voiceLabels"], ["All languages"])
        with_voice = self.page("invalid-book-with-voice")
        self.assertIn("English translation", with_voice["voiceLabels"])
        self.assertNotIn("(none here)", " ".join(with_voice["voiceLabels"]))
        self.assertEqual(with_voice["voice"], "translation:en")
        self.assertEqual(
            with_voice["errorSections"][0]["recoveryHref"],
            "#book=Gen&chapter=1&bible=douay-rheims&voice=translation:en")

    def test_recovery_keeps_every_sound_value(self):
        # book is broken; chapter and bible are sound and survive; the broken
        # key falls to the default rather than being guessed.
        self.assertEqual(self.page("invalid-chapter")["errorSections"][0]["recoveryHref"],
                         "#book=Gen&chapter=1&bible=douay-rheims")
        self.assertEqual(self.page("invalid-voice")["errorSections"][0]["recoveryHref"],
                         "#book=Gen&chapter=1&bible=douay-rheims")

    def test_the_recovery_link_recovers(self):
        recovered = self.snapshot("invalid-recovery", "recovered")
        self.assertFalse(recovered["errorSections"])
        self.assertEqual(recovered["referenceText"], "Genesis 1")
        self.assertEqual(recovered["fragmentCount"], GEN1_TOTAL)

    def test_an_invalid_hashchange_replaces_rather_than_leaves_stale_content(self):
        broken = self.snapshot("hashchange-invalid", "broken")
        self.assertEqual(broken["hash"], "#book=Gen&chapter=99&bible=douay-rheims")
        self.assertTrue(broken["errorSections"])
        self.assertEqual(broken["fragmentCount"], 0,
                         "the stale chapter must not stand under the broken address")

    def test_the_controls_take_defaults_but_the_page_does_not_render_them(self):
        page = self.page("invalid-book")
        self.assertEqual(page["selectValues"]["book"], "Gen")
        self.assertEqual(page["fragmentCount"], 0)


class VoiceDeepLinkTest(ReplayTest):
    """Finding 5 — the deferred `voice` deep link, ported from the candidate.

    `start()` used to assign the hash's voice before any option carrying it
    existed; the selection read back empty and the reader's URL was rewritten
    without the key they were sent.
    """

    def test_a_voice_the_chapter_holds_is_honoured_and_kept_in_the_hash(self):
        page = self.page("voice-held")
        self.assertEqual(page["voice"], "translation:en")
        self.assertEqual(page["hash"], GEN1 + "&voice=translation:en")
        self.assertEqual(page["hashWrites"], [])
        self.assertEqual(page["fragmentCount"], GEN1_EN)
        self.assertTrue(any(one.startswith("English translation only: ") for one in page["notes"]))

    def test_a_voice_the_chapter_lacks_is_kept_and_named_rather_than_widened(self):
        page = self.page("voice-empty-chapter")
        self.assertEqual(page["voice"], "translation:en")
        self.assertEqual(page["hash"], VOICE_EMPTY_HASH)
        self.assertEqual(page["hashWrites"], [])
        self.assertIn("English translation (none here)", page["voiceLabels"])
        self.assertEqual(page["fragmentCount"], 0)


class UnsupportedVoiceTest(ReplayTest):
    """V3 finding 5/8 — shape is not support.

    `voice=translation:zz` satisfied the two-to-three-lowercase-letter grammar
    and was then carried into the page as though the corpus held a ZZ
    translation and merely had none on this chapter, producing the invented
    claim "none in ZZ translation". A voice naming a language the index holds
    nothing in is a different thing from a voice the chapter lacks, and the
    page must not spend a holding it has never had to describe one.
    """

    UNSUPPORTED = ("unsupported-voice", "unsupported-voice-real-code")

    def test_an_unsupported_voice_fails_closed(self):
        self.assert_failed_closed(
            "unsupported-voice",
            "#book=Gen&chapter=1&bible=douay-rheims&voice=translation:zz",
            "voice=translation:zz is not a voice this corpus holds")

    def test_a_real_but_unheld_language_code_fails_closed_the_same_way(self):
        # `de` is well formed and nameable; the corpus has never held a German
        # fragment, so naming it is exactly the same invention as `zz`.
        self.assert_failed_closed(
            "unsupported-voice-real-code",
            "#book=Gen&chapter=1&bible=douay-rheims&voice=translation:de",
            "voice=translation:de is not a voice this corpus holds")

    def test_an_upper_case_code_is_malformed_rather_than_unsupported(self):
        # `EN` names a language the corpus does hold; it still fails the closed
        # lowercase grammar, and must be refused for the shape, not the set.
        self.assert_failed_closed(
            "invalid-voice-upper",
            "#book=Gen&chapter=1&bible=douay-rheims&voice=translation:EN",
            "voice=translation:EN is not a voice —")

    def test_the_refusal_is_distinct_from_the_malformed_one(self):
        # Three states, not two: malformed shape, supported voice, and a
        # well-formed voice the corpus cannot answer.
        malformed = self.page("invalid-voice")["errorSections"][0]["details"]
        unsupported = self.page("unsupported-voice")["errorSections"][0]["details"]
        self.assertTrue(any("is not a voice —" in one for one in malformed))
        self.assertFalse(any("is not a voice —" in one for one in unsupported))
        self.assertTrue(any("this corpus holds" in one for one in unsupported))
        self.assertFalse(any("this corpus holds" in one for one in malformed))

    def test_no_unsupported_voice_ever_claims_a_holding(self):
        for name in self.UNSUPPORTED:
            page = self.page(name)
            with self.subTest(scenario=name):
                rendered = json.dumps(self.rendered_state(page), ensure_ascii=False)
                for invented in ("ZZ translation", "German translation", "none here", "None here"):
                    self.assertNotIn(invented, rendered)
                self.assertIsNone(page["tallyText"])
                self.assertIsNone(page["empty"])
                self.assertEqual(page["voiceLabels"], ["All languages"])

    def test_the_unsupported_voice_is_dropped_from_the_recovery_route(self):
        # The rest of the address is sound, so recovery keeps it and offers
        # the page without the voice it cannot honour.
        page = self.page("unsupported-voice")
        self.assertEqual(page["errorSections"][0]["recoveryHref"],
                         "#book=Gen&chapter=1&bible=douay-rheims")

    def test_a_supported_voice_survives_a_pass_through_an_unsupported_one(self):
        # supported -> unsupported -> supported, over one live document.
        first = self.snapshot("unsupported-voice-change", "start")
        self.assertEqual(first["voice"], "translation:en")
        self.assertEqual(first["fragmentCount"], GEN1_EN)
        broken = self.snapshot("unsupported-voice-change", "unsupported")
        self.assertEqual(broken["referenceText"], "Address not used")
        self.assertEqual(broken["fragmentCount"], 0)
        back = self.snapshot("unsupported-voice-change", "supported-again")
        self.assertEqual(back["voice"], "translation:en")
        self.assertEqual(back["fragmentCount"], GEN1_EN)
        self.assertEqual(back["hash"], GEN1 + "&voice=translation:en")

    def test_the_supported_set_is_read_from_the_index_not_from_the_key(self):
        # The closed set is Catena-owned runtime truth the route already has,
        # never manufactured from the voice string or from a new request.
        script = held(CATENA / "catena.js")
        # The WHOLE key against the whole keys the corpus holds. A language
        # inventory is not a voice authority: `held[].languages` carries `grc`
        # because Greek stands here as an original, and answering support from
        # it manufactured `translation:grc`.
        # V5 tightened the container the same line reads: `|| []` turned a
        # STRING `voices` into a container whose `.includes` matches by
        # substring, so `translation:e` passed against a corpus holding only
        # `translation:en`. `list()` refuses a scalar outright. The assertion
        # below is the stricter form of the same requirement, not a relaxation.
        # CORRECTED ORACLE (V7). The line this named moved to
        # `catena-model.js` with the rest of the address judgment, and it
        # moved because it was WRONG in a way a source-text assertion could
        # not see: `list(index.voices)` answers `[]` for a voices value nobody
        # can read, so every address was then told this corpus holds no such
        # voice — a negative about the corpus drawn from a parse failure. The
        # requirement is unchanged and the assertion follows it to the file
        # that now carries it: the WHOLE key, against the whole keys the
        # corpus states, read as keys rather than as a container of anything.
        model = held(CATENA / "catena-model.js")
        self.assertIn("!list(bag(voices).keys).includes(voice)", model)
        self.assertNotIn("(index.voices || [])", script + model)
        self.assertNotIn("(one.languages || []).includes(", script + model)
        self.assertEqual(self.page("unsupported-voice")["fetched"],
                         ["structure/catena/index.json", "bibles.json",
                          "structure/paragraphs/index.json"])

class HistoryDeterminismTest(ReplayTest):
    """Finding 5 — Back and Forward both render, deterministically.

    The shared `T.onHashChange` recognises the router's own writes by a
    remembered string (`lastWritten`, shared/browser-core.js:937-961); after
    Back restores a hash the router's write finds it already in place,
    returns early, and the remembered string goes stale — Forward is then
    swallowed. The route now compares the arriving hash against what its
    current state would write, so its own echoes are skipped and every
    reader move renders. The shared swallow itself remains the shared
    owner's to fix.
    """

    def test_stepping_writes_the_new_chapter_to_the_url(self):
        stepped = self.snapshot("back-forward", "stepped")
        self.assertEqual(stepped["hash"], "#book=Gen&chapter=2&bible=douay-rheims")
        self.assertEqual(stepped["referenceText"], "Genesis 2")

    def test_back_restores_the_earlier_chapter(self):
        back = self.snapshot("back-forward", "back")
        self.assertEqual(back["referenceText"], "Genesis 1")
        self.assertEqual(back["selectValues"]["chapter"], "1")
        self.assertEqual(back["hash"], "#book=Gen&chapter=1&bible=douay-rheims")

    def test_forward_after_back_renders_rather_than_being_swallowed(self):
        forward = self.snapshot("back-forward", "forward")
        self.assertEqual(forward["referenceText"], "Genesis 2")
        self.assertEqual(forward["selectValues"]["chapter"], "2")

    def test_an_equivalent_arrival_address_is_never_rewritten(self):
        # Scrambled order, `chapter=01` and `%3A` all parse to the page renders;
        # rewriting any of them would push a history entry Back could only
        # bounce off.
        page = self.page("noncanonical-arrival")
        self.assertEqual(
            page["hash"],
            "#chapter=01&book=Gen&bible=douay-rheims&voice=translation%3Aen")
        self.assertEqual(page["hashWrites"], [])
        self.assertEqual(page["replaced"], [])
        self.assertEqual(page["referenceText"], "Genesis 1")
        self.assertEqual(page["voice"], "translation:en")

    def test_a_partial_arrival_is_completed_in_place_not_by_pushing(self):
        page = self.page("partial-arrival")
        self.assertEqual(page["hashWrites"], [],
                         "arrival normalisation must not push a history entry")
        self.assertEqual(page["replaced"], ["#book=Gen&chapter=1&bible=douay-rheims"])
        self.assertEqual(page["hash"], "#book=Gen&chapter=1&bible=douay-rheims")

    def test_reader_actions_still_push_exactly_one_entry(self):
        # The chapter step is the one page-initiated write in the scenario;
        # the initial canonical arrival and both history moves write nothing.
        page = self.page("back-forward")
        self.assertEqual(page["hashWrites"], ["#book=Gen&chapter=2&bible=douay-rheims"])

    def test_a_hashless_arrival_opens_the_start_page_and_no_chapter(self):
        page = self.page("no-hash-arrival")
        self.assertEqual(page["mode"], "start")
        self.assertEqual(page["hash"], "")
        self.assertEqual(page["hashWrites"], [])
        self.assertEqual(page["replaced"], [])
        self.assertEqual(page["busy"], "false")
        self.assertEqual([one for one in page["fetched"]
                          if "/chapters/" in one or re.search(r"/\d{3}\.json$", one)], [],
                         "nothing of a chapter is downloaded before one is chosen")


class UrlGrammarClosureTest(ReplayTest):
    """Finding 5, second pass — the parser validates the complete multimap.

    A recognized key cited twice is refused even when the citations agree
    (the reader-state contract: a semantic URL key occurs at most once);
    a malformed percent sequence stays literal in URLSearchParams and must
    fail the closed value grammars; and `voice` is a CLOSED grammar — no
    suffix, no whitespace, no second colon. Mixed valid + invalid keys are
    pinned by `invalid-book-with-voice` above.
    """

    def test_an_identical_duplicate_key_fails_closed(self):
        self.assert_failed_closed(
            "duplicate-key-identical", "#book=Gen&book=Gen&chapter=1&bible=douay-rheims",
            "book=Gen, Gen is cited more than once")

    def test_a_contradictory_duplicate_key_fails_closed(self):
        self.assert_failed_closed(
            "duplicate-key-conflicting", "#book=Gen&chapter=1&bible=douay-rheims&book=Foo",
            "book=Gen, Foo is cited more than once")

    def test_malformed_percent_encoding_fails_closed(self):
        # URLSearchParams keeps the undecodable sequence literal; the closed
        # book grammar refuses it, and the address stays as written.
        self.assert_failed_closed(
            "malformed-encoding", "#book=G%ZZen&chapter=1&bible=douay-rheims",
            "book=G%ZZen is not a book of this canon")

    def test_a_voice_with_a_suffix_fails_closed(self):
        self.assert_failed_closed(
            "invalid-voice-suffix", GEN1 + "&voice=translation:en:extra",
            "voice=translation:en:extra is not a voice")

    def test_a_voice_with_whitespace_fails_closed(self):
        self.assert_failed_closed(
            "invalid-voice-space", GEN1 + "&voice=translation:%20en",
            "voice=translation: en is not a voice")

    def test_chapter_zero_fails_closed(self):
        self.assert_failed_closed(
            "chapter-zero", "#book=Gen&chapter=0&bible=douay-rheims",
            "chapter=0 is not a chapter of Genesis, which has 50")

    def test_a_negative_chapter_fails_closed(self):
        self.assert_failed_closed(
            "chapter-negative", "#book=Gen&chapter=-1&bible=douay-rheims",
            "chapter=-1 is not a chapter of Genesis, which has 50")

    def test_a_nonnumeric_chapter_fails_closed(self):
        self.assert_failed_closed(
            "chapter-nonnumeric", "#book=Gen&chapter=two&bible=douay-rheims",
            "chapter=two is not a chapter of Genesis, which has 50")


class HistoryIndependenceTest(ReplayTest):
    """Finding 5, second pass — one invalid URL renders ONE page.

    The correction review found identical invalid addresses rendering
    differently depending on the controls the reader left behind. Every
    arrival now reseeds the controls from the address and the data alone,
    so a cold paste, a hashchange over a valid page, and Back/Forward all
    land on identical rendered state.
    """

    def test_an_invalid_arrival_over_a_valid_page_matches_the_cold_arrival(self):
        over = self.snapshot("invalid-after-navigation", "broken")
        self.assertEqual(self.rendered_state(over),
                         self.rendered_state(self.page("invalid-chapter")))

    def test_back_and_forward_land_on_the_same_invalid_page(self):
        broken = self.snapshot("invalid-back-forward", "broken")
        forward = self.snapshot("invalid-back-forward", "forward")
        self.assertEqual(self.rendered_state(broken), self.rendered_state(forward))
        self.assertEqual(self.rendered_state(forward),
                         self.rendered_state(self.page("invalid-book")))

    def test_a_mixed_invalid_arrival_leaves_no_stale_valid_controls(self):
        over = self.snapshot("invalid-after-navigation", "broken")
        self.assertEqual(over["selectValues"],
                         {"book": "Gen", "chapter": "1", "bible": "douay-rheims"})
        self.assertEqual(over["voiceLabels"], ["All languages"])
        self.assertEqual(over["stepButtons"], [True, False],
                         "the step buttons must reflect the reseeded controls")
        self.assertEqual(over["referenceText"], "Address not used")


class RecoveryFocusTest(ReplayTest):
    """Finding 5 / robustness, second pass — recovery keeps the reader.

    Following the recovery link destroys the link itself; focus must land
    on the reading region (`tabindex="-1"`, the skip-link target), with
    exactly one announcement per state. Recovery through a control keeps
    focus on that control.
    """

    def test_keyboard_recovery_moves_focus_to_the_reading_region(self):
        recovered = self.snapshot("keyboard-recovery", "recovered")
        self.assertFalse(recovered["errorSections"])
        self.assertEqual(recovered["referenceText"], "Genesis 1")
        self.assertEqual(recovered["fragmentCount"], GEN1_TOTAL)
        self.assertEqual(recovered["activeElement"], "reading",
                         "focus must not be stranded on the removed link")

    def test_recovery_announces_the_new_page_exactly_once(self):
        spoken = self.snapshot("keyboard-recovery", "recovered")["statusWrites"]
        self.assertEqual(len(spoken), 2, spoken)
        self.assertIn("The address is unchanged", spoken[0])
        self.assertEqual(spoken[1], _spoken("Genesis 1", _passages(GEN1_SPINE)))

    def test_the_recovered_address_is_the_links_own_text(self):
        recovered = self.snapshot("keyboard-recovery", "recovered")
        self.assertEqual(recovered["hash"], "#book=Gen&chapter=1&bible=douay-rheims")
        self.assertEqual(recovered["hashWrites"], [],
                         "following a link is not a page-initiated write")

    def test_recovery_through_a_control_keeps_focus_on_the_control(self):
        recovered = self.snapshot("control-recovery", "recovered")
        self.assertFalse(recovered["errorSections"])
        self.assertEqual(recovered["referenceText"], "Genesis 2")
        self.assertEqual(recovered["activeElement"], "chapter-select")
        self.assertEqual(recovered["hashWrites"],
                         ["#book=Gen&chapter=2&bible=douay-rheims"],
                         "a reader action pushes exactly one entry")

    def test_an_invalid_arrival_speaks_exactly_once(self):
        self.assertEqual(
            self.page("invalid-book")["statusWrites"],
            ["The address is unchanged; the values not used are listed."])


class AsyncTransactionTest(ReplayTest):
    """Finding 5, second pass — every async completion proves ownership.

    Deferred requests interleave real overtaking navigations: a stale
    success may not repaint, a stale failure may not overwrite, a current
    failure belongs to the route the URL describes, and in a rapid
    A -> B -> C only C commits — in success and failure permutations.
    """

    def test_a_stale_success_does_not_repaint_the_newer_route(self):
        late = self.snapshot("race-stale-success", "a-late")
        self.assertEqual(late["referenceText"], "Genesis 2")
        self.assertEqual(late["hash"], GEN2)
        self.assertFalse(late["errorSections"])
        self.assertEqual(self.rendered_state(late),
                         self.rendered_state(self.snapshot("race-stale-success", "b-committed")))

    def test_a_stale_failure_does_not_erase_the_newer_route(self):
        late = self.snapshot("race-stale-failure", "a-late")
        self.assertEqual(late["referenceText"], "Genesis 2")
        self.assertFalse(late["errorSections"])
        self.assertEqual(late["failed"], [])
        self.assertFalse(any("did not load" in one for one in late["statusWrites"]))
        self.assertEqual(self.rendered_state(late),
                         self.rendered_state(self.snapshot("race-stale-failure", "b-committed")))

    def test_a_failing_action_owns_its_error_and_writes_its_address(self):
        failed = self.snapshot("race-b-fails", "b-failed")
        self.assertEqual(failed["referenceText"], "Genesis 2")
        self.assertEqual(failed["hash"], GEN2, "the URL must still describe B")
        self.assertEqual(failed["hashWrites"], [GEN2],
                         "the failed action still writes its route, once")
        self.assertEqual(failed["statusWrites"][-1], "Genesis 2. The commentary did not load.")
        self.assertEqual([one["column"] for one in failed["failed"]], ["commentary"])
        self.assertEqual(len(failed["verseNumbers"]), 25, "and Genesis 2 can still be read")
        self.assertEqual(failed["fragmentCount"], 0,
                         "no stale Genesis 1 content may stand under the failure")

    def test_a_failing_arrival_owns_its_error_without_a_pushing_write(self):
        failed = self.snapshot("race-b-fails-arrival", "b-failed")
        self.assertEqual(failed["referenceText"], "Genesis 2")
        self.assertEqual(failed["hash"], GEN2)
        self.assertEqual(failed["hashWrites"], [],
                         "an arrival never becomes a pushing write, even failing")
        self.assertEqual(failed["fragmentCount"], 0)

    def test_rapid_navigation_commits_only_the_last_route(self):
        for name in ("race-rapid", "race-rapid-failure"):
            with self.subTest(scenario=name):
                late = self.snapshot(name, "b-late")
                self.assertEqual(late["referenceText"], "Genesis 42")
                self.assertEqual(late["hash"], GEN42)
                self.assertFalse(late["errorSections"])
                self.assertEqual(late["fragmentCount"], GEN42_TOTAL)


class CacheRecoveryTest(ReplayTest):
    """Second pass — a rejected load is evicted, so retry is real.

    The first correction cached rejected spine/text promises forever: the
    page offered "reloading may recover it" while never asking again, and
    the fragment retry re-consumed the same rejection.
    """

    def test_a_failed_spine_is_reasked_on_return_and_recovers(self):
        failed = self.snapshot("spine-retry", "failed")
        self.assertEqual(failed["statusWrites"][-1], "Genesis 1. The commentary did not load.")
        recovered = self.snapshot("spine-retry", "recovered")
        self.assertEqual(recovered["referenceText"], "Genesis 1")
        self.assertEqual(recovered["fragmentCount"], GEN1_TOTAL)
        asked = [one for one in recovered["fetched"]
                 if one == "structure/catena/01-gen/001.json"]
        # Two for the lost connection, which the page tries once more itself.
        self.assertEqual(len(asked), 3, "the return visit must really ask again")

    def test_a_failed_fragment_text_retries_and_recovers(self):
        # By shutting and opening the passage, and by the button in its place.
        for name in ("fragment-retry", "fragment-try-again"):
            with self.subTest(scenario=name):
                failed = self.snapshot(name, "failed")
                self.assertEqual(failed["fragmentTexts"], [NOT_LOADED_SAID])
                recovered = self.snapshot(name, "recovered")
                self.assertEqual(len(recovered["fragmentTexts"]), 1)
                self.assertGreater(len(recovered["fragmentTexts"][0]), 100,
                                   "the passage must show its recovered text")
                asked = [one for one in recovered["fetched"]
                         if one.startswith("structure/catena/text/")]
                # Two for the lost connection, which the page tries once more itself.
                self.assertEqual(len(asked), 3, "the retry must really ask again")

    def test_a_late_text_completion_cannot_touch_the_new_page(self):
        late = self.snapshot("fragment-toggle-race", "late")
        self.assertEqual(late["referenceText"], "Genesis 2")
        self.assertTrue(all(one == "Loading…" for one in late["fragmentTexts"]),
                        "the overtaken completion must not surface anywhere")

    def test_the_button_beside_a_failure_asks_again_in_place(self):
        failed = self.snapshot("spine-try-again", "failed")
        self.assertTrue(failed["failed"][0]["retry"])
        again = self.snapshot("spine-try-again", "again")
        self.assertEqual(again["failed"], [])
        self.assertEqual(again["fragmentCount"], GEN1_TOTAL)
        self.assertEqual(again["hashWrites"], [], "trying again goes nowhere")
        self.assertEqual(again["verseTexts"], failed["verseTexts"], "Scripture is left as it stood")
        self.assertEqual(len([one for one in again["fetched"] if one.endswith("/chapters/Gen/1.json")]), 1)


class BootstrapFailureTest(ReplayTest):
    """Robustness, second pass — a failed bootstrap tells the truth.

    An index or manifest that never arrives used to leave "Loading…"
    standing in the reference and all four selects forever. The failure now
    renders as one, and the single status channel says why, once.
    """

    def test_a_missing_index_leaves_no_permanent_loading(self):
        page = self.page("bootstrap-failure")
        self.assertEqual(page["bookLabels"], ["Unavailable"])
        self.assertFalse(page["staticEntry"], "the failure replaces the static entry")
        self.assertEqual(page["waiting"], [])
        self.assertEqual(page["statusWrites"], [self.SAID])
        self.assertEqual([one["said"] for one in page["failed"]], [self.SAID],
                         "what is announced is also on the page")

    def test_a_missing_manifest_leaves_no_permanent_loading(self):
        page = self.page("bootstrap-bibles-failure")
        self.assertEqual(page["bookLabels"], ["Unavailable"])
        self.assertEqual(page["statusWrites"], [self.SAID])
        self.assertEqual(page["waiting"], [])

    def test_try_again_asks_the_network_again(self):
        failed = self.snapshot("bootstrap-retried", "failed")
        self.assertEqual([(one["said"], one["retry"]) for one in failed["failed"]], [(self.SAID, True)])
        self.assertIsNone(failed["bannerText"], "one failure is said once")
        loaded = self.snapshot("bootstrap-retried", "loaded")
        # Two for the lost connection, which the page tries once more itself.
        self.assertEqual(loaded["fetched"].count("structure/catena/index.json"), 3)
        self.assertEqual(loaded["referenceText"], "Genesis 1")

    SAID = ("The list of books could not be read, so nothing can be opened yet."
            " Check your connection and try again.")


class TypedTruthStateTest(ReplayTest):
    """Finding 8, second pass — one typed state; contradictions impossible.

    A synthetic blocked record used to render "Nothing held here", "No
    commentary ... held yet" and "Held, and not renderable yet" at once,
    because the tally counted only renderable fragments while blocked rows
    rendered separately. Blocked-but-held is HELD: the absence copy may
    appear only when no fragment AND no blocked row is held, and integrity,
    invalid and failed states manufacture no absence labels at all.
    """

    def test_a_blocked_only_chapter_never_claims_nothing_held(self):
        page = self.page("held-unrenderable")
        self.assertIsNone(page["tallyText"])
        self.assertNotIn("We have no commentary", json.dumps(self.rendered_state(page)))
        self.assertEqual(page["sections"]["blocked"]["label"], "We have these, but cannot show them yet")
        self.assertEqual(page["sections"]["blocked"]["count"], "1")
        self.assertIn("None of the commentary we have on Genesis 1 can be shown yet", page["statusText"])

    def test_the_blocked_only_empty_note_points_at_the_held_rows(self):
        self.assertEqual(
            self.page("held-unrenderable")["empty"],
            "None of the commentary we have on Genesis 1 can be shown yet."
            " What it is, and why, stands below.")

    def test_true_absence_still_says_nothing_held(self):
        page = self.page("nothing-held")
        self.assertIsNone(page["tallyText"])
        self.assertEqual(page["empty"], "We have no commentary on Exodus 37 yet.")
        self.assertFalse(page["blocked"])

    def test_an_integrity_failure_manufactures_no_voice_absence(self):
        page = self.page("integrity-404-voice")
        self.assertEqual(page["voiceLabels"], ["All languages", "English translation"])
        self.assertEqual(page["voice"], "translation:en")
        self.assertIsNone(page["empty"])
        self.assertEqual(page["hash"], GEN1 + "&voice=translation:en")

    def test_a_failed_load_manufactures_no_absence_claims(self):
        failed = self.snapshot("race-b-fails", "b-failed")
        self.assertIsNone(failed["tallyText"])
        self.assertIsNone(failed["empty"])
        self.assertFalse([one for one in failed["voiceLabels"] if "none here" in one])

    def test_every_state_keeps_its_own_node(self):
        # Exact state-to-node association: each typed claim renders on the
        # node that carries its `data-state`, and never on another page.
        blocked = self.page("held-unrenderable")
        self.assertEqual(blocked["blocked"],
                         ["Anonymous — Catena in Genesimthe witness is held only "
                          "as page images, and no text has been read off them"])
        self.assertIn("blocked", blocked["dataStates"])
        self.assertNotIn("error", blocked["dataStates"])
        integrity = self.page("integrity-404")
        self.assertIn("error", integrity["dataStates"])
        for absent in ("blocked", "lead", "absence"):
            self.assertNotIn(absent, integrity["dataStates"])
        invalid = self.page("invalid-book")
        self.assertEqual(invalid["dataStates"], ["error"])

    def test_no_state_ever_collapses_into_absence(self):
        """Every scenario and every snapshot of it: rows that cannot be shown
        never stand under "we have no commentary", and a failure or a refused
        address never stands beside a claim that something is absent."""
        seen = Counter()
        for name in self.pages:
            page = self.page(name)
            snaps = [("final", page)] + list(page.get("snapshots", {}).items())
            for label, snap in snaps:
                with self.subTest(scenario=name, snapshot=label):
                    empty = snap["empty"] or ""
                    if snap["blocked"]:
                        seen["blocked"] += 1
                        self.assertNotIn("We have no commentary", empty)
                    failed = [one for one in snap["failed"] if one["column"] != "scripture"]
                    if snap["errorSections"] or failed:
                        seen["failed"] += 1
                        self.assertEqual(empty, "")
                        self.assertIsNone(snap["tallyText"])
                        self.assertEqual(snap["sections"], {})
                        self.assertFalse([one for one in snap["voiceLabels"] if "none here" in one])
        self.assertGreater(seen["blocked"], 5)
        self.assertGreater(seen["failed"], 20)

    def test_blocked_rows_beside_passages_are_never_counted_as_commentary(self):
        page = self.page("blocked-with-held")
        self.assertEqual(page["tallyText"], _tally(_passages(GEN1_SPINE)))
        self.assertEqual(page["fragmentCount"], GEN1_TOTAL)
        self.assertEqual(page["sections"]["blocked"]["count"], "1")
        self.assertEqual(page["sections"]["blocked"]["commentary"], 0)
        self.assertEqual(len(page["blocked"]), 1)


class SeverianRightsTraceTest(ReplayTest):
    """Finding 4, real-payload half — real Severian metadata, end to end.

    The tracked PTA edition record carries the CC BY-SA 4.0 licence basis
    and the Voicu / von Stockhausen / BBAW attribution. The generator carries
    that central notice in each licensed fragment's lazy text payload. The
    trace reads those actual generated files without metadata injection and
    checks their point-of-use acknowledgements over the real Greek text.
    """

    def test_the_tracked_record_really_carries_the_terms(self):
        self.assertIn("CC BY-SA 4.0", SEVERIAN_BASIS)
        self.assertIn("Sever J. Voicu", SEVERIAN_BASIS)
        self.assertIn("Annette von Stockhausen", SEVERIAN_BASIS)
        self.assertIn("Berlin-Brandenburgische Akademie der Wissenschaften",
                      SEVERIAN_BASIS)

    def test_the_spine_stays_small_and_lazy_payloads_carry_the_actual_terms(self):
        # Notices are fetched with words, leaving the chapter spine compact.
        spine = _catena_spine('structure/catena/01-gen/001.json')
        greek = [one for one in spine["fragments"]
                 if one["id"].startswith(SEVERIAN_GREEK_PREFIX)]
        self.assertEqual([one["id"] for one in greek],
                         [SEVERIAN_GREEK_PREFIX + f"homilia-{n}" for n in range(1, 6)])
        severian = spine["sources"][greek[0]["source"]]
        self.assertTrue(all(spine["sources"][one["source"]]["rights"] == "licensed"
                            for one in greek))
        self.assertEqual(severian["language"], "grc")
        self.assertEqual(severian["rights"], "licensed")
        self.assertNotIn("acknowledgement", severian)
        self.assertNotIn("rights_basis", severian)
        self.assertIn("Sever J. Voicu", severian["edition_published"])
        prefix = "passage.severian-of-gabala.in-cosmogoniam-homiliae.pta-grc1-2018."
        for number in range(1, 7):
            payload = _catena_text(prefix + f"homilia-{number}")
            self.assertEqual(payload["acknowledgement"], SEVERIAN_BASIS)
            self.assertGreater(len(payload["text"]), 100)

    def test_the_english_translation_has_its_own_public_domain_rights(self):
        spine = _catena_spine('structure/catena/01-gen/001.json')
        fragment = next(one for one in spine["fragments"] if one["id"] == SEVERIAN_ENGLISH_ID)
        source = spine["sources"][fragment["source"]]
        self.assertEqual(source["language"], "en")
        self.assertEqual(source["rights"], "public-domain")
        self.assertIn("Bareille", source["edition"])
        opened = self.snapshot("severian-english", "opened")["openPassages"][0]
        payload = _catena_text(SEVERIAN_ENGLISH_ID)
        self.assertEqual(opened["texts"][0], payload["text"])
        self.assertEqual(opened["sources"][0]["facts"]["Rights"], "Public domain")
        self.assertNotIn("Licence", opened["sources"][0]["facts"],
                         "no version may borrow the terms of another")
        self.assertNotIn("CC BY", opened["credits"][0])

    def test_the_real_greek_prose_stands_beneath_the_terms(self):
        opened = self.snapshot("severian-projected", "opened")
        self.assertEqual(len(opened["fragmentTexts"]), 1)
        self.assertGreater(len(opened["fragmentTexts"][0]), 100,
                           "the real homily text file renders beneath it")
        self.assertEqual(opened["openPassages"][0]["languages"], ["grc"])

    def test_the_projected_acknowledgement_renders_verbatim_once_per_passage(self):
        opened = self.snapshot("severian-projected", "all-opened")
        self.assertEqual(opened["licences"], [SEVERIAN_BASIS] * 5,
                         "five Severian homilies stand on Genesis 1, each carrying"
                         " the one acknowledgement exactly once")
        self.assertEqual(opened["credits"], ["Greek, the author’s own language · CC BY-SA 4.0"] * 5,
                         "and the terms are named above the words")


class AbsenceDisclosureTest(ReplayTest):
    """Why a work standing here has no English is one step away, never hidden.

    Beside commentary the section is shut and counted. Where the choice of
    language leaves nothing to read, the reasons are the answer, and it opens.
    """

    def test_beside_commentary_the_absences_are_counted_and_one_step_away(self):
        page = self.page("voice-held")
        self.assertEqual(page["sections"]["absence"]["label"], "Works here with no English to show")
        self.assertEqual(page["sections"]["absence"]["count"], "1")
        self.assertFalse(page["sections"]["absence"]["open"])
        self.assertTrue(page["absenceSummary"])
        self.assertEqual(len(page["absenceReasons"]), 1)
        self.assertEqual(len(self.page("typed-absence")["absencePartials"]), 1)

    def test_the_empty_voice_chapter_opens_its_absences(self):
        for name in ("voice-empty-chapter", "typed-absence"):
            page = self.page(name)
            self.assertEqual(page["fragmentCount"], 0)
            self.assertTrue(page["sections"]["absence"]["open"], name)


class RecoveryFailureFocusTest(ReplayTest):
    """A recovery that FAILS keeps the reader.

    Following the way out of a refused address takes away the link the reader
    stands on. Focus goes to the reading region at once, and stays there when
    the chapter that was asked for does not load.
    """

    def test_the_failing_recovery_speaks_once_and_claims_nothing(self):
        failed = self.snapshot("recovery-load-fails", "failed")
        self.assertEqual(len(failed["statusWrites"]), 2, failed["statusWrites"])
        self.assertEqual(failed["statusWrites"][1], "Genesis 1. The commentary did not load.")
        self.assertIn("not an empty chapter", failed["failed"][0]["said"])
        self.assertIsNone(failed["tallyText"])
        self.assertEqual(failed["voice"], "translation:en")
        self.assertEqual(failed["voiceLabels"], ["All languages", "English translation"],
                         "a failed load proves no language absent")

    def test_the_failing_recovery_leaves_the_recovered_address_alone(self):
        failed = self.snapshot("recovery-load-fails", "failed")
        self.assertEqual(failed["hash"], GEN1 + "&voice=translation:en")
        self.assertEqual(failed["hashWrites"], [])
        self.assertEqual(failed["replaced"], [], "the address already describes the failed route")

    def test_the_reader_is_moved_before_the_chapter_arrives(self):
        pending = self.snapshot("recovery-load-fails", "pending")
        self.assertEqual(pending["activeElement"], "reading")
        self.assertEqual(pending["referenceText"], "Genesis 1")
        self.assertEqual(pending["waiting"], ["Loading the Scripture…", "Loading the commentary…"])

    def test_a_failing_recovery_leaves_focus_on_the_reading_region(self):
        failed = self.snapshot("recovery-load-fails", "failed")
        self.assertEqual(failed["activeElement"], "reading")
        self.assertEqual([one["column"] for one in failed["failed"]], ["commentary"])
        self.assertTrue(failed["failed"][0]["retry"])
        self.assertTrue(failed["scriptureShown"], "one file that fails takes nothing else with it")
        self.assertFalse(failed["errorSections"])


class RecoveryFocusVisibilityTest(unittest.TestCase):
    """The integration review's second merge blocker — the ring nobody drew.

    `RecoveryFocusTest` and `RecoveryFailureFocusTest` above assert that
    recovery lands on `#reading`, on both the success and the failure arm, and
    both passed the whole time. They could not see the defect, and the reason
    they could not is worth stating: the replay shim has no cascade and no
    computed style. It reports `activeElement`, which was right; the shared
    shell's `.reading:focus { outline: none }` then out-ranked the universal
    `:focus-visible` rule, and the browser drew nothing. A keyboard reader was
    being moved somewhere the page would not show them.

    So this class asserts nothing itself. It runs the real-Chromium harness
    against the BUILT artifact and reads its report, because a computed
    outline is the only form the claim can honestly take. The harness compares
    the focused region with the same region at rest, measures the ring's
    contrast against the surface behind it from resolved colours, and checks
    the mouse case on a document of its own — Chromium keeps the
    focus-visible state of an element that already had it, so a press tested
    straight after a keyboard recovery would answer a different question.

    Its falsifiability is not assumed: reverting the two corrections in a copy
    of the build makes `absence-rows-read-apart-when-flattened`,
    `recovery-focus-is-visible-in-real-chromium` and
    `failed-recovery-focus-is-visible-in-real-chromium` fail with
    `outline-style is none — this is the reviewed defect` and
    `flattened together: Ambrose of MilanHexameron…`, and nothing else moves.
    """

    HARNESS = ROOT / "tools/tests/catena_recovery_focus_gate.mjs"
    SITE = Path(os.environ.get("TRIPTYCH_REVIEW_ROOT", ROOT / "build/public-alpha/site"))

    #: Every assertion the harness is required to make. A name that stops
    #: being reported is a weakened proof, and the run is checked against this
    #: list rather than against its own output.
    REQUIRED = (
        # blocker 1, in the browser as well as in the shim
        "absence-rows-read-apart-when-flattened",
        # blocker 2, success path
        "recovery-offer-is-a-keyboard-reachable-link",
        "recovery-link-itself-shows-a-focus-ring",
        "recovery-focus-lands-on-the-reading-region",
        "recovery-focus-is-visible-in-real-chromium",
        "the-page-really-recovered-behind-the-ring",
        # blocker 2, no permanent mouse decoration
        "a-mouse-press-on-the-region-draws-no-ring",
        "a-keyboard-arrival-after-the-press-still-draws-the-ring",
        # blocker 2, failure/recovery path
        "the-failing-recovery-offer-is-still-keyboard-reachable",
        "the-recovery-really-failed",
        "failed-recovery-focus-is-visible-in-real-chromium",
        "the-failure-a-reader-is-standing-on-is-the-one-they-can-read",
        "verse-to-commentary-and-back-393",
        "verse-to-commentary-and-back-1024",
        "bulk-expansion-reflects-manual-disclosures-393",
        "bulk-expansion-reflects-manual-disclosures-1024",
        "every-control-fits-a-narrow-page-at-double-text",
    )

    @classmethod
    def setUpClass(cls) -> None:
        cls.source = held(cls.HARNESS)

    def test_the_harness_is_syntactically_valid_javascript(self) -> None:
        if NODE is None:
            raise unittest.SkipTest("node is not installed")
        subprocess.run([NODE, "--check", str(self.HARNESS)], cwd=ROOT, check=True)

    def test_the_harness_depends_on_nothing_outside_the_node_standard_library(self) -> None:
        # This host has no npm and no node_modules, and a proof that cannot be
        # run is not a proof.
        found = re.findall(r"^import\s+[^;]*?from\s+'([^']+)'", self.source, re.M)
        self.assertTrue(found, "the harness imports nothing at all")
        for one in found:
            self.assertTrue(one.startswith("node:"), f"{one} is not a node: builtin")

    def test_the_harness_reads_computed_style_and_not_the_stylesheet(self) -> None:
        # The whole point of the correction's proof: what the BROWSER resolved,
        # taken off the element the browser reports as active. A harness that
        # searched `catena.css` for a selector would pass with the ring still
        # suppressed by the shared shell.
        self.assertIn("getComputedStyle", self.source)
        self.assertIn("document.activeElement", self.source)
        self.assertIn("matches(':focus-visible')", self.source)
        self.assertNotIn("catena.css", self.source)

    def test_the_harness_is_honest_when_it_cannot_observe_anything(self) -> None:
        self.assertIn("const EXIT_NO_BROWSER = 3", self.source)
        self.assertIn("TRIPTYCH_CHROME", self.source)
        self.assertIn("reports nothing rather than reporting a pass", self.source)

    def test_the_harness_asserts_a_difference_and_a_contrast_not_a_colour(self) -> None:
        # A region that always carried a ring would satisfy every absolute
        # assertion and tell a reader nothing, and "sufficient contrast" is a
        # number. Both are read from resolved values, so the stylesheet may say
        # `var(--focus)` and the proof still holds.
        self.assertIn("RESTING_READING", self.source)
        self.assertIn("indistinguishable from the resting state", self.source)
        self.assertIn("0.2126", self.source, "WCAG relative luminance is not computed")
        self.assertIn("contrast.ratio >= 3", self.source)

    def test_real_chromium_shows_the_recovery_focus(self) -> None:
        binary = browser_binary()
        if binary is None:
            raise unittest.SkipTest(
                "no Chromium binary is installed; set TRIPTYCH_CHROME to one "
                "(the repository installer deliberately omits the browser)")
        if not (self.SITE / "catena/index.html").is_file():
            raise unittest.SkipTest(
                "no built Catena page at build/public-alpha/site; run `make public-site`")
        if NODE is None:
            raise unittest.SkipTest("node is not installed")
        environment = dict(os.environ)
        environment.setdefault("TRIPTYCH_CHROME", binary)
        with tempfile.TemporaryDirectory() as directory:
            report_path = Path(directory) / "focus.json"
            finished = subprocess.run(
                [NODE, str(self.HARNESS), "--json-out", str(report_path)],
                cwd=ROOT, env=environment,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.assertIn(finished.returncode, (0, 1),
                          finished.stderr.decode()[-2000:])
            self.assertTrue(report_path.is_file(),
                            finished.stderr.decode()[-2000:])
            report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertTrue(report["chromium"].startswith(("Chrome/", "HeadlessChrome/")),
                        report["chromium"])
        recorded = {one["name"]: one for one in report["assertions"]}
        for name in self.REQUIRED:
            with self.subTest(assertion=name):
                self.assertIn(name, recorded, "the harness stopped making this claim")
                self.assertEqual(recorded[name]["status"], "pass",
                                 recorded[name]["detail"])
        self.assertEqual(report["failures"], [])
        self.assertEqual(report["consoleProblems"], [],
                         "the recovery path must not log an error")
        # The two decisive readings, asserted here as well as in the harness,
        # so the numbers a reviewer needs are in the test that owns the claim.
        for name in ("recovery-focus-is-visible-in-real-chromium",
                     "failed-recovery-focus-is-visible-in-real-chromium"):
            with self.subTest(path=name):
                where = recorded[name]["detail"]["where"]
                self.assertTrue(where["isReading"])
                self.assertTrue(where["matchesFocusVisible"])
                self.assertNotEqual(where["outlineStyle"], "none")
                self.assertGreaterEqual(float(where["outlineWidth"].rstrip("px")), 2.0)
                self.assertEqual(recorded[name]["detail"]["resting"]["outlineStyle"],
                                 "none", "the region must rest without a ring")
                self.assertGreaterEqual(
                    recorded[name]["detail"]["contrast"]["ratio"], 3.0)


class SupersededArrivalVoiceTest(ReplayTest):
    """A choice of language in an address is the reader's until they change it.

    The page used to hold it aside until the chapter had loaded, so a reader
    who acted first could get it back later, in a page that had never shown
    it. It is now in force from the moment the address is read: the control
    shows it, and moving on before the first chapter lands gives exactly the
    page that waiting for it would have given.
    """

    def test_the_overtaken_spine_changes_nothing_when_it_lands(self):
        late = self.snapshot("parked-voice-superseded", "late")
        self.assertEqual(self.rendered_state(late),
                         self.rendered_state(self.snapshot("parked-voice-superseded", "reader")))
        self.assertEqual(late["referenceText"], "Genesis 36")

    def test_the_language_is_shown_as_chosen_before_the_chapter_lands(self):
        parked = self.snapshot("parked-voice-superseded", "parked")
        self.assertEqual(parked["hash"], GEN2 + "&voice=translation:la")
        self.assertEqual(parked["voice"], "translation:la")
        self.assertEqual(parked["referenceText"], "Genesis 2")

    def test_acting_early_gives_the_page_that_waiting_gives(self):
        early = self.snapshot("parked-voice-superseded", "reader")
        waited = self.snapshot("parked-voice-waited", "reader")
        self.assertEqual(early["referenceText"], "Genesis 36")
        self.assertEqual(early["hash"], GEN36 + "&voice=translation:la")
        self.assertEqual(self.rendered_state(early), self.rendered_state(waited))

    def test_the_address_the_control_and_the_words_agree(self):
        reader = self.snapshot("parked-voice-superseded", "reader")
        self.assertEqual(reader["voice"], "translation:la")
        self.assertEqual(reader["voiceLabels"], _voice_labels(GEN36_SPINE, "translation:la"),
                         "the languages of this chapter, and none of the one that was left")
        self.assertIn("Latin translation (none here)", reader["voiceLabels"])
        self.assertIn("in this choice of language: Latin translation", reader["empty"])
        self.assertEqual(reader["emptyActions"], ["Show all languages"])
        self.assertEqual(reader["hashWrites"], [GEN36 + "&voice=translation:la"])


class SelfWriteEchoTest(ReplayTest):
    """The page's own address cannot come back and revert it.

    The page writes an address as soon as a reader acts, and a browser may
    report that change a task later, when the reader has acted again. An
    address that is already the one in force is not an arrival.
    """

    def test_the_echo_lands_after_the_reader_has_already_moved(self):
        pending = self.snapshot("echo-after-action", "pending")
        self.assertEqual(pending["selectValues"]["chapter"], "3")
        self.assertEqual(pending["hash"], GEN3, "the address is the reader's, not the last page drawn")
        self.assertEqual(pending["waiting"], ["Loading the Scripture…", "Loading the commentary…"])

    def test_the_echo_neither_speaks_nor_moves_the_controls(self):
        echo = self.snapshot("echo-after-action", "echo")
        self.assertEqual(echo["selectValues"]["chapter"], "3")
        self.assertEqual(echo["referenceText"], "Genesis 3")
        self.assertEqual(len(echo["statusWrites"]), 2, echo["statusWrites"])
        self.assertEqual(self.rendered_state(echo),
                         self.rendered_state(self.snapshot("echo-after-action", "pending")),
                         "the echo may change nothing at all")

    def test_the_readers_render_still_commits_after_its_own_echo(self):
        page = self.page("echo-after-action")
        self.assertEqual(page["referenceText"], "Genesis 3")
        self.assertEqual(page["selectValues"]["chapter"], "3")
        self.assertEqual(page["fragmentCount"], GEN3_TOTAL)
        self.assertEqual(page["hash"], GEN3)
        self.assertEqual(page["hashWrites"], [GEN2, GEN3], "one entry for each action")
        self.assertEqual(len(page["statusWrites"]), 3, page["statusWrites"])
        self.assertEqual(page["statusWrites"][2], _spoken("Genesis 3", _passages(GEN3_SPINE)))

    def test_the_quiet_echo_stays_inert(self):
        committed = self.snapshot("echo-unmoved", "committed")
        echo = self.snapshot("echo-unmoved", "echo")
        self.assertEqual(self.rendered_state(echo), self.rendered_state(committed))
        self.assertEqual(echo["statusWrites"], committed["statusWrites"],
                         "an echo is silent whether or not the reader moved")
        self.assertEqual(echo["fetched"], committed["fetched"],
                         "and asks for nothing")

class BlockedVoiceClaimTest(ReplayTest):
    """A work that cannot be shown is not an absence.

    Where a chapter has works this page may not show yet, "nothing here" would
    be untrue of them, and their language is not known. The page says that
    they are there, and says of a language only what was read.
    """

    def test_a_blocked_only_chapter_manufactures_no_voice_absence(self):
        page = self.page("blocked-voice-link")
        self.assertEqual(page["voiceLabels"], ["All languages", "English translation"])
        self.assertEqual(page["voice"], "translation:en")
        self.assertEqual(page["hash"], GEN1 + "&voice=translation:en")
        self.assertIsNone(page["tallyText"])
        self.assertEqual(page["empty"], self.CANNOT_SHOW.format("Genesis 1"))
        self.assertEqual(page["sections"]["blocked"]["count"], "1")
        self.assertNotIn("We have no commentary", page["statusText"])

    def test_the_same_holds_for_a_voice_chosen_by_control(self):
        chosen = self.snapshot("blocked-voice-control", "chosen")
        self.assertEqual(chosen["tallyText"], _tally(_passages(GEN1_SPINE, language="en")))
        moved = self.snapshot("blocked-voice-control", "moved")
        self.assertEqual(moved["voice"], "english")
        self.assertEqual(moved["voiceLabels"], ["All languages", "English"])
        self.assertIsNone(moved["tallyText"])
        self.assertEqual(moved["empty"], self.CANNOT_SHOW.format("Genesis 2"))
        self.assertEqual(moved["hash"], GEN2 + "&voice=english")

    def test_with_nothing_blocked_the_provable_absence_is_still_stated(self):
        page = self.page("voice-empty-chapter")
        self.assertIn("English translation (none here)", page["voiceLabels"])
        self.assertIn("in this choice of language: English translation", page["empty"])
        self.assertNotIn("blocked", page["sections"])

    CANNOT_SHOW = ("None of the commentary we have on {} can be shown yet."
                   " What it is, and why, stands below.")

    def test_an_absence_beside_blocked_rows_covers_what_was_read_only(self):
        page = self.page("blocked-beside-unshown-voice")
        self.assertIn("English translation (none here)", page["voiceLabels"])
        self.assertTrue(page["empty"].startswith(
            f"Nothing on {VOICE_EMPTY_LABEL} in this choice of language: English translation."
            f" In other languages there are {VOICE_EMPTY_TOTAL} passages."), page["empty"])
        self.assertEqual(page["sections"]["blocked"]["label"], "We have these, but cannot show them yet")
        self.assertEqual(page["sections"]["blocked"]["count"], "1")
        self.assertIsNone(page["tallyText"])


class MalformedRecordRenderingTest(ReplayTest):
    """Adversarial audit R2, findings F3, F4 and F5 — broken values are not words.

    The typed-value discipline `sound()` covered the rights metadata but not
    the payload's own body (`text`, `basis`, `date_basis`), the lead rows or
    the blocked rows, so a malformed record printed "[object Object]" as a
    father's prose, "Extent — [object Object]" and "Date — 42" as apparatus,
    and "undefined — undefined" as an author. §10's "malformed data is not
    evidence of absence" cuts both ways: it is not renderable fact either
    (§12, fail-safe). Every one of those sinks is typed now, and a sound row
    standing beside the broken ones still renders in full.
    """

    def test_a_malformed_payload_body_renders_nothing_of_itself(self):
        # The page opened a passage, fetched its words and could not read
        # them: it says so, and prints nothing of what it was given.
        opened = self.snapshot("malformed-record", "opened")
        self.assertEqual(opened["fragmentTexts"], [UNREADABLE_SAID])
        facts = opened["openPassages"][0]["sources"][0]["facts"]
        self.assertEqual(facts["Edition"], "Sound Edition")
        self.assertNotIn("Verses covered", facts)
        for artefact in ("[object Object]", "undefined", "NaN", "42"):
            self.assertNotIn(artefact, json.dumps(opened["openPassages"]))

    def test_malformed_lead_rows_render_no_words_and_the_sound_row_does(self):
        page = self.page("malformed-record")
        self.assertEqual(page["leads"], ["Origen, Homiliae in Genesim 240"],
                         "no blank row stands where a record named nothing")
        self.assertEqual(page["sections"]["lead"]["count"], "1", "and none is counted")

    def test_malformed_blocked_rows_name_no_author_and_the_sound_row_does(self):
        page = self.page("malformed-record")
        self.assertEqual(len(page["blocked"]), 1)
        self.assertIn("Anonymous", page["blocked"][0])
        self.assertIn("Catena in Genesim", page["blocked"][0])
        self.assertIn("held only as page images", page["blocked"][0])
        self.assertEqual(page["sections"]["blocked"]["count"], "1")
        self.assertEqual(page["tallyText"], "1 work · 1 passage")
        self.assertEqual(page["statusWrites"], ["Genesis 1. 1 passage of commentary."])

    def test_no_replayed_page_ever_coerces_a_value_into_words(self):
        # The sweep the audit's malformed matrices invite: across every
        # scenario and every snapshot, no rendered projection carries a
        # coercion artefact of a value the record did not supply as text.
        for name in self.pages:
            page = self.page(name)
            snaps = [("final", page)] + list(page.get("snapshots", {}).items())
            for label, snap in snaps:
                with self.subTest(scenario=name, snapshot=label):
                    rendered = json.dumps(self.rendered_state(snap), ensure_ascii=False)
                    for artefact in ("[object Object]", "undefined", "NaN"):
                        self.assertNotIn(artefact, rendered)


class AcknowledgementChannelOrderTest(ReplayTest):
    """A broken notice cannot take the place of a sound one.

    The terms may be supplied with the chapter or with the words. The first
    sound notice stands; an unreadable one is said once, and only while no
    sound one has come.
    """

    def test_a_valid_payload_note_still_renders_behind_a_malformed_spine_note(self):
        self.assertEqual(self.licence("broken-spine-open", 0), "Payload licence note, CC BY-SA 4.0.")
        opened = self.snapshot("acknowledgement-order", "broken-spine-open")
        self.assertEqual(opened["fragmentTexts"], ["Payload words."])
        self.assertNotIn(self.BROKEN, json.dumps(opened["openPassages"], ensure_ascii=False))

    def test_a_malformed_payload_note_displaces_no_valid_spine_note(self):
        page = self.page("acknowledgement-order")
        self.assertEqual(page["fragmentTexts"], ["Payload words.", "Second payload words."])
        self.assertEqual(page["licences"], ["Payload licence note, CC BY-SA 4.0.",
                                            "Spine licence note, share alike."],
                         "exactly one notice on each passage")
        self.assertEqual(page["credits"], ["Latin, the author’s own language · CC BY-SA 4.0",
                                           "Latin, the author’s own language · Licence terms"],
                         "and each is pointed to above the words")

    BROKEN = "The recorded licence notice could not be read."

    def licence(self, label, n):
        return self.snapshot("acknowledgement-order", label)["openPassages"][n]["sources"][0]["facts"].get("Licence")


class StaticDocumentTruthTest(unittest.TestCase):
    """The static document is true without scripts.

    Nothing in it claims to be loading, and every idle control says why. Where
    scripts do run it is hidden until the first page is drawn, so nobody sees
    it flash past; it is never hidden where they do not.
    """

    @classmethod
    def setUpClass(cls) -> None:
        cls.page = held(CATENA / "index.html")

    def test_nothing_static_claims_to_be_loading(self):
        rendered = re.sub(r"<!--.*?-->", "", self.page, flags=re.S)
        self.assertNotIn("Loading", rendered)
        self.assertNotIn("aria-busy", rendered)
        self.assertNotIn('class="placeholder"', rendered)

    def test_the_reference_heading_has_a_name_as_served(self):
        self.assertIn('<h2 class="reference-line" id="reference" tabindex="-1">'
                      'No chapter shown — needs JavaScript</h2>', self.page)

    def test_the_main_region_owns_static_truth_and_browse_entries(self):
        main = self.page[self.page.index("<main"):self.page.index("</main>")]
        self.assertIn("static-entry", main)
        self.assertIn("needs JavaScript", main)
        self.assertIn('href="../sources/"', main)
        self.assertIn('href="../"', main)
        self.assertIn("rights", main)

    def test_the_footer_agrees_with_what_actually_opens(self):
        footer = " ".join(self.page.split())
        self.assertIn("find-in-page searches only what is open", footer)
        self.assertIn("to search all of the commentary, type words where you would type a reference", footer)
        self.assertIn("appears under both chapters, whole", footer)
        self.assertNotIn("opens that group for you", footer)

    def test_the_footer_keeps_its_six_entrances(self):
        for entrance in ("../scripture/", "../liturgy/", "../history/?view=timeline",
                         "../law/", "../sources/", "../texts/", "../encyclicals/"):
            self.assertIn(f'href="{entrance}"', self.page)

    def test_every_idle_control_says_the_truth_as_served(self):
        self.assertEqual(self.page.count('<option value="">Needs JavaScript</option>'), 3)
        self.assertIn('placeholder="Needs JavaScript"', self.page)
        bar = self.page[self.page.index('id="workspace-bar"'):self.page.index('id="view-panel"')]
        for control in re.findall(r"<(?:select|input|button)\b[^>]*>", bar):
            self.assertRegex(control, r"\bdisabled\b", control)

    def test_the_static_words_are_hidden_only_where_scripts_run(self):
        css = held(CATENA / "catena.css")
        scripting = media_block(css, "@media (scripting: enabled)")
        self.assertIn(".static-entry", scripting)
        self.assertIn("visibility: hidden", scripting)
        self.assertNotRegex(without_comments(css).replace(scripting, ""),
                            r"\.static-entry[^{]*\{[^}]*(?:visibility: hidden|display: none)")

    def test_the_page_says_nothing_in_the_project_s_own_terms(self):
        # What a reader sees is in a reader's words, here and in what the scripts say.
        shown = re.sub(r"<!--.*?-->|<[^>]+>", " ", self.page, flags=re.S)
        for name in self.pages_said():
            shown += " " + name
        for term in ("fragment", "renderable", "lead entr", "acquisition", "spine", "payload"):
            with self.subTest(term=term):
                self.assertNotRegex(shown.lower(), r"\b" + term)

    @staticmethod
    def pages_said():
        """The sentences in the page's own scripts: quoted words with a space in them."""
        for name in ("catena.js", "catena-list.js", "catena-passage.js", "catena-scripture.js", "catena-search.js"):
            script = without_comments(held(CATENA / name), script=True)
            for one in re.findall(r"'((?:[^'\\\n]|\\.)*)'", script):
                if re.match(r"^ ?[A-Z][^{}<>=;]* [a-z]", one):
                    yield one


class PrintStylesTest(unittest.TestCase):
    """Browser print is truthful and useful away from the page.

    Paper takes the chapter and the passages that are open: controls and links
    of the screen go, the edition and the choices in force are named in one
    line, and the reading order is that of the document. The site's shared
    print rules do the rest; `bindPrint` names the copy for what it is.
    """

    @classmethod
    def setUpClass(cls) -> None:
        cls.css = held(CATENA / "catena.css")
        cls.page = held(CATENA / "index.html")
        cls.block = media_block(cls.css, "@media print")
        # Every selector of every `display: none !important` rule, one by one.
        cls.hidden = [
            one.strip()
            for match in re.finditer(r"([^{}]+)\{([^{}]*)\}",
                                     without_comments(cls.block))
            if "display: none !important" in match.group(2)
            for one in match.group(1).split(",")]

    def test_the_interaction_chrome_is_hidden(self):
        hidden = " ".join(self.hidden)
        for chrome in (".workspace-bar", ".pane-bar", ".chapter-steps", ".verse-steps", ".author-field",
                       ".passage-actions", ".passage-steps", ".version-switch", ".passage-shut", ".work-more",
                       ".footer-interaction",
                       # Print opens the whole passage, which has these sections in it.
                       ".fragment-snippets"):
            with self.subTest(chrome=chrome):
                self.assertIn(chrome, hidden)
        shared = held(CATENA.parent / "shared/browser-core.css")
        for chrome in (".skip-link", ".banner", ".page-footer-nav"):
            with self.subTest(chrome=chrome):
                self.assertIn(".browser-print-enabled " + chrome, media_block(shared, "@media print"))

    def test_the_footer_split_matches_the_page(self):
        footer = self.page[self.page.index('<div class="page-footer"'):]
        self.assertEqual(footer.count("<p>"), 1, "what the page holds, which prints")
        self.assertEqual(footer.count('<p class="footer-interaction">'), 1)
        self.assertEqual(footer.count('<nav class="page-footer-nav"'), 1)

    def test_pagination_keeps_headings_with_their_content(self):
        shared = media_block(held(CATENA.parent / "shared/browser-core.css"), "@media print")
        self.assertIn("orphans: 3", shared)
        self.assertIn("widows: 3", shared)
        self.assertRegex(shared, r"\.browser-print-enabled h4,\s*\.browser-print-enabled summary \{ break-after: avoid")
        self.assertRegex(self.block, r"\.writing \{[^}]*break-inside: auto",
                         "a long work may run over a page rather than leave one empty")

    def test_the_scripture_locus_is_a_heading(self):
        self.assertEqual(self.page.count("<h1"), 1)
        self.assertRegex(self.page, r'<h2 class="reference-line" id="reference"[^>]*>')

    def test_the_reading_order_returns_to_document_flow(self):
        self.assertRegex(self.block, r"\.reading\[data-layout\] \{ display: block; \}")
        self.assertRegex(self.block, r"\.scripture-column \{ position: static;[^}]*max-height: none; overflow: visible")

    def test_the_printed_page_names_its_edition_and_its_choices(self):
        # The controls that name them do not print, so one line does.
        script = held(CATENA / "catena.js")
        start = script.index("identity: () =>")
        identity = script[start:script.index("prepare:", start)]
        for said in ("reference.textContent", ".label", "P.voiceName(state.voice)", "page.nameOf(state.only)"):
            self.assertIn(said, identity)

    def test_the_only_focus_ring_asks_for_the_shared_colour(self):
        # The shared sheet hides the ring of a reading region, and this page
        # moves focus there itself, so the page asks for the ring back, for the
        # keyboard only, in the shared colour. No other ring is touched.
        rules = [(selector.strip(), body.strip()) for selector, body in
                 re.findall(r"([^{}]*:focus[^{}]*)\{([^{}]*)\}", without_comments(self.css))
                 if "outline" in body]
        self.assertEqual(rules, [(".catena-page .reading:focus-visible",
                                  "outline: 3px solid var(--focus); outline-offset: 4px;")])
        self.assertNotIn("outline: none", without_comments(self.css))
        self.assertNotIn("outline: 0", without_comments(self.css))

    def test_the_printed_copy_is_named_for_what_it_is(self):
        core = held(CATENA.parent / "shared/browser-core.js")
        self.assertIn("Flowed browser copy", core)
        self.assertIn("T.bindPrint({ root: reading", held(CATENA / "catena.js"))

    def test_what_is_shut_does_not_print_as_if_it_were_empty(self):
        self.assertIn(".tier:has(> .tier-body[hidden]) { display: none; }", self.block)


class ForcedColorsTest(unittest.TestCase):
    """What a colour says on this page is said again where colours are forced.

    The chosen verse, the mark beside the verses of the open passage and the
    pressed button are drawn in the system's own highlight.
    """

    @classmethod
    def setUpClass(cls) -> None:
        cls.css = held(CATENA / "catena.css")
        cls.block = media_block(cls.css, "@media (forced-colors: active)")

    def test_focus_is_left_to_the_shared_sheet_here_too(self):
        self.assertNotIn(":focus", self.block)

    def test_presence_and_absence_stay_apart_by_line_style(self):
        dashed = re.findall(r"([^{}]+)\{[^{}]*dashed[^{}]*\}", without_comments(self.css))
        self.assertEqual(len(dashed), 1, dashed)
        for name in (".tier-absence", ".tier-blocked", ".tier-lead"):
            self.assertIn(name, dashed[0])
        for name in (".writing", ".passage-row", ".tier-direct"):
            self.assertNotIn(name, dashed[0])

    def test_each_state_carried_by_colour_has_a_forced_form(self):
        for selector in (".verse-chosen", ".extent-rule", '.version-choice[aria-pressed="true"]',
                         ".pane-choice[aria-current]"):
            with self.subTest(selector=selector):
                self.assertRegex(self.block, re.escape(selector) + r"[^{]*\{[^}]*Highlight")

    def test_a_supplied_paragraph_is_marked_by_a_sign(self):
        self.assertRegex(self.css, r'\.passage-paragraph\.projected::before \{ content: "¶ "')


class ComposedButNotSimplifiedTest(unittest.TestCase):
    """The look of the page keeps its distinctions.

    It takes the site's own colours and faces, and what is not commentary here
    never looks like commentary.
    """

    @classmethod
    def setUpClass(cls) -> None:
        cls.css = held(CATENA / "catena.css")

    def test_no_second_palette_lives_in_this_stylesheet(self):
        for name in ("catena.css", "catena-search.css"):
            css = without_comments(held(CATENA / name))
            with self.subTest(sheet=name):
                self.assertNotIn(":root", css)
                self.assertEqual(re.findall(r"#[0-9a-fA-F]{3,8}\b(?![^{}]*\{)|\brgba?\(|\bhsla?\(", css), [])
                self.assertNotIn("@import", css)
                self.assertNotIn("url(", css)

    def test_what_is_not_commentary_stands_apart_from_it(self):
        blocks = declarations_for(self.css.replace(":is(.tier-absence, .tier-blocked, .tier-lead) .tier-head", ".set-apart"),
                                  ".set-apart")
        self.assertEqual(len(blocks), 1)
        self.assertIn("border-top: 1px dashed", blocks[0])

    def test_a_touch_finds_every_control(self):
        # Verse numbers are small on the page and at least 24 px to the finger.
        css = self.css
        self.assertRegex(css, r"\.verse-trigger::before \{[^}]*width: max\(100%, 1\.75rem\); height: 1\.75rem")
        phone = media_block(css, "@media (max-width: 47.5rem)")
        self.assertRegex(phone, r"\.text-button, \.version-choice, \.tier-toggle[^{]*\{ min-height: var\(--control-min\)")

    def test_motion_is_left_out_for_those_who_ask(self):
        self.assertIn("animation: none", media_block(self.css, "@media (prefers-reduced-motion: reduce)"))


class CompositionTest(ReplayTest):
    """How a chapter stands when it opens."""

    def test_every_passage_waits_closed(self):
        page = self.snapshot("default", "start")
        self.assertTrue(page["rows"])
        self.assertFalse(any(one["open"] for one in page["rows"]))
        self.assertEqual([one for one in page["fetched"] if "/text/" in one], [],
                         "and no words are fetched before they are asked for")

    def test_the_author_choice_stands_open_to_everyone(self):
        page = self.snapshot("default", "start")
        self.assertEqual(page["authorOptions"][0], f"All authors ({len(page['authorOptions']) - 1})")
        self.assertEqual(page["authorChosen"], "")

    def test_a_narrow_page_is_the_same_page(self):
        wide, narrow = self.snapshot("default", "start"), self.page("narrow")
        for key in ("works", "tiers", "rows", "tallyText", "verseNumbers", "statusWrites"):
            with self.subTest(key=key):
                self.assertEqual(narrow[key], wide[key])

    def test_scripture_stands_beside_the_commentary_on_a_wide_page(self):
        css = held(CATENA / "catena.css")
        wide = media_block(css, "@media (min-width: 60rem)")
        self.assertIn("grid-template-columns: minmax(0, 5fr) minmax(0, 7fr)", wide)
        self.assertIn("position: sticky", wide)
        self.assertIn("overflow-y: auto", wide)

    def test_the_two_columns_are_named_regions(self):
        classes = self.page("default")["classes"]
        self.assertIn("scripture-column", classes)
        self.assertIn("commentary-column", classes)
        script = held(CATENA / "catena.js")
        self.assertIn("region('scripture-column', 'Scripture')", script)
        self.assertIn("region('commentary-column', 'Commentary')", script)

    def test_every_choice_of_what_to_show_is_kept_in_the_page(self):
        scripture = self.snapshot("arrangement", "scripture-only")
        self.assertEqual(scripture["layout"], "scripture")
        self.assertIn("layout=scripture", scripture["hash"])
        self.assertTrue(scripture["rows"], "the other column is hidden, not thrown away")


class TypedStateTest(ReplayTest):
    """Every state the corpus can put on this page, still told apart.

    Commentary, a work to look for, a work with no translation to show, a
    numbering that is not settled, a work that cannot be shown yet and an
    error are six different claims. Each keeps its own words and a
    `data-state` where the page would otherwise carry the difference only in
    its look.
    """

    def test_a_numbering_refusal_refuses_rather_than_guesses(self):
        # SYNTHETIC: every chapter now has a settled correspondence.
        page = self.page("numbering-unsettled")
        self.assertEqual(page["refusalCount"], 1)
        self.assertIn("Where this chapter begins and ends in this edition is not settled.", page["refusal"])
        self.assertIn("follows the Vulgate’s verses", page["refusal"])
        self.assertIn("will not guess where they fall in King James", page["refusal"])

    def test_each_state_carries_its_typed_attribute(self):
        self.assertIn("lead", self.page("default")["dataStates"])
        self.assertIn("absence", self.page("voice-held")["dataStates"])
        self.assertIn("refusal", self.page("numbering-unsettled")["dataStates"])
        self.assertIn("blocked", self.page("held-unrenderable")["dataStates"])
        self.assertIn("error", self.page("integrity-404")["dataStates"])
        self.assertIn("error", self.page("invalid-book")["dataStates"])

    def test_the_shared_refusal_umbrella_stays_neutral(self):
        # V3 review, "Fail-closed presentation": one styled error surface may
        # be reused, but its SHARED copy — reference line, heading, status
        # write — must not diagnose. "address could not be read" was untrue of
        # a value that parsed cleanly and is merely unsupported, and "names
        # what the page does not have" asserted a holdings negative for an
        # address refused on SHAPE. The umbrella states the outcome; only the
        # per-value detail states the reason. A regression re-diagnoses here.
        for name in ("unsupported-voice-greek", "invalid-book"):
            with self.subTest(scenario=name):
                page = self.page(name)
                error = page["errorSections"][0]
                umbrella = " ".join(
                    [error["heading"], page["referenceText"]] + page["statusWrites"])
                for claim in ("could not be read", "not recognised", "invalid",
                              "does not have", "unreadable"):
                    self.assertNotIn(claim, umbrella,
                                     f"{claim!r} diagnoses in shared copy: {umbrella!r}")
                # The reason survives, typed, on the value it belongs to.
                self.assertTrue(any("is not a" in one for one in error["details"]),
                                error["details"])

    def test_each_state_keeps_a_class_of_its_own(self):
        seen: set[str] = set()
        for name in self.pages:
            page = self.page(name)
            for snap in [page, *page["snapshots"].values()]:
                seen |= {one for names in snap["classes"] for one in names.split()}
        for name in ("passage-row", "tier-direct", "tier-passing", "tier-bookwide", "tier-lead", "tier-blocked",
                     "tier-absence", "refusal", "paragraph-note", "passage-paragraph", "projected", "column-note",
                     "nothing", "failed", "waiting", "catena-error", "passage-source"):
            with self.subTest(**{"class": name}):
                self.assertIn(name, seen)

    def test_an_open_passage_gives_its_words_and_its_source(self):
        page = self.page("default")
        self.assertEqual(len(page["fragmentTexts"]), 1)
        self.assertGreater(len(page["fragmentTexts"][0]), 40)
        facts = page["openPassages"][0]["sources"][0]["facts"]
        for term in ("Edition", "Rights"):
            self.assertTrue(facts[term], term)
        self.assertNotIn("Checked", facts, "a verified record needs no warning")
        unverified = self.snapshot("synthetic-licence", "first-open")["openPassages"][0]["sources"][0]["facts"]
        self.assertEqual(unverified["Checked"], "inspected; not compared with the printed page")

    def test_a_passage_that_crosses_a_chapter_boundary_says_so(self):
        places = [one["place"] for one in self.page("default")["rows"]]
        crossing = [one for one in places if re.search(r"\d+:\d+–\d+:\d+", one)]
        self.assertTrue(crossing, "Genesis 1 has passages that run into Genesis 2")

    def test_the_page_says_whose_the_language_is(self):
        self.assertIn("Latin", self.page("default")["languages"])
        self.assertEqual(self.page("severian-open")["snapshots"]["opened"]["credits"][0].split(" · ")[0],
                         "Greek, the author’s own language")
        self.assertIn("English", self.page("default")["voiceLabels"])

    def test_what_cannot_be_shown_keeps_its_own_heading_and_reason(self):
        """SYNTHETIC fixture: no tracked chapter has such a row yet."""
        page = self.page("held-unrenderable")
        self.assertEqual(page["sections"]["blocked"]["label"], "We have these, but cannot show them yet")
        self.assertEqual(len(page["blocked"]), 1)
        self.assertIn("Catena in Genesim", page["blocked"][0])
        self.assertIn("held only as page images", page["blocked"][0])
        self.assertEqual(page["sections"]["lead"]["label"], "Believed to comment here; not checked")
        for section in page["sections"].values():
            self.assertEqual(section["commentary"], 0)


@unittest.skipUnless(NODE, "Node is required")
class CommentaryDiscoveryTest(unittest.TestCase):
    def probe(self, script):
        subprocess.run([NODE, "-e", "const assert=require('node:assert/strict'); "
                        "const M=require(process.argv[1]);\n" + script,
                        str(CATENA / "catena-model.js")], check=True)

    def test_only_positive_chapter_evidence_in_canon_order_is_offered(self):
        self.probe("""
            const books = [{token:'Gen', name:'Genesis', chapters:50},
                           {token:'Ps', name:'Psalms', chapters:150}];
            const chapter = (n, f, e) => ({chapter:n, fragments:f, english:e});
            const gen = {token:'Gen', present:[1,2,3,4], commentary_chapters:[
                chapter(3,3,0), chapter(1,5,2), chapter(2,0,0), chapter(4,1,2),
                chapter(5,3,1), chapter(6,'3',2)]};
            const ps = {token:'Ps', present:[1,2]};
            assert.deepEqual(M.commentaryHoldings({held:[ps,gen]}, books),
               [{token:'Gen', name:'Genesis', chapters:[chapter(1,5,2),chapter(3,3,0)]}]);
            assert.deepEqual(M.commentaryHoldings({held:[ps]}, books), []);
            assert.deepEqual(M.commentaryHoldings({held:[gen,gen]}, books), []);
            gen.commentary_chapters.push(chapter(1,1,0));
            assert.deepEqual(M.commentaryHoldings({held:[gen]}, books)[0].chapters,[chapter(3,3,0)]);
        """)

    def test_only_an_identified_english_passage_of_the_same_admitted_work_resolves(self):
        self.probe("""
            const link = (passage_id, coverage='excerpt', basis='Reviewed evidence') =>
                ({passage_id, coverage, basis});
            const record = (id, language, work_id='work.one') => ({id, language, work_id});
            const source = {...record('source','la'), english_versions:[
                link('target'), link('unrelated'), link('duplicate'), link('french'), link('missing'),
                link('bad','typo'),link('unfounded','whole',''),link('../unsafe'),
                link('ambiguous','excerpt'),link('ambiguous','whole')]};
            const file = {fragments:[source,record('target','en'),record('unrelated','en','work.other'),
                 record('french','fr'),record('duplicate','en'),record('duplicate','en'),record('ambiguous','en')],
                 text_prefix:'structure/catena/text/',sources:{},leads:[],blocked:[],refusals:{}};
            const rows = M.chapterFragments(file);
            assert.deepEqual(M.englishVersions(rows[0],rows),
                [{fragment:rows[1],coverage:'excerpt',basis:'Reviewed evidence'}]);
            assert.deepEqual(M.pairedVersions(rows[1], rows),
                [{fragment:rows[0],coverage:'excerpt',basis:'Reviewed evidence'}]);
            assert.deepEqual(M.pairedVersions(rows[1], M.chapterFragments({...file})), []);
            assert.deepEqual(M.pairedVersions(rows[4], rows), []);
            assert.deepEqual(M.pairedVersions(rows[2], rows), []);
            const reverseFile = {...file,fragments:[source, record('target','en'),
                {...source,id:'another',language:'grc'},
                {...source,id:'twice'}, {...source,id:'twice'}]};
            const reverse = M.chapterFragments(reverseFile);
            assert.deepEqual(M.pairedVersions(reverse[1], reverse).map(v => v.fragment.id),
                ['source','another']);
            const unopenable = M.chapterFragments({...file,text_prefix:'../untrusted/'});
            assert.deepEqual(M.pairedVersions(unopenable[1], unopenable), []);
            const noSourceText = M.chapterFragments({fragments:[
                source, {...record('target','en'),text_path:'structure/catena/text/target.json'}],
                sources:{},leads:[],blocked:[],refusals:{}});
            assert.deepEqual(M.pairedVersions(noSourceText[1], noSourceText), []);
            assert.deepEqual(M.englishVersions(rows[0], M.chapterFragments({...file})), []);
            assert.deepEqual(M.englishVersions({}, rows), []);
        """)

    def test_bounded_translation_search_stays_distinct_from_a_rights_bar_or_unsearched_work(self):
        self.probe("""
            const file = {fragments:[{id:'fixture', source:'1'}], sources:{
                '1':{work_id:'work.one', work:'A work', author:'An author', language:'la'}},
                leads:[], blocked:[], refusals:{}};
            const entry = {language:'en', finding:'no-verified-translation',
                reason:'The consulted editions did not establish a publishable counterpart.'};
            const rows = M.absenceRows({absences:{'work.one':[entry]}}, file, 'en');
            assert.equal(rows.length, 1);
            assert.equal(rows[0].reason, entry.reason);
            assert.equal(rows[0].offer, '');
            assert.equal(M.absenceSummary(rows,'English'), 'one work standing here has been ' +
                'surveyed for English without a translation verified for inclusion');
        """)

class PayloadTest(ReplayTest):
    """What the page costs a reader, and what it does not cost them."""

    def test_an_invalid_address_costs_only_the_indexes(self):
        self.assertEqual(sorted(self.page("invalid-book")["fetched"]), [
            "bibles.json",
            "structure/catena/index.json",
            "structure/paragraphs/index.json",
        ])

    def test_every_file_of_the_page_holds_its_ceiling(self):
        files = {one.name for one in CATENA.iterdir() if one.suffix in (".js", ".css", ".html")}
        self.assertEqual(files, {*SIZE_GZ, *SEARCH_GZ}, "a file of the page has no ceiling")
        named = set(re.findall(r'(?:src|href)="(catena[a-z-]*\.(?:js|css))"', held(CATENA / "index.html")))
        self.assertEqual(named, set(SIZE_GZ) - {"index.html"}, "the search is asked for with the first search")
        for name, most in {**SIZE_GZ, **SEARCH_GZ}.items():
            with self.subTest(file=name):
                self.assertLessEqual(gz(held(CATENA / name)), most, f"{name} is {gz(held(CATENA / name))} B gzipped")

    def test_the_largest_chapters_are_drawn_within_the_node_budget(self):
        for name in ("default", "voice-held", "narrow"):
            with self.subTest(scenario=name):
                page = self.page(name)["snapshots"].get("start") or self.page(name)
                self.assertLessEqual(page["nodes"], NODE_BUDGET)
                for tier in page["tiers"]:
                    self.assertLessEqual(tier["rows"], ROW_BUDGET, tier)
        self.assertGreater(GEN1_TOTAL, 500, "a small chapter would prove nothing")

    def test_a_first_load_fetches_one_chapter_and_nothing_of_its_passages(self):
        quiet = self.snapshot("voice-held", "start")["fetched"]
        self.assertEqual(sorted(quiet), sorted([
            "structure/catena/index.json",
            "bibles.json",
            "structure/paragraphs/index.json",
            "structure/catena/scripture/01-gen.json",
            "structure/catena/01-gen/001.json",
            "structure/paragraphs/douay-rheims/01-gen/001.json",
            "douay-rheims/chapters/Gen/1.json",
        ]))
        opened = self.snapshot("default", "opened")["fetched"]
        self.assertEqual(len(opened), len(quiet) + 1)
        self.assertTrue(opened[-1].startswith("structure/catena/text/"))


class FrozenContractTest(ReplayTest):
    """What this lane was not allowed to move, and did not."""

    def test_the_name_joiner_consumes_nothing_it_is_given(self):
        """CORRECTED ORACLE (V7). This pinned a precondition that expired.

        V3 rewrote `joinNames` to `pop()` rather than `slice()` to buy bytes
        in the page, which left a caller's array emptied as a side effect; the
        precondition — every caller hands it a freshly mapped array — was
        pinned here as a source-text scan of `src/web/browser/catena/catena.js`
        because the ceiling left no room to say it in a comment.

        V5 moved the function to `src/web/browser/catena/catena-model.js`,
        which carries no ceiling, and restored the non-mutating form. The
        precondition has not held since, and the assertion went on passing
        because it read the SHAPE of two call sites rather than the property
        they existed to protect. V7 moved both call sites into the model with
        the sentences they compose, and the scan then found nothing to check
        and failed on the count — which is the first time it has said anything
        true about `joinNames` since V5.

        So it asks the real question, of the real function, by running it:
        does it leave its argument alone? The file's own doctrine is that a
        source-text assertion is the fallback for what a replay cannot reach,
        and this is reachable.
        """
        answer = subprocess.run(
            [NODE, "-e",
             "const M = require(process.argv[1]);"
             "const given = ['Latin', 'Greek', 'English'];"
             "const said = M.joinNames(given);"
             "process.stdout.write(JSON.stringify("
             "{said: said, after: given}));",
             str(CATENA / "catena-model.js")],
            capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(0, answer.returncode, answer.stderr)
        answer = json.loads(answer.stdout)
        self.assertEqual(answer["said"], "Latin, Greek and English")
        self.assertEqual(answer["after"], ["Latin", "Greek", "English"],
                         "joinNames consumed the list it was given")

    def test_the_one_cross_entrance_link_still_points_where_it_did(self):
        page = self.snapshot("default", "opened")
        self.assertTrue(page["linkHref"].startswith("../sources/#passage=passage."))
        self.assertEqual(page["linkText"], "Open in the Source Library")

    def test_the_catena_tree_still_reaches_exactly_one_other_entrance(self):
        hits = set()
        for source in sorted(CATENA.glob("*.js")):
            hits |= set(re.findall(r"'(\.\./[a-z][^']*)'", held(source)))
        self.assertEqual(hits, {"../sources/#passage="})

    def test_the_model_names_no_part_of_a_document(self):
        source = without_comments(held(CATENA / "catena-model.js"), script=True)
        for name in ("document", "window", "HTMLElement", "querySelector"):
            with self.subTest(name=name):
                self.assertNotIn(name, source)

    def test_the_legacy_language_key_is_refused_and_named(self):
        # `language` belongs to a search. A chapter says that it does not use
        # it, as it says of every name it does not know.
        self.assert_failed_closed("legacy-language", GEN1 + "&language=en", "language=en")
        self.assertEqual(self.page("legacy-language")["voice"], "")
        self.assert_failed_closed("misspelt-key", "#Book=John&chapter=3", "Book=John")


class ExactVoiceKeyTest(ReplayTest):
    """The V3 defect, and the distinction it destroyed.

    Support, language existence and chapter availability are three different
    questions. V3 answered the first with the second: `index.held[].languages`
    carries `grc` because Greek stands in this corpus as an ORIGINAL, and from
    that V3 concluded a Greek translation was supported and rendered "Greek
    translation — none here" — a statement about holdings nobody has.
    """

    def test_a_greek_translation_fails_closed(self):
        self.assert_failed_closed(
            "unsupported-voice-greek",
            "#book=Gen&chapter=1&bible=douay-rheims&voice=translation:grc",
            "voice=translation:grc is not a voice this corpus holds")

    def test_the_greek_refusal_never_claims_a_holding(self):
        # No absence and no holding may be stated for a language no translation
        # here is in: the address is refused, and nothing else is said of it.
        page = self.page("unsupported-voice-greek")
        self.assertEqual(page["voiceLabels"], ["All languages"])
        for said in page["statusWrites"] + page["notes"] + [page["empty"] or ""]:
            self.assertNotIn("Greek", said)

    def test_the_second_supported_translation_is_honoured(self):
        # `translation:la` is supported alongside English. Support is not a
        # synonym for English, and the exact set must carry it.
        page = self.page("voice-latin")
        self.assertEqual(page["voice"], "translation:la")
        self.assertEqual(page["hashWrites"], [])
        self.assertFalse(page["errorSections"])
        self.assertEqual(page["fragmentCount"], GEN1_LA)

    def test_a_voice_naming_no_language_is_malformed(self):
        self.assert_failed_closed(
            "voice-empty-language",
            "#book=Gen&chapter=1&bible=douay-rheims&voice=translation:",
            "voice=translation: is not a voice")

    def test_a_second_delimiter_is_malformed(self):
        # Malformed by SHAPE, not unsupported by set: the two refusals are
        # different findings and must not collapse into one.
        self.assert_failed_closed(
            "voice-extra-delimiter",
            "#book=Gen&chapter=1&bible=douay-rheims&voice=translation:en:extra",
            "voice=translation:en:extra is not a voice")

    def test_the_refusal_does_not_strand_the_reader_s_supported_voice(self):
        greek = self.snapshot("unsupported-greek-change", "greek")
        self.assertEqual(greek["referenceText"], "Address not used")
        self.assertEqual(greek["fragmentCount"], 0)
        self.assertEqual(greek["busy"], "false")
        back = self.snapshot("unsupported-greek-change", "supported-again")
        self.assertEqual(back["voice"], "translation:en")
        self.assertEqual(back["fragmentCount"], GEN1_EN)
        self.assertEqual(back["busy"], "false")

    def test_the_published_projection_is_the_exact_key_set(self):
        # The languages the index offers are those its chapters have, no more
        # and no fewer: `original` once, whatever languages the authors wrote.
        index = json.loads(
            (browser_data_root(ROOT) / 'structure/catena/index.json').read_text(encoding="utf-8"))
        held = set()
        for spine in _all_catena_spines():
            for source in (spine.get("sources") or {}).values():
                held.add("original" if source["voice"] == "original"
                         else f"translation:{source['language']}")
        self.assertEqual(index["voices"], sorted(held))
        self.assertIn("translation:es", held)
        self.assertNotIn("translation:grc", index["voices"])


class TypedStructureBoundaryTest(ReplayTest):
    """The nine sinks the V3 review left open, driven at once.

    One boundary, not nine special cases: unknown or malformed structured data
    must not become visible prose, a filter, a label, a count, or terminal
    state. Every malformed value in the fixture stands beside a sound one,
    because the requirement is not that garbage is withheld — it is that
    withholding garbage costs no valid fact and strands no render.
    """

    def test_the_region_never_stays_busy(self):
        # THE TERMINAL RULE. Non-list `leads`, `blocked` and `refusals` all
        # threw out of the render tail, which stood outside the funnel.
        page = self.page("malformed-structure")
        self.assertEqual(page["busy"], "false")
        self.assertTrue(page["statusWrites"], "the render must still announce")

    def test_malformed_extent_members_state_no_locus(self):
        # A line says where its passage stands, or that no verse can be given.
        page = self.page("malformed-structure")
        self.assertEqual([one["place"] for one in page["rows"]], ["1:1", "no verse", "no verse", "no verse"])

    def test_no_boundary_crossing_is_claimed_from_a_malformed_extent(self):
        page = self.page("malformed-structure")
        self.assertFalse([one["place"] for one in page["rows"] if "–" in one["place"]])

    def test_a_scalar_translator_container_attributes_nobody(self):
        shown = json.dumps(self.rendered_state(self.page("malformed-structure")), ensure_ascii=False)
        self.assertNotIn("Not A List", shown)

    def test_a_malformed_language_never_becomes_a_voice_or_a_url(self):
        page = self.page("malformed-structure")
        self.assertEqual(page["voiceLabels"], ["All languages", "English", "English translation"])
        for written in page["hashWrites"]:
            self.assertNotIn("object", written)

    def test_valid_siblings_survive_every_malformed_neighbour(self):
        page = self.page("malformed-structure")
        self.assertEqual(sorted((one["author"].split(" " + (one["work"] or "\0"))[0], one["work"]) for one in page["works"]), [
            ("Author not named", "Nameless Work One"), ("Author not named", "Nameless Work Two"),
            ("Scalar Author", "Scalar Work"), ("Sound Author", "Sound Work")])

    def test_absence_counts_and_words_are_one_typed_value(self):
        # THE SHARPEST CASE. Untyped, the truthiness of `partial` moved a work
        # out of "no publishable translation" and into "only a partly public
        # domain one, not yet taken" — a different claim about somebody's
        # rights, made by an object, a number, a boolean and a blank string.
        page = self.page("malformed-structure")
        self.assertEqual(page["absenceReasons"], ["A sound recorded reason."])
        self.assertEqual(page["absencePartials"],
                         ["Partly public domain — a sound partial offer"])
        self.assertIn("1 has only a partly public domain", page["absenceSummary"])

    def test_containers_that_are_not_lists_count_nothing(self):
        page = self.page("malformed-structure")
        self.assertEqual(page["leads"], [])
        self.assertEqual(page["blocked"], [])
        self.assertEqual(set(page["sections"]), {"absence"})

    def test_nothing_malformed_reaches_the_page_as_words(self):
        page = self.page("malformed-structure")
        shown = " ¶ ".join(words_in(self.rendered_state(page)) + page["statusWrites"] + page["hashWrites"])
        for token in ("[object Object]", "undefined", "not text", "NaN"):
            self.assertNotIn(token, shown, f"{token!r} reached the page")

    def test_unnamed_authors_are_not_one_author(self):
        # Two authors without a name are not one man, so neither is offered as
        # a choice of author, and their works are still listed.
        page = self.page("malformed-structure")
        self.assertEqual(page["authorOptions"], ["All authors (2)", "Scalar Author (1)", "Sound Author (1)"])


class MalformedLanguageAttributeTest(ReplayTest):
    """V5 §5 — a language that is not a language reaches no DOM attribute.

    The V4.1 review replayed an Everything-held page in real Chromium 151 and
    read `lang="[object Object]"` off the fragment text while the page
    otherwise completed normally. Nothing here could see it: the committed
    malformed-language scenario filtered the offending fragment out under a
    translation selection, and the harness stored `element.lang` as a plain
    JavaScript property rather than reflecting it into the content attribute
    the way the HTML DOM does. Both halves are corrected — the shim reflects,
    and these scenarios hold everything.
    """

    def test_no_language_attribute_is_ever_a_coerced_value(self):
        for name in ("malformed-language-held", "malformed-bible-language"):
            page = self.page(name)
            for written in page["langAttributes"]:
                for artefact in ("[object Object]", "undefined", "null", "true",
                                 "42", "NaN", "not a language code"):
                    self.assertNotIn(artefact, written, f"{name}: {written}")

    def test_every_language_attribute_is_a_language_subtag(self):
        # Not merely "not an object": the attribute is machine-read, so the
        # value has to be a code a consumer can act on.
        page = self.page("malformed-language-held")
        self.assertTrue(page["langAttributes"], "the page must write some lang")
        for written in page["langAttributes"]:
            code = written.split("=", 1)[1]
            self.assertRegex(code, r"^[A-Za-z]{2,3}(-[A-Za-z0-9]{2,8})*$", written)

    def test_the_sound_language_survives_its_malformed_neighbours(self):
        # Nine passages stand open; exactly one states a language, and keeps
        # it. The others make no claim: a guess would have a screen reader read
        # Latin in an English voice.
        page = self.page("malformed-language-held")
        self.assertEqual(page["fragmentCount"], 9)
        self.assertEqual([one for one in page["langAttributes"] if one.startswith("fragment-text")],
                         ["fragment-text=la"])

    def test_a_malformed_language_reaches_no_visible_prose(self):
        page = self.page("malformed-language-held")
        self.assertEqual(set(page["languages"]), {"Latin", "Language not recorded"})

    def test_a_malformed_bible_language_reaches_no_passage_attribute(self):
        # CORRECTED ORACLE (V6). V5 required the passage element to carry
        # `lang="en"` for a Bible whose language is `{"code": "en"}` — which
        # is to require the page to READ the malformed value and act on what
        # it guessed it meant. The edition states no language this page can
        # use, so the passage makes no language claim, and the option names
        # the edition without one.
        page = self.page("malformed-bible-language")
        self.assertEqual(
            [one for one in page["langAttributes"] if one.startswith("passage=")], [],
            "an edition that states no readable language claims none")
        self.assertEqual(page["bibleLabels"], ["Douay-Rheims"],
                         "and the option is the label alone, not `(...)`")

    def test_the_page_still_completes_under_every_malformed_language(self):
        for name in ("malformed-language-held", "malformed-bible-language"):
            page = self.page(name)
            self.assertEqual(page["busy"], "false", name)
            self.assertTrue(page["statusWrites"], name)
            self.assertFalse(page["errorSections"], name)


class TypedAbsenceFindingTest(ReplayTest):
    """V5 §7 — an absence claims exactly what its typed finding supports.

    The generator closes `finding` at four values and says a different thing
    with each: `none-published` is about the world, `in-copyright` about the
    law, `partial-public-domain` is an offer not taken, and `not-surveyed` is
    an admission that nobody looked. The page read none of them, classifying a
    row by whether a `partial` string was attached — so `not-surveyed`, and
    every malformed neighbour, was spoken as "no English this project may
    publish".
    """

    def test_each_finding_speaks_only_for_itself(self):
        page = self.page("typed-absence")
        self.assertEqual(
            page["absenceSummary"],
            "2 works standing here have no English this project may publish;"
            " 1 has only a partly public domain English, not yet taken;"
            " 1 has not been surveyed for English;"
            " 1 has a finding this page cannot read")

    def test_not_surveyed_never_becomes_a_publishing_negative(self):
        page = self.page("typed-absence")
        said = page["absenceSummary"]
        # One closed clause, counting two works, and `not-surveyed` is not
        # one of them: four rows would have been counted before V5.
        self.assertIn("2 works standing here have no English", said)
        self.assertIn("1 has not been surveyed for English", said)

    def test_a_malformed_finding_supports_no_claim_and_no_count(self):
        page = self.page("typed-absence")
        self.assertIn("1 has a finding this page cannot read", page["absenceSummary"])

    def test_a_valid_finding_survives_malformed_sibling_metadata(self):
        # `typed.work3` states `in-copyright` beside an unreadable reason; the
        # finding is counted and the reason withheld, not the other way about.
        # That half is V6's and is unchanged: a fact about the law survives a
        # malformed neighbour.
        #
        # CORRECTED ORACLE (V7). The middle entry was `typed.work2`'s reason —
        # "A reason that outlives its finding." — a sound sentence standing
        # beside a finding that is a RECORD, so the page could read no finding
        # for that row at all. V6 printed it anyway, under a summary saying
        # this work has a finding the page cannot read.
        #
        # The V6 review named that as a leak: a reason is a rights statement
        # about somebody's text, and what licenses it is the finding it
        # belongs to. Where no finding could be read, nothing licenses the
        # prose, and the row says only what it can support — this work stands
        # here, and its finding could not be read. The reason genuinely does
        # not outlive its finding, which is what the fixture's own name for it
        # was asserting the other way about.
        page = self.page("typed-absence")
        self.assertEqual(
            page["absenceReasons"],
            ["No English translation has been published.",
             "Only part of it is out of copyright."])
        self.assertNotIn("A reason that outlives its finding.",
                         page["absenceReasons"])
        # The row itself is not deleted: five works stand, and work2 among them.
        self.assertEqual(len(page["absenceAuthors"]), 5)

    def test_a_malformed_member_does_not_stand_in_for_the_valid_one(self):
        page = self.page("typed-absence")
        self.assertEqual(page["absencePartials"],
                         ["Partly public domain \u2014 the 1893 selection"])

    def test_the_absence_view_completes_and_stands_open(self):
        page = self.page("typed-absence")
        self.assertTrue(page["sections"]["absence"]["open"])
        self.assertEqual(page["busy"], "false")
        self.assertIn("absence", page["dataStates"])


class NumericVerseAndPathTest(ReplayTest):
    """V5 §8 — numbers, verses, paths and the bootstrap record."""

    def test_an_incomplete_extent_is_refused_whole(self):
        # Sound verses at both ends do not make the chapter complete: what is
        # missing in the middle must not go unsaid. The commentary stands.
        page = self.page("malformed-verses")
        self.assertEqual(page["verseTexts"], [])
        self.assertEqual([one["column"] for one in page["failed"]], ["scripture"])
        self.assertEqual(page["fragmentCount"], GEN1_TOTAL)

    def test_no_verse_value_is_coerced_into_scripture(self):
        # CORRECTED ORACLE (V6). This read `fragmentTexts` — the COMMENTARY —
        # while the fixture it defends corrupts the bible chapter, so it
        # inspected a sink the defect could not reach and would have passed
        # with `[object Object]` standing in Scripture. It now reads the
        # rendered verses; `RenderedScriptureTruthTest` carries the sweep
        # across every chapter fixture.
        page = self.page("malformed-verses")
        rendered = " ".join(str(one) for one in page["verseTexts"])
        for artefact in ("[object Object]", "also,not text", "undefined", "null"):
            self.assertNotIn(artefact, rendered)

    def test_a_mark_that_is_not_a_mark_opens_no_paragraph(self):
        page = self.page("malformed-marks")
        self.assertEqual(page["paragraphs"], 1)
        self.assertNotIn("No paragraphs are recorded", page["paragraphNote"])
        self.assertIn("could not be read", page["paragraphNote"])

    def test_unreadable_verses_are_not_reported_as_none(self):
        page = self.page("unreadable-verses")
        self.assertEqual(page["busy"], "false")
        shown = " ".join(words_in(self.rendered_state(page)))
        for claim in ("carries no verses", "does not contain", "no verses"):
            self.assertNotIn(claim, shown)

    def test_a_malformed_held_path_is_never_requested(self):
        page = self.page("malformed-held-path")
        for asked in page["fetched"]:
            self.assertNotIn("object", asked)
        self.assertEqual(page["busy"], "false")

    def test_a_malformed_held_record_reports_a_fault_not_an_emptiness(self):
        for name in ("malformed-held-path", "unreadable-present"):
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertEqual([one["column"] for one in page["failed"]], ["commentary"])
                self.assertIn("not an empty chapter", page["failed"][0]["said"])
                self.assertIsNone(page["empty"])
                self.assertEqual(page["busy"], "false")

    def test_a_malformed_canon_never_leaves_the_page_loading(self):
        # THE BOOTSTRAP BLOCKER. This threw between the last fetch and the
        # first render, outside both funnels, and the page stood at "Loading…"
        # with every control disabled and nothing said.
        for name in ("malformed-canon", "scalar-index"):
            page = self.page(name)
            self.assertNotEqual(page["referenceText"], "Loading\u2026", name)
            self.assertTrue(page["statusWrites"], f"{name}: the failure must be spoken")
            self.assertNotIn("Loading", " ".join(page["bookLabels"]), name)

    def test_a_size_that_is_not_a_number_is_never_said(self):
        # The recorded length of a passage is used only to say what opening
        # every passage would download.
        page = self.page("malformed-numbers")
        self.assertEqual(page["fragmentCount"], 7)
        for artefact in ("NaN", "undefined", "Infinity", "object"):
            self.assertNotIn(artefact, " ".join(page["openAll"]))


class RouteCompletionAfterMalformedDataTest(ReplayTest):
    """V5 §9 — the application completes its state machine, not merely a parse.

    Every committed malformed scenario began malformed, so none of them proved
    anything about a page that had already established a route, a history and
    a rendered chapter before the malformed data arrived. These begin
    canonical.
    """

    def test_a_reader_action_into_a_malformed_chapter_pushes_exactly_once(self):
        moved = self.snapshot("arrival-then-malformed-member", "moved")
        self.assertEqual(moved["hash"], GEN2)
        self.assertEqual(moved["hashWrites"], [GEN2],
                         "a reader step pushes one entry, malformed data or not")
        self.assertEqual(moved["replaced"], [])
        self.assertEqual(moved["busy"], "false")

    def test_an_address_into_a_malformed_chapter_never_pushes(self):
        moved = self.snapshot("hash-then-malformed-member", "moved")
        self.assertEqual(moved["hash"], GEN2)
        self.assertEqual(moved["hashWrites"], [],
                         "an arrival is completed in place, never by pushing")
        self.assertEqual(moved["busy"], "false")

    def test_the_route_state_stays_coherent_across_the_malformed_chapter(self):
        for name in ("arrival-then-malformed-member", "hash-then-malformed-member"):
            moved = self.snapshot(name, "moved")
            self.assertEqual(moved["referenceText"], "Genesis 2", name)
            self.assertEqual(moved["selectValues"],
                             {"book": "Gen", "chapter": "2", "bible": "douay-rheims"},
                             name)
            self.assertEqual(moved["stepButtons"], [False, False], name)

    def test_the_valid_siblings_and_the_tally_survive_the_move(self):
        for name in ("arrival-then-malformed-member", "hash-then-malformed-member"):
            moved = self.snapshot(name, "moved")
            self.assertEqual(moved["fragmentCount"], 3, name)
            self.assertTrue(moved["tallyText"].endswith(" · 3 passages"), moved["tallyText"])

    def test_the_move_announces_itself_exactly_once_more(self):
        moved = self.snapshot("arrival-then-malformed-member", "moved")["statusWrites"]
        self.assertEqual(moved, [_spoken("Genesis 1", _passages(GEN1_SPINE)), "Genesis 2. 3 passages of commentary."])

    def test_a_partial_arrival_completes_when_the_malformed_spine_lands(self):
        pending = self.snapshot("partial-arrival-malformed", "pending")
        self.assertEqual(pending["busy"], "true",
                         "the region is busy while the spine is in flight")
        self.assertEqual(pending["statusWrites"], [],
                         "nothing is announced before the record arrives")
        arrived = self.snapshot("partial-arrival-malformed", "arrived")
        self.assertEqual(arrived["busy"], "false")
        self.assertEqual(arrived["hash"], GEN1)
        self.assertEqual(arrived["hashWrites"], [],
                         "a partial arrival is completed in place")
        self.assertEqual(arrived["fragmentCount"], 3)
        self.assertTrue(arrived["statusWrites"])

    def test_a_partial_arrival_keeps_its_valid_siblings_and_claims_nothing(self):
        arrived = self.snapshot("partial-arrival-malformed", "arrived")
        self.assertIsNone(arrived["empty"])
        # The one valid refusal among three malformed members is stated once.
        self.assertEqual(arrived["refusalCount"], 1)
        self.assertNotIn("absence", arrived["dataStates"])

    def test_a_malformed_action_payload_settles_its_own_fragment_only(self):
        arrived = self.snapshot("malformed-action-then-retry", "malformed-arrived")
        self.assertEqual(arrived["fragmentTexts"], [UNREADABLE_SAID])
        self.assertEqual(arrived["fragmentNotes"], [], "an unreadable note is not repeated")

    def test_a_malformed_action_touches_neither_route_nor_history(self):
        opened = self.snapshot("malformed-action-then-retry", "opened")
        arrived = self.snapshot("malformed-action-then-retry", "malformed-arrived")
        for page in (opened, arrived):
            self.assertTrue(page["hash"].startswith(GEN1 + "&at="), "the open passage is in its own address")
            self.assertEqual(page["hashWrites"], [])
            self.assertEqual(page["busy"], "false")
        self.assertEqual(arrived["hash"], opened["hash"])

    def test_a_later_valid_action_still_completes_after_a_malformed_one(self):
        moved = self.snapshot("malformed-action-then-retry", "moved-after")
        self.assertEqual(moved["hash"], GEN2)
        self.assertEqual(moved["hashWrites"], [GEN2])
        self.assertEqual(moved["busy"], "false")
        self.assertEqual(moved["referenceText"], "Genesis 2")

    def test_nothing_stale_survives_the_rejected_payload(self):
        moved = self.snapshot("malformed-action-then-retry", "moved-after")
        self.assertFalse(moved["errorSections"])
        for said in moved["fragmentTexts"]:
            self.assertNotIn("[object Object]", said)


class EmptyRefusalRecordTest(ReplayTest):
    """A record that states nothing refuses nothing.

    "Not settled" is a claim about an edition's own division of the text. An
    empty record, a blank note, or a kind with no chapter states nothing a
    reader can act on, so none of them makes it.
    """

    def test_records_that_state_nothing_manufacture_no_refusal(self):
        page = self.page("empty-refusal-records")
        self.assertIsNone(page["refusal"])
        # Counted, not asserted by a substring: three empty records that each
        # rendered an empty refusal node would satisfy `assertIsNone` on the
        # first node's text and still stand in the document three times.
        self.assertEqual(page["refusalCount"], 0)
        self.assertNotIn("refusal", page["dataStates"])

    def test_no_refusal_prose_reaches_the_page_from_an_empty_record(self):
        rendered = json.dumps(self.rendered_state(self.page("empty-refusal-records")), ensure_ascii=False)
        for claim in ("is not settled", "will not guess", "displaced", "numbering"):
            self.assertNotIn(claim, rendered)

    def test_the_rest_of_the_chapter_is_untouched_by_the_empty_records(self):
        page = self.page("empty-refusal-records")
        moved = self.page("mixed-reordered")
        for key in ("fragmentCount", "fragmentIds", "works", "rows", "leads", "blocked", "tallyText",
                    "sections", "statusWrites", "referenceText", "fetched"):
            with self.subTest(projection=key):
                self.assertEqual(page[key], moved[key])
        self.assertTrue(page["tallyText"].endswith(" · 3 passages"))
        self.assertEqual({name: one["count"] for name, one in page["sections"].items()}, {"blocked": "2", "lead": "2"})
        self.assertEqual(page["statusWrites"], ["Genesis 1. 3 passages of commentary."])
        self.assertEqual(page["dataStates"], ["blocked", "lead"])

    def test_the_page_terminates_with_every_refusal_record_rejected(self):
        page = self.page("empty-refusal-records")
        self.assertEqual(page["busy"], "false")
        self.assertTrue(page["statusWrites"])
        self.assertEqual(page["errorSections"], [])


class NeutralRefusalUmbrellaTest(ReplayTest):
    """V6 §16 — the shared fail-closed copy still states the outcome only.

    Three strings carry every refused address: the reference line, the error
    heading, and the one status write. They are shared by every reason an
    address can be refused, so each has to be true of all of them — the
    diagnosis belongs to the per-value detail, which names the one value and
    what it is not. This class pins the three verbatim and then proves the
    collection-member work in §6 did not reach them: normalizing a member is
    not refusing an address, and a malformed object member must never be
    presented as a typed refusal of any kind.
    """

    #: Every scenario in the §6 collection-member and index-sibling lane.
    _COLLECTION_SCENARIOS = (
        "mixed-collection", "mixed-no-refusal", "mixed-reordered",
        "empty-refusal-records", "held-malformed-first", "held-malformed-last",
        "malformed-record",
    )

    def test_the_three_umbrella_strings_are_verbatim(self):
        page = self.page("invalid-book")
        self.assertEqual(page["referenceText"], "Address not used")
        self.assertEqual(page["errorSections"][0]["heading"],
                         "This address cannot be used as written")
        self.assertEqual(
            page["statusWrites"],
            ["The address is unchanged; the values not used are listed."],
            "one write, and it neither diagnoses nor names a holding")
        # The reason is not lost — it stands, typed, on the value it is about.
        self.assertEqual(page["errorSections"][0]["details"],
                         ["book=Foo is not a book of this canon."])

    def test_no_collection_member_scenario_reaches_the_umbrella(self):
        # A member the page cannot read is a member it drops; it is not an
        # address the reader wrote wrongly. If a normalization failure ever
        # falls through to the fail-closed surface, the reader is told their
        # own URL is at fault for a defect in the data.
        for name in self._COLLECTION_SCENARIOS:
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertEqual(page["errorSections"], [])
                self.assertEqual(page["referenceText"], "Genesis 1")
                rendered = json.dumps(self.rendered_state(page), ensure_ascii=False)
                said = rendered + " ¶ " + " ¶ ".join(page["statusWrites"])
                for umbrella in ("Address not used",
                                 "This address cannot be used as written",
                                 "The address is unchanged; the values not used"
                                 " are listed."):
                    self.assertNotIn(umbrella, said,
                                     f"{name} reached the fail-closed umbrella")

    def test_a_malformed_object_member_never_reaches_typed_refusal_presentation(self):
        # `{"note": {"broken": true}}`, `{}`, `{"kind": "displaced"}` and a
        # bare `"not a record"` all satisfy some part of the refusal record's
        # shape. None of them refuses anything, so none may be presented as a
        # refusal — neither as the typed sentence nor as an empty node wearing
        # the refusal state.
        for name in ("mixed-no-refusal", "empty-refusal-records"):
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertIsNone(page["refusal"])
                self.assertEqual(page["refusalCount"], 0)
                self.assertNotIn("refusal", page["dataStates"])
                rendered = json.dumps(self.rendered_state(page), ensure_ascii=False)
                self.assertNotIn("Boundary not established", rendered)


class CanonicalVerseIdentityTest(ReplayTest):
    """V6 §9 — one verse is one verse, whatever way its number is written.

    `^[0-9]+$` admitted `"01"`, `"001"` and `"0002"` beside `"1"` and `"2"`,
    and `Number()` folded each padded key onto the verse it padded. So a
    chapter carrying two encodings of one verse rendered that verse TWICE, in
    two paragraphs, each `sup.verse-num` claiming to be the verse the edition
    numbers 1 — and a padded key with no canonical sibling invented a verse
    the chapter never wrote. Nothing in V5 could see any of it: the verse
    oracle read `fragmentTexts`, which is the COMMENTARY, so the rendered
    Scripture was never asserted about at all. These read `.verse-num` and
    `.verse` — the production sink — as exact lists.
    """

    # The padded keys of V6_PADDED_VERSES, by the TEXT each would print if it
    # were admitted. Asserting on the text and not the key is deliberate: the
    # defect was a duplicate verse 1, and a duplicate is invisible to any
    # oracle that only looks at how many distinct numbers appeared.
    PADDED_TEXT = (
        "A padded encoding of verse one.",
        "A twice-padded encoding of verse one.",
        "A padded encoding of verse two.",
        "A padded verse three, with no canonical sibling.",
    )

    # Every verse identity of V6_UNSAFE_VERSES that numbers no verse of this
    # chapter, by the text standing against it.
    UNSAFE_TEXT = (
        "Verse zero.",
        "A negative verse.",
        "A fractional verse.",
        "An exponent.",
        "A verse with whitespace in its number.",
        "A verse with no number at all.",
        "A verse whose number is a path.",
        "A verse whose number is a flag.",
    )

    def test_one_verse_written_two_ways_is_numbered_once(self):
        page = self.page("padded-verses")
        self.assertEqual(page["verseNumbers"], ["1", "2"])
        self.assertEqual([one.strip() for one in page["verseTexts"]],
                         ["1The first verse, sound.", "2The second verse, sound."])

    def test_no_padded_encoding_reaches_the_reader_as_scripture(self):
        # A noncanonical key is a malformed key: not a second verse, and not a
        # silent overwrite of the first. So the canonical text stands and the
        # padded text is printed nowhere.
        page = self.page("padded-verses")
        rendered = " ¶ ".join(page["verseTexts"])
        for said in self.PADDED_TEXT:
            self.assertNotIn(said, rendered, f"{said!r} was rendered as Scripture")

    def test_a_padded_key_with_no_sibling_invents_no_verse(self):
        page = self.page("padded-verses")
        self.assertNotIn("3", page["verseNumbers"])
        self.assertEqual(len(page["verseLinks"]), 2)

    def test_only_canonically_numbered_verses_are_shown(self):
        page = self.page("unsafe-verses")
        self.assertEqual(page["verseNumbers"], ["1"])
        self.assertEqual([one.strip() for one in page["verseTexts"]], ["1The only verse this chapter numbers."])

    def test_no_refused_verse_identity_renders_its_text(self):
        # Refusing the KEY must also withhold the value: a verse the chapter
        # never numbered may not appear unnumbered, or under a neighbour's
        # number, or appended to a sound verse's words.
        page = self.page("unsafe-verses")
        rendered = " ¶ ".join(page["verseTexts"])
        for said in self.UNSAFE_TEXT:
            self.assertNotIn(said, rendered, f"{said!r} was rendered as Scripture")


class RenderedScriptureTruthTest(ReplayTest):
    """V6 §10 — the oracles read the sink the reader reads.

    The V5 verse-coercion oracle swept `fragmentTexts` and `tallyText` while
    the fixture it defended corrupted the bible chapter, so it proved nothing
    about rendered Scripture; and the verse count was checked as a chip string
    with no reference to the verses that actually rendered beneath it, so a
    chip and its chapter could disagree freely. These assert `.verse`,
    `.verse-num` and the chip together, across every chapter fixture in the
    package and the real corpus beside them.
    """

    # Every scenario that renders a chapter under a verse-count chip.
    NUMBERED = ("padded-verses", "unsafe-verses", "malformed-marks", "default")

    # Every scenario whose bible chapter is adversarial, plus the one whose
    # verses all arrived unreadable.
    SWEPT = ("malformed-verses", "unsafe-verses", "padded-verses",
             "unreadable-verses")

    def test_no_value_is_coerced_into_rendered_scripture(self):
        # THE SWEEP, MOVED ONTO THE REAL SINK. `{"text": "not text"}`,
        # `["also", "not text"]`, `None`, `6` and a whitespace string all stood
        # under canonical keys, and concatenation would have printed each of
        # them as the words of a verse of Genesis.
        for name in self.SWEPT:
            page = self.page(name)
            rendered = " ¶ ".join(
                str(one) for one in page["verseTexts"] + page["verseNumbers"])
            for token in ("[object Object]", "also,not text", "undefined",
                          "null", "true", "NaN"):
                self.assertNotIn(token, rendered, f"{name}: {token!r} is not Scripture")

    def test_unreadable_verses_render_no_scripture_and_claim_no_chapter(self):
        page = self.page("unreadable-verses")
        self.assertEqual(page["verseTexts"], [])
        self.assertEqual(page["verseNumbers"], [])
        self.assertFalse(page["scriptureShown"])

    def test_a_mark_that_is_not_a_mark_opens_no_paragraph(self):
        page = self.page("malformed-marks")
        self.assertEqual(page["paragraphs"], 1, "one unmarked paragraph runs on")
        self.assertEqual(page["projected"], 0)
        self.assertIn("The record of this chapter’s paragraphs could not be read.", page["paragraphNote"])

    def test_every_chapter_page_terminates_and_announces(self):
        # THE TERMINAL RULE, for each fixture this lane drives. Refusing a
        # verse identity, a verse value or a mark must cost no render.
        for name in self.SWEPT + ("malformed-numbers", "default"):
            page = self.page(name)
            self.assertEqual(page["busy"], "false", name)
            self.assertTrue(page["statusWrites"], f"{name}: the render must announce")

    def test_every_number_stands_before_words(self):
        for name in self.NUMBERED:
            page = self.page(name)
            self.assertEqual(len(page["verseNumbers"]), len(page["verseTexts"]), name)
            for number, words in zip(page["verseNumbers"], page["verseTexts"]):
                self.assertTrue(words.startswith(number) and words[len(number):].strip(), (name, number))


class UnregressedScriptureTest(ReplayTest):
    """V6 §9/§10 — the canonical grammar refuses nothing the corpus holds.

    The positive control, and the guard against over-tightening. A verse-key
    rule strict enough to refuse `"01"` must still admit every key the real
    chapter writes, and a tally rule strict enough to refuse `True` must still
    print every tally the real records state.
    """

    def test_the_real_chapter_numbers_every_verse_it_holds(self):
        page = self.page("default")
        self.assertEqual(page["verseNumbers"], [str(n) for n in range(1, 32)])
        self.assertEqual([one.strip() for one in page["verseTexts"]],
                         [f"{n}Verse {n} of the stub chapter." for n in range(1, 32)])

    def test_every_recorded_passage_is_listed(self):
        page = self.page("default")
        self.assertEqual(page["fragmentCount"], GEN1_TOTAL)
        self.assertEqual(sorted(page["fragmentIds"]), sorted(one["id"] for one in GEN1_SPINE["fragments"]),
                         "every record of the chapter stands in one of its passages, once")


class FindingOrderIndependenceTest(ReplayTest):
    """V6 §7 — one finding set says one thing, however it is listed.

    Selection was FIRST-MATCH. An unreadable same-language record standing
    before a valid one erased the finding behind it, and the very same two
    records in the other order kept it — so what this page said about a work's
    rights was a property of where the generator happened to write a record,
    not of what the record states. `finding-order` and `finding-order-reversed`
    carry the identical five works and the identical records per work, listed
    in opposite orders, and exist to be read against each other.

    Two claims are pinned together here, and neither alone is enough: the two
    pages must AGREE, and they must agree on the ONE sentence the records
    license. Agreement alone would survive a change that broke both orders in
    the same way; the exact sentence alone would not see the flip.
    """

    # The one sentence, clause by clause. The five works stand in the spine's
    # order, `typed.work1` .. `typed.work5`, and each contributes exactly one
    # row:
    #
    #   work1  none-published + malformed      -> closed      \  "2 works ...
    #   work5  unknown + none-published        -> closed      /   may publish"
    #   work2  partial-public-domain + malformed -> untaken   ->  "1 has only
    #                                                              a partly ..."
    #   work3  not-surveyed + malformed        -> unsurveyed  ->  "1 has not
    #                                                              been surveyed"
    #   work4  none-published + partial-public-domain (BOTH valid, and
    #          different) -> the record contradicts itself, the page declines
    #          -> ''                                          ->  "1 has a
    #                                                              finding this
    #                                                              page cannot
    #                                                              read"
    #
    # A class no row stands on gets no clause; `in-copyright` never appears
    # here, so there is no fifth clause and no zero anywhere in the sentence.
    SUMMARY = (
        "2 works standing here have no English this project may publish;"
        " 1 has only a partly public domain English, not yet taken;"
        " 1 has not been surveyed for English;"
        " 1 has a finding this page cannot read")

    # CORRECTED ORACLE (V7). `absenceReasons` is one entry per row THAT STATES
    # A REASON THE PAGE MAY REPEAT, in row order: work1, work2, work5. `work3`
    # states no reason at all.
    #
    # V6 listed FOUR, and the fourth was work4's — the contradictory pair. The
    # V6 review found that the page, having just declined to state work4's
    # finding, went on to print one of the two contradicting records' `reason`
    # underneath the declining, chosen by ranking the two on length. That
    # sentence reads to a reader as the reason this work is not held in
    # English, and it is one side of a contradiction the page has said it
    # cannot resolve. A reason is licensed by the finding it belongs to; where
    # no one finding could be read, no reason may stand for the row.
    #
    # So the reason count and the row count now differ by TWO rows, not one:
    # work3, which states no reason, and work4, whose reasons the page
    # declines with its finding.
    REASONS = [
        "No English translation has been published.",  # work1
        "Only part of it is out of copyright.",        # work2
        "No English translation has been published.",  # work5
    ]

    PARTIALS = ["Partly public domain — the 1893 selection"]

    def both(self):
        return self.page("finding-order"), self.page("finding-order-reversed")

    def clauses(self, page):
        """The summary's clauses, and there are four of them.

        The length is asserted here so that a page which loses a whole clause
        — the shape the first-match defect took, three works collapsing into
        one "cannot read" — fails as a claim about the sentence rather than as
        an index error inside the test that reads it.
        """
        said = page["absenceSummary"].split("; ")
        self.assertEqual(len(said), 4, page["absenceSummary"])
        return said

    def test_the_same_finding_set_reads_the_same_in_either_order(self):
        listed, reversed_ = self.both()
        for key in ("absenceSummary", "absenceReasons", "absencePartials", "sections", "tallyText"):
            self.assertEqual(listed[key], reversed_[key], "%s moved with the listing order" % key)
        self.assertEqual(self.rendered_state(listed), self.rendered_state(reversed_))
        self.assertEqual(listed["statusWrites"], reversed_["statusWrites"])

    def test_the_summary_is_this_one_sentence_in_either_order(self):
        # Pinned exactly, in both orders, so a change that breaks the two
        # identically still fails: agreement is not the whole claim.
        for page in self.both():
            self.assertEqual(page["absenceSummary"], self.SUMMARY)
            # Four clauses, one per finding class any row stands on.
            self.assertEqual(len(page["absenceSummary"].split("; ")), 4)

    def test_a_malformed_record_never_stands_in_for_the_valid_finding_beside_it(self):
        # work1, work2 and work3 each pair one valid typed finding with one
        # malformed record. Listed first, the malformed record used to take the
        # row: work1 fell out of the closed clause, work2 out of the partial
        # clause and work3 out of the surveyed clause, and all three landed in
        # "cannot read" — in one order only.
        #
        # The malformed record's own prose is the tell. It states a sound
        # `reason`, and that reason belongs to a finding the page cannot read;
        # the row's prose is taken from a record CARRYING THE CHOSEN FINDING,
        # so the malformed neighbour's words never reach the page.
        for page in self.both():
            self.assertEqual(page["absenceReasons"], self.REASONS)
            self.assertNotIn("A reason standing beside an unreadable finding.",
                             page["absenceReasons"])
            # V7: nor does the prose of EITHER side of work4's contradiction
            # stand for work4. Exactly one partial-public-domain reason is on
            # the page, and it is work2's.
            self.assertEqual(
                page["absenceReasons"].count("Only part of it is out of copyright."),
                1, "a declined contradiction contributed a reason")

    def test_an_unknown_finding_never_stands_in_for_the_valid_one(self):
        # work5 pairs `no-such-finding` with a valid `none-published`. An
        # unknown finding is carried and claims nothing, so the valid one is
        # the record speaking and work5 is the second work in the closed
        # clause. Had the unknown taken the row, the first clause would read
        # "One work standing here has" and the last would count two.
        for page in self.both():
            clauses = self.clauses(page)
            self.assertEqual(
                clauses[0],
                "2 works standing here have no English this project may publish")
            self.assertEqual(clauses[3], "1 has a finding this page cannot read")

    def test_not_surveyed_is_never_counted_into_a_publishing_negative(self):
        # `not-surveyed` says only that nobody has looked. work3 states it
        # beside a malformed record, and neither the malformed neighbour nor
        # the old `partial`-truthiness reading may promote it: an admission of
        # ignorance is not "no English this project may publish", and a weaker
        # record never yields a stronger negative.
        for page in self.both():
            clauses = self.clauses(page)
            self.assertEqual(clauses[2], "1 has not been surveyed for English")
            # Exactly two works carry the closed negative — work1 and work5.
            # Three would mean work3 had been swept in.
            self.assertEqual(
                clauses[0],
                "2 works standing here have no English this project may publish")

    def test_a_self_contradicting_record_is_declined_and_never_resolved(self):
        # work4 states `none-published` AND `partial-public-domain`, both
        # valid, both typed, and they say different things. The page chooses
        # NEITHER — and in particular not the harsher, which is how an absence
        # gets manufactured. First-match chose whichever was written first, so
        # this single work read as a closed negative in one order and as an
        # untaken offer in the other.
        for page in self.both():
            clauses = self.clauses(page)
            # It is counted, once, as unreadable.
            self.assertEqual(clauses[3], "1 has a finding this page cannot read")
            # And it is counted into neither of the two classes it names: the
            # closed clause holds work1 and work5, the untaken clause work2.
            self.assertEqual(
                clauses[0],
                "2 works standing here have no English this project may publish")
            self.assertEqual(
                clauses[1],
                "1 has only a partly public domain English, not yet taken")
            # Its `partial` string is not rendered either: a refused finding
            # licenses no offer. One partial line stands, and it is work2's.
            self.assertEqual(page["absencePartials"], self.PARTIALS)

    def test_valid_facts_survive_beside_the_records_the_page_refuses(self):
        # CORRECTED ORACLE (V7). Refusing what cannot be read must cost the
        # record nothing it really states — and work4's reason is not such a
        # thing. work4 carries TWO valid findings that say different things,
        # the page declines to choose between them, and a reason belonging to
        # one of the two is not a fact standing apart from that choice: it is
        # the choice, in prose. V6 rendered it, and the V6 review named that as
        # a leaked rights statement.
        #
        # What survives is what the row states independently of the finding:
        # work4 keeps its author and its work, and still stands as a row.
        #
        # The companion case — a valid finding standing beside a `reason` that
        # is not text — is `typed.work3` of the `typed-absence` scenario, is
        # pinned by `TypedAbsenceFindingTest`, and is deliberately unchanged:
        # there the finding IS readable, so the row still speaks with it.
        for page in self.both():
            self.assertEqual(page["absenceReasons"], self.REASONS)
            self.assertEqual(len(page["absenceReasons"]), 3)
            self.assertNotIn("Only part of it is out of copyright.",
                             page["absenceReasons"][2:],
                             "the declined contradiction still speaks")
            self.assertIn("1 has not been surveyed for English",
                          page["absenceSummary"].split("; "))
            # work4 is still a row: declining its finding is not deleting it.
            self.assertEqual(len(page["absenceAuthors"]), 5)

    def test_both_orders_complete_and_stand_open(self):
        for page in self.both():
            self.assertEqual(page["busy"], "false")
            self.assertTrue(page["sections"]["absence"]["open"], "with nothing to read, why not is the answer")
            self.assertEqual(page["statusWrites"], [
                "Genesis 1. Nothing on Genesis 1 in this choice of language: English translation."
                " In other languages there are 5 passages."])


class StrayPartialOfferTest(ReplayTest):
    """V6 §8 — `partial` refines a finding and never establishes one.

    The page classified an absence row by whether a `partial` string happened
    to be attached, so any string in that field was printed as "Partly public
    domain — …" whatever finding it sat beside. That is a rights claim about
    somebody's text, made about a work nobody has surveyed, about a finding
    this project does not define, about a record naming no finding at all, and
    about a work whose finding is that it is IN COPYRIGHT. Only the finding
    that says it in its own name licenses the words.

    `stray-partial` attaches an offer to each of those four, and one genuine
    `partial-public-domain` record stands among them so that refusing the
    strays cannot be mistaken for refusing them all.
    """

    # Clause by clause, in spine order `typed.work1` .. `typed.work5`:
    #
    #   work5  in-copyright + stray partial      -> closed      -> "One work
    #                                                              standing
    #                                                              here has ..."
    #   work4  partial-public-domain, genuine    -> untaken     -> "1 has only
    #                                                              a partly ..."
    #   work1  not-surveyed + stray partial      -> unsurveyed  -> "1 has not
    #                                                              been surveyed"
    #   work2  unknown finding + stray partial   -> ''          \  "2 have a
    #   work3  no finding at all + stray partial -> ''          /   finding this
    #                                                              page cannot
    #                                                              read"
    #
    # The first clause names the works and so reads "One work standing here
    # has"; every later clause carries the number alone.
    SUMMARY = (
        "One work standing here has no English this project may publish;"
        " 1 has only a partly public domain English, not yet taken;"
        " 1 has not been surveyed for English;"
        " 2 have a finding this page cannot read")

    STRAYS = (
        "a stray offer beside an admission",
        "a stray offer beside an unknown finding",
        "a stray offer beside no finding at all",
        "a stray offer beside a closed finding",
    )

    def test_the_summary_is_this_one_sentence(self):
        self.assertEqual(self.page("stray-partial")["absenceSummary"], self.SUMMARY)

    def test_exactly_one_partial_line_renders_and_it_is_the_genuine_one(self):
        # Before V6 this list held FIVE entries — one per `partial` string in
        # the fixture — of which four were public-domain claims about text no
        # record says anything of the kind about. An exact one-element list is
        # the whole assertion: a count taken with `assertIn` would have passed
        # on the defect.
        self.assertEqual(self.page("stray-partial")["absencePartials"],
                         ["Partly public domain — the 1893 selection"])

    def test_no_stray_offer_reaches_the_page_as_words(self):
        shown = "\n".join(words_in(self.rendered_state(self.page("stray-partial"))))
        for stray in self.STRAYS:
            self.assertNotIn(stray, shown)

    def test_a_stray_offer_never_moves_its_row_into_another_class(self):
        # Each row stands on its own finding and the offer beside it changes
        # nothing. `not-surveyed` stays an admission rather than becoming a
        # publishing negative; `in-copyright` stays closed rather than becoming
        # an untaken offer; the unknown finding and the missing one stay
        # unreadable. The untaken clause counts ONE — the genuine record — and
        # would have counted five.
        self.assertEqual(
            self.page("stray-partial")["absenceSummary"].split("; "),
            ["One work standing here has no English this project may publish",
             "1 has only a partly public domain English, not yet taken",
             "1 has not been surveyed for English",
             "2 have a finding this page cannot read"])

    def test_a_reason_the_record_really_states_survives_the_refused_offer(self):
        # work5 states a reason beside a `partial` the page throws away, and
        # work4 states one beside a `partial` it keeps. Both reasons render, in
        # row order; the three rows that state no reason contribute no line.
        self.assertEqual(self.page("stray-partial")["absenceReasons"],
                         ["Only part of it is out of copyright.",   # work4
                          "A living author's rendering."])          # work5

    def test_the_stray_partial_page_completes_and_stands_open(self):
        page = self.page("stray-partial")
        self.assertEqual(page["busy"], "false")
        self.assertTrue(page["sections"]["absence"]["open"])
        self.assertEqual(len(page["statusWrites"]), 1)


class AbsenceRowIdentityTest(ReplayTest):
    """V6 §7 — which work each absence row is about, said rather than inferred.

    An absence is a claim about a particular man's particular book: that no
    English of it has been published, or that its rights are held, or that
    nobody has looked. Until V6 nothing here could name the row — the counts
    and the per-row reasons were the only handle — so "the declined row is
    work4" was an inference from arithmetic rather than an assertion about the
    page. `absence-author` and `absence-work` are now projected, and the five
    rows are named in the order the spine gives them, in either record order.
    """

    ROWS = (["Author 1", "Author 2", "Author 3", "Author 4", "Author 5"],
            ["Work 1", "Work 2", "Work 3", "Work 4", "Work 5"])

    def test_every_work_keeps_its_row_whichever_order_the_findings_arrive(self):
        # Five works stand under this chapter and five rows render. The
        # malformed and contradictory records cost no work its row — the
        # correction refuses a CLAIM it cannot support, not the record's
        # existence, and a work whose finding the page declines is still a
        # work standing here that the reader is owed a line about.
        for name in ("finding-order", "finding-order-reversed"):
            page = self.page(name)
            self.assertEqual(page["absenceAuthors"], self.ROWS[0], name)
            self.assertEqual(page["absenceWorks"], self.ROWS[1], name)

    def test_the_stray_partial_page_keeps_all_five_rows_too(self):
        page = self.page("stray-partial")
        self.assertEqual(page["absenceAuthors"], self.ROWS[0])
        self.assertEqual(page["absenceWorks"], self.ROWS[1])

    def test_the_row_identities_are_the_spine_order_not_the_finding_order(self):
        # The rows follow `sources`, which is the order the chapter file
        # writes its editions in; reversing the ABSENCE records inside the
        # index moves nothing here. That is the invariance stated as identity
        # rather than as a count.
        self.assertEqual(self.page("finding-order")["absenceWorks"],
                         self.page("finding-order-reversed")["absenceWorks"])


class AbsenceRowFlatteningTest(ReplayTest):
    """Two facts, never one word.

    The author and the title stood side by side with nothing between them, so
    what a screen reader announces and what a copy takes read "Ambrose of
    MilanHexameron". The comma between them is text in the document and not a
    style, so these read the row's words and its nodes.
    """

    APART = ", "

    def test_every_absence_row_states_the_author_apart_from_the_work(self):
        for name in ("voice-held", "typed-absence"):
            page = self.page(name)
            self.assertTrue(page["absenceRowTexts"], name)
            for author, work, said in zip(page["absenceAuthors"], page["absenceWorks"], page["absenceRowTexts"]):
                with self.subTest(scenario=name, work=work):
                    self.assertTrue(said.startswith(author + self.APART + work), said[:80])

    def test_the_reviewed_row_is_the_reviewed_row(self):
        rows = self.page("voice-held")["absenceRowTexts"]
        augustine = next(one for one in rows if one.startswith("Augustine of Hippo"))
        self.assertTrue(augustine.startswith("Augustine of Hippo, Locutionum in Heptateuchum libri septem"))

    def test_haimos_published_english_selections_are_available(self):
        page = self.page("voice-held")
        self.assertFalse(any(row.startswith("Haimo of Auxerre, Commentarius in Genesim")
                             for row in page["absenceRowTexts"]))
        self.assertTrue(any("2026-wroot-press-bereshit" in pid for pid in page["fragmentIds"]))

    def test_the_delimiter_is_a_node_in_the_document(self):
        for name in ("voice-held", "typed-absence"):
            for row in self.page(name)["absenceRowNodes"]:
                with self.subTest(scenario=name, row=row):
                    self.assertEqual(row[:3], ["work-author", "#text", "work-title"])

    def test_no_row_ends_or_opens_with_a_dangling_delimiter(self):
        for name in ("voice-held", "typed-absence", "voice-empty-chapter"):
            page = self.page(name)
            for said in page["absenceRowTexts"] + page["leads"] + page["blocked"]:
                with self.subTest(scenario=name, row=said[:40]):
                    self.assertRegex(said, r"^[^,\s]")
                    self.assertRegex(said, r"[^,\s]$")

    def test_the_delimiter_matches_the_convention_the_leads_already_keep(self):
        lead = next(one for one in self.page("voice-held")["leads"] if self.APART in one)
        self.assertRegex(lead, r"^[^,]+, \S")

    def test_the_reasons_stand_open_where_there_is_nothing_to_read(self):
        # Beside commentary the works with no translation wait closed with
        # their number; where the choice leaves nothing to read they are the
        # answer, and open by themselves.
        beside = self.page("voice-held")
        self.assertEqual(beside["sections"]["absence"]["open"], False)
        self.assertEqual(beside["sections"]["absence"]["count"], str(len(beside["absenceRowTexts"])))
        self.assertEqual(beside["absenceSummary"], GEN1_TRANSLATION_RESEARCH)
        alone = self.page("typed-absence")
        self.assertEqual(alone["fragmentCount"], 0)
        self.assertTrue(alone["sections"]["absence"]["open"])
        self.assertEqual(len(alone["absencePartials"]), 1)


class RootLanguageIdentityTest(ReplayTest):
    """V6 §5 — the ROOT language record, and the two ways it lied.

    The V5 review read `Douay-Rheims ([object Object])` out of the edition
    control in real Chromium. Nothing in this file could see it: the control
    was never projected. The correction that followed had to answer two
    defects at once, because the first repair invited the second.

    A language identity is usable only if it satisfies the accepted code
    contract — `/^[A-Za-z]{2,3}(-[A-Za-z0-9]{2,8})*$/`. COERCION printed the
    unreadable value back at the reader; SUBSTITUTION answered it with `en`
    because a default was to hand, which told a screen reader to read a
    Latin edition in an English voice on the authority of `|| 'en'`. A
    guessed fact is not a smaller defect than a coerced one. The claim is
    OMITTED, and `V6_BIBLE_LANGUAGES` stands nine editions in a row to prove
    it: an object, a list, a number, a boolean, null, empty, whitespace,
    arbitrary prose, and two sound codes that must keep everything they say.
    """

    #: English is this site's own language and goes unsaid; another is named.
    OPTIONS = ["Douay-Rheims", "List Language", "Number Language",
               "Boolean Language", "Null Language", "Empty Language",
               "Blank Language", "Prose Language", "Clementine Vulgate (Latin)"]

    # Every request the page makes for either page. No language reaches one.
    FETCHED = ["structure/catena/index.json", "bibles.json",
               "structure/paragraphs/index.json",
               "structure/catena/scripture/01-gen.json",
               "structure/catena/01-gen/001.json",
               "structure/paragraphs/douay-rheims/01-gen/001.json",
               "douay-rheims/chapters/Gen/1.json"]

    def test_an_unreadable_edition_language_is_omitted_from_its_option(self):
        # The whole control, in order, for both selections: the parenthetical
        # is a language claim and it is made only where a language was stated.
        for name in ("bible-language-forms", "bible-language-forms-voice"):
            self.assertEqual(self.page(name)["bibleLabels"], self.OPTIONS, name)

    def test_no_edition_language_is_guessed_for_the_passage(self):
        # `body.lang = bible.language || 'en'` is how Douay-Rheims, whose
        # language here is `{"code": "en"}`, made the whole passage element
        # claim English. The edition states no language this page can use, so
        # the passage makes no language claim at all.
        for name in ("bible-language-forms", "bible-language-forms-voice"):
            page = self.page(name)
            self.assertEqual(
                [one for one in page["langAttributes"] if one.startswith("passage=")],
                [], f"{name}: an unreadable language claims nothing")

    def test_the_sound_control_still_writes_the_passage_language(self):
        # Omission is not silence everywhere: the real manifest states `en`
        # for Douay-Rheims and the passage carries it. Without this the test
        # above would also pass on a page that had stopped writing `lang`.
        self.assertEqual(
            [one for one in self.page("default")["langAttributes"]
             if one.startswith("passage=")],
            ["passage=en"])

    def test_every_language_attribute_written_is_a_language_subtag(self):
        for name in ("bible-language-forms", "bible-language-forms-voice"):
            written = self.page(name)["langAttributes"]
            self.assertTrue(written, name)
            for one in written:
                self.assertRegex(one.split("=", 1)[1], r"^[A-Za-z]{2,3}(-[A-Za-z0-9]{2,8})*$", one)
        self.assertEqual({one.split("=")[1] for one in self.page("bible-language-forms-voice")["langAttributes"]}, {"en"})

    def test_no_unreadable_language_reaches_a_route_or_a_request(self):
        # A language becomes a voice key, a select value and a URL. None of
        # these nine ever composed one: the page writes no history entry, the
        # selection is the reader's own, and the request journal is the six
        # files a Genesis 1 arrival asks for and nothing beside them.
        for name in ("bible-language-forms", "bible-language-forms-voice"):
            page = self.page(name)
            self.assertEqual(page["fetched"], self.FETCHED, name)
            self.assertEqual(page["hashWrites"], [], name)
            self.assertEqual(page["replaced"], [], name)
            self.assertEqual(page["selectValues"],
                             {"book": "Gen", "chapter": "1", "bible": "douay-rheims"},
                             name)

    def test_nothing_unreadable_reaches_the_page_as_words(self):
        for name in ("bible-language-forms", "bible-language-forms-voice"):
            page = self.page(name)
            shown = " ¶ ".join(page["bibleLabels"] + page["voiceLabels"] + page["languages"] + page["statusWrites"]
                               + page["bookLabels"] + page["notes"] + [page["tallyText"], page["paragraphNote"]])
            for token in ("[object Object]", "undefined", "null", "true", "42", "not a language code"):
                self.assertNotIn(token, shown, f"{name}: {token!r} reached the page")

    def test_refusing_nine_languages_costs_no_other_fact(self):
        page = self.page("bible-language-forms-voice")
        self.assertEqual(page["voice"], "translation:en")
        self.assertEqual(page["voiceLabels"], _voice_labels(GEN1_SPINE, "translation:en"))
        self.assertIn("Spanish translation", page["voiceLabels"], "held on purpose, so it is offered")
        self.assertEqual(page["fragmentCount"], GEN1_EN)
        self.assertEqual(page["tallyText"], _tally(_passages(GEN1_SPINE, "translation", "en")))
        self.assertEqual(page["absenceSummary"], GEN1_TRANSLATION_RESEARCH)

    def test_both_pages_terminate(self):
        for name in ("bible-language-forms", "bible-language-forms-voice"):
            page = self.page(name)
            self.assertEqual(page["busy"], "false", name)
            self.assertTrue(page["statusWrites"], name)
            self.assertEqual(page["errorSections"], [], name)


class EditionIdentityTest(ReplayTest):
    """V6 §5 — an edition that cannot name itself is no edition.

    An edition id is three things at once: the value of an option, the
    `bible` term of the published route, and a directory inside every chapter
    request. `sound()` asks only whether text arrived, so `"../../escape"`,
    `"has space"` and `""` were each an edition so far as this page was
    concerned — offered to a reader, written into a URL and composed into a
    fetch. An id that is not an identity of this corpus, or a record with no
    label to show, names nothing and is left out; `V6_BIBLE_IDENTITIES`
    stands two sound editions beside the four broken ones because refusing a
    broken record must not empty the control.
    """

    # The four ways a record fails to name itself here, each of which reached
    # a URL before V6.
    UNNAMEABLE = ("../../escape", "has space", "Escaping Edition",
                  "Spaced Edition", "Nameless Edition", "no-label")

    def test_only_the_editions_that_can_name_themselves_are_offered(self):
        page = self.page("bible-identity-forms")
        self.assertEqual(page["bibleLabels"], ["Douay-Rheims", "Clementine Vulgate (Latin)"])

    def test_no_unnameable_id_reaches_a_request(self):
        # The whole request journal, exactly: seven files, every one of them
        # under the edition the reader actually selected.
        page = self.page("bible-identity-forms")
        self.assertEqual(page["fetched"],
                         ["structure/catena/index.json", "bibles.json",
                          "structure/paragraphs/index.json",
                          "structure/catena/scripture/01-gen.json",
                          "structure/catena/01-gen/001.json",
                          "structure/paragraphs/douay-rheims/01-gen/001.json",
                          "douay-rheims/chapters/Gen/1.json"])
        for asked in page["fetched"]:
            self.assertNotIn("..", asked, asked)
            for form in self.UNNAMEABLE:
                self.assertNotIn(form, asked, asked)

    def test_no_unnameable_id_reaches_the_route(self):
        # The route keeps the reader's own edition and the page writes no
        # history entry of its own, so no broken id was ever a route value.
        page = self.page("bible-identity-forms")
        self.assertEqual(page["hash"], "#book=Gen&chapter=1&bible=douay-rheims")
        self.assertEqual(page["hashWrites"], [])
        self.assertEqual(page["replaced"], [])
        self.assertEqual(page["selectValues"],
                         {"book": "Gen", "chapter": "1", "bible": "douay-rheims"})

    def test_the_sound_editions_beside_them_are_untouched(self):
        page = self.page("bible-identity-forms")
        self.assertEqual([one for one in page["langAttributes"] if one.startswith("passage=")], ["passage=en"])
        self.assertEqual(page["paragraphs"], 8)
        self.assertEqual(page["verseNumbers"], [str(n) for n in range(1, 32)])
        self.assertEqual(page["referenceText"], "Genesis 1")
        self.assertEqual(page["fragmentCount"], GEN1_TOTAL)
        self.assertEqual(page["tallyText"], _tally(_passages(GEN1_SPINE)))

    def test_the_page_terminates(self):
        page = self.page("bible-identity-forms")
        self.assertEqual(page["busy"], "false")
        self.assertEqual(page["statusWrites"], [_spoken("Genesis 1", _passages(GEN1_SPINE))])
        self.assertEqual(page["errorSections"], [])


class NullBootstrapTerminalStateTest(ReplayTest):
    """A SUCCESSFUL fetch that answers `null` is a terminal state.

    A 200 carrying JSON `null`, a list or a scalar is a document and is not the
    record asked for. The page once stood at "Loading…" for ever over it. Each
    of these pins the whole terminal state: nothing left loading, one spoken
    line, a way to try again, and the reader's address as they typed it.
    """

    SHELL = {
        "referenceText": "Unavailable",
        "bookLabels": ["Unavailable"],
        "voiceLabels": ["Unavailable"],
        "bibleLabels": ["Unavailable"],
        "selectValues": {"book": "", "chapter": "", "bible": ""},
        "tallyText": None,
        "busy": "false",
        "activeElement": "body",
        "hashWrites": [],
        "replaced": [],
        "errorSections": [],
        "waiting": [],
        "fragmentCount": 0,
        "fragmentIds": [],
        "verseNumbers": [],
        "leads": [],
        "blocked": [],
        "staticEntry": False,
        "stepButtons": [True, True],
    }

    def test_every_unusable_bootstrap_renders_one_identical_terminal_page(self):
        # The whole rendered state, not a chosen field: eight bootstrap
        # failures, one shell, differing ONLY in the reason given and in the
        # address the reader arrived with.
        journals = {"fetched", "hashWrites", "replaced", "statusWrites",
                    "snapshots", "released", "requests", "replacedStates",
                    "descriptorReads", "spineReads", "ownership",
                    "projectionIds", "projectionPasses",
                    # V14: the identity, ownership, accessor and inventory
                    # journals are per-session records of HOW the page was
                    # reached, never of what it rendered.
                    "consumerRefs", "authoritativeRefs", "projectionRowRefs",
                    "witness", "asks", "sourceCalls", "memberReads",
                    # V15: the transport-owner and body-application journals
                    # are per-session records of WHO asked and who wrote, not
                    # of what stands on the page.
                    "transports", "applied", "observations",
                    "publication", "writeBreak", "escaped",
                    "immutability"}
        base = {key: value for key, value in self.page("null-index").items()
                if key not in journals
                     and key not in ("hash", "statusText", "failureText")}
        for name in ("null-index-cold", "list-index", "malformed-canon",
                     "scalar-index", "null-bibles", "bootstrap-failure",
                     "bootstrap-bibles-failure"):
            with self.subTest(scenario=name):
                other = {key: value for key, value in self.page(name).items()
                         if key not in journals
                     and key not in ("hash", "statusText", "failureText")}
                self.assertEqual(other, base)

    def test_no_unusable_bootstrap_asks_for_a_chapter_or_writes_a_route(self):
        # Three root requests and nothing else: a page that cannot read its
        # index must not go on to fetch, tally or push anything.
        for name in ("null-index", "null-index-cold", "null-bibles", "list-index",
                     "malformed-canon", "scalar-index", "bootstrap-failure",
                     "bootstrap-bibles-failure"):
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertEqual(page["fetched"],
                                 ["structure/catena/index.json", "bibles.json",
                                  "structure/paragraphs/index.json"])
                self.assertEqual(page["hashWrites"], [])
                self.assertEqual(page["replaced"], [])

    #: One sentence for every cause. Which file failed, and how, is a fact
    #: about the site and not about anything a reader can do; what they can do
    #: is try again, and the page offers it.
    SAID = ("The list of books could not be read, so nothing can be opened yet."
            " Check your connection and try again.")

    EVERY = ("null-index", "null-index-cold", "null-bibles", "list-index", "malformed-canon",
             "scalar-index", "bootstrap-failure", "bootstrap-bibles-failure")

    def test_every_unusable_start_ends_in_one_stated_failure(self):
        for name in self.EVERY:
            with self.subTest(scenario=name):
                page = self.page(name)
                for key, value in self.SHELL.items():
                    self.assertEqual(page[key], value, key)
                self.assertEqual(page["failed"], [{"column": "page", "said": self.SAID, "retry": True}])
                self.assertEqual(page["statusWrites"], [self.SAID])
                self.assertEqual(page["statusText"], self.SAID)
                for claim in ("no commentary", "404", ".json"):
                    self.assertNotIn(claim, self.SAID)

    def test_the_address_is_left_as_the_reader_gave_it(self):
        self.assertEqual(self.page("null-index-cold")["hash"], "", "none may be manufactured")
        for name in ("null-index", "null-bibles", "list-index"):
            with self.subTest(scenario=name):
                self.assertEqual(self.page(name)["hash"], GEN1)


class GenuinelyLateStaleWorkTest(ReplayTest):
    """V6 §13 — work that completes AFTER the next state has fully settled.

    The V5 §9 scenarios released every parked request BEFORE navigating away,
    so no late work ever existed and "nothing stale survives" could not fail.
    These hold action A open across B: A's request is issued, B is chosen and
    allowed to settle completely, and ONLY THEN is A resolved or rejected.

    The proof of lateness is asserted, not assumed:
    `test_the_late_work_is_really_late` shows the request was issued before B,
    had not completed when B began, and is released by a step that stands after
    B's step in the scenario itself.
    """

    # The keys a stale completion could plausibly move: route, history,
    # announcement, tally, busy, focus and everything rendered.
    #
    # CORRECTED ORACLE (V7). The V6 guard omitted the FINAL STATUS SINK. It
    # compared `statusWrites` — the journal of everything ever spoken — which
    # a late completion cannot shorten and could only lengthen. What a reader
    # or a screen reader actually meets is `statusText`, the live region's
    # current contents, and a stale write that REPLACED the standing
    # announcement with an older one would leave the journal identical and
    # the region wrong. The V6 review named that gap, and it is the reason
    # the rest of this list is now enumerated rather than sampled: every
    # projection the page writes on a settled route is guarded, so a sink
    # added later is guarded by having to be added here too.
    GUARDED = ("hash", "hashWrites", "replaced", "statusWrites", "statusText",
               "tallyText", "commentaryTitle", "busy", "activeElement",
               "referenceText", "selectValues", "reference", "layout",
               "fragmentCount", "fragmentIds", "fragmentTexts", "works", "tiers",
               "openIds", "errorSections", "failed", "waiting", "notices", "notes",
               "dataStates", "empty", "refusalCount", "refusal",
               "absenceSummary", "absenceReasons", "absencePartials",
               "paragraphNote", "verseNumbers", "versesChosen", "leads",
               "blocked", "sections", "voice", "voiceLabels", "authorOptions",
               "stepButtons", "openAll", "classes", "langAttributes", "licences")

    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        cls.GEN1_SPOKEN = _spoken("Genesis 1", _passages(GEN1_SPINE))
        cls.GEN2_SPOKEN = _spoken("Genesis 2", _passages(GEN2_SPINE))
        cls.GEN2_TALLY = _tally(_passages(GEN2_SPINE))

    def steps_of(self, name: str) -> list:
        return [one for one in SCENARIOS if one["name"] == name][0].get("steps", [])

    def assert_unchanged_by_the_late_completion(self, name, settled, late):
        """Every guarded key, compared AND pinned by the caller: identical
        snapshots prove the late work changed nothing, and the caller's exact
        values prove the pair is not identically wrong."""
        before = self.snapshot(name, settled)
        after = self.snapshot(name, late)
        for key in self.GUARDED:
            self.assertEqual(after[key], before[key], f"{name}: {key} moved late")
        # And it asked for nothing new on its way past — nor did the settled
        # route acquire any request ownership it did not already hold. A lost
        # connection is tried once more, for the same file and no other.
        again = []
        for step in self.steps_of(name):
            if step.get("label") == late and step.get("outcome") == "fail":
                again = [one for one in before["fetched"] if step["path"] in one]
                self.assertEqual(len(again), 1, name)
        self.assertEqual(after["fetched"], before["fetched"] + again, name)
        # The release really happened: `released` counts parked requests LET
        # GO, so a late completion that changed nothing is told apart from one
        # that never occurred.
        self.assertGreater(after["released"], before["released"], name)
        return after

    def test_the_late_work_is_really_late(self):
        for name in ("genuinely-late-action", "genuinely-late-action-failure",
                     "genuinely-late-malformed"):
            with self.subTest(scenario=name):
                order = [(one["do"], one.get("label")) for one in self.steps_of(name)]
                self.assertEqual(order, [("openFirstFragment", "a-held"), ("selectChapter", "b-settled"),
                                         ("release", "a-late")])
                held = self.snapshot(name, "a-held")
                asked = [one for one in held["fetched"] if one.startswith("structure/catena/text/")]
                self.assertEqual(len(asked), 1)
                self.assertIn(self.steps_of(name)[2]["path"], asked[0])
                self.assertEqual(held["fragmentTexts"], ["Loading…"], "it had not completed")
        self.assertNotIn("Loading…", self.snapshot("default", "opened")["fragmentTexts"],
                         "the control: the same action undeferred completes at once")

    def test_a_genuinely_late_success_changes_nothing_of_the_settled_route(self):
        self.settled_on_genesis_2(self.assert_unchanged_by_the_late_completion(
            "genuinely-late-action", "b-settled", "a-late"))

    def test_a_genuinely_late_failure_erases_nothing_of_the_settled_route(self):
        # A stale REJECTION owns no error: the whole journal is pinned.
        self.settled_on_genesis_2(self.assert_unchanged_by_the_late_completion(
            "genuinely-late-action-failure", "b-settled", "a-late"))

    def test_a_genuinely_late_malformed_payload_settles_nothing_of_its_own(self):
        self.settled_on_genesis_2(self.assert_unchanged_by_the_late_completion(
            "genuinely-late-malformed", "b-settled", "a-late"), "Genesis 1. 3 passages of commentary.")

    def test_a_late_spine_cannot_repaint_a_refused_address(self):
        order = [(one["do"], one.get("label")) for one in self.steps_of("late-after-invalidation")]
        self.assertEqual(order, [("hash", "invalid"), ("release", "late")])
        invalid = self.snapshot("late-after-invalidation", "invalid")
        self.assertIn("structure/catena/01-gen/001.json", invalid["fetched"])
        said = ["The address is unchanged; the values not used are listed."]
        self.assertEqual(invalid["statusWrites"], said, "Genesis 1 was still on its way")
        after = self.assert_unchanged_by_the_late_completion("late-after-invalidation", "invalid", "late")
        self.assertEqual(after["hash"], "#book=Foo&chapter=1&bible=douay-rheims")
        self.assertEqual(after["hashWrites"], [])
        self.assertEqual(after["replaced"], [])
        self.assertEqual(after["statusWrites"], said)
        self.assertIsNone(after["tallyText"])
        self.assertEqual(after["busy"], "false")
        self.assertEqual(after["activeElement"], "body")
        self.assertEqual(after["referenceText"], "Address not used")
        self.assertEqual(after["fragmentIds"], [])
        self.assertEqual(after["errorSections"], [{
            "heading": "This address cannot be used as written", "state": "error",
            "details": ["book=Foo is not a book of this canon."], "recoveryHref": GEN1}])

    def settled_on_genesis_2(self, after, first=None):
        self.assertEqual(after["hash"], GEN2)
        self.assertEqual(after["hashWrites"], [GEN2], "B's action pushed one entry, and A adds none")
        self.assertEqual(after["statusWrites"], [first or self.GEN1_SPOKEN, self.GEN2_SPOKEN],
                         "the late arrival speaks nothing, and unsays nothing")
        self.assertEqual(after["tallyText"], self.GEN2_TALLY)
        self.assertEqual(after["busy"], "false")
        self.assertEqual(after["activeElement"], "chapter-select")
        self.assertEqual(after["referenceText"], "Genesis 2")
        self.assertEqual(after["selectValues"], {"book": "Gen", "chapter": "2", "bible": "douay-rheims"})
        self.assertEqual(after["fragmentCount"], GEN2_TOTAL)
        self.assertEqual(sorted(after["fragmentIds"]), sorted(one["id"] for one in GEN2_SPINE["fragments"]))
        self.assertEqual(after["errorSections"], [])
        self.assertEqual(after["failed"], [])
        self.assertEqual(after["refusalCount"], 0)
        self.assertEqual(after["fragmentTexts"], [], "no passage of Genesis 2 was opened, by anyone")


class RoutableIdentityTest(ReplayTest):
    """V6 §11 — a refused identity never becomes a URL, proved by asking.

    The identity tests beside this one pin that an unsafe id is carried as no
    identity: it composes no href and `fragmentIds` records nothing for it.
    That is necessary and it is not sufficient, and the distinction is the
    same one the V5 review made about evidence generally. OPENING a fragment
    is what turns its id into a fetched URL, and a scenario that opens only
    the safe fragment cannot fail on the defect: "no unsafe path was
    requested" holds because nothing asked. These two scenarios ask.
    """

    # Six ids that are sound TEXT and name nothing here: a traversal, a
    # spaced string, an upper-case form, whitespace, a trailing separator,
    # and a percent-encoded traversal.
    REFUSED = ("passwd", "etc", "..", "%2e", "Upper", "trailing/", " ")

    def test_opening_every_refused_fragment_composes_no_request(self):
        # Seven fragments opened, one text file fetched. Before V6 the six
        # refused ids each appended themselves to the text prefix, so
        # `structure/catena/text/../../../etc/passwd.json` was requested.
        page = self.page("unsafe-identities-opened")
        self.assertEqual(page["fetched"], [
            "structure/catena/index.json",
            "bibles.json",
            "structure/paragraphs/index.json",
            "structure/catena/scripture/01-gen.json",
            "structure/catena/01-gen/001.json",
            "structure/paragraphs/douay-rheims/01-gen/001.json",
            "douay-rheims/chapters/Gen/1.json",
            "structure/catena/text/safe-first.json",
        ])
        for asked in page["fetched"]:
            for form in self.REFUSED:
                self.assertNotIn(form, asked, f"{form!r} reached {asked!r}")

    def test_the_safe_sibling_is_the_one_thing_asked_for(self):
        page = self.page("unsafe-identities-opened")
        self.assertEqual(Counter(page["fragmentIds"]),
                         Counter(["safe-first", "", "", "", "", "", "",
                                  "coerced-source", "proto-source", "safe-last"]))
        self.assertEqual(page["fragmentCount"], 10, "refusing six identities costs no passage its line")
        self.assertEqual(page["busy"], "false")
        self.assertEqual(page["statusWrites"], ["Genesis 1. 10 passages of commentary."])

    def test_an_edition_that_cannot_name_itself_is_not_a_route(self):
        # The other half of the same question, one level up. An edition id is
        # a directory in the chapter request, so an unnameable one admitted to
        # the manifest was a published edition as far as the address grammar
        # could tell, and the page fetched `../../escape/chapters/Gen/1.json`.
        # It is now refused before the manifest, so the address fails closed.
        #
        # CORRECTED ORACLE (V7). The failing closed is unchanged and is the
        # whole of the security claim: the reader's text is kept, no request
        # is composed through the refused id, and the recovery link stands.
        # What is corrected is the SENTENCE. This manifest carries four
        # records that cannot name themselves — one of them the very value
        # cited — so the page could not read the set of published editions
        # whole, and "is not a published edition" is a claim about what this
        # project publishes made out of a manifest it failed to read. The V6
        # review named that class of sentence a semantic-integrity blocker.
        # The page now says the thing it can support.
        page = self.page("unsafe-bible-route")
        self.assertEqual(page["hash"], "#book=Gen&chapter=1&bible=../../escape",
                         "the URL keeps the reader's own text")
        self.assertEqual(page["referenceText"], "Address not used")
        self.assertEqual(page["errorSections"], [{
            "heading": "This address cannot be used as written",
            "state": "error",
            "details": ["bible=../../escape is not a value this page could match;"
                        " the record it would be matched against could not be"
                        " read whole."],
            "recoveryHref": "#book=Gen&chapter=1&bible=douay-rheims",
        }])
        self.assertEqual(page["fetched"], ["structure/catena/index.json",
                                           "bibles.json",
                                           "structure/paragraphs/index.json"],
                         "nothing was fetched through the refused id")

    def test_only_the_nameable_editions_are_offered_as_route_values(self):
        page = self.page("unsafe-bible-route")
        self.assertEqual(page["bibleLabels"], ["Douay-Rheims", "Clementine Vulgate (Latin)"])
        self.assertEqual(page["bibleValues"], ["douay-rheims", "clementine-vulgate"])
        self.assertEqual(page["busy"], "false")

    def test_a_refused_fragment_says_so_rather_than_loading(self):
        page = self.page("unsafe-identities-opened")
        self.assertEqual(Counter(page["fragmentTexts"])[NO_TEXT_SAID] + Counter(page["fragmentTexts"])[REFUSED_SAID], 6)
        self.assertNotIn("Loading…", page["fragmentTexts"])


class VisibleFailureTextTest(ReplayTest):
    """The failure a reader SEES is the one that is spoken."""

    def test_the_page_shows_the_failure_it_announces(self):
        for name in NullBootstrapTerminalStateTest.EVERY:
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertEqual(page["failureText"], page["statusText"])

    def test_a_page_that_rendered_never_shows_a_failure_paragraph(self):
        for name in ("default", "mixed-collection", "finding-order",
                     "padded-verses", "unsafe-identities-opened"):
            with self.subTest(scenario=name):
                self.assertIsNone(self.page(name)["failureText"])


class V7TextPathRequestSinkTest(ReplayTest):
    """V7 §5 — an unvalidated `text_path` reaches no request.

    `chapterFragments` copied every raw property forward and then overwrote
    `text_path` only when the file's prefix AND the fragment's id could both
    be read. Where either could not, the record's own value survived the copy
    and `openFragment` handed it to `T.loadJSON`. The twelfth fragment of
    `V7_TEXT_PATH_FIXTURE` is that case exactly.

    Both scenarios OPEN EVERY FRAGMENT, because a request is only composed
    when a fragment is opened and a scenario that opens one proves nothing
    about the eleven beside it.
    """

    BOOTSTRAP = [
        "structure/catena/index.json",
        "bibles.json",
        "structure/paragraphs/index.json",
        "structure/catena/scripture/01-gen.json",
        "structure/catena/01-gen/001.json",
        "structure/paragraphs/douay-rheims/01-gen/001.json",
        "douay-rheims/chapters/Gen/1.json",
    ]

    # The eleven fragments whose id can be read, each addressed by the path
    # the page COMPOSED from the file's own prefix and the fragment's own id.
    # The twelfth names no identity, so it addresses nothing.
    COMPOSED = ["structure/catena/text/%s.json" % one for one in (
        "path-valid", "path-object", "path-array", "path-number", "path-null",
        "path-empty", "path-space", "path-traversal", "path-absolute",
        "path-encoded", "path-boolean")]

    def opened(self, name):
        return self.snapshot(name, "opened")

    def test_every_request_is_composed_and_none_is_carried(self):
        # The whole request journal, in order, pinned entire. Not "no `..`
        # appears": the exact set, so a request this page should not make
        # fails here whatever it looks like.
        self.assertEqual(self.opened("v7-text-path")["fetched"],
                         self.BOOTSTRAP + self.COMPOSED)

    def test_the_proven_v6_hole_makes_no_request_at_all(self):
        # A record id and an injected traversal, together — the combination
        # the V6 review proved reached the sink. Neither identity can be read,
        # so nothing is composed and nothing is carried: the fragment says it
        # carries no text file, which is the truth about it.
        fetched = self.opened("v7-text-path")["fetched"]
        self.assertNotIn("../../../etc/shadow.json", fetched)
        self.assertFalse([one for one in fetched if "etc/" in one or ".." in one],
                         fetched)
        page = self.opened("v7-text-path")
        self.assertEqual(
            page["fragmentTexts"][11],
            NO_TEXT_SAID)

    def test_no_malformed_value_survives_projection_into_a_url(self):
        # Object, array, number, null, empty, whitespace, traversal, absolute,
        # percent-encoded and boolean, all standing on fragments whose ids ARE
        # readable. Every one of them is addressed by its own composed path,
        # so not one of the carried values reached a URL in any form —
        # stringified, encoded, or kept as a fallback.
        fetched = self.opened("v7-text-path")["fetched"]
        for carried in ("[object Object]", "%2e", "/etc/", "..", "shadow"):
            with self.subTest(carried=carried):
                self.assertFalse([one for one in fetched if carried in one],
                                 "%r reached the request sink" % carried)
        # And every request the chapter made was composed from a fragment's
        # own id, so no coerced form of a carried value can be hiding in one.
        for one in fetched[len(self.BOOTSTRAP):]:
            self.assertIn(one, self.COMPOSED, one)

    def test_the_whole_chapter_still_stands_and_terminates(self):
        # Refusing eleven carried paths costs no fragment its row, and the
        # route completes: a page that fails closed by falling over is not
        # failing closed.
        page = self.opened("v7-text-path")
        self.assertEqual(page["fragmentCount"], 12)
        self.assertTrue(page["tallyText"].endswith(" · 12 passages"))
        self.assertEqual(page["statusWrites"],
                         ["Genesis 1. 12 passages of commentary."])
        self.assertEqual(page["busy"], "false")
        self.assertEqual(page["errorSections"], [])
        self.assertEqual(page["hash"], GEN1)
        self.assertEqual(page["hashWrites"], [])
        self.assertEqual(page["replaced"], [])
        self.assertEqual(page["activeElement"], "body")
        self.assertIsNone(page["failureText"])

    def test_a_carried_path_is_taken_only_for_the_fragment_that_owns_it(self):
        # THE SAMPLE-CORPUS SHAPE. This spine states no `text_prefix`, so
        # nothing can be composed and the carried value is the only candidate
        # there is. It is accepted for exactly one of the ten fragments: the
        # one whose path is a relative JSON file of this data root's grammar
        # AND whose stem is that fragment's own validated id.
        #
        # `carried-other` is the discriminating case. Its path is sound,
        # relative, correctly formed and inside the text directory — and it
        # names somebody else's file, so it is not this fragment's text and is
        # not requested.
        self.assertEqual(
            self.opened("v7-text-path-no-prefix")["fetched"],
            self.BOOTSTRAP + ["structure/catena/text/carried-valid.json"])

    def test_the_nine_refused_carriers_say_they_carry_no_text(self):
        page = self.opened("v7-text-path-no-prefix")
        self.assertEqual(page["fragmentCount"], 10)
        said = NO_TEXT_SAID
        self.assertEqual(page["fragmentTexts"][1:], [said] * 9)
        self.assertEqual(page["busy"], "false")
        self.assertTrue(page["tallyText"].endswith(" · 10 passages"))


class V8TextNamespaceRequestSinkTest(ReplayTest):
    """V8 §1 — only the owned namespace reaches the request sink.

    The V7 review proved the hole at `fetch`, twice: a well-formed prefix of
    another directory composed `structure/paragraphs/<id>.json` and requested
    it, and a carried `structure/paragraphs/text/<same-id>.json` passed the
    same-stem check and fetched a real Sources text sharing that id. Both
    scenarios plant a body at the wrong-namespace address, so a leak here is a
    SERVED, RENDERED page — caught by the journal and by the words alike.

    Every scenario opens every fragment, so `fetched` afterwards is the
    complete set of requests the whole chapter can cause.
    """

    BOOTSTRAP = V7TextPathRequestSinkTest.BOOTSTRAP

    NO_TEXT = NO_TEXT_SAID
    REFUSED = REFUSED_SAID

    def opened(self, name):
        return self.snapshot(name, "opened")

    def test_a_wrong_namespace_prefix_composes_no_request(self):
        # The whole journal, pinned entire: three readable ids under a
        # `structure/paragraphs/` prefix compose nothing — not the carried
        # form, not a same-stem fallback, not a rewritten one.
        page = self.opened("v8-wrong-namespace-prefix")
        self.assertEqual(page["fetched"], self.BOOTSTRAP)

    def test_a_padded_right_namespace_prefix_is_not_repaired(self):
        # `"  structure/catena/text/  "` trimmed into validity composed a
        # VALID address, which is why the planted body sits at one: repair is
        # the page deciding what the record meant, and it makes no request.
        page = self.opened("v8-padded-prefix")
        self.assertEqual(page["fetched"], self.BOOTSTRAP)

    def test_a_carried_path_is_requested_only_inside_the_owned_namespace(self):
        # Ten same-looking tails; one owned namespace. The journal holds the
        # bootstrap and exactly one text request, and every post-bootstrap
        # request begins with the byte-exact namespace.
        page = self.opened("v8-wrong-namespace-carried")
        self.assertEqual(page["fetched"],
                         self.BOOTSTRAP + ["structure/catena/text/ns-valid.json"])
        for one in page["fetched"][len(self.BOOTSTRAP):]:
            self.assertTrue(one.startswith("structure/catena/text/"), one)

    def test_the_planted_wrong_namespace_body_is_never_shown(self):
        # The reviewer's reproduction rendered the other namespace's words.
        # Here the same words are planted and must appear NOWHERE: not as a
        # fragment's text, not as stale substitution, not as an absence claim.
        for name in ("v8-wrong-namespace-prefix", "v8-padded-prefix",
                     "v8-wrong-namespace-carried"):
            with self.subTest(scenario=name):
                page = self.opened(name)
                self.assertFalse(
                    [one for one in page["fetched"] if "PLANTED" in one])
                for said in page["fragmentTexts"]:
                    self.assertNotIn("PLANTED", said)
                    self.assertNotIn("not this route's text", said)

    def test_each_refused_fragment_states_its_own_terminal_claim(self):
        # A refused address is not a fragment lost and not a claim invented:
        # the row stands and the route terminates — busy released, status
        # written, no error section, no history write, nothing replaced. V10:
        # the two no-text states say different things, because they ARE
        # different things. A STATED wrong-namespace prefix is a refusal, and
        # the row says so; a carried path discarded under a spine that stated
        # NO prefix is genuine absence, and the absence sentence stands.
        prefixed = self.opened("v8-wrong-namespace-prefix")
        self.assertEqual(prefixed["fragmentCount"], 3)
        self.assertEqual(prefixed["fragmentTexts"], [self.REFUSED] * 3)
        self.assertTrue(prefixed["tallyText"].endswith(" · 3 passages"))
        self.assertEqual(prefixed["statusWrites"],
                         ["Genesis 1. 3 passages of commentary."])
        carried = self.opened("v8-wrong-namespace-carried")
        self.assertEqual(carried["fragmentCount"], 10)
        self.assertEqual(carried["fragmentTexts"][1:], [self.NO_TEXT] * 9)
        for page in (prefixed, carried):
            self.assertEqual(page["busy"], "false")
            self.assertEqual(page["errorSections"], [])
            self.assertEqual(page["hash"], GEN1)
            self.assertEqual(page["hashWrites"], [])
            self.assertEqual(page["replaced"], [])
            self.assertIsNone(page["failureText"])


class V9ComposedPrefixFallbackClosureTest(ReplayTest):
    """V9 §1 — refusal opens no carried door; only genuine absence does.

    The V8 review proved the composed escape the primitive validators could
    not see: a prefix the file stated and the page REFUSED collapsed into the
    same '' as a prefix the file never stated, and the carried `text_path`
    door opened on that one ''. The reviewer's exact vector — a
    `structure/paragraphs/` prefix beside a valid carried
    `structure/catena/text/fallback-owned.json` — fetched the carried file
    and rendered its planted body as an ordinary success.

    Three states, each pinned at the production sinks: ABSENT may consult a
    validated carried path; PRESENT-VALID composes from the prefix and asks
    no fallback; PRESENT-INVALID is terminal — no request, no substitution,
    no stale body, cold, prewarmed, or late.
    """

    BOOTSTRAP = V7TextPathRequestSinkTest.BOOTSTRAP

    NO_TEXT = NO_TEXT_SAID
    REFUSED = REFUSED_SAID

    FALLBACK = "structure/catena/text/fallback-owned.json"

    # What walking to Genesis 2 costs, exactly: the spine, the Scripture,
    # and the paragraph layer — never a text body.
    GEN2_ARRIVAL = ["structure/catena/01-gen/002.json",
                    "structure/paragraphs/douay-rheims/01-gen/002.json",
                    "douay-rheims/chapters/Gen/2.json"]

    GEN1_SPOKEN = "Genesis 1. 1 passage of commentary."
    GEN2_SPOKEN = "Genesis 2. 1 passage of commentary."

    def opened(self, name):
        return self.snapshot(name, "opened")

    @staticmethod
    def journal(pairs):
        # The OWNED journal a snapshot must hold, entire: each request's
        # path beside the step that owns it, in sequence — V10, the V9
        # review: ownership was inferred from counts, and a substitute
        # request could hide inside an equal count. V11 adds the kind each
        # address asks for and what became of the request, so the packaged
        # journal reproduces the ownership claim without the harness.
        return request_journal(pairs)

    @classmethod
    def owned(cls, tail):
        return cls.journal(
            [(path, "start") for path in cls.BOOTSTRAP] + tail)

    def test_the_v8_escape_composes_no_request_cold(self):
        # THE CENTRAL ACCEPTANCE REGRESSION: the reviewer's exact vector and
        # its padded twin, from a cold page. The whole journal, pinned
        # entire: no refused-prefix request, no carried-fallback request, no
        # other text-body request.
        for name in ("v9-refused-prefix-carried", "v9-padded-prefix-carried"):
            with self.subTest(scenario=name):
                page = self.opened(name)
                self.assertEqual(page["fetched"], self.BOOTSTRAP)

    def test_the_planted_fallback_body_reaches_no_sink(self):
        # The reviewer's reproduction rendered the carried body. Here the
        # same body must appear NOWHERE: not in the journal, not as a
        # fragment's text, not as an absence claim.
        for name in ("v9-refused-prefix-carried", "v9-padded-prefix-carried"):
            with self.subTest(scenario=name):
                page = self.opened(name)
                self.assertFalse(
                    [one for one in page["fetched"] if "PLANTED" in one])
                for said in page["fragmentTexts"]:
                    self.assertNotIn("PLANTED", said)
                    self.assertNotIn("genuine absence", said)

    def test_the_refused_route_terminates_truthfully_cold(self):
        # Every terminal sink, enumerated and pinned to its EXPECTED value:
        # the row stands under its own identity and says its stated
        # reference was refused — not that it carries no file — the tally
        # counts it, the status is written once and STANDING, busy is
        # released, the route, history and history.state are the reader's
        # own, focus stayed on the body a cold arrival leaves it on, every
        # request is the bootstrap's, and nothing failed. V10: the V9 focus
        # assertion compared another scenario whose own focus was unpinned,
        # and the refused row still spoke the absence sentence.
        for name in ("v9-refused-prefix-carried", "v9-padded-prefix-carried"):
            with self.subTest(scenario=name):
                page = self.opened(name)
                self.assertEqual(page["fetched"], self.BOOTSTRAP)
                self.assertEqual(page["requests"], self.owned([]))
                self.assertEqual(page["fragmentCount"], 1)
                self.assertEqual(page["fragmentIds"], ["fallback-owned"])
                self.assertEqual(page["fragmentTexts"], [self.REFUSED])
                self.assertNotIn(self.NO_TEXT, page["fragmentTexts"])
                self.assertTrue(page["tallyText"].endswith(" · 1 passage"))
                self.assertEqual(page["statusWrites"], [self.GEN1_SPOKEN])
                self.assertEqual(page["statusText"], self.GEN1_SPOKEN)
                self.assertEqual(page["busy"], "false")
                self.assertEqual(page["hash"], GEN1)
                self.assertEqual(page["hashWrites"], [])
                self.assertEqual(page["replaced"], [])
                self.assertEqual(page["replacedStates"], [])
                self.assertEqual(page["historyState"], "numbered")
                self.assertEqual(page["errorSections"], [])
                self.assertIsNone(page["failureText"])
                self.assertEqual(page["activeElement"], "body")

    def test_genuine_absence_still_opens_the_carried_door(self):
        # The door this closure must NOT close: no prefix stated, a valid
        # same-stem carried path — exactly one request, and the body shows.
        page = self.opened("v9-absent-prefix-carried")
        self.assertEqual(page["fetched"], self.BOOTSTRAP + [self.FALLBACK])
        self.assertEqual(page["requests"],
                         self.owned([(self.FALLBACK, "opened")]))
        self.assertEqual(len(page["fragmentTexts"]), 1)
        self.assertIn("PLANTED FALLBACK BODY", page["fragmentTexts"][0])
        self.assertEqual(page["busy"], "false")
        self.assertEqual(page["errorSections"], [])

    def test_a_valid_prefix_composes_its_own_address_and_asks_no_fallback(self):
        # PRESENT-VALID: the prefix determines text identity, so the one
        # request is the composed address — the carried address, planted and
        # valid, goes unasked — and the WHOLE terminal vector is pinned,
        # because the V9 review found this control asserted only request and
        # body. No refused sentence and no absence sentence stands anywhere
        # on a row whose reference was honoured.
        page = self.opened("v9-valid-prefix-carried")
        composed = "structure/catena/text/deeper/fallback-owned.json"
        self.assertEqual(page["fetched"], self.BOOTSTRAP + [composed])
        self.assertEqual(page["requests"], self.owned([(composed, "opened")]))
        self.assertEqual(page["fragmentCount"], 1)
        self.assertEqual(page["fragmentIds"], ["fallback-owned"])
        self.assertEqual(
            page["fragmentTexts"],
            ["Composed from the stated prefix and the fragment's own id."])
        self.assertNotIn(self.REFUSED, page["fragmentTexts"])
        self.assertNotIn(self.NO_TEXT, page["fragmentTexts"])
        self.assertTrue(page["tallyText"].endswith(" · 1 passage"))
        self.assertEqual(page["statusWrites"], [self.GEN1_SPOKEN])
        self.assertEqual(page["statusText"], self.GEN1_SPOKEN)
        self.assertEqual(page["busy"], "false")
        self.assertEqual(page["hash"], GEN1)
        self.assertEqual(page["hashWrites"], [])
        self.assertEqual(page["replaced"], [])
        self.assertEqual(page["replacedStates"], [])
        self.assertEqual(page["historyState"], "numbered")
        self.assertEqual(page["errorSections"], [])
        self.assertIsNone(page["failureText"])
        self.assertEqual(page["activeElement"], "body")

    def test_a_prewarmed_fallback_is_not_substituted_into_the_refused_route(self):
        # The cache is keyed by path, so a body already fetched under
        # genuine absence could be substituted WITHOUT a request. The
        # refused route must neither ask again nor reuse. V10: the WHOLE
        # final journal is pinned with each request's owner — the V9 filter
        # over a slice would have passed a substitute wrong-namespace
        # request — and the terminal vector is pinned entire: row identity,
        # refused sentence, announcement journal, history, history.state,
        # focus on the select the reader walked with, and no stale body.
        prewarmed = self.snapshot("v9-prewarmed-fallback", "prewarmed")
        self.assertEqual(prewarmed["fetched"], self.BOOTSTRAP + [self.FALLBACK])
        self.assertIn("PLANTED FALLBACK BODY", prewarmed["fragmentTexts"][0])
        page = self.snapshot("v9-prewarmed-fallback", "opened")
        self.assertEqual(page["fetched"],
                         self.BOOTSTRAP + [self.FALLBACK] + self.GEN2_ARRIVAL)
        self.assertEqual(
            page["requests"],
            self.owned([(self.FALLBACK, "prewarmed")]
                       + [(path, "refused") for path in self.GEN2_ARRIVAL]))
        self.assertEqual(page["fragmentCount"], 1)
        self.assertEqual(page["fragmentIds"], ["fallback-owned"])
        self.assertEqual(page["fragmentTexts"], [self.REFUSED])
        self.assertNotIn(self.NO_TEXT, page["fragmentTexts"])
        for said in page["fragmentTexts"]:
            self.assertNotIn("PLANTED", said)
        self.assertTrue(page["tallyText"].endswith(" · 1 passage"))
        self.assertEqual(page["statusWrites"],
                         [self.GEN1_SPOKEN, self.GEN2_SPOKEN])
        self.assertEqual(page["statusText"], self.GEN2_SPOKEN)
        self.assertEqual(page["busy"], "false")
        self.assertEqual(page["hash"], GEN2)
        self.assertEqual(page["hashWrites"], [GEN2])
        self.assertEqual(page["replaced"], [])
        self.assertEqual(page["replacedStates"], [])
        self.assertEqual(page["historyState"], "numbered")
        self.assertEqual(page["errorSections"], [])
        self.assertIsNone(page["failureText"])
        self.assertEqual(page["activeElement"], "chapter-select")

    def test_the_late_fallback_is_really_late(self):
        # Without this the late guard is vacuous: A's request really went
        # out before B was chosen, and it had NOT completed — the opened
        # fragment still stands at "Loading…".
        held = self.snapshot("v9-late-fallback", "a-held")
        asked = [one for one in held["fetched"]
                 if one.startswith("structure/catena/text/")]
        self.assertEqual(asked, [self.FALLBACK])
        self.assertEqual(held["fragmentTexts"][0], "Loading…")

    def expected_b_terminal(self, fallback="held"):
        # B'S WHOLE TERMINAL VECTOR, AS EXPECTED VALUES. `fallback` is what has
        # become of A's parked request: the one fact the release may change.
        # Every guarded key has a value here, so nothing is held only by being
        # equal before and after, where it could be equally wrong.
        return {
            **settled_on_one_passage(REFUSED_SAID, missing=True),
            "fetched": self.BOOTSTRAP + [self.FALLBACK] + self.GEN2_ARRIVAL,
            "requests": self.owned([(self.FALLBACK, "a-held", fallback)]
                                   + [(path, "b-settled") for path in self.GEN2_ARRIVAL]),
        }

    def test_every_guarded_field_has_an_expected_value(self):
        # The class names say how things are drawn, and are compared only before and after.
        guarded = set(GenuinelyLateStaleWorkTest.GUARDED) - {"classes"}
        self.assertEqual(sorted(guarded - set(self.expected_b_terminal())), [],
                         "guarded fields left to before/after equality alone")

    def test_a_late_fallback_cannot_touch_the_refused_terminal_state(self):
        # B settled terminal with its rows open; A completes late. Every
        # guarded projection of the settled route is still compared entire,
        # and on top of the comparison — which cannot see a value
        # identically wrong on both sides — every material B sink is pinned
        # to its EXPECTED value before AND after the release: the owned
        # journal, the row under its own identity, the refused sentence, the
        # announcement journal and the standing status, tally, busy, route,
        # history and history.state, focus, and the error and failure sinks.
        # The release itself is pinned exactly: zero let go before, one
        # after, and the late request stays owned by A's own step.
        before = self.snapshot("v9-late-fallback", "b-opened")
        after = self.snapshot("v9-late-fallback", "a-late")
        for key in GenuinelyLateStaleWorkTest.GUARDED:
            self.assertEqual(after[key], before[key], f"{key} moved late")
        for label, snap, fallback in (("b-opened", before, "held"),
                                      ("a-late", after, "released")):
            with self.subTest(snapshot=label):
                for key, value in self.expected_b_terminal(fallback).items():
                    self.assertEqual(snap[key], value, f"{label}: {key}")
                self.assertNotIn(self.NO_TEXT, snap["fragmentTexts"])
                for said in snap["fragmentTexts"]:
                    self.assertNotIn("PLANTED", said)
        # THE RELEASE, PINNED EXACTLY. Zero let go while B settled, one
        # afterwards — and the journal names WHICH request moved and to
        # what, so "something late happened" is not taken on the count.
        self.assertEqual(before["released"], 0)
        self.assertEqual(after["released"], 1)
        moved = [(one["seq"], one["path"], one["outcome"])
                 for one, then in zip(after["requests"], before["requests"])
                 if one != then]
        self.assertEqual(moved, [(7, self.FALLBACK, "released")])


class V9PrefixStateClassificationTest(unittest.TestCase):
    """V9 §1 — the model itself holds three states, not a truthy two.

    Driven through the exported production model, because the page's replay
    can only see the states the composition lets out. ABSENT means the spine
    record does not carry the `text_prefix` property; everything carried —
    null, a record, a list, a number, a flag, '', whitespace, the wrong
    namespace, traversal, an absolute path, a malformed encoding, the padded
    right namespace, the `textual/` boundary spoof — is a statement, and a
    statement that fails `textTrail` is REFUSED: terminal, fallback
    forbidden, and kept on the row as `text_refused`.
    """

    CARRIED = "structure/catena/text/fallback-owned.json"

    def classified(self):
        script = """
        const M = require(%r);
        const carried = %r;
        const base = () => ({
          sources: {"1": {author: "A", work: "W"}},
          fragments: [{id: "fallback-owned", source: "1",
                       text_path: carried}]});
        const row = (file) => {
          const one = M.chapterFragments(file)[0];
          return {path: one.text_path, refused: one.text_refused};
        };
        const valid = base();
        valid.text_prefix = "structure/catena/text/deeper/";
        const refusedValues = [
          null, {}, [], 5, true, "", "   ",
          "structure/paragraphs/",
          "  structure/catena/text/  ",
          "../structure/catena/text/",
          "/structure/catena/text/",
          "structure/catena/%%2e%%2e/text/",
          "structure/catena/textual/"];
        console.log(JSON.stringify({
          absent: row(base()),
          valid: row(valid),
          refused: refusedValues.map((value) => {
            const file = base();
            file.text_prefix = value;
            return row(file);
          })}));
        """ % (str(CATENA / "catena-model.js"), self.CARRIED)
        done = subprocess.run(["node", "-e", script],
                              capture_output=True, text=True, check=True)
        return json.loads(done.stdout)

    def test_absent_valid_and_refused_are_three_states(self):
        told = self.classified()
        # ABSENT: the carried door may open, and nothing was refused.
        self.assertEqual(told["absent"],
                         {"path": self.CARRIED, "refused": False})
        # PRESENT-VALID: composed from the statement, carried door unasked.
        self.assertEqual(
            told["valid"],
            {"path": "structure/catena/text/deeper/fallback-owned.json",
             "refused": False})
        # PRESENT-INVALID, thirteen ways: terminal, and the refusal kept.
        self.assertEqual(told["refused"],
                         [{"path": "", "refused": True}] * 13)


class V14ProjectionAuthorityBase(ReplayTest):
    """Shared vocabulary for the V14 lane."""

    V9 = V9ComposedPrefixFallbackClosureTest
    BOOTSTRAP = V9.BOOTSTRAP
    CARRIED = "structure/catena/text/fallback-owned.json"
    HELD_BODY = "PLANTED FALLBACK BODY"
    NO_FILE = NO_TEXT_SAID
    UNAVAILABLE = CHAPTER_FAILED_SAID
    UNAVAILABLE_SPOKEN = "The commentary did not load."
    HELD_TALLY = "1 work · 1 passage"
    # `tally` and `voices` are asked of the passages this page makes from the
    # rows, and no longer of the chapter: the rows are the one reading.
    CONSUMERS = ("readability", "unfetched", "rows", "blocked", "leads", "refusal", "request",
                 "transport", "body", "provenance")
    RENDERED_CONSUMERS = ("readability", "unfetched", "rows", "blocked", "leads", "refusal")

    def owned(self, tail=()):
        return request_journal(
            [(path, "start") for path in self.BOOTSTRAP] + list(tail))

    def asks(self, name, label="opened"):
        """Every address this page resolved through a projected row."""
        return self.snapshot(name, label)["asks"]

    def one_authority(self, name, label="opened"):
        """The single authoritative projection of a readable chapter."""
        page = self.snapshot(name, label)
        self.assertEqual(len(page["authoritativeRefs"]), 1,
                         "one raw chapter, one normalization")
        return page, page["authoritativeRefs"][0]


class V14RequestOwnershipTest(V14ProjectionAuthorityBase):
    """V14 §§10-13 — a request is owned by the row that asked for it.

    The V13 review found ownership reconstructed after the fact by taking the
    first projected row whose path string matched the request path. Two rows
    carrying one address are then one owner, and a late completion belongs to
    whichever row a search finds first.

    The page no longer hands a string to the transport. `fragmentText(row)`
    resolves the address THROUGH the row, and the model records the row
    object and the projection that made it at the moment the address is
    resolved. Ownership is an object association from the moment the request
    exists.
    """

    def test_a_row_no_projection_made_addresses_nothing(self):
        # The rule underneath the ownership record: only a row this model
        # projected may resolve an address at all. A copy of a row is not
        # that row.
        told = json.loads(subprocess.run(
            [NODE, "-e", (
                "const M = require(process.argv[1]);"
                "const asked = (row) => (typeof M.textAsked === 'function'"
                " ? M.textAsked(row) : 'NO ROW-BOUND ADDRESS');"
                "const owns = (row) => (typeof M.rowProjection === 'function'"
                " ? M.rowProjection(row) : null);"
                "const file = {fragments: [{id: 'fallback-owned',"
                " source: '1', text_path:"
                " 'structure/catena/text/fallback-owned.json'}],"
                " sources: {'1': {author: 'A', work: 'W'}}};"
                "const made = M.chapterProjection(file);"
                "const row = made.rows[0];"
                "const copy = Object.assign({}, row);"
                "console.log(JSON.stringify({"
                " owned: asked(row),"
                " copied: asked(copy),"
                " forged: asked({text_path: row.text_path}),"
                " scalar: asked('structure/catena/text/x.json'),"
                " nothing: asked(null),"
                " sameProjection: owns(row) === made,"
                " copyProjection: owns(copy) === made}));"),
             str(CATENA / "catena-model.js")],
            capture_output=True, text=True, check=True).stdout)
        self.assertEqual(told["owned"], self.CARRIED)
        self.assertEqual(told["copied"], "")
        self.assertEqual(told["forged"], "")
        self.assertEqual(told["scalar"], "")
        self.assertEqual(told["nothing"], "")
        self.assertTrue(told["sameProjection"])
        self.assertFalse(told["copyProjection"])

    def test_two_rows_carrying_one_address_are_two_owners(self):
        # V14 §11. Both fragments carry the same own id, so both resolve the
        # same carried address through genuine absence. One request is made
        # and the second row is answered from the cache — so the request
        # journal alone cannot say who asked, and the ask journal can.
        page = self.snapshot("v14-same-path-rows", "both")
        asked = page["asks"]
        self.assertEqual(len(asked), 2, "both rows asked")
        self.assertEqual([one["path"] for one in asked],
                         [self.CARRIED, self.CARRIED])
        self.assertNotEqual(asked[0]["row"], asked[1]["row"],
                            "a sibling row hijacked the first row's identity")
        self.assertEqual([one["step"] for one in asked], ["first", "both"])
        # ONE PROJECTION OWNS BOTH, and each ask says so by the row's own
        # binding rather than by the path they share.
        self.assertEqual(len(page["authoritativeRefs"]), 1)
        authority = page["authoritativeRefs"][0]
        for one in asked:
            self.assertEqual(one["projection"], authority)
            self.assertEqual(one["owned"], authority)
        # Both rows are this projection's rows, by identity.
        rows = page["projectionRowRefs"][str(authority)]
        self.assertEqual(sorted([one["row"] for one in asked]), sorted(rows))
        # One request, two bodies rendered: the second is the cache.
        self.assertEqual([one for one in page["fetched"]
                          if one == self.CARRIED], [self.CARRIED])
        self.assertEqual(page["fragmentTexts"],
                         [page["fragmentTexts"][0]] * 2)
        self.assertIn(self.HELD_BODY, page["fragmentTexts"][0])

    def test_the_journal_names_the_owner_by_object_and_not_by_path(self):
        rows = [one for one in self.snapshot("v14-same-path-rows",
                                             "both")["ownership"]
                if one["kind"] == "text"]
        self.assertEqual(len(rows), 1, "one request was made")
        self.assertEqual(rows[0]["path"], self.CARRIED)
        self.assertNotEqual(rows[0]["owner"], -1,
                            "the journal could not name an owning row")
        self.assertNotEqual(rows[0]["ownerProjection"], -1)
        self.assertEqual(rows[0]["projection"], "chapter-projection-1")

    def test_one_address_across_two_projections_stays_with_its_own(self):
        # V14 §12. Projection A's row and projection B's row carry the same
        # text address. The ask records the projection that made the asking
        # row, so the request does not collapse onto the address.
        page = self.snapshot("v14-two-projections-one-path", "opened")
        asked = page["asks"]
        self.assertEqual(len(asked), 2)
        self.assertEqual([one["path"] for one in asked],
                         [self.CARRIED, self.CARRIED])
        self.assertNotEqual(asked[0]["projection"], asked[1]["projection"],
                            "one address collapsed two projections into one")
        self.assertNotEqual(asked[0]["row"], asked[1]["row"])
        self.assertEqual(asked[0]["id"], "chapter-projection-1")
        self.assertEqual(asked[1]["id"], "chapter-projection-2")
        for one in asked:
            self.assertEqual(one["owned"], one["projection"],
                             "a row was attributed to a projection that did "
                             "not make it")

    def test_a_genuinely_late_completion_belongs_to_the_row_that_asked(self):
        # V14 §13. Projection A's row starts the request; the request is
        # held; projection B becomes the page carrying the SAME address; the
        # request is released. A's completion may not apply to B because the
        # strings match.
        asked = self.snapshot("v14-late-same-path", "asked")
        self.assertEqual(len(asked["asks"]), 1)
        first = asked["asks"][0]
        self.assertEqual(first["step"], "asked")
        self.assertEqual(first["path"], self.CARRIED)
        held = [one for one in asked["requests"]
                if one["path"] == self.CARRIED]
        self.assertEqual([one["outcome"] for one in held], ["held"])
        # B settles while A is still held, and asks as ITSELF.
        reopened = self.snapshot("v14-late-same-path", "reopened")
        self.assertEqual(len(reopened["asks"]), 2)
        second = reopened["asks"][1]
        self.assertNotEqual(second["row"], first["row"])
        self.assertNotEqual(second["projection"], first["projection"])
        self.assertEqual(second["owned"], second["projection"])
        self.assertEqual(second["step"], "reopened")
        # A's row and projection are unchanged by B settling — ownership is
        # recorded, not recomputed.
        self.assertEqual(reopened["asks"][0], first)
        late = self.snapshot("v14-late-same-path", "late")
        self.assertEqual(reopened["asks"][0], late["asks"][0])
        # V15, THE V14 REVIEW'S DECISIVE FINDING, AND THE OLD ORACLE THIS
        # REPLACES. What stood here was:
        #
        #     self.assertEqual([one["outcome"] for one in late["requests"]
        #                       if one["path"] == self.CARRIED], ["released"])
        #     self.assertIn(self.HELD_BODY, late["fragmentTexts"][0])
        #
        # ONE request for the address across two owners in two projections,
        # and B's rendered prose taken from it. Both of those are only
        # satisfiable if B never asked — if B subscribed to A's unresolved
        # promise and was handed the answer A's request was made for. The
        # oracle required the leak, which is why it was green over it.
        #
        # The correct expectation is that each owner has its own transport.
        # Both are parked here, because this scenario defers the address
        # rather than one ask of it, so both are released together; the
        # decisive sequence — A held while B settles — is
        # `v15-late-same-path`, below.
        released = [one for one in late["requests"]
                    if one["path"] == self.CARRIED]
        self.assertEqual([one["outcome"] for one in released],
                         ["released", "released"])
        self.assertEqual([one["phase"] for one in released],
                         ["asked", "reopened"])
        # And the page the reader is on is B's, showing B's own row.
        self.assertEqual(late["hash"], GEN2)
        self.assertEqual(late["fragmentCount"], 1)
        self.assertIn(self.HELD_BODY, late["fragmentTexts"][0])
        self.assertEqual(late["openPassages"][0]["sources"][0]["facts"]["Place in the work"], "second-chapter")
        self.assertEqual(late["busy"], "false")
        # The body B is showing was applied for B's row, off B's projection.
        wrote = late["applied"][-1]
        self.assertEqual(wrote["row"], second["row"])
        self.assertEqual(wrote["owned"], second["projection"])


class V15TransportOwnershipTest(V14ProjectionAuthorityBase):
    """V15 §§5-19 — ownership through pending transport, completion and body.

    The V14 review found ownership recorded at the ADDRESS decision and
    discarded one line later. `fragmentText(row)` resolved the address through
    the row and then entered a module-scope `Map` keyed on the path alone,
    holding the PROMISE. A second row carrying the same address did not ask:
    it found an unresolved promise there and joined it, so two owners became
    one and the answer the first row's request was made for was rendered under
    the second. The paths matched, and that was taken for ownership.

    A path string is not an owner and a promise keyed by one is not ownership.
    What is shared by path now is only ever an ANSWER — the promise is entered
    into `fragmentTexts` from inside its own settle handler, so nothing
    unresolved is ever reachable through it — and work in flight is held
    against the owner the model hands out for the row, `M.rowTransport(row)`:
    one frozen object per projected row, carrying the row, the projection that
    made it and the address it asks.

    The proofs here are ordered as the failure chain was: two rows in one turn
    are two transports; one owner's failure is not another's; a settled value
    may be shared and is still applied as the row that asked; and — the
    decisive one — A is held, B settles on the same address while A is still
    in the air, B renders the body B asked for, and A's late release changes
    nothing about B.
    """

    A_BODY = "PLANTED BODY A"
    B_BODY = "PLANTED BODY B"
    NOT_PUBLISHED = NOT_LOADED_SAID
    LATE = "v15-late-same-path"

    def text_requests(self, snap):
        return [one for one in snap["requests"] if one["path"] == self.CARRIED]

    def ownership(self, name, label):
        """The packaged ownership rows of one scenario's text requests."""
        return [one for one in self.snapshot(name, label)["ownership"]
                if one["kind"] == "text"]

    # ------------------------------------------------------- §§7, 15, 16

    def test_two_rows_in_one_turn_are_two_transports(self):
        # THE PENDING CASE. Both rows ask before either answer arrives, so
        # neither can be served from a value that has settled. Under V14
        # exactly one request left the page and both rows rendered its body.
        page = self.snapshot("v15-same-path-together", "both")
        asked = self.text_requests(page)
        self.assertEqual([one["outcome"] for one in asked],
                         ["completed", "completed"],
                         "one owner joined the other's request")
        # Two transports, two owner objects, two rows — one projection, one
        # address. The address is not what tells them apart.
        owners = page["transports"]
        self.assertEqual(len(owners), 2)
        self.assertNotEqual(owners[0]["owner"], owners[1]["owner"])
        self.assertNotEqual(owners[0]["row"], owners[1]["row"])
        self.assertEqual([one["path"] for one in owners],
                         [self.CARRIED, self.CARRIED])
        authority = page["authoritativeRefs"]
        self.assertEqual(len(authority), 1)
        for one in owners:
            self.assertEqual(one["held"], authority[0])
            self.assertEqual(one["owned"], authority[0])
            self.assertEqual(one["projection"], authority[0])
        # And each row rendered the answer ITS OWN request returned.
        self.assertEqual(len(page["fragmentTexts"]), 2)
        self.assertIn(self.A_BODY, page["fragmentTexts"][0])
        self.assertIn(self.B_BODY, page["fragmentTexts"][1])
        self.assertNotIn(self.B_BODY, page["fragmentTexts"][0])
        self.assertNotIn(self.A_BODY, page["fragmentTexts"][1])

    def test_one_owners_failure_is_not_another_owners(self):
        # §21. The first ask of the shared address is answered 404 and the
        # second a document, in the same turn. A rejection held by path is a
        # rejection every waiting row receives, and the row that receives it
        # reports a failure against a request nobody made on its behalf.
        page = self.snapshot("v15-same-path-one-fails", "both")
        self.assertEqual(len(self.text_requests(page)), 2)
        self.assertEqual(page["fragmentTexts"][0], self.NOT_PUBLISHED)
        self.assertIn(self.B_BODY, page["fragmentTexts"][1])
        # A failure is said, with a way to ask again, and is no body: the one
        # body applied is the second row's own.
        wrote = page["applied"]
        self.assertEqual(len(wrote), 1)
        self.assertEqual(wrote[0]["row"], page["transports"][1]["row"])
        self.assertFalse(wrote[0]["failed"])
        rows = page["projectionRowRefs"][str(page["authoritativeRefs"][0])]
        for one in wrote:
            self.assertIn(one["row"], rows)
            self.assertEqual(one["owned"], page["authoritativeRefs"][0])
        # V16 EXTENDS THIS. What V15 could not ask is whether the failure —
        # or a rejected promise, or anything intermediate — reached the
        # SHARED CACHE, because nothing could look at it. The same sequence
        # with the path watched is
        # `V16PublicationAtomicityTest.test_no_failure_and_no_intermediate_value_is_published`.

    # ------------------------------------------------------------ §19

    def test_a_settled_value_is_shared_and_applied_as_the_row_that_asked(self):
        # THE SAFE-SHARING RULE, PROVED SEPARATELY. Row one asks and settles;
        # row two asks afterwards, is answered from the value that settled and
        # makes no request — and applies it AS ITSELF, off its own row, with
        # its own ownership recorded at the application.
        first = self.snapshot("v15-settled-then-shared", "first")
        self.assertEqual(len(self.text_requests(first)), 1)
        self.assertIn(self.A_BODY, first["fragmentTexts"][0])
        self.assertEqual(len(first["fragmentTexts"]), 1, "the second passage is still closed")
        page = self.snapshot("v15-settled-then-shared", "second")
        # NO SECOND REQUEST: the sharing is real, and it is by value.
        self.assertEqual(len(self.text_requests(page)), 1)
        # Both rows show the settled answer — the one document that path
        # answered — and the second row never sees the body its own turn of
        # the scenario would have served, because it never asked.
        self.assertIn(self.A_BODY, page["fragmentTexts"][0])
        self.assertIn(self.A_BODY, page["fragmentTexts"][1])
        self.assertNotIn(self.B_BODY, page["fragmentTexts"][1])
        # Two transports all the same: sharing a VALUE is not sharing an
        # owner, and the second row's ownership is recorded at its own ask.
        owners = page["transports"]
        self.assertEqual(len(owners), 2)
        self.assertNotEqual(owners[0]["owner"], owners[1]["owner"])
        # Two applications, each owned by the row that made it, and the value
        # applied is frozen — what one row's request settled may carry
        # nothing of that row into the next.
        wrote = page["applied"]
        self.assertEqual(len(wrote), 2)
        self.assertNotEqual(wrote[0]["row"], wrote[1]["row"])
        self.assertEqual(wrote[0]["row"], owners[0]["row"])
        self.assertEqual(wrote[1]["row"], owners[1]["row"])
        for one in wrote:
            self.assertEqual(one["owned"], page["authoritativeRefs"][0])
            self.assertTrue(one["frozen"], "a shared value is not immutable")
        # NOTHING UNRESOLVED IS EVER SHARED BY PATH. While the first row's
        # request was still in the air the second row could not have found it:
        # the held case proves that directly, below.

    # ---------------------------------------------------- §§9, 10, 17, 18

    def test_every_guarded_field_of_b_is_pinned(self):
        self.assertEqual(set(GenuinelyLateStaleWorkTest.GUARDED) - set(settled_on_one_passage("")), {"classes"})

    def test_b_settles_independently_while_a_is_still_held(self):
        # ★ THE DECISIVE V15 SEQUENCE ★  §§9-10.
        #
        # A asks under chapter 1 and its transport is HELD. The reader moves
        # to chapter 2, whose row carries the same address. B asks — and
        # settles, with A's request still in the air — and renders the body
        # B's own request returned. Under V14 there is no second request at
        # all: B joins A's promise, stands at `Loading…`, and is filled with
        # A's body when A is released.
        held = self.snapshot(self.LATE, "a-held")
        first = self.text_requests(held)
        self.assertEqual([one["outcome"] for one in first], ["held"])
        self.assertEqual(first[0]["phase"], "a-held")
        self.assertEqual(held["fragmentTexts"], ["Loading…"],
                         "A's page may show nothing while A is held")
        self.assertEqual(held["applied"], [], "nothing was written yet")

        page = self.snapshot(self.LATE, "b-settled")
        both = self.text_requests(page)
        # TWO transports on ONE address, and A's is STILL HELD.
        self.assertEqual([one["outcome"] for one in both],
                         ["held", "completed"],
                         "B did not settle while A was held")
        self.assertEqual([one["phase"] for one in both], ["a-held", "b-settled"])
        # B rendered the answer B asked for, and never A's.
        self.assertEqual(len(page["fragmentTexts"]), 1)
        self.assertIn(self.B_BODY, page["fragmentTexts"][0])
        self.assertNotIn(self.A_BODY, page["fragmentTexts"][0])
        # ONE application so far, and it is B's: B's row, B's projection.
        self.assertEqual(len(page["applied"]), 1)
        wrote = page["applied"][0]
        self.assertIn(self.B_BODY, wrote["body"])
        owners = page["transports"]
        self.assertEqual(len(owners), 2)
        self.assertNotEqual(owners[0]["owner"], owners[1]["owner"])
        self.assertNotEqual(owners[0]["row"], owners[1]["row"])
        self.assertNotEqual(owners[0]["held"], owners[1]["held"])
        self.assertEqual(wrote["row"], owners[1]["row"])
        self.assertEqual(wrote["owned"], owners[1]["held"])
        self.assertEqual(wrote["id"], "chapter-projection-2")
        # THE PATH-MATCH ANSWER IS THE WRONG ONE, and the journal says so in
        # the same row: searching the rows for a matching address names
        # chapter one's projection for a request chapter two's row made.
        tail = self.ownership(self.LATE, "b-settled")[-1]
        self.assertEqual(tail["path"], self.CARRIED)
        self.assertEqual(tail["projection"], "chapter-projection-2")
        self.assertEqual(tail["byPath"], "chapter-projection-1")
        self.assertEqual(tail["route"], GEN2)
        # And B's terminal state is exactly this, before anything is released.
        self.assert_b_terminal(page)

    def test_a_late_release_cannot_change_anything_of_b(self):
        # §§17-18. A completes after B has settled and after the route it was
        # made under has been replaced. It may change nothing a reader can
        # see, nothing the page recorded, and nothing about ownership.
        before = self.snapshot(self.LATE, "b-settled")
        after = self.snapshot(self.LATE, "a-late")
        for key in GenuinelyLateStaleWorkTest.GUARDED:
            with self.subTest(field=key):
                self.assertEqual(after[key], before[key], key + " moved late")
        self.assert_b_terminal(after)
        # The late release really happened, and it is the ONLY thing that
        # moved in the whole journal.
        self.assertEqual(before["released"], 0)
        self.assertEqual(after["released"], 1)
        self.assertEqual(after["fetched"], before["fetched"])
        moved = [(one["seq"], one["path"], one["outcome"])
                 for one, then in zip(after["requests"], before["requests"])
                 if one != then]
        self.assertEqual(moved, [(7, self.CARRIED, "released")])
        # NO SECOND APPLICATION. A's completion wrote nothing, so it is not
        # in the application roster at all — the containment check refuses it
        # before ownership is even recorded.
        self.assertEqual(after["applied"], before["applied"])
        self.assertEqual(len(after["applied"]), 1)
        # A's own ask and transport are unchanged: ownership is recorded, not
        # recomputed when the answer arrives.
        self.assertEqual(after["asks"], before["asks"])
        self.assertEqual(after["transports"], before["transports"])

    def test_the_distinguishable_bodies_are_not_doing_the_work(self):
        # NON-VACUITY THE OTHER WAY. The same sequence with ONE document at
        # the address moves the route, the row and the projection exactly as
        # before, so the discrimination above is the ownership and not the
        # two planted bodies.
        page = self.snapshot("v15-late-same-path-control", "b-settled")
        self.assertEqual([one["outcome"] for one in self.text_requests(page)],
                         ["held", "completed"])
        self.assertIn(self.B_BODY, page["fragmentTexts"][0])
        late = self.snapshot("v15-late-same-path-control", "a-late")
        self.assertEqual(late["fragmentTexts"], page["fragmentTexts"])
        self.assertEqual(late["applied"], page["applied"])
        self.assertEqual(late["released"], 1)

    def assert_b_terminal(self, snap):
        expected = settled_on_one_passage("PLANTED BODY B — the answer the row in projection B asked for.",
                                          first="Genesis 1. 2 passages of commentary.")
        for key, value in expected.items():
            with self.subTest(field=key):
                self.assertEqual(snap[key], value)

    # ------------------------------------------------------------ §§12-13

    def test_the_transport_owner_carries_the_row_and_its_projection(self):
        # §15. The request is created against an object identity, and that
        # object holds the row that initiated it and the projection that made
        # the row. Nothing downstream searches rows for a matching path.
        page, authority = self.one_authority("v15-same-path-together", "both")
        rows = page["projectionRowRefs"][str(authority)]
        for one in page["transports"]:
            self.assertIn(one["row"], rows)
            self.assertEqual(one["held"], authority)
            self.assertEqual(one["owned"], authority)
            self.assertNotEqual(one["owner"], one["row"],
                                "the owner is an object of its own")
        # One owner per row, for the life of the row: the two rows here ask
        # once each, and the two owner objects are distinct.
        self.assertEqual(len({one["owner"] for one in page["transports"]}), 2)

    # V16, THE V15 REVIEW. The direct model probe that stood here is now
    # `V16CompletionEnvelopeTest`, and it is there rather than here because
    # what it asks changed. V15's copy asserted
    # `M.bodyAsked(row, {text: 'x'})` to be TRUE and called that ownership:
    # the row was real, the content was a literal nobody had asked for, and
    # the boundary said yes. The review named that assertion by name. The
    # transport half of the probe is unchanged and travels with it, beside
    # the completion-envelope cases V15 had no shape for.

    # ------------------------------------------------------------ §14

    def test_an_unreadable_chapter_is_asked_for_again_and_says_the_same(self):
        # A file that could not be read is not kept, so that a reader who comes
        # back, or tries again, may find it mended. Each visit reads one record
        # of its own, and the readable chapter between them is untouched.
        away = self.snapshot("v15-unreadable-rerendered", "away")
        back = self.snapshot("v15-unreadable-rerendered", "back")
        path = "structure/catena/01-gen/001.json"
        self.assertEqual([one["phase"] for one in back["requests"] if one["path"] == path], ["start", "back"])
        self.assertEqual(back["authoritativeRefs"][:2], away["authoritativeRefs"])
        self.assertEqual(len(back["authoritativeRefs"]), 3)
        start = self.snapshot("v15-unreadable-rerendered", "start")
        self.assertEqual(back["fragmentCount"], 0)
        for key in ("fragmentIds", "fragmentTexts", "tallyText", "failed", "empty", "notes", "errorSections",
                    "dataStates", "refusalCount", "leads", "blocked", "statusText"):
            with self.subTest(field=key):
                self.assertEqual(back[key], start[key])


class V16PublicationBase(V14ProjectionAuthorityBase):
    """Shared vocabulary for the V16 lane.

    The V15 review's exact next action, in the order it stated it: normalize
    the payload ONCE into an owner-independent immutable scalar record;
    publish it only after it is finished, never the initiating owner's
    pending promise; prove that with an inside-settlement and reentrant
    oracle and with mutation-before-a-later-owner; carry a per-caller
    completion envelope holding the exact transport owner to the body sink
    and require that owner at application; record the application after the
    write; add the missing provenance identity assertion; and correct the
    observation prose.
    """

    #: The finalized record's key set, deterministic and in order. Pinned
    #: here as a literal AND asked of the model itself in
    #: `V16CompletionEnvelopeTest`, so this list is the reviewed schema and
    #: not a transcription of whatever the model happens to emit.
    SCHEMA = ["present", "unreadable", "text", "basis", "date_basis",
              "acknowledgement", "acknowledgement_broken"]
    NOT_PUBLISHED = NOT_LOADED_SAID
    A_BODY = "PLANTED BODY A"
    B_BODY = "PLANTED BODY B"


class V16CompletionEnvelopeTest(V16PublicationBase):
    """V16 §D — the answer stops travelling alone.

    The V15 review's boundary finding, stated exactly: `M.bodyAsked(row,
    content)` authorized ANY content whenever `row` occurred in `rowOwners`.
    It received no transport owner, no completion token, no promise and no
    generation, and it did not compare the content with the request made for
    that row. An actual B row therefore accepted arbitrary A content at the
    sink. The association held in production only because one closure
    happened to carry both halves — and the review's own words for the
    committed oracle were that "the direct test intentionally accepts
    `{text: "x"}` without any owned completion".

    A settled transport is now sealed into one frozen envelope carrying the
    exact `rowTransport` owner beside the value, minted only against an owner
    this file is holding for that owner's own row and only around content
    this file itself finalized. The envelope — not the value — reaches the
    body, and `bodyAsked` makes three exact-object comparisons: that the
    envelope is one this file sealed, that its owner is the transport held
    for this very row, and that the owner's projection is the projection that
    made the row. None of them is a path, a row id, a projection id string,
    the current rows or the current route.
    """

    #: The model probe, run once. Every entry point is reached through
    #: `call`, so an export the parent does not have answers
    #: 'NO SUCH EXPORT' instead of taking the whole probe down — a missing
    #: export and a wrong answer are two different readings and the
    #: discrimination record has to be able to tell them apart.
    PROBE = r"""
    'use strict';
    const M = require(process.argv[1]);
    const raw = JSON.parse(process.argv[2]);
    const has = (name) => typeof M[name] === 'function';
    const call = (name, ...args) =>
      (has(name) ? M[name].apply(M, args) : 'NO SUCH EXPORT');
    const made = M.chapterProjection(raw);
    const rowA = made.rows[0];
    const rowB = made.rows[1];
    const ownerA = M.rowTransport(rowA);
    const ownerB = M.rowTransport(rowB);
    const forgedOwner = Object.assign({}, ownerA);
    const contentA = call('textPayload', { text: 'THE WORDS',
                                           basis: 'AN EXTENT' });
    const doneA = call('textCompleted', ownerA, contentA);
    const doneB = call('textCompleted', ownerB, contentA);
    const failedA = call('textFailed', ownerA, new Error('the network failed'));
    const literal = { owner: ownerA, failed: false, content: contentA,
                      error: null };
    const keys = contentA && typeof contentA === 'object'
      ? Object.keys(contentA) : [];
    const mutated = (() => {
      if (!contentA || typeof contentA !== 'object') return null;
      const before = contentA.text;
      const tried = (change) => {
        try { change(); return false; } catch (error) { return true; }
      };
      return {
        assignThrew: tried(() => { contentA.text = 'FORGED'; }),
        addThrew: tried(() => { contentA.extra = 'FORGED'; }),
        deleteThrew: tried(() => { delete contentA.basis; }),
        protoThrew: tried(
          () => Object.setPrototypeOf(contentA, { text: 'FORGED ABOVE' })),
        held: contentA.text === before,
        keptBasis: contentA.basis === 'AN EXTENT',
        noExtra: contentA.extra === undefined,
        stillNullPrototype: Object.getPrototypeOf(contentA) === null
      };
    })();
    console.log(JSON.stringify({
      twoRows: made.rows.length,
      ownersDiffer: ownerA !== ownerB,
      onePathTwoOwners: ownerA.path === ownerB.path,
      contentFrozen: Object.isFrozen(contentA),
      contentPrototype: Object.getPrototypeOf(contentA) === null ? 'null'
        : Object.getPrototypeOf(contentA) === Object.prototype
          ? 'Object' : 'other',
      contentKeys: keys,
      schema: Array.isArray(M.TEXT_SCHEMA)
        ? M.TEXT_SCHEMA.slice() : 'NO SUCH EXPORT',
      schemaFrozen: Array.isArray(M.TEXT_SCHEMA)
        ? Object.isFrozen(M.TEXT_SCHEMA) : 'NO SUCH EXPORT',
      contentScalars: keys.every((n) => typeof contentA[n] === 'string'
        || typeof contentA[n] === 'boolean'),
      mutation: mutated,
      sealedOwn: doneA !== null && doneA !== 'NO SUCH EXPORT',
      sealedCarriesOwner: doneA ? doneA.owner === ownerA : null,
      sealedCarriesContent: doneA ? doneA.content === contentA : null,
      sealedFrozen: doneA ? Object.isFrozen(doneA) : null,
      forgedOwnerSealsNothing: call('textCompleted', forgedOwner, contentA),
      unmintedContentSealsNothing:
        call('textCompleted', ownerA, { present: true, text: 'x' }),
      failureSealed: failedA !== null && failedA !== 'NO SUCH EXPORT',
      failureCarriesNoContent: failedA ? failedA.content === null : null,
      forgedOwnerFailsNothing: call('textFailed', forgedOwner,
                                    new Error('x')),
      noTextIsMinted: has('textCompleted') && M.NO_TEXT !== undefined
        ? M.textCompleted(ownerA, M.NO_TEXT) !== null : 'NO SUCH EXPORT',
      wroteOwn: call('bodyAsked', rowA, doneA),
      wroteLiteral: call('bodyAsked', rowA, { text: 'x' }),
      wroteShapedLiteral: call('bodyAsked', rowA, literal),
      wroteBareContent: call('bodyAsked', rowA, contentA),
      wroteForeign: call('bodyAsked', rowB, doneA),
      wroteRebound: call('bodyAsked', rowB, doneB),
      reboundSameValue: doneB ? doneB.content === contentA : null,
      reboundOwnOwner: doneB
        ? doneB.owner === ownerB && doneB.owner !== ownerA : null,
      wroteFailure: call('bodyAsked', rowA, failedA),
      appliedConfirmed: call('bodyApplied', rowA, doneA, true),
      appliedUnconfirmed: call('bodyApplied', rowA, doneA, false),
      appliedTruthy: call('bodyApplied', rowA, doneA, 'true'),
      appliedForeign: call('bodyApplied', rowB, doneA, true)
    }));
    """

    @classmethod
    def told(cls):
        if not hasattr(cls, "_told"):
            cls._told = json.loads(subprocess.run(
                [NODE, "-e", cls.PROBE, str(CATENA / "catena-model.js"),
                 json.dumps(V14_SAME_PATH_SPINE)],
                capture_output=True, text=True, check=True).stdout)
        return cls._told

    def test_two_same_path_rows_are_two_owners_and_the_content_is_neither(self):
        told = self.told()
        self.assertEqual(told["twoRows"], 2)
        self.assertTrue(told["ownersDiffer"])
        self.assertTrue(told["onePathTwoOwners"],
                        "the fixture stopped being a same-path fixture")

    def test_the_finalized_content_is_the_models_own_deterministic_schema(self):
        # The key list this lane reviews, pinned as a literal AND taken from
        # the model, so the two are asserted against each other rather than
        # one being a transcription of the other.
        told = self.told()
        self.assertEqual(told["schema"], self.SCHEMA)
        self.assertIs(told["schemaFrozen"], True)
        self.assertEqual(told["contentKeys"], self.SCHEMA)
        self.assertIs(told["contentFrozen"], True)
        self.assertEqual(told["contentPrototype"], "null")
        self.assertIs(told["contentScalars"], True)

    def test_the_finalized_content_cannot_be_changed(self):
        # Every way there is to change a record, and what the value says
        # afterwards. The assignment, the addition, the deletion and the
        # reparenting all throw, and each value is what it was — including
        # the prototype, which is the member the V15 defect travelled
        # through.
        said = self.told()["mutation"]
        for what in ("assignThrew", "addThrew", "deleteThrew", "protoThrew"):
            with self.subTest(attempt=what):
                self.assertIs(said[what], True, what + " did not throw")
        for what in ("held", "keptBasis", "noExtra", "stillNullPrototype"):
            with self.subTest(value=what):
                self.assertIs(said[what], True, what + " moved")

    def test_a_row_no_projection_made_owns_no_transport_and_writes_nothing(self):
        # THE V15 FAIL-CLOSED RULE, one and two steps later. A row this file
        # did not project creates no transport at all, and a body may not be
        # applied for it. Kept from V15 unchanged in what it asks about the
        # TRANSPORT; the content half of it is asked below, where V16 moved
        # it.
        told = json.loads(subprocess.run(
            [NODE, "-e", """
            const M = require(process.argv[1]);
            const raw = JSON.parse(process.argv[2]);
            const made = M.chapterProjection(raw);
            const row = made.rows[0];
            const copy = Object.assign({}, row);
            const forged = { text_path: 'structure/catena/text/forged.json' };
            const owner = M.rowTransport(row);
            console.log(JSON.stringify({
              owned: owner !== null,
              same: M.rowTransport(row) === owner,
              carries: owner && owner.row === row
                       && owner.projection === made
                       && owner.path === row.text_path,
              frozen: owner !== null && Object.isFrozen(owner),
              copy: M.rowTransport(copy),
              forged: M.rowTransport(forged),
              scalar: M.rowTransport('x'),
              nothing: M.rowTransport(null),
              wroteCopy: M.bodyAsked(copy, { text: 'x' }),
              wroteForged: M.bodyAsked(forged, { text: 'x' }),
              wroteScalar: M.bodyAsked(7, { text: 'x' })
            }));
            """, str(CATENA / "catena-model.js"),
             json.dumps(V14_SAME_PATH_SPINE)],
            capture_output=True, text=True, check=True).stdout)
        self.assertTrue(told["owned"])
        self.assertTrue(told["same"], "one owner per row, held against it")
        self.assertTrue(told["carries"])
        self.assertTrue(told["frozen"])
        self.assertIsNone(told["copy"])
        self.assertIsNone(told["forged"])
        self.assertIsNone(told["scalar"])
        self.assertIsNone(told["nothing"])
        self.assertFalse(told["wroteCopy"])
        self.assertFalse(told["wroteForged"])
        self.assertFalse(told["wroteScalar"])

    def test_an_actual_row_no_longer_authorizes_arbitrary_content(self):
        # ★ THE CORRECTION THE V15 REVIEW NAMED BY NAME ★
        #
        # V15's committed probe asserted `M.bodyAsked(row, {text: 'x'})` to
        # be TRUE and called that ownership. It was not ownership: the row
        # was real, the content was a literal nobody had asked for, and the
        # boundary said yes. It says no now, and so does every other shape
        # that is not this row's own sealed completion — a bare finalized
        # value, an object literal wearing the envelope's four fields, and a
        # completion sealed for the other row.
        told = self.told()
        self.assertIs(told["wroteOwn"], True,
                      "this row's own sealed completion must be accepted")
        self.assertIs(told["wroteLiteral"], False,
                      "an actual row still authorizes an arbitrary literal")
        self.assertIs(told["wroteShapedLiteral"], False,
                      "a forged envelope of the right shape was accepted")
        self.assertIs(told["wroteBareContent"], False,
                      "content with no owner was accepted")
        self.assertIs(told["wroteForeign"], False,
                      "row B accepted a completion sealed for row A")

    def test_the_envelope_can_be_minted_from_neither_half_alone(self):
        # FAIL-CLOSED ON BOTH INPUTS, one step later than `rowTransport`. A
        # copy of an owner is not that owner; a record this file did not
        # finalize is not content. Neither can be supplied from outside, so
        # a forged envelope cannot be assembled at all.
        told = self.told()
        self.assertTrue(told["sealedOwn"])
        self.assertIs(told["sealedCarriesOwner"], True)
        self.assertIs(told["sealedCarriesContent"], True)
        self.assertIs(told["sealedFrozen"], True)
        self.assertIsNone(told["forgedOwnerSealsNothing"],
                          "a forged owner sealed a completion")
        self.assertIsNone(told["unmintedContentSealsNothing"],
                          "content this file never made was sealed")
        self.assertIsNone(told["forgedOwnerFailsNothing"])
        self.assertIs(told["noTextIsMinted"], True,
                      "NO_TEXT is not one of this file's own values")

    def test_a_reported_failure_is_a_body_and_is_owned_as_one(self):
        told = self.told()
        self.assertTrue(told["failureSealed"])
        self.assertIs(told["failureCarriesNoContent"], True)
        self.assertIs(told["wroteFailure"], True)

    def test_a_finished_value_rebinds_to_the_owner_that_reuses_it(self):
        # THE SAME-PATH FULFILLED-CACHE REBINDING, at the model boundary. The
        # value A's request produced is owner-independent, so B may have it —
        # through B'S OWN envelope. A's owner never crosses: the envelope B
        # holds carries B's owner, the value inside it is the very object A
        # was given, and the boundary accepts B's envelope for B's row and
        # A's for A's.
        told = self.told()
        self.assertIs(told["wroteRebound"], True)
        self.assertIs(told["reboundSameValue"], True,
                      "the cached value was copied instead of shared")
        self.assertIs(told["reboundOwnOwner"], True,
                      "the second owner inherited the first owner's envelope")

    def test_the_journal_entry_follows_a_confirmed_write_and_nothing_else(self):
        # §E AT THE MODEL BOUNDARY. `wrote` is the page's own answer to
        # whether the write landed, and only `true` is an answer: `false` and
        # a truthy string are both refused, so an unconfirmed application
        # cannot become a journal entry by being merely plausible.
        told = self.told()
        self.assertIs(told["appliedConfirmed"], True)
        self.assertIs(told["appliedUnconfirmed"], False)
        self.assertIs(told["appliedTruthy"], False,
                      "a truthy value passed for a confirmed write")
        self.assertIs(told["appliedForeign"], False)


class V16ConsumerIdentityRosterTest(V16PublicationBase):
    """An actual `===` for every reader of a chapter, provenance included.

    Every reader of the chapter's file is asserted by the identity of the
    object it read, against the reference recorded where the projection was
    MADE. The provenance line is drawn only where a reader asks for a
    translation that is not held, so this page asks for one and opens a body.
    """

    def test_the_provenance_line_reads_the_authoritative_projection(self):
        # ★ THE MISSING ASSERTION ★  Named on its own, because the review
        # named it on its own: the object `absenceRows` consumed IS the
        # object the normalization made, compared as an object.
        page, authority = self.one_authority("v16-whole-roster", "opened")
        self.assertEqual(page["consumerRefs"]["provenance"], [authority])
        self.assertEqual(page["consumerRefs"]["provenance"],
                         page["consumerRefs"]["normalize"])
        # NON-VACUITY: the boundary really was reached on this page — the
        # absence disclosure it draws is standing on it.
        self.assertTrue(page["absenceReasons"],
                        "no absence was drawn, so provenance proves nothing")
        seen = [one["consumer"] for one in page["witness"]]
        self.assertIn("provenance", seen)

    def test_the_roster_and_the_identity_matrix_cover_the_same_names(self):
        page, _ = self.one_authority("v16-whole-roster", "opened")
        self.assertEqual(set(page["consumerRefs"]) - {"normalize"}, set(self.CONSUMERS),
                         "a reader of the chapter stands outside the roster")
        self.assertLess(set(self.RENDERED_CONSUMERS), set(self.CONSUMERS))

    def test_every_consumer_reads_the_object_the_normalization_made(self):
        page, authority = self.one_authority("v16-whole-roster", "opened")
        for consumer in self.CONSUMERS:
            with self.subTest(consumer=consumer):
                self.assertEqual(page["consumerRefs"].get(consumer), [authority])


class V7AbsenceMemberTest(ReplayTest):
    """V7 §7 — an absence row about a work the record can name.

    Two defects, one seam. `absenceRows` deduplicated on `work_id` and read
    the author and the work AFTERWARDS, so a source stating neither took the
    row for that work — a blank entry under a summary counting it as a work
    standing here — and the valid sibling carrying the same work id and both
    its names was skipped behind it as a duplicate. And a member naming a
    language and nothing else was an absence record, so `{}` beside it made a
    row it could not support.
    """

    def test_a_source_that_cannot_name_the_work_takes_no_slot(self):
        # The hollow source stands FIRST in the fixture, which is what made it
        # the winner. The row is now the valid sibling's, named in full.
        page = self.page("v7-absence-slot")
        self.assertEqual(page["absenceAuthors"], ["Author 1"])
        self.assertEqual(page["absenceWorks"], ["Work 1"])
        self.assertEqual(page["absenceReasons"],
                         ["No English translation has been published."])
        self.assertEqual(
            page["absenceSummary"],
            "One work standing here has no English this project may publish")

    def test_no_blank_absence_row_stands(self):
        for name in ("v7-absence-slot", "v7-absence-members"):
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertNotIn("", page["absenceAuthors"])
                self.assertNotIn("", page["absenceWorks"])
                self.assertEqual(len(page["absenceAuthors"]),
                                 len(page["absenceWorks"]))

    def test_hollow_members_make_no_row_and_mask_no_sibling(self):
        # `typed.work1` lists `{}`, `null`, `4` and a string before its one
        # real record; `typed.work2` lists only hollow members. The first
        # speaks with its valid member; the second says nothing at all,
        # because a work no member says anything readable about is a work this
        # page has nothing to report.
        page = self.page("v7-absence-members")
        self.assertEqual(page["absenceAuthors"], ["Author 1"])
        self.assertEqual(page["absenceReasons"],
                         ["The only rendering is in copyright."])
        self.assertEqual(
            page["absenceSummary"],
            "One work standing here has no English this project may publish")

    def test_the_absence_pages_terminate(self):
        for name in ("v7-absence-slot", "v7-absence-members"):
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertEqual(page["busy"], "false")
                self.assertEqual(page["hash"], GEN10_ENGLISH)
                self.assertEqual(page["hashWrites"], [])
                self.assertEqual(page["replaced"], [])
                self.assertEqual(page["errorSections"], [])
                self.assertIsNone(page["failureText"])
                self.assertIn("absence", page["dataStates"])
                self.assertTrue(page["sections"]["absence"]["open"])
                self.assertEqual(len(page["statusWrites"]), 1)


class V7RefusalLocusTest(ReplayTest):
    """Only a whole typed record says that a chapter's bounds are not settled.

    It is the strongest sentence this page says about a text it did not write.
    `V7_REFUSAL_FIXTURE` is Genesis 2 with six records that each fail one
    clause of the contract; `V7_REFUSAL_VALID` adds one well-formed record
    LAST, so a valid one is found whatever stands in front of it.
    """

    def test_no_malformed_or_misfiled_record_establishes_the_boundary(self):
        page = self.page("v7-refusal-locus")
        self.assertEqual(page["refusalCount"], 0)
        self.assertNotIn("refusal", page["dataStates"])
        shown = json.dumps(self.rendered_state(page), ensure_ascii=False)
        for note in ("a note about the chapter before this one", "a note carrying no kind",
                     "a note carrying a kind this projection never wrote", "a note whose chapter is text"):
            with self.subTest(note=note):
                self.assertNotIn(note, shown)

    def test_the_one_well_formed_record_still_refuses_from_last_place(self):
        page = self.page("v7-refusal-valid")
        self.assertEqual(page["refusalCount"], 1)
        self.assertIn("in this edition is not settled.", page["refusal"])
        self.assertNotIn("displaced", page["refusal"].lower(), "the page says it in its own words")
        self.assertIn("refusal", page["dataStates"])

    def test_the_chapter_is_untouched_by_either_answer(self):
        # Refusing six records must cost the chapter nothing it really holds,
        # and establishing one must not either.
        refused, valid = (self.page("v7-refusal-locus"),
                          self.page("v7-refusal-valid"))
        for page in (refused, valid):
            self.assertEqual(page["fragmentCount"], 1)
            self.assertEqual(page["fragmentIds"], ["refusal-sibling"])
            self.assertTrue(page["tallyText"].endswith(" · 1 passage"))
            self.assertEqual(page["busy"], "false")
            self.assertEqual(page["errorSections"], [])
            self.assertEqual(page["hashWrites"], [])
            self.assertEqual(page["replaced"], [])
            self.assertIsNone(page["failureText"])
            self.assertEqual(
                page["statusWrites"],
                ["Genesis 2. 1 passage of commentary."])
        # The refusal is the ONLY difference the two pages carry.
        self.assertEqual(set(valid["dataStates"]) - set(refused["dataStates"]),
                         {"refusal"})


class V7ContradictoryFindingRightsTest(ReplayTest):
    """V7 §9 — a contradiction leaks no selected rights prose.

    V6 blanked the FINDING when recognized findings conflicted and then chose
    one record's `reason` and `partial` by ranking them on length, and
    rendered that reason. So the page declined to say which rights claim the
    record made and then printed one of them anyway, picked by an arbitrary
    rule, underneath a summary saying it could not read the finding.

    `finding-order` and `finding-order-reversed` carry the same contradictory
    pair in opposite orders, so the claim is made twice over.
    """

    # work4 carries BOTH of these sentences, one on each side of its
    # contradiction, and V6 printed the second of them for work4 because
    # ranking on length preferred the record that also carried a `partial`.
    # The other four works say them legitimately: work1 and work5 the first,
    # work2 the second. So the leak is caught by COUNT — three reasons, in
    # these exact multiplicities, and a fourth would be work4 speaking.
    LEAKS = {"No English translation has been published.": 2,  # work1, work5
             "Only part of it is out of copyright.": 1}        # work2

    def both(self):
        return self.page("finding-order"), self.page("finding-order-reversed")

    def test_the_contradictory_work_contributes_no_reason(self):
        for page in self.both():
            for said, times in self.LEAKS.items():
                with self.subTest(said=said):
                    self.assertEqual(page["absenceReasons"].count(said), times,
                                     "a declined contradiction spoke")
            self.assertEqual(len(page["absenceReasons"]), 3)
            self.assertEqual(len(page["absenceAuthors"]), 5,
                             "declining a finding is not deleting the row")

    def test_no_partial_offer_comes_from_the_contradiction(self):
        for page in self.both():
            self.assertEqual(page["absencePartials"],
                             ["Partly public domain — the 1893 selection"])

    def test_neither_side_is_chosen_and_neither_is_the_harsher(self):
        # `none-published` is the harsher of work4's two claims and
        # `partial-public-domain` the gentler. Neither may be counted, so the
        # closed clause counts two works and not three, and the untaken clause
        # one and not two.
        for page in self.both():
            clauses = page["absenceSummary"].split("; ")
            self.assertEqual(
                clauses[0],
                "2 works standing here have no English this project may publish")
            self.assertEqual(
                clauses[1], "1 has only a partly public domain English, not yet taken")
            self.assertEqual(clauses[3], "1 has a finding this page cannot read")

    def test_the_two_orders_are_one_page(self):
        listed, flipped = self.both()
        self.assertEqual(self.rendered_state(listed), self.rendered_state(flipped))
        self.assertEqual(listed["statusWrites"], flipped["statusWrites"])
        self.assertEqual(listed["busy"], "false")
        self.assertEqual(listed["hashWrites"], [])
        self.assertEqual(listed["replaced"], [])
        self.assertIsNone(listed["failureText"])


class V7MalformedPartialTest(ReplayTest):
    """V7 §10 — `partial` is prose licensed by one finding, or it is nothing.

    The contract is the generator's: a whitespace-collapsed string, omitted
    when empty, meaningful only under `partial-public-domain`. Two scenarios,
    because a `partial` can fail in two independent ways — its own VALUE can
    be malformed, or its PARENT can be a state that licenses no offer — and
    the assertion in both cases is the rendered rights prose, not a helper.
    """

    OFFER = "Partly public domain"

    def test_no_malformed_value_becomes_an_offer(self):
        # Five works, each `partial-public-domain` — so the finding licenses
        # an offer — each carrying a `partial` that is a record, a list, a
        # number, a flag or a null. Five rows stand in the untaken class and
        # not one offer is printed.
        page = self.page("v7-partial-values")
        self.assertEqual(page["absencePartials"], [])
        self.assertEqual(
            page["absenceSummary"],
            "5 works standing here have only a partly public domain English,"
            " not yet taken")
        self.assertEqual(len(page["absenceAuthors"]), 5)

    def test_only_a_licensed_parent_prints_the_offer(self):
        # Five works, each carrying a `partial` that IS prose: beside a closed
        # finding, beside no finding, on one side of a contradiction, beside
        # the finding that licenses it, and beside an admission that nobody
        # looked. Exactly one offer is printed.
        page = self.page("v7-partial-parents")
        self.assertEqual(page["absencePartials"],
                         ["Partly public domain — the offer that is"
                          " genuinely licensed"])
        for stray in ("an offer beside a closed finding",
                      "an offer beside no finding",
                      "an offer on one side of a contradiction",
                      "an offer beside an admission"):
            with self.subTest(stray=stray):
                self.assertNotIn(stray, " ".join(
                    page["absencePartials"] + page["absenceReasons"]
                    + [page["absenceSummary"] or ""]))

    def test_the_rights_pages_terminate(self):
        for name in ("v7-partial-values", "v7-partial-parents"):
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertEqual(page["busy"], "false")
                self.assertEqual(page["hash"], GEN10_ENGLISH)
                self.assertEqual(page["hashWrites"], [])
                self.assertEqual(page["replaced"], [])
                self.assertEqual(page["errorSections"], [])
                self.assertIsNone(page["failureText"])
                self.assertEqual(len(page["statusWrites"]), 1)


class V7UnreadableRootDomainClaimTest(ReplayTest):
    """V7 §11 — an unreadable root makes no claim about the corpus.

    "We read the corpus and found nothing" and "we could not establish what
    the corpus holds" are not interchangeable sentences, and every case below
    was answering the first while meaning the second.
    """

    UNAVAILABLE = CHAPTER_FAILED_SAID
    SPOKEN = "Genesis 1. The commentary did not load."
    HELD = ("v7-held-not-a-list", "v7-held-unreadable-member",
            "v7-held-bad-digits")

    def test_an_unreadable_holdings_root_never_says_nothing_is_held(self):
        for name in self.HELD:
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertIsNone(page["tallyText"])
                self.assertIsNone(page["empty"], "no emptiness is stated beside the fault")
                self.assertEqual(page["failed"], [{"column": "commentary", "said": self.UNAVAILABLE, "retry": True}])
                self.assertEqual(page["statusWrites"], [self.SPOKEN])

    def test_an_unreadable_holdings_root_asks_for_no_chapter_record(self):
        # A digit width nobody can read used to compose the WRONG path and
        # request it, then report the 404 it caused as a broken record. A
        # record this page cannot read is not a URL.
        for name in self.HELD:
            with self.subTest(scenario=name):
                self.assertFalse(
                    [one for one in self.page(name)["fetched"]
                     if one.startswith("structure/catena/01-gen/")],
                    "a chapter record was requested from an unreadable index")

    def test_the_unreadable_holdings_root_terminates(self):
        for name in self.HELD:
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertEqual(page["busy"], "false")
                self.assertEqual(page["hash"], GEN1)
                self.assertEqual(page["hashWrites"], [])
                self.assertEqual(page["replaced"], [])
                self.assertEqual(page["activeElement"], "body")
                self.assertEqual(page["referenceText"], "Genesis 1")
                self.assertEqual(page["dataStates"], ["error"])

    def test_an_incomplete_canon_makes_no_claim_about_the_canon(self):
        # One book readable, one not. The readable book still serves the page;
        # what the incomplete list may not do is prove a token is outside it.
        page = self.page("v7-partial-canon")
        detail = page["errorSections"][0]["details"]
        self.assertEqual(detail, [
            "book=Zzz is not a value this page could match; the record it"
            " would be matched against could not be read whole."])
        self.assertNotIn("is not a book of this canon", " ".join(detail))
        self.assertEqual(page["referenceText"], "Address not used")
        self.assertEqual(page["busy"], "false")
        self.assertEqual(page["hash"], "#book=Zzz&chapter=1&bible=douay-rheims")
        self.assertEqual(page["hashWrites"], [])

    def test_an_unreadable_voices_root_makes_no_claim_about_the_voices(self):
        page = self.page("v7-partial-voices")
        detail = page["errorSections"][0]["details"]
        self.assertEqual(detail, [
            "voice=translation:en is not a value this page could match; the"
            " record it would be matched against could not be read whole."])
        self.assertNotIn("is not a voice this corpus holds", " ".join(detail))
        self.assertEqual(page["busy"], "false")
        self.assertEqual(page["hashWrites"], [])

    def test_neither_incomplete_root_asks_for_anything_beyond_the_roots(self):
        for name in ("v7-partial-canon", "v7-partial-voices"):
            with self.subTest(scenario=name):
                self.assertEqual(self.page(name)["fetched"], [
                    "structure/catena/index.json",
                    "bibles.json",
                    "structure/paragraphs/index.json",
                ])

    PARAGRAPH_UNREAD = "The record of this chapter’s paragraphs could not be read."

    def test_an_unreadable_paragraph_record_claims_no_division(self):
        for name in ("v7-paragraph-root", "v7-paragraph-file", "v7-paragraph-breaks"):
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertIn(self.PARAGRAPH_UNREAD, page["paragraphNote"])
                self.assertNotIn("No paragraphs are recorded", page["paragraphNote"])
                self.assertEqual(len(page["verseNumbers"]), 31, "the Scripture itself is untouched")
                self.assertEqual(page["busy"], "false")
                self.assertEqual(page["errorSections"], [])

    def test_an_unreadable_paragraph_root_composes_no_request(self):
        self.assertNotIn(
            "structure/paragraphs/douay-rheims/01-gen/001.json",
            self.page("v7-paragraph-root")["fetched"])

    def test_a_readable_paragraph_layer_still_says_it_holds_none(self):
        self.assertIn("No paragraphs are recorded for this edition here, so the chapter runs on.",
                      self.page("v7-empty-breaks")["paragraphNote"])

    def test_an_unreadable_verses_container_is_never_reported_as_none(self):
        for name in ("v7-verses-list", "v7-verses-unreadable", "unreadable-verses"):
            with self.subTest(scenario=name):
                page = self.page(name)
                self.assertEqual([one["column"] for one in page["failed"]], ["scripture"])
                self.assertNotIn("does not contain", page["failed"][0]["said"])
                self.assertNotIn("no verses", page["failed"][0]["said"])
                self.assertEqual(page["busy"], "false")

    def test_the_chapter_beside_the_unreadable_verses_still_stands(self):
        page = self.page("v7-verses-list")
        self.assertEqual(page["tallyText"], _tally(_passages(GEN1_SPINE)))
        self.assertEqual(page["errorSections"], [])
        self.assertEqual(page["hashWrites"], [])


class V7SharedFieldDriftTest(unittest.TestCase):
    """V7 — the two lists that name the fold's shared fields must not drift.

    `_fold_shared` in `scripts/_catena.py` decides which fields are written
    once per edition under `sources`; `SHARED_WITH_EDITION` in
    `src/web/browser/catena/catena-model.js` decides which a fragment may
    inherit from there. Nothing related them, so a field added to the Python
    tuple would be written only under `sources` and silently dropped from
    every fragment — a real fact of the corpus, gone, with no test to notice.

    The JS list is deliberately WIDER: `attribution`, `rights_basis` and
    `acknowledgement` are terms-of-the-edition facts the page renders and the
    generator does not currently emit. Wider is safe; narrower is the defect.
    """

    def test_every_field_the_generator_shares_may_be_inherited(self):
        python = re.search(r"SHARED_WITH_EDITION = \(([^)]*)\)",
                           held(ROOT / "scripts/_catena.py"), re.S).group(1)
        emitted = set(re.findall(r'"([a-z_]+)"', python))
        model = re.search(r"const SHARED_WITH_EDITION = \[([^\]]*)\]",
                          held(CATENA / "catena-model.js"), re.S).group(1)
        inherited = set(re.findall(r"'([a-z_]+)'", model))
        self.assertTrue(emitted, "the generator's tuple was not found")
        self.assertTrue(inherited, "the model's list was not found")
        missing = sorted(emitted - inherited)
        self.assertEqual(missing, [],
                         "the generator shares these and a fragment cannot "
                         "inherit them, so they are dropped from every row")

    def test_no_per_fragment_field_may_be_inherited(self):
        """And the other direction, which is the one V7 got wrong first.

        `id`, `text_path`, `locator`, `review`, `text_words` and `extent` are
        written per fragment. Letting a fragment inherit `id` gave two
        fragments of one edition the same Source Library link and the same
        text request.
        """
        model = re.search(r"const SHARED_WITH_EDITION = \[([^\]]*)\]",
                          held(CATENA / "catena-model.js"), re.S).group(1)
        inherited = set(re.findall(r"'([a-z_]+)'", model))
        for own in ("id", "text_path", "locator", "review", "text_words",
                    "extent", "source"):
            with self.subTest(field=own):
                self.assertNotIn(own, inherited)


class E1HardeningBacklogTest(unittest.TestCase):
    """The convergence review's three HARDENING_BACKLOG findings, closed.

    `review/catena-e1-convergence` classified them as not production-reachable
    — JSON makes only plain records of own data — and moved them out of the
    E1 merge loop; on 2026-10-01 the maintainer decided they be fixed. This
    file's opening note says no planted prototypes, accessors or thenables
    live here; these are the exception, held to exactly the three findings,
    each driven against the real model with the real Genesis 1 spine.

    1. INHERITED VALUES AND ACCESSORS AT THE SIX RAW CHAPTER ROOTS AND THEIR
       NESTED MEMBERS. `normalizeChapter` read `fragments`, `sources`,
       `refusals`, `unfetched`, `blocked` and `leads` by ordinary lookup, and
       the refusal, lead and blocked members below them the same way, so a
       prototype's value became the page's authority and an own getter was
       called. Every one of them now reads by own descriptor; anything that
       would have answered for the record from elsewhere makes the chapter
       unreadable, whole, and no getter is ever invoked.
    2. THE ALTERNATING INHERITED `then`. A `then` getter on `Object.prototype`
       that answers `undefined` once and a resolver the next time substitutes
       the parsed document at the loader's promise boundary, before the model
       sees it. The shared loader (`browser-core.js` `loadJSON`) now parses
       from text and refuses to hand anything on while either prototype
       `JSON.parse` builds on carries a `then`, which covers every load on
       every page; the model keeps the same check at the point of use, for the
       promise hops `catena.js` adds after the loader returns, and a text it
       finalizes there reads as unreadable and states nothing it carried.
    3. THE BODY-WRITE RETRY CRITERION — see `BodyWriteFailureIsTerminalTest`.
    """

    PROBE = r"""
    'use strict';
    const fs = require('node:fs');
    const zlib = require('node:zlib');
    const M = require(process.argv[1]);
    const rawArg = process.argv[2];
    const canonical = JSON.parse(rawArg.endsWith('.json.gz')
      ? zlib.gunzipSync(fs.readFileSync(rawArg)).toString('utf8') : fs.readFileSync(rawArg, 'utf8'));
    const fresh = () => JSON.parse(JSON.stringify(canonical));
    const project = (file) => {
      try {
        const made = M.chapterProjection(file);
        const notes = [];
        for (const key of Object.keys(made.refusals)) {
          for (const one of made.refusals[key]) notes.push(one.note);
        }
        return { unreadable: made.unreadable, rows: made.rows.length,
          leads: made.leads.map((one) => one.who),
          blocked: made.blocked.map((one) => one.named + ' ' + one.why),
          withdrawn: made.withdrawn.map((one) => one.reason),
          refusals: notes };
      } catch (error) {
        return { threw: String((error && error.message) || error) };
      }
    };
    const PLANTED = {
      fragments: () => fresh().fragments,
      sources: () => fresh().sources,
      refusals: () => ({ 'douay-rheims': [
        { kind: 'displaced', chapter: 1, note: 'PLANTED REFUSAL' }] }),
      unfetched: () => 'PLANTED UNFETCHED',
      blocked: () => [{ author: 'PLANTED BLOCKED', work: 'W', reason: 'R' }],
      leads: () => [{ author: 'PLANTED LEAD', title: 'T' }],
      withdrawn: () => [{ passage_id: 'a.b', replaced_by: 'a.c', reason: 'PLANTED REASON' }]
    };
    const out = { control: project(fresh()), inherited: {}, getter: {}, nested: {} };
    for (const name of Object.keys(PLANTED)) {
      const own = fresh();
      delete own[name];
      const above = {};
      above[name] = PLANTED[name]();
      out.inherited[name] = project(Object.assign(Object.create(above), own));
      const accessor = fresh();
      const value = PLANTED[name]();
      let calls = 0;
      Object.defineProperty(accessor, name, { enumerable: true, configurable: true,
        get() { calls += 1; return value; } });
      out.getter[name] = Object.assign(project(accessor), { calls: 0 });
      out.getter[name].calls = calls;
    }
    {
      const own = fresh();
      delete own.leads;
      Object.prototype.leads = PLANTED.leads();
      try { out.polluted = project(own); } finally { delete Object.prototype.leads; }
    }
    {
      const file = fresh();
      let calls = 0;
      file.leads = [{ get author() { calls += 1; return 'PLANTED LEAD'; }, title: 'T' }];
      out.nested.leadGetter = project(file);
      out.nested.leadGetter.calls = calls;
    }
    {
      const file = fresh();
      file.leads = [Object.create({ author: 'PLANTED LEAD', title: 'T' })];
      out.nested.leadInherited = project(file);
    }
    {
      const file = fresh();
      file.refusals = { 'douay-rheims': [Object.create(
        { kind: 'displaced', chapter: 1, note: 'PLANTED REFUSAL' })] };
      out.nested.refusalInherited = project(file);
    }
    {
      const file = fresh();
      let calls = 0;
      file.blocked = [{ author: 'A', work: 'W', get reason() { calls += 1; return 'PLANTED'; } }];
      out.nested.blockedGetter = project(file);
      out.nested.blockedGetter.calls = calls;
    }
    {
      const file = fresh();
      const first = file.fragments[0];
      let calls = 0;
      Object.defineProperty(file.fragments, '0', { enumerable: true, configurable: true,
        get() { calls += 1; return first; } });
      out.nested.indexGetter = project(file);
      out.nested.indexGetter.calls = calls;
    }
    {
      let calls = 0;
      Object.defineProperty(Object.prototype, 'then', { configurable: true,
        get() { calls += 1; return undefined; } });
      try {
        out.realm = {
          chapter: project(fresh()),
          text: Object.assign({}, M.textPayload(JSON.parse('{"text":"OWN TEXT","acknowledgement":"OWN"}')))
        };
      } finally { delete Object.prototype.then; }
      out.realm.calls = calls;
      out.realmControl = Object.assign({}, M.textPayload(JSON.parse('{"text":"OWN TEXT"}')));
    }
    (async () => {
      // The loader's shape: an async function that returns a parsed value.
      let observed = 0;
      Object.defineProperty(Object.prototype, 'then', { configurable: true, get() {
        observed += 1;
        if (observed % 2 === 1) return undefined;
        return function (resolve) { resolve({ text: 'HOSTILE SECOND-THEN BODY' }); };
      } });
      let loaded;
      let content;
      try {
        const loadJSON = async () => await Promise.resolve(JSON.parse('{"text":"OWN TEXT"}'));
        loaded = await loadJSON();
        content = M.textPayload(loaded);
      } finally { delete Object.prototype.then; }
      const spot = Object.getOwnPropertyDescriptor(loaded, 'text');
      out.substitution = { arrived: spot ? spot.value : null,
        content: Object.assign({}, content) };
      process.stdout.write(JSON.stringify(out));
    })();
    """

    ROOTS = ("fragments", "sources", "refusals", "unfetched", "blocked", "leads", "withdrawn")

    @classmethod
    def told(cls) -> dict:
        if not hasattr(cls, "_told"):
            direct = browser_data_root(ROOT) / 'structure/catena/01-gen/001.json'
            spine_path = direct if direct.is_file() else browser_data_root(ROOT) / 'structure/catena/chapters/01-gen/001.json.gz'
            cls._told = json.loads(subprocess.run(
                [NODE, "-e", cls.PROBE, str(CATENA / "catena-model.js"), str(spine_path)],
                capture_output=True, text=True, check=True).stdout)
        return cls._told

    def assert_refused(self, seen: dict, label: str) -> None:
        self.assertNotIn("threw", seen, label)
        self.assertIs(seen["unreadable"], True, f"{label} was believed: {seen}")
        planted = [one for field in ("leads", "blocked", "refusals", "withdrawn")
                   for one in seen[field] if "PLANTED" in one]
        self.assertEqual(planted, [], f"{label} carried a planted value into a row")

    @unittest.skipIf(NODE is None, "node is not installed; the model cannot be replayed")
    def test_the_real_spine_still_reads_as_it_always_did(self):
        control = self.told()["control"]
        self.assertIs(control["unreadable"], False)
        self.assertGreater(control["rows"], 100)
        self.assertTrue(control["leads"], "Genesis 1 carries leads")

    @unittest.skipIf(NODE is None, "node is not installed; the model cannot be replayed")
    def test_no_inherited_chapter_root_is_believed(self):
        for root in self.ROOTS:
            with self.subTest(root=root):
                seen = self.told()["inherited"][root]
                self.assert_refused(seen, "inherited " + root)
                if root == "fragments":
                    self.assertEqual(seen["rows"], 0, "an inherited list rendered rows")
        self.assert_refused(self.told()["polluted"], "Object.prototype.leads")

    @unittest.skipIf(NODE is None, "node is not installed; the model cannot be replayed")
    def test_no_chapter_root_accessor_is_ever_called(self):
        for root in self.ROOTS:
            with self.subTest(root=root):
                seen = self.told()["getter"][root]
                self.assert_refused(seen, root + " getter")
                self.assertEqual(seen["calls"], 0, root + " getter was invoked")

    @unittest.skipIf(NODE is None, "node is not installed; the model cannot be replayed")
    def test_nested_members_and_list_indices_answer_only_for_themselves(self):
        nested = self.told()["nested"]
        for label in ("leadGetter", "leadInherited", "refusalInherited",
                      "blockedGetter", "indexGetter"):
            with self.subTest(case=label):
                self.assert_refused(nested[label], label)
                self.assertEqual(nested[label].get("calls", 0), 0, label + " was invoked")

    @unittest.skipIf(NODE is None, "node is not installed; the model cannot be replayed")
    def test_a_thenable_realm_finalizes_nothing_it_was_handed(self):
        realm = self.told()["realm"]
        self.assert_refused(realm["chapter"], "chapter under Object.prototype.then")
        self.assertIs(realm["text"]["unreadable"], True)
        self.assertEqual(realm["text"]["text"], "")
        self.assertEqual(realm["text"]["acknowledgement"], "")
        self.assertEqual(realm["calls"], 0, "the realm check ran the getter it was looking at")
        control = self.told()["realmControl"]
        self.assertIs(control["unreadable"], False)
        self.assertEqual(control["text"], "OWN TEXT")

    #: The SHARED LOADER, `browser-core.js` `loadJSON`, run for real under node
    #: with a stub `fetch` that offers a body both ways (`text()` and
    #: `json()`), so the probe discriminates the loader's own choice. Every page
    #: loads through it — indexes, spines, paragraphs, manifests, text — so the
    #: refusal here covers what the model guard above cannot see.
    LOADER_PROBE = r"""
    'use strict';
    const fs = require('node:fs');
    const source = fs.readFileSync(process.argv[1], 'utf8');
    const body = '{"text":"OWN TEXT"}';
    // A response is an object too, so a hostile `then` can take its place before
    // the document is read. A `sealed` one inherits nothing, which leaves only
    // the document open to substitution.
    let sealed = true;
    const fetch = async () => Object.assign(sealed ? Object.create(null) : {}, { ok: true, status: 200,
      text: async () => body, json: async () => JSON.parse(body) });
    const window = { location: { search: '', hash: '' }, addEventListener() {} };
    const document = { body: { appendChild() {} }, getElementById: () => null,
      createElement: () => ({ setAttribute() {}, appendChild() {} }) };
    new Function('window', 'self', 'document', 'fetch', 'location', 'history', source)(
      window, window, document, fetch, window.location, { replaceState() {}, pushState() {} });
    const T = window.Triptych;
    // The probe's own async plumbing must not hand an object through a promise
    // while a hostile `then` stands, or the probe is substituted instead of the
    // loader: results are written straight into `out`, and every async
    // function here resolves with `undefined`.
    const out = Object.create(null);
    const attempt = async (name) => {
      try {
        const value = await T.loadJSON('structure/catena/text/x.json');
        const spot = value && Object.getOwnPropertyDescriptor(value, 'text');
        out[name] = 'loaded:' + (spot ? spot.value : null);
      } catch (error) {
        out[name] = 'refused:' + String((error && error.message) || error);
      }
    };
    (async () => {
      await attempt('clean');
      Object.defineProperty(Object.prototype, 'then', { configurable: true,
        get() { return undefined; } });
      try { await attempt('inertThen'); } finally { delete Object.prototype.then; }
      for (const name of ['alternating', 'alternatingResponse']) {
        sealed = name === 'alternating';
        let observed = 0;
        Object.defineProperty(Object.prototype, 'then', { configurable: true, get() {
          observed += 1;
          if (observed % 2 === 1) return undefined;
          return function (resolve) { resolve({ text: 'HOSTILE SECOND-THEN BODY' }); };
        } });
        try { await attempt(name); } finally { delete Object.prototype.then; }
      }
      sealed = true;
      Object.defineProperty(Array.prototype, 'then', { configurable: true,
        get() { return undefined; } });
      try { await attempt('arrayThen'); } finally { delete Array.prototype.then; }
      await attempt('cleanAgain');
      process.stdout.write(JSON.stringify(Object.assign({}, out)));
    })();
    """

    @unittest.skipIf(NODE is None, "node is not installed; the loader cannot be replayed")
    def test_the_shared_loader_hands_on_nothing_from_a_thenable_realm(self):
        told = json.loads(subprocess.run(
            [NODE, "-e", self.LOADER_PROBE, str(BROWSER / "shared/browser-core.js")],
            capture_output=True, text=True, check=True).stdout)
        self.assertEqual(told["clean"], "loaded:OWN TEXT")
        self.assertEqual(told["cleanAgain"], "loaded:OWN TEXT",
                         "the refusal must not outlive the prototype that caused it")
        for case in ("inertThen", "alternating", "arrayThen"):
            with self.subTest(case=case):
                self.assertTrue(told[case].startswith("refused:"),
                                f"{case} handed a value on: {told[case]}")
                self.assertIn('a "then" on a shared prototype', told[case])
        # What replaced the response is no response, and is refused as one.
        self.assertTrue(told["alternatingResponse"].startswith("refused:"), told["alternatingResponse"])
        self.assertNotIn("HOSTILE", json.dumps(told))

    @unittest.skipIf(NODE is None, "node is not installed; the model cannot be replayed")
    def test_the_alternating_then_substitution_reaches_no_body(self):
        substitution = self.told()["substitution"]
        # NON-VACUITY: the fixture really substitutes the document at the
        # promise boundary, exactly as the V16 review's probe did.
        self.assertEqual(substitution["arrived"], "HOSTILE SECOND-THEN BODY")
        content = substitution["content"]
        self.assertIs(content["unreadable"], True)
        self.assertEqual(content["text"], "")


class StaticReferenceNameIsReplacedTest(ReplayTest):
    """The served heading names no chapter; a page whose script ran never does.

    The replay's static page carries the same served text as `index.html`
    (`buildPage`), so if any path — a chapter, an empty chapter, an invalid
    address, a failed bootstrap — left it standing, it would be here.
    """

    SERVED = "No chapter shown — needs JavaScript"

    def test_no_replayed_state_keeps_the_served_name(self):
        checked = 0
        for name, report in sorted(self.pages.items()):
            if "error" in report:
                continue
            for label, snap in [("final", report)] + sorted(report.get("snapshots", {}).items()):
                with self.subTest(scenario=name, at=label):
                    checked += 1
                    self.assertNotEqual(snap.get("referenceText"), self.SERVED)
        self.assertGreater(checked, 50, "the replay produced too few states to say anything")


class BodyWriteFailureIsTerminalTest(unittest.TestCase):
    """A failed download can be tried again; a failed write to the page cannot.

    An earlier page let a write that threw be tried again, and a review found
    that a throw AFTER the words had landed then left them on the page with no
    entry in the journal, and invited a second full application. So only the
    failure of the request forgets that it was asked, and words that did not
    take are never journalled as applied.
    """

    def test_only_a_transport_failure_resets_retry(self):
        script = held(CATENA / "catena-passage.js")
        self.assertIn("try { draw(); } catch (problem) { return false; }", script)
        self.assertIn("if (whole) M.bodyApplied(row, completed, true);", script)
        resets = [found.start() for found in re.finditer(r"one\.pending = null;", script)]
        self.assertEqual(len(resets), 1, "a request is forgotten somewhere other than its failure")
        self.assertRegex(script[:resets[0]], r"\}, \(\) => \{\s*$")


class PackedCatenaReplayTest(ReplayTest):
    """End-to-end replay against real gzipped packs (books, apparatus, sources text, paragraphs)."""

    def test_packed_genesis_1_renders_identically_without_direct_fetches(self):
        direct_page = self.page("default")
        packed_page = self.page("packed-default")
        self.assertEqual(packed_page["fragmentIds"], direct_page["fragmentIds"])
        self.assertEqual(packed_page["projected"], 7)
        self.assertEqual(packed_page["paragraphs"], 8)
        self.assertEqual(packed_page["paragraphNote"], direct_page["paragraphNote"])
        fetched = packed_page["fetched"]
        self.assertIn("structure/catena/chapters/01-gen/001.json.gz", fetched)
        self.assertIn("structure/paragraphs/douay-rheims.json.gz", fetched)
        self.assertTrue(any(p.startswith("structure/catena/parts/") and p.endswith(".json.gz") for p in fetched))
        self.assertFalse(any(p.startswith("structure/sources/text-packs/") for p in fetched))
        self.assertFalse(any(p.startswith("structure/catena/text/") for p in fetched))
        self.assertFalse(any(p.startswith("structure/catena/01-gen/") for p in fetched))
        self.assertFalse(any(p.startswith("structure/paragraphs/douay-rheims/") for p in fetched))
        opened = self.snapshot("packed-default", "opened")
        texts = [one for one in opened["fragmentTexts"] if one != "Loading…"]
        self.assertTrue(texts and len(texts[0]) > 40)

    def test_packed_severian_brings_its_licence_with_its_words(self):
        direct = self.snapshot("severian-open", "opened")
        opened = self.snapshot("packed-severian", "opened")
        self.assertEqual(opened["licences"], [SEVERIAN_BASIS])
        self.assertEqual(opened["credits"], direct["credits"], "and names it above them")
        self.assertEqual(opened["fragmentTexts"], direct["fragmentTexts"])
        self.assertEqual(len(opened["fragmentTexts"]), 1)
        self.assertGreater(len(opened["fragmentTexts"][0]), 100)
        fetched = opened["fetched"]
        self.assertTrue(any(p.startswith("structure/catena/parts/") and p.endswith(".json.gz") for p in fetched))
        self.assertFalse(any(p.startswith("structure/catena/text/") for p in fetched))

    def test_each_chapter_is_one_request_and_the_paragraph_pack_is_reused(self):
        gen2 = self.snapshot("packed-chapter-reuse", "gen2")
        self.assertEqual(gen2["fragmentCount"], GEN2_TOTAL)
        fetched = gen2["fetched"]
        for chapter in ("001", "002"):
            self.assertEqual(fetched.count(f"structure/catena/chapters/01-gen/{chapter}.json.gz"), 1)
        self.assertEqual(fetched.count("structure/paragraphs/douay-rheims.json.gz"), 1)


@unittest.skipIf(NODE is None, "node is not installed; E1 pack containment cannot be replayed")
class E1PackContainmentTest(unittest.TestCase):
    """Adversarial E1 containment for Catena packed mode: no traversal, no hostile
    prefixes, no partial-descriptor fallback, no prototype/getter/thenable bypass."""

    PROBE = r"""
    'use strict';
    const M = require(process.argv[1]);
    const spine = {
      token: 'Gen', chapter: 1, text_prefix: 'structure/catena/text/',
      sources: { '0': { author: 'A', work: 'W', date: 400, language: 'la', voice: 'original',
        edition: 'E', edition_published: 'P', translators: [], container: '', rights: 'public-domain' } },
      fragments: [{ id: 'passage.test.alpha', locator: '1', source: '0', review: 'verified', text_words: 2,
        part: '01-gen/001-1',
        extent: { token: 'Gen', first_chapter: 1, first_verse: 1, last_chapter: 1, last_verse: 1 } }],
      leads: [], blocked: [], refusals: {}
    };
    const row = M.chapterFragments(spine)[0];
    const goodParts = { schema: 'triptych-catena-text-parts/v1',
      prefix: 'structure/catena/parts/', suffix: '.json.gz' };
    const goodChapters = { schema: 'triptych-catena-chapter-packs/v1',
      prefix: 'structure/catena/chapters/', suffix: '.json.gz' };
    const baseIndex = {
      chapter_digits: 3,
      held: [{ token: 'Gen', path: 'structure/catena/01-gen/', present: [1] }],
      chapter_packs: goodChapters, text_parts: goodParts
    };
    const basePara = {
      chapter_digits: 3,
      pack_mode: 'edition-gzip',
      pack_prefix: 'structure/paragraphs/',
      pack_suffix: '.json.gz',
      editions: { 'douay-rheims': { path: 'structure/paragraphs/douay-rheims/', chapters: { Gen: [1] } } }
    };

    const out = {};
    out.validText = M.textTarget(baseIndex, row);
    out.directText = M.textTarget({ held: baseIndex.held }, row);
    out.nonProjected = M.textTarget(baseIndex, { id: 'passage.test.alpha', text_path: 'structure/catena/text/passage.test.alpha.json' });
    out.validChapter = M.chapterTarget(baseIndex, 'Gen', 1);
    out.validPara = M.paragraphTarget(basePara, 'douay-rheims', '01-gen', 1, 'Gen');
    out.directPara = M.paragraphTarget({ chapter_digits: 3, editions: basePara.editions }, 'douay-rheims', '01-gen', 1, 'Gen');

    const parts = (change) => ({ text_parts: Object.assign({}, goodParts, change) });
    const hostileTextIndices = {
      traversal: parts({ prefix: '../secret/' }),
      wrongNamespace: parts({ prefix: 'structure/paragraphs/' }),
      paddedPrefix: parts({ prefix: ' structure/catena/parts/ ' }),
      badSuffix: parts({ suffix: '.json' }),
      badSchema: parts({ schema: 'wrong/v1' }),
      notARecord: { text_parts: 'structure/catena/parts/' },
      noSuffix: { text_parts: { schema: goodParts.schema, prefix: goodParts.prefix } },
    };
    out.hostileText = {};
    for (const [k, idx] of Object.entries(hostileTextIndices)) {
      out.hostileText[k] = M.textTarget(idx, row).mode;
    }
    // A part is a name of this library or it is no request at all.
    out.hostilePart = [undefined, null, '', '../../secret', '01-gen/001-0', '01-gen/001-1/..', ' 01-gen/001-1',
      '01-gen/001-1.json.gz', 'https://example.org/1-1', ['01-gen/001-1'], { toString() { return '01-gen/001-1'; } }
    ].map((part) => {
      const file = Object.assign({}, spine, { fragments: [Object.assign({}, spine.fragments[0], { part })] });
      return M.textTarget(baseIndex, M.chapterFragments(file)[0]).mode;
    });

    out.hostileBook = {
      badPrefix: M.chapterTarget(Object.assign({}, baseIndex, { chapter_packs: Object.assign({}, goodChapters, { prefix: '../evil/' }) }), 'Gen', 1),
      badHeldPath: M.chapterTarget(Object.assign({}, baseIndex, { held: [{ token: 'Gen', path: 'structure/paragraphs/01-gen/', present: [1] }] }), 'Gen', 1),
      badSchema: M.chapterTarget(Object.assign({}, baseIndex, { chapter_packs: Object.assign({}, goodChapters, { schema: 'bad' }) }), 'Gen', 1),
    };
    out.hostilePara = {
      partialMode: M.paragraphTarget({ chapter_digits: 3, pack_mode: 'edition-gzip', editions: basePara.editions }, 'douay-rheims', '01-gen', 1, 'Gen'),
      badPrefix: M.paragraphTarget(Object.assign({}, basePara, { pack_prefix: '../evil/' }), 'douay-rheims', '01-gen', 1, 'Gen'),
      badSuffix: M.paragraphTarget(Object.assign({}, basePara, { pack_suffix: '.json' }), 'douay-rheims', '01-gen', 1, 'Gen'),
      unknownMode: M.paragraphTarget(Object.assign({}, basePara, { pack_mode: 'other' }), 'douay-rheims', '01-gen', 1, 'Gen'),
    };

    let getterCalls = 0;
    const getterIdx = {};
    Object.defineProperty(getterIdx, 'text_parts', { enumerable: true, get() { getterCalls += 1; return goodParts; } });
    const getterBookIdx = { chapter_digits: 3, held: baseIndex.held };
    Object.defineProperty(getterBookIdx, 'chapter_packs', { enumerable: true, get() { getterCalls += 1; return goodChapters; } });
    const getterPara = { chapter_digits: 3, editions: basePara.editions };
    Object.defineProperty(getterPara, 'pack_mode', { enumerable: true, get() { getterCalls += 1; return 'edition-gzip'; } });
    const getterPack = {};
    Object.defineProperty(getterPack, 'passage.test.alpha', { enumerable: true, get() { getterCalls += 1; return { id: 'passage.test.alpha', text: 'PLANTED' }; } });
    out.getters = {
      textTarget: M.textTarget(getterIdx, row).mode,
      chapterTarget: M.chapterTarget(getterBookIdx, 'Gen', 1),
      paragraphTarget: M.paragraphTarget(getterPara, 'douay-rheims', '01-gen', 1, 'Gen'),
      packedPayload: Object.assign({}, M.packedTextPayload('passage.test.alpha', getterPack)),
      packMissingOnGetter: M.packMissing(getterPack, 'passage.test.alpha'),
      calls: getterCalls,
    };

    Object.prototype.text_parts = goodParts;
    try { out.pollutedText = M.textTarget({}, row).mode; } finally { delete Object.prototype.text_parts; }
    Object.prototype.chapter_packs = goodChapters;
    try { out.pollutedBook = M.chapterTarget({ chapter_digits: 3, held: baseIndex.held }, 'Gen', 1); } finally { delete Object.prototype.chapter_packs; }
    Object.prototype.pack_mode = 'edition-gzip';
    try { out.pollutedPara = M.paragraphTarget({ chapter_digits: 3, editions: basePara.editions }, 'douay-rheims', '01-gen', 1, 'Gen'); } finally { delete Object.prototype.pack_mode; }

    const merged = M.packedTextPayload('passage.test.alpha', {
      'passage.test.alpha': { id: 'passage.test.alpha', text: 'ITS OWN TEXT', basis: 'REAL BASIS',
        date_basis: 'REAL DATE', acknowledgement: 'REAL ACK', planted: 'PLANTED' },
      'passage.other': { id: 'passage.other', text: 'A NEIGHBOUR', basis: 'ITS BASIS' }
    });
    const idMismatch = M.packedTextPayload('passage.test.alpha',
      { 'passage.test.alpha': { id: 'passage.other', text: 'WRONG ID' } });
    out.isolation = {
      text: merged.text, basis: merged.basis, date_basis: merged.date_basis,
      acknowledgement: merged.acknowledgement, unreadable: merged.unreadable, planted: 'planted' in merged,
      idMismatchUnreadable: idMismatch.unreadable, idMismatchText: idMismatch.text,
      missingInValidPack: M.packMissing({}, 'passage.test.alpha'),
      missingInInvalidPack: M.packMissing('not-an-object', 'passage.test.alpha'),
    };

    let thenCalls = 0;
    Object.defineProperty(Object.prototype, 'then', { configurable: true, get() { thenCalls += 1; return undefined; } });
    try {
      out.thenable = {
        textTarget: M.textTarget(baseIndex, row).mode,
        chapterTarget: M.chapterTarget(baseIndex, 'Gen', 1),
        paragraphTarget: M.paragraphTarget(basePara, 'douay-rheims', '01-gen', 1, 'Gen'),
        packedPayloadUnreadable: M.packedTextPayload('passage.test.alpha',
          { 'passage.test.alpha': { id: 'passage.test.alpha', text: 'OK' } }).unreadable,
        calls: thenCalls,
      };
    } finally { delete Object.prototype.then; }

    process.stdout.write(JSON.stringify(out));
    """

    def test_e1_pack_containment_and_isolation(self):
        told = json.loads(subprocess.run(
            [NODE, "-e", self.PROBE, str(CATENA / "catena-model.js")],
            capture_output=True, text=True, check=True).stdout)
        self.assertEqual(told["validText"]["mode"], "packed")
        self.assertEqual(told["validText"]["partPath"], "structure/catena/parts/01-gen/001-1.json.gz")
        self.assertEqual(told["directText"]["mode"], "direct")
        self.assertIsNone(told["nonProjected"])
        self.assertEqual(told["validChapter"]["path"], "structure/catena/chapters/01-gen/001.json.gz")
        self.assertTrue(told["validPara"]["packed"])
        self.assertEqual(told["validPara"]["path"], "structure/paragraphs/douay-rheims.json.gz")
        self.assertEqual(told["validPara"]["key"], "01-gen/001")
        self.assertFalse(told["directPara"]["packed"])
        for case, mode in told["hostileText"].items():
            with self.subTest(hostileText=case):
                self.assertEqual(mode, "invalid")
        self.assertEqual(set(told["hostilePart"]), {"invalid"})
        for case, val in told["hostileBook"].items():
            with self.subTest(hostileBook=case):
                self.assertIsNone(val)
        for case, val in told["hostilePara"].items():
            with self.subTest(hostilePara=case):
                self.assertIsNone(val)
        self.assertEqual(told["getters"]["textTarget"], "invalid")
        self.assertIsNone(told["getters"]["chapterTarget"])
        self.assertIsNone(told["getters"]["paragraphTarget"])
        self.assertTrue(told["getters"]["packedPayload"]["unreadable"])
        self.assertFalse(told["getters"]["packMissingOnGetter"])
        self.assertEqual(told["getters"]["calls"], 0)
        self.assertEqual(told["pollutedText"], "invalid")
        self.assertIsNone(told["pollutedBook"])
        self.assertIsNone(told["pollutedPara"])
        iso = told["isolation"]
        self.assertFalse(iso["unreadable"])
        self.assertEqual(iso["text"], "ITS OWN TEXT")
        self.assertFalse(iso["planted"])
        self.assertEqual(iso["basis"], "REAL BASIS")
        self.assertEqual(iso["date_basis"], "REAL DATE")
        self.assertEqual(iso["acknowledgement"], "REAL ACK")
        self.assertTrue(iso["idMismatchUnreadable"])
        self.assertEqual(iso["idMismatchText"], "")
        self.assertTrue(iso["missingInValidPack"])
        self.assertFalse(iso["missingInInvalidPack"])
        th = told["thenable"]
        self.assertEqual(th["textTarget"], "invalid")
        self.assertIsNone(th["chapterTarget"])
        self.assertIsNone(th["paragraphTarget"])
        self.assertTrue(th["packedPayloadUnreadable"])
        self.assertEqual(th["calls"], 0)


class CommentarySearchPageTest(ReplayTest):
    """A search of the commentary is a page of its own, with an address.

    What the search finds and says is tested in test_catena_search.py. Here it
    is the way in, the way to a passage, and the way back.
    """

    LATE = ["catena-search.css", "catena-search.js"]
    FOUND = "14 passages with “firmament”"

    def places(self, page):
        return [one["href"].rsplit("&at=", 1)[1] for one in page["search"]["results"]]

    def test_an_address_with_words_opens_their_results(self):
        page = self.snapshot("search-page", "start")
        self.assertEqual(page["mode"], "search")
        self.assertEqual(page["hash"], "#find=firmament")
        self.assertEqual(page["hashWrites"] + page["replaced"], [])
        self.assertEqual(page["referenceText"], "Search")
        self.assertEqual(page["title"], "firmament · Search · Catena Omnia")
        self.assertEqual(page["search"]["asked"], "firmament")
        self.assertEqual(page["search"]["groups"], ["Genesis14 passages"])
        self.assertEqual(len(page["search"]["results"]), 10)
        self.assertEqual(page["statusWrites"], [self.FOUND])
        self.assertFalse([one for one in page["fetched"] if "/chapters/" in one or "/text/" in one],
                         "no chapter is downloaded to answer a search")

    def test_the_search_is_fetched_only_by_who_searches(self):
        self.assertEqual(self.page("default")["late"], [])
        self.assertEqual(self.page("no-hash-arrival")["late"], [])
        self.assertEqual(self.snapshot("search-page", "start")["late"], self.LATE)
        self.assertEqual(self.snapshot("search-page", "again")["late"], self.LATE, "and once")
        html = (CATENA / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("catena-search", html)

    def test_a_result_opens_its_passage_and_back_returns_to_the_same_place(self):
        more = self.snapshot("search-page", "more")
        opened = self.snapshot("search-page", "opened")
        self.assertEqual(len(more["search"]["results"]), 14)
        self.assertEqual(sorted(self.places(more)), sorted(SEARCH_IDS))
        chosen = self.places(more)[11]
        self.assertEqual(opened["mode"], "chapter")
        self.assertIn("&at=" + chosen, opened["hash"])
        self.assertIn(chosen, opened["openIds"])
        returned = self.snapshot("search-page", "returned")
        self.assertEqual(returned["hash"], "#find=firmament")
        self.assertEqual(returned["search"], more["search"],
                         "with the results the reader had asked to see as well")
        self.assertEqual(returned["scrolls"][-1], 700)
        self.assertEqual(returned["activeElement"], "search-link", "on the result that was followed")
        self.assertEqual(returned["fetched"], opened["fetched"], "and nothing is asked for again")
        self.assertIn(chosen, self.snapshot("search-page", "again")["openIds"])

    def test_the_reference_box_offers_a_search_for_words_that_are_no_reference(self):
        reference = self.snapshot("search-offer", "a-reference")
        self.assertEqual([one[0] for one in reference["reference"]["options"]], ["John 3:16"])
        near = self.snapshot("search-offer", "nearly-a-book")["reference"]["options"]
        self.assertEqual(near[0][0], "Genesis")
        self.assertEqual(near[-1][0], "Search the commentary for “Genisis”")
        self.assertEqual(self.snapshot("search-offer", "nearly-a-book")["late"], [])
        words = self.snapshot("search-offer", "words")
        self.assertEqual([one[0] for one in words["reference"]["options"]],
                         ["Search the commentary for “firmament above”"])
        self.assertEqual(words["late"], self.LATE, "fetched while the reader is still typing")
        self.assertEqual(words["hash"], GEN1, "typing goes nowhere")

    def test_the_offer_is_a_step_that_back_undoes(self):
        searched = self.snapshot("search-offer", "searched")
        self.assertEqual(searched["hash"], "#find=firmament%20above")
        self.assertEqual(searched["hashWrites"], ["#find=firmament%20above"])
        self.assertEqual(searched["activeElement"], "commentary-title")
        self.assertFalse(searched["reference"]["open"])
        returned = self.snapshot("search-offer", "returned")
        self.assertEqual(returned["hash"], GEN1)
        self.assertEqual(returned["mode"], "chapter")
        self.assertEqual(returned["tallyText"], _tally(_passages(GEN1_SPINE)))
        typed = self.snapshot("search-offer", "typed-straight")
        self.assertEqual(typed["hash"], "#find=waters", "Enter on words that name no book searches")
        self.assertEqual(len(typed["search"]["results"]), 10)

    def test_a_choice_is_in_the_address_and_keeps_the_readers_place(self):
        human = self.snapshot("search-filter", "human")
        self.assertEqual(human["hash"], "#find=firmament&made=human")
        self.assertEqual(human["search"]["groups"], ["Genesis7 passages"])
        self.assertEqual(human["activeElement"], "select", "the choice that was made is still in hand")
        back = self.snapshot("search-filter", "back")
        self.assertEqual(back["search"]["groups"], ["Genesis14 passages"])

    def test_a_search_that_does_not_load_says_so_and_can_be_tried_again(self):
        failed = self.snapshot("search-unavailable", "start")
        self.assertEqual([one["said"] for one in failed["failed"]], ["The search did not load."])
        self.assertTrue(failed["failed"][0]["retry"])
        self.assertEqual(failed["statusWrites"], ["The search did not load."])
        self.assertEqual(failed["waiting"], [])
        recovered = self.snapshot("search-unavailable", "recovered")
        self.assertEqual(recovered["failed"], [])
        self.assertEqual(len(recovered["search"]["results"]), 10)

    def test_a_search_can_take_the_place_of_a_chapter_with_a_ruled_passage(self):
        # The verses then have no lines on the screen, and measuring them threw.
        start = self.snapshot("search-over-a-chapter", "start")
        self.assertEqual(start["openIds"][:1], [SEARCH_IDS[0]])
        searched = self.snapshot("search-over-a-chapter", "searched")
        self.assertEqual(searched["statusWrites"][-1], self.FOUND)
        self.assertFalse(searched["scriptureShown"])

    def test_a_search_left_unfinished_says_nothing_over_the_chapter(self):
        left = self.snapshot("search-left", "left")
        late = self.snapshot("search-left", "late")
        self.assertGreater(late["released"], left["released"])
        self.assertEqual(late["statusWrites"], [_spoken("Genesis 2", _passages(GEN2_SPINE))])
        self.assertEqual(self.rendered_state(late), self.rendered_state(left))


class ReadingPageTest(ReplayTest):
    """The commentary column, over a chapter small enough to know whole.

    `READING_FILES` holds 95 passages: a homily kept in Greek and in two
    English versions, ninety notes by one author, one remark in passing, one
    introduction to the whole book and one work without a year.
    """

    def work(self, page, author):
        return next(one for one in page["works"] if one["author"].startswith(author))

    # ------------------------------------------------------------ the list

    def test_a_passage_in_three_versions_is_one_line_and_one_count(self):
        page = self.snapshot("reading", "start")
        homily = self.work(page, "Basil")
        self.assertEqual((homily["rows"], homily["count"]), (1, "1 passage"))
        self.assertEqual(homily["languages"], ["English (human)", "English (machine)", "Greek"])
        self.assertEqual(page["tallyText"], "5 works · 94 passages")
        self.assertEqual(page["statusWrites"], ["Genesis 1. 94 passages of commentary."])

    def test_three_kinds_of_relation_stand_apart_and_are_all_counted(self):
        page = self.snapshot("reading", "start")
        self.assertEqual([(one["id"], one["count"], one["open"]) for one in page["tiers"]], [
            ("direct", "92 passages in 3 works", True),
            ("passing", "1 passage in 1 work", False),
            ("bookwide", "1 passage in 1 work", False)])
        opened = self.snapshot("reading", "passing")
        self.assertEqual([one["who"] or one["opening"] for one in opened["rows"] if one["relation"] == "passing"],
                         ["As it is\u00a0written."], "the last two words stay on one line")

    def test_a_work_without_a_year_follows_and_claims_none(self):
        page = self.snapshot("reading", "start")
        self.assertEqual([one["author"].split(",")[0] for one in page["works"]], ["Basil", "Bede", "Anonymous"])
        self.assertIsNone(self.work(page, "Anonymous")["date"])
        self.assertEqual(page["undatedHeads"], ["Year of writing not established"])

    def test_the_year_of_a_first_printing_is_never_given_as_the_year_of_writing(self):
        page = self.snapshot("reading-undated", "start")
        work = self.work(page, "Anonymous")
        self.assertEqual((work["date"], work["printed"]), (None, "First published 1614"))
        self.assertEqual({one["printed"] for one in page["works"] if one is not work}, {None})
        facts = self.snapshot("reading-undated", "opened")["openPassages"][0]["sources"][0]["facts"]
        self.assertEqual(facts["First published"], "1614")
        self.assertNotIn("Written", facts)

    def test_a_passage_whose_latin_was_withdrawn_says_so_and_offers_none(self):
        one, = self.snapshot("reading-undated", "opened")["openPassages"]
        self.assertEqual(one["choices"], [])
        self.assertEqual(one["credits"],
                         ["Machine translation by Claude The Latin published with this translation is not shown."])

    def test_a_recorded_date_is_shown_in_one_form(self):
        page = self.snapshot("reading", "passing")
        self.assertEqual(self.work(page, "Basil")["date"], "c. 370–379")
        self.assertEqual(self.work(page, "Bede")["date"], "370–378", "a slash between two years reads as a span")
        self.assertEqual(self.work(page, "Isidore")["date"], "5th century")

    def test_a_long_opening_is_cut_at_a_word(self):
        line = next(one for one in self.snapshot("reading", "start")["rows"] if one["opening"].startswith("It is right"))
        self.assertLess(len(line["opening"]), 121)
        self.assertRegex(line["opening"], r"(the|formation|of|world)…$")

    def test_a_long_work_is_drawn_short_and_grows_when_asked(self):
        page = self.snapshot("reading-more", "start")
        notes = self.work(page, "Bede")
        self.assertLessEqual(sum(one["rows"] for one in page["works"]), ROW_BUDGET)
        self.assertEqual(notes["count"], "90 passages")
        self.assertEqual(notes["more"], f"Show {90 - notes['rows']} more")
        more = self.snapshot("reading-more", "more")
        self.assertEqual(self.work(more, "Bede")["rows"], 90)
        self.assertIsNone(self.work(more, "Bede")["more"])
        self.assertEqual(more["activeElement"], "passage-toggle", "the reader goes on where the list had stopped")

    # ------------------------------------------------------- an open passage

    def test_a_passage_opens_in_english_and_names_who_made_it(self):
        page = self.snapshot("reading", "homily")
        one = page["openPassages"][0]
        self.assertEqual(one["choices"], ["English*", "Greek", "Both"])
        self.assertEqual(one["texts"][0], "It is right that any one beginning.")
        self.assertEqual(one["credits"][0], "Translation by Blomfield Jackson")
        self.assertIn("Machine translation by Claude", one["credits"])
        self.assertIn("&at=reading.homily-", page["hash"])
        self.assertEqual(page["hashWrites"], [], "opening a passage is no new page")

    def test_both_languages_stand_together_and_the_original_alone(self):
        both = self.snapshot("reading", "both")["openPassages"][0]
        self.assertEqual(both["texts"][0], "Ἐν ἀρχῇ ἐποίησεν ὁ Θεός.")
        self.assertEqual(both["languages"][0], "grc")
        self.assertIn("It is right that any one beginning.", both["texts"])
        greek = self.snapshot("reading", "greek")["openPassages"][0]
        self.assertEqual(greek["texts"], ["Ἐν ἀρχῇ ἐποίησεν ὁ Θεός."])
        self.assertEqual(greek["credits"], ["Greek, the author’s own language"])

    def test_what_is_recorded_of_an_author_and_a_text_stands_above_it(self):
        one = self.snapshot("reading", "letter")["openPassages"][-1]
        self.assertEqual(one["standing"], "He wrote this before his condemnation.")
        self.assertEqual(one["credits"], ["Latin, the author’s own language Printed from one damaged copy."])
        self.assertIsNone(self.snapshot("reading", "homily")["openPassages"][0]["standing"])

    def test_a_link_opens_its_passage_and_closing_it_leaves_the_chapter(self):
        page = self.snapshot("reading-at", "start")
        self.assertEqual([one["texts"] for one in page["openPassages"]], [["Note 31, in full."]])
        self.assertEqual(page["activeElement"], "passage-toggle")
        closed = self.snapshot("reading-at", "closed")
        self.assertEqual(closed["openPassages"], [])
        self.assertEqual(closed["hash"], "#book=Gen&chapter=1&bible=douay-rheims")
        self.assertEqual(closed["activeElement"], "passage-toggle", "and the reader stands on its line")

    def test_a_link_hidden_by_another_choice_says_so_and_offers_it(self):
        page = self.snapshot("reading-at-hidden", "start")
        self.assertEqual(page["openPassages"], [])
        self.assertIn("is hidden by the present choice of verses, language or author", page["empty"])
        shown = self.snapshot("reading-at-hidden", "shown")
        self.assertEqual([one["texts"] for one in shown["openPassages"]], [["Note 31, in full."]])

    def test_a_link_to_a_passage_that_is_not_here_keeps_its_address(self):
        page = self.page("reading-at-elsewhere")
        self.assertIn("is not in this chapter", page["empty"])
        self.assertIn("reading.of-another-chapter", page["empty"])
        self.assertIn("at=reading.of-another-chapter", page["hash"])
        self.assertEqual(page["fragmentCount"], 94)

    def assert_replaced(self, page):
        self.assertEqual([one["texts"] for one in page["openPassages"]], [["It is right that any one beginning.", "In the beginning God made."]])
        self.assertEqual(page["empty"], "This link was to an earlier English translation. It was withdrawn because it "
                                        "reverses the meaning: God made heaven first. The text below replaces it.")
        self.assertIn("&at=reading.homily-machine", page["hash"])
        self.assertEqual(page["hashWrites"], [], "the address is mended where it stands")

    def test_a_link_to_a_withdrawn_translation_opens_the_one_in_its_place(self):
        page = self.page("reading-at-withdrawn")
        self.assert_replaced(page)
        self.assertEqual(page["fragmentCount"], 94, "the table adds nothing to the list")
        hidden = self.page("reading-at-withdrawn-hidden")["snapshots"]
        self.assertIn("is hidden by the present choice", hidden["start"]["empty"])
        self.assertEqual(hidden["shown"]["empty"], page["empty"])
        self.assertIn("&at=reading.homily-machine", hidden["shown"]["hash"])

    def test_a_chapter_without_a_good_table_replaces_nothing(self):
        for name in ("no-table", *(f"broken-{n}" for n in range(len(WITHDRAWN_BROKEN)))):
            with self.subTest(name=name):
                page = self.page("reading-at-withdrawn-" + name)
                self.assertIn("is not in this chapter", page["empty"])
                self.assertIn(AT_WITHDRAWN, page["hash"])
                self.assertEqual(page["openPassages"], [])
                self.assertEqual(page["fragmentCount"], 94, "and hides nothing")

    def test_a_link_and_a_citation_name_the_passage_and_nothing_of_the_view(self):
        link = self.snapshot("reading-share", "link")
        self.assertIn("at=reading.homily-human", link["copied"][-1])
        self.assertNotIn("order=", link["copied"][-1])
        cited = self.snapshot("reading-share", "cite")["copied"][-1]
        for said in ("Basil, Saint, Homilies", "Genesis 1:1–2", "Translation by Blomfield Jackson", "Edition of Homilies",
                     "at=reading.homily-human"):
            self.assertIn(said, cited)

    def test_both_view_links_and_cites_the_primary_english_version(self):
        link = self.snapshot("reading-both-share", "link")
        self.assertIn("at=reading.homily-human", link["copied"][-1])
        self.assertNotIn("at=reading.homily-machine", link["copied"][-1])
        cited = self.snapshot("reading-both-share", "cite")["copied"][-1]
        self.assertIn("Translation by Blomfield Jackson", cited)
        self.assertIn("at=reading.homily-human", cited)
        self.assertNotIn("Machine translation by Claude", cited)

    # ------------------------------------------------------- verse and Back

    def test_a_verse_shows_what_stands_on_it_and_back_returns(self):
        verse = self.snapshot("reading-verse", "verse")
        self.assertEqual(verse["commentaryTitle"], "Verse 5")
        self.assertEqual(verse["versesChosen"], ["5"])
        self.assertEqual(verse["fragmentCount"], sum(1 for n in range(90) if n % 31 + 1 == 5) + 2,
                         "its own notes, the passage that covers it and the introduction to the book")
        self.assertIn("&verses=5", verse["hash"])
        after = self.snapshot("reading-verse", "after")
        self.assertEqual(after["commentaryTitle"], "Verse 6")
        again = self.snapshot("reading-verse", "verse-again")
        self.assertEqual(self.rendered_state(again)["commentaryTitle"], "Verse 5")
        chapter = self.snapshot("reading-verse", "chapter-again")
        self.assertEqual(chapter["commentaryTitle"], "Commentary")
        self.assertEqual([one["texts"] for one in chapter["openPassages"]], [["Note 0, in full."]],
                         "what was open is open again")
        self.assertEqual(chapter["scrolls"][-1], 900, "and the reader is where they were")
        self.assertEqual(self.snapshot("reading-verse", "forward")["commentaryTitle"], "Verse 5")
        self.assertEqual(self.snapshot("reading-verse", "whole")["fragmentCount"], 94)

    def test_each_verse_number_says_how_much_stands_on_it(self):
        page = self.snapshot("reading", "start")
        self.assertEqual(len(page["verseLinks"]), 31)
        first = page["verseLinks"][0]
        self.assertEqual(first["href"], "#book=Gen&chapter=1&bible=douay-rheims&verses=1")
        # What is on the verse itself. A remark in passing or an introduction is counted in its own place.
        expected = sum(1 for n in range(90) if n % 31 == 0) + 2
        self.assertEqual(first["passages"], f"{expected} passages")
        self.assertEqual(first["label"], f"1, {expected} passages")

    # ---------------------------------------------------------- arrangement

    def test_the_order_and_the_layout_live_in_the_address(self):
        start = self.snapshot("arrangement", "start")
        verse = self.snapshot("arrangement", "by-verse")
        self.assertIn("&order=verse", verse["hash"])
        self.assertEqual(verse["fragmentCount"], start["fragmentCount"])
        self.assertEqual(sorted(verse["fragmentIds"]), sorted(start["fragmentIds"]), "arranging loses nothing")
        self.assertEqual(verse["works"][0]["author"], "Verse 1")
        self.assertTrue(all(one["who"] for one in verse["rows"]), "each line then names its author")
        moved = self.snapshot("arrangement", "next-chapter")
        self.assertIn("&order=verse&layout=scripture", moved["hash"], "both choices go with the reader")
        self.assertEqual(self.snapshot("arrangement", "returned")["hash"], start["hash"] + "&order=verse&layout=scripture",
                         "an arrangement is no page to go back from")
        back = self.snapshot("arrangement", "as-it-was")
        self.assertEqual((back["hash"], back["layout"]), (start["hash"], "split"))
        self.assertEqual(back["works"], start["works"])

    def test_one_author_can_be_read_alone(self):
        only = self.snapshot("reading-only", "only")
        self.assertEqual(only["fragmentCount"], 1)
        self.assertIn("&only=basil-saint", only["hash"])
        self.assertEqual(only["authorChosen"], "basil-saint")
        self.assertIn("All authors (5)", only["authorOptions"])
        self.assertEqual(self.snapshot("reading-only", "all")["fragmentCount"], 94)

    # ------------------------------------------------------------ announced

    def test_one_chapter_is_announced_once(self):
        for name in ("reading", "reading-at", "arrangement"):
            with self.subTest(scenario=name):
                self.assertEqual(self.snapshot(name, "start")["statusWrites"], ["Genesis 1. 94 passages of commentary."])


class ExcerptVersionTest(ReplayTest):
    """Only a `whole` link joins rows into one passage; `excerpt` never does."""

    def test_an_excerpt_stands_under_each_original_and_is_counted_with_none(self):
        page = self.snapshot("excerpts", "start")
        self.assertEqual(page["fragmentCount"], 3)
        self.assertEqual([one["id"] for one in page["listed"]], ["excerpt.first", "excerpt.second", "excerpt.alone"])
        self.assertEqual(page["listed"][0]["voices"], [["original", "la"], ["translation", "en"], ["translation", "en"]])
        self.assertEqual(page["listed"][1]["voices"], [["original", "la"], ["translation", "en"]])
        self.assertEqual(len(_passages(_excerpt_chapter())), 3, "and the tests count by the same rule")
        second = self.snapshot("excerpts", "second")["openPassages"][0]
        self.assertEqual(second["texts"], ["The words of part."])
        self.assertIn("This covers part of the passage only: 1:2–4", second["credits"][0])

    def test_a_passage_stands_under_the_verses_printed_beside_it_and_no_other(self):
        page = self.snapshot("excerpts", "start")
        self.assertEqual([one["place"] for one in page["rows"]], ["1:1–3", "1:4", "1:9"],
                         "the whole version reaches a verse beyond the original; the excerpt adds nothing")
        self.assertEqual([[(s["start"], s["end"]) for s in one["spans"]] for one in page["listed"]], [[(1, 3)], [(4, 4)], [(9, 9)]])
        self.assertEqual([one["place"] for one in self.snapshot("excerpts", "verse")["rows"]], ["1:1–3"])

    def test_a_link_to_an_excerpt_opens_its_first_original_and_a_link_from_another_names_that_one(self):
        self.assertEqual([one["place"] for one in self.page("excerpt-link")["openPassages"]], ["1:1–3"])
        self.assertIn("&at=excerpt.part", self.page("excerpt-link")["hash"])
        self.assertTrue(self.snapshot("excerpts", "link")["copied"][-1].endswith("&at=excerpt.second"))

    def test_english_no_machine_made_shows_none_that_one_made(self):
        first = self.snapshot("excerpts", "first")["openPassages"]
        self.assertEqual([one["texts"] for one in first if one["place"] == "1:1–3"], [["The words of part."]])
        self.assertIn("English, no machine translation", self.page("excerpts")["voiceLabels"])

    def test_a_human_translation_into_latin_offers_no_human_english(self):
        self.assertEqual(self.page("human-into-latin")["voiceLabels"], ["All languages", "English", "Latin translation"])


class ReviewedReadingTest(ReplayTest):
    """Faults a reader could meet, each found once by reading or by use."""

    def test_links_to_other_chapters_carry_a_choice_made_after_they_were_drawn(self):
        self.assertEqual(self.snapshot("choices-in-links", "start")["chapterLinks"],
                         [None, "#book=Gen&chapter=2&bible=douay-rheims"])
        chosen = self.snapshot("choices-in-links", "chosen")
        self.assertEqual(chosen["chapterLinks"], [None, "#book=Gen&chapter=2&bible=clementine-vulgate&voice=english:human"])
        self.assertEqual(chosen["verseLinks"][4]["href"], "#book=Gen&chapter=1&bible=clementine-vulgate&voice=english:human&verses=5")

    def test_a_verse_the_open_chapter_lacks_is_refused_as_on_arrival(self):
        page = self.snapshot("verse-past-the-end", "refused")
        self.assertEqual(page["mode"], "error")
        self.assertEqual(page["hash"], READ1 + "&verses=99", "the address is left as written")
        self.assertTrue(page["errorSections"][0]["details"][0].startswith("verses=99 "))
        self.assertEqual(page["errorSections"][0]["recoveryHref"], READ1)

    def test_each_version_is_copied_with_its_own_citation_and_none_before_it_stands(self):
        soon = self.snapshot("copying", "too-soon")
        self.assertEqual(soon["copied"], [])
        self.assertEqual(soon["openPassages"][0]["cite"][0]["status"], "There are no words here to copy yet.")
        human, by_hand, machine, by_machine = self.snapshot("copying", "copied")["copied"][-1].split("\n\n")
        self.assertEqual((human, machine), ("It is right that any one beginning.", "In the beginning God made."))
        self.assertIn("Translation by Blomfield Jackson", by_hand)
        self.assertIn("at=reading.homily-human", by_hand)
        self.assertIn("Machine translation by Claude", by_machine)
        self.assertIn("at=reading.homily-machine", by_machine)

    def test_a_choice_in_the_column_leaves_the_reader_in_it(self):
        self.assertEqual(self.snapshot("author-focus", "chosen")["activeElement"], "author-select")
        for label in ("undone", "widened"):
            self.assertEqual(self.snapshot("author-focus", label)["activeElement"], "commentary-title", label)

    def test_back_returns_to_the_passage_that_was_at_the_top_whatever_its_height_now(self):
        left = self.snapshot("place-kept", "left")
        self.assertIsNotNone(left["atTop"])
        returned = self.snapshot("place-kept", "returned")
        self.assertEqual(returned["atTop"], left["atTop"])
        self.assertNotEqual(returned["scrolls"][-1], 1530)

    def test_the_reference_typed_last_is_the_one_opened(self):
        self.assertEqual(self.snapshot("newest-reference", "newer")["hash"], READ1 + "&verses=7")
        self.assertEqual(self.snapshot("newest-reference", "late")["hash"], READ1 + "&verses=7")

    def test_the_text_of_one_bible_is_not_printed_under_the_name_of_another(self):
        self.assertEqual([self.snapshot("printing-between-bibles", one)["printBlocked"] for one in ("ready", "between", "after")],
                         [False, True, False])

    def test_the_way_to_the_verses_is_offered_once_they_stand(self):
        self.assertNotIn("See the verses", self.snapshot("verses-after-passage", "start")["openPassages"][0]["actions"])
        self.assertIn("See the verses", self.snapshot("verses-after-passage", "both")["openPassages"][0]["actions"])

    def test_an_author_who_is_here_is_not_said_to_be_absent_by_a_late_answer(self):
        self.assertIn("this author (none here)", self.snapshot("author-late", "start")["authorOptions"])
        page = self.snapshot("author-late", "late")
        self.assertEqual((page["referenceText"], page["authorChosen"]), ("Genesis 1", "bede"))
        self.assertFalse([one for one in page["authorOptions"] if "none here" in one])

    def test_closing_all_leaves_none_open_and_none_in_the_address(self):
        self.assertEqual(len(self.snapshot("close-all", "opened")["openPassages"]), 2)
        closed = self.snapshot("close-all", "closed")
        self.assertEqual((closed["openPassages"], closed["hash"]), ([], READ1))


class ReferenceBoxTest(ReplayTest):
    """The box takes a reference as a reader writes it, and never guesses."""

    def test_a_number_that_differs_between_bibles_is_a_choice(self):
        box = self.snapshot("reference-box", "two-numberings")["reference"]
        self.assertTrue(box["open"])
        self.assertEqual(sorted(one[0] for one in box["options"]), ["Psalm 21", "Psalm 22"])
        self.assertTrue(all(one[1] for one in box["options"]), "each says which numbering it is")
        picked = self.snapshot("reference-box", "picked")
        self.assertRegex(picked["hash"], r"^#book=Ps&chapter=2[12]&")
        self.assertEqual(picked["activeElement"], "reference", "and the reader stands at the chapter's name")

    def test_a_verse_past_the_end_opens_nothing_and_says_the_last(self):
        page = self.snapshot("reference-box", "past-the-end")
        self.assertEqual(page["reference"]["message"], "Genesis 1 has 31 verses.")
        self.assertEqual(page["reference"]["invalid"], "true")
        self.assertIn("book=Ps", page["hash"], "the page stays where it was")

    def test_a_name_that_is_no_book_offers_the_nearest(self):
        page = self.snapshot("reference-box", "misspelled")
        self.assertIn("is not a book we recognise", page["reference"]["message"])
        self.assertEqual(page["reference"]["options"][0], ["Genesis"])
        self.assertIn("book=Ps", page["hash"])

    def test_a_verse_alone_belongs_to_the_open_chapter(self):
        self.assertRegex(self.snapshot("reference-box", "psalm-verse")["hash"], r"^#book=Ps&chapter=2[12]&bible=douay-rheims&verses=5$")
        page = self.snapshot("reference-box", "own-verse")
        self.assertIn("book=Gen&chapter=1", page["hash"])
        self.assertTrue(page["hash"].endswith("&verses=7"))

    def test_a_range_of_verses_is_kept_whole(self):
        page = self.snapshot("reference-box", "a-range")
        self.assertTrue(page["hash"].endswith("&verses=3-5"))
        self.assertEqual(page["commentaryTitle"], "Verses 3–5")
        self.assertEqual(page["versesChosen"], ["3", "4", "5"])

    def test_a_reference_in_a_link_is_read_as_one(self):
        page = self.page("reference-link")
        self.assertEqual(page["hash"], "#book=Gen&chapter=1&bible=douay-rheims&verses=3")
        self.assertEqual(page["referenceText"], "Genesis 1:3")
        valid_ref = self.page("reference-valid-ref")
        self.assertEqual(valid_ref["hash"], "#book=Gen&chapter=1&bible=douay-rheims&verses=3")
        self.assertEqual(valid_ref["referenceText"], "Genesis 1:3")

    def test_an_invalid_reference_hash_is_not_rewritten(self):
        bad_book = self.page("reference-invalid-book")
        self.assertEqual(bad_book["hash"], "#ref=NotABook%203")
        self.assertEqual(bad_book["replaced"], [])
        self.assertEqual(bad_book["reference"]["invalid"], "true")
        bad_verse = self.page("reference-invalid-verse")
        self.assertEqual(bad_verse["hash"], "#ref=Gen%201:99")
        self.assertEqual(bad_verse["replaced"], [])
        self.assertEqual(bad_verse["reference"]["invalid"], "true")

    def test_invalid_search_hashes_refuse_without_rewriting_or_loading_search(self):
        for name, raw, detail in (
            ("search-invalid-key", "#find=firmament&bogus=1", "bogus=1"),
            ("search-invalid-made", "#find=firmament&made=robot", "made=robot"),
            ("search-duplicate-key", "#find=firmament&in=Gen&in=Ex", "in=Gen, Ex"),
        ):
            with self.subTest(name=name):
                self.assert_failed_closed(name, raw, detail)
                self.assertEqual(self.page(name)["late"], [])

    def test_search_results_restore_split_layout_when_opened_from_scripture_layout(self):
        opened = self.snapshot("search-from-scripture", "opened")
        self.assertEqual(opened["mode"], "chapter")
        self.assertEqual(opened["layout"], "split")
        self.assertNotIn("layout=scripture", opened["hash"])
        self.assertIn("at=reading.homily-human", opened["hash"])


class StartPageTest(ReplayTest):
    """An address that names nothing opens a page to start from, not a chapter."""

    def test_it_asks_for_no_chapter(self):
        page = self.snapshot("start-page", "start")
        self.assertEqual(page["mode"], "start")
        self.assertEqual(page["hash"], "")
        self.assertEqual([one for one in page["fetched"] if re.search(r"/\d{3}\.json|chapters/|/text/", one)], [])
        self.assertTrue(page["doors"])
        self.assertFalse(page["staticEntry"])
        self.assertLessEqual(page["nodes"], NODE_BUDGET)

    def test_a_reference_leads_from_it_and_back_returns(self):
        self.assertEqual(self.snapshot("start-page", "opened")["referenceText"], "Genesis 2")
        self.assertEqual(self.snapshot("start-page", "returned")["mode"], "start")


if __name__ == "__main__":
    unittest.main()
