"""The Scriptural Date and Location page, generated whole.

The maintainer's decision of 2026-11-04: the Scriptural Date and Location page
of a proper study "is meant to be deterministic, not derived by agents". This
module is that page. It projects, and only projects:

- the leaf's chronology record (the dossier `tools/tpt proper-chronology
  record` writes as `research/chronology.toml`) through the orientation-v3
  rows and table that `_proper_chronology` already generates, or their
  orientation-v4 reader form where the leaf declares it;
- the corpus's own orientation metadata (episode descriptions, settings and
  their sources) carried on those rows; and
- the source library's bibliographic labels for every cited source id.

Two variants share one row model. ``section`` is the expansive study's terminal
appendix: heading, a fixed introduction, the complete table, and evidence notes
for every row. ``page`` is the concise study's physical page 2: heading, the
same table, a fixed legend and a fixed pointer to the expansive section.
A one- or two-document guide, whose page 2 must stay one page, takes the other
two: ``sheet`` (the table with its legend, pointing to the appendix) on page 2
and ``evidence`` (the same notes) as a terminal appendix before its scope
appendix.

Nothing here is written by an author and nothing here refers to a row by its
position: a note is headed by exactly the Passage cell the table prints, so a
book is named one way on the whole page (the table's abbreviation, and the
corpus's own subject wording, which calls Revelation the Apocalypse). Absent
states are printed as what they are -- research pending, undated in tradition,
no calendar formulary, no reviewed appointment input -- never filled.
"""

from __future__ import annotations

import os
import re
import tomllib
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

import _chronology
import _proper_chronology as wiring

PROJECTION = "scriptural-date-location"
VERSION = 2
SECTION = "section"
PAGE = "page"
SHEET = "sheet"
EVIDENCE = "evidence"
VARIANTS = (SECTION, PAGE, SHEET, EVIDENCE)
EVIDENCE_HEADING = "Appendix: Evidence for the Scriptural Dates"
HEADING = "Scriptural Date and Location"
SECTION_LABEL = "sec:date-location"
EVIDENCE_LABEL = "sec:date-location-evidence"
ANNOTATIONS = wiring.ANNOTATIONS_RECORD.removesuffix(".tex")
TABLE = wiring.ORIENTATION_TABLE_RECORD.removesuffix(".tex")

# Every reader-facing sentence below is fixed text. Changing one changes every
# leaf at the next refresh, which is the point.
SECTION_INTRO = (
    "Each passage the Mass reads or sings from Scripture, in canonical order. "
    "The Context column distinguishes the event or setting, an attributed "
    "author's era, and the writing or formation of the text. The Date column "
    "gives calendar orientation. A proposal span summarizes the extent of "
    "numerical dates in the sources, including gaps between proposals. "
    "Undated occasions and events remain distinct from composition dates. "
    "The complete alternatives and their evidence follow the table."
)
EVIDENCE_INTRO = (
    "For each passage, as the Scriptural Date and Location table names it: what "
    "is dated, how the corpus "
    "weighs each answer, the source's own words, and the sources cited. A "
    "subject the corpus does not date is reported as such and given no date."
)
PAGE_LEGEND = (
    "\\emph{c.}: approximately. Proposal spans summarize numerical alternatives, "
    "including gaps between them. \\emph{Disputed}: no preferred answer. "
    "An author's era does not date a poem's occasion. "
    "\\emph{(derived)} marks a calculation from the sources."
)
SHEET_POINTER = (
    "The evidence for every date, with its sources, is set out in the "
    "appendix \\emph{Evidence for the Scriptural Dates}."
)
PAGE_POINTER = (
    "The evidence for every date, with its sources, is set out in the "
    "expansive study's section \\emph{Scriptural Date and Location}."
)

ABSENT = {
    wiring.NO_CALENDAR_FORMULARY: (
        "No passage is dated here. This proper is appointed by a rite rather "
        "than by a day, and the calendar sources the Scripture chronology "
        "corpus is queried through carry no formulary for it. That is a limit "
        "of those sources, not a statement that the rite appoints no "
        "Scripture, and no date is supplied from anywhere else."
    ),
    "appointment-input-pending": (
        "No passage is dated here yet. This proper's appointed citations have "
        "not been entered as a reviewed query input for the Scripture "
        "chronology corpus (research pending), so the corpus has been asked "
        "about no passage and no date is supplied from anywhere else."
    ),
    "no-scripture": (
        "No passage is dated here: the corpus resolved no appointed Scripture "
        "for this proper."
    ),
}

GAP_SENTENCES = {
    wiring.QUALIFICATION_PENDING: ("The corpus holds a date for this that it reports from another "
                                   "edition by exception, which is not printed until the corpus "
                                   "records the source's own qualification of it (research pending)."),
    "research-pending": "The chronology corpus has not yet dated this (research pending).",
    "undated-in-tradition": "The traditional chronology gives this no date (undated in tradition).",
    wiring.NONUNIFORM: "The appointed verses do not share one answer, so none is given for the passage as a whole.",
    "not-alignable": "The corpus cannot align this passage with a dated subject.",
    "textually-distinct": "The corpus holds this passage's text as distinct from the dated text.",
}
DISPOSITION_WORDS = {"preferred": "preferred", "alternate": "alternative", "disputed": "disputed"}

