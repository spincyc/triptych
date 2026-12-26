"""What a Missal's printed alternatives become on one day, or in one Mass.

A Missal leaves small alternatives to the priest's eye: the Alleluia of
Eastertide in brackets, N. for the name of the saint, "(Martyrem tuum atque)"
for a Pope who was a martyr, "solemnitatem (commemorationem)". The held texts
keep them all, word for word. This module marks the places beside the words,
for `mass-propers structure`, and a reader says them:

`conditional_spans`, on a chant, are pieces of its text in the order they stand.
    `said` or `unsaid` names the days, counted from Easter. On a day the piece is
    said, `as` stands in its place, or the piece itself where there is no `as`;
    on the others `close`, the stop the words before it then need, or nothing. A
    piece that names no days is always read `as` stated. `cue` says that the book
    prints only the first words of what is said there.
`heading` is the plain name of a part whose printed name tells it from others.
`said_words`, on a prayer, are replacements by UTF-16 offset. `said` stands in
    place of the marked words. A row with `commemorated` depends on whether the
    Mass is said or only commemorated: it is left as printed where that is not
    known. Prayers are marked and not rewritten because their printed endings
    are checked against the exact text.

A place this module cannot settle is left as the book prints it.
"""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path

import _calendars

FILE = "saint-names.yaml"  # beside the calendars, which share it
SCHEMA = "triptych-saint-names/v1"
SAID_WORDS = "said_words"
SPANS = "conditional_spans"
HEADING = "heading"
DIRECTION = "direction"
CASES = ("nom", "gen", "acc", "abl")
PRAYERS = ("Collect", "Secret", "Postcommunion")

# Eastertide: from the Mass of the Easter Vigil to the Saturday after Pentecost.
# Rubricae generales 1960, 76 (1962 PDF 14); Bonn PDF 511, after the Mass of that
# Saturday: "Post Missam exspirat Tempus Paschale". The later Missal ends it on
# Pentecost Sunday (Universal Norms on the Liturgical Year 22).
EASTERTIDE = {
    "roman-1962": {"anchor": "easter", "from": -1, "to": 55},
    "roman-pre-1955": {"anchor": "easter", "from": -1, "to": 55},
    "postconciliar": {"anchor": "easter", "from": -1, "to": 49},
}
_PASCHAL_NAME = " (Tempore paschali)"

_PLAIN_BEFORE_PSALM = re.compile(rf"(?i)(?P<stop>[,.])\s+{_calendars.ALLELUIAS}\.(?=\s+(?:Ps|V)\.)")
# "Ps. 64, 2–3." heads the verse in some printings and is no part of the chant.
_PSALM = re.compile(r"(?<=\s)Ps\.\s+(?:\d+(?:[,:]\s*\d+(?:[–-]\d+)?)?\.?\s+)?(?=[^\W\d_])")


def folded(text: str) -> str:
    """The words without accents and ligatures, as the 1962 records write them."""
    for old, new in (("ǽ", "ae"), ("æ", "ae"), ("Ǽ", "Ae"), ("Æ", "Ae"), ("œ", "oe"), ("Œ", "Oe")):
        text = text.replace(old, new)
    return "".join(one for one in unicodedata.normalize("NFD", text) if not unicodedata.combining(one))


def _utf16(text: str, at: int) -> int:
    return len(text[:at].encode("utf-16-le")) // 2


# ------------------------------------------------------------------ chants


def _paschal_span(found: re.Match, days: dict | None) -> dict:
    return {**_calendars.bracketed_alleluia_span(found), **({"said": days} if days else {})}


def _closes(text: str) -> bool:
    try:
        _calendars.closing_alleluia_span(text)
    except ValueError:
        return False
    return True


