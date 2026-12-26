#!/usr/bin/env python3
"""The Catena's commentary search: a word index a browser can read a piece at a time.

It reads what the Catena has already published and nothing else: the chapter
shards, which say what is shown, and the text parts, which hold the words. A
passage the rights gate kept back is in neither, so it cannot be found here. A
passage in only one of them stops the build.

What is searched is every passage once: in English where the library has it in
English (each English version is a separate document of the same passage), and
otherwise in whatever language it has.

    structure/catena/search/
      index.json               where each word and each document is kept
      documents.json.gz        what ranking and filtering need, for every document
      documents/<nn>.json.gz   passage ids, text parts and verses, in runs
      words/<nnn>.json.gz      the words in alphabetical runs, with every place each stands

Measured on the corpus of December 2026 (49,415 documents, 28.7 million words):
keeping documents only and checking phrases in the text parts takes 7 MB, but
one phrase then downloads 7 to 108 MB of parts; keeping every position takes
22.3 MB and answers a phrase from two files. Positions are kept.

    python3 scripts/_catena_search.py build  --data <browser data root>
    python3 scripts/_catena_search.py verify --data <browser data root>
"""
from __future__ import annotations

import argparse
from array import array
import base64
from collections import defaultdict
import hashlib
from pathlib import Path
import re
import shutil
import sys
from typing import Any, Iterable
import unicodedata

import _catena_products
import _gzip_packs

SCHEMA = "triptych-catena-search/v1"
CATENA = "structure/catena"
DIRECTORY = f"{CATENA}/search"

# What one answer costs a reader is two or three word files and the document
# table, so the files are cut by size, to about 100 KB. The forms of one word are
# never divided: a search for it needs them all, in however many files they lay.
# The limits are asserted on every build, and both are met at about the same size.
WORD_WEIGHT = 86_000
DOCUMENT_FILES = 10
FILE_LIMIT = 290
BYTE_LIMIT = 28_000_000


class SearchError(ValueError):
    """Published files that cannot be indexed as they stand."""


# ---------------------------------------------------------------------------
# Words. `catena-search.js` has the same three functions; one test compares them.
# ---------------------------------------------------------------------------

_MARKS = "\u0300-\u036f\u0483-\u0487\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7"
WORD = re.compile(rf"[^\W_{_MARKS}](?:[^\W_]|[{_MARKS}])*(?:['’](?:[^\W_]|[{_MARKS}])+)*")
_MARK = re.compile(f"[{_MARKS}]+")
_POSSESSIVE = re.compile(r"'s$")
_ROMAN = re.compile(r"(?=[ivxlc]{2,})c{0,3}(?:xc|xl|l?x{0,3})(?:ix|iv|v?i{0,3})$")

# Words that carry grammar and not matter. Their places are not kept: they are
# half of all the words there are. Inside a quoted phrase the reader's browser
# checks them against the passage itself.
FUNCTION_WORDS = frozenset(
    """
    a about according after already also although always am among an and another any are as at be because become been
    before both but by can cannot could did do does each either even etc for forth from had has have having he hence
    her here him himself his how however i if in indeed into is it its itself lest like may me might more moreover most
    must my namely neither nor not now of on once only or other others our out over own rather said same say saying says
    shall she should since so some st such than that the their them themselves then there therefore these they thing
    things this those though through thus till to too toward towards unless until unto up upon us very was we were what
    when whence where whether which while who whom whose why with without would yet you your
    ch chap chapter cf ibid ver vers verse verses
    et est ut qui quae quod
    """.split()
)


def words_of(text: str) -> list[str]:
    """Every run of letters and figures, in order. A hyphen divides; an apostrophe does not."""
    return WORD.findall(text if text.isascii() else unicodedata.normalize("NFC", text))


def fold(word: str) -> str:
    """One spelling for a word: no case, no accents, no possessive, plain apostrophes and ligatures."""
    if not word.isascii():
        word = _MARK.sub("", unicodedata.normalize("NFKD", word.replace("’", "'")))
    word = _POSSESSIVE.sub("", word.lower()).replace("'", "")
    return word.replace("æ", "ae").replace("œ", "oe").replace("ς", "σ")


def is_indexed(folded: str) -> bool:
    """Not one letter, not a number, not a word of grammar."""
    return (
        len(folded) > 1 and folded not in FUNCTION_WORDS
        and not folded[0].isdigit() and not _ROMAN.match(folded)
    )


_ONE_SYLLABLE = re.compile(r"[^aeiou]*[aeiouy][^aeiouwxy]$")
_DOUBLED = re.compile(r"([bcdgkmnprtv])\1$")


