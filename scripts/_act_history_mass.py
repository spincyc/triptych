"""The Mass itself as Git history: the `mass/*` refs of the derived repository.

Everything else in `spincyc/acta-missalis` answers "which act, which witness".
These refs answer "what changed in the Mass". A commit exists only where the
checked words, rubrics or order changed, and its diff holds that change alone.

TWO THINGS MAKE THAT POSSIBLE

  A COMPARISON FORM  Two printers set one prayer two ways: `domine`/`Domine`,
                     `secula`/`saecula`, a comma, a line end. `Form` folds those
                     by declared rules, so a byte that differs is a word, a
                     rubric or a place that differs. It is a pure function of
                     the text: equal readings give equal bytes. It never folds a
                     different word, a missing word or a different order. The
                     literal readings stay on `version/*` and `lineage/*`.
  A SHARED LAYOUT    A line end is not wording either. The first state of a use
                     sets its lines by its own clause ends; in every later state
                     a word keeps the line it had. An untouched line is therefore
                     byte-identical, whatever the later printer did.

WHAT IT REFUSES

  * a Git parent without a receipt: a checked text needs an
    `eucharistic-text-parentage` record; an act that amends a text by its own
    terms needs its place downstream of the parent's act in the act graph;
  * a unit that would look removed only because nobody has read that part of the
    later book: a section enters a chain only if every state in it was read,
    and a prayer printed as a cue is written out, from a state that is named;
  * a second account of a change. The act graph says what each act did, prayer
    by prayer; a state that gives a change to another act is refused;
  * a subject line whose stated words are not in the computed diff (`shows`);
  * words after 1930 without a rights basis. The unchanged ancient words around
    a withheld change are carried from the public-domain witness, and only the
    changed span is marked.
"""
from __future__ import annotations

from collections import Counter
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field, replace
from datetime import date
from difflib import SequenceMatcher
import hashlib
from itertools import product
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import tomllib
import unicodedata

INVENTORY = "src/sources/inventories/mass-text-evolution-v1.toml"
HISTORY = "src/sources/inventories/catholic-eucharistic-history-v1.toml"
BOOKS = "src/sources/inventories/eucharistic-books"
ACT_SLICES = {
    "latin-missal": "src/sources/inventories/latin-missal-acts-v1.toml",
    "roman-holy-week": "src/sources/inventories/roman-holy-week-acts-v1.toml",
    "eastern-liturgies": "src/sources/inventories/eastern-liturgies-acts-v1.toml",
}
FORM_ID = "mass-comparison-form/v1"
IDENTITY = "Triptych Mass History <mass-history@triptych.invalid>"
RECORD_KIND = "mass-text-state"
ORDO = "ORDO-MISSAE.txt"
# United States term: a work first published before this year is out of
# copyright. A later first publication needs the qualified basis or is withheld.
PUBLIC_DOMAIN_BEFORE = 1931
# A notice is one word to Git: its spaces are no-break spaces, so no word of it can match a word of the prayer.
WITHHELD = re.compile(r"\[withheld:\u00a0[^\]\n]*\]")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
CROSS, VERSICLE, RESPONSE = "✠", "℣", "℟"
SIGNS = {CROSS, VERSICLE, RESPONSE}
BRACKETS = {"(", ")"}
# The algorithm is pinned because the counts are printed in committed files.
GIT_DIFF = ("git", "-c", "core.quotePath=false", "diff", "--no-index", "--no-color",
            "--no-ext-diff", "--no-renames", "--diff-algorithm=minimal", "--indent-heuristic")


class MassHistoryError(ValueError):
    """A state, edge, claim or rights basis is not established."""


# --------------------------------------------------------------- comparison form

@dataclass(frozen=True)
class Token:
    """One word or sign, folded. `stop` is the pause after it, for layout only."""
    word: str
    stop: int = 0  # 0 none, 1 comma, 2 colon or semicolon, 3 full stop


def _latin_uv(word: str) -> str:
    """Give `u` and `v` their modern places, from the letters alone.

    A fold, not a guess about any one book: the result depends only on the word
    with every `v` read as `u`, so `vt`/`ut` and `viuo`/`vivo` always agree.
    """
    if re.fullmatch(r"[xlc]*i?v", word) and len(word) > 1:  # a numeral: IV, XV
        return word
    if word in ("u", "v"):  # standing alone it is the numeral five, or `versus`
        return "v"
    word = word.replace("v", "u")
    if word.startswith(_VOWEL_U):
        return word
    letters = list(word)
    for index, letter in enumerate(word):
        if letter != "u" or index + 1 == len(word) or word[index + 1] not in "aeiouy":
            continue
        before = word[index - 1] if index else ""
        initial_i = index == 1 and before == "i"  # iuuenis: the i is a consonant
        liquid = before in "lr" and index > 1 and word[index - 2] in "aeiouy"  # seruus, not cruentus
        if (not before or (before in "aeiouy" and not initial_i) or liquid
                or word[:index] in ("in", "con", "ad", "ob", "sub", "trans", "circum", "circun")):
            letters[index] = "v"
    return "".join(letters)


# Stems whose `u` is a vowel although the rule above would write `v`.
_VOWEL_U = ("uolui", "uolue", "nolui", "nolue", "malui", "ualui", "ualue", "colui", "adiuu", "salui",
            "apparui", "parui", "erua", "erue", "erui", "allelui")


# Church Slavonic printers write one sound with several letters. Each row is about letters, never about one
# word. What tells words apart is not here: ѣ and е (тебѣ, тебе), й and и (свой, свои), and і and и in міръ,
# the world, and миръ, peace. A double н is one letter to a printer, except in странны, strange: страны are lands.
_SLAVONIC = tuple((re.compile(found), written) for found, written in (
    ("ѿ", "от"), ("[ѡѻѽ]", "о"), ("оу|ѹ|[ꙋѫ]", "у"), ("ѥ", "е"), ("ѕ", "з"), ("[ꙗѩ]", "ѧ"),
    ("(?<=[аеиіоуыюѧѣ])а", "ѧ"), ("(?<=[жчшщ])ѧ", "а"), ("(?<=[гкх])ы", "и"), ("(?<!стра)нн", "н"),
    ("[ъь]$", ""), ("^([вкс])о$", r"\1"), ("^въс(?=[еѣѧ])", "вс"), ("^([вс])ъ(?=..)", r"\1о"), ("[ъь]", ""),
))


def _slavonic(word: str) -> str:
    if "\u0483" in word:  # letters under a titlo that are left are a number, and і is 10 but и is 8
        return word
    if not word.startswith("мір"):
        word = word.replace("і", "и").replace("ї", "и")
    for found, written in _SLAVONIC:
        word = found.sub(written, word)
    return word


@dataclass(frozen=True)
class Form:
    """The declared folding. `spellings` and the rest come from the inventory."""
    spellings: Mapping[str, str]
    joins: Mapping[tuple[str, ...], tuple[str, ...]]
    abbreviations: Mapping[str, str]
    signed: frozenset[str]
    declared: Mapping[str, object] = field(default_factory=dict)
    by_book: Mapping[str, Mapping[str, str]] = field(default_factory=dict)

    @classmethod
    def from_record(cls, record: Mapping[str, object]) -> "Form":
        if record.get("id") != FORM_ID:
            raise MassHistoryError(f"comparison_form.id must be {FORM_ID!r}")
        spellings: dict[str, str] = {}
        by_book: dict[str, dict[str, str]] = {}
        bare = cls({}, {}, {}, frozenset())
        for row in record.get("spellings", []):
            chosen = bare._letters(row["form"])
            # A spelling that is another word elsewhere (`іереи`, priests) is folded only in the books named.
            places = [by_book.setdefault(book, {}) for book in row["books"]] if row.get("books") else [spellings]
            for held, variant in product(places, row["variants"]):
                key = bare._letters(variant)
                if key == chosen or key in held or key in spellings:
                    raise MassHistoryError(f"comparison_form: {variant!r} is folded already")
                held[key] = chosen
        for chosen in spellings.values():
            if chosen in spellings:
                raise MassHistoryError(f"comparison_form: {chosen!r} is both a form and a variant")
        spelled = cls(spellings, {}, {}, frozenset())
        # `eterne` is `aeterne` in one book and `aeternae` in the next, so a book
        # that writes e for ae is named, and so is every word it may stand for.
        for row in record.get("e_for_ae", []):
            for word in row["words"]:
                chosen = spelled._word(word)
                if "ae" not in chosen:
                    raise MassHistoryError(f"comparison_form: {word!r} has no ae")
                bits = chosen.split("ae")  # praeclare, preclarae and preclare
                for choice in product(("ae", "e"), repeat=len(bits) - 1):
                    variant = bits[0] + "".join(a + b for a, b in zip(choice, bits[1:]))
                    for book in row["books"]:
                        held = by_book.setdefault(book, {})
                        if variant != chosen and held.setdefault(variant, chosen) != chosen:
                            raise MassHistoryError(f"comparison_form: {book}: {variant!r} stands for two words")
        joins = {tuple(spelled.words(row["from"])): tuple(spelled.words(row["to"]))
                 for row in record.get("divisions", [])}
        return cls(
            spellings, joins,
            {key.lower().rstrip("."): value for key, value in record.get("abbreviations", {}).items()},
            frozenset(spelled._word(word) for word in record.get("signed_words", [])),
            record, by_book,
        )

    def for_book(self, book: str) -> "Form":
        own = self.by_book.get(book)
        return self if not own else Form({**self.spellings, **own}, self.joins, self.abbreviations, self.signed, self.declared)

    def _letters(self, word: str) -> str:
        """Letter-forms, case and accents of one word, by the script it is in."""
        script = _script(word)
        if script == "LATIN":
            word = unicodedata.normalize("NFD", word.lower())  # first, or an accented æ is missed
            word = word.replace("e\u0328", "ae").replace("æ", "ae").replace("œ", "oe").replace("ſ", "s")
            word = "".join(c for c in word if not unicodedata.combining(c))
            return _latin_uv(word.replace("j", "i"))
        if script == "GREEK":
            # A grave is an acute before another word, and the second accent
            # belongs to the enclitic that follows; breathings and the
            # circumflex tell words apart (ἡ/ἧ, ὁ/ὅ) and stay.
            marks, accented = [], False
            for c in unicodedata.normalize("NFD", word.lower()):
                if c in "\u0300\u0301\u0342":
                    if accented:
                        continue
                    accented, c = True, ("\u0301" if c == "\u0300" else c)
                marks.append(c)
            word = unicodedata.normalize("NFC", "".join(marks)).replace("ς", "σ").replace("ῤῥ", "ρρ")
            return re.sub("σ$", "ς", word)
        if script == "CYRILLIC":
            return _slavonic(unicodedata.normalize("NFC", word.lower()))
        if script == "ARMENIAN":
            word = re.sub("[\u055a-\u055f]", "", word.replace("և", "եւ").lower().replace("և", "եւ"))
            # The medieval letter օ replaced աւ before a consonant, and ը inside
            # a word only spells out the vowel between two consonants.
            return re.sub("(?<=.)ը(?=.)", "", re.sub("աւ(?=[^աեէըիոօւ])", "օ", word))
        if script in ("SYRIAC", "HEBREW", "ARABIC"):  # vowel points and stretch
            return "".join(c for c in word.replace("\u0640", "") if not unicodedata.combining(c))
        return unicodedata.normalize("NFC", word.lower())

    def _word(self, word: str) -> str:
        folded = self._letters(word)
        return self.spellings.get(folded, folded)

    def tokens(self, text: str, *, brackets: bool = False) -> list[Token]:
        """The words and signs of a text. `brackets` keeps ( and ), which in 1970 mark what may be left out."""
        text = unicodedata.normalize("NFC", text)
        text = re.sub(r"&\s*c(?![\w])", " et cetera", text).replace("&", " et ")
        text = re.sub(r"(?<!\w)(?:℟m?|℞|Rm?(?=\.))\.?(?!\w)", f" {RESPONSE} ", text)
        text = re.sub(r"(?<!\w)(?:℣|V(?=\.))\.?(?!\w)", f" {VERSICLE} ", text)
        out: list[Token] = []
        pieces = re.findall(rf"[{CROSS}{VERSICLE}{RESPONSE}]|(?:\w|[\u0300-\u036f\u0483-\u0487\u055a-\u055f\u0700-\u074f\u2de0-\u2dff\ua674-\ua67f])+|[^\w\s]", text)
        index = 0
        while index < len(pieces):
            piece = pieces[index]
            first = piece.lstrip("\u055a\u055b\u055c\u055d\u055e\u055f")[:1] or piece[0]  # ՚ի is a word
            if piece in SIGNS or (brackets and piece in BRACKETS):
                out.append(Token(piece))
            elif first.isalnum() or unicodedata.category(first).startswith("L"):
                # A cross printed inside a word marks the word: `San✠ctificas`
                # and `sancti ✠ ficas` are one reading.
                joined = ""
                if index + 2 < len(pieces) and pieces[index + 1] == CROSS and pieces[index + 2][0].isalpha():
                    joined = self._word(piece + pieces[index + 2])
                if joined and joined in self.signed:
                    out += [Token(joined), Token(CROSS)]
                    index += 3
                    continue
                full = self.abbreviations.get(piece.lower()) if pieces[index + 1:index + 2] == ["."] else None
                if full is not None:
                    out += [Token(self._word(word)) for word in full.split()]
                    index += 2
                    continue
                out.append(Token(self._word(piece)))
            elif out:
                stop = 3 if piece in ".։؟?!" else 2 if piece in ":;·" else 1 if piece in ",/՝" else 0
                if out[-1].word == "n":
                    stop = 0  # `N.` stands for a name; it ends nothing
                out[-1] = Token(out[-1].word, max(stop, out[-1].stop))
            index += 1
        return self._joined(out)

    def _joined(self, tokens: list[Token]) -> list[Token]:
        out: list[Token] = []
        index = 0
        while index < len(tokens):
            for source, target in self.joins.items():
                if tuple(t.word for t in tokens[index:index + len(source)]) == source:
                    stop = tokens[index + len(source) - 1].stop
                    out += [Token(word) for word in target[:-1]] + [Token(target[-1], stop)]
                    index += len(source)
                    break
            else:
                out.append(tokens[index])
                index += 1
        return out

    def words(self, text: str) -> list[str]:
        return [token.word for token in self.tokens(text)]