# orientation-v4 states the same things without production vocabulary ("the
# corpus", "research pending"): a reader is told what the sources give.
EVIDENCE_INTRO_V4 = (
    "For each passage, as the Scriptural Date and Location table names it: what "
    "is dated, how each answer is weighed, the source's own words, and the "
    "sources cited. Where no date is given, the page says so and supplies none."
)
GAP_SENTENCES_V4 = {
    wiring.QUALIFICATION_PENDING: ("A date for this is reported from another edition, and it is not "
                                   "printed until that source's own qualification of it is given."),
    "research-pending": "No date for this has yet been drawn from the sources.",
    "undated-in-tradition": "The traditional chronology gives this no date.",
    wiring.NONUNIFORM: GAP_SENTENCES[wiring.NONUNIFORM],
    "not-alignable": "This passage cannot be aligned with a dated subject.",
    "textually-distinct": "This passage's text is distinct from the dated text.",
}
ABSENT_V4 = {
    wiring.NO_CALENDAR_FORMULARY: (
        "No passage is dated here. This proper is appointed by a rite rather "
        "than by a day, and the calendar sources used here carry no formulary "
        "for it. That is a limit of those sources, not a statement that the "
        "rite appoints no Scripture, and no date is supplied from anywhere else."
    ),
    "no-scripture": "No passage is dated here: no appointed Scripture was found for this proper.",
}


# The page's fixed words in a publication outside the site's default language,
# keyed by tag (release/site-languages.toml derives the tag from the identity).
# Only the words the page itself writes are restated: the rows, the evidence
# notes and the table heads come from the chronology corpus and
# common/chronology-table.tex and stay in the corpus's English, which the
# introduction and legend say. A language without an entry here is refused.
PAGE_TEXT = {
    "es-US": {
        "heading": "Fecha y lugar de los textos bíblicos",
        "evidence-subheading": "Fundamento de cada fecha",
        "evidence-heading": "Apéndice: fundamento de las fechas bíblicas",
        "section-intro": (
            "Cada pasaje que la Misa lee o canta de la Sagrada Escritura, en orden "
            "canónico. La columna del contexto distingue el acontecimiento o el "
            "escenario, la época del autor al que se atribuye el texto y la redacción "
            "o formación del texto; la columna de la fecha da una orientación de "
            "calendario. Un intervalo de propuestas resume la extensión de las fechas "
            "numéricas que dan las fuentes, con los vacíos entre propuestas. Las "
            "ocasiones y los acontecimientos sin fecha se distinguen de las fechas de "
            "composición. Las notas que siguen a la tabla exponen las distintas "
            "propuestas y su fundamento. Por ahora, tanto la tabla como las notas "
            "se presentan en inglés."
        ),
        "evidence-intro": (
            "Para cada pasaje, tal como lo nombra la tabla: qué se fecha, cómo se "
            "pondera cada respuesta, las palabras de la fuente y las fuentes citadas. "
            "Donde no se da fecha, se dice así y no se suple ninguna."
        ),
        "legend": (
            "\\emph{c.}: aproximadamente. Los intervalos de propuestas resumen las "
            "alternativas numéricas, con sus vacíos. \\emph{Disputed}: sin respuesta "
            "preferida. La época de un autor no fecha la ocasión de un poema. "
            "\\emph{(derived)} señala un cálculo a partir de las fuentes. Las filas se "
            "presentan, por ahora, en inglés."
        ),
        "block-legend": (
            "\\emph{c.} = aproximadamente. Los intervalos pueden incluir vacíos; una "
            "fecha disputada (\\emph{disputed}) no tiene respuesta preferida. La época "
            "de un autor no fecha un poema. Las filas se presentan, por ahora, en inglés."
        ),
        "block-derived": " \\emph{(derived)} señala una fecha calculada.",
        "block-pointer": ("Fuentes: véase \\emph{Fecha y lugar de los textos bíblicos} en el "
                          "estudio completo."),
        "page-pointer": (
            "El fundamento de cada fecha, con sus fuentes, se expone en la sección "
            "\\emph{Fecha y lugar de los textos bíblicos} del estudio completo."
        ),
        "sheet-pointer": (
            "El fundamento de cada fecha, con sus fuentes, se expone en el apéndice "
            "\\emph{Fundamento de las fechas bíblicas}."
        ),
        "absent": {
            wiring.NO_CALENDAR_FORMULARY: (
                "Aquí no se fecha ningún pasaje. Este propio lo señala un rito y no un "
                "día, y las fuentes de calendario consultadas no contienen formulario "
                "para él. Es un límite de esas fuentes, no una afirmación de que el rito "
                "no señale Escritura, y no se suple ninguna fecha de otra parte."
            ),
            "appointment-input-pending": (
                "Todavía no se fecha aquí ningún pasaje. Las citas señaladas para este "
                "propio aún no se han registrado como consulta revisada del corpus "
                "cronológico, de modo que no se ha consultado ningún pasaje y no se "
                "suple ninguna fecha de otra parte."
            ),
            "no-scripture": (
                "Aquí no se fecha ningún pasaje: no se encontró Escritura señalada para "
                "este propio."
            ),
        },
    },
}


