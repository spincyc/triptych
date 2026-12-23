"""Do the offered Bibles, asked for one citation, answer with the same words?

A calendar cites a passage once. `mass-propers` resolves it for every way a
Bible is numbered, and a wrong resolution is silent: each Bible prints a verse,
the verse is real Scripture, and nothing says it is not the appointed one. The
declared `citation_divergences` correct the places somebody noticed. This module
looks for the places nobody has.

It takes the loci already computed for one citation and compares the words the
English Bibles print there. A verse at the edge of a served passage whose words
stand outside the other Bible's served passage, and clearly more alike there
than inside, is reported. The comparison knows nothing about numbering systems
and trusts neither side, so it catches a chapter that begins elsewhere, a verse
divided in two, and a clause carried over a verse boundary alike.

Two things it cannot see, and what covers each:

- A citation wrong in *both* systems the same way, because the Nova Vulgata's
  number differs from both. The Ordo lectionum cites that numbering, no edition
  held here prints it, and its text may not be held; its verse *numbers* are
  facts. `lectionary_seams` in the review inventory lists the verses where they
  depart from the Vulgate's, and `unreviewed_seams` reports every postconciliar
  citation reaching one that no declared divergence and no review row answers.
- The Latin and Spanish Bibles, whose words do not compare with English. They
  are numbered as the Douay is. `chapter_drift` counts the verses of each cited
  chapter and compares how long each verse is, so a verse added, joined or
  carried over a boundary shows.

A finding is a question, not a correction. The review inventory answers it with
a reason, or lists it as open. Run `python3 scripts/_citation_numbering.py` to
print the findings no row answers, and add `--all` for those already answered.
"""

from __future__ import annotations

import collections
import functools
import math
import re
import statistics
import sys
import tomllib
import unicodedata
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import _loci  # noqa: E402
from _psalms import PSALMS  # noqa: E402

REVIEW = ROOT / "src/sources/inventories/citation-numbering-review-v1.toml"
REVIEW_SCHEMA = 1
CALENDARS = ("postconciliar", "roman-1962", "roman-pre-1955")
LECTIONARY_CALENDAR = "postconciliar"
# A calendar that carries another's Masses is answered by the other's rows too.
CARRIES = {"roman-pre-1955": "roman-1962"}
# The edition every other English one is read against, and its fallback where it
# refuses a citation. Both print the Vulgate's numbering.
REFERENCES = ("douay-rheims", "douay-rheims-american-1899")
# `same-words`: read and right. `recension`: the two Bibles translate different
# ancient texts of the book, and no verse table can make them agree. `open`:
# wrong or unproven, and not yet corrected.
VERDICTS = frozenset({"same-words", "recension", "open"})
# How much more alike the verse outside must be before the edge is questioned,
# and how alike at all. Chosen so that every known displacement is reported.
MARGIN = 0.12
FLOOR = 0.30
# How many verses past an edge are compared. Judith 13:18-19 stood five verses
# from its words in the Douay, the farthest displacement met so far.
REACH = 6
# A verse this many times longer or shorter than its Douay counterpart, against
# the usual ratio of the two printings, holds more or less than that verse.
LENGTH = math.exp(0.9)
WORD = re.compile(r"[a-z]+")


@functools.lru_cache(maxsize=1)
def mass_propers():
    loader = SourceFileLoader("_citation_numbering_mass_propers", str(ROOT / "tools/mass-propers"))
    module = module_from_spec(spec_from_loader(loader.name, loader))
    sys.modules[loader.name] = module
    loader.exec_module(module)
    return module


def words(text: str) -> collections.Counter:
    """A verse as a bag of stems, so `cometh` and `comes` are one word."""
    folded = unicodedata.normalize("NFD", text.lower().replace("æ", "ae"))
    folded = "".join(char for char in folded if not unicodedata.combining(char))
    stems = []
    for word in WORD.findall(folded):
        if len(word) > 4:
            word = re.sub("(eth|est|ed|es|s)$", "", word)
        stems.append(word[:5])
    return collections.Counter(stems)


