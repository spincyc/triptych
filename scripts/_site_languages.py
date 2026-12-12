"""The site's languages, and the language of each publication.

`release/site-languages.toml` owns the list of languages and the
edition-locale each one is published under. This module is its only reader:
the site generator, the reader conversion and the proper-study workflow ask it
which language a publication is in and which publication is its counterpart
in another language, rather than matching edition-locale names themselves.

A publication identity is the provider-relative leaf id, such as
`liturgy/roman-rite/postconciliar/misal-romano-tercera-edicion-es-us-2018/
propers/temporal/pc-s01-first-sunday-of-advent-year-b`. Its language follows
from the edition-locale segment it contains; an identity under no listed
edition-locale is in the default language.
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


@lru_cache(maxsize=None)
def load(root: Path = ROOT) -> SiteLanguages:
    data = tomllib.loads((root / RECORD).read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or data.get("record_type") != "site-languages":
        raise ValueError(f"{RECORD}: unsupported record")
    languages = []
    for row in data.get("languages", []):
        tag, name, prefix = row["tag"], row["name"], row["prefix"]
        if prefix and not prefix.endswith("/"):
            raise ValueError(f"{RECORD}: prefix of {tag} must end in '/'")
        languages.append(Language(tag, name, bool(row.get("default")), prefix))
    defaults = [language for language in languages if language.default]
    if len(defaults) != 1 or defaults[0].prefix:
        raise ValueError(f"{RECORD}: exactly one default language, at the site root")
    tags = {language.tag for language in languages}
    if len(tags) != len(languages):
        raise ValueError(f"{RECORD}: duplicate language tag")
    locale_language: dict[str, str] = {}
    counterparts: dict[str, str] = {}
    for row in data.get("edition_locales", []):
        locale, tag = row["id"], row["language"]
        if tag not in tags:
            raise ValueError(f"{RECORD}: {locale} names unknown language {tag}")
        if locale in locale_language:
            raise ValueError(f"{RECORD}: duplicate edition-locale {locale}")
        locale_language[locale] = tag
        if "counterpart" in row:
            counterparts[locale] = row["counterpart"]
    for locale, other in counterparts.items():
        if other not in locale_language:
            raise ValueError(f"{RECORD}: counterpart {other} of {locale} is not listed")
        if locale_language[other] == locale_language[locale]:
            raise ValueError(f"{RECORD}: counterpart {other} of {locale} is in the same language")
        if other in counterparts:
            raise ValueError(f"{RECORD}: counterpart pairs are declared once, on one side")
    return SiteLanguages(tuple(languages), locale_language, counterparts)


def languages(root: Path = ROOT) -> tuple[Language, ...]:
    return load(root).languages


def default_language(root: Path = ROOT) -> Language:
    return next(language for language in load(root).languages if language.default)


def language(tag: str, root: Path = ROOT) -> Language:
    for candidate in load(root).languages:
        if candidate.tag == tag:
            return candidate
    raise KeyError(tag)


def edition_locale(identity: str, root: Path = ROOT) -> str | None:
    """The listed edition-locale segment of a publication identity, if any."""
    listed = load(root).locale_language
    found = [part for part in identity.strip("/").split("/") if part in listed]
    if len(found) > 1:
        raise ValueError(f"{identity}: more than one edition-locale segment")
    return found[0] if found else None


def publication_language(identity: str, root: Path = ROOT) -> str:
    """The language tag of one publication identity."""
    locale = edition_locale(identity, root)
    if locale is None:
        return default_language(root).tag
    return load(root).locale_language[locale]


def counterpart(identity: str, tag: str, root: Path = ROOT) -> str | None:
    """The identity of this publication's counterpart in language `tag`.

    The counterpart is the same relative identity under the paired
    edition-locale. Whether that publication exists is the caller's question;
    this answers only where it would be. A publication already in `tag` is its
    own counterpart.
    """
    if publication_language(identity, root) == tag:
        return identity
    locale = edition_locale(identity, root)
    if locale is None:
        return None
    data = load(root)
    paired = data.counterparts.get(locale) or next(
        (other for other, mine in data.counterparts.items() if mine == locale), None)
    if paired is None or data.locale_language[paired] != tag:
        return None
    parts = identity.strip("/").split("/")
    return "/".join(paired if part == locale else part for part in parts)