def page_text(document: str, root: Path, *, reader: bool) -> dict:
    """The page's fixed words for the identity's publication language."""
    import _site_languages

    table = root if (Path(root) / _site_languages.RECORD).is_file() else wiring.ROOT
    tag = _site_languages.publication_language(document, table)
    if tag == _site_languages.default_language(table).tag:
        return {
            "heading": HEADING,
            "evidence-subheading": "Evidence for each date",
            "evidence-heading": EVIDENCE_HEADING,
            "section-intro": SECTION_INTRO,
            "evidence-intro": EVIDENCE_INTRO_V4 if reader else EVIDENCE_INTRO,
            "legend": PAGE_LEGEND,
            "block-legend": (r"\emph{c.} = approximately. Spans can include gaps; disputed dates "
                             "have no preferred answer. An author's era does not date a poem."),
            "block-derived": r" \emph{(derived)} marks a calculated date.",
            "block-pointer": r"Sources: see \emph{Scriptural Date and Location} in the full study.",
            "page-pointer": PAGE_POINTER,
            "sheet-pointer": SHEET_POINTER,
            "absent": {**ABSENT, **ABSENT_V4} if reader else ABSENT,
        }
    if tag not in PAGE_TEXT:
        raise wiring.ChronologyWiringError(
            f"{document}: the Scriptural Date and Location page has no fixed text in {tag}")
    return PAGE_TEXT[tag]

# --- Source labels -------------------------------------------------------------


_ID_LINE_RE = re.compile(r'^id = "', re.M)
_SEGMENT_PART_RE = re.compile(r"[a-z0-9][a-z0-9-]*\Z")


def _direct_source_record(root: str, source: str) -> dict | None:
    """Resolve one canonical source-library TOML directly before any full walk."""
    import _document_schema
    candidate = _document_schema._canonical_source_path(Path(root), source)
    if candidate is None or not candidate.is_file():
        return None
    try:
        data = tomllib.loads(candidate.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, tomllib.TOMLDecodeError):
        return None
    return data if isinstance(data, dict) and data.get("id") == source else None


_ID_BYTES_RE = re.compile(rb'^\s*id\s*=\s*"([^"\\\r\n]+)"\s*(?:#[^\r\n]*)?$', re.M)


class _LazySourceRecords(dict):
    """Mapping from source id to parsed TOML, resolving directly before any full walk."""

    def __init__(self, root: str, paths: dict[str, str] | None = None):
        super().__init__()
        self._root = root
        self._paths: dict[str, str] | None = paths

    def _ensure_paths(self) -> dict[str, str]:
        if self._paths is None:
            self._paths = _scan_source_record_paths(self._root)
        return self._paths

    def _load(self, key: str) -> dict | None:
        if super().__contains__(key):
            return super().__getitem__(key)
        if self._paths is None:
            direct = _direct_source_record(self._root, key)
            if direct is not None:
                super().__setitem__(key, direct)
                return direct
        paths = self._ensure_paths()
        path_str = paths.get(key)
        if path_str is None:
            return None
        try:
            with open(path_str, "rb") as handle:
                data = tomllib.loads(handle.read().decode("utf-8"))
        except (OSError, UnicodeError, tomllib.TOMLDecodeError):
            return None
        super().__setitem__(key, data)
        return data

    def __contains__(self, key: object) -> bool:
        if not isinstance(key, str):
            return False
        if super().__contains__(key):
            return True
        if self._paths is not None:
            return key in self._paths
        return self._load(key) is not None

    def __len__(self) -> int:
        return len(self._ensure_paths())

    def __getitem__(self, key: str) -> dict:
        value = self._load(key)
        if value is None:
            raise KeyError(key)
        return value

    def get(self, key: str, default=None):
        if not isinstance(key, str):
            return default
        value = self._load(key)
        return default if value is None else value


def _extract_id(path_str: str) -> str | None:
    try:
        with open(path_str, "rb") as handle:
            head = handle.read(1024)
        match = _ID_BYTES_RE.search(head)
        if match is not None:
            return match.group(1).decode("utf-8")
        if b'id = "' not in head:
            with open(path_str, "rb") as handle:
                raw = handle.read()
            if b'id = "' not in raw:
                return None
            match = _ID_BYTES_RE.search(raw)
            if match is not None:
                return match.group(1).decode("utf-8")
            data = tomllib.loads(raw.decode("utf-8"))
        else:
            with open(path_str, "rb") as handle:
                data = tomllib.loads(handle.read().decode("utf-8"))
        ident = data.get("id")
        return ident if isinstance(ident, str) else None
    except (OSError, UnicodeError, tomllib.TOMLDecodeError):
        return None


