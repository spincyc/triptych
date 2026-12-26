"""What the Catena publishes for a reader: chapter shards, text parts, authors.

`_catena.py` decides what is held, by whom, on which verses and in what order.
This module decides how that is cut up for a browser and what each row says about
itself before it is opened. Nothing here reads the source tree: every function
takes records the caller already holds, so the two producers that must agree on
where a passage's words live (`_catena.py structure`, which writes the text
parts, and `source-reader structure`, which leaves a stub behind) call the same
function over the same records.

`guidance/web-data.md` owns the layout and `guidance/catena.md` the rules.
"""
from __future__ import annotations

from collections import Counter, defaultdict
import re
from typing import Any, Callable, Iterable

import _gzip_packs

CHAPTER_PACKS_SCHEMA = "triptych-catena-chapter-packs/v1"
TEXT_PARTS_SCHEMA = "triptych-catena-text-parts/v1"
AUTHORS_SCHEMA = "triptych-catena-authors/v1"
CHAPTERS_DIRECTORY = "chapters"
PARTS_DIRECTORY = "parts"
AUTHORS_NAME = "authors.json.gz"
CHAPTERS_PREFIX = f"structure/catena/{CHAPTERS_DIRECTORY}/"
PARTS_PREFIX = f"structure/catena/{PARTS_DIRECTORY}/"
SUFFIX = ".json.gz"

# One part is what opening one passage costs. The bound is on compressed bytes
# and is asserted on every part written; the cut itself is made on the size of
# the words, which both producers can measure without compressing anything.
PART_LIMIT = 256 * 1024
PART_WEIGHT = 560 * 1024
PASSAGE_WEIGHT = 700

# One chapter's record on the wire, asserted the same way. Only Genesis 1,
# with ten times the rows of an ordinary chapter, comes near it; the limit is
# set so that its opening words are not cut shorter than those elsewhere.
CHAPTER_LIMIT = 240 * 1024
OPENING_LIMIT = 180
OPENING_STEPS = (OPENING_LIMIT, 160, 140, 120, 100, 90, 80, 70, 60, 50, 40)


class ProductsError(ValueError):
    """A record that may not be published as it stands."""


# ---------------------------------------------------------------------------
# Order
# ---------------------------------------------------------------------------


def locator_key(locator: Any) -> tuple:
    """Sort 1.2 before 1.10: digits compare as numbers, the rest as text."""
    return tuple(
        (0, int(part), "") if part.isdigit() else (1, 0, part.casefold())
        for part in re.findall(r"\d+|\D+", str(locator or ""))
    )


