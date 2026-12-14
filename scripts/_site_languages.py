"""The site's languages, and the language of each publication.

`release/site-languages.toml` owns the list of languages and the
edition-locale each one is published under. This module is its only reader:
the site generator, the reader conversion and the proper-study workflow ask it
which language a publication is in and which publication is its counterpart
in another language, rather than matching edition-locale names themselves.

A publication identity is the provider-relative leaf id, such as
`liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/
propers/temporal/pc-s01-first-sunday-of-advent-year-b` or
`theology/es-us/sacraments`. Its language follows from its edition-locale
segment or, under `unqualified_collections`, from the language marker inserted
immediately below the collection root; an identity carrying neither is in the
default language. Combining multiple markers or carrying a leading site-chrome
prefix (`es/...`) on a publication identity is refused.
"""

from __future__ import annotations

import tomllib
from functools import lru_cache
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[1]
RECORD = "release/site-languages.toml"


class Language(NamedTuple):
    tag: str
    name: str
    default: bool
    prefix: str


class SiteLanguages(NamedTuple):
    languages: tuple[Language, ...]
    # edition-locale id -> language tag
    locale_language: dict[str, str]
    # edition-locale id -> counterpart edition-locale id (declared one way,
    # read both ways)
    counterparts: dict[str, str]
    unqualified_collections: dict[str, tuple[str, ...]]