def _scan_source_record_paths(root: str) -> dict[str, str]:
    import _document_schema
    existing = _document_schema._SOURCE_INDEX.get(Path(root))
    if existing is not None and not isinstance(existing, _document_schema._LazySourceIndex):
        return {ident: str(path) for ident, path in existing.items()}
    base = Path(root) / "src/sources/works"
    if not base.is_dir():
        return {}

    def scan(start: str) -> list[tuple[str, str]]:
        found: list[tuple[str, str]] = []
        stack = [start]
        while stack:
            current = stack.pop()
            try:
                listing = os.scandir(current)
            except OSError:
                continue
            with listing:
                for entry in listing:
                    if entry.is_dir(follow_symlinks=False):
                        stack.append(entry.path)
                    elif entry.name.endswith(".toml") and entry.is_file():
                        ident = _extract_id(entry.path)
                        if ident is not None:
                            found.append((entry.path, ident))
        return found

    top_dirs: list[str] = []
    items: list[tuple[str, str]] = []
    with os.scandir(base) as listing:
        for entry in listing:
            if entry.is_dir(follow_symlinks=False):
                top_dirs.append(entry.path)
            elif entry.name.endswith(".toml") and entry.is_file():
                ident = _extract_id(entry.path)
                if ident is not None:
                    items.append((entry.path, ident))
    counter = getattr(os, "process_cpu_count", None) or os.cpu_count
    workers = min(8, (counter() if callable(counter) else None) or 4)
    if workers > 1 and len(top_dirs) >= 8:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for batch in pool.map(scan, top_dirs):
                items.extend(batch)
    else:
        for directory in top_dirs:
            items.extend(scan(directory))
    items.sort(key=lambda row: row[0])
    paths: dict[str, str] = {}
    for path_str, identifier in items:
        paths[identifier] = path_str
    return paths


@lru_cache(maxsize=4)
def _source_records(root: str) -> dict[str, dict]:
    """Every source-library record, by id, read from the library's own tree."""
    base = Path(root) / "src/sources/works"
    if not base.is_dir():
        return _LazySourceRecords(root, {})
    return _LazySourceRecords(root)


@lru_cache(maxsize=4)
def _bible_titles(root: str) -> dict[str, str]:
    titles: dict[str, str] = {}
    base = Path(root) / "src/sources/bibles"
    if not base.is_dir():
        return titles
    for edition in sorted(base.iterdir()):
        index = edition / "index.yaml"
        if not index.is_file():
            continue
        match = re.search(r"^edition:\s*(.+?)\s*$", index.read_text(encoding="utf-8"), re.M)
        titles[edition.name] = match.group(1).strip("'\"") if match else edition.name
    return titles


@lru_cache(maxsize=1)
def _book_short_names() -> dict[str, str]:
    """Corpus locus token -> the table's own short book name ("Matt.", "Ps.").

    The period marks an abbreviation. "Kings" in "2 Kings." is a whole word of
    the book's own title, so it takes none (`wiring.reader_book_names`).
    """
    names = wiring.reader_book_names()
    return {book["token"]: names[book["name"]] for book in wiring._canon.books()}


def _locus(token_locus: str) -> str:
    """A corpus locus ("Matt.5.1") spelled as the table spells a citation."""
    match = re.fullmatch(r"([0-9]?[A-Za-z]+)\.([0-9]+)(?:\.([0-9]+))?", token_locus)
    if not match:
        return token_locus
    book = _book_short_names().get(match.group(1), match.group(1))
    if book == "Psalms":
        book = "Ps."
    return f"{book} {match.group(2)}" + (f":{match.group(3)}" if match.group(3) else "")


