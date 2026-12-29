"""Which canonical verses each printed verse of an edition carries.

The Catena anchors commentary to the verses the Clementine Vulgate prints. The
page beside it prints an edition's own chapter under the edition's own numbers,
and the two agree only when somebody has shown that they do. This module is that
showing: for every canonical chapter and every offered edition it returns the
printed verses that make the chapter up, and for each of them the canonical
verses it carries, or nothing where no correspondence is established.

Four kinds of evidence place a verse, in this order, and nothing else does:

1. `COLLATIONS`, a table of chapters read side by side in the tracked texts. It
   is the same kind of record as `_psalter.DEPARTURES`: a person's or an agent's
   reading, written down, never computed at run time, and refused on load if it
   does not account for every verse on both sides.
2. The psalter, from `_psalter.departures` and the psalm concordance. Both an
   edition and the Clementine depart from the numbering that concordance uses,
   so a psalm verse is carried through it and out again.
3. The edition's own verse aliases.
4. Identity, where the edition prints exactly the verse numbers the canonical
   chapter has and none of the records above says otherwise. A first verse, a
   last verse and a count that agree are required; any one of them differing
   means the chapter needs a record, not a guess.

`CLAUSES` then adds, to verses placed by any of the four, the neighbouring
canonical verse whose words they also hold.

A chapter is shown when more than half of its canonical verses are placed by
that evidence, or when it belongs to a book whose chapters correspond and whose
verses do not (`CHAPTER_ONLY`). Every other chapter is refused. A printed verse
that is shown and not placed carries no canonical verse, and the page says so.
"""
from __future__ import annotations

from functools import lru_cache
from typing import Any, NamedTuple

import _canon
import _psalms
import _psalter

PSALMS = _psalms.PSALMS_TOKEN

_KJV = "king-james-version"
_RV = "revised-version-1895"
_WEB = "world-english-bible-catholic"
_ENGLISH = (_KJV, _RV, _WEB)
_DOUAY = "douay-rheims"
_DOUAY_1899 = "douay-rheims-american-1899"
_CPDV = "catholic-public-domain-version"
_TORRES = "torres-amat"

# Books these editions translate from the Greek (or, for Tobit and Judith, from
# a text the Vulgate does not follow). Their chapters open and close on the same
# matter as the Vulgate's, checked for all 81; their verses do not correspond and
# `guidance/versification.md` §7.3 records why no table of them is attempted. The
# chapter is shown and none of its verses is linked.
CHAPTER_ONLY: dict[str, tuple[str, ...]] = {
    edition: ("Tob", "Jdt", "Ecclus") for edition in _ENGLISH
}