def _script(word: str) -> str:
    for char in word:
        if unicodedata.category(char).startswith("L"):
            return unicodedata.name(char, "UNKNOWN").split()[0]
    return "NONE"


# --------------------------------------------------------------------- layout

def _shown(tokens: Iterable[Token]) -> str:
    return " ".join("N." if t.word == "n" else t.word for t in tokens)


def own_layout(tokens: list[Token]) -> list[list[Token]]:
    """Lines at the text's own clause ends, none very short or very long."""
    lines: list[list[Token]] = [[]]
    for token in tokens:
        lines[-1].append(token)
        size = len(lines[-1])
        if token.stop == 3 or (token.stop == 2 and size >= 4) or (token.stop == 1 and size >= 9) or size >= 14:
            lines.append([])
    return [line for line in lines if line]


def carried_layout(before: list[list[Token]], tokens: list[Token]) -> list[list[Token]]:
    """Each word that was there keeps its line; new words join or start one."""
    if not before:
        return own_layout(tokens)
    old = [(token.word, number) for number, line in enumerate(before) for token in line]
    codes = SequenceMatcher(None, [word for word, _ in old], [t.word for t in tokens], autojunk=False).get_opcodes()
    placed: list[tuple[object, Token]] = []
    for op, i1, i2, j1, j2 in codes:
        run = tokens[j1:j2]
        if op == "equal":
            placed += [(old[i1 + step][1], token) for step, token in enumerate(run)]
            continue
        if not run:
            continue
        boundary = i1 == 0 or i1 == len(old) or old[i1 - 1][1] != old[i1][1]
        ended = j1 == 0 or tokens[j1 - 1].stop >= 2
        if len(run) > 8 or (op == "insert" and boundary and ended and run[-1].stop >= 2):
            for number, line in enumerate(own_layout(run)):
                placed += [((j1, number), token) for token in line]
        elif op == "replace" or (boundary and ended and i1 < len(old)):
            placed += [(old[min(i1, len(old) - 1)][1], token) for token in run]
        else:
            placed += [(old[i1 - 1][1], token) for token in run]
    lines: list[list[Token]] = []
    here: object = None
    for key, token in placed:
        if not lines or key != here:
            lines.append([])
            here = key
        lines[-1].append(token)
    return lines


# --------------------------------------------------------------------- states

@dataclass
class Unit:
    path: str          # section/slot, the identity
    tokens: list[Token]
    rubric: bool = False
    lines: list[list[Token]] = field(default_factory=list)
    carried_from: str | None = None
    torn: str = ""    # the printed text with its marks, where paper is lost

    def text(self) -> str:
        return "".join(_shown(line) + "\n" for line in self.lines)


@dataclass
class State:
    use: str
    row: dict
    units: dict[str, Unit]
    witnesses: list[dict]
    left_out: list[str]
    parent: "State | None" = None
    parent_basis: list[str] = field(default_factory=list)
    spans: list[dict] = field(default_factory=list)
    lost: list[tuple[str, list[str], str]] = field(default_factory=list)  # unit, words, state they come from
    cues: list[tuple[str, list[str], str]] = field(default_factory=list)  # the same, for words the book leaves to memory
    account: list[str] = field(default_factory=list)  # what the act graph says this act did
    mark: int | None = None
    timestamp: int = 0

    @property
    def id(self) -> str:
        return self.row["id"]

    @property
    def bounded(self) -> bool:
        """Some sections of the book were read and no more, so it stands beside the line and not on it."""
        return bool(self.row.get("bounded"))

    @property
    def sections(self) -> set[str]:
        return {path.split("/")[0] for path in self.units}

    def only(self, sections: set[str]) -> "State":
        return replace(self, units={path: unit for path, unit in self.units.items() if path.split("/")[0] in sections})

    @property
    def station(self) -> str | None:
        """The act it stands at in the graph. `printed_under` places a book and credits it with nothing."""
        return self.row.get("act") or self.row.get("printed_under")

    @property
    def tag(self) -> str:
        return f"mass/{self.use}/{self.id}"

    @property
    def when(self) -> str:
        return self.row.get("date_label") or self.row["date"].split("-")[0].lstrip("0")

    def ordo(self) -> str:
        """The units in celebration order. Headings start the line and the text
        is set in, so Git prints the prayer's name on every hunk."""
        parts = []
        for unit in self.units.values():
            section, slot = unit.path.split("/", 1)
            name = slot.replace("-", " ")
            parts.append(f"{section.replace('-', ' ').upper()}: {name[:1].upper()}{name[1:]}"
                         + (" (rubric)" if unit.rubric else "") + "\n"
                         + "".join(f"    {line}\n" for line in unit.text().splitlines()))
        return "\n".join(parts)

    def files(self) -> dict[str, bytes]:
        out = {f"{unit.path}.txt": unit.text().encode() for unit in self.units.values()}
        out[ORDO] = self.ordo().encode()
        return out


def _need(row: Mapping[str, object], key: str, where: str) -> str:
    value = row.get(key)
    if not isinstance(value, str) or not value.strip():
        raise MassHistoryError(f"{where}: {key} is required")
    return value


def load_inventory(path: Path) -> dict:
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, tomllib.TOMLDecodeError) as error:
        raise MassHistoryError(f"{path.name}: {error}") from error
    if data.get("schema_version") != 1 or data.get("record_type") != "mass-text-evolution":
        raise MassHistoryError(f"{path.name}: not a mass-text-evolution v1 inventory")
    seen: set[str] = set()
    for use in data.get("uses", []):
        name = _need(use, "id", "use")
        if not SLUG.fullmatch(name) or name in seen:
            raise MassHistoryError(f"use {name!r}: a unique slug is required")
        seen.add(name)
        states = [_need(state, "id", name) for state in use.get("states", [])]
        if not states or len(set(states)) != len(states) or any(not SLUG.fullmatch(one) for one in states):
            raise MassHistoryError(f"{name}: states need unique slugs")
        for state in use["states"]:
            where = f"{name}/{state['id']}"
            _need(state, "change", where)
            if not re.fullmatch(r"\d{1,4}(?:-\d{2}){0,2}", str(state.get("date", ""))):
                raise MassHistoryError(f"{where}: date must be YYYY[-MM[-DD]]")
    return data


def required_texts(data: Mapping[str, object]) -> list[str]:
    """The checked native books a build must load, in a stable order."""
    return sorted({_text_row(use, text)["id"] for use in data["uses"]
                   for state in use["states"] for text in state.get("texts", [])})


def _text_row(use: Mapping[str, object], text: object) -> dict:
    row = {"id": text} if isinstance(text, str) else dict(text)
    row.setdefault("section", use.get("section", ""))
    if not SLUG.fullmatch(str(row["section"])):
        raise MassHistoryError(f"{use['id']}: {row['id']} needs a section")
    return row


class Acts:
    """The act stations the states cite, and who stands downstream of whom."""

    def __init__(self, slices: Mapping[str, Mapping[str, object]]):
        self.rows = {f"{name}/{act['id']}": act for name, data in slices.items() for act in data.get("acts", [])}
        # What the graph itself says each act did to a Mass, prayer by prayer.
        self.departures: dict[tuple[str, str], list[dict]] = {}
        self.places: dict[tuple[str, str], str] = {}
        for name, data in slices.items():
            mass_of = {unit["id"]: unit["mass"] for unit in data.get("units", [])}
            slot_of = {unit["id"]: unit["slot"] for unit in data.get("units", [])}
            changes = [row for row in data.get("departures", []) if "unit" in row]
            for row in changes:
                if row["kind"] == "added":
                    mass_of.setdefault(row["unit"], row.get("to_mass"))
                    slot_of.setdefault(row["unit"], row.get("to_slot"))
            for row in changes:
                self.departures.setdefault((name, str(mass_of.get(row["unit"]))), []).append(row)
            for unit, slot in slot_of.items():  # `ordo.canon.te-igitur` is the unit te-igitur of the section canon
                self.places[name, unit] = f"{unit.split('.')[1]}/{slot}" if unit.count(".") == 2 else str(slot)

    @classmethod
    def load(cls, root: Path) -> "Acts":
        slices = {name: tomllib.loads((root / path).read_text(encoding="utf-8"))
                  for name, path in ACT_SLICES.items() if (root / path).is_file()}
        # A slice that extends another restates an act only where it adds to it.
        for data in slices.values():
            base = next((slices[name] for name in slices if Path(ACT_SLICES[name]).name == data.get("extends")), None)
            if base is not None:
                rows = {act["id"]: act for act in base["acts"]}
                for act in data["acts"]:
                    rows[act["id"]] = {**rows.get(act["id"], {}), **act}
                data["acts"] = list(rows.values())
        return cls(slices)

    def get(self, key: str, where: str) -> Mapping[str, object]:
        if key not in self.rows:
            raise MassHistoryError(f"{where}: no act station {key!r}")
        return self.rows[key]

    def line(self, act: str) -> set[str]:
        """The act and everything it descends from."""
        prefix = act.split("/", 1)[0]
        pending, seen = [act], set()
        while pending:
            here = pending.pop()
            if here not in seen and here in self.rows:
                seen.add(here)
                pending += [f"{prefix}/{one}" for one in self.rows[here].get("parents", [])]
        return seen

    def descends(self, child: str, parent: str) -> bool:
        return parent in self.line(child)