# orientation-v4's reader forms of library labels. An edition record's title
# names the exact delivery the repository holds (a Project Gutenberg file, an
# eBible.org module, a dated USCCB web state); a reader is given the book and
# its publisher's website in ordinary bibliographic form. Each entry is held to
# the labels every current leaf prints by
# `ReaderFormV4Tests.test_every_current_leaf_prints_no_production_vocabulary`.
READER_SOURCE_FORMS = (
    # Haydock's paratext uses entry numbers for the catalogue and printed
    # pages for the preface and chronological index.
    (re.compile(r"^SacredBooks\.([1-9][0-9]*)$"), r"Catalogue of the Sacred Books, no. \1"),
    (re.compile(r"^NTChronologicalIndex\.([1-9][0-9]*)$"), r"Chronological Index to the New Testament, p. \1"),
    (re.compile(r"^GalIntroduction\.([1-9][0-9]*)$"), r"Introduction to Galatians, p. \1"),
    (re.compile(r"^TitIntroduction\.([1-9][0-9]*)$"), r"Introduction to Titus, p. \1"),
    (re.compile(r"^HebIntroduction\.([1-9][0-9]*)$"), r"Introduction to Hebrews, p. \1"),
    (re.compile(r"^RomIntroduction\.([1-9][0-9]*)$"), r"Introduction to Romans, p. \1"),
    (re.compile(r",? Project Gutenberg eBook [0-9]+"), ""),
    (re.compile(r" \(eBible\.org [A-Za-z0-9-]+\)"), ""),
    (re.compile(r",? eBible\.org [A-Za-z0-9-]+"), ""),
    (re.compile(r"(?: —|:|,) USCCB (?:web state|online presentation)"),
     ", United States Conference of Catholic Bishops website"),
    (re.compile(r", USCCB online notes and introductions"),
     ", notes and introductions on the United States Conference of Catholic Bishops website"),
    (re.compile(r", English NPNF text as delivered by New Advent"),
     ", Nicene and Post-Nicene Fathers translation, New Advent website"),
    (re.compile(r"(?: —|,) New Advent (?:English )?web (?:presentation|delivery)"),
     ", New Advent website"),
    (re.compile(r" — eCatholic2000 full-text presentation"), ", eCatholic2000 website"),
    (re.compile(r",? physical HTML lines? [0-9]+(?:(?:,| and) [0-9]+)*"), ""),
    (re.compile(r"source-internal chronological calibration"), "the article's own chronology"),
    (re.compile(r"(?<=[0-9])-(?=[0-9])"), "–"),
)
_DOTTED_LOCUS_RE = re.compile(r"([0-9]?[A-Za-z]+)\.([0-9]+)(?:\.([0-9]+))?(?:-([0-9]+))?")
_SLUG_LOCUS_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)+")
_ROMAN_RANGE_RE = re.compile(r"\b([ivxlc]+)-([ivxlc]+)\b")
# A span a record quotes in straight marks ("article 'David, King,'"). The
# opening mark follows no letter or mark; an apostrophe between two letters
# ("'David's Psalms'") stays inside the span.
_QUOTED_SPAN_RE = re.compile(r"(?<![\w'’])'(?=[^\s'])((?:[^'\n]|(?<=\w)'(?=\w))*?[^\s'])'(?!\w)")
_URL_RE = re.compile(r"(https?://\S+)")


def _typographic_quotes(text: str) -> str:
    """Straight-quoted spans in typographic marks; apostrophes and URLs as written.

    TeX sets a straight ' as a closing mark at both ends of a span, so a
    passage record's "article 'David, King,'" printed ’David, King,’. The
    record keeps its ASCII (its fingerprint is bound); the reader form prints
    ‘David, King,’. An apostrophe in or after a word ("David's", "the
    Apostles' Creed") opens nothing, and a URL is never rewritten.
    """
    parts = _URL_RE.split(text)
    for index in range(0, len(parts), 2):
        parts[index] = _QUOTED_SPAN_RE.sub("‘\\1’", parts[index])
    return "".join(parts)


def reader_source_text(text: str) -> str:
    """A library label in `orientation-v4`'s reader form."""
    for pattern, replacement in READER_SOURCE_FORMS:
        text = pattern.sub(replacement, text)
    return _typographic_quotes(text)


def _reader_token(token: str) -> str | None:
    """A locus's book token, or the one canon token it uniquely abbreviates ("1K")."""
    tokens = [book["token"] for book in wiring._canon.books()]
    if token in tokens:
        return token
    matches = [candidate for candidate in tokens if candidate.startswith(token)]
    return matches[0] if len(matches) == 1 else None


def reader_locus(locus: str) -> str:
    """A passage record's locus as a reader cites it.

    A dotted corpus address ("Ps.70.1", "1K.21.1-15") is spelled as the page
    spells a citation ("Ps. 70:1", "1 Kings 21:1–15"); a file-name slug
    ("responsa-i-ix") is given as words ("responsa I–IX").
    """
    match = _DOTTED_LOCUS_RE.fullmatch(locus)
    token = _reader_token(match.group(1)) if match else None
    if match and token:
        book = _book_short_names().get(token, token)
        book = "Ps." if book == "Psalms" else book
        spelled = f"{book} {match.group(2)}"
        if match.group(3):
            spelled += f":{match.group(3)}"
        if match.group(4):
            spelled += "\N{EN DASH}" + match.group(4)
        return spelled
    if _SLUG_LOCUS_RE.fullmatch(locus):
        locus = _ROMAN_RANGE_RE.sub(lambda roman: f"{roman[1].upper()}\N{EN DASH}{roman[2].upper()}", locus)
        return locus.replace("-", " ")
    return reader_source_text(locus)


def _year(record: dict) -> str:
    for value in (record.get("date"), record.get("publication")):
        found = re.search(r"\b(1[0-9]{3}|20[0-9]{2})\b", str(value or ""))
        if found:
            return found.group(1)
    return ""