# Chapters read side by side, `Book chapter: printed=canonical ...`.
#
#   7-9            printed 7-9 carry canonical 7-9, in step
#   9-10=8-9       printed 9-10 carry canonical 8-9, in step
#   31-32=31       two printed verses share one canonical verse
#   4=4-5          one printed verse carries two
#   9:1=39         a printed verse that stands in another chapter
#   SgThree.1:29   the same, in another book
#   32=?           printed, and nothing canonical corresponds
#   ?=23           canonical, and this edition does not print it
#   +              the runs that follow add to the edition's own verse aliases
#
# Equal lengths are read in step and unequal lengths as a shared run. Where a
# boundary moves by some words, the printed verse carries every canonical verse
# any of whose text it holds; a clause that crosses a chapter boundary is left
# with the chapter that holds the rest of its verse.
COLLATIONS: tuple[tuple[tuple[str, ...], str], ...] = (
    (_ENGLISH, """
        Gen 5: 1-30 31-32=31
        Gen 38: 1-26 27=27 28=27-28 29-30
        Gen 49: 1-31 32=? 33=32
        Gen 50: 1-21 22-23=22 24-26=23-25
        Ex 38: 1-24 25=? 26=25 27=26-27 28-31
        Ex 39: 1-16 17-18=17 19-20=18 21-27=19-25 28=26-27 29-37=28-36 38=37-38 39-43
        Ex 40: 1-12 13-15=13 16-38=14-36
        Lev 15: 1-18 19=19-20 20-21=21-22 22-23=23 24-33
        Lev 26: 1-44 45-46=45
        Num 11: 1-33 34-35=34
        Num 12: 1-15
        Num 13: 12:16=1 1-33=2-34
        Num 15: 1-10 11=11-12 12=? 13=13-14 14=13-14 15-16=15 17=16 18=17-18 19-41
        Num 16: 1-41 42=42-43 43-50
        Num 20: 1-27 28=28-29 29=30
        Num 27: 1-2 3-4=3 5-7=4-6 8=7-8 9-23
        Num 29: 1-39
        Num 30: 29:40=1 1-16=2-17
        Deut 6: 1-10 11=11-12 12-13=13 14-25
        Jos 4: 1-22 23=23-24 24=25
        Jos 5: 1-13 14=14-15 15=16
        Jos 21: 1-35 36-37=36 38-39=37 40-45=38-43
        Judg 5: 1-30 31=31-32
        Judg 21: 1-23 24-25=24
        1Kings 6: 1-3 4=4-5 5-21
        1Kings 20: 1-41 42=42-43
        1Kings 23: 1-28
        1Kings 24: 23:29=1 1-22=2-23
        3Kings 22: 1-42 43=43-44 44-53=45-54
        1Par 11: 1-32 33=32 34=33 35=34-35 36-45 46-47=46
        1Par 20: 1-6 7-8=7
        2Esd 3: 1-29 30-31=30 32=31
        2Esd 7: 1-42 43=43-44 44-46=45-47 47-48=48 49-73
        2Esd 12: 1-32 33-34=33 35-47=34-46
        Job 16: 1-3 4=4-5 5-22=6-23
        Job 39: 1-30 40:1-5=31-35
        Job 40: 6-24=1-19 41:1-9=20-28
        Job 41: 10-34=1-25
        Job 42: 1-15 16-17=16
        Ps 2: 1-11 12=12-13
        Ps 4: ?=1 1-4=2-5 5=6 6=6-7 7=7-8 8=9-10
        Ps 12: 13:1=1 13:2=2-3 13:3-4=4-5 13:5-6=6
        Ps 19: ?=1 20:1-4=2-5 20:5=6-7 20:6-9=7-10
        Ps 28: 29:1=1-2 29:2-11=2-11
        Ps 42: 43:1-5=1-5
        Ps 43: ?=1 44:1-20=2-21 44:21-22=22 44:23-26=23-26
        Ps 52: 53:1=1-2 53:2-3=3-4 53:4=5-6 53:5-6=6-7
        Ps 55: ?=1 56:1-9=2-10 56:10-11=11 56:12-13=12-13
        Ps 71: ?=1 72:1-2=2 72:3-20=3-20
        Ps 99: ?=1 100:1-2=2 100:3-5=3-5
        Ps 108: ?=1 109:1=2 109:2=2-3 109:3-15=3-15 109:16=16-17 109:17-18=18 109:19-31=19-31
        Ps 125: 126:1-6=1-6
        Ps 135: 136:1-26=1-26
        Ps 145: 146:1=1-2 146:2=2 146:3=2-3 146:4-5=4-5 146:6=6-7 146:7-10=7-10
        Ps 150: 1-6
        Eccles 4: 1-16 5:1=17
        Eccles 5: 2-20=1-19
        Eccles 6: 1-11
        Eccles 7: 6:12=1 1-29=2-30
        Cant 1: 1=? 2-17=1-16
        Cant 5: 1-16 6:1=17
        Cant 6: 2-13=1-12
        Wis 2: 1-23 24=24-25
        Wis 5: 1-13 ?=14 14-23=15-24
        Wis 6: ?=1 1-21=2-22 ?=23 22-25=24-27
        Wis 9: 1-18 ?=19
        Wis 11: 1-4 5=5-6 6-26=7-27
        Wis 17: 1-8 9-10=9 11-21=10-20
        Wis 19: 1-11 12-13=12 14-20=13-19 21-22=20
        Jer 37: 1-3 4-5=4 6-21=5-20
        Bar 3: 1-16 17=17-18 18-33 34=34-35 35-37=36-38
        Bar 6: 1=? 2-39=1-38 40=39-40 41-42=40-41 43=42-43 44-49 50-51=50 52-73=51-72
        Ezech 2: 1-8 9-10=9
        Dan 3: + SgThree.1:29-30=52
        Os 2: 1-22 23=23-24
        Os 6: 1=1-2 2-3=3 4-11
        Amos 6: 1-9 10=10-11 11-14=12-15
        Jon 1: 1-16
        Jon 2: 1:17=1 1-10=2-11
        Mich 5: 1-10 11-12=11 13-15=12-14
        Agg 1: 1-14
        Agg 2: 1:15=1 1-23=2-24
        1Mach 1: 1-2 3=3-4 4=4-5 5-19=6-20 20=21-22 21-22=23 23-29=24-30 30=31-32 31-44=33-46 45=47-48 46-47=49-50 48-49=51 50=52 51=53-54 52-62=55-65 63=65-66 64=67
        1Mach 12: 1-52 53=53-54
        1Mach 13: 1-51 52=52-53 53=54
        2Mach 2: 1-17 18=18-19 19-32=20-33
        2Mach 12: 1-44 45=45-46
        2Mach 15: 1-35 36=36-37 37-39=38-40
        Matt 5: 1-3 4=5 5=4 6-48
        Matt 17: 1-13 14-15=14 16-27=15-26
        Mark 4: 1-39 40-41=40
        Mark 8: 1-38 9:1=39
        Mark 9: 2-50=1-49
        Luke 9: 1-41 42=42-43 43-44=44 45-62
        Luke 17: 1-34 35-36=35 37=36-37
        John 6: 1-50 51=51-52 52-71=53-72
        John 11: 1-55 56-57=56
        Acts 7: 1-54 55-56=55 57-60=56-59
        Acts 8: 1-6 7=7-8 8-9=9 10-40
        Acts 9: 1-5 6=6-7 7-43
        Acts 14: 1-5 6-7=6 8-28=7-27
        Acts 19: 1-39 40-41=40
        2Cor 1: 1-22 23-24=23
        2Cor 13: 1-11 12-13=12 14=13
        Phil 1: 1-15 16=17 17=16 18-30
        2Tim 4: 1-8 9=8 10=9-10 11-22
        James 4: 1-13 14=14-15 15-17
        Apoc 12: 1-17 ?=18
        Apoc 13: 1-18
        Apoc 20: 1-6 7-8=7 9=8-9 10=9-10 11-15
    """),
    ((_KJV, _RV), """
        Esth 15: + EsthGr.15:11-12=15
    """),
    # The Revised Version and the World English Bible leave out the number of a
    # verse their text does not carry, and keep every other number.
    ((_RV,), """
        Matt 17: 1-13 14-15=14 16-20=15-19 ?=20 22-27=21-26
        Matt 18: 1-10 ?=11 12-35
        Matt 23: 1-13 ?=14 15-39
        Mark 7: 1-15 ?=16 17-37
        Mark 9: 2-43=1-42 ?=43 45=44 ?=45 47-50=46-49
        Mark 11: 1-25 ?=26 27-33
        Mark 15: 1-27 ?=28 29-47
        Luke 23: 1-16 ?=17 18-56
        John 5: 1-3 ?=4 5-47
        Acts 28: 1-28 ?=29 30-31
        Rom 16: 1-23 ?=24 25-27
        Phil 1: 1-30
        1John 5: 1-5 6-7=6 ?=7 8-21
    """),
    ((_RV, _WEB), """
        Luke 17: 1-35 37=36-37
        Acts 8: 1-6 7=7-8 8-9=9 10-36 ?=37 38-40
        Acts 9: 1-5 ?=6 6-7=7 8-43
        Acts 15: 1-33 ?=34 35-41
        Acts 24: 1-6 ?=7 8-27
    """),
    ((_WEB,), """
        Dan 3: + 52-53=52
        Matt 23: 1-12 13=14 14=13 15-39
    """),
    ((_DOUAY, _DOUAY_1899), """
        Tob 7: 1-2 3-4=3 5-6=4-5 7=6-7 8-20
        Jdt 4: 1-4 5=5-6 6-16=7-17
        Ecclus 29: 1-15 16=16-17 17-34=18-35
        Is 45: 1-22 23-24=23 25-26=24-25
        Is 46: 1-10 11=11-12 12=13
        1Thess 4: 1-10 11=11-12 12-17=13-18
        2Thess 2: 1-9 10=10-11 11-16=12-17
    """),
    ((_DOUAY_1899,), """
        Gen 5: 1-30 31-32=31
        John 11: 1-55 56-57=56
        2Cor 1: 1-22 23-24=23
    """),
    ((_CPDV,), """
        2Kings 13: 1-37 38=38-39
        Tob 7: 1-2 3-4=3 5-6=4-5 7=6-7 8-20
        Cant 1: 1=1 2=1-2 3=2-3 4-7=3 8=4 9-10=5 11-21=6-16
        Cant 2: 1-8 9-10=9 11-12=10 13-17=11-15 18=16-17 19=17
        Cant 5: 1-2=1 3-4=2 5-19=3-17
        Cant 7: 1-2=1 3-14=2-13
        Cant 8: 1-4 5-6=5 7-15=6-14
        Ecclus 29: 1-15 16=16-17 17-34=18-35
        Is 45: 1-22 23-24=23 25-26=24-25
        John 11: 1-55 56-57=56
        2Cor 1: 1-22 23-24=23
        2Thess 2: 1-9 10=10-11 11-16=12-17
    """),
    ((_TORRES,), """
        Is 45: 1-22 23-24=23 25-26=24-25
        Hab 3: ?=1 1-2=2 3-5 6=5-6 7-19
        1Thess 4: 1-10 11=11-12 12-17=13-18
        2Thess 2: 1-9 10=10-11 11-16=12-17
    """),
)

