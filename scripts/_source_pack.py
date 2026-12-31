"""The passages a proper study relies on, and the marks that tie its prose to them.

`research/source-pack.toml` holds each passage in its own words. In the TeX, a
comment line after a footnote or a sentence names the passages it reports:

    %@ aug-ps24-3 greg-hom-1
    %@ none: names the feast's rank, reports no source

`check` holds the pack to its schema and to the held source texts (research
phase) and the marks to the pack (content phase). `worksheet` prints every
marked or footnoted sentence beside its passage. `guidance/liturgy/propers/`
says what an author puts in them.
"""

from __future__ import annotations

import argparse
import re
import sys
import tomllib
import unicodedata
from pathlib import Path
from typing import NamedTuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

DEFAULT_ROOT = Path(__file__).resolve().parents[1]
PACK = "research/source-pack.toml"
BINDINGS = "research/source-bindings.toml"
MANIFEST = "proper-components.toml"
SCHEMA = 1
CONTRACT = "source-pack-v1"
KEY = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LANGUAGE = re.compile(r"[a-z]{2,3}(?:-[A-Za-z0-9]+)*")
REQUIRED = ("key", "author", "work", "locus", "language", "says")
OPTIONAL = ("original", "english", "translation", "limits", "withheld")
# Filled in at registration, so its absence is reported apart from the words.
SOURCE_ID = "source_id"
EDITIONS = ("research", "synthesis", "homily")
# The components in which every footnote carries a mark.
AUDITED = {
    "research": frozenset({"proper-treatment", "interpretive-lane"}),
    "synthesis": frozenset({"integrated-commentary"}),
    "homily": frozenset({"homily", "terminal-apparatus"}),
}

# --- TeX reduced to what a reader reads -------------------------------------

COMMENT = re.compile(r"(?<!\\)((?:\\\\)*)%[^\n]*")
COMMAND = re.compile(r"\\([A-Za-z@]+)\*?[ \t]*|\\(.)", re.S)
# Commands whose first argument is a target, a length or a hook, not words.
SILENT = frozenset({
    "footnotetext", "runninghead", "label", "zlabel", "url", "nolinkurl",
    "path", "vspace", "hspace", "Needspace", "ref", "pageref", "nameref",
    "href", "hyperref", "sourceurl", "properlane", "chronodate", "input",
    "enlargethispage", "phantomsection", "hyphenation",
})
SILENT_WHOLE = frozenset({"setlength", "addcontentsline", "renewcommand",
                          "newcommand", "addtolength"})
SYMBOLS = {"S": "\u00a7", "dots": "\u2026", "ldots": "\u2026", "ae": "\u00e6",
           "oe": "\u0153", "AE": "\u00c6", "OE": "\u0152"}
QUOTED = re.compile(
    r"``((?:(?!``|'').)*)''|\u201c([^\u201c\u201d]*)\u201d"
    r"|\u00ab([^\u00ab\u00bb]*)\u00bb", re.S)
WITNESS = re.compile(
    r"\\begin\{(quote|quotation|verse|latinproper|englishwitness"
    r"|spanishwitness)\}.*?\\end\{\1\}", re.S)
LATIN = re.compile(r"\\latin[ \t]*(?=\{)")
# What stands where quoted words were taken out, so that no run of words is
# read across the gap.
GAP = "\x00"


def uncomment(text: str) -> str:
    """Every comment blanked, offsets and lines kept."""
    return COMMENT.sub(lambda hit: hit.group(1) + " " * (
        len(hit.group(0)) - len(hit.group(1))), text)


def closing(text: str, opening: int) -> int:
    """The offset just past the brace that closes the one at `opening`."""
    depth, at = 0, opening
    while at < len(text):
        char = text[at]
        if char == "\\":
            at += 2
            continue
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return at + 1
        at += 1
    return len(text)


def _options(text: str, at: int) -> int:
    while text[at:at + 1] == "[":
        end = text.find("]", at)
        if end < 0:
            return at
        at = end + 1
    return at