class Witness:
    """One English Bible's verses as weighted bags of words."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.verses = _loci._edition_bible(name).verses
        self.chapters = _loci._edition_bible(name).chapters

    @functools.lru_cache(maxsize=None)
    def bag(self, point: tuple) -> collections.Counter:
        return words(self.verses[point])


@functools.lru_cache(maxsize=1)
def english() -> dict[str, Witness]:
    register = _loci._bible_register().EDITIONS
    return {
        reader.id: Witness(reader.id)
        for reader in _loci.edition_readers()
        if register[reader.id]["language"] == "en"
    }


@functools.lru_cache(maxsize=1)
def weights() -> dict[str, float]:
    """A rare word tells two verses apart; `and` does not."""
    seen: collections.Counter = collections.Counter()
    total = 0
    for witness in english().values():
        for point in witness.verses:
            total += 1
            seen.update(set(witness.bag(point)))
    return {word: math.log(total / count) for word, count in seen.items()}


def likeness(left: collections.Counter, right: collections.Counter) -> float:
    weight = weights()
    shared = sum(weight[word] * count for word, count in (left & right).items())
    whole = sum(weight[word] * count for word, count in (left + right).items())
    return 2 * shared / whole if whole else 0.0


@functools.lru_cache(maxsize=None)
def alike(here: Witness, point: tuple, there: Witness, other: tuple) -> float:
    return likeness(here.bag(point), there.bag(other))


def points(witness: Witness, token: str, loci: list[dict]) -> list[tuple]:
    out = []
    for locus in loci:
        book, chapter = locus.get("book") or token, locus["chapter"]
        bounds = witness.chapters.get((book, chapter))
        if bounds is None:
            continue
        first = locus.get("first") or bounds[0]
        last = locus.get("last") or bounds[1]
        out.extend(
            (book, chapter, verse) for verse in range(first, last + 1)
            if (book, chapter, verse) in witness.verses
        )
    return out


def around(witness: Witness, point: tuple) -> list[tuple]:
    """The verses shortly before and shortly after, across a chapter's edge."""
    found = []
    for step in (-1, 1):
        beside = point
        for _ in range(REACH):
            book, chapter, verse = beside
            beside = (book, chapter, verse + step)
            if beside not in witness.verses:
                bounds = witness.chapters.get((book, chapter + step))
                if bounds is None:
                    break
                beside = (book, chapter + step, bounds[0] if step > 0 else bounds[1])
            if beside not in witness.verses:
                break
            found.append(beside)
    return found


def edges(served: list[tuple]) -> list[tuple]:
    """The two outermost verses at each end of every unbroken run."""
    held = set(served)
    out = []
    for book, chapter, verse in served:
        near = [(book, chapter, verse + step) for step in (-2, -1, 1, 2)]
        if not all(point in held for point in near):
            out.append((book, chapter, verse))
    return out


def displaced(here: Witness, served: list[tuple], there: Witness, other: list[tuple]) -> list[tuple]:
    """Served verses of `here` whose words `there` prints just outside its own passage."""
    inside = set(other)
    beside = {point for edge in edges(other) for point in around(there, edge)} - inside
    found = []
    for point in edges(served):
        near = [(alike(here, point, there, each), each) for each in beside]
        value, each = max(near, default=(0.0, None))
        if value < FLOOR:
            continue
        best = max((alike(here, point, there, one) for one in inside), default=0.0)
        if value > best + MARGIN:
            found.append((point, each, round(best, 2), round(value, 2)))
    return found


def edition_loci(structure: dict, reader) -> list[dict] | None:
    own = (structure.get("edition_loci") or {}).get(reader.id)
    if own is not None:
        return own
    refused = structure.get("refused") or {}
    if reader.id in refused or reader.addressing in refused:
        return None
    return (structure.get("loci") or {}).get(reader.addressing)


def structures(calendar: str) -> dict[tuple[str, str], dict]:
    """Every distinct citation of one calendar, as `mass-propers` resolves it."""
    tool = mass_propers()
    document = tool.load_calendar(ROOT / "src/sources/calendars", calendar)
    source = document.get("psalm_numbering")
    rows = [
        (entry, numbering)
        for _, mass in tool.masses_of(document)
        for entry, numbering in tool.numbered_entries(mass, source)
    ]
    entries = [entry for entry, _ in rows]
    rulings = {
        target: _loci.Divergences(
            calendar, document, entries, tool._citations_tool(), target,
            numberings=tuple(each for each in tool.SYSTEMS if each != _loci.RESOLVED_IN),
        )
        for target in tool.SYSTEMS
    }
    tokens = tool.book_tokens()
    found: dict[tuple[str, str], dict] = {}
    for entry, numbering in rows:
        key = (str(entry["ref"]), str(numbering) if entry.get("book") == PSALMS else "")
        if key not in found:
            plain = {name: value for name, value in entry.items() if name != "reading_role"}
            found[key] = {
                **tool.citation_structure(plain, numbering, tokens, rulings),
                "chapters": sorted(_loci.chapters_touched(entry)),
            }
    return found