# Verses that also hold a clause of the verse beside their own, `chapter: own+other`
# in canonical numbers. The numbers agree, so nothing else would record it: King
# James John 12:24 ends with the words the Vulgate opens 12:25 with, and the
# commentary on those words belongs beside them. Found by comparing the wording of
# neighbouring verses and then read; a move of a word or two is not listed.
CLAUSES: tuple[tuple[tuple[str, ...], str], ...] = (
    (_ENGLISH, """
        Gen 21: 32+33
        Gen 25: 26+25
        Ex 37: 2+1
        Lev 25: 15+14
        Lev 26: 4+3
        Num 14: 2+3
        Num 20: 23+22
        Num 30: 5+4
        Deut 1: 9+10
        Deut 2: 4+5
        Jos 1: 11+10
        Jos 12: 5+4
        Jos 20: 2+1
        Judg 7: 22+23
        Judg 20: 4+3
        1Kings 3: 8+9
        1Kings 20: 21+22
        2Kings 23: 9+10
        3Kings 8: 42+41
        3Kings 18: 33+34
        3Kings 20: 9+10
        4Kings 6: 28+27
        2Par 14: 3+2
        2Par 23: 4+5
        Ps 3: 8+7
        Ps 5: 5+6 6+7 10+11
        Ps 8: 7+8
        Ps 14: 2+3
        Ps 72: 22+23 23+24
        Ps 77: 55+54 71+70
        Ps 83: 12+13
        Ps 89: 5+6
        Ps 138: 2+3 4+5
        Ps 148: 13+14
        Prov 25: 7+8
        Wis 2: 4+3
        Wis 4: 15+14 18+19
        Wis 7: 2+1 22+21
        Wis 16: 5+6
        Wis 17: 16+17
        Is 9: 21+20
        Bar 2: 23+22
        Bar 3: 10+11
        Bar 4: 15+16
        Bar 6: 11+12 16+15
        Ezech 22: 2+3
        Ezech 28: 12+11
        Amos 5: 2+1
        1Mach 1: 37+36
        1Mach 5: 22+21 48+47 61+60
        1Mach 10: 77+78
        1Mach 11: 47+48 69+70
        1Mach 14: 20+19 27+26 29+28 38+39
        2Mach 3: 24+23
        2Mach 11: 7+8
        2Mach 13: 10+11
        2Mach 14: 45+46
        Luke 1: 33+32
        Luke 4: 18+19
        John 10: 41+42
        John 12: 24+25
        Acts 3: 19+20
        Acts 4: 6+5
        Acts 13: 39+38
        Acts 24: 18+19
        1Thess 1: 3+2
        1Thess 2: 6+7
        Heb 9: 10+9
    """),
    ((_KJV,), """
        Rom 1: 3+4
    """),
    ((_RV,), """
        Acts 15: 18+17
    """),
    ((_DOUAY, _DOUAY_1899), """
        Lev 6: 22+21
        Num 4: 5+4
        Jdt 1: 2+3
        Ps 37: 13+12
        Matt 2: 14+15
    """),
    ((_RV, _WEB), """
        Acts 13: 19+20
    """),
    ((_WEB,), """
        1Mach 8: 7+8
        2Mach 1: 9+10
    """),
)


