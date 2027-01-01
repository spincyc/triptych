"""Layout parity between the English chrome pages and their mirrors.

Each language other than the default keeps a tracked Markdown mirror of every
English page `release/site-languages.toml` lists in `mirrored_pages`
(`es/library/liturgy.md` mirrors `library/liturgy.md`). A mirror is a
translation of its page's prose and nothing more: the reader who switches
language must land on the same page with the same sections, tables, rows and
columns in the same order. This module checks that from the sources, so a
drifted mirror fails `tools/public-alpha check`, `build` and `verify` and the
deployment gate `make check-site-languages`, before anything is built.

For each mirror it requires:

- the same headings, at the same levels, with the same ids, in order (a
  mirror heading names its English page's id explicitly: `## Texto {#text}`);
- the same tables, each with the same columns and the same number of rows;
- in every table cell whose English cell links a publication, either a link to
  a publication in the mirror's language or a fallback publication link beside
  the language's planned tag (`Previsto`);
- beside every link to a publication in another language, anywhere on the
  page, the planned tag in the same cell, item or paragraph: a mirror never
  offers another language's edition as if it were its own
  (guidance/liturgy-browser-vision.md, "no silent cross-locale fallback");
- every publication of the mirror's language whose catalog is this mirror to
  be linked or marked on it.

guidance/corpus-browser-implementation.md, "Site languages", owns the rules.
"""

from __future__ import annotations

import posixpath
import re
from html.parser import HTMLParser
from pathlib import Path

import _recent_changes
import _site_chrome
import _site_languages
from _markdown_render import render_markdown

PUBLICATION_PATH_RE = re.compile(
    r"^(?:(?:web|print)/([a-z0-9-]+)/(.+)\.html|pdf/([a-z0-9-]+)/(.+)\.pdf)$")
RELATIVE_PUBLICATION_RE = re.compile(
    r"^(?:\.\./)*(?:(?:web|print)/([a-z0-9-]+)/(.+)\.html|pdf/([a-z0-9-]+)/(.+)\.pdf)$")
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
PUBLICATION_ID_MARKER_RE = re.compile(r"<!--\s*triptych-publication-id:\s*(?:([a-z0-9-]+):)?(\S+?)\s*-->")
BLOCKS = {"td", "th", "li", "p", "dd", "dt"}