def lead_year(value: Any) -> int | None:
    """The harvest writes a lead's year as text. It is a number or it is nothing."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    text = str(value or "").strip()
    return int(text) if re.fullmatch(r"-?\d{1,4}", text) else None


# ---------------------------------------------------------------------------
# Opening words
# ---------------------------------------------------------------------------

_NUMBER = r"\d{1,4}[a-z]?(?:\s*(?:,|and|et|[-–—&])\s*\d{1,4}[a-z]?)*"
# A marker is apparatus printed ahead of the words: a section number, a bracketed
# reference, a chapter or verse label. Each alternative consumes only the marker.
_MARKERS = re.compile(
    r"(?:"
    r"\[[^\[\]]{0,60}(?:\d|homil|psalm|argum|prolog|prooem|prefac)[^\[\]]{0,60}\][\s.:]*"
    r"|\((?=[^()]{0,60}\d)[^()]{0,24}\b(?:vv?|vers?|verses?|versus|cap|ch)\b[^()]{0,40}\)[\s.:]*"
    r"|(?:synopsis of the chapter|synopsis capitis|ibid\.|prologue\.|prologus\.|argument\.|argumentum\.)[\s.:—–-]*"
    r"|(?:caput|capitulum|cap\.|chapter|liber|lib\.|homilia|homily|sermo|quaestio|question)\s+"
    r"(?:[ivxlcdm]+|\d+)\b\s*[.:—–-]+\s*"
    r"|(?:§+|¶)\s*" + _NUMBER + r"[\s.:)—–-]*"
    r"|(?:verses?|vers\.|ver\.|versus|v\.|vv\.)\s*" + _NUMBER
    + r"(?:\s*[.:,—–-]+\s*(?!\d)|\s+(?-i:(?=[\"“‘«(]|[A-Z])))"
    r"|" + _NUMBER + r"\s*[.):]+(?:\s*[—–-]+)?\s+"
    r"|\d{1,3}\s+(?!(?:tim|cor|thess|pet|jo|ioa|sam|kings|reg|chron|par|esd|ezr|mac)[a-z]*\b)"
    r"(?-i:(?=[\"“‘'«(]*[^\W\d_a-z]))"
    r"|[α-ωϛϟϡ]{1,4}[ʹ´΄]\s*\.?\s+"
    r"|[\s.,;:—–*•|·-]+"
    r")",
    re.I,
)
# Lapide.org heads each unit "Verse 20: She Received a Kid 20. SHE RECEIVED A
# KID" and then begins again with the printed number and lemma.
_VERSE_HEADING = re.compile(
    r"(?:verses?|versets?|vers[ií]culos?)\s+(" + _NUMBER + r")\s*(?:[.:]\s*(?P<title>.{0,260}?))?\s*"
    r"(?:(?:verses?|vers[ií]culos?)\s+)?(?<!\d)\1(?:\s*(?:,|and|y|[-–—&])\s*\d{1,4})*\s*[.:]\s+",
    re.I | re.S,
)
_VERSE_TITLE = re.compile(r"(?:verses?)\s+" + _NUMBER + r"\s*:\s*", re.I)
_SENTENCE_STARTERS = frozenset(
    "A An And As At Because But By First For From He Hence Here His How I If In It "
    "Morally Mystically Note On Others Or She Since So Some That The Then There These They This Those "
    "Thus To Tropologically Allegorically We What When Where Which Who With You".split()
)
_TITLE_SMALL = frozenset(
    "a an and as at but by for from he her him his i in into is it its me my nor not of on or our "
    "shall she so than that the thee their them then they this thou thy to unto up upon us was we "
    "were with ye you your".split()
)


def _bare(word: str) -> str:
    return word.strip("“”\"'‘’«»,;:.()[]!?—–-")


def _after_title(text: str) -> str:
    """Pass over a title-case heading where the words after it plainly begin.

    They begin at a quotation, at a lemma set in capitals, or at a capitalised
    small word followed by running prose: inside such a heading a small word is
    set small. Where none of these is found the heading stands. These are the
    edition's words, and losing the author's would be the worse mistake.
    """
    words = [(m.group(0), m.start()) for m in re.finditer(r"\S+", text[:320])]

    def running(at: int) -> int:
        following = [_bare(word) for word, _ in words[at + 1:at + 6]]
        return sum(1 for word in following if word[:1].islower() and word not in _TITLE_SMALL)

    def capitals(at: int) -> bool:
        pair = [_bare(word) for word, _ in words[at:at + 2]]
        return len(pair) == 2 and all(word.isupper() for word in pair) and len("".join(pair)) > 2

    for at in range(1, len(words) - 4):
        word = words[at][0]
        if word[0] in "“\"«" or (capitals(at) and not _bare(words[at - 1][0]).isupper()):
            return text[words[at][1]:]
        if at > 1 and _bare(word) in _SENTENCE_STARTERS and running(at) >= 2:
            return text[words[at][1]:]
        if running(at) >= 3:
            break
    return text


def opening_words(text: Any, limit: int = OPENING_LIMIT) -> str:
    """The first words of a passage, without the number or heading set above them.

    Nothing is added, not even an ellipsis, and nothing inside the words is
    changed but the width of white space.
    """
    held = " ".join(str(text or "").split())
    rest = held
    for _ in range(8):
        heading = _VERSE_HEADING.match(rest)
        if heading and heading.end() < len(rest):
            rest = rest[heading.end():]
            continue
        titled = _VERSE_TITLE.match(rest)
        if titled:
            rest = _after_title(rest[titled.end():])
            continue
        marker = _MARKERS.match(rest)
        if not marker or not marker.end():
            break
        rest = rest[marker.end():]
    return cut_words(rest or held, limit)


def cut_words(words: str, limit: int) -> str:
    """As many whole words as fit; an opening cut twice is the same as one cut once."""
    if len(words) <= limit:
        return words
    cut = words.rfind(" ", 0, limit + 1)
    return words[:cut if cut > 0 else limit].rstrip()


# ---------------------------------------------------------------------------
# Where a passage's words are kept
# ---------------------------------------------------------------------------


def components(links: Iterable[tuple[str, Iterable[str]]]) -> dict[str, str]:
    """Which rows are joined by these links: id -> the id its group is named by.

    The joins are the authored `english_versions` links and nothing else. The
    group is named by its first member in the order given, so a caller that
    passes reading order gets the same names on every build. With every link given,
    these are the rows whose words are kept in one text part; which of them are one
    passage is the narrower question that `passages_of` answers.
    """
    rows = [(one, list(others)) for one, others in links]
    order = {one: at for at, (one, _) in enumerate(rows)}
    parent = {one: one for one in order}

    def find(one: str) -> str:
        while parent[one] != one:
            parent[one] = parent[parent[one]]
            one = parent[one]
        return one

    for one, others in rows:
        for other in others:
            if other in parent:
                left, right = find(one), find(other)
                if left != right:
                    first, second = sorted((left, right), key=order.__getitem__)
                    parent[second] = first
    return {one: find(one) for one in order}


def part_weight(text: str) -> int:
    """What a passage adds to a part, measured without compressing it."""
    return len(text.encode("utf-8")) + PASSAGE_WEIGHT


def reading_key(row: dict[str, Any]) -> tuple:
    """Rule 7's order, then the work's own: position in Scripture, then locator."""
    extent = row["extent"]
    return (
        row["date"] is None,
        0 if row["date"] is None else row["date"],
        row["author"],
        row["work"],
        extent["first_chapter"],
        extent["first_verse"],
        locator_key(row["locator"]),
        row["id"],
    )


def part_plan(
    rows: Iterable[dict[str, Any]],
    weight: Callable[[str], int],
    homes: Iterable[tuple[str, int]] | None = None,
) -> dict[str, tuple[str, int, int]]:
    """Give every passage its text part: id -> (book token, chapter, part number).

    `rows` stand in reading order and carry `id`, `home` (token and chapter of
    the first recorded extent) and `links`. The versions of one passage share the
    home of the first of them and are never divided between two parts. The
    result is in the order the parts are written.

    `homes` limits the answer to some chapters, and `weight` is asked only about
    those, so one book can be built without reading every passage of the corpus.
    A chapter's parts are the same either way.
    """
    rows = list(rows)
    wanted = None if homes is None else set(homes)
    group = components((row["id"], row["links"]) for row in rows)
    members: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        members[group[row["id"]]].append(row)
    plan: dict[str, tuple[str, int, int]] = {}
    number: dict[tuple[str, int], int] = {}
    filled: dict[tuple[str, int], int] = {}
    for held in members.values():
        token, chapter = home = tuple(held[0]["home"])
        if wanted is not None and home not in wanted:
            continue
        heavy = sum(weight(row["id"]) for row in held)
        if home not in number:
            number[home], filled[home] = 1, 0
        elif filled[home] + heavy > PART_WEIGHT:
            number[home], filled[home] = number[home] + 1, 0
        filled[home] += heavy
        for row in held:
            plan[row["id"]] = (token, chapter, number[home])
    return plan


def part_name(place: tuple[str, int, int], folders: dict[str, str], width: int) -> str:
    """`01-gen/001-2`: what a row carries, and with the prefix and suffix, a path."""
    token, chapter, number = place
    return f"{folders[token]}/{chapter:0{width}d}-{number}"


def part_path(name: str) -> str:
    return f"{PARTS_PREFIX}{name}{SUFFIX}"


def _member(key: str, value: Any) -> bytes:
    canonical = _gzip_packs.canonical_json_bytes
    return canonical(key).removesuffix(b"\n") + b":" + canonical(value).removesuffix(b"\n")


def part_bytes(name: str, entries: Iterable[tuple[str, dict[str, Any]]]) -> bytes:
    """One part, its passages in reading order so that versions compress together."""
    entries = list(entries)
    for identifier, entry in entries:
        if not str(entry.get("text") or "").strip():
            raise ProductsError(f"{identifier}: no text to publish in part {name}")
    body = _gzip_packs.gzip_bytes(
        b"{" + b",".join(_member(key, entry) for key, entry in entries) + b"}\n"
    )
    if len(body) > PART_LIMIT:
        raise ProductsError(f"text part {name} is {len(body)} bytes; the limit is {PART_LIMIT}")
    return body


def chapter_bytes(record: dict[str, Any], openings: dict[str, str]) -> bytes:
    """One chapter's shard, its openings as long as the size limit allows.

    `openings` holds the `opening_words` of the rows that carry one. A chapter whose
    openings do not all fit has every one of them cut to the same shorter length.
    """
    for limit in OPENING_STEPS:
        rows = [
            {**row, "opening": cut_words(openings[row["id"]], limit)} if row["id"] in openings else row
            for row in record["fragments"]
        ]
        body = _gzip_packs.gzip_bytes(
            _gzip_packs.canonical_json_bytes({**record, "fragments": rows})
        )
        if len(body) <= CHAPTER_LIMIT:
            return body
    raise ProductsError(
        f"{record.get('token')} {record.get('chapter')}: {len(body)} bytes with the shortest "
        f"openings; the limit is {CHAPTER_LIMIT}"
    )


def carries_opening(row: dict[str, Any]) -> bool:
    """English, or a passage with no English version to open in its place."""
    return row.get("language") == "en" or not row.get("english_versions")


def links_of(row: dict[str, Any]) -> list[tuple[str, bool]]:
    """The English versions of a row, each with whether it renders the whole."""
    return [(link["passage_id"], link["coverage"] == "whole") for link in row.get("english_versions") or ()]


def passages_of(rows: Iterable[tuple[str, Iterable[tuple[str, bool]]]]) -> dict[str, tuple[str, ...]]:
    """The passages each of these rows is a version of: id -> their names, from `links_of`.

    Only a `whole` link joins rows into one passage. A version tied by `excerpt` is
    shown under every original it serves, never joins them, and is not counted as a
    passage of its own when at least one of its originals is in the chapter.

    `catena-passages.js` has the same rule in the same words, so that what is counted
    here is what the page shows. Where the rows given are a book's or a work's, read
    that for the chapter. A passage is named by its first row.
    """
    rows = [(one, list(links)) for one, links in rows]
    group = components((one, [other for other, whole in links if whole]) for one, links in rows)
    joined = Counter(group.values())
    serves: dict[str, dict[str, None]] = {}
    for one, links in rows:
        for other, whole in links:
            if not whole and other in group and group[other] != group[one]:
                serves.setdefault(other, {})[group[one]] = None
    return {
        one: (*(() if one in serves and joined[name] == 1 else (name,)), *serves.get(one, ()))
        for one, name in group.items()
    }


def count_passages(rows: Iterable[tuple[str, Iterable[tuple[str, bool]]]]) -> int:
    return len({name for names in passages_of(rows).values() for name in names})


def passages_among(rows: Iterable[dict[str, Any]]) -> int:
    """How many passages these rows are, counting the versions of one as one."""
    return count_passages((row["id"], links_of(row)) for row in rows)


# ---------------------------------------------------------------------------
# How a passage stands to the chapter it is shown under
# ---------------------------------------------------------------------------

DIRECT, PASSING, BOOKWIDE = "direct", "passing", "bookwide"
BOOKWIDE_CHAPTERS = 3
SUBJECT_SHARE = 0.5
SUBJECT_FLOOR = 20
# A sermon, a homily or an answered question is short, and is on the text it opens.
_ON_ONE_TEXT = re.compile(r"^(?:in\b|sermo|homil|quaestion|epistula \d)", re.I)
ONE_TEXT_FLOOR = 3

# Titles that name a body of books, or one whose usual form carries no number. A collection is spelled by its
# first and last book in canonical order, so no list here can lose a member.
_COLLECTIONS = (
    (re.compile(r"\bpsalm", re.I), "Ps", "Ps"),
    (re.compile(r"\bthessalonicens", re.I), "1Thess", "2Thess"),
    (re.compile(r"\bad timotheum\b", re.I), "1Tim", "2Tim"),
    (re.compile(r"\bheptateuch", re.I), "Gen", "Judg"),
    (re.compile(r"\boctateuch", re.I), "Gen", "Ruth"),
    (re.compile(r"\bpentateuch", re.I), "Gen", "Deut"),
    (re.compile(r"\b(?:libr\w+ regnorum|librum? regum|libros regum|kingdoms|books? of kings)\b", re.I), "1Kings", "4Kings"),
    (re.compile(r"\b(?:paralipomen|chronicles)", re.I), "1Par", "2Par"),
    (re.compile(r"\b(?:xii|duodecim|twelve|minor|minores)\b.{0,20}\b(?:prophet|minor)", re.I), "Os", "Mal"),
    (re.compile(r"\bprophetas minores\b", re.I), "Os", "Mal"),
    (re.compile(r"\b(?:catholicas|catholic epistles|canonicas|canonical epistles)\b", re.I), "James", "Jude"),
    (re.compile(r"\bevangeli(?:a|orum|starum)\b|\beuangeliorum\b|\bgospels\b", re.I), "Matt", "John"),
    (re.compile(r"\b(?:pauli epistolas|epistolas pauli|epistulas pauli|pauline epistles|epistles of (?:st\.? |saint )?paul)\b", re.I), "Rom", "Heb"),
    (re.compile(r"\bepist[ou]las et acta\b|\bacta et epist[ou]las\b|\bacts and epistles\b", re.I), "Acts", "Jude"),
    (re.compile(r"\b(?:old testament|vetus testamentum|veteris (?:et novi )?testamenti)\b", re.I), "Gen", "2Mach"),
    (re.compile(r"\b(?:new testament|novum testamentum|novi testamenti)\b", re.I), "Matt", "Apoc"),
)


def subject_books(
    titles: Iterable[str],
    homes: Counter,
    recorded: Iterable[str],
    canon_order: list[str],
    named: Callable[[str], set[str]],
) -> frozenset[str]:
    """The books a work is about, decided once for the work.

    Three grounds, any of which is enough: `work-extents.yaml` records that the
    work expounds the book straight through; the work's own title names the book
    or a body of books it belongs to; or more than half of the work's held
    passages are primarily on it, where enough are held for a half to mean
    anything (three for a sermon or a homily). A work with none of these - De civitate Dei, say - has no book for
    its subject, and everything it says of Scripture is said in passing.
    """
    found = set(recorded)
    titles = list(titles)
    for title in titles:
        found |= named(title)
        for pattern, first, last in _COLLECTIONS:
            if pattern.search(title) and first in canon_order and last in canon_order:
                found.update(canon_order[canon_order.index(first):canon_order.index(last) + 1])
    total = sum(homes.values())
    short = bool(titles) and bool(_ON_ONE_TEXT.match(titles[0]))
    if total >= (ONE_TEXT_FLOOR if short else SUBJECT_FLOOR):
        found.update(token for token, count in homes.items() if count > total * SUBJECT_SHARE)
    return frozenset(found)


def is_bookwide(extent: dict[str, Any], last_chapter: int, last_verse: int | None) -> bool:
    """The whole book, or more of it than a comment on a passage covers."""
    if extent["last_chapter"] - extent["first_chapter"] + 1 > BOOKWIDE_CHAPTERS:
        return True
    return (
        (extent["first_chapter"], extent["first_verse"]) <= (1, 1)
        and extent["last_chapter"] >= last_chapter
        and (last_verse is None or extent["last_verse"] >= last_verse)
    )


def relation(
    extents: Iterable[dict[str, Any]], token: str, chapter: int,
    subjects: frozenset[str], last_chapter: int, last_verse: int | None,
) -> str:
    """Direct comment, a passing mention, or a word on the book as a whole."""
    here = [
        extent for extent in extents
        if extent["token"] == token and extent["first_chapter"] <= chapter <= extent["last_chapter"]
    ]
    if here and all(is_bookwide(extent, last_chapter, last_verse) for extent in here):
        return BOOKWIDE
    return DIRECT if token in subjects else PASSING


# ---------------------------------------------------------------------------
# Who made a translation
# ---------------------------------------------------------------------------

HUMAN, MACHINE, MACHINE_ASSISTED = "human", "machine", "machine-assisted"
TRANSLATION_KINDS = (HUMAN, MACHINE, MACHINE_ASSISTED)

_MODEL = re.compile(
    r"\b(?:claude (?:opus|sonnet|haiku|ai\b|code)|claude\s*(?:\(|,|$)|with claude\b|using claude\b|"
    r"claude-[a-z0-9-]+|chatgpt|gpt-?\d|openai|anthropic|gemini \d|deepl\b|google translate|"
    r"ai model|language model|machine translation|machine-translated|ai translation|ai-generated|ai-translated)",
    re.I,
)
_ASSISTED = re.compile(r"\b(?:ai|machine|computer)[- ]assisted\b", re.I)
# A sentence elsewhere in the record that puts a credited person's authorship of
# the translation in doubt. It never decides the kind; it withholds one.
_DOUBTED = re.compile(
    r"\b(?:ai|machine|automatic|automated|computer)[- ](?:assisted |generated |produced |made )?translat"
    r"|\btranslat\w+ (?:in)?to \w+ by (?:claude|chatgpt|gpt)|\btranslat\w+ (?:by|with|using) (?:claude|chatgpt|gpt)",
    re.I,
)
_LANGUAGE_CODES = {"english": "en", "spanish": "es", "latin": "la", "greek": "grc", "french": "fr"}
_STEP = re.compile(r"\bto (english|spanish|latin|greek|french)\b", re.I)
_NAMED_STEP = re.compile(r"\b(english|spanish|latin|greek|french)\b.{0,12}\bfrom\b", re.I)

# A credit that names no one: a publisher, a body, or the statement that nobody
# is named. It is evidence of a human translator only when the printing is older
# than machine translation.
_NO_PERSON = re.compile(
    r"\b(?:anonymous|unidentified|uncredited|unrecorded|unnamed|unknown|various|several|translators|members?|"
    r"scholars|contributors|community|fathers of|institute|institut\w*|press|project|society|foundation|"
    r"faith|index|scriptura|reading room|sabbatismus|inversiones|editorial|publish\w*|\w+\.(?:org|com|net)|"
    r"website|database|team|staff|priest of|version in|edition)\b|sermonindex",
    re.I,
)
_PERSON = re.compile(
    r"^(?:[A-Z][\w’'.-]*|de|del|della|di|da|van|von|of|la|le|y)"
    r"(?:[ ,]+(?:[A-Z][\w’'.-]*|de|del|della|di|da|van|von|of|la|le|y|third))*$"
)
# Printed collections of the nineteenth century, named in records whose `date`
# is that of the electronic text.
_PRINTED_SERIES = re.compile(
    r"\b(?:ante-nicene|nicene and post-nicene|npnf|library of (?:the )?fathers|maurist|dominican province)\b", re.I
)
MACHINE_ERA = 1950
# "Anonymous ancient translator", "Anonymous translator, fourth or fifth century".
# Nobody knows the name, and everybody knows that it was not a machine.
_ANCIENT = re.compile(
    r"\bancient\b|\b(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|"
    r"thirteenth|fourteenth|fifteenth|sixteenth|seventeenth|eighteenth|nineteenth)[- ]century\b",
    re.I,
)


def _printed_before_machines(edition: dict[str, Any], credits: Iterable[str]) -> bool:
    """An old date, or an old series where the date is the electronic text's own."""
    credited = " ".join(credits)
    years = re.findall(r"(?<!\d)1[4-9]\d\d(?!\d)", f"{edition.get('date') or ''} {credited}")
    if any(int(year) < MACHINE_ERA for year in years):
        return True
    return bool(_PRINTED_SERIES.search(f"{credited} {edition.get('publication') or ''}"))