class AlignmentError(RuntimeError):
    """A recorded correspondence does not describe the tracked texts."""


class Printed(NamedTuple):
    """One printed verse, addressed as the edition's own chapter file is."""

    book: str
    chapter: int
    verse: int


class Placed(NamedTuple):
    """One canonical chapter in one edition.

    `verses` is every printed verse shown for the chapter, in reading order, with
    the canonical verses it carries; an empty tuple is a verse that is shown and
    not linked. `loci` is the same verses as the runs the citation picker reads.
    `refused` is the maintainer's reason and is empty when the chapter is shown.
    """

    verses: tuple[tuple[Printed, tuple[int, ...]], ...]
    loci: tuple[dict[str, Any], ...] = ()
    refused: str = ""


Pairs = dict[Printed, tuple[int, ...]]


def _span(text: str) -> tuple[int, ...]:
    first, _, last = text.partition("-")
    return tuple(range(int(first), int(last or first) + 1))


def _runs(token: str, chapter: int, text: str) -> tuple[Pairs, set[int], bool]:
    """One collation: printed verse to canonical verses, what is not printed, and
    whether the record adds to the edition's aliases instead of replacing them."""
    pairs: Pairs = {}
    unprinted: set[int] = set()
    adds = False
    for item in text.split():
        if item == "+":
            adds = True
            continue
        printed, _, canonical = item.partition("=")
        canonical = canonical or printed
        if printed == "?":
            unprinted.update(_span(canonical))
            continue
        place, _, numbers = printed.rpartition(":")
        book, _, number = place.rpartition(".")
        native = [Printed(book or token, int(number or chapter), verse) for verse in _span(numbers)]
        carried = () if canonical == "?" else _span(canonical)
        in_step = len(native) == len(carried)
        for offset, verse in enumerate(native):
            if verse in pairs:
                raise AlignmentError(f"{token} {chapter}: {verse} is collated twice")
            pairs[verse] = (carried[offset],) if in_step else carried
    return pairs, unprinted, adds