def spelled(point: tuple) -> str:
    return f"{point[0]} {point[1]}:{point[2]}"


def findings(calendar: str, resolved: dict | None = None) -> dict[tuple[str, str], str]:
    """(ref, edition) to the first place where its words part from the Douay's."""
    witnesses = english()
    readers = {reader.id: reader for reader in _loci.edition_readers() if reader.id in witnesses}
    out: dict[tuple[str, str], str] = {}
    for (ref, _), structure in (structures(calendar) if resolved is None else resolved).items():
        token = structure["token"]
        if token is None:
            continue
        served = {
            name: points(witnesses[name], token, loci)
            for name, reader in readers.items()
            if (loci := edition_loci(structure, reader))
        }
        anchor = next((name for name in REFERENCES if served.get(name)), None)
        if anchor is None:
            continue
        for name, here in served.items():
            if name == anchor or not here:
                continue
            parted = displaced(
                witnesses[anchor], served[anchor], witnesses[name], here
            )
            back = displaced(witnesses[name], here, witnesses[anchor], served[anchor])
            if parted:
                point, each, inside, outside = parted[0]
                out[(ref, name)] = (
                    f"{anchor} {spelled(point)} reads as {name} {spelled(each)}, "
                    f"outside its passage ({outside} against {inside})"
                )
            elif back:
                point, each, inside, outside = back[0]
                out[(ref, name)] = (
                    f"{name} {spelled(point)} reads as {anchor} {spelled(each)}, "
                    f"outside its passage ({outside} against {inside})"
                )
    return out


def chapter_drift(resolved: dict) -> dict[tuple[str, str], str]:
    """(chapter, edition) where a Latin or Spanish chapter is not the Douay's.

    A chapter whose departures an edition's alias table already records is left
    to that table.
    """
    register = _loci._bible_register().EDITIONS
    anchor = _loci._edition_bible(REFERENCES[0])
    readers = {reader.id: reader for reader in _loci.edition_readers()}
    cited = {
        (locus.get("book") or structure["token"], locus["chapter"])
        for structure in resolved.values() if structure["token"] not in (None, "Ps")
        for locus in edition_loci(structure, readers[REFERENCES[0]]) or []
    }
    out: dict[tuple[str, str], str] = {}
    for name, reader in readers.items():
        if register[name]["language"] == "en" or register[name]["numbering"] != "vulgate":
            continue
        bible = _loci._edition_bible(name)
        for chapter in sorted(cited - reader.chapters - readers[REFERENCES[0]].chapters):
            here = {point[2]: len(text) for point, text in bible.verses.items() if point[:2] == chapter}
            there = {point[2]: len(text) for point, text in anchor.verses.items() if point[:2] == chapter}
            place = f"{chapter[0]} {chapter[1]}"
            if sorted(here) != sorted(there):
                out[(place, name)] = (
                    f"{name} numbers {len(here)} verses in {place}, {REFERENCES[0]} {len(there)}"
                )
                continue
            usual = statistics.median(here[verse] / there[verse] for verse in here)
            odd = [
                verse for verse in sorted(here)
                if max(here[verse], there[verse]) > 50
                and not 1 / LENGTH < here[verse] / there[verse] / usual < LENGTH
            ]
            if odd:
                out[(place, name)] = (
                    f"{name} {place}:{odd[0]} is far from the length of the Douay's verse"
                )
    return out