# The books print the Gloria Patri of an Introit by its first words only. These
# are the held words: the Introit of the First Sunday of Advent in the English
# hand missal, and the Latin of the Order of Mass (`oblatio/gloria-patri`).
GLORIA_PATRI = {
    "en": "Glory be to the Father, and to the Son, and to the Holy Ghost. "
          "As it was in the beginning, is now, and ever shall be, world without end. Amen.",
    "la": "Gloria Patri, et Filio, et Spiritui Sancto. "
          "Sicut erat in principio, et nunc, et semper: et in saecula saeculorum. Amen.",
}
_GLORIA_PATRI_CUE = re.compile(r"(?P<sign>[℣V]\.)\s+(?:Glory(?:\s+be)?(?:\s+to\s+[Tt]he\s+Father)?|Gl[oó]ria\s+Patri)\.\s*$")


def _gloria_patri_span(text: str, lang: str) -> list[dict]:
    """An Introit's closing "V. Glory.", with the whole of what is said there."""
    cue = _GLORIA_PATRI_CUE.search(text)
    said = GLORIA_PATRI.get(lang)
    return [{"text": cue.group().rstrip(), "as": f"{cue['sign']} {said}", "cue": "gloria-patri"}] if cue and said else []


def _following_spans(text: str, latin: str | None, days: dict) -> list[dict]:
    """A translation's Alleluias, said on the days the Latin beside it says them.

    An English book may print one without the bracket the Latin has, or with a
    bracket where the Latin says it all year. It is the same Alleluia.
    """
    own = list(_calendars.BRACKETED_ALLELUIA.finditer(text))
    if latin is None:
        return [_paschal_span(one, days) for one in own]
    printed = list(_calendars.BRACKETED_ALLELUIA.finditer(latin))
    if own:
        always = not printed and _closes(latin)
        return [_paschal_span(one, None if always else days) for one in own]
    if not printed:
        return []
    if not latin[printed[-1].end():].strip():
        if not _closes(text):
            return []
        row = _calendars.closing_alleluia_span(text)
        return [{**row, "as": row["text"], "said": days}]
    return [{"text": one.group(), "as": one.group(), "close": "." if one["stop"] == "," else one["stop"], "said": days}
            for one in _PLAIN_BEFORE_PSALM.finditer(text)]


def _psalm_spans(text: str) -> list[dict]:
    return [{"text": one.group(), "as": ""} for one in _PSALM.finditer(text)]


def state_chant_words(proper: dict, calendar: str) -> dict:
    """Mark a chant's seasonal Alleluias, printed psalm labels and Gloria Patri, in every language."""
    days, latin = EASTERTIDE.get(calendar), proper.get("text") or None
    if not days:
        return proper

    introit = re.match(r"Introit\b", str(proper.get("name") or ""))

    def marked(side: dict, rows: list[dict]) -> dict:
        held = side.get(SPANS) or []
        text = side.get("text") or ""
        if introit and not side.get("text_structure"):
            rows = rows + _gloria_patri_span(text, "la" if side is proper else str(side.get("lang") or ""))
        # A book's own direction for this text already states its days.
        rows = [row for row in rows if not any(one["text"] == row["text"] for one in held)] + _psalm_spans(text)
        if not rows:
            return side
        structure = side.get("text_structure")
        if structure:
            # The same bracket may be recorded as a rubric. The span says when it is said.
            left = [one for one in structure.get("actions") or [] if not any(one["text"] in row["text"] for row in rows)]
            if left or structure.get("stanzas"):
                raise ValueError(f"{proper.get('name')}: a text with recorded stanzas or actions cannot change its words")
            side = {key: value for key, value in side.items() if key != "text_structure"}
        for row in rows:
            if text.count(row["text"]) != 1 and not text.endswith(row["text"]):
                raise ValueError(f"{proper.get('name')}: {row['text']!r} does not stand once in its text")
        return {**side, SPANS: held + rows}

    own = [_paschal_span(one, days) for one in _calendars.BRACKETED_ALLELUIA.finditer(latin or "")]
    result = marked(proper, own) if latin else proper
    sides = proper.get("translations") or []
    told = [marked(one, _following_spans(one["text"], latin, days)) if one.get("text") else one for one in sides]
    if any(new is not old for new, old in zip(told, sides)):
        result = {**result, "translations": told}
    return result