@lru_cache(maxsize=None)
def _collated(edition: str) -> dict[tuple[str, int], tuple[Pairs, set[int], bool]]:
    """Every collation recorded for an edition; a later group replaces an earlier."""
    found = {}
    for editions, table in COLLATIONS:
        if edition not in editions:
            continue
        for line in filter(None, map(str.strip, table.splitlines())):
            place, _, runs = line.partition(":")
            token, chapter = place.split()
            found[(token, int(chapter))] = _runs(token, int(chapter), runs)
    return found


@lru_cache(maxsize=None)
def _clauses(edition: str) -> dict[tuple[str, int], tuple[tuple[int, int], ...]]:
    found: dict[tuple[str, int], tuple[tuple[int, int], ...]] = {}
    for editions, table in CLAUSES:
        for line in filter(None, map(str.strip, table.splitlines() if edition in editions else ())):
            place, _, rows = line.partition(":")
            token, chapter = place.split()
            key = (token, int(chapter))
            found[key] = (*found.get(key, ()), *(
                tuple(map(int, row.split("+"))) for row in rows.split()))
    return found


# ------------------------------------------------------------------- psalter


def _psalter_rows(edition: str, psalm: int) -> tuple[tuple[Any, ...], ...]:
    numbering = _psalter.EDITIONS[edition][0]
    return tuple(
        (row.relation, row.cited, row.printed)
        for row in _psalter.departures(edition, numbering)
        if row.psalm == psalm
    )