@lru_cache(maxsize=None)
def load(root: Path = ROOT) -> SiteLanguages:
    data = tomllib.loads((root / RECORD).read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or data.get("record_type") != "site-languages":
        raise ValueError(f"{RECORD}: unsupported record")
    languages = []
    seen_prefixes: set[str] = set()
    for row in data.get("languages", []):
        tag, name, prefix = row["tag"], row["name"], row["prefix"]
        if prefix and not prefix.endswith("/"):
            raise ValueError(f"{RECORD}: prefix of {tag} must end in '/'")
        if prefix in seen_prefixes:
            raise ValueError(f"{RECORD}: duplicate language prefix {prefix!r}")
        seen_prefixes.add(prefix)
        languages.append(Language(tag, name, bool(row.get("default")), prefix))
    defaults = [language for language in languages if language.default]
    if len(defaults) != 1 or defaults[0].prefix:
        raise ValueError(f"{RECORD}: exactly one default language, at the site root")
    tags = {language.tag for language in languages}
    if len(tags) != len(languages):
        raise ValueError(f"{RECORD}: duplicate language tag")
    locale_language: dict[str, str] = {}
    counterparts: dict[str, str] = {}
    collections: dict[str, tuple[str, ...]] = {}
    language_collections: dict[str, list[str]] = {}
    for row in data.get("edition_locales", []):
        locale, tag = row["id"], row["language"]
        if not isinstance(locale, str) or locale in ("", ".", "..") or "/" in locale:
            raise ValueError(f"{RECORD}: invalid edition-locale {locale!r}")
        if tag not in tags:
            raise ValueError(f"{RECORD}: {locale} names unknown language {tag}")
        if locale in locale_language:
            raise ValueError(f"{RECORD}: duplicate edition-locale {locale}")
        locale_language[locale] = tag
        if "counterpart" in row:
            counterparts[locale] = row["counterpart"]
        if "unqualified_collections" in row:
            paths = row["unqualified_collections"]
            if (locale in counterparts or tag == defaults[0].tag or not paths
                    or not isinstance(paths, list)
                    or any(not isinstance(path, str) or any(
                        part in ("", ".", "..") for part in path.split("/")) for path in paths)):
                raise ValueError(f"{RECORD}: invalid unqualified collections for {locale}")
            assigned = language_collections.setdefault(tag, [])
            for path in paths:
                for existing in assigned:
                    if path == existing or path.startswith(existing + "/") or existing.startswith(path + "/"):
                        raise ValueError(
                            f"{RECORD}: overlapping unqualified collection {path!r} for {tag}"
                        )
                assigned.append(path)
            collections[locale] = tuple(paths)
    for locale, other in counterparts.items():
        if other not in locale_language:
            raise ValueError(f"{RECORD}: counterpart {other} of {locale} is not listed")
        if other in collections:
            raise ValueError(f"{RECORD}: counterpart {other} of {locale} cannot be an unqualified-collections marker")
        if locale_language[other] == locale_language[locale]:
            raise ValueError(f"{RECORD}: counterpart {other} of {locale} is in the same language")
        if other in counterparts:
            raise ValueError(f"{RECORD}: counterpart pairs are declared once, on one side")
    return SiteLanguages(tuple(languages), locale_language, counterparts, collections)


def languages(root: Path = ROOT) -> tuple[Language, ...]:
    return load(root).languages


def default_language(root: Path = ROOT) -> Language:
    return next(language for language in load(root).languages if language.default)


def language(tag: str, root: Path = ROOT) -> Language:
    for candidate in load(root).languages:
        if candidate.tag == tag:
            return candidate
    raise KeyError(tag)


def _reject_site_prefix(cleaned: str, identity: str, data: SiteLanguages) -> None:
    for candidate in data.languages:
        if candidate.prefix and (cleaned.startswith(candidate.prefix)
                                 or cleaned == candidate.prefix.rstrip("/")):
            raise ValueError(
                f"{identity}: publication identity cannot carry site language prefix {candidate.prefix!r}"
            )


def _unqualified_matches(cleaned: str, data: SiteLanguages) -> list[tuple[str, str]]:
    matches: list[tuple[str, str]] = []
    for marker, bases in data.unqualified_collections.items():
        for base in bases:
            if cleaned.startswith(f"{base}/{marker}/"):
                matches.append((marker, base))
    return matches


def _match_locale(identity: str, root: Path = ROOT) -> tuple[str | None, str | None]:
    data = load(root)
    cleaned = identity.strip("/")
    _reject_site_prefix(cleaned, identity, data)
    regular = [part for part in cleaned.split("/")
               if part in data.locale_language and part not in data.unqualified_collections]
    unqualified = _unqualified_matches(cleaned, data)
    if len(regular) + len(unqualified) > 1:
        raise ValueError(f"{identity}: more than one edition-locale segment")
    if unqualified:
        marker, base = unqualified[0]
        rest = cleaned.removeprefix(f"{base}/{marker}/")
        stripped = f"{base}/{rest}"
        if _unqualified_matches(stripped, data) or marker in rest.split("/"):
            raise ValueError(f"{identity}: more than one edition-locale segment")
        return marker, base
    if regular:
        return regular[0], None
    return None, None


def edition_locale(identity: str, root: Path = ROOT) -> str | None:
    """The listed edition-locale segment of a publication identity, if any."""
    locale, _ = _match_locale(identity, root)
    return locale


def publication_language(identity: str, root: Path = ROOT) -> str:
    """The language tag of one publication identity."""
    locale, _ = _match_locale(identity, root)
    if locale is None:
        return default_language(root).tag
    return load(root).locale_language[locale]


def collection_identity(identity: str, root: Path = ROOT) -> str:
    """Drop a language-only marker for checks against a shared registry."""
    cleaned = identity.strip("/")
    locale, base = _match_locale(identity, root)
    if locale is not None and base is not None:
        return f"{base}/" + cleaned.removeprefix(f"{base}/{locale}/")
    return cleaned


def _counterpart_group(data: SiteLanguages, locale: str) -> set[str]:
    """Every edition-locale transitively paired with `locale`."""
    adjacency: dict[str, set[str]] = {}
    for left, right in data.counterparts.items():
        adjacency.setdefault(left, set()).add(right)
        adjacency.setdefault(right, set()).add(left)
    group = {locale}
    frontier = [locale]
    while frontier:
        current = frontier.pop()
        for neighbor in adjacency.get(current, ()):
            if neighbor not in group:
                group.add(neighbor)
                frontier.append(neighbor)
    return group


def counterpart(identity: str, tag: str, root: Path = ROOT) -> str | None:
    """The identity of this publication's counterpart in language `tag`.

    For edition-locale identities, the counterpart is the same relative identity
    under the paired edition-locale in `tag`. For collections using
    `unqualified_collections` markers, the marker is stripped to the collection
    identity for the default language or replaced with `tag`'s marker for that
    collection. Whether that publication exists is the caller's question; this
    answers only where it would be. A publication already in `tag` is its own
    counterpart.
    """
    language(tag, root)
    cleaned = identity.strip("/")
    data = load(root)
    locale, base = _match_locale(cleaned, root)
    default_tag = default_language(root).tag
    current_tag = default_tag if locale is None else data.locale_language[locale]
    if current_tag == tag:
        return cleaned
    if locale is None or base is not None:
        canonical = f"{base}/" + cleaned.removeprefix(f"{base}/{locale}/") if base is not None else cleaned
        if tag == default_tag:
            return canonical
        for marker, collections in data.unqualified_collections.items():
            if data.locale_language[marker] != tag:
                continue
            for candidate_base in collections:
                if canonical.startswith(candidate_base + "/"):
                    return f"{candidate_base}/{marker}/" + canonical.removeprefix(candidate_base + "/")
        return None
    matches = [other for other in _counterpart_group(data, locale)
               if other != locale and data.locale_language[other] == tag]
    if len(matches) != 1:
        return None
    paired = matches[0]
    parts = cleaned.split("/")
    return "/".join(paired if part == locale else part for part in parts)