def without_quotations(text: str) -> str:
    """Quoted words, quoted blocks and `\\latin` replaced by a gap."""
    text = WITNESS.sub(f" {GAP} ", uncomment(text))
    out, at = [], 0
    for hit in LATIN.finditer(text):
        if hit.start() < at:
            continue
        out += [text[at:hit.start()], f" {GAP} "]
        at = closing(text, hit.end())
    out.append(text[at:])
    return QUOTED.sub(f" {GAP} ", "".join(out))


def plain(text: str, *, notes: bool = False) -> str:
    """TeX as running words: markup, targets and (by default) notes removed."""
    text = uncomment(text)
    out: list[str] = []
    at = 0
    while at < len(text):
        char = text[at]
        if char == "\\":
            hit = COMMAND.match(text, at)
            if hit is None:
                at += 1
                continue
            name, at = hit.group(1), hit.end()
            if name is None:
                symbol = hit.group(2)
                out.append(symbol if symbol in "&%$#_{}" else
                           "" if symbol == "-" else " ")
                continue
            if name in SYMBOLS:
                out.append(SYMBOLS[name])
                if text.startswith("{}", at):
                    at += 2
                continue
            at = _options(text, at)
            if name in ("begin", "end"):
                at = _options(text, closing(text, at)
                              if text[at:at + 1] == "{" else at)
                out.append(" ")
            elif name in SILENT or (name == "footnote" and not notes):
                if text[at:at + 1] == "{":
                    at = closing(text, at)
            elif name in SILENT_WHOLE:
                while text[at:at + 1] in ("{", "["):
                    at = (closing(text, at) if text[at] == "{"
                          else _options(text, at))
            elif name == "footnote":
                out.append(" ")
            elif text[at:at + 1] != "{":
                out.append(" ")
            continue
        if char not in "{}":
            out.append(" " if char in "~&" else char)
        at += 1
    text = "".join(out).replace("---", "\u2014").replace("--", "\u2013")
    return re.sub(r"[ \t]+", " ", text)


def one_line(text: str) -> str:
    text = text.replace("``", "\u201c").replace("''", "\u201d")
    return re.sub(r" +([,.;:!?])", r"\1", " ".join(text.split()))


# --- The pack ---------------------------------------------------------------