def heading_of(name: str, calendar: str, *, borrowed: bool, alone: bool) -> dict | None:
    """The part's plain name, where the rest of its printed name says nothing on this day.

    "Secret (Pro Martyre tantum)" tells two prayers of a Common apart. The Mass
    that takes one of them has one Secret. "Alleluia (Tempore paschali)" is the
    Alleluia of the days that `said` names.
    """
    plain = name.split(" (", 1)[0]
    if name == plain + _PASCHAL_NAME and calendar in EASTERTIDE:
        return {"text": plain, "said": EASTERTIDE[calendar]}
    return {"text": plain} if borrowed and alone and name != plain else None


# ----------------------------------------------------------------- prayers

_NAME = re.compile(r"\bN\b\.?(?:(?:,?\s+(?:et|and)|,)\s+N\b\.?)*")
_NUMBER = re.compile(r"\s+\((?:intercedentibus beatis N\. et N\.|through the intercession of blessed N\. and N\.)\)")
_MARTYR = re.compile(r"\s+\((Mart\w+\s+tu\w+\s+atque|(?:Thy|your) Martyrs? and)\)")
_DOCTOR = re.compile(r"\b(bishop|Pontiff) \(or ([Cc]onfessor)\)")
# "the blessed abbot N., protect us": the comma belongs to the N., not to a name.
_ABBOT = re.compile(r"(?<=\babbot )N\.,(?= (?:commend|protect)\b)")
_FEAST = re.compile(
    r"\b(solemn celebrations?|\w+)\s+\((commemoration(?:em|e)?|memoria[m]?|memory)\)")
# "In Missis votivis omittantur verba solemni cultu", 1962 PDF 654.
_WORSHIP = re.compile(r"(\s+)\((solemni cultu)\)")


def latin_case(before: str, after: str) -> str | None:
    """The case a Latin prayer asks for at N., from the words that agree with it."""
    words = folded(before).split()
    last = words[-1].lower() if words else ""
    if last in ("beatum", "beatam", "beatos", "sanctum"):
        return "acc"
    if last in ("beati", "sancti", "beatae", "sanctae", "beatorum") or words[-2:] in (
            ["Apostoli", "tui"], ["Martyrum", "tuorum"], ["Martyrum", "tuarum"]):
        return "gen"
    if last in ("beatus", "sanctus") or last == "beata" and after.split()[:1] == ["Virgo"]:
        return "nom"
    if (last in ("beato", "beata", "beatis") or words[-3:] == ["sanctis", "Martyribus", "tuis"]) and any(
            word.lower() in ("intercedente", "intercedentibus") for word in words[-5:]):
        return "abl"
    return None


def _title_words(text: str) -> list[str]:
    # The titles write consonant i as i, the prayers as j.
    return re.findall(r"\w+", folded(text).lower().replace("j", "i"))


def read_names(root: Path, titles: dict) -> dict:
    """The table of names, each checked against `titles`, those of one calendar.

    A calendar without titles says nothing a name could be checked against, and takes none.
    """
    if not titles:
        return {"printed_for": {}, "masses": {}}
    path = root / FILE
    table = _calendars.read_yaml(path)
    if not isinstance(table, dict) or set(table) != {"schema", "printed_for", "masses"} or table["schema"] != SCHEMA:
        raise ValueError(f"{path}: requires schema {SCHEMA}, printed_for and masses")
    for key, entry in table["masses"].items():
        where, forms = f"{path}: {key}", entry.get("la") or {} if isinstance(entry, dict) else None
        if (forms is None or not {"en"} <= set(entry) <= {"en", "la", "at"} or set(forms) - set(CASES)
                or bool(forms) != ("at" in entry)
                or any(not isinstance(one, str) or not one.strip() for one in (entry["en"], *forms.values()))):
            raise ValueError(f"{where}: requires en, and with Latin forms the page that prints them")
        title = titles.get(key)
        if title and entry["en"] not in title["en"]:
            raise ValueError(f"{where}: {entry['en']!r} is not in the English title {title['en']!r}")
        own = [word for word in _title_words(forms.get("gen", "")) if word not in ("et", "eius")]
        if title and set(own) - set(_title_words(title.get("la", ""))):
            raise ValueError(f"{where}: {forms['gen']!r} is not in the Latin title {title['la']!r}")
    for key, places in table["printed_for"].items():
        if any(saint not in table["masses"] for saint in places.values()):
            raise ValueError(f"{path}: {key} names a Mass without a name")
    return table