def source_label(source: str, root: Path = wiring.ROOT, *, reader: bool = False) -> str:
    """The library's bibliographic label for one cited source id.

    The edition's own title (with its year when the title does not carry it),
    and a verified passage's own locus where the citation is to a passage. An
    id the library does not hold is printed as the id, because a label
    invented here would be a citation nobody checked. ``reader`` gives
    `orientation-v4`'s reader form of the same label (`READER_SOURCE_FORMS`,
    `reader_locus`).
    """
    if source.startswith("bible:"):
        _, edition, locus = (source.split(":", 2) + ["", ""])[:3]
        title = _bible_titles(str(root)).get(edition)
        if title and reader:
            title = reader_source_text(title)
        return f"{title}, {_locus(locus)}" if title and locus else source
    root_str = str(root)
    record = _direct_source_record(root_str, source)
    if record is None:
        records = _source_records(root_str)
        record = records.get(source)
        if record is None:
            return source
        kind = record.get("record_type")
        edition = record if kind == "edition" else records.get(record.get("edition_id", ""))
    else:
        kind = record.get("record_type")
        if kind == "edition":
            edition = record
        else:
            edition_id = record.get("edition_id", "")
            edition = _direct_source_record(root_str, edition_id) if isinstance(edition_id, str) and edition_id else None
            if edition is None and isinstance(edition_id, str) and edition_id:
                edition = _source_records(root_str).get(edition_id)
    if edition is None:
        title = str(record.get("title") or source)
        return reader_source_text(title) if reader else title
    title = str(edition.get("title") or source)
    year = _year(edition)
    label = f"{title} ({year})" if year and year not in title else title
    locus = record.get("locus") if kind == "passage" else None
    if reader:
        label = reader_source_text(label)
        locus = reader_locus(locus) if locus else locus
    return f"{label}, {locus}" if locus else label


def _source_labels(sources: tuple[str, ...], root: Path, reader: bool = False) -> list[str]:
    """Labels in citation order, a bare edition dropped beside its own passage,
    and one Bible's loci gathered after its title."""
    labels: list[str] = []
    bible: dict[str, list[str]] = {}
    for source in sources:
        label = source_label(source, root, reader=reader)
        if source.startswith("bible:") and ", " in label and label != source:
            title, _, locus = label.rpartition(", ")
            if title not in bible:
                bible[title] = []
                labels.append("\0bible:" + title)
            if locus not in bible[title]:
                bible[title].append(locus)
        elif label not in labels:
            labels.append(label)
    labels = [item for item in labels
              if not any(other != item and other.startswith(item + ", ") for other in labels)]
    return [f"{item[7:]}: {_loci(bible[item[7:]])}" if item.startswith("\0bible:") else item
            for item in labels]


def _loci(spelled: list[str]) -> str:
    """Several loci of one Bible, each book named once per run."""
    parts, book = [], None
    for locus in spelled:
        name, _, address = locus.rpartition(" ")
        parts.append(address if name == book else locus)
        book = name
    return ", ".join(parts)


def _sources_tex(sources: tuple[str, ...], root: Path, reader: bool = False) -> str:
    return "; ".join(wiring.tex_escape(label) for label in _source_labels(sources, root, reader))


# --- The notes -----------------------------------------------------------------


def _profile_names(corpus_root: Path | None) -> dict[str, str]:
    corpus = _chronology.load(corpus_root)
    return {
        identifier: str((profile.get("display") or {}).get("reader_name", "")).strip()
        for identifier, profile in corpus.profiles.items()
    }


def _primary_profile(corpus_root: Path | None, requested: str) -> str:
    corpus = _chronology.load(corpus_root)
    cascade = corpus.cascades.get(requested)
    return cascade.fallback_profiles[0] if cascade else requested


def _heading(row: wiring.OrientationRow, reader: bool = False) -> str:
    """The row's relation, as the table's Context cell opens it."""
    group = row.group
    if group.anchor_context is not None:
        return "Historical background"
    if group.relation == "narrated-event":
        return "Narrated event"
    if reader and group.requested_profile:
        name = wiring.reader_profile_name(group.requested_profile, group.requested_profile_name)
        return f"{wiring._relation_label(group.relation)} ({name}, for comparison)"
    if group.requested_profile == "catholic-critical-v1":
        return f"{wiring._relation_label(group.relation)}, Catholic critical comparison"
    return wiring._group_heading(group)


def _candidate(claim: wiring.AnnotationClaim, *, mixed: bool, primary: str,
               names: dict[str, str], root: Path, reader: bool = False) -> str:
    value = wiring._date_tex(claim.display_label)
    if mixed:
        value = f"{DISPOSITION_WORDS.get(claim.disposition, claim.disposition)}: {value}"
    details = []
    raw = claim.label.strip()
    # The source's words are shown unless the display already prints them.
    if raw and raw.rstrip(".").casefold() not in claim.display_label.casefold():
        details.append("``" + wiring.tex_escape(claim.label.strip()) + "''")
    if claim.profile != primary:
        name = names.get(claim.profile) or claim.profile
        details.append(wiring.tex_escape(wiring.reader_profile_name(claim.profile, name) if reader else name))
    sources = _sources_tex(claim.sources, root, reader)
    if sources:
        details.append(sources)
    return value + (f" ({'; '.join(details)})" if details else "")