def translation_kind(edition: dict[str, Any], translators: Iterable[str] | None = None) -> str | None:
    """Whether a person or a machine made this translation, as its record says.

    The one place this is decided. `translators` narrows the edition's roster to
    the hands credited with one passage. The answer is None where the record does
    not establish it, and the check reports every such edition: a page may say
    that the translator is not recorded, and may never assume a human one.
    """
    credits = [str(one).strip() for one in (
        edition.get("translators") if translators is None else translators) or () if str(one).strip()]
    language = str(edition.get("language") or "").casefold()

    def into(credit: str) -> str:
        step = _STEP.search(credit) or _NAMED_STEP.search(credit)
        return _LANGUAGE_CODES[step.group(1).casefold()] if step else language

    # The Latin between Origen and an English version is an earlier step, not ours.
    credits = [one for one in credits if into(one) == language]
    title = str(edition.get("title") or "")
    if any(_ASSISTED.search(one) for one in credits) or _ASSISTED.search(title):
        return MACHINE_ASSISTED
    machines = [one for one in credits if _MODEL.search(one)]
    people = [
        one for one in credits
        if one not in machines and not _NO_PERSON.search(one)
        and _PERSON.match(re.sub(r"\s*\([^()]*\)", "", one).strip())
    ]
    if machines:
        return MACHINE_ASSISTED if people else MACHINE
    if _MODEL.search(title):
        return MACHINE_ASSISTED if people else MACHINE
    if any(_ANCIENT.search(one) for one in credits):
        return HUMAN
    if _DOUBTED.search(f"{edition.get('publication') or ''} {edition.get('notes') or ''}"):
        return None
    if people or (credits and _printed_before_machines(edition, credits)):
        return HUMAN
    return None