def saint_of(table: dict, titles: dict, mass: str, proper: str) -> dict | None:
    """The saint a prayer of this Mass speaks of, with the rank its title gives."""
    key = (table["printed_for"].get(mass) or {}).get(proper, mass)
    entry = table["masses"].get(key)
    if not entry:
        return None
    rank = (titles.get(key) or {}).get("la", "")
    english = re.sub(r" and (?:(His|Her) )?Companions$", lambda one: f" and {(one[1] or 'His').lower()} companions", entry["en"])
    return {"en": english, "la": entry.get("la") or {}, "several": " and " in entry["en"],
            "martyr": "Martyr" in rank, "bishop": bool(re.search(r"\b(?:Episcop|Pap)", rank))}


def prayer_words(text: str, lang: str, saint: dict | None) -> list[dict]:
    """The words said in place of what the book prints, as rows of `said_words`."""
    rows: list[tuple[int, int, dict]] = []

    def add(start: int, end: int, said: str, commemorated: str | None = None) -> None:
        rows.append((start, end, {"said": said, **({} if commemorated is None else {"commemorated": commemorated})}))

    if saint:
        taken: list[range] = []
        for found in _NUMBER.finditer(text):
            taken.append(range(*found.span()))
            if not saint["several"]:
                add(*found.span(), "")
        for found in _MARTYR.finditer(text):
            add(*found.span(), " " + " ".join(found[1].split()) if saint["martyr"] else "")
        for found in _DOCTOR.finditer(text):
            add(*found.span(), found[1] if saint["bishop"] else found[2])
        for found in _NAME.finditer(text):
            if any(found.start() in one for one in taken) or bool(re.search(r"\sN\b", found.group())) != saint["several"]:
                continue
            if lang == "en":
                abbot = _ABBOT.match(text, found.start())
                add(*(abbot or found).span(), saint["en"])
            elif lang == "la":
                name = saint["la"].get(latin_case(text[:found.start()], text[found.end():]) or "")
                if name:
                    add(*found.span(), name if folded(text) != text else folded(name))
    for found in _FEAST.finditer(text):
        add(*found.span(), found[1], found[2])
    for found in _WORSHIP.finditer(text):
        add(*found.span(), found[1] + found[2], found[1] + found[2])
    rows.sort(key=lambda row: row[0])
    if any(one[1] > two[0] for one, two in zip(rows, rows[1:])):
        raise ValueError(f"overlapping words to say in {text[:60]!r}")
    return [{"start": _utf16(text, start), "end": _utf16(text, end), **row} for start, end, row in rows]


def words_of_place(text: str, without: str) -> list[dict]:
    """Brackets round the words one printing of a prayer has and the other leaves out.

    They stand where Tours 1922 prints them (PDF 925): "nostris: (ut quicumque ...
    placeamus;) ut, dum". A book that brackets the words itself needs none.
    """
    words = list(re.finditer(r"\S+", text))
    long, short = [folded(one.group()) for one in words], [folded(word) for word in without.split()]
    tail = 0
    while tail < len(short) and long[-1 - tail] == short[-1 - tail]:
        tail += 1
    head = len(short) - tail
    if len(long) <= len(short) or long[:head] != short[:head]:
        raise ValueError("the two printings of a prayer differ in more than one group of words")
    first, last = words[head], words[len(long) - tail - 1]
    if first.group().startswith("(") and last.group().endswith(")"):
        return []
    return [{"start": _utf16(text, at), "end": _utf16(text, at), "said": mark}
            for at, mark in ((first.start(), "("), (last.end(), ")"))]