def _system_verses(edition: str, psalm: int, numbers: tuple[int, ...]) -> dict[int, tuple[int, ...]]:
    """The concordance verses each printed verse of a Vulgate-numbered psalm holds."""
    rows = _psalter_rows(edition, psalm)
    if not rows:
        held = {verse: (verse,) for verse in numbers}
        if edition == _psalter.WITNESS_EDITION:
            # The concordance restores the verses its own witness runs together.
            low, high = _psalter.system_extent(psalm)
            for verse in range(low, high + 1):
                if verse not in held and verse - 1 in held:
                    held[verse - 1] += (verse,)
        return held
    held: dict[int, tuple[int, ...]] = {}
    for index, (relation, cited, printed) in enumerate(rows):
        if relation == _psalter.DISPLACED:
            # Divided between the printed verses on either side, by definition.
            for neighbour, end in ((index - 1, -1), (index + 1, 0)):
                if 0 <= neighbour < len(rows) and rows[neighbour][2]:
                    verse = rows[neighbour][2][end]
                    held[verse] = tuple(sorted({*held.get(verse, ()), *_span("-".join(map(str, cited)))}))
        elif printed is not None and cited is not None:
            native, system = (tuple(range(run[0], run[1] + 1)) for run in (printed, cited))
            for offset, verse in enumerate(native):
                own = (system[offset],) if len(native) == len(system) else system
                held[verse] = tuple(sorted({*held.get(verse, ()), *own}))
        elif printed is not None:
            for verse in range(printed[0], printed[1] + 1):
                held.setdefault(verse, ())
    return held


def _psalm(edition: str, addressing: str, psalm: int, canonical: tuple[int, ...], numbers) -> Pairs:
    """One canonical psalm, carried through the concordance and out again."""
    canon = _canon.CANONICAL_BIBLE
    numbering, titles = _psalms.ADDRESSINGS[addressing]
    if numbering == "vulgate":
        printed = numbers(PSALMS, psalm)
        known = edition in _psalter.EDITIONS
        alike = not known or _psalter_rows(edition, psalm) == _psalter_rows(canon, psalm)
        if alike and printed == canonical:
            return {Printed(PSALMS, psalm, verse): (verse,) for verse in printed}
        if not known:
            return {}
    reached: dict[int, tuple[int, ...]] = {}
    for verse, held in _system_verses(canon, psalm, canonical).items():
        for system in held:
            reached[system] = tuple(sorted({*reached.get(system, ()), verse}))
    pairs: Pairs = {}
    if numbering == "vulgate":
        native = _system_verses(edition, psalm, printed)
        divided = [system for held in native.values() for system in held]
        for verse, held in native.items():
            # A verse both printings divide, and not alike, says nothing about
            # which part of one stands in which part of the other.
            pairs[Printed(PSALMS, psalm, verse)] = tuple(sorted({
                v for system in held for v in reached.get(system, ())
                if divided.count(system) == 1 or len(reached[system]) == 1
            }))
        return pairs
    for system, held in sorted(reached.items()):
        chapter, verse, _ = _psalms.convert_point(psalm, system, "vulgate", numbering)
        if titles == _psalms.TITLES_UNNUMBERED:
            verse, _ = _psalms.english_verse(chapter, verse)
        if verse is not None and verse in numbers(PSALMS, chapter):
            place = Printed(PSALMS, chapter, verse)
            pairs[place] = tuple(sorted({*pairs.get(place, ()), *held}))
    return pairs


def places_psalm(edition: str, psalm: int) -> bool:
    """Whether a psalm the concordance calls displaced is placed in this edition.

    A Vulgate-numbered psalter registered in `_psalter` is: its verse structure is
    checked there against the numbering the canonical psalm is read through. Any
    other needs the psalm collated.
    """
    numbering = _psalter.EDITIONS.get(edition, ("", ""))[0]
    return numbering == "vulgate" or (PSALMS, psalm) in _collated(edition)


# --------------------------------------------------------------- every chapter


def _aliased(token: str, chapter: int, canonical: tuple[int, ...], reader: Any, numbers) -> Pairs | None:
    """The chapter by the edition's own aliases, or None if they do not touch it."""
    if (token, chapter) not in reader.chapters:
        return None
    pairs: Pairs = {}
    touched = False
    for verse in canonical:
        known = reader.carried.get((token, chapter, verse))
        if known is None:
            place = Printed(token, chapter, verse)
        else:
            touched = True
            if known[0] is None:
                continue
            place = Printed(*known[0])
        if place.verse in numbers(place.book, place.chapter):
            pairs[place] = (*pairs.get(place, ()), verse)
    return pairs if touched else None


def _printed_numbers(bible: Any):
    """The verse numbers an edition prints, by book and chapter."""

    @lru_cache(maxsize=None)
    def numbers(token: str, chapter: int) -> tuple[int, ...]:
        low, high = bible.chapters.get((token, chapter), (1, 0))
        return tuple(v for v in range(low, high + 1) if (token, chapter, v) in bible.verses)

    return numbers