def key(folded: str) -> str:
    """What files the forms of one word together: "justify", "justified", "justifieth".

    It is a filing key and never shown. Each form keeps its own places, so a
    quoted word is matched exactly. Classical u for v and i for j share a key,
    so Latin is found however its editor spelled it.
    """
    word = folded
    size = len(word)
    if size > 3 and word[-1] == "s" and word[-2] not in "sui" and (word[-2] not in "ao" or word.endswith("eas")):
        word = word[:-1]
    size = len(word)
    if size > 4 and word.endswith("ied"):
        word = word[:-1]
    elif size > 5 and word.endswith("ing") or size > 5 and word.endswith("eth"):
        word = _unended(word, word[:-3])
    elif size > 4 and word.endswith("ed") and word[-3] != "e":
        word = _unended(word, word[:-2])
    if len(word) > 3 and word.endswith("ie"):
        word = word[:-2] + "y"
    elif len(word) > 5 and word[-1] == "i":
        word = word[:-1] + "y"
    elif len(word) > 3 and word[-1] == "e" and word[-2] != "e" and not _ONE_SYLLABLE.match(word[:-1]):
        word = word[:-1]
    if len(word) > 4 and word.endswith("our"):
        word = word[:-3] + "or"
    elif len(word) > 4 and word.endswith("is"):
        word = word[:-1] + "z"
    return word.replace("v", "u").replace("j", "i")


def _unended(word: str, stem: str) -> str:
    """"hoping" is from "hope" and "hopping" from "hop"; "thing" and "bring" have no ending."""
    if not re.search("[aeiouy]", stem) or len(stem) < 3:
        return word
    if len(stem) > 3 and _DOUBLED.search(stem):
        return stem[:-1]
    return stem + "e" if _ONE_SYLLABLE.match(stem) else stem


# ---------------------------------------------------------------------------
# Lists of places, in as few bits as they need
# ---------------------------------------------------------------------------


def pack_places(places: list[int], limit: int) -> str:
    """An ascending list of numbers below `limit`, as binary digits, so that a dense run costs little.

    Binary interpolative coding: the middle number is written in just the bits
    its possible range needs, then each half the same way inside the narrower
    range. Whoever knows how many numbers there are can read them back, so lists
    are set end to end with nothing between them. Against gaps written as
    letters and gzipped it takes a fifth less room on this corpus.
    """
    bits: list[str] = []

    def put(first: int, last: int, low: int, high: int) -> None:
        while first < last:
            count = last - first
            spare = high - low + 1 - count
            if not spare:
                return
            middle = (first + last) >> 1
            place = places[middle]
            value = place - low - (middle - first)
            width = (spare + 1).bit_length() - 1
            short = (2 << width) - spare - 1
            if value >= short:
                value += short
                width += 1
            if width:
                bits.append(format(value, f"0{width}b"))
            if first < middle:
                put(first, middle, low, place - 1)
            first, low = middle + 1, place + 1

    put(0, len(places), 0, limit - 1)
    return "".join(bits)


