"""The site's chrome in each language: string tables and mirrored pages.

`release/site-languages.toml` is one record for two readers. Its
`[[languages]]` and `[[edition_locales]]` rows, read by
`scripts/_site_languages.py`, decide a publication's language and its
counterpart; documents, the proper-study workflow and the browser products
depend on those decisions. Its `[strings."<tag>"]` tables and `mirrored_pages`
are the site chrome's and are read only here, so the chrome can change without
touching what those decisions depend on.

`strings(tag)` is one language's chrome table. Every language's table has
exactly the default language's keys; a missing translation is an error, never
an English fallback. `mirrored_sources` lists the English pages each other
language mirrors under its prefix (`es/README.md`, `es/library/<shelf>.md`).
"""

from __future__ import annotations

import fnmatch
import re
import tomllib
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import _site_languages
from _site_languages import RECORD, ROOT, Language


@dataclass(frozen=True)
class SiteChrome:
    # language tag -> its chrome string table
    strings: dict[str, dict]
    # glob patterns of the English sources every other language mirrors
    mirrored: tuple[str, ...]


# The `{name}` fill-ins a string may use: (required, optional). Any other
# brace in a string is an error.
PLACEHOLDERS = {
    "footer_licensing": ({"license", "third_party"}, {"planned"}),
    "reader_footnote_backlink": ({"number"}, set()),
    "reader_subsections_of": ({"label"}, set()),
    "propers_cycle_status_all": ({"published", "total"}, set()),
    "propers_cycle_status_one": ({"cycle", "published", "total"}, set()),
    "propers_cycle_invalid": ({"value"}, set()),
    "propers_cycle_other_available": ({"cycles"}, set()),
    "propers_gap_label": ({"count"}, set()),
    "propers_gap_show": ({"count"}, set()),
    "propers_season_count": ({"published", "total"}, set()),
}
MISSAL_SHELF_PLACEHOLDERS = (set(), {"designator"})
_PLACEHOLDER_RE = re.compile(r"\{([a-z_]*)\}")


def _check_value(label: str, value, allowed=(set(), set())) -> None:
    if not isinstance(value, str) or not value:
        raise ValueError(f"{RECORD}: {label} must be a non-empty string")
    required, optional = allowed
    found = set(_PLACEHOLDER_RE.findall(value))
    bare = _PLACEHOLDER_RE.sub("", value)
    if found - required - optional or "{" in bare or "}" in bare:
        raise ValueError(f"{RECORD}: {label} uses an unknown placeholder")
    if not found >= required:
        raise ValueError(f"{RECORD}: {label} omits a required placeholder")


def _string_tables(data: dict, languages: tuple[Language, ...]) -> dict[str, dict]:
    tables = data.get("strings")
    if not isinstance(tables, dict) or set(tables) != {language.tag for language in languages}:
        raise ValueError(f"{RECORD}: one string table per language is required")
    default = next(language.tag for language in languages if language.default)
    reference = tables[default]
    for tag, table in tables.items():
        label = f"strings.{tag}"
        if set(table) != set(reference):
            raise ValueError(f"{RECORD}: {label} keys differ from {default}: "
                             f"missing {sorted(set(reference) - set(table))}, "
                             f"extra {sorted(set(table) - set(reference))}")
        for key, value in table.items():
            expected = reference[key]
            if isinstance(expected, dict):
                if not isinstance(value, dict) or set(value) != set(expected):
                    raise ValueError(f"{RECORD}: {label}.{key} keys differ from {default}")
                for name, item in value.items():
                    allowed = (MISSAL_SHELF_PLACEHOLDERS if key == "shelves" and name.startswith("missal:")
                               else (set(), set()))
                    _check_value(f"{label}.{key}.{name}", item, allowed)
            elif isinstance(expected, list):
                if not isinstance(value, list) or len(value) != len(expected):
                    raise ValueError(f"{RECORD}: {label}.{key} must list {len(expected)} strings")
                for item in value:
                    _check_value(f"{label}.{key}", item)
            else:
                _check_value(f"{label}.{key}", value, PLACEHOLDERS.get(key, (set(), set())))
    for language in languages:
        if tables[language.tag]["language_name"] != language.name:
            raise ValueError(f"{RECORD}: strings.{language.tag}.language_name must be the language's name")
    return tables


@lru_cache(maxsize=None)
def load(root: Path = ROOT) -> SiteChrome:
    """Read and validate the chrome half of the language record."""
    languages = _site_languages.load(root).languages
    data = tomllib.loads((Path(root) / RECORD).read_text(encoding="utf-8"))
    mirrored = data.get("mirrored_pages", [])
    if not isinstance(mirrored, list) or not all(isinstance(item, str) and item for item in mirrored):
        raise ValueError(f"{RECORD}: mirrored_pages must be a list of source patterns")
    return SiteChrome(_string_tables(data, languages), tuple(mirrored))


def strings(tag: str, root: Path = ROOT) -> dict:
    """The chrome string table of one language (a fresh copy)."""
    tables = load(root).strings
    if tag not in tables:
        raise KeyError(f"no string table for language {tag}")
    return {key: (dict(value) if isinstance(value, dict) else
                  list(value) if isinstance(value, list) else value)
            for key, value in tables[tag].items()}


def prefixed_languages(root: Path = ROOT) -> tuple[Language, ...]:
    """The languages whose chrome pages live under their own path prefix."""
    return tuple(candidate for candidate in _site_languages.languages(root) if candidate.prefix)


def path_language(relative: str, root: Path = ROOT) -> Language:
    """The language whose chrome prefix a site or source path carries."""
    for candidate in prefixed_languages(root):
        if relative.startswith(candidate.prefix):
            return candidate
    return _site_languages.default_language(root)


def unprefixed(relative: str, root: Path = ROOT) -> str:
    """A chrome path without its language prefix: the English page it mirrors."""
    return relative.removeprefix(path_language(relative, root).prefix)


def is_mirrored(english_source: str, root: Path = ROOT) -> bool:
    """Whether every other language keeps a mirror of this English source."""
    return any(fnmatch.fnmatchcase(english_source, pattern) for pattern in load(root).mirrored)


def mirrored_sources(english_sources, root: Path = ROOT) -> dict[str, tuple[str, str]]:
    """Map each mirror source path to (the English source, the mirror's language tag)."""
    mirrors = {}
    for source in sorted(english_sources):
        if path_language(source, root).prefix or not is_mirrored(source, root):
            continue
        for candidate in prefixed_languages(root):
            mirrors[candidate.prefix + source] = (source, candidate.tag)
    return mirrors


def catalog_page(identity: str, catalog: str, root: Path = ROOT) -> str:
    """The catalog page that lists a publication: its kind's catalog, in its language.

    A kind registers one English catalog (`library/<shelf>.md`); a publication
    in another language is listed on that catalog's mirror under the
    language's prefix (`es/library/<shelf>.md`) and on no other page. `catalog`
    may be either form: a release record names the prefixed one
    (scripts/_document_schema.py, `release_catalog`).
    """
    language = _site_languages.language(_site_languages.publication_language(identity, root), root)
    return language.prefix + unprefixed(catalog, root)