def _ordered(pairs: Pairs) -> list[Printed]:
    """Canonical order, with each unbroken stretch of a chapter in its own order.

    An edition that prints two verses the other way about is still read as it is
    printed; only a change of chapter follows the canonical sequence.
    """
    order: list[Printed] = []
    stretch: list[Printed] = []
    for place in sorted(pairs, key=lambda one: (pairs[one][0], one)):
        if stretch and stretch[-1][:2] != place[:2]:
            order.extend(sorted(stretch))
            stretch = []
        stretch.append(place)
    return order + sorted(stretch)


def book(token: str, canonical: dict[int, tuple[int, ...]], reader: Any, bible: Any) -> dict[int, Placed]:
    """Every canonical chapter of one book, as one edition prints it."""
    edition = reader.id
    numbers = _printed_numbers(bible)
    collated = _collated(edition)
    chapter_only = token in CHAPTER_ONLY.get(edition, ())
    placed: dict[int, Pairs] = {}
    spare: dict[int, set[Printed]] = {}
    refused: dict[int, str] = {}
    unresolved: list[int] = []
    for chapter, verses in canonical.items():
        record = collated.get((token, chapter))
        pairs = None
        if chapter_only:
            pairs = {}
        elif edition == _canon.CANONICAL_BIBLE:
            pairs = {Printed(token, chapter, verse): (verse,) for verse in verses}
        elif record and not record[2]:
            pairs = {place: carried for place, carried in record[0].items() if carried}
            spare[chapter] = {place for place, carried in record[0].items() if not carried}
            _check(edition, token, chapter, verses, record, numbers)
        elif token == PSALMS:
            found = _psalm(edition, reader.addressing, chapter, verses, numbers)
            pairs = {place: carried for place, carried in found.items() if carried}
        else:
            pairs = _aliased(token, chapter, verses, reader, numbers)
            if record and pairs is not None:
                pairs.update(record[0])
        if pairs is None:
            unresolved.append(chapter)
        else:
            placed[chapter] = pairs
    claimed = {place for pairs in placed.values() for place in pairs}
    for chapter in unresolved:
        # Identity, by first verse, last verse and count. Numbers another
        # canonical chapter is recorded as holding are not this chapter's.
        verses, printed = canonical[chapter], numbers(token, chapter)
        own = tuple(v for v in printed if Printed(token, chapter, v) not in claimed)
        if own == verses:
            placed[chapter] = {Printed(token, chapter, verse): (verse,) for verse in verses}
        else:
            placed[chapter] = {}
            extent = f"{printed[0]}-{printed[-1]}" if printed else "nothing"
            refused[chapter] = (
                f"canonical {token} {chapter} spans {verses[0]}-{verses[-1]}, but this edition "
                f"prints {extent}; no chapter correspondence is recorded in its verse aliases"
            )
    for (named, chapter), rows in _clauses(edition).items():
        # A test canon may hold fewer chapters than the record speaks of.
        if named != token or chapter not in placed:
            continue
        pairs, before = placed[chapter], dict(placed[chapter])
        for own, other in rows:
            holders = [place for place, carried in before.items() if own in carried]
            if len(holders) != 1 or abs(own - other) != 1 or other not in canonical[chapter]:
                raise AlignmentError(f"{edition}: {token} {chapter}:{own} cannot also hold verse {other}")
            pairs[holders[0]] = tuple(sorted({*pairs[holders[0]], other}))
    owner: dict[Printed, int] = {}
    for chapter, pairs in placed.items():
        for place in pairs:
            if owner.setdefault(place, chapter) != chapter:
                raise AlignmentError(
                    f"{edition}: {place} is placed in both {token} {owner[place]} and {token} {chapter}"
                )
    result: dict[int, Placed] = {}
    for chapter, verses in canonical.items():
        pairs = placed[chapter]
        if chapter_only:
            whole = tuple((Printed(token, chapter, verse), ()) for verse in numbers(token, chapter))
            result[chapter] = Placed(whole, _loci(token, whole, numbers))
            continue
        reached = {verse for carried in pairs.values() for verse in carried}
        if not refused.get(chapter) and 2 * len(reached) <= len(verses):
            refused[chapter] = (
                f"{len(reached)} of the {len(verses)} verses of canonical {token} {chapter} are "
                "placed in this edition; the rest are recorded as absent or as not established"
            )
        if refused.get(chapter):
            result[chapter] = Placed((), (), refused[chapter])
            continue
        # A printed verse nothing claims is shown with the verse it follows, or
        # with the one it precedes at the head of a chapter, and is not linked.
        shown = _ordered(pairs)
        for native in dict.fromkeys(place[:2] for place in shown):
            before = None
            for verse in numbers(*native):
                place = Printed(*native, verse)
                if place in owner:
                    before = place
                    continue
                if before is None:
                    after = next((p for v in numbers(*native)
                                  if (p := Printed(*native, v)) in owner), None)
                    if after is not None and owner[after] == chapter:
                        shown.insert(shown.index(after), place)
                elif owner[before] == chapter:
                    shown.insert(shown.index(before) + 1, place)
                    before = place
                    owner[place] = chapter
        extra = {place for place in shown if place not in pairs}
        if chapter in spare and extra != spare[chapter]:
            raise AlignmentError(
                f"{edition}: {token} {chapter} leaves {sorted(extra ^ spare[chapter])} unaccounted for"
            )
        held = tuple((place, pairs.get(place, ())) for place in shown)
        result[chapter] = Placed(held, _loci(token, held, numbers))
    return result