def _row_note(row: wiring.OrientationRow, *, primary: str, names: dict[str, str],
              root: Path, reader: bool = False) -> str:
    group = row.group
    heading = "\\item \\textbf{" + wiring.tex_escape(_heading(row, reader)) + "}"
    if not group.claims:
        sentences = GAP_SENTENCES_V4 if reader else GAP_SENTENCES
        sentence = sentences.get(group.status, wiring.GAP_DISPLAY.get(group.status, group.status) + ".")
        described = ""
        if row.context_label:
            sources = _sources_tex(row.context_sources, root, reader)
            described = " " + wiring.tex_escape(row.context_label) + (f" ({sources})" if sources else "") + "."
        return f"{heading}.{described} No date: {sentence[:1].lower() + sentence[1:]}"
    statuses = {claim.disposition for claim in group.claims}
    status = wiring._group_status(group.claims)
    word = DISPOSITION_WORDS.get(status, status)
    seen: set[tuple] = set()
    candidates = []
    for claim in group.claims:
        key = (claim.display_label.casefold(), claim.label, claim.sources, claim.profile)
        if key in seen:
            continue
        seen.add(key)
        candidates.append(_candidate(claim, mixed=len(statuses) > 1, primary=primary,
                                     names=names, root=root, reader=reader))
    title = wiring.tex_escape(group.claims[0].title)
    if len(statuses) > 1:
        # The corpus can give two wordings of a relative interval the
        # same orientation label. Compare that interval within its event,
        # keeping each witness's rank and original wording in the note.
        answers = {
            (claim.subject, claim.precision, claim.display_label.casefold())
            if claim.precision == "relative" else
            (claim.subject, claim.precision, claim.date.casefold(), claim.label.casefold())
            for claim in group.claims
        }
        word = "sources agree" if reader and len(answers) == 1 else "answers differ"
    note = f"{heading} ({word}). {title}: " + "; ".join(candidates) + "."
    if row.calendar_estimate:
        sources = _sources_tex(row.calendar_estimate.sources, root, reader)
        note += (" Calendar orientation: " + wiring._date_tex(wiring.orientation_calendar_date(row))
                 + (f" ({sources})" if sources else "") + ".")
    if group.anchor_context is not None:
        note += (" These dates belong to that event, not to the passage or its composition, "
                 "and the two could fall in the same year.")
    details = [wiring.tex_escape(label) for label in (row.context_label, row.setting_label) if label]
    if details:
        sources = _sources_tex(row.context_sources, root, reader)
        prefix = " Passage: " if row.context_label else " Place: "
        note += prefix + "; ".join(details) + (f" ({sources})" if sources else "") + "."
    return note


def _passages(rows: tuple[wiring.OrientationRow, ...]) -> list[list[wiring.OrientationRow]]:
    groups: list[list[wiring.OrientationRow]] = []
    for row in rows:
        if row.passage_start or not groups:
            groups.append([])
        groups[-1].append(row)
    return groups


def _notes(found: wiring.AnnotationProjection, root: Path, corpus_root: Path | None) -> list[str]:
    """One list per passage, headed by the table's own Passage cell.

    A row whose evidence was already given under an earlier passage (the same
    relation, claims and place, as three Matthew chants share one composition)
    points back to that passage by name instead of repeating it.
    """
    names = _profile_names(corpus_root)
    primary = _primary_profile(corpus_root, found.profile)
    reader = found.presentation == wiring.ORIENTATION_V4
    given: dict[str, str] = {}
    lines = []
    for rows in _passages(found.orientation_rows):
        passage = wiring.orientation_passage(rows[0])
        lines.append("\\par\\smallskip\\noindent\\textit{" + wiring._date_tex(passage) + "}\\par\\nobreak")
        lines.append("\\begin{itemize}[leftmargin=1.2em,itemsep=1pt,topsep=1pt,parsep=0pt]")
        for row in rows:
            note = _row_note(row, primary=primary, names=names, root=root, reader=reader)
            if note in given:
                lines.append("\\item \\textbf{" + wiring.tex_escape(_heading(row, reader)) + "}. As under "
                             + wiring._date_tex(given[note]) + ".")
                continue
            given[note] = passage
            lines.append(note)
        lines.append("\\end{itemize}")
    return lines


# --- The page ------------------------------------------------------------------


def _header(document: str, variant: str) -> list[str]:
    return [
        "% Generated. Do not edit.",
        f"% Projection {PROJECTION}/{variant}, version {VERSION}: the Scriptural Date and",
        "% Location page, generated whole from research/chronology.toml, the Scripture",
        "% chronology corpus and the source library by tools/tpt document-types refresh.",
        f"% document: {document}",
    ]


def absent_reason(found: wiring.AnnotationProjection | None, reason: str = "") -> str:
    """Why the page dates nothing, or the empty string when it has rows."""
    if found is None:
        return reason or "appointment-input-pending"
    if found.state != wiring.APPOINTED:
        return found.state
    if not found.orientation_rows:
        return "no-scripture"
    return ""