def _book_witness(root: Path, text_id: str, payload: Mapping[str, object]) -> dict:
    book = json.loads((root / BOOKS / f"{text_id}.json").read_text(encoding="utf-8"))
    review = json.loads((root / book["collation_path"]).read_text(encoding="utf-8"))
    return {"text": text_id, "edition": ", ".join(row["edition_id"] for row in book["witnesses"]),
            "title": payload.get("title") or book["title"],
            "printed": book["date"]["label"], "collation": book["collation_path"], "collated_on": review["checked_on"]}


LOST = "⟨…⟩"  # paper that is gone, with the words that were on it


def _legible(printed: str) -> str:
    """Drop the marks of the page reading: a damaged letter was read, a remark was not printed."""
    printed = re.sub(r"(?<=\w)⟨(\w{1,3})⟩|⟨(\w{1,3})⟩(?=\w)", lambda m: m[1] or m[2], printed)
    return re.sub(r"⟨[^…⟩]*⟩", " ", printed)


def _read_unit(form: Form, path: str, printed: Iterable[str], rubric: bool) -> Unit:
    parts = [_legible(one) for one in printed]
    return Unit(path, [token for one in parts for token in form.tokens(one.replace(LOST, " "))], rubric,
                torn="\n".join(parts) if any(LOST in one for one in parts) else "")


def _native_units(form: Form, row: dict, payload: Mapping[str, object], where: str) -> tuple[list[Unit], list[str]]:
    by_slug: dict[str, dict] = {}
    for unit in payload["units"]:
        # A book of several sections names the section of each unit in its native path.
        kept = unit["native_path"][-2:] if row.get("section_from") == "native-path" else unit["native_path"][-1:]
        slug = "/".join(re.sub(r"^\d+-", "", part) for part in kept)
        if slug in by_slug:
            raise MassHistoryError(f"{where}: {row['id']} repeats unit {slug!r}")
        by_slug[slug] = unit
    form = form.for_book(row["id"])
    slots = row.get("slots") or {slug: [slug] for slug in by_slug}
    out, used = [], set()
    for slot, slugs in slots.items():
        missing = [slug for slug in slugs if slug not in by_slug]
        if missing or not slugs or used & set(slugs):
            raise MassHistoryError(f"{where}: slot {slot!r} of {row['id']}: unknown or repeated unit {missing or slugs}")
        used |= set(slugs)
        path = slot if "/" in slot else f"{row['section']}/{slot}"
        out.append(_read_unit(form, path, [by_slug[slug]["text"] for slug in slugs],
                              all(by_slug[slug]["kind"] in ("rubric", "note") for slug in slugs)))
    return out, [f"{row['id']}: {slug}" for slug in by_slug if slug not in used]


def _words_lost(form: Form, torn: str, elder: list[str]) -> list[str] | None:
    """The words of `elder` that stood where the paper is gone, or None if what
    survives does not fit `elder`. A hole in a leaf is not a change in the Mass."""
    pieces = torn.split(LOST)
    pattern = ""
    for index, piece in enumerate(pieces):
        if index:  # a gap may cut a word in two
            cut = re.search(r"\w$", pieces[index - 1]), re.match(r"\w", piece)
            pattern += ("" if cut[0] else r"\b ?") + "(.*?)" + ("" if cut[1] else r" ?\b")
        pattern += re.escape(" ".join(form.words(piece)))
    match = re.fullmatch(pattern.strip(), " ".join(elder))
    return [words for words in match.groups() if words] if match else None


def _once(words: list[str], phrase: list[str]) -> int | None:
    hits = [i for i in range(len(words) - len(phrase) + 1) if words[i:i + len(phrase)] == phrase]
    return hits[0] if len(hits) == 1 else None


def _written_out(form: Form, printed: list[Token], full: list[Token], cue: Mapping[str, object], where: str) -> tuple[list[Token], list[str]] | None:
    """The printed words with the rest of the prayer from `full`, and the words so supplied. None if `full`
    does not have the cue's words. A book that prints a cue has the whole prayer said; it is no shorter Mass.

    The gap follows `after`, or stands before `before`, or lies between the two. What the book prints for the
    rest (`etc.`, or the `prints` of the cue, such as `Per eundem.`) is dropped. In the other state the words
    run from the same place to the same place, or to `ends_with`, less the directions in `without`."""
    after, before, last = (form.words(str(cue.get(key, ""))) for key in ("after", "before", "ends_with"))
    words, whole = [one.word for one in printed], [one.word for one in full]
    start = _once(words, after) if after else 0
    if not (after or before) or start is None:
        raise MassHistoryError(f"{where}: a cue needs `after` or `before`, words the book prints once, at the gap")
    start += len(after)
    short = [form.words(str(cue["prints"]))] if cue.get("prints") else [["etc"], ["et", "cetera"], []]
    end = next((start + len(one) for one in short if words[start:start + len(one)] == one), -1)
    if end != (len(words) if not before and not last else end if not before else _once(words, before)):
        raise MassHistoryError(f"{where}: the book prints {' '.join(words[end:end + 6])!r} where the cue says it stops")
    a = _once(whole, after) if after else 0
    b = _once(whole, last or before) if last or before else len(whole)
    if a is None or b is None or a + len(after) >= b + len(last):
        return None
    run = full[a + len(after):b + len(last)]
    for direction in cue.get("without", []):
        gone = form.words(direction)
        at = _once([one.word for one in run], gone)
        if at is None:
            return None
        run = run[:at] + run[at + len(gone):]
    return printed[:start] + run + printed[end:], [one.word for one in run]


def _fill_cues(form: Form, uses: Iterable[Mapping[str, object]], read: Mapping[str, "_Read"]) -> dict[str, list[tuple[str, str]]]:
    """Write out what a book prints as a cue, from the state before it that has the words, or else the next.
    Returns, for each use, the units that no state can write out."""
    whole = {key: {unit.path: unit for unit in held.units if not unit.torn} for key, held in read.items()}
    for use in uses:
        for row in use["states"]:
            for cue in row.get("cues", []):
                whole[f"{use['id']}/{row['id']}"].pop(str(cue.get("unit")), None)
    unread: dict[str, list[tuple[str, str]]] = {}
    for use in uses:
        keys = [f"{use['id']}/{row['id']}" for row in use["states"]]
        for number, row in enumerate(use["states"]):
            for cue in row.get("cues", []):
                where, path = f"{keys[number]}: cue", _need(cue, "unit", f"{keys[number]}: cue")
                held = read[keys[number]]
                at = next((i for i, unit in enumerate(held.units) if unit.path == path), None)
                nearest = keys[:number][::-1] + keys[number + 1:]
                if cue.get("words_of"):
                    nearest = [str(cue["words_of"])]
                    if nearest[0] not in whole or nearest == [keys[number]]:
                        raise MassHistoryError(f"{where}: {path}: words_of names no other state")
                sources = [(key, whole[key][path]) for key in nearest if path in whole[key]]
                if cue.get("directed"):  # the book orders the prayer in a rubric and prints no word of it
                    said = " ".join(form.words(str(cue["directed"])))
                    beside = cue.get("stands_after") or cue.get("stands_before")
                    place = next((i for i, unit in enumerate(held.units) if unit.path == beside), None)
                    if at is not None or place is None or not said or not any(
                            f" {said} " in f" {' '.join(t.word for t in unit.tokens)} " for unit in held.units):
                        raise MassHistoryError(f"{where}: {path}: `directed` needs the book's own words, a unit it does not print, and a place beside one it does")
                    found = [(key, (list(unit.tokens), [t.word for t in unit.tokens])) for key, unit in sources]
                    if found:
                        held.units.insert(place + ("stands_after" in cue), Unit(path, [], sources[0][1].rubric))
                        at = place + ("stands_after" in cue)
                elif at is None or held.units[at].torn:
                    raise MassHistoryError(f"{where}: this book has no whole unit {path!r}")
                else:
                    found = [(key, made) for key, unit in sources
                             if (made := _written_out(form, held.units[at].tokens, unit.tokens, cue, f"{where}: {path}"))]
                if not found:
                    if cue.get("words_of"):
                        raise MassHistoryError(f"{where}: {path}: {cue['words_of']} does not have its words")
                    unread.setdefault(use["id"], []).append((path, f"{row['id']} prints a cue, and no state here has its words"))
                    continue
                source, (held.units[at].tokens, words) = found[0]
                held.cues.append((path, words, f"mass/{source}"))
    return unread


def _ordo_units(form: Form, held: Mapping[str, object], where: str) -> list[Unit]:
    """Units of the `ordo-units` interchange file: read on the page, and dated."""
    form = form.for_book(str(held.get("id", "")))  # a printer who writes quesumus means quaesumus here too
    out = []
    for unit in sorted(held["units"], key=lambda one: one["order"]):
        name = f"{where}: ordo unit {unit.get('unit_id')!r}"
        if unit.get("read_from") != "page-image":
            raise MassHistoryError(f"{name}: read_from must be page-image")
        try:
            date.fromisoformat(str(unit.get("collated_on")))
        except ValueError:
            raise MassHistoryError(f"{name}: collated_on must be an ISO date") from None
        if unit.get("kind") not in ("text", "rubric"):
            raise MassHistoryError(f"{name}: kind must be text or rubric")
        path = f"{_need(unit, 'section', name)}/{_need(unit, 'slot', name)}"
        if not all(SLUG.fullmatch(part) for part in path.split("/")):
            raise MassHistoryError(f"{name}: section and slot must be slugs")
        # `text` leaves out the directions printed inside a prayer; `segments` has every word in order.
        text = _need(unit, "text", name)
        segments = unit.get("segments") or [{"kind": unit["kind"], "text": text}]
        if any(one.get("kind") not in ("text", "rubric") or not str(one.get("text", "")).strip() for one in segments):
            raise MassHistoryError(f"{name}: every segment needs its text and a kind, text or rubric")
        said = " ".join(one["text"] for one in segments if unit["kind"] in ("rubric", one["kind"]))
        if form.words(_legible(said)) != form.words(_legible(text)):
            raise MassHistoryError(f"{name}: text and segments do not hold the same words")
        out.append(_read_unit(form, path, ["\n".join(one["text"] for one in segments)], unit["kind"] == "rubric"))
    return out


@dataclass
class _Read:
    """One book as it was read, before any other state is looked at."""
    units: list[Unit] = field(default_factory=list)
    native: list[str] = field(default_factory=list)
    witnesses: list[dict] = field(default_factory=list)
    left_out: list[str] = field(default_factory=list)
    cues: list[tuple[str, list[str], str]] = field(default_factory=list)


def _read_state(form: Form, root: Path, use: Mapping[str, object], row: Mapping[str, object], payloads, held, edition_rights) -> _Read:
    where, out = f"{use['id']}/{row['id']}", _Read()
    for text in row.get("texts", []):
        chosen = _text_row(use, text)
        out.native.append(chosen["id"])
        made, rest = _native_units(form, chosen, payloads[chosen["id"]], where)
        out.units += made
        out.left_out += rest
        out.witnesses.append(_book_witness(root, chosen["id"], payloads[chosen["id"]]))
    editions = {one["edition"] for one in out.witnesses}
    extra = held.get(row.get("ordo_state", where.replace("/", "-"))) or next(
        (one for one in held.values() if one.get("witness_edition_id") in editions), None)
    if extra is not None:
        edition = _need(extra, "witness_edition_id", where)
        if edition_rights is None:
            raise MassHistoryError(f"{where}: ordo units need a rights lookup for {edition}")
        rights = edition_rights(edition)
        covered = {unit.path.split("/")[0] for unit in out.units}
        added = [unit for unit in _ordo_units(form, extra, where) if unit.path.split("/")[0] not in covered]
        out.units += added
        if added:
            out.witnesses.append({"text": None, "edition": edition, "title": rights["title"],
                                  "printed": str(extra["date"]), "collation": "ordo-units",
                                  "collated_on": max(str(u["collated_on"]) for u in extra["units"])})
    return out