def state_prayer_words(proper: dict, saint: dict | None, without: dict | None = None) -> dict:
    """Mark a prayer's names, rank and occasion in every language; `without` is its
    printing for a place where some of its words are not said."""

    def other(side: dict) -> str | None:
        if without is None:
            return None
        if side is proper:
            return without.get("text")
        return next((one["text"] for one in without.get("translations") or []
                     if one.get("lang") == side.get("lang") and one.get("source_id") == side.get("source_id")), None)

    def marked(side: dict, lang: str) -> dict:
        if not side.get("text"):
            return side
        shorter = other(side)
        rows = words_of_place(side["text"], shorter) if shorter else prayer_words(side["text"], lang, saint)
        if rows and side.get(SPANS):
            raise ValueError(f"{proper.get('name')}: one text cannot carry both kinds of marked words")
        return {**side, SAID_WORDS: rows} if rows else side

    result, sides = marked(proper, "la"), proper.get("translations") or []
    told = [marked(one, str(one.get("lang") or "")) for one in sides]
    if any(new is not old for new, old in zip(told, sides)):
        result = {**result, "translations": told}
    return result


def place_words_of(masses: dict, mass: dict, taken_from: dict | None) -> dict | None:
    """The Common's statement that this borrowed prayer has words for one place only.

    `other` names its printing without them. The direction stands beside the
    prayer only where the Common leaves the place open.
    """
    reference = _calendars.reference_of(mass) or {}
    if not taken_from or taken_from.get("mass") != reference.get("mass"):
        return None
    common, name = masses.get(reference["mass"]) or {}, taken_from.get("proper")
    for group_id, group in (common.get(_calendars.COMMON_SETS) or {}).items():
        stated = group.get(_calendars.PLACE_WORDS)
        chosen = (reference.get(_calendars.COMMON_SETS) or {}).get(group_id) or {}
        if not stated or chosen.get("state") != "unresolved" or name not in group["options"][stated["shown"]]:
            continue
        family = _calendars.proper_family(name)
        other = next(one for one in group["options"][stated["without"]] if _calendars.proper_family(one) == family)
        return {"other": other, "direction": {**stated["direction"], "locus": stated["locus"]}}
    return None


def state(proper: dict, *, calendar: str, saint: dict | None, borrowed: bool, alone: bool,
          place: dict | None = None, without: dict | None = None) -> dict:
    """The published Proper with everything its Mass and its day settle marked beside its words."""
    composed = proper.get("source") == "composed" and _calendars.proper_family(str(proper.get("name"))) in PRAYERS
    result = state_prayer_words(proper, saint, without) if composed else state_chant_words(proper, calendar)
    heading = heading_of(str(proper.get("name") or ""), calendar, borrowed=borrowed, alone=alone)
    return {**result, **({HEADING: heading} if heading else {}), **({DIRECTION: place["direction"]} if place else {})}


def said_text(proper: dict, text: str, commemorated: bool | None = None, spoken: str | None = None) -> str:
    """One of the Proper's texts with its marked words said.

    `commemorated` is None where it is not known whether the Mass is said.
    `spoken` is the same prayer with another ending; `composedBody` in
    browser-core.js does the same on a page.
    """
    side = next((one for one in [proper, *(proper.get("translations") or [])]
                 if one.get("text") == text and one.get(SAID_WORDS)), {})
    spoken = text if spoken is None else spoken
    kept = next((at for at, (one, two) in enumerate(zip(text, spoken)) if one != two), min(len(text), len(spoken)))
    units, limit = spoken.encode("utf-16-le"), _utf16(text, kept)
    for row in reversed(side.get(SAID_WORDS) or []):
        if row["end"] > limit or "commemorated" in row and commemorated is None:
            continue
        said = row["commemorated"] if commemorated and "commemorated" in row else row["said"]
        units = units[:row["start"] * 2] + said.encode("utf-16-le") + units[row["end"] * 2:]
    return units.decode("utf-16-le")