def render(found: wiring.AnnotationProjection | None, *, document: str, variant: str,
           root: Path = wiring.ROOT, corpus_root: Path | None = None,
           absent: str = "") -> str:
    """One variant of the page, as complete TeX.

    ``found`` is the orientation-v3 or -v4 projection of the leaf's dossier, or None
    when no dossier could be formed (``absent`` then names why).
    """
    if variant not in VARIANTS:
        raise wiring.ChronologyWiringError(f"unknown page variant {variant!r}")
    if found is not None and not wiring.shared_table(found.presentation):
        raise wiring.ChronologyWiringError("the generated page reads orientation-v3 or orientation-v4 rows")
    why = absent_reason(found, absent)
    reader = found is not None and found.presentation == wiring.ORIENTATION_V4
    text = page_text(document, root, reader=reader)
    absent_text = text["absent"]
    pending = absent_text["appointment-input-pending"]
    lines = _header(document, variant)
    if variant in (SHEET, EVIDENCE):
        return "\n".join(lines + _guide_variant(found, why, document, variant, root, corpus_root,
                                                text)) + "\n"
    heading = text["heading"]
    lines += ["\\runninghead{" + heading + "}", "\\section{" + heading + "}"]
    if variant == SECTION:
        lines += ["\\label{" + SECTION_LABEL + "}", "", "{\\small " + text["section-intro"] + "\\par}",
                  "\\medskip"]
    else:
        lines.append("\\zlabel{triptych:concise:chronology:start}")
    if why:
        lines.append("{\\small\\noindent " + absent_text.get(why, pending) + "\\par}")
    else:
        lines += ["\\input{" + document + "/" + ANNOTATIONS + "}",
                  "\\input{" + document + "/" + TABLE + "}"]
    if variant == SECTION:
        if not why:
            lines += ["", "\\subsection{" + text["evidence-subheading"] + "}",
                      "\\label{" + EVIDENCE_LABEL + "}",
                      "{\\small " + text["evidence-intro"] + "\\par}", "{\\small"]
            lines += _notes(found, root, corpus_root)  # type: ignore[arg-type]
            lines.append("\\par}")
    else:
        if not why:
            if wiring.passage_block_table(found):
                legend = text["block-legend"]
                if any('(derived)' in claim.display_label for row in found.orientation_rows for claim in row.group.claims):
                    legend += text["block-derived"]
                pointer = text["block-pointer"]
            else:
                legend, pointer = text["legend"], text["page-pointer"]
            lines += ["\\smallskip", "{\\footnotesize\\noindent " + legend + " " + pointer + "\\par}"]
        lines.append("\\zlabel{triptych:concise:chronology:end}")
        # Page 2's running head is its own (propers-format's
        # \closerunninghead): a following page with no mark of its own (a
        # starred section) keeps the empty head it had, and the next numbered
        # section marks itself as usual. The expansive appendix needs none:
        # every apparatus after it marks its own head.
        lines.append("\\closerunninghead")
    return "\n".join(lines) + "\n"


def _guide_variant(found, why: str, document: str, variant: str, root: Path,
                   corpus_root: Path | None, text: dict) -> list[str]:
    """The two variants of a one- or two-document guide (unnumbered headings,
    no page-two markers or running head, which those guides do not load)."""
    absent_text = text["absent"]
    pending = absent_text["appointment-input-pending"]
    if variant == EVIDENCE:
        if why:
            return ["% No passage is dated, so there is no evidence appendix."]
        return (["\\section*{" + text["evidence-heading"] + "}", "\\label{" + EVIDENCE_LABEL + "}",
                 "{\\small " + text["evidence-intro"] + "\\par}", "{\\small"]
                + _notes(found, root, corpus_root) + ["\\par}"])
    lines = ["\\section*{" + text["heading"] + "}", "\\label{" + SECTION_LABEL + "}"]
    if why:
        return lines + ["{\\small\\noindent " + absent_text.get(why, pending) + "\\par}"]
    return lines + ["\\input{" + document + "/" + ANNOTATIONS + "}",
                    "\\input{" + document + "/" + TABLE + "}",
                    "\\smallskip",
                    "{\\footnotesize\\noindent " + text["legend"] + " " + text["sheet-pointer"] + "\\par}"]


def projection(document: str, *, root: Path = wiring.ROOT, provider: str = "claude",
               corpus_root: Path | None = None) -> tuple[wiring.Dossier | None,
                                                          wiring.AnnotationProjection | None, str]:
    """The leaf's dossier and its orientation-v3 or -v4 projection, or why neither exists.

    A leaf that declares no presentation, or v3, is projected as v3; one that
    declares v4 (the value new runs declare) as v4.
    """
    try:
        found = wiring.dossier(document, root=root, provider=provider, corpus_root=corpus_root)
    except wiring.ChronologyWiringError as exc:
        # Only the absence of the leaf's own reviewed appointment input is an
        # absent state; any other refusal is a defect and stays one.
        if str(exc) == (f"missing appointment dependency: src/{provider}/{document}/"
                        "research/chronology-inputs.toml"):
            return None, None, "appointment-input-pending"
        raise
    if found.presentation not in ("", *wiring.SHARED_TABLE_PRESENTATIONS):
        raise wiring.ChronologyWiringError(
            f"{document} declares chronology_presentation = {found.presentation!r}; the generated "
            f"Scriptural Date and Location page reads {wiring.ORIENTATION_V3!r} or "
            f"{wiring.ORIENTATION_V4!r} rows, so migrate the declaration first")
    presentation = found.presentation or wiring.ORIENTATION_V3
    held = found._replace(presentation=presentation)
    return held, wiring.annotations(held, presentation=presentation), ""