def _span_problems(span: Mapping[str, object]) -> list[str]:
    """The rights gate of one changed span. It decides nothing about any text:
    it refuses words without a recorded basis."""
    import _qualified_public_domain as qualified
    if not str(span.get("citation", "")).strip():
        return ["a changed span needs the citation of the act that changed it"]
    status, year = span.get("status"), span.get("first_publication_year")
    if status == "withheld":
        problems = [] if str(span.get("reason", "")).strip() else ["a withheld span needs its reason"]
        if any(key in span for key in ("text", "words", "incipit")):
            problems.append("a withheld span must not hold the words it withholds")
        return problems
    if status in ("omitted", "moved", "kept", "bracketed"):  # changes that need no new word, and so no right to one
        if status != "kept" and any(key in span for key in ("text", "replaces")):
            return [f"a span {status} brings no words"]
        return []
    if status != "published":
        return ["status must be withheld, published, omitted, moved, kept or bracketed"]
    if not str(span.get("text", "")).strip():
        return ["a published span needs its text"]
    if type(year) is not int:
        return ["a published span needs an integer first_publication_year"]
    if year < PUBLIC_DOMAIN_BEFORE:
        return [] if span.get("publication_basis") == "public-domain" else [
            f"words first published in {year} need publication_basis public-domain"]
    if span.get("publication_basis") != qualified.BASIS:
        return [f"words first published in {year} need publication_basis {qualified.BASIS}, or must be withheld"]
    return qualified.latin_row_problems({**span, "publication_status": "permitted"})


def _find_span(form: Form, words: list[str], span: Mapping[str, object], where: str) -> tuple[int, int]:
    """Where a span falls in the carried words. `a … b` runs from `a` to the next `b`."""
    def read(text: object) -> list[str]:
        # `[withheld]` is a notice that an earlier act left here.
        return [word for part in re.split(r"(\[withheld\])", str(text)) for word in ([part] if part == "[withheld]" else form.words(part))]

    words = ["[withheld]" if WITHHELD.fullmatch(word) else word for word in words]
    after = read(span.get("after", ""))
    goes = str(span.get({"omitted": "omits", "bracketed": "words"}.get(span["status"], "replaces")) or "")
    if not after and (goes == "" and span["status"] == "omitted" or goes == "*"):
        return 0, len(words)
    first, _, last = goes.partition("…")
    head, tail = after + read(first), read(last)
    hits = [i for i in range(len(words)) if head and words[i:i + len(head)] == head]
    if len(hits) != 1:
        raise MassHistoryError(f"{where}: the anchor words occur {len(hits)} times in the carried text")
    end = hits[0] + len(head)
    if tail:
        ends = [i + len(tail) for i in range(end, len(words)) if words[i:i + len(tail)] == tail]
        if not ends:
            raise MassHistoryError(f"{where}: {last.strip()!r} does not follow {first.strip()!r}")
        end = ends[0]
    return hits[0] + len(after), end


def _amended(form: Form, parent: State, row: Mapping[str, object], where: str) -> tuple[dict[str, Unit], list[dict]]:
    """The parent's words with only the act's own change applied."""
    units = {path: Unit(path, list(unit.tokens), unit.rubric, [], unit.carried_from or parent.id)
             for path, unit in parent.units.items()}
    spans = []
    for span in row["spans"]:
        path, status = _need(span, "unit", where), span.get("status")
        problems = _span_problems(span)
        if problems:
            raise MassHistoryError(f"{where}: {path}: " + "; ".join(problems))
        beside = span.get("stands_after") or span.get("stands_before")
        if beside is not None and beside not in units:
            raise MassHistoryError(f"{where}: {path}: no carried unit {beside!r} to stand beside")
        new = []
        if status == "withheld":
            notice = " ".join(f"{span['citation']}: {span['reason']}".split())
            new = [Token(f"[withheld: {notice.replace('[', '(').replace(']', ')')}]".replace(" ", "\u00a0"), 3)]
        elif status in ("published", "kept"):
            new = form.tokens(span["text"])
            older = [" ".join(t.word for t in one.tokens if t.word not in SIGNS) for state in _line(parent) for one in state.units.values()]
            for said in re.split(rf" ?[{CROSS}{VERSICLE}{RESPONSE}] ?", " ".join(t.word for t in new)) if status == "kept" else ():
                if not any(f" {said} " in f" {text} " for text in older):  # a sign between them is not a word
                    raise MassHistoryError(f"{where}: {path}: {said!r} is not in the text before")
        if path in units and status != "moved":
            unit = units[path]
            words = [token.word for token in unit.tokens]
            start, end = _find_span(form, words, span, f"{where}: {path}")
            if status == "bracketed":
                if start == end:
                    raise MassHistoryError(f"{where}: {path}: brackets need `words`")
                new = [Token("("), *unit.tokens[start:end], Token(")")]
            unit.tokens = unit.tokens[:start] + new + unit.tokens[end:]
            unit.carried_from = None
            if not unit.tokens:
                del units[path]
        elif path in units or (status in ("withheld", "kept") and beside):  # a move, a new prayer in its place, or one that comes back
            if beside is None:
                raise MassHistoryError(f"{where}: {path}: a move needs stands_after or stands_before")
            unit = units.pop(path, None) or Unit(path, new)
            order = list(units)
            at = order.index(beside) + ("stands_after" in span)
            units = {key: units.get(key, unit) for key in order[:at] + [path] + order[at:]}
        else:
            raise MassHistoryError(f"{where}: no carried unit {path!r}")
        spans.append(dict(span))
    return units, spans


def resolve(data: Mapping[str, object], root: Path, payloads: Mapping[str, Mapping[str, object]],
            receipts: Mapping[tuple[str, str], str], acts: Acts, *, ordo: Mapping[str, object] | None = None,
            edition_rights: Callable[[str], dict] | None = None) -> tuple[dict[str, list[State]], list[str]]:
    """Every state with its units, parent and layout. Returns (uses, awaited)."""
    form = Form.from_record(data["comparison_form"])
    held = {row["id"]: row for row in (ordo or {}).get("states", [])}
    uses: dict[str, list[State]] = {}
    awaited: list[str] = []
    read = {f"{use['id']}/{row['id']}": _read_state(form, root, use, row, payloads, held, edition_rights)
            for use in data["uses"] for row in use["states"]}
    unread = _fill_cues(form, data["uses"], read)
    for use in data["uses"]:
        states: list[State] = []
        torn: list[tuple[str, str]] = []
        for row in use["states"]:
            where = f"{use['id']}/{row['id']}"
            act = acts.get(row["act"], where) if row.get("act") else None
            if row.get("printed_under"):
                acts.get(row["printed_under"], where)
                if act is not None:
                    raise MassHistoryError(f"{where}: a state has an act or was printed under one, not both")
            if act is not None and row.get("date_role", "act") == "act" and str(act["date"]) != row["date"]:
                raise MassHistoryError(f"{where}: the act is dated {act['date']}, not {row['date']}")
            parent = next((one for one in states if one.id == row.get("parent")), None)
            if row.get("parent") and parent is None:
                raise MassHistoryError(f"{where}: parent {row['parent']!r} is not an earlier state")
            seen = read[where]
            native, witnesses, left_out, units = seen.native, seen.witnesses, seen.left_out, seen.units
            if row.get("bounded") and (parent is not None or row.get("carries")) or parent is not None and parent.bounded:
                raise MassHistoryError(f"{where}: a bounded state has no parent and no child: it was read in part")
            spans: list[dict] = []
            if row.get("spans"):
                if parent is None or units:
                    raise MassHistoryError(f"{where}: a state of changed spans amends a parent and reads no book")
                amended, spans = _amended(form, parent, row, where)
                units = list(amended.values())
            for section in row.get("carries", []) if units else []:
                old = [unit for path, unit in parent.units.items() if path.split("/")[0] == section] if parent else []
                if not old or any(unit.path.split("/")[0] == section for unit in units):
                    raise MassHistoryError(f"{where}: cannot carry {section!r}: it was read here, or no parent has it")
                units += [replace(unit, carried_from=parent.tag) for unit in old]
            if not units:
                awaited.append(where)
                continue
            order = {name: index for index, name in enumerate(use.get("sections", []))}
            unplaced = {unit.path.split("/")[0] for unit in units} - set(order)
            if unplaced and (order or len(unplaced) > 1):
                raise MassHistoryError(f"{where}: `sections` does not say where in the Mass {sorted(unplaced)} stands")
            units.sort(key=lambda unit: order.get(unit.path.split("/")[0], 0))  # stable within a section
            paths = [unit.path for unit in units]
            if len(set(paths)) != len(paths):
                raise MassHistoryError(f"{where}: repeated unit paths {sorted(p for p, n in Counter(paths).items() if n > 1)}")
            elder, lost = parent or next((one for one in reversed(states) if not one.bounded), None), []
            for unit in units:
                if unit.torn:
                    old = elder.units.get(unit.path) if elder else None
                    words = _words_lost(form, unit.torn, [token.word for token in old.tokens]) if old else None
                    if words is None:
                        torn.append((unit.path, row["id"]))
                    else:
                        unit.tokens = list(old.tokens)
                        lost.append((unit.path, words, elder.tag))
            state = State(use["id"], row, {unit.path: unit for unit in units}, witnesses, left_out, parent, spans=spans, lost=lost,
                          cues=seen.cues)
            state.parent_basis = _edge_basis(state, native, receipts, acts, where)
            states.append(state)
        aside = {path: f"the leaf is torn in {where}" for path, where in torn} | dict(unread.get(use["id"], []))
        for one in use.get("not_followed", []):
            path = _need(one, "unit", use["id"])
            aside[path] = _need(one, "reason", f"{use['id']}: {path}")
            if states and not any(path in state.units for state in states):
                raise MassHistoryError(f"{use['id']}: not_followed names {path!r}, which no state has")
        for path, why in aside.items():
            for state in states:
                if state.units.pop(path, None):
                    state.left_out.append(f"{path.split('/')[0]}: {path.split('/')[1]} ({why})")
        _no_commit(use, acts)
        _keep_common_sections(states)
        for state in states:  # one book may join a rubric to its prayer
            for path, unit in state.units.items():
                unit.rubric = all(one.units[path].rubric for one in states if path in one.units)
        uses[use["id"]] = states
    _lay_out(data, uses)
    return uses, awaited


def _edge_basis(state: State, native: list[str], receipts, acts: Acts, where: str) -> list[str]:
    """Rule 2: no invented parent. Every part of the child must rest on evidence."""
    parent = state.parent
    if parent is None:
        return []
    basis, unproved = [], []
    ancestors = [one["text"] for one in parent.witnesses if one["text"]]
    # A book of the whole Order of Mass is an act's own printing, so the act graph can place it.
    whole = {one["id"] for one in state.row.get("texts", []) if isinstance(one, dict) and one.get("section_from") == "native-path"}
    for text in native:
        found = [receipts[(text, one)] for one in ancestors if (text, one) in receipts]
        basis += found
        if not found and text not in whole:
            unproved.append(text)
        whole -= {text} if found else set()
    if whole or state.spans or any(one["text"] is None for one in state.witnesses):
        if state.station and parent.station and acts.descends(state.station, parent.station):
            basis.append(f"act graph: {state.station} descends from {parent.station}")
        else:
            unproved.append("the act graph")
    if unproved or not basis:
        raise MassHistoryError(f"{where}: no parentage receipt from {parent.id} for {', '.join(unproved) or 'this state'}")
    return basis