def _toml(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def bound_ids(leaf: Path) -> set[str]:
    path = leaf / BINDINGS
    if not path.is_file():
        return set()
    return {row.get("source_id") for row in _toml(path).get("bindings", [])
            if isinstance(row, dict)}


def load(leaf: Path) -> tuple[list[dict], list[str]]:
    """The pack's passages, and what stops them from being read."""
    path = leaf / PACK
    if not path.is_file():
        return [], [f"{PACK} is missing: it holds the passages the documents "
                    f"rely on"]
    try:
        data = _toml(path)
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as exc:
        return [], [f"{PACK} does not parse: {exc}"]
    problems = []
    if data.get("schema") != SCHEMA or data.get("contract") != CONTRACT:
        problems.append(f"{PACK} must state schema = {SCHEMA} and contract = "
                        f"{CONTRACT!r}")
    unknown = sorted(set(data) - {"schema", "contract", "passages"})
    if unknown:
        problems.append(f"{PACK} has unknown fields: {', '.join(unknown)}")
    rows = data.get("passages")
    if (not isinstance(rows, list) or not rows
            or not all(isinstance(row, dict) for row in rows)):
        return [], problems + [f"{PACK} lists no [[passages]]"]
    return rows, problems


def _filled(row: dict, field: str) -> bool:
    return isinstance(row.get(field), str) and bool(row[field].strip())


def _binding_problem(row: dict, name: str, bound: set[str]) -> str | None:
    if not _filled(row, SOURCE_ID):
        return (f"passage {name} has no source_id: source-registration fills "
                f"it in")
    if row[SOURCE_ID] not in bound:
        return (f"passage {name}: source_id {row[SOURCE_ID]!r} is not bound "
                f"in {BINDINGS}")
    return None


def _row_problems(row: dict, own_language: str) -> list[str]:
    problems = [f"{field} is missing" for field in REQUIRED
                if not _filled(row, field)]
    unknown = sorted(set(row) - set(REQUIRED) - set(OPTIONAL) - {SOURCE_ID})
    if unknown:
        problems.append(f"unknown fields: {', '.join(unknown)}")
    problems += [f"{field} is empty" for field in OPTIONAL
                 if field in row and not _filled(row, field)]
    if _filled(row, "key") and not KEY.fullmatch(row["key"]):
        problems.append("key must be lowercase kebab-case")
    if row.get("key") == "none":
        problems.append("key may not be 'none', which marks a note that "
                        "reports no source")
    language = row.get("language")
    if _filled(row, "language") and not LANGUAGE.fullmatch(language):
        problems.append(f"language {language!r} is not a language tag")
    if "withheld" in row:
        if "original" in row or "english" in row:
            problems.append("withheld text carries neither original nor "
                            "english")
        return problems
    if not _filled(row, "original"):
        problems.append("original is missing; give the exact words read, or "
                        "withheld = \"<reason>\"")
    if language == "en":
        if "english" in row:
            problems.append("english repeats an English original; omit it")
    elif not _filled(row, "english") and language != own_language:
        problems.append("english is missing")
    if "english" in row and not _filled(row, "translation"):
        problems.append("translation must say \"own\" or name the translator")
    return problems


# --- Held source texts ------------------------------------------------------

CUT = re.compile(r"\\l?dots(?:\{\})?|\u2026|\.\s?\.\s?\.|\[[^\[\]]*\]")
NOT_GREEK = re.compile("[^\u03b1-\u03c9]+")
FOLDS = str.maketrans({"\u00e6": "ae", "\u0153": "oe", "\u00df": "ss",
                       "j": "i", "v": "u", "\u03c2": "\u03c3"})
ASCII_FOLDS = bytes.maketrans(b"jv", b"iu")
NOT_LETTERS = bytes(code for code in range(128)
                    if not chr(code).isascii() or not chr(code).isalpha())
# A shorter piece between two cuts identifies no place in a text.
SEGMENT_LETTERS = 12
ANCHOR_LETTERS = 30
# Text that carries machine misreadings settles nothing and is not read; an
# excerpt settles only what stands in it.
UNSETTLED = re.compile(r"ocr|scan|djvu|html|web-page|capture", re.I)
EXCERPT = re.compile(r"transcription|excerpt|extract|projection|checked", re.I)
LARGEST = 12_000_000


def letters(text: str, greek: bool = False) -> str:
    """Letters alone: case, accents, ligatures, j/v, spacing and pointing gone.

    Greek is kept only for a Greek source. A Latin or English one drops it on
    both sides of the comparison, which keeps a whole Migne volume quick.
    """
    text = text.lower()
    if not text.isascii():
        text = text.replace("\u00e6", "ae").replace("\u0153", "oe").replace(
            "\u00df", "ss")
        text = unicodedata.normalize("NFKD", text)
        if greek:
            return NOT_GREEK.sub("", text.replace("\u03c2", "\u03c3"))
    return text.encode("ascii", "ignore").translate(
        ASCII_FOLDS, NOT_LETTERS).decode("ascii")


def segments(text: str, greek: bool = False) -> list[str]:
    found = [letters(part, greek) for part in CUT.split(text)]
    long = [part for part in found if len(part) >= SEGMENT_LETTERS]
    return long or [part for part in found if part]


class Held(NamedTuple):
    """The text the repository holds for a bound source."""

    language: str
    text: str
    whole: bool


class Library:
    """Bound source records, each read when a passage names it."""

    def __init__(self, root: Path) -> None:
        from _document_schema import _LazySourceIndex

        self._root = root
        self._index = _LazySourceIndex(root)
        self._records: dict[str, dict] = {}
        self._texts: dict[str, Held | None] = {}

    def record(self, source_id: str | None) -> dict:
        if not source_id:
            return {}
        if source_id not in self._records:
            path = self._index.get(source_id)
            self._records[source_id] = _toml(path) if path else {}
        return self._records[source_id]

    def artifact(self, source_id: str) -> dict:
        record = self.record(source_id)
        if record.get("record_type") in ("passage", "segment"):
            record = self.record(
                record.get("artifact_id")
                or self.record(record.get("segment_id")).get("artifact_id"))
        return record if record.get("record_type") == "artifact" else {}

    def held(self, source_id: str) -> Held | None:
        artifact = self.artifact(source_id)
        name = artifact.get("id")
        if not name:
            return None
        if name not in self._texts:
            self._texts[name] = self._read(artifact)
        return self._texts[name]

    def _read(self, artifact: dict) -> Held | None:
        media = str(artifact.get("media_type", ""))
        path = self._root / str(artifact.get("path") or "\0missing")
        kind = f"{artifact.get('artifact_type', '')} {media}"
        if (artifact.get("storage") != "tracked" or UNSETTLED.search(kind)
                or not media.startswith("text/") or "\0" in str(path)
                or not path.is_file() or path.stat().st_size > LARGEST):
            return None
        text = path.read_text(encoding="utf-8", errors="replace")
        if "tab-separated" in media:
            text = "\n".join(line.rsplit("\t", 1)[-1]
                             for line in text.splitlines())
        edition = self.record(artifact.get("edition_id"))
        language = str(edition.get("language", ""))
        return Held(language, letters(text, language.startswith("grc")),
                    not EXCERPT.search(kind))


def held_finding(row: dict, held: Held | None) -> tuple[str, str] | None:
    """`(problem or note, message)` where the held text lacks the passage.

    The held text decides only in the language it is in. A translator's
    English is compared as the original is; an own translation never is.
    """
    if held is None:
        return None
    if held.language == row.get("language"):
        field = "original"
    elif held.language == "en" and row.get("translation") != "own":
        field = "english"
    else:
        return None
    if not _filled(row, field):
        return None
    greek = held.language.startswith("grc")
    parts = segments(row[field], greek)
    absent = [part for part in parts if part not in held.text]
    if not absent:
        return None
    anchored = len(absent) < len(parts) or any(
        part[at:at + ANCHOR_LETTERS] in held.text
        for part in absent
        for at in range(0, max(1, len(part) - ANCHOR_LETTERS), 10)
        if len(part) >= ANCHOR_LETTERS)
    words = next(one_line(piece) for piece in CUT.split(row[field])
                 if letters(piece, greek) == absent[0])
    where = f"{field} is not in the held text of {row['source_id']}: " \
            f"\"{words[:120]}\""
    if anchored or held.whole:
        return "problem", (f"{where}. Copy the words as the source has them, "
                           f"mark cuts with ..., or bind the source they were "
                           f"read in")
    return "note", f"{where}; that text is an excerpt and does not decide it"


class Research(NamedTuple):
    """What the research phase found, by who repairs it."""

    passages: list[str]
    bindings: list[str]
    notes: list[str]
    summary: str


def check_research(leaf: Path, root: Path) -> Research:
    """The pack against its schema, the leaf's bindings and the held texts."""
    rows, problems = load(leaf)
    bindings: list[str] = []
    notes: list[str] = []
    if not rows:
        return Research(problems, bindings, notes, "no passages to read")
    bound = bound_ids(leaf)
    own = leaf_language(leaf, root)
    seen: set[str] = set()
    library = Library(root)
    compared = 0
    for number, row in enumerate(rows, 1):
        name = row.get("key") if _filled(row, "key") else f"number {number}"
        found = _row_problems(row, own)
        if name in seen:
            found.append("the key is used twice")
        seen.add(name)
        problems += [f"passage {name}: {problem}" for problem in found]
        unbound = _binding_problem(row, name, bound)
        if unbound:
            bindings.append(unbound)
            continue
        artifact = library.artifact(row[SOURCE_ID])
        if _filled(row, "original") and "restricted" in (
                artifact.get("storage"), artifact.get("rights_status")):
            notes.append(f"passage {name}: {row[SOURCE_ID]} is registered "
                         f"restricted; confirm that these words may stand in "
                         f"a tracked file, or withhold them")
        held = library.held(row[SOURCE_ID])
        compared += held is not None
        finding = held_finding(row, held)
        if finding:
            (problems if finding[0] == "problem" else notes).append(
                f"passage {name}: {finding[1]}")
    return Research(problems, bindings, notes,
                    f"{len(rows)} passages, {compared} compared with held "
                    f"source texts")


# --- Marks in the TeX -------------------------------------------------------

MARK = re.compile(r"(?m)^[ \t]*%@[ \t]*([^\n]*)$")
STRAY = re.compile(r"(?m)^(?=[^\n]*\S)(?![ \t]*%)[^\n]*?(?<!\\)(?:\\\\)*%@")
FOOTNOTE = re.compile(r"\\footnote(?![A-Za-z@])[ \t]*")
BREAK = re.compile(r"\n[ \t\r]*\n")
CLOSERS = " \t\r\n~}\"'\u2019\u201d\u00bb)]"
SENTENCE = re.compile(
    r"[.!?][\"'\u2019\u201d\u00bb)\]}]*\s+(?=[\\A-Z\u00c0-\u00dd\u201c\u00ab"
    r"\u00bf\u00a1`(])")
ABBREVIATION = re.compile(
    r"(?:\b[A-Z]|\b(?:Sts?|Dr|Fr|Mt|Mk|Lk|Jn|Ps|Pss|cf|vols?|pp?|vv?|nos?|nn?"
    r"|chs?|cap|lib|ep|hom|serm|ed|eds|trans|art|qq?|bk|sess|San|Sto|Sta|Sr"
    r"|cols?|ff?|al|ibid))\.\Z", re.I)
WORD = re.compile(r"[^\W\d_]")


class Mark(NamedTuple):
    start: int
    end: int
    keys: tuple[str, ...]
    none: bool
    problem: str | None


class Note(NamedTuple):
    start: int
    end: int
    body: str


class Entry(NamedTuple):
    """One marked sentence, or one note no mark covers."""

    where: str
    text: str
    notes: tuple[str, ...]
    keys: tuple[str, ...]
    reason: str
    marked: bool


def marks(text: str) -> list[Mark]:
    found = []
    for hit in MARK.finditer(text):
        body = hit.group(1).strip()
        keys: tuple[str, ...] = ()
        problem = None
        none = body == "none" or body.startswith(("none:", "none "))
        if none:
            if not body.partition(":")[2].strip():
                problem = "%@ none needs a reason: %@ none: <reason>"
        else:
            keys = tuple(body.split())
            bad = [key for key in keys if not KEY.fullmatch(key)]
            if not keys:
                problem = "%@ names no passage"
            elif bad:
                problem = f"%@ {' '.join(bad)} is not a passage key"
        found.append(Mark(hit.start(), hit.end(), keys if not problem else (),
                          none, problem))
    return found


def footnotes(text: str) -> list[Note]:
    masked = uncomment(text)
    found = []
    for hit in FOOTNOTE.finditer(masked):
        opening = _options(masked, hit.end())
        if masked[opening:opening + 1] == "{":
            end = closing(masked, opening)
            found.append(Note(hit.start(), end, text[opening + 1:end - 1]))
    return found


def _sentence_ends(text: str) -> bool:
    return any(not ABBREVIATION.search(text[:hit.start() + 1])
               for hit in SENTENCE.finditer(text))


def _carries(before: str, between: str) -> bool:
    """Whether a mark after `between` belongs to the note standing before it.

    It does when nothing but the rest of the note's own sentence comes first.
    """
    rest = plain(between)
    if before.rstrip(CLOSERS)[-1:] in tuple(".!?\u2026"):
        return not WORD.search(rest)
    return not _sentence_ends(rest.strip() + " ")


def entries(text: str, where: str) -> tuple[list[Entry], list[str]]:
    """Every marked or footnoted passage of one file, and its broken marks."""
    problems = []
    line = lambda at: text.count("\n", 0, at) + 1  # noqa: E731
    for hit in STRAY.finditer(text):
        problems.append(f"{where}:{line(hit.end())}: %@ stands on a line of "
                        f"its own, after the sentence it marks")
    masked = uncomment(text)
    found: list[Entry] = []
    all_marks, all_notes = marks(text), footnotes(text)
    inside = [note for note in all_notes]
    all_marks = [mark for mark in all_marks if not any(
        note.start < mark.start < note.end for note in inside)]
    starts = [0] + [hit.end() for hit in BREAK.finditer(text)]
    for start, stop in zip(starts, starts[1:] + [len(text)]):
        cursor = start
        pending = [note for note in all_notes if start <= note.start < stop]
        for mark in [one for one in all_marks if start <= one.start < stop]:
            at = f"{where}:{line(mark.start)}"
            if mark.problem:
                problems.append(f"{at}: {mark.problem}")
            span = masked[cursor:mark.start]
            if not WORD.search(plain(span, notes=True)):
                if found and found[-1].marked and cursor != start:
                    last = found[-1]
                    found[-1] = last._replace(
                        keys=last.keys + mark.keys,
                        reason=last.reason or _reason(text, mark))
                else:
                    problems.append(f"{at}: this mark follows no sentence; "
                                    f"put it on the line after the one it "
                                    f"marks")
                cursor = mark.end
                continue
            carried = []
            for note in [one for one in pending if one.end <= mark.start]:
                pending.remove(note)
                if _carries(masked[cursor:note.start],
                            masked[note.end:mark.start]):
                    carried.append(note)
                else:
                    found.append(_unmarked(masked, where, line, cursor, note))
                    cursor = note.end
            anchor = carried[0].start if carried else mark.start
            found.append(Entry(
                f"{where}:{line(anchor)}",
                masked[cursor:mark.start],
                tuple(one_line(plain(note.body)) for note in carried),
                mark.keys, _reason(text, mark), True))
            cursor = mark.end
        for note in pending:
            found.append(_unmarked(masked, where, line, cursor, note))
            cursor = note.end
    return found, problems


def _reason(text: str, mark: Mark) -> str:
    if not mark.none:
        return ""
    return text[mark.start:mark.end].partition(":")[2].strip()


def _unmarked(masked: str, where: str, line, cursor: int, note: Note) -> Entry:
    return Entry(f"{where}:{line(note.start)}", masked[cursor:note.end],
                 (one_line(plain(note.body)),), (), "", False)


# --- The leaf ---------------------------------------------------------------

def leaf_path(root: Path, provider: str, document: str) -> Path:
    base = (root / "src" / provider).resolve()
    leaf = (base / document).resolve()
    if ("/" in provider or provider.startswith(".") or not leaf.is_dir()
            or not leaf.is_relative_to(base) or leaf == base):
        raise ValueError(f"no such leaf: src/{provider}/{document}")
    return leaf


def leaf_language(leaf: Path, root: Path) -> str:
    """`es` for an es-US leaf, else `en`."""
    import _spanish_screens as es

    try:
        return es.leaf_language(leaf, root).partition("-")[0]
    except (OSError, ValueError):
        return "en"


def components(leaf: Path, edition: str) -> list[dict]:
    """The edition's own written components, in manifest order."""
    data = _toml(leaf / MANIFEST)
    return [item for item in data.get("components", [])
            if edition in item.get("modes", [])
            and Path(item["path"]).parts[:1] != ("generated",)]


# --- Quotations -------------------------------------------------------------

QUOTE_WORDS = 6
TOKEN = re.compile(r"[a-z\u03b1-\u03c9]+")
# A quotation this close to a marked passage, and not in it, has been altered.
ALTERED = 0.8


def tokens(text: str) -> list[str]:
    text = re.sub(r"['\u2019]", "", text.lower())
    text = unicodedata.normalize("NFKD", text).translate(FOLDS)
    return TOKEN.findall(re.sub(r"[\u0300-\u036f]", "", text))


def quotations(text: str) -> list[str]:
    """The quoted words of a stretch of TeX, `\\latin` among them."""
    text = uncomment(text)
    found = [next(group for group in hit.groups() if group is not None)
             for hit in QUOTED.finditer(text)]
    for hit in LATIN.finditer(text):
        found.append(text[hit.end() + 1:closing(text, hit.end()) - 1])
    return [quote for quote in found if len(tokens(plain(quote))) >= QUOTE_WORDS]


def _joined(words: list[str]) -> str:
    return " " + " ".join(words) + " "


class Texts:
    """The words a quotation may be found in."""

    def __init__(self, leaf: Path, rows: dict[str, dict]) -> None:
        self._passages = {
            key: tokens(" \u2026 ".join(str(row.get(field, "")) for field in
                                        ("original", "english")))
            for key, row in rows.items()}
        self._runs = {key: set(zip(words, words[1:], words[2:]))
                      for key, words in self._passages.items()}
        appointed = [item for item in components(leaf, "research")
                     if item.get("kind") == "appointed-text"]
        self._everywhere = [_joined(words) for words in
                            self._passages.values()] + [
            _joined(tokens(plain((leaf / item["path"]).read_text(
                encoding="utf-8"), notes=True)))
            for item in appointed if (leaf / item["path"]).is_file()]

    def judge(self, quote: str, keys: tuple[str, ...]) -> str:
        """`found`, `altered` or `elsewhere` (in neither passage nor Mass)."""
        parts = [tokens(plain(part)) for part in CUT.split(quote)]
        parts = [part for part in parts if len(part) >= 3]
        if not parts or any(all(_joined(part) in text for part in parts)
                            for text in self._everywhere):
            return "found"
        runs = [run for part in parts for run in zip(part, part[1:], part[2:])]
        if any(sum(run in self._runs[key] for run in runs)
               >= ALTERED * len(runs) for key in keys if key in self._runs):
            return "altered"
        return "elsewhere"


# --- The content phase ------------------------------------------------------

class Reading(NamedTuple):
    """One component file read for its marks."""

    path: str
    kind: str
    key: str
    entries: list[Entry]


def read_edition(leaf: Path, edition: str) -> tuple[list[Reading], list[str]]:
    readings, problems = [], []
    for item in components(leaf, edition):
        path = leaf / item["path"]
        if not path.is_file():
            problems.append(f"{item['path']} is missing")
            continue
        found, broken = entries(path.read_text(encoding="utf-8"), item["path"])
        problems += broken
        if item["kind"] not in AUDITED[edition]:
            found = [entry for entry in found if entry.marked]
        readings.append(Reading(item["path"], item["kind"], item["key"], found))
    return readings, problems


def check_content(leaf: Path, root: Path, editions: tuple[str, ...] = EDITIONS
                  ) -> tuple[list[str], list[str], str]:
    """`(problems, notes, summary)` for the marks of the named editions."""
    rows, problems = load(leaf)
    known = {row["key"]: row for row in rows if _filled(row, "key")}
    if not known:
        return problems or [f"{PACK} names no passage"], [], ""
    texts = Texts(leaf, known)
    # An es-US leaf quotes Spanish renderings, which research/renderings.toml
    # and `quotation-sources` hold.
    spanish = leaf_language(leaf, root) == "es"
    notes: list[str] = []
    counts = {"marked": 0, "notes": 0}
    for edition in editions:
        readings, broken = read_edition(leaf, edition)
        problems += broken
        for reading in readings:
            for entry in reading.entries:
                counts["marked"] += entry.marked
                counts["notes"] += len(entry.notes)
                if not entry.marked:
                    problems.append(
                        f"{entry.where}: this note carries no mark: "
                        f"\"{entry.notes[0][:80]}\". Put %@ <key>, or %@ none: "
                        f"<reason>, on the line after its sentence")
                for key in entry.keys:
                    if key not in known:
                        problems.append(f"{entry.where}: %@ {key} names no "
                                        f"passage in {PACK}")
                for quote in quotations(entry.text):
                    verdict = texts.judge(quote, entry.keys)
                    shown = one_line(plain(quote))[:120]
                    if verdict == "altered":
                        problems.append(
                            f"{entry.where}: \"{shown}\" is close to the "
                            f"marked passage and not its words; quote it "
                            f"exactly, or mark the cut with \\dots")
                    elif verdict == "elsewhere" and entry.keys and not spanish:
                        notes.append(f"{entry.where}: \"{shown}\" is in no "
                                     f"passage of the pack and no appointed "
                                     f"text")
            if reading.kind in AUDITED[edition] and not any(
                    entry.keys for entry in reading.entries) and (
                    edition != "homily" or not _keyed(readings)):
                problems.append(f"{reading.path} ({reading.kind} "
                                f"{reading.key!r}) marks no passage; name at "
                                f"least one it rests on")
    return list(dict.fromkeys(problems)), notes, (
        f"{counts['marked']} marks over {len(known)} passages, "
        f"{counts['notes']} notes, every key in the pack")


def _keyed(readings: list[Reading]) -> bool:
    """A homily's speech and note are read together: one mark is enough."""
    return any(entry.keys for reading in readings for entry in reading.entries)


# --- The worksheet ----------------------------------------------------------

def _quoted(text: str) -> str:
    return "\n".join(f"> {line}" for line in text.strip().splitlines())


def worksheet(leaf: Path, root: Path, edition: str) -> str:
    """Every marked or footnoted sentence beside the passage it reports."""
    rows, _ = load(leaf)
    known = {row["key"]: row for row in rows if _filled(row, "key")}
    texts = Texts(leaf, known)
    spanish = leaf_language(leaf, root) == "es"
    readings, problems = read_edition(leaf, edition)
    out = [f"# Source worksheet: {edition}", ""]
    out += [f"- **Broken mark.** {problem}" for problem in problems]
    printed: dict[str, int] = {}
    number = 0
    for reading in readings:
        if not reading.entries:
            continue
        out += ["", f"## {reading.path} ({reading.kind})"]
        for entry in reading.entries:
            number += 1
            out += ["", f"### {number}. {entry.where}", "",
                    f"**Text.** {one_line(plain(entry.text)) or '(none)'}"]
            out += [f"\n**Note.** {note}" for note in entry.notes]
            if not entry.marked:
                out.append("\n**UNMARKED.** No passage is named for this note.")
            if entry.reason:
                out.append(f"\n**No source.** {entry.reason}")
            for key in entry.keys:
                row = known.get(key)
                if row is None:
                    out.append(f"\n**{key}** is NOT IN THE PACK.")
                    continue
                out.append(f"\n**{key}** {row.get('author')}, "
                           f"{row.get('work')}, {row.get('locus')}")
                if key in printed:
                    out.append(f"\nFull text at entry {printed[key]}. "
                               f"Says: {row.get('says')}")
                    continue
                printed[key] = number
                if "withheld" in row:
                    out.append(f"\nText withheld: {row['withheld']}")
                if _filled(row, "original"):
                    out.append("\n" + _quoted(row["original"]))
                if _filled(row, "english"):
                    out.append(f"\nEnglish ({row.get('translation')}):\n\n"
                               + _quoted(row["english"]))
                out.append(f"\nSays: {row.get('says')}")
                if _filled(row, "limits"):
                    out.append(f"\nLimits: {row['limits']}")
            for quote in quotations(entry.text):
                verdict = texts.judge(quote, entry.keys)
                if verdict == "altered" or (
                        verdict == "elsewhere" and entry.keys and not spanish):
                    label = ("Altered quotation" if verdict == "altered"
                             else "Quotation from elsewhere")
                    out.append(f"\n**{label}.** "
                               f"\u201c{one_line(plain(quote))}\u201d")
    unmarked = sum(not entry.marked for reading in readings
                   for entry in reading.entries)
    out.insert(1, f"\n{number} entries, {len(printed)} passages, "
                  f"{unmarked} unmarked notes.")
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check")
    sheet = commands.add_parser("worksheet")
    for command in (check, sheet):
        command.add_argument("--root", type=Path, default=DEFAULT_ROOT)
        command.add_argument("--provider", required=True)
        command.add_argument("--document", required=True)
        command.add_argument("--edition", choices=EDITIONS,
                             required=command is sheet)
    check.add_argument("--phase", choices=("research", "content"),
                       required=True)
    check.add_argument("--only", choices=("passages", "bindings"),
                       help="research phase: `passages` judges the words, "
                            "`bindings` the source_id that registration "
                            "fills in; without it, both")
    sheet.add_argument("--output", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        leaf = leaf_path(root, args.provider, args.document)
        if args.command == "worksheet":
            text = worksheet(leaf, root, args.edition)
            if args.output:
                args.output.parent.mkdir(parents=True, exist_ok=True)
                args.output.write_text(text, encoding="utf-8")
                print(args.output)
            else:
                print(text, end="")
            return 0
        if args.phase == "research":
            found = check_research(leaf, root)
            notes, summary = found.notes, found.summary
            problems = ([] if args.only == "bindings" else found.passages) + (
                [] if args.only == "passages" else found.bindings)
        else:
            if args.only:
                parser.error("--only belongs to --phase research")
            problems, notes, summary = check_content(
                leaf, root, (args.edition,) if args.edition else EDITIONS)
    except (OSError, ValueError) as exc:
        print(f"source-pack error: {exc}", file=sys.stderr)
        return 1
    for note in notes:
        print(f"source-pack note: {note}")
    for problem in problems:
        print(f"source-pack error: {problem}", file=sys.stderr)
    if not problems:
        print(f"source-pack {args.phase}: {summary}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