class _Structure(HTMLParser):
    """Headings, table shapes and link-bearing blocks of one rendered page."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.headings: list[tuple[int, str]] = []
        self.tables: list[dict] = []
        self.blocks: list[dict] = []
        self._tables: list[dict] = []
        self._blocks: list[dict] = []
        self._row: list | None = None
        self._section = "tbody"
        self._code_depth = 0

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "br" and self._blocks and self._code_depth == 0:
            self._blocks[-1]["text"].append(" ")
        if tag in ("code", "pre"):
            if self._blocks and self._code_depth == 0:
                self._blocks[-1]["text"].append(" ")
            self._code_depth += 1
        if re.fullmatch(r"h[1-6]", tag):
            self.headings.append((int(tag[1]), attributes.get("id") or ""))
        elif tag == "table":
            table = {"head": [], "body": []}
            self._tables.append(table)
            self.tables.append(table)
        elif tag in ("thead", "tbody") and self._tables:
            self._section = tag
        elif tag == "tr" and self._tables:
            self._row = []
            table = self._tables[-1]
            (table["head"] if self._section == "thead" else table["body"]).append(self._row)
        if tag in BLOCKS:
            block = {"tag": tag, "text": [], "hrefs": []}
            self._blocks.append(block)
            self.blocks.append(block)
            if tag in ("td", "th") and self._row is not None:
                self._row.append(block)
        elif tag == "a" and self._blocks and attributes.get("href"):
            self._blocks[-1]["hrefs"].append(attributes["href"])

    def handle_endtag(self, tag):
        if tag in ("code", "pre") and self._code_depth > 0:
            self._code_depth -= 1
            if self._blocks and self._code_depth == 0:
                self._blocks[-1]["text"].append(" ")
        if tag in BLOCKS and self._blocks and self._blocks[-1]["tag"] == tag:
            self._blocks.pop()
        elif tag == "table" and self._tables:
            self._tables.pop()
            self._row = None
        elif tag == "tr":
            self._row = None

    def handle_data(self, data):
        if self._blocks and self._code_depth == 0:
            self._blocks[-1]["text"].append(data)


def _structure(root: Path, source: str) -> _Structure:
    text = COMMENT_RE.sub("", (root / source).read_text(encoding="utf-8"))
    parsed = _Structure()
    parsed.feed(render_markdown(text, root))
    parsed.close()
    return parsed


def _publication(source: str, href: str) -> tuple[str, str] | None:
    path = href.split("#", 1)[0].split("?", 1)[0]
    if not path or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", path) or path.startswith("/"):
        return None
    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(source), path))
    match = PUBLICATION_PATH_RE.match(resolved)
    if not match:
        return None
    provider = match.group(1) or match.group(3)
    leaf = match.group(2) or match.group(4)
    return provider, leaf


def _wrong_depth_publication(source: str, href: str) -> bool:
    path = href.split("#", 1)[0].split("?", 1)[0]
    if not path or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", path) or path.startswith("/"):
        return False
    return RELATIVE_PUBLICATION_RE.match(path) is not None and _publication(source, href) is None


def _planned(block: dict, token: str) -> bool:
    return re.search(r"(?<![\w-])" + re.escape(token) + r"(?![\w-])", "".join(block["text"])) is not None


def mirror_errors(root: Path, english: str, mirror: str, tag: str, languages_root: Path | None = None) -> list[str]:
    """The parity errors of one mirror against its English page."""
    record = languages_root or _site_languages.ROOT
    if not (root / mirror).is_file():
        return [f"{mirror}: missing {tag} mirror of {english}"]
    token = _site_chrome.strings(tag, record)["planned"]
    source, target = _structure(root, english), _structure(root, mirror)
    errors = []
    if source.headings != target.headings:
        expected = [f"h{level}#{anchor}" for level, anchor in source.headings]
        found = [f"h{level}#{anchor}" for level, anchor in target.headings]
        first = next((index for index, pair in enumerate(zip(expected, found)) if pair[0] != pair[1]),
                     min(len(expected), len(found)))
        errors.append(f"{mirror}: headings differ from {english} at heading {first + 1}: "
                      f"expected {expected[first:first + 1] or ['(end)']}, found {found[first:first + 1] or ['(end)']}")
    if len(source.tables) != len(target.tables):
        errors.append(f"{mirror}: {len(target.tables)} tables, {english} has {len(source.tables)}")
    for number, (english_table, mirror_table) in enumerate(zip(source.tables, target.tables), 1):
        shape = [len(row) for row in english_table["head"]], [len(row) for row in english_table["body"]]
        found = [len(row) for row in mirror_table["head"]], [len(row) for row in mirror_table["body"]]
        if shape != found:
            errors.append(f"{mirror}: table {number} has {len(found[1])} rows of {found[0]} columns, "
                          f"{english} has {len(shape[1])} rows of {shape[0]} columns"
                          if len(shape[1]) != len(found[1]) or shape[0] != found[0]
                          else f"{mirror}: table {number} row shapes differ from {english}")
            continue
        for row_number, (english_row, mirror_row) in enumerate(zip(english_table["body"], mirror_table["body"]), 1):
            for column, (english_cell, mirror_cell) in enumerate(zip(english_row, mirror_row), 1):
                if not any(_publication(english, href) for href in english_cell["hrefs"]):
                    continue
                found_ids = [found_id for href in mirror_cell["hrefs"]
                             if (found_id := _publication(mirror, href)) is not None]
                own = any(_site_languages.publication_language(leaf, record) == tag
                          for _provider, leaf in found_ids)
                if not own and not (_planned(mirror_cell, token) and found_ids):
                    errors.append(f"{mirror}: table {number}, row {row_number}, column {column} "
                                  f"links a publication in {english} but holds neither a {tag} "
                                  f"edition nor a fallback link with the planned tag {token!r}")
    for block in target.blocks:
        for href in block["hrefs"]:
            if _wrong_depth_publication(mirror, href):
                errors.append(f"{mirror}: publication link has wrong relative depth: {href}")
        foreign = [href for href in block["hrefs"]
                   if (found_id := _publication(mirror, href)) is not None
                   and _site_languages.publication_language(found_id[1], record) != tag]
        if foreign and not _planned(block, token):
            errors.append(f"{mirror}: link to another language's edition without the planned tag "
                          f"{token!r}: {foreign[0]}")
    return errors


def catalog_errors(root: Path, publications: dict | None, languages_root: Path | None = None) -> list[str]:
    """Every publication of a mirrored language must be listed on its own catalog."""
    record = languages_root or _site_languages.ROOT
    errors = []
    for (provider, leaf), publication in sorted((publications or {}).items()):
        catalog = publication.get("catalog")
        if not isinstance(catalog, str):
            continue
        page = _site_chrome.catalog_page(leaf, catalog, record)
        if _site_chrome.path_language(page, record).default:
            continue
        path = root / page
        if not path.is_file():
            errors.append(f"{provider}:{leaf}: its catalog {page} is missing")
            continue
        text = path.read_text(encoding="utf-8")
        linked = {_publication(page, href) for href in re.findall(r"\]\(([^)\s]+)", COMMENT_RE.sub("", text))}
        # A marker without a provider names the primary provider's edition;
        # this check accepts it for any provider, as catalog ownership
        # (`tools/public-alpha`, `catalog_occurrences`) resolves it exactly.
        marked = set(PUBLICATION_ID_MARKER_RE.findall(text))
        if (provider, leaf) not in linked and not any(
                found_leaf == leaf and found_provider in ("", provider) for found_provider, found_leaf in marked):
            errors.append(f"{provider}:{leaf}: not listed on its catalog {page}")
    return errors


def parity_errors(root: Path, page_map, publications: dict | None = None,
                  languages_root: Path | None = None) -> list[str]:
    """Every parity error of the mirrors a page map publishes, in a stable order.

    `root` holds the pages; the language record is read from `languages_root`
    (the repository's by default). A mirror is checked when the page map
    publishes both it and its English page: the site generator adds every
    mirror the record requires to its page map, so a required mirror missing
    from disk is reported here as missing.
    """
    record = languages_root or _site_languages.ROOT
    errors = []
    for mirror in sorted(page_map):
        language = _site_chrome.path_language(mirror, record)
        english = mirror.removeprefix(language.prefix)
        if not language.prefix or english not in page_map or not _site_chrome.is_mirrored(english, record):
            continue
        errors.extend(mirror_errors(root, english, mirror, language.tag, record))
    if "CHANGES.md" in page_map:
        try:
            _recent_changes.validate(root, page_map)
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
    errors.extend(catalog_errors(root, publications, record))
    return errors