def _keep_common_sections(states: list[State]) -> None:
    """An unread section is not a removed one: compare what every state holds."""
    if not states:
        return
    common = set.intersection(*(state.sections for state in [one for one in states if not one.bounded] or states))
    if not common or any(not state.sections & common for state in states):
        raise MassHistoryError(f"{states[0].use}: its states share no section")
    for state in states:
        for path in [p for p in state.units if p.split("/")[0] not in common]:
            del state.units[path]
            state.left_out.append(f"{path.split('/')[0]}: {path.split('/')[1]}")


def _lay_out(data: Mapping[str, object], uses: Mapping[str, list[State]]) -> None:
    """Lines come from an earlier state of the use, or from the use it names."""
    done: set[str] = set()

    def one(name: str, trail: tuple[str, ...] = ()) -> None:
        if name in done:
            return
        if name in trail or name not in uses:
            raise MassHistoryError(f"{name}: layout_from is circular or unknown")
        row = next(use for use in data["uses"] if use["id"] == name)
        lines: dict[str, list[list[Token]]] = {}
        if row.get("layout_from"):
            one(row["layout_from"], (*trail, name))
            for state in uses[row["layout_from"]]:
                for path, unit in state.units.items():
                    lines.setdefault(path, unit.lines)
        for state in uses[name]:
            for path, unit in state.units.items():
                elder = state.parent.units.get(path) if state.parent else None
                unit.lines = carried_layout(elder.lines if elder else lines.get(path, []), unit.tokens)
                lines[path] = unit.lines
        done.add(name)

    for name in uses:
        one(name)


# ---------------------------------------------------------------------- diffs

@dataclass
class Step:
    left: State
    right: State
    ancestry: bool
    changed: list[str]
    added: list[str]
    removed: list[str]
    moved: list[str]
    words_added: int
    words_removed: int
    withheld: int
    runs: tuple[list[str], list[str]]  # added, removed
    patch: str
    shared: tuple[str, ...] = ()  # the sections compared, where one side has more

    @property
    def command(self) -> str:
        return f"git diff --word-diff {self.left.tag} {self.right.tag} -- {' '.join(self.shared) or ORDO}"