# ---------------------------------------------------------------------------
# The author index
# ---------------------------------------------------------------------------


# What every row of a work says alike, so that one of them can say it for the work.
WORK_FIELDS = ("author", "work", "date_text", "first_published")


class AuthorIndex:
    """Every author held, their works, and where in Scripture each is held.

    Books are added one at a time, and of a row only what is counted is kept.
    Every count is of passages, as `passages_of` has them. `english`
    says how many of a work's passages can be read in a translation of each kind;
    a passage with a human and a machine version is counted under both, and
    `original` counts those the author wrote in English.
    """

    def __init__(self) -> None:
        self.held: dict[str, dict[str, Any]] = {}
        self.links: dict[str, dict[str, list[tuple[str, bool]]]] = {}  # by book, and of a row that has any

    def add(self, token: str, rows: Iterable[dict[str, Any]], standing: dict[int, list[str]]) -> None:
        """One book: its rows, and which of them stand on each chapter."""
        work_of = {}
        links = self.links.setdefault(token, {})
        for row in rows:
            identifier = row["id"]
            work_of[identifier] = work = self.held.setdefault(row["work_id"], {
                "rows": {}, "places": {},
                "row": {name: row[name] for name in WORK_FIELDS if name in row}})
            english = None
            if row["language"] == "en":
                english = "original" if row["voice"] == "original" else row.get("translation_kind") or "unrecorded"
            work["rows"][identifier] = row["date"], row["language"], english
            if row.get("english_versions"):
                links[identifier] = links_of(row)
        for chapter, ids in sorted(standing.items()):
            for identifier in ids:
                place = work_of[identifier]["places"].setdefault(token, {})
                place.setdefault(int(chapter), []).append(identifier)

    def record(
        self, works: dict[str, dict[str, Any]], person_of: Callable[[str], dict[str, Any] | None],
    ) -> dict[str, Any]:
        return _author_record(self.held, self.links, works, person_of)