def letters(bits: str) -> str:
    """Binary digits as base64 letters, which gzip returns to very nearly six bits each."""
    count = -(-len(bits) // 6)
    bits += "0" * (-len(bits) % 24)
    return base64.b64encode(int(bits or "0", 2).to_bytes(len(bits) // 8, "big")).decode("ascii")[:count]


class _Lengths:
    """The lengths a document may be recorded as: exact when short, within an eighth when long."""

    def __init__(self) -> None:
        self.steps = [0]
        self.step_of = [0]

    def step(self, length: int) -> int:
        """Which step stands for this length; the table grows as longer documents come."""
        while self.steps[-1] < length:
            self.steps.append(max(self.steps[-1] + 1, self.steps[-1] * 9 // 8))
            self.step_of += [len(self.steps) - 1] * (self.steps[-1] + 1 - len(self.step_of))
        return self.step_of[length]


# One printable letter for a small number. Neither letter JSON would escape is used.
LETTERS = "".join(chr(code) for code in range(33, 127) if chr(code) not in '"\\')


# ---------------------------------------------------------------------------
# Documents: what is published, read back
# ---------------------------------------------------------------------------


def _read(path: Path) -> Any:
    try:
        return _gzip_packs.read_json_or_gz(path)
    except (OSError, ValueError) as problem:
        raise SearchError(f"{path}: cannot be read ({problem})") from problem


def published(data: Path) -> tuple[dict[str, Any], dict[str, dict[str, Any]], str]:
    """The Catena's index, its rows by passage id, and a digest of every file read for them."""
    base = data / CATENA
    index = _read(base / "index.json")
    digest = hashlib.sha256()
    rows: dict[str, dict[str, Any]] = {}
    known: dict[tuple, tuple] = {}
    for path in sorted((base / _catena_products.CHAPTERS_DIRECTORY).glob("*/*" + _catena_products.SUFFIX)):
        digest.update(path.read_bytes())
        shard = _read(path)
        for row in shard["fragments"]:
            home = row["extent"]["token"], row["extent"]["first_chapter"]
            if row["id"] in rows and home != (shard["token"], shard["chapter"]):
                continue
            source = _source(shard["sources"][row["source"]])
            rows[row["id"]] = {
                **{name: row[name] for name in ("id", "extent", "part", "relation")},
                "extents": [row["extent"], *row.get("additional_extents", ())],
                "links": _catena_products.links_of(row),
                # The same work stands on hundreds of chapters: one tuple for all of them.
                "source": known.setdefault(source, source),
            }
    for path in sorted((base / _catena_products.PARTS_DIRECTORY).glob("*/*" + _catena_products.SUFFIX)):
        digest.update(path.read_bytes())
    return index, rows, digest.hexdigest()


def documents(rows: dict[str, dict[str, Any]], part_names: Iterable[str]) -> dict[str, list[dict[str, Any]]]:
    """What is searched, by text part and in reading order, each with the `passages` it is a version of.

    Of the documents of one passage a reader is shown the best, so each is filed under
    one `passage`: its own, or, for an excerpt, the originals it serves taken together.
    Two excerpts of one original are then one result, and an excerpt that serves
    several never hides another part of them.
    """
    passages = _catena_products.passages_of((one, row["links"]) for one, row in rows.items())
    whole = {other for row in rows.values() for other, all_of_it in row["links"] if all_of_it}
    english = {name for one, row in rows.items() if row["source"][LANGUAGE] == "en" for name in passages[one]}
    chosen: dict[str, list[dict[str, Any]]] = {name: [] for name in part_names}
    for one, row in rows.items():
        if row["part"] not in chosen:
            raise SearchError(f"{one}: its text part {row['part']} is not published")
        if row["source"][LANGUAGE] == "en" or english.isdisjoint(passages[one]):
            chosen[row["part"]].append({
                **row, "passages": passages[one], "passage": passages[one][:1] if one in whole else passages[one]})
    return chosen


def _texts(data: Path, name: str, rows: dict[str, dict[str, Any]]) -> dict[str, str]:
    """One part's words, refused if it holds a passage no chapter shows."""
    entries = _read(data / _catena_products.part_path(name))
    astray = [one for one in entries if one not in rows or rows[one]["part"] != name]
    if astray:
        raise SearchError(f"text part {name} holds {astray[0]}, which no published chapter shows there")
    return {one: str(entry["text"]) for one, entry in entries.items()}


# ---------------------------------------------------------------------------
# The index
# ---------------------------------------------------------------------------


def _runs(values: Iterable[Any]) -> list[Any]:
    """[value, how many, value, how many, …]."""
    out: list[Any] = []
    for value in values:
        if out and out[-2] == value:
            out[-1] += 1
        else:
            out += [value, 1]
    return out


def _extent(extent: dict[str, Any]) -> list[Any]:
    """Shortest true form: chapter and verse; then the last verse; then the last chapter too."""
    first, last = (extent["first_chapter"], extent["first_verse"]), (extent["last_chapter"], extent["last_verse"])
    return [*first] if first == last else [*first, last[1]] if first[0] == last[0] else [*first, last[1], last[0]]


LANGUAGE = 4


def _source(source: dict[str, Any]) -> tuple:
    kind = source.get("translation_kind") or ("" if source["voice"] == "translation" else "original")
    return (source["person"], source["author"], source["work"], source["date"], source["language"], kind)


class _Places:
    """Every indexed word and where it stands, gathered one document at a time."""

    def __init__(self) -> None:
        self.known: dict[str, array | None] = {}
        self.words: dict[str, array] = {}

    def add(self, words: list[str], base: int) -> None:
        known = self.known
        for place, word in enumerate(words, base):
            try:
                held = known[word]
            except KeyError:
                folded = fold(word)
                held = known[word] = self.words.setdefault(folded, array("I")) if is_indexed(folded) else None
            if held is not None:
                held.append(place)


def _word_files(words: dict[str, array], limit: int, most: int) -> list[tuple[str, dict[str, Any]]]:
    """Alphabetical runs of words, at most `most` of them, each with the key it begins at.

    A run lists its words in the order of their keys, how many places each has,
    and the places, all in one string of bits. It is cut where it grows heavy,
    and never between two forms of one word. A larger corpus makes heavier runs
    rather than more of them.
    """
    forms: dict[str, list[str]] = defaultdict(list)
    for word in sorted(words):
        forms[key(word)].append(word)
    names = sorted(forms)
    # A number holds binary digits in an eighth of what a string of them takes;
    # the 1 set before them keeps the noughts they begin with.
    bits = {
        name: int("1" + "".join(pack_places(words[word].tolist(), limit) for word in forms[name]), 2)
        for name in names
    }
    heavy = {
        name: (bits[name].bit_length() - 1) // 8 + sum(len(word) + 2 for word in forms[name]) // 2
        for name in names
    }
    weight = WORD_WEIGHT
    while True:
        runs: list[list[str]] = []
        size = 0
        for name in names:
            if not runs or size + heavy[name] > weight:
                runs.append([])
                size = 0
            runs[-1].append(name)
            size += heavy[name]
        if len(runs) <= most:
            break
        weight += weight // 50
    out = []
    for run in runs:
        held = [word for name in run for word in forms[name]]
        out.append((run[0], {
            "words": " ".join(held),
            "counts": [len(words[word]) for word in held],
            "places": letters("".join(bin(bits[name])[3:] for name in run)),
        }))
    return out


def build(data: Path) -> dict[str, bytes]:
    """Every file of the index, by its path under the data root. Nothing is written."""
    index, rows, digest = published(data)
    base = data / CATENA / _catena_products.PARTS_DIRECTORY
    names = [
        f"{path.parent.name}/{path.name.removesuffix(_catena_products.SUFFIX)}"
        for path in base.glob("*/*" + _catena_products.SUFFIX)
    ]
    names.sort(key=_catena_products.locator_key)
    chosen = documents(rows, names)

    # One part's words are held at a time. A word's place is counted from the
    # start of its document, and a document takes the room of its length's step,
    # because the reader's table gives each length only to the nearest step.
    # Order in the part keeps versions side by side.
    held: list[dict[str, Any]] = []
    lengths, step_of = _Lengths(), []
    places, start = _Places(), 0
    for name in names:
        words = _texts(data, name, rows)
        order = {one: at for at, one in enumerate(words)}
        first: dict[tuple[str, ...], int] = {}
        for row in chosen[name]:
            if not words.get(row["id"], "").strip():
                raise SearchError(f"{row['id']}: text part {name} does not hold its words")
            first[row["passage"]] = min(order[row["id"]], first.get(row["passage"], len(order)))
        # The documents of one passage stand together: the table says only "the same as the last".
        for row in sorted(chosen[name], key=lambda row: (first[row["passage"]], order[row["id"]])):
            held.append(row)
            here = words_of(words[row["id"]])
            places.add(here, start)
            step_of.append(lengths.step(len(here)))
            start += lengths.steps[step_of[-1]]
    if not held:
        raise SearchError("nothing is published to index")
    steps = lengths.steps
    if len(steps) > len(LETTERS):
        raise SearchError(f"a passage of over {steps[-2]} words is longer than the length table can say")
    rows = chosen = None

    files: dict[str, bytes] = {}
    packed = lambda value: _gzip_packs.gzip_bytes(_gzip_packs.canonical_json_bytes(value))
    first_words = []
    for number, (first, entry) in enumerate(_word_files(places.words, start, FILE_LIMIT - DOCUMENT_FILES - 2)):
        first_words.append(first)
        files[f"{DIRECTORY}/words/{number:03d}.json.gz"] = packed(entry)

    canon = [[book["token"], book["name"], book["testament"]] for book in index["canon"]]
    sources = sorted({row["source"] for row in held}, key=lambda one: [str(part) for part in one])
    source_of = {source: number for number, source in enumerate(sources)}
    elsewhere: dict[str, list[int]] = defaultdict(list)
    for number, row in enumerate(held):
        for token in {extent["token"] for extent in row["extents"]} - {row["extent"]["token"]}:
            elsewhere[token].append(number)
    files[f"{DIRECTORY}/documents.json.gz"] = packed({
        "books": canon,
        "people": {source[0]: source[1] for source in sources},
        "sources": [list(source) for source in sources],
        "steps": steps,
        "length": "".join(LETTERS[step] for step in step_of),
        "source": _runs(source_of[row["source"]] for row in held),
        "book": _runs(row["extent"]["token"] for row in held),
        "relation": _runs(row["relation"] for row in held),
        "elsewhere": {token: _gaps(numbers) for token, numbers in elsewhere.items()},
        "again": _gaps([n for n in range(1, len(held)) if held[n]["passage"] == held[n - 1]["passage"]]),
    })

    size = -(-len(held) // DOCUMENT_FILES)
    for number, first in enumerate(range(0, len(held), size)):
        some = held[first:first + size]
        files[f"{DIRECTORY}/documents/{number:02d}.json.gz"] = packed({
            "id": [row["id"] for row in some],
            "part": _runs(row["part"] for row in some),
            "extent": [_extent(row["extent"]) for row in some],
            "more": {
                str(at): [[extent["token"], *_extent(extent)] for extent in row["extents"][1:]]
                for at, row in enumerate(some) if len(row["extents"]) > 1
            },
        })

    passages: dict[str, str] = {}
    for row in held:
        for one in row["passages"]:
            passages.setdefault(one, row["source"][LANGUAGE])
    languages = sorted(set(passages.values()))
    files[f"{DIRECTORY}/index.json"] = _gzip_packs.canonical_json_bytes({
        "schema": SCHEMA,
        "inputs": digest,
        "places": start,
        "documents": len(held),
        "document_run": size,
        "passages": {one: sum(held_in == one for held_in in passages.values()) for one in languages},
        "function_words": sorted(FUNCTION_WORDS),
        "words": first_words,
    })
    check_budget(files)
    return dict(sorted(files.items()))


def _gaps(numbers: list[int]) -> list[int]:
    return [number - before for number, before in zip(numbers, [0, *numbers])]


def check_budget(files: dict[str, bytes]) -> None:
    total = sum(map(len, files.values()))
    if len(files) > FILE_LIMIT or total > BYTE_LIMIT:
        raise SearchError(
            f"the search index is {len(files)} files and {total} bytes; "
            f"the limits are {FILE_LIMIT} files and {BYTE_LIMIT} bytes"
        )


def write(data: Path, files: dict[str, bytes]) -> None:
    """Replace the index whole, so that no file of an earlier one is left beside it."""
    home = data / DIRECTORY
    if home.exists():
        shutil.rmtree(home)
    for name, body in files.items():
        path = data / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body)


def verify(data: Path) -> list[str]:
    """What is wrong with the index beside these published files, for the deployment check.

    The digest binds it to the very chapters and parts it was made from, so an
    index left over from before a passage was withdrawn is caught here.
    """
    home = data / DIRECTORY
    if not (home / "index.json").is_file():
        return [f"{DIRECTORY}/index.json is missing"]
    errors = []
    index = _read(home / "index.json")
    if index.get("schema") != SCHEMA:
        return [f"{DIRECTORY}/index.json: schema is not {SCHEMA}"]
    _, rows, digest = published(data)
    if index["inputs"] != digest:
        errors.append(f"{DIRECTORY} was made from other chapters or text parts than those published")
    files = {str(path.relative_to(data)): path.stat().st_size for path in home.rglob("*") if path.is_file()}
    runs = -(-index["documents"] // index["document_run"])
    expected = {f"{DIRECTORY}/index.json", f"{DIRECTORY}/documents.json.gz"}
    expected |= {f"{DIRECTORY}/words/{number:03d}.json.gz" for number in range(len(index["words"]))}
    expected |= {f"{DIRECTORY}/documents/{number:02d}.json.gz" for number in range(runs)}
    errors += [f"{name} is missing" for name in sorted(expected - set(files))]
    errors += [f"{name} is not part of the search index" for name in sorted(set(files) - expected)]
    for number in range(runs):
        path = home / f"documents/{number:02d}.json.gz"
        if path.is_file():
            errors += [f"{one} can be searched for but is not published" for one in _read(path)["id"] if one not in rows]
    if len(files) > FILE_LIMIT or sum(files.values()) > BYTE_LIMIT:
        errors.append(f"{DIRECTORY} is {len(files)} files and {sum(files.values())} bytes, over its limit")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("build", "verify"))
    parser.add_argument("--data", type=Path, required=True, help="the browser data root that holds structure/catena")
    options = parser.parse_args(argv)
    try:
        if options.command == "verify":
            errors = verify(options.data)
            for error in errors:
                print(f"error: {error}", file=sys.stderr)
            return bool(errors)
        files = build(options.data)
        write(options.data, files)
    except SearchError as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    print(f"catena search: {len(files)} files, {sum(map(len, files.values())):,} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