def _git_diff(folder: Path, *options: str) -> str:
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env |= {"GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull, "LC_ALL": "C.UTF-8"}
    done = subprocess.run([*GIT_DIFF, *options, "a", "b"], cwd=folder, capture_output=True, env=env)
    if done.returncode not in (0, 1) or done.stderr:
        raise MassHistoryError("git diff: " + done.stderr.decode(errors="replace").strip())
    return done.stdout.decode()


def compare(left: State, right: State) -> Step:
    """What a reader's own `git diff` shows, read back from Git and counted.
    A section that only one side has was not read in the other; it is no part of the comparison."""
    old, new, shared = left, right, ()
    # Prayers that stood on leaves that are gone: no difference is counted for them on either side.
    gone = set(left.row.get("lost_units", [])) | set(right.row.get("lost_units", []))
    for state in (left, right):
        if set(state.row.get("lost_units", [])) & set(state.units):
            raise MassHistoryError(f"{state.tag}: lost_units names a unit that was read")
    if gone:
        left, right = (replace(one, units={path: unit for path, unit in one.units.items() if path not in gone})
                       for one in (left, right))
    if left.sections != right.sections:
        shared = tuple(dict.fromkeys(path.split("/")[0] for path in right.units if path.split("/")[0] in left.sections))
        if not shared:
            raise MassHistoryError(f"{left.tag}..{right.tag}: no shared section")
        left, right = left.only(set(shared)), right.only(set(shared))
    a, b = left.files(), right.files()
    with tempfile.TemporaryDirectory(prefix="mass-diff-") as held:
        folder = Path(held)
        for side, files in (("a", a), ("b", b)):
            for path, body in files.items():
                if path != ORDO:
                    target = folder / side / path
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(body)
        words = _git_diff(folder, "--word-diff=porcelain", "-U0")
        for side, files in (("a", a), ("b", b)):
            (folder / f"ordo-{side}").mkdir()
            (folder / f"ordo-{side}" / ORDO).write_bytes(files[ORDO])
            os.replace(folder / side, folder / f"units-{side}")
            os.replace(folder / f"ordo-{side}", folder / side)
        patch = _git_diff(folder, "-U1")
    runs: tuple[list[str], list[str]] = ([], [])
    withheld = 0
    in_hunk = False
    for line in words.splitlines():
        if line.startswith(("diff --git", "@@")):
            in_hunk = line.startswith("@@")
        elif in_hunk and line[:1] in ("+", "-"):
            body = line[1:]
            withheld += len(WITHHELD.findall(body)) if line[0] == "+" else 0
            body = " ".join(WITHHELD.sub(" ", body).split())
            if body:
                runs[line[0] == "-"].append(body)
    both = [path for path in left.units if path in right.units]
    order = SequenceMatcher(None, both, [p for p in right.units if p in left.units], autojunk=False)
    still = {both[block.a + step] for block in order.get_matching_blocks() for step in range(block.size)}
    start = patch.find("@@")
    return Step(
        old, new, new.parent is old,
        [p for p in both if left.units[p].text() != right.units[p].text()],
        [p for p in right.units if p not in left.units], [p for p in left.units if p not in right.units],
        [p for p in both if p not in still],
        sum(len(run.split()) for run in runs[0]), sum(len(run.split()) for run in runs[1]),
        withheld, runs, patch[start:] if start >= 0 else "", shared,
    )


def _steps(states: list[State]) -> list[Step]:
    """Each state against its parent, or the whole state before it. A bounded state is set beside its
    two neighbours, and they are compared as if it were not there."""
    out = []
    for number, state in enumerate(states[1:], 1):
        before = states[number - 1]
        whole = state.parent or next((one for one in reversed(states[:number]) if not one.bounded), None)
        if whole is not None and not state.bounded:
            out.append(compare(whole, state))
        if state.bounded or before.bounded:
            out.append(compare(before, state))
    return out


def _check_claims(form: Form, state: State, step: Step | None) -> None:
    """`shows` lists what the subject stands on: `+words`, `-words`, or `~unit`
    for a prayer said in another place."""
    for claim in state.row.get("shows", []):
        if claim[:1] == "~" and step is not None:
            if claim[1:] not in step.moved:
                raise MassHistoryError(f"{state.tag}: the computed diff does not move {claim[1:]!r}")
            continue
        sign, phrase = claim[:1], _shown(form.tokens(claim[1:]))
        if step is None or sign not in "+-" or not phrase:
            raise MassHistoryError(f"{state.tag}: {claim!r} needs a sign, words and an earlier state")
        if not any(f" {phrase} " in f" {run} " for run in step.runs[sign == "-"]):
            raise MassHistoryError(f"{state.tag}: the computed diff does not show {claim!r}")


# ------------------------------------------------------- the act graph's account

def _no_commit(use: Mapping[str, object], acts: Acts) -> list[dict]:
    """The acts named for having no text here. What the act graph says of one is the reason, and is not said twice."""
    out = []
    for row in use.get("no_commit", []):
        act = acts.get(_need(row, "act", use["id"]), f"{use['id']}: no_commit")
        said = [_said(one) for one in _departures(use, acts) if _act_of(use, one) == row["act"]]
        if said and row.get("reason"):
            raise MassHistoryError(f"{use['id']}: {row['act']}: the act graph gives the reason; do not give another")
        row = {**row, "date": row.get("date") or str(act.get("date") or ""), "reason": " ".join(said) or row.get("reason")}
        _need(row, "reason", f"{use['id']}: {row['act']}")
        _need(row, "date", f"{use['id']}: {row['act']}")
        out.append(row)
    return out


def _departures(use: Mapping[str, object], acts: Acts) -> list[dict]:
    """What the act graph says each act did to this Mass. `agrees_with` names the slice and the Mass in it."""
    name, _, mass = str(use.get("agrees_with", "")).partition("/")
    if name and (name, mass) not in acts.departures:
        raise MassHistoryError(f"{use['id']}: agrees_with: {name}/{mass} has no departures")
    return acts.departures.get((name, mass), [])


def _act_of(use: Mapping[str, object], row: Mapping[str, object]) -> str:
    return f"{str(use['agrees_with']).split('/')[0]}/{row['act']}"


def _said(row: Mapping[str, object]) -> str:
    return _sentence(str(row.get("note") or row["basis"]))


def _account(form: Form, use: Mapping[str, object], state: State, step: Step, acts: Acts) -> list[str]:
    """One change, one account: hold this state's diff against what the act graph says of its act, both ways,
    and return the graph's words for the message. A disagreement stops the build."""
    parent, own = state.parent, state.row.get("act")
    joined = {unit: [paths] if isinstance(paths, str) else list(paths) for unit, paths in use.get("slice_units", {}).items()}
    slice_id = str(use["agrees_with"]).split("/")[0]
    rows = _departures(use, acts)

    def places(row: Mapping[str, object]) -> list[str]:
        return joined.get(row["unit"]) or [acts.places[slice_id, row["unit"]]]

    def refuse(row: Mapping[str, object], why: str) -> MassHistoryError:
        return MassHistoryError(f"{state.tag}: the act graph has act {row['act']} make {row['unit']} {row['kind']}, {why}")

    between = acts.line(state.station) - acts.line(parent.station) - {own}
    silent = {row["act"] for row in use.get("no_commit", [])}
    touched = {*step.changed, *step.added, *step.removed, *step.moved}
    drawn: dict[str, list[str]] = {}
    notes: list[str] = []
    for row in rows:
        act, kind, at = _act_of(use, row), row["kind"], places(row)
        held = [path for path in at if path in parent.units or path in state.units]
        if act in between and kind == "unrecorded":  # the books show it, and no act is known for it
            if held and not touched & set(held):
                raise refuse(row, "and this diff does not show it")
            notes += [f"{row['unit']}, no act known: {_said(row)}"] if held else []
        elif act in between and held:
            raise refuse(row, "so that change needs a state of its own")
        elif act in between and act not in silent:
            raise refuse(row, "and neither a state nor `no_commit` names it")
        elif act == own and not held:
            if kind == "added" and (row.get("text") or row.get("withheld")):
                raise refuse(row, "and this state does not have it")
            notes.append(f"{row['unit']}, {kind}, not drawn: {_said(row)}")
        elif act == own:
            shown = {"absent": not any(path in state.units for path in at), "added": any(path in step.added for path in at),
                     "replaced": any(path in step.changed for path in at), "reslotted": any(path in step.moved for path in at)}
            if not (touched & set(at) if row["unit"] in joined else shown.get(kind)):
                raise refuse(row, "and this diff does not show it")
            if row.get("text") and not row.get("withheld") and ".rubrica-" not in row["unit"]:
                mine = iter([token.word for path, unit in state.units.items() if path in at for token in unit.tokens])
                for token in form.tokens(row["text"], brackets=bool(state.spans)):
                    if token.word not in SIGNS and token.word not in mine:  # `in` moves on, so the order counts too
                        raise refuse(row, f"with words that this state does not have in their place ({token.word!r})")
            drawn.setdefault(kind, []).append(row["unit"])
            notes += [f"{row['unit']}: {_said(row)}"] if row.get("note") else []
    for path in sorted(touched if state.spans else {*step.added, *step.removed, *step.moved} if own else ()):
        credited = {row["act"] for row in rows if path in places(row) and row["kind"] != "unrecorded"}
        if credited and own.split("/", 1)[1] not in credited:
            raise MassHistoryError(f"{state.tag}: this state changes {path}, and the act graph gives that to {', '.join(sorted(credited))}")
    return [f"{kind}: {', '.join(units)}" for kind, units in drawn.items()] + notes


def _all_told(use: Mapping[str, object], states: list[State], acts: Acts) -> None:
    """No act that the graph says changed this Mass may be passed over in silence."""
    named = {state.row.get("act") for state in states} | {row["act"] for row in use.get("no_commit", [])}
    for row in _departures(use, acts):
        if row["kind"] != "unrecorded" and _act_of(use, row) not in named:
            raise MassHistoryError(f"{use['id']}: the act graph has act {row['act']} make {row['unit']} {row['kind']}, "
                                   "and neither a state nor `no_commit` names it")


# ------------------------------------------------------------------- documents

def _count(number: int, noun: str) -> str:
    return f"{number} {noun}{'' if number == 1 else 's'}"


def _summary(step: Step) -> str:
    parts = [_count(len(step.changed), "unit") + " changed"]
    parts += [f"{len(paths)} {word}" for paths, word in
              ((step.added, "added"), (step.removed, "removed"), (step.moved, "moved")) if paths]
    parts.append(f"{_count(step.words_added, 'word')} added and {step.words_removed} removed")
    if step.withheld:
        parts.append(_count(step.withheld, "withheld span"))
    return ", ".join(parts)


def _evolution(own: str, steps: Mapping[str, list[Step]], comparisons: list[Step], titles: Mapping[str, str]) -> bytes:
    lines = [
        "# How the Mass changed", "",
        "Every figure below was counted by Git from the two states its command names. Words are counted",
        "prayer by prayer, so a heading, or a prayer that only moved, adds none. Capitals, spelling,",
        "punctuation and line ends are folded first (see `COMPARISON-FORM.md`), so what remains is a",
        "word, a rubric or a place. An edge marked *descent* has a parentage record and is a Git",
        "parent. An edge marked *comparison* sets two books side by side and claims no descent.", "",
    ]

    def table(rows: list[Step]) -> list[str]:
        out = ["| From | To | Edge | Units changed | Added | Removed | Moved | Words + | Words − | Command |",
               "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |"]
        for step in rows:
            withheld = f" and {_count(step.withheld, 'withheld span')}" if step.withheld else ""
            edge = "descent" if step.ancestry else "comparison"
            counts = [len(step.changed), len(step.added), len(step.removed), len(step.moved),
                      f"{step.words_added}{withheld}", step.words_removed]
            out.append(f"| `{step.left.tag}` | `{step.right.tag}` | {edge} | "
                       + " | ".join(map(str, counts)) + f" | `{step.command}` |")
        return [*out, ""]

    if steps.get(own):
        lines += [f"## {titles[own]}", "", *table(steps[own])]
        for step in steps[own]:
            lines += [f"### {step.left.when} to {step.right.when}", "", step.right.row["change"], ""]
            lines += (["```diff", *step.patch.splitlines(), "```", ""] if step.patch else
                      ["No change of word, rubric or order in the text checked.", ""])
    if comparisons:
        lines += ["## Across uses, for comparison only", "", *table(comparisons)]
    for use, rows in steps.items():
        if rows and use != own:
            lines += [f"## {titles[use]}", "", *table(rows)]
    return ("\n".join(lines).rstrip() + "\n").encode()


def _form_document(form: Form) -> bytes:
    declared = form.declared
    lines = [
        "# The comparison form", "", f"`{FORM_ID}`", "",
        "The texts on the `mass/*` refs are not transcriptions. They are each book's checked words put",
        "through one mechanical form, so that a diff shows a change in the Mass and not a change of",
        "printer. The literal readings, with their own capitals, points and spelling, are on the",
        "`version/*` branches.", "",
        "## Folded", "",
        "- Capitals, punctuation, accents written as reading aids, and line ends.",
        "- Latin `j`/`i`, `u`/`v`, `æ`/`ę`/`ae`, `œ`/`oe`, `&`/`et`, long `s`.",
        "- Greek grave and acute, and the second accent an enclitic causes. Breathings and the",
        "  circumflex are kept, because they tell words apart.",
        "- Armenian `և`/`եւ` and `աւ`/`օ` before a consonant. Syriac vowel points.",
        "- Church Slavonic `ѡ`/`о`, `ꙋ`/`оу`/`ѫ`, `ꙗ`/`ѩ`/`ѧ`, `ѥ`/`е`, `ѕ`/`з`, `і`/`и` (but not in `міръ`,",
        "  the world), `нн`/`н` (but not in `странны`, strange), `ы`/`и` after `г`, `к`, `х`, `ѧ`/`а` after `ж`, `ч`, `ш`, `щ`, `а`/`ѧ` after a",
        "  vowel, and `ъ` and `ь`. The last hides the ending `-мъ` (to them) against `-мь` (by him).",
        "- A cross printed inside a word stands after that word. No cross is dropped or added.",
        "- `R.` and `V.` become `℟` and `℣`.",
        "- The spellings, divisions and abbreviations listed below, and no others.", "",
        "## Never folded", "",
        "- A different word (`extensas` / `expansas`), a different form of a word, or a different order.",
        "- A word added or left out, however small (`Amen`, `et`).",
        "- `dextra` / `dextera`: one syllable more is a different thing to say.",
        "- `міръ` (the world) / `миръ` (peace), `тебе` / `тебѣ`, `преложи` (change) / `преложивъ` (having changed).", "",
        "## Lines", "",
        "The earliest state of a use sets the lines. A word that survives keeps its line in every later",
        "state, so an untouched line stays byte-identical.", "",
        "## Declared spellings", "", "| Written here | Folded from | Why |", "| --- | --- | --- |",
        *(f"| {row['form']} | {', '.join(row['variants'])} | {row.get('why', 'spelling')}"
          + (f"; only in {', '.join(row['books'])}" if row.get("books") else "") + " |"
          for row in declared.get("spellings", [])),
        "", "## Books that write `e` for `ae`", "",
        "In these books, and only for these words, `e` is read as `ae`. Elsewhere the two are kept apart,",
        "because `aeterne` and `aeternae` are different words.", "",
        *(f"- {', '.join(f'`{book}`' for book in row['books'])}: {', '.join(row['words'])}" for row in declared.get("e_for_ae", [])),
        "", "## Declared word divisions", "",
        *(f"- `{row['from']}` is written `{row['to']}`" for row in declared.get("divisions", [])),
        "", "## Declared abbreviations", "",
        *(f"- `{key}` is written `{value}`" for key, value in declared.get("abbreviations", {}).items()),
        "", "## Words that carry a cross", "",
        "A cross between two pieces of these words is read as inside the word: "
        + ", ".join(f"`{word}`" for word in declared.get("signed_words", [])) + ".",
    ]
    return ("\n".join(lines) + "\n").encode()


def _readme(use: Mapping[str, object], states: list[State], branches: Mapping[str, str], steps: list[Step]) -> bytes:
    lines = [f"# {use['title']}", "", " ".join(use["about"].split()), "",
             "## See it change", "", "```sh"]
    chained = [name for name, tip in branches.items() if tip.parent is not None]
    lines += [f"git log -p {name} -- {ORDO}" for name in chained]
    lines += [step.command for step in steps]
    lines += ["```", "",
              f"`{ORDO}` holds the whole text in the order it is said. The folders hold the same text, one",
              "file for each prayer or rubric. `EVOLUTION.md` counts and prints every change.",
              "`COMPARISON-FORM.md` says which printers' differences are folded and which are never.", "",
              "## The states", "", "| State | Date | Witness | Collated |", "| --- | --- | --- | --- |"]
    for state in states:
        editions = dict.fromkeys(one["edition"] for one in state.witnesses)
        witness = "; ".join(f"`{one}`" for one in editions) or f"carried from `{state.parent.tag}`"
        collated = "; ".join(sorted({one["collated_on"] for one in state.witnesses})) or "the changed span only"
        lines.append(f"| `{state.tag}` | {state.row.get('date_label') or state.row['date']} | {witness} | {collated} |")
    loose = [state for state in states if state.parent is None]
    if len(loose) > 1:
        lines += ["", "These states have no parentage record between them, so each stands on its own root: "
                  + ", ".join(f"`{state.tag}`" for state in loose) + ". Compare them; do not read one as the parent of another."]
    rest = []
    for state in states:
        books: dict[str, list[str]] = {}
        for one in state.left_out:
            book, _, name = one.partition(": ")
            books.setdefault(book, []).append(name)
        rest += [f"{state.id}, `{book}`: {', '.join(names)}" for book, names in books.items()]
    if rest:
        lines += ["", "## Read, but not compared here", "",
                  "These parts are checked in one state and have no counterpart in another, or were not read",
                  "there. Their absence from this ref is not a change in the Mass.", "", *(f"- {one}" for one in rest)]
    if use.get("no_commit"):
        lines += ["", "## Acts with no commit here", "",
                  "These acts change when something is said, or a part no state here has read. The words, rubrics and",
                  "order compared on this ref stay as they were.", ""]
        lines += [f"- {one['date']}, `act/{one['act']}`: {' '.join(one['reason'].split())}" for one in use["no_commit"]]
    carried = [(state, one) for state in states for one in state.row.get("carries", [])]
    if carried:
        lines += ["", "## Carried, because nobody has read it there", ""]
        lines += [f"- `{state.tag}`: the section *{section}* was not read in this book. It is carried from "
                  f"`{state.parent.tag}`, so no change is shown and none is denied." for state, section in carried]
    lost = [(state, *one) for state in states for one in state.lost]
    if lost:
        lines += ["", "## Where the paper is lost", "",
                  "A hole in a leaf is not a change in the Mass. The words that survive around these gaps are the",
                  "same as in the state before, so the lost words are carried from it and no change is shown.", ""]
        lines += [f"- `{state.tag}`, `{unit}`: not readable, carried from `{source}`: {'; '.join(f'*{one}*' for one in words)}"
                  for state, unit, words, source in lost]
    cues = [(state, *one) for state in states for one in state.cues]
    if cues:
        lines += ["", "## Where the book prints a cue", "",
                  "These books print a few words of a prayer that the priest had by heart, or only order it said. The",
                  "rest is written out here from another state, so that a later book, which prints it, does not seem",
                  "to add it. Nothing below was read in the book named first.", ""]
        lines += [f"- `{state.tag}`, `{unit}`: from `{source}`: *{_short(words)}*" for state, unit, words, source in cues]
    beside = [state for state in states if state.bounded]
    if beside:
        lines += ["", "## Books read in part", "",
                  "Each stands beside the line. It is compared only in the sections named; the rest was not read.", ""]
        lines += [f"- `{state.tag}`: {', '.join(sorted(state.sections))}" for state in beside]
    spans = [(state, span) for state in states for span in state.spans]
    if spans:
        lines += ["", "## Spans changed by a later act", "",
                  "These states read no new book. Each takes the text before it and applies one act's own change:",
                  "words *omitted* or *moved*, old words *kept* in another place, words *bracketed* because they may now",
                  "be left out, new words *published* on a recorded right, or new words *withheld*.",
                  "Everything else is carried and was not read again.", ""]
        for state in states:
            done: dict[str, dict[str, None]] = {}
            for span in state.spans:
                done.setdefault(str(span["status"]), {})[f"`{span['unit']}`"] = None
            lines += [f"- `{state.tag}`: " + "; ".join(f"{status} {', '.join(units)}" for status, units in done.items()) + "."] if done else []
        why = dict.fromkeys(str(span["reason"]) for _, span in spans if span["status"] == "withheld")
        lines += ["", "The message of each commit cites the page for every span."]
        lines += ["Words are withheld for these reasons:", "", *(f"- {_sentence(one)}" for one in why)] if why else []
    return ("\n".join(lines) + "\n").encode()


# ----------------------------------------------------------------------- plan

@dataclass
class Plan:
    commits: list[dict]                 # ref, state, message, files, parent state
    resets: list[tuple[str, State]]
    branches: dict[str, str]            # branch -> tip tag
    tags: list[str]
    steps: list[Step]
    awaited: list[str]
    hashes: set[str]
    home_tip: State | None = None
    home_title: str = ""
    home: list[State] = field(default_factory=list)     # states whose text the act commits carry too
    unread: dict[str, str] = field(default_factory=dict)  # act -> what it changed that no state has read
    at_act: dict[str, State] = field(default_factory=dict)  # act -> the text its commit holds
    notices: bytes = b""                                # rights notices that go wherever that text goes

    def on_acts(self, slice_id: str, parents: Mapping[str, list[str]]) -> dict[str, tuple[dict[str, bytes], list[str]]]:
        """The checked text for each act of a slice, and what its message must say of it.
        `parents` is the slice's own graph in topological order. No edge is added:
        a text is only carried along an edge that is there."""
        here: dict[str, State] = {}
        for state in self.home:
            home, _, act = (state.station or "").partition("/")
            if home != slice_id:
                continue
            if act in here:
                raise MassHistoryError(f"{state.tag} and {here[act].tag}: two texts for one act commit")
            if act not in parents:
                raise MassHistoryError(f"{state.tag}: {act} is not in the published slice")
            here[act] = state
        between: dict[str, State] = {}  # acts passed over by a book that was read much later
        for act, state in here.items():
            queue = list(parents[act]) if state.row.get("printed_under") else []
            while queue:
                one = queue.pop()
                if one not in here and one not in between:
                    between[one] = state
                    queue += parents[one]
        held: dict[str, State] = {}
        out: dict[str, tuple[dict[str, bytes], list[str]]] = {}
        for act, above in parents.items():
            given = {held[one].tag: held[one] for one in above if one in held}
            # As in any merge: a side that changed nothing yields to the side that did.
            given = {tag: one for tag, one in given.items()
                     if not any(one in _line(other)[:-1] for other in given.values())}
            if len(given) > 1:
                raise MassHistoryError(f"act {act}: its parents carry different texts ({', '.join(sorted(given))}); "
                                       "it needs a state of its own")
            carried = next(iter(given.values()), None)
            state = here.get(act, carried)
            if state is None:
                continue
            if act in here:
                if carried is not state.parent:
                    raise MassHistoryError(f"act {act}: {state.tag} follows {state.parent.tag if state.parent else 'nothing'}, "
                                           f"but the act graph brings {carried.tag if carried else 'nothing'}")
                step = next((one for one in self.steps if one.right is state and one.left is state.parent), None)
                notes = [f"Mass-text: {state.tag}. {_sentence(state.row['change'])}" + (f" {_sentence(_summary(step))}" if step else "")
                         + f" The evidence is in `git show -s {state.tag}`."]
                if state.row.get("date_role") == "in-force":
                    notes.append(f"Mass-text-in-force: {state.row['date']}")
                if state.row.get("printed_under"):
                    notes.append(f"Mass-text-credit: none. The text was read in a book of {state.when}. "
                                 f"What changed since {state.parent.tag if state.parent else 'the state before'} is shown here, "
                                 "and this act is not said to have ordered it.")
            else:
                notes = [f"Mass-text: {state.tag}, carried. No later text was read at this act. "
                         "An empty diff here does not mean that nothing changed."]
                if act in between:
                    notes.append(f"Mass-text-next: {between[act].tag}. What changed between these two texts is shown there.")
            if f"{slice_id}/{act}" in self.unread:
                notes.append(f"Mass-text-unread: {self.unread[f'{slice_id}/{act}']}")
            held[act] = state
            self.at_act[f"{slice_id}/{act}"] = state
            out[act] = (state.files(), notes)
        return out

    def guide(self, *, main: bool = False) -> list[str]:
        """The landing page's first section: what to type to see the Mass change."""
        branch = "main" if main else next(name for name, tag in self.branches.items() if tag == self.home_tip.tag)
        title = self.home_title
        rows = [step for step in self.steps if step.ancestry] + [
            step for step in self.steps if not step.ancestry and step.left.use == step.right.use]
        return [
            "## See the Mass Change", "",
            f"`{branch}` is the text of {title[:1].lower()}{title[1:]}. Each commit is an act that changed it, and its",
            f"diff is that change alone. `{ORDO}` holds the whole text in the order it is said.", "",
            "```sh", f"git log -p {branch} -- {ORDO}", "```", "",
            "| From | To | What changed | Command |", "| --- | --- | --- | --- |",
            *(f"| `{s.left.tag}` | `{s.right.tag}` | {s.right.row['change']} | `{s.command}` |" for s in rows), "",
            *([f"The act commits hold the same text: `git log -p main -- {ORDO}` shows each change under the act that",
               "made it. A commit there that changes nothing says in its message whether its act is known to have", "changed what is said.", ""]
              if self.home and not main else []),
            "`EVOLUTION.md` counts and prints every change. `COMPARISON-FORM.md` says what is folded first, so",
            "that a comma or a spelling never looks like a reform. The literal texts are on `version/*`.", "",
        ]

    def land(self, readme: bytes) -> None:
        """Make the default use the front page: the repository's guide, then its own."""
        for commit in self.commits:
            if self.home_tip is not None and commit["state"].use == self.home_tip.use:
                own = re.sub(rb"(?m)^#", b"##", commit["files"]["README.md"])
                commit["files"]["README.md"] = readme.rstrip() + b"\n\n" + own

    def emit(self, stream: bytearray, first_mark: int, *, stream_commit, epoch, main: str | None = None) -> tuple[int, int]:
        """Append every commit and ref. Returns (next free mark, latest stamp)."""
        mark, latest = first_mark, 0
        for commit in self.commits:
            state, parent = commit["state"], commit["parent"]
            parts = [int(part) for part in state.row["date"].split("-")] + [1, 1]
            state.timestamp = epoch(*parts[:3], min_ts=parent.timestamp if parent else None)
            state.mark = mark
            latest = max(latest, state.timestamp)
            stream_commit(stream, ref=commit["ref"], mark=mark, identity=IDENTITY, timestamp=state.timestamp,
                          message=commit["message"], parents=[parent.mark] if parent else [], files=commit["files"])
            mark += 1
        for ref, state in self.resets:
            stream.extend(f"reset {ref}\nfrom :{_committed(state).mark}\n\n".encode())
        if main and self.home_tip is not None:
            stream.extend(f"reset {main}\nfrom :{_committed(self.home_tip).mark}\n\n".encode())
        return mark, latest


def _committed(state: State) -> State:
    """The state whose commit carries this text: itself, or an unchanged parent."""
    while state.mark is None and state.parent is not None:
        state = state.parent
    return state


def _sentence(text: str) -> str:
    text = " ".join(text.split())
    return text[:1].upper() + text[1:].rstrip(".") + "."


def _line(state: State) -> list[State]:
    """A state with everything it descends from, oldest first."""
    line = [state]
    while line[0].parent is not None:
        line.insert(0, line[0].parent)
    return line


def _short(words: list[str]) -> str:
    return " ".join(words) if len(words) <= 12 else f"{' '.join(words[:5])} … {' '.join(words[-3:])} ({len(words)} words)"


def _message(state: State, step: Step | None, acts: Acts, shift: int, policy: str) -> bytes:
    row = state.row
    lines = [f"{state.when}: {row['change']}", ""]
    if row.get("detail"):
        lines += [" ".join(row["detail"].split()), ""]
    if step is not None:
        lines += [f"The diff: {_summary(step)}."]
        lines += [f"  {kind} {path}" for kind, paths in
                  (("changed", step.changed), ("added", step.added), ("removed", step.removed), ("moved", step.moved))
                  for path in paths]
        lines.append("")
    if state.account:
        lines += ["What the act graph says of it:", *(f"  {one}" for one in state.account), ""]
    act = acts.rows.get(row.get("act", ""))
    if not act and not row.get("printed_under") and state.witnesses:
        lines.append("Act: none recorded. This state is a book, and no act is said to stand behind it.")
    if state.bounded:
        lines.append(f"Bounded: only {', '.join(sorted(state.sections))} was read in this book. The rest of it is not said to be missing.")
    if act:
        lines.append(f"Act: {' '.join(str(act.get('citation') or act['title']).split())}")
    if row.get("printed_under"):
        lines.append(f"Printed under: act/{row['printed_under']}. The changes are not credited to it.")
    for one in state.witnesses:
        lines.append(f"Witness: {' '.join(str(one['title']).split())} ({one['edition']})")
        lines.append(f"Collated: {one['collated_on']}, {one['collation']}")
    lines += [f"Not drawn: {' '.join(one.split())}" for one in row.get("not_drawn", [])]
    for section in row.get("carries", []):
        lines.append(f"Carried: {section}, not read in this book; the text is that of {state.parent.tag}")
    for unit, words, source in state.lost:
        lines.append(f"Lost: {unit}, the leaf is torn; not readable and carried from {source}: {'; '.join(words)}")
    for unit, words, source in state.cues:
        lines.append(f"Cue: {unit}, the book prints only a part and leaves the rest to memory; the rest is written out from {source}: {_short(words)}")
    cited: dict[str, dict[str, None]] = {}
    for span in state.spans:
        cited.setdefault(f"{span['status']}; {span['citation']}", {})[span["unit"]] = None
    lines += [f"Span: {', '.join(units)}, {how}" for how, units in cited.items()]
    lines += ["", f"Record-kind: {RECORD_KIND}", f"Use: {state.use}", f"State: {state.id}"]
    if row.get("act"):
        lines += [f"Act-station: act/{row['act']}", f"Act-date: {act['date']}"]
        if row.get("date_role") == "in-force":
            lines.append(f"In-force: {row['date']}")
    lines += [f"Literal-text: version/{one['text']}" for one in state.witnesses if one["text"]]
    lines += [f"Parent-basis: {basis}" for basis in state.parent_basis]
    lines += [f"Comparison-form: {FORM_ID}", f"Timestamp-policy: {policy}",
              f"Timestamp-shift: +{shift} years; git refuses a pre-1970 date"]
    return ("\n".join(lines) + "\n").encode()


def plan(data: Mapping[str, object], uses: Mapping[str, list[State]], awaited: list[str], acts: Acts, *,
         license_bytes: bytes, third_party: bytes, shift: int, policy: str) -> Plan:
    form = Form.from_record(data["comparison_form"])
    titles = {use["id"]: use["title"] for use in data["uses"]}
    steps = {use: _steps(states) for use, states in uses.items()}
    by_tag = {f"{state.use}/{state.id}": state for states in uses.values() for state in states}
    comparisons = []
    for row in data.get("comparisons", []):
        missing = [key for key in (row["left"], row["right"]) if key not in by_tag]
        if missing:
            raise MassHistoryError(f"comparison names an unknown state: {missing}")
        left, right = by_tag[row["left"]], by_tag[row["right"]]
        if any(step.left is left and step.right is right for step in steps[left.use]):
            raise MassHistoryError(f"{row['left']}..{row['right']}: states of one use are compared already")
        comparisons.append(compare(left, right))
    made = Plan([], [], {}, [], [], awaited, set())
    form_document = _form_document(form)
    for use_row in data["uses"]:
        use = use_row["id"]
        states = uses[use]
        if not states:
            continue
        parents = {id(state.parent) for state in states}
        lines = [_line(state) for state in states if id(state) not in parents]  # one line to each last state
        longest = next((line for line in lines if line[-1].id == use_row.get("tip")), None)
        if longest is None:
            if use_row.get("tip"):
                raise MassHistoryError(f"{use}: tip {use_row['tip']!r} is not the last state of a line")
            longest = max(lines, key=len)
        branches: dict[str, State] = {}
        for line in lines:
            forked = line is not longest and line[0] is longest[0]
            name = (f"mass/{use}" if line is longest and len(line) > 1 else
                    f"mass/{use}-{line[-1 if forked else 0].id}")
            if name in branches:
                raise MassHistoryError(f"{use}: two lines would both be {name}")
            branches[name] = line[-1]
        own = steps[use]
        readme = _readme({**use_row, "no_commit": _no_commit(use_row, acts)}, states, branches, own)
        fixed = {"README.md": readme, "EVOLUTION.md": _evolution(use, steps, comparisons, titles),
                 "COMPARISON-FORM.md": form_document, "LICENSE": license_bytes, "THIRD_PARTY.md": third_party}
        for name, tip in branches.items():
            made.resets.append((f"refs/heads/{name}", tip))
            made.branches[name] = tip.tag
        if use_row.get("agrees_with"):
            _all_told(use_row, states, acts)
        for previous, state in zip([None, *states], states):
            step = next((one for one in own if one.right is state), None)
            _check_claims(form, state, step)
            inherited = step if step is not None and state.parent is step.left else None
            if state.parent is not None and inherited is None:
                inherited = compare(state.parent, state)
            if use_row.get("agrees_with") and state.parent is not None:
                state.account = _account(form, use_row, state, inherited, acts)
            files = state.files()
            made.hashes |= {hashlib.sha256(body).hexdigest() for body in files.values()}
            made.tags.append(state.tag)
            if state.parent is not None and files == state.parent.files():
                made.resets.append((f"refs/tags/{state.tag}", state))
                continue  # Only a change of the text is a commit.
            parent = state.parent
            while parent is not None and parent.parent is not None and parent.files() == parent.parent.files():
                parent = parent.parent
            made.commits.append({"ref": f"refs/tags/{state.tag}", "state": state, "parent": parent,
                                 "files": {**fixed, **files},
                                 "message": _message(state, inherited, acts, shift, policy)})
        if use == data["default_use"]:
            made.home_tip, made.home_title = longest[-1], titles[use]
            if use_row.get("on_act_commits"):
                made.home, made.notices = states, _span_notices({use: states})
                made.unread = {one["act"]: " ".join(one["reason"].split()) for one in _no_commit(use_row, acts)}
    made.steps = [step for rows in steps.values() for step in rows] + comparisons
    return made


def summary(made: Plan) -> dict:
    return {
        "branches": dict(sorted(made.branches.items())), "tags": sorted(made.tags), "commits": len(made.commits),
        "awaited": made.awaited,
        "steps": [{"from": s.left.tag, "to": s.right.tag, "edge": "descent" if s.ancestry else "comparison",
                   "units_changed": len(s.changed), "units_added": len(s.added), "units_removed": len(s.removed),
                   "units_moved": len(s.moved), "words_added": s.words_added, "words_removed": s.words_removed,
                   "withheld_spans": s.withheld, "summary": _summary(s), "command": s.command} for s in made.steps],
    }


# ---------------------------------------------------------------- repository

def _receipts(root: Path, payloads: Mapping[str, Mapping[str, object]]) -> dict[tuple[str, str], str]:
    """Every (child, parent) pair whose parentage record is verified."""
    import _eucharistic_texts as texts
    history = tomllib.loads((root / HISTORY).read_text(encoding="utf-8"))
    found = {}
    for row in history.get("text_versions", []):
        for parent in row.get("parents", []):
            child, elder = row["id"], parent["version_id"]
            if child in payloads and elder in payloads:
                texts.native_parentage(root, parent["evidence_path"], payloads[elder], payloads[child])
                found[(child, elder)] = parent["evidence_path"]
    return found


def _public_domain_edition(root: Path, edition_id: str) -> dict:
    """The edition's own record, if a retained copy of it is recorded as public domain.

    For text that reaches a build outside a native book: it carries no clearance
    of its own, so the printed edition it was read from must have one.
    """
    import _eucharistic_texts as texts
    root = Path(root).resolve()
    library = texts._load_library(root)
    edition = texts._Sources(root, library).use(edition_id)
    if edition["record_type"] != "edition":
        raise MassHistoryError(f"{edition_id} is not an edition")
    cleared = sorted(
        key for key, record in library.records.items()
        if record.record_type == "artifact" and record.data.get("edition_id") == edition_id
        and record.data.get("rights_status") == "public-domain" and record.data.get("rights_basis")
        and record.data.get("rights_jurisdiction") == "United States")
    if not cleared:
        raise MassHistoryError(f"{edition_id}: no copy is recorded as public domain in the United States")
    return {"id": edition_id, "title": edition.get("title") or edition_id, "artifacts": cleared}


def make_plan(root: Path, *, payloads: Mapping[str, Mapping[str, object]] | None = None,
              receipts: Mapping[tuple[str, str], str] | None = None, ordo_units: Path | None = None,
              source: Path | None = None) -> Plan:
    """Load, resolve and compare every state. `payloads` are verified adapters."""
    import _eucharistic_history as history
    import _eucharistic_texts as texts
    import _parallel_mass_repo as emitter
    data = load_inventory(source or root / INVENTORY)
    acts = Acts.load(root)
    ordo_units = ordo_units or (root / data["ordo_units"] if data.get("ordo_units") else None)
    ordo = json.loads(ordo_units.read_text(encoding="utf-8")) if ordo_units else None
    with texts.replay_library(root):
        if payloads is None:
            payloads = {name: texts.load_adapter(texts.NATIVE_BOOK_PREFIX + name, root) for name in required_texts(data)}
            for payload in payloads.values():
                history.verify_adapter(payload, root)
        if receipts is None:
            receipts = _receipts(root, payloads)
        uses, awaited = resolve(data, root, payloads, receipts, acts, ordo=ordo,
                                edition_rights=lambda edition: _public_domain_edition(root, edition))
        used = [({"id": name}, payloads[name], {}) for name in required_texts(data)]
        third_party = emitter._render_third_party([], used) + _span_notices(uses)
    return plan(data, uses, awaited, acts, license_bytes=emitter._render_license(), third_party=third_party,
                shift=emitter.YEAR_SHIFT, policy=emitter.TIMESTAMP_POLICY)


def _span_notices(uses: Mapping[str, list[State]]) -> bytes:
    # An omission, a move and a kept phrase bring no words, so there is no right to notice.
    spans = [(state, span) for states in uses.values() for state in states for span in state.spans
             if span["status"] in ("withheld", "published")]
    if not spans:
        return b""
    lines = ["", "## Spans changed after the witness that carries them", ""]
    for state, span in spans:
        lines.append(f"- `{state.tag}`, `{span['unit']}`: {span['status']}. {span['citation']}. "
                     + " ".join(str(span.get("reason") or span.get("notice") or span["publication_basis"]).split()))
    return ("\n".join(lines) + "\n").encode()


def scan(repo: Path, made: Plan, git: Callable[..., bytes]) -> dict:
    """Read back every commit of the `mass/*` refs. Refuse a blob nobody made
    from a checked text, a parent nobody proved, or an apparatus change."""
    fixed_names = {"README.md", "EVOLUTION.md", "COMPARISON-FORM.md", "LICENSE", "THIRD_PARTY.md"}
    expected = {commit["state"].tag: commit for commit in made.commits}
    seen = git(repo, "rev-list", "--topo-order", "--parents", "--glob=refs/heads/mass/", "--glob=refs/tags/mass/").decode()
    commits = [line.split() for line in seen.splitlines()]
    if len(commits) != len(made.commits):
        raise MassHistoryError(f"{len(commits)} commits emitted for {len(made.commits)} changes")
    objects: dict[str, str] = {}
    trees: dict[str, dict[str, str]] = {}
    for commit, *_ in commits:
        rows = git(repo, "ls-tree", "-r", "-z", commit).decode().split("\0")
        trees[commit] = {path: meta.split()[2] for meta, path in (row.split("\t", 1) for row in rows if row)}
        objects |= {oid: path for path, oid in trees[commit].items() if path not in fixed_names}
    raw = git(repo, "cat-file", "--batch", input=("\n".join(sorted(objects)) + "\n").encode())
    at = 0
    while at < len(raw):
        end = raw.index(b"\n", at)
        oid, _, size = raw[at:end].decode().split()
        body = raw[end + 1:end + 1 + int(size)]
        if hashlib.sha256(body).hexdigest() not in made.hashes:
            raise MassHistoryError(f"unverified Mass text in {objects[oid]}")
        at = end + 2 + int(size)
    where = {git(repo, "rev-parse", f"refs/tags/{tag}^{{commit}}").decode().strip(): row for tag, row in expected.items()}
    for commit, *parents in commits:
        row = where[commit]
        proved = [row["parent"].tag] if row["parent"] else []
        if [where[one]["state"].tag for one in parents] != proved:
            raise MassHistoryError(f"{row['state'].tag}: emitted parents differ from the proved ones")
        for parent in parents:
            if any(trees[commit].get(name) != trees[parent].get(name) for name in fixed_names):
                raise MassHistoryError(f"{row['state'].tag}: the apparatus changed inside a Mass commit")
            if trees[commit] == trees[parent]:
                raise MassHistoryError(f"{row['state'].tag}: a commit without a change")
    report = {"commits": len(commits), "text_blobs": len(objects), "status": "clean"}
    if made.at_act:
        folders = {path.split("/")[0] for state in made.home for path in state.units}
        texts = {commit: {path: oid for path, oid in tree.items() if path not in fixed_names} for commit, tree in trees.items()}
        by_state = {row["state"].tag: texts[commit] for commit, row in where.items()}
        for act, state in made.at_act.items():
            rows = git(repo, "ls-tree", "-r", "-z", f"refs/tags/act/{act}").decode().split("\0")
            found = {path: meta.split()[2] for meta, path in (row.split("\t", 1) for row in rows if row)
                     if path == ORDO or path.split("/")[0] in folders}
            if found != by_state[_committed(state).tag]:
                raise MassHistoryError(f"act/{act}: its Mass text is not that of {state.tag}")
        report["act_commits_with_text"] = len(made.at_act)
    return report


def publish(root: Path, out: Path, *, source: Path | None = None, made: Plan | None = None,
            ordo_units: Path | None = None) -> dict:
    """Write a bare repository of the `mass/*` refs alone."""
    import _parallel_mass_repo as emitter
    out = (Path.cwd() / out) if not out.is_absolute() else out
    emitter._check_owned_output(out)
    made = made or make_plan(root, source=source, ordo_units=ordo_units)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".mass-history-", dir=out.parent) as held:
        stage = Path(held) / "repo"
        stage.mkdir()
        emitter._git(stage, "init", "--bare", "--template=", "--object-format=sha1", "--initial-branch=main")
        emitter._git(stage, "config", "gc.writeCommitGraph", "false")
        stream = bytearray()
        made.emit(stream, 1, stream_commit=emitter._stream_commit, epoch=emitter.chronological_epoch)
        stream.extend(b"done\n")
        emitter._git(stage, "fast-import", "--quiet", "--date-format=raw", input=bytes(stream))
        home = made.home_tip and next(name for name, tip in made.branches.items() if tip == made.home_tip.tag)
        emitter._git(stage, "symbolic-ref", "HEAD", f"refs/heads/{home or sorted(made.branches)[0]}")
        emitter._git(stage, "fsck", "--strict")
        checked = scan(stage, made, emitter._git)
        refs = emitter._git(stage, "for-each-ref", "--format=%(refname) %(objectname)")
        (stage / emitter.MARKER).write_text(
            json.dumps({"schema": emitter.SCHEMA, "owner": emitter.OWNER}, sort_keys=True) + "\n", encoding="utf-8")
        if out.exists():
            os.replace(out, Path(held) / "replaced")
        os.replace(stage, out)
    return {**summary(made), "out": str(out), "scan": checked, "ref_map_sha256": hashlib.sha256(refs).hexdigest()}