def review(path: Path = REVIEW) -> dict:
    with path.open("rb") as handle:
        document = tomllib.load(handle)
    if document.get("schema") != REVIEW_SCHEMA:
        raise ValueError(f"{path}: schema must be {REVIEW_SCHEMA}")
    if unknown := set(document) - {"schema", "findings", "drift", "lectionary_seams", "seams_read"}:
        raise ValueError(f"{path}: unknown keys {sorted(unknown)}")
    for table, fields in (
        ("findings", {"calendars", "refs", "editions", "verdict", "reason"}),
        ("drift", {"chapter", "editions", "verdict", "reason"}),
        ("lectionary_seams", {"book", "chapter", "verses"}),
        ("seams_read", {"refs", "reason"}),
    ):
        for row in document.get(table, []):
            if set(row) != fields:
                raise ValueError(f"{path}: a {table} row needs exactly {sorted(fields)}: {row}")
            if any(value in ("", []) for value in row.values()):
                raise ValueError(f"{path}: a {table} row leaves a field empty: {row}")
            if "verdict" in row and row["verdict"] not in VERDICTS:
                raise ValueError(f"{path}: verdict must be one of {sorted(VERDICTS)}: {row}")
            if unknown := set(row.get("calendars", ())) - set(CALENDARS):
                raise ValueError(f"{path}: no calendar {sorted(unknown)}")
    return document


def answered(document: dict, calendar: str) -> dict[tuple[str, str], str]:
    named = {calendar, CARRIES.get(calendar)}
    return {
        (ref, edition): row["verdict"]
        for row in document.get("findings", []) if named & set(row["calendars"])
        for ref in row["refs"] for edition in row["editions"]
    }


def answered_drift(document: dict) -> dict[tuple[str, str], str]:
    return {
        (row["chapter"], edition): row["verdict"]
        for row in document.get("drift", []) for edition in row["editions"]
    }


def verses_reached(entry: dict, chapter: int) -> list[tuple[int, int]]:
    """The runs of verses a citation reaches in one chapter."""
    runs = []
    for span in entry.get("ranges") or []:
        begin = span["begin"]
        end = span.get("end") or begin
        if begin["chapter"] <= chapter <= end["chapter"]:
            runs.append((
                begin.get("verse") or 1 if begin["chapter"] == chapter else 1,
                end.get("verse") or 999 if end["chapter"] == chapter else 999,
            ))
    return runs


def unreviewed_seams(document: dict) -> list[str]:
    """Postconciliar citations at a displaced number that nobody has read."""
    tool = mass_propers()
    calendar = tool.load_calendar(ROOT / "src/sources/calendars", LECTIONARY_CALENDAR)
    declared = {
        (divergence["book"], ref)
        for divergence in calendar.get("citation_divergences") or []
        for ref in divergence["citations"]
    }
    read = {ref for row in document.get("seams_read", []) for ref in row["refs"]}
    seams: dict[str, list[tuple[int, int, int]]] = {}
    for row in document.get("lectionary_seams", []):
        low, _, high = row["verses"].partition("-")
        seams.setdefault(row["book"], []).append((row["chapter"], int(low), int(high or low)))
    out = set()
    for _, mass in tool.masses_of(calendar):
        for entry, _ in tool.numbered_entries(mass, None):
            book, ref = entry.get("book"), str(entry["ref"])
            if (book, ref) in declared or ref in read:
                continue
            for chapter, low, high in seams.get(str(book), ()):
                if any(first <= high and last >= low for first, last in verses_reached(entry, chapter)):
                    out.add(f"{ref}: reaches {book} {chapter}:{low}-{high}")
    return sorted(out)


def main() -> int:
    everything = "--all" in sys.argv[1:]
    asked = [word for word in sys.argv[1:] if word != "--all"] or list(CALENDARS)
    document = review()
    unanswered = 0
    for calendar in asked:
        resolved = structures(calendar)
        rows = [
            (key, message, answered(document, calendar).get(key))
            for key, message in sorted(findings(calendar, resolved).items())
        ] + [
            (key, message, answered_drift(document).get(key))
            for key, message in sorted(chapter_drift(resolved).items())
        ]
        for (subject, name), message, verdict in rows:
            unanswered += verdict is None
            if everything or verdict is None:
                print(f"{calendar}\t{subject}\t{name}\t{verdict or 'unanswered'}\t{message}")
    if LECTIONARY_CALENDAR in asked:
        for message in unreviewed_seams(document):
            unanswered += 1
            print(f"{LECTIONARY_CALENDAR}\t{message}")
    return 1 if unanswered else 0


if __name__ == "__main__":
    raise SystemExit(main())