def _check(edition: str, token: str, chapter: int, verses: tuple[int, ...], record, numbers) -> None:
    """Refuse a collation that does not account for the chapter it describes."""
    pairs, unprinted, _ = record
    missing = [place for place in pairs if place.verse not in numbers(place.book, place.chapter)]
    if missing:
        raise AlignmentError(f"{edition}: {token} {chapter} names {missing}, which is not printed")
    reached = {verse for carried in pairs.values() for verse in carried}
    if reached & unprinted or reached | unprinted != set(verses):
        raise AlignmentError(
            f"{edition}: {token} {chapter} accounts for canonical verses "
            f"{sorted(reached | unprinted)}, and the chapter has {verses[0]}-{verses[-1]}"
        )


# --------------------------------------------------------------------- output


def _loci(token: str, verses, numbers) -> tuple[dict[str, Any], ...]:
    """The printed runs to show, in the grammar the citation picker reads.

    A psalm end that is the end of the printed psalm stays open, which is how the
    rest of the pipeline says *the whole psalm*.
    """
    found: list[dict[str, Any]] = []
    for place, _ in verses:
        last = found[-1] if found else None
        if (last and (last.get("book") or token, last["chapter"]) == place[:2]
                and place.verse == last["last"] + 1):
            last["last"] = place.verse
        else:
            found.append({**({"book": place.book} if place.book != token else {}),
                          "chapter": place.chapter, "first": place.verse, "last": place.verse})
    if token == PSALMS:
        for row in found:
            printed = numbers(token, row["chapter"])
            row["first"] = None if row["first"] == printed[0] else row["first"]
            row["last"] = None if row["last"] == printed[-1] else row["last"]
    return tuple(found)


IDENTITY = "identity"


def links(token: str, chapter: int, placed: Placed, canonical: tuple[int, ...]) -> str | list[dict[str, Any]]:
    """`identity`, or the runs that carry canonical verses.

    A run whose two lengths agree is in step; otherwise each of its printed verses
    carries every canonical verse named. A printed verse in no run is not linked.
    """
    if placed.verses == tuple((Printed(token, chapter, verse), (verse,)) for verse in canonical):
        return IDENTITY
    found: list[dict[str, Any]] = []
    for place, carried in placed.verses:
        if not carried:
            continue
        if carried != tuple(range(carried[0], carried[-1] + 1)):
            raise AlignmentError(f"{place} carries canonical verses that do not adjoin: {carried}")
        last = found[-1] if found else None
        if last and (last.get("book") or token, last["chapter"], last["last"] + 1) == place:
            first, end = last["canonical"]
            stepping = end - first == last["last"] - last["first"]
            if stepping and carried == (end + 1,):
                last["last"], last["canonical"] = place.verse, [first, end + 1]
                continue
            if carried == (first,) and end == first:
                last["last"] = place.verse
                continue
        found.append({**({"book": place.book} if place.book != token else {}),
                      "chapter": place.chapter, "first": place.verse, "last": place.verse,
                      "canonical": [carried[0], carried[-1]]})
    return found