def _author_record(
    held: dict[str, dict[str, Any]], links: dict[str, dict[str, list[tuple[str, bool]]]],
    works: dict[str, dict[str, Any]], person_of: Callable[[str], dict[str, Any] | None],
) -> dict[str, Any]:
    everywhere: dict[str, list[tuple[str, bool]]] = defaultdict(list)
    for book in links.values():
        for one, found in book.items():
            everywhere[one] += found
    people: dict[str, dict[str, Any]] = {}
    for work_id, work in held.items():
        row = work["row"]
        person = person_of(row["author"])
        if person is None:
            raise ProductsError(f"{work_id}: {row['author']!r} is not in the author-standing registry")
        author = people.setdefault(person["id"], {
            "person_id": person["id"],
            "name": person["name"],
            "names": set(person.get("names") or ()),
            "died": person.get("died") or "",
            "standing": person.get("standing") or "",
            "works": [],
        })
        author["names"].add(row["author"])
        english: dict[str, set[str]] = defaultdict(set)
        passages = passages_of((one, everywhere.get(one, ())) for one in work["rows"])
        dates = set()
        for one, (date, _, kind) in work["rows"].items():
            if date is not None:
                dates.add(date)
            if kind:
                english[kind].update(passages[one])
        author["works"].append({
            "work_id": work_id,
            "title": row["work"],
            "date": min(dates) if dates else None,
            **({"date_last": max(dates)} if len(dates) > 1 else {}),
            **{name: row[name] for name in ("date_text", "first_published") if row.get(name)},
            "kind": str((works.get(work_id) or {}).get("work_type") or ""),
            "languages": sorted({language for _, language, _ in work["rows"].values()}),
            "passages": len(set().union(*passages.values())),
            "english": {kind: len(found) for kind, found in sorted(english.items())},
            "books": [
                {"token": token, "chapters": [
                    [chapter, count_passages((one, links[token].get(one, ())) for one in ids)]
                    for chapter, ids in sorted(chapters.items())
                ]}
                for token, chapters in work["places"].items()
            ],
        })
    for author in people.values():
        author["names"] = sorted(author["names"] - {author["name"]})
        author["works"].sort(key=lambda work: (
            work["date"] is None, work["date"] or 0, work["title"], work["work_id"]))
    return {
        "schema": AUTHORS_SCHEMA,
        "authors": sorted(people.values(), key=lambda one: (one["name"], one["person_id"])),
    }
