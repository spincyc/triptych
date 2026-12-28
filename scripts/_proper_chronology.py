"""A proper's appointed loci, and what the chronology corpus says about them.

This is the propers' one route to biblical chronology, and it exists because
`guidance/scripture-chronology.md` §14 forbids the other one. A proper that
wants to print when a psalm was composed or when the episode behind an
Offertory happened MUST read `src/sources/chronology/`; it may not infer,
research, harmonize, or recall a replacement date, and where the corpus
returns an unresolved state the proper preserves that state or omits the date.

Three seams meet here and none of them is re-implemented:

- **The citation.** `_calendars.resolve_propers` is how every other consumer
  reaches a proper's appointed verses, and it is how this one does. Nothing
  here parses a citation string; the calendar's machine encoding
  (`book`, `ranges`) is primary, `tools/citations` owns it, and `_loci`
  turns a range into the chapters it touches.
- **The book name.** `_canon.books()` maps the calendar's modern book name
  ("1 Kings", "Psalms") onto the token the rest of the repository addresses a
  book by ("3Kings", "Ps"), which is the spelling the chronology corpus uses
  because `_chronology._canon_books` reads the same index. A hand-written
  table beside it is the second source of truth `guidance/the-shape.md` §2
  predicts will disagree.
- **The chronology.** `_chronology.chronology()` is the whole seam onto the
  corpus, per that guidance's §2. Nothing here reads the corpus YAML.

For 1962 the calendar declares `psalm_numbering: vulgate` and the chronology corpus's
preferred system is `vulgate`, so a locus crosses this boundary unconverted.
That agreement is asserted rather than assumed: `element_loci` refuses when
the calendar declares any other numbering, because a psalm locus quietly read
in the wrong system would name a different psalm and still look right.

Postconciliar PC-S leaves use their reviewed edition-specific appointment
inputs through `_proper_chronology_inputs`, not the 1962 calendar or an
unreviewed calendar lead. That adapter retains citation relationships and
partial-verse bounds, and converts declared Hebrew psalm addresses through the
canonical concordance before the same chronology queries below.
"""

from __future__ import annotations

import json
import hashlib
import os
import re
import site
import subprocess
import sys
import tomllib
from functools import lru_cache
from pathlib import Path
from typing import NamedTuple

import _calendars
import _canon
import _chronology
from _loci import range_to_loci

ROOT = Path(__file__).resolve().parents[1]
CALENDARS = "src/sources/calendars"
CALENDAR = "roman-1962"

# The record this module renders, and where a leaf carries it. It lives in
# `research/` because that is the leaf's audit payload, which is where §14 says
# the stable ids belong: "event id, unit id, profile, relation ... so prose can
# be regenerated without re-researching the fact".
RECORD = "research/chronology.toml"
RECORD_SCHEMA = 3
LEGACY_RECORD_SCHEMA = 2
ANCHOR_CONTEXT_SCHEMA = 4
RECORD_TYPE = "proper-chronology"
GENERATOR = "tools/tpt proper-chronology record"

# The publication-facing projection of the record.  It deliberately lives
# beside, rather than inside, chronology.toml: the record carries the corpus's
# source words for audit, while this generated TeX carries a compact and
# deterministic display of the same assertions.  Neither file is an authoring
# surface.
ANNOTATIONS_RECORD = "research/chronology-annotations.tex"
ANNOTATIONS_SCHEMA = 3
LEGACY_ANNOTATIONS_SCHEMA = 2
ANNOTATIONS_TYPE = "proper-chronology-annotations"
ANNOTATIONS_GENERATOR = "tools/tpt proper-chronology annotations"
# The compact page-2 orientation table has three presentations. `orientation-v1`
# (2026-10-12) is retained byte for byte for the leaves published under it.
# `orientation-v2` (2026-10-16) adds a narrated-
# event row for Gospel pericope keys only, en-dash verse ranges in Passage
# cells, and every psalm citation's numbering named beside it
# (guidance/scripture-chronology.md section 14.1). Both share the schema-5
# artifact; its `% presentation:` header says which one generated it.
# `orientation-v3` (2026-11-03) owns the complete table and compact, sourced
# descriptions, so providers cannot vary presentation for the same inputs.
# `orientation-v4` (2026-12-08) is v3's table and rows in reader form: a Douay
# book name that is a whole word takes no abbreviation period ("2 Kings 7:1",
# not "2 Kings. 7:1"), and corpus and library wording printed on the page
# loses its production vocabulary (`reader_text`, and the page's source
# labels). Row identity, order and every sealed audit argument are v3's. Since
# 2026-12-10 a postconciliar v4 Passage cell keeps the appointment's own book
# name where the Douay name is another book's ("2 Samuel 7:1", never "2 Kings").
ORIENTATION_V1 = "orientation-v1"
ORIENTATION_V2 = "orientation-v2"
ORIENTATION_V3 = "orientation-v3"
ORIENTATION_V4 = "orientation-v4"
ORIENTATION_PRESENTATIONS = (ORIENTATION_V1, ORIENTATION_V2, ORIENTATION_V3, ORIENTATION_V4)
ORIENTATION_PRESENTATION = ORIENTATION_V4
# The presentations that own the complete provider-neutral shared table.
SHARED_TABLE_PRESENTATIONS = (ORIENTATION_V3, ORIENTATION_V4)


def shared_table(presentation: str) -> bool:
    """Whether a presentation generates the complete shared table (v3 and later)."""
    return presentation in SHARED_TABLE_PRESENTATIONS


# Reader forms of corpus wording, applied by `orientation-v4` alone to the
# visible strings the corpus supplies to a row (subject titles, short labels,
# descriptions, settings, concise dates and their qualifications, calendar
# estimates). The source's raw label and every sealed macro argument keep the
# corpus's words. Each entry replaces production vocabulary with an ordinary
# form and keeps the substance: who reported a date, and from what. A new
# corpus string that needs another entry fails
# `ReaderFormV4Tests.test_every_current_leaf_prints_no_production_vocabulary`.
READER_FORMS = (
    # "Petavius via Sloet; transcription only": the date is Petavius's, reported
    # by Sloet. Whether the repository has checked its copy against a printed
    # page is an audit state, kept in the corpus's context qualification.
    (re.compile(r"[;,] (?:retained )?transcription only\b"), ""),
    (re.compile(r"\b([A-Z][a-z]+) via ([A-Z][a-z]+)\b"), r"\1 as reported by \2"),
    # The New American Bible, Revised Edition, named in full.
    (re.compile(r"\bthe NABRE introduction\b"),
     "the introduction to the New American Bible, Revised Edition"),
    (re.compile(r"\bthe NABRE's tentative modern dating proposal\b"),
     "the tentative modern dating proposal of the New American Bible, Revised Edition"),
    # A calendar estimate's qualification, printed in parentheses after it.
    (re.compile(r"^NABRE period\b"), "period given by the New American Bible, Revised Edition"),
    (re.compile(r"\bNABRE\b"), "New American Bible, Revised Edition"),
    (re.compile(r"\bUSCCB\b"), "United States Conference of Catholic Bishops"),
    # Number ranges take the en dash ("Isaiah 40–55").
    (re.compile(r"(?<=[0-9])-(?=[0-9])"), "\N{EN DASH}"),
)

# How `orientation-v4` names an evidence profile where a page must name one.
# The corpus's `display.reader_name` is the evidence policy's own name
# ("Catholic critical chronology"); a reader is told where the answer comes
# from instead. A profile absent here keeps its corpus reader name.
READER_PROFILE_NAMES = {
    "catholic-critical-v1": "modern Catholic scholarship",
}


def reader_text(text: str) -> str:
    """Corpus wording in `orientation-v4`'s reader form (see `READER_FORMS`)."""
    for pattern, replacement in READER_FORMS:
        text = pattern.sub(replacement, text)
    return text


def reader_profile_name(profile: str, name: str = "") -> str:
    """The name `orientation-v4` prints for an evidence profile."""
    return READER_PROFILE_NAMES.get(profile, name or profile)
ORIENTATION_SCHEMA = 5
ORIENTATION_TABLE_RECORD = "research/chronology-table.tex"

# The element keys that carry a Gospel pericope, in any appointed form. Under
# orientation-v2 only these receive the narrated-event row; v1 gave one to any
# key beginning `gospel`, which caught the Gospel acclamation. A new key that
# begins with `gospel` or ends in `-gospel` must be classified here.
NATIVITY_FORMS = ("night", "dawn", "day")
NATIVITY_GOSPELS = frozenset(f"{form}-gospel" for form in NATIVITY_FORMS)
GOSPEL_FORM_PAIRS = (("gospel-long", "gospel-short"), ("vigil-gospel-long", "vigil-gospel-short"),
                     ("day-gospel-long", "day-gospel-short"), ("passion-long", "passion-short"),
                     ("passion-according-to-matthew", "gospel-vel"))
GOSPEL_PERICOPE_KEYS = (frozenset({"gospel", "entrance-mark", "entrance-john",
                                   "gospel-of-the-blessing-of-palms"}) | NATIVITY_GOSPELS
                        | frozenset(key for pair in GOSPEL_FORM_PAIRS for key in pair))
NON_PERICOPE_GOSPEL_KEYS = frozenset({"gospel-acclamation"})

# Optional, authored selection of an additional evidence profile to show as a
# comparison.  It is deliberately separate from both the appointment inventory
# and the generated answer: an explicit comparison must never change the
# default profile or be unioned into its claims by a consumer.
COMPARISONS_INPUT = "research/chronology-profile-comparisons.toml"
COMPARISONS_INPUT_SCHEMA = 1
COMPARISONS_INPUT_TYPE = "proper-chronology-profile-comparisons"

# The numbering the calendar must declare for a locus to cross into the corpus
# unconverted. Both sides spell it the same word; neither is trusted to.
REQUIRED_NUMBERING = _chronology.PREFERRED_SYSTEM


class ChronologyWiringError(ValueError):
    """A proper whose appointed loci cannot be resolved, with the reason."""


class Reach(NamedTuple):
    """How one corpus assertion reaches one appointed locus."""

    locus: str
    inherited: bool
    scope: str

    def sort_key(self) -> tuple:
        return (self.locus, self.scope, self.inherited)


class Claim(NamedTuple):
    """One assertion the corpus makes, with every appointed-locus reach.

    `label` is the source's own words and is the only field a manually authored
    guide may display; `date` is the normalized form and is carried for sorting
    and comparison, never for a manual page. The sole permitted display
    exception is this module's deterministic generated annotation projection:
    it derives a concise `display_label` from the structured corpus date while
    retaining the raw `label` and claim `profile`, so the projection is
    lossless and reviewable rather than a second authored chronology. The ids
    — `subject`, `relation`, `profile` — are what §14 requires a consumer to
    carry, so that the prose above can be regenerated from the corpus rather
    than re-researched.

    `basis` and `note` are deliberately absent. They run to thousands of
    characters of provenance prose, they are the corpus's to state, and a copy
    of them here would be a second place they could be edited. A reader who
    wants them runs `tools/tpt scripture-chronology query <locus> --evidence`.

    `derived` says the corpus date carries a `derivation`, which is what makes
    a date derived (guidance §10), so that every display can mark it. It is
    not rendered into the record, which already says the same thing in
    `basis_class = "derived"` and in the source label; a test holds the two
    words to each other across the whole corpus.
    """

    relation: str
    subject: str
    title: str
    label: str
    date: str
    precision: str
    disposition: str
    answerability: str
    basis_class: str
    profile: str
    sources: tuple[str, ...]
    reaches: tuple[Reach, ...]
    derived: bool = False
    # The resolved link's warrant, retained for the research seal without
    # presenting it as evidence for the event's date or changing claim identity.
    binding_sources: tuple[str, ...] = ()
    orientation_title: str = ""
    orientation_label: str = ""
    orientation_qualification: str = ""
    reporting_exception: str | None = None

    def sort_key(self) -> tuple:
        return (
            self.relation,
            self.subject,
            self.date,
            self.label,
            tuple(reach.sort_key() for reach in self.reaches),
        )

    def identity_key(self) -> tuple:
        """The assertion identity shared by every locus it applies to.

        A reach says which address was asked and how the assertion reached it;
        it does not change the underlying claim. Every corpus-owned field that
        can change the claim's meaning or provenance does participate,
        including profile: moving an otherwise identical date between evidence
        profiles must move generated bytes.
        """
        return (
            self.relation,
            self.subject,
            self.title,
            self.label,
            self.date,
            self.precision,
            self.disposition,
            self.answerability,
            self.basis_class,
            self.profile,
            self.sources,
            self.derived,
        )


# Claim fields the record does not carry; see `Claim`.
UNRECORDED_CLAIM_FIELDS = ("reaches", "derived", "binding_sources",
                         "orientation_title", "orientation_label",
                         "orientation_qualification", "reporting_exception")


class Citation(NamedTuple):
    """One printed appointment citation, held for orientation-v2's Passage cell.

    `ref` is the element's printed reference exactly as `Element.refs` holds it,
    `system` the psalm numbering it is printed in, and `ranges` its endpoints
    as `(chapter, verse, part)` in that numbering. Nothing here feeds a query,
    a hash, the audit record or a v1 artifact: the query loci stay the
    element's, and the display only names the numbering a reader is holding.
    """

    ref: str
    book: str
    system: str
    ranges: tuple[tuple[tuple[int, int | None, str], tuple[int, int | None, str]], ...]
    different_division: bool = False


class Element(NamedTuple):
    """One element's full audit answer and safe publication intersection."""

    key: str
    name: str
    refs: tuple[str, ...]
    loci: tuple[str, ...]
    status: str
    reason: str
    claims: tuple[Claim, ...]
    publication_status: str
    publication_reason: str
    publication_claims: tuple[Claim, ...]
    citations: tuple[Citation, ...] = ()


class ProfileComparison(NamedTuple):
    """One comparison for an appointed element or its verses from one book."""

    key: str
    element_key: str
    requested_profile: str
    relation: str
    subject: str
    status: str
    reason: str
    claims: tuple[Claim, ...]
    # The profile's `display.reader_name`: what a reader is shown in place of
    # the id, which stays in the record and the sealed macro arguments.
    requested_profile_name: str = ""
    book: str | None = None

    def covers_element(self, element: Element) -> bool:
        return self.book is None or all(locus.partition(".")[0] == self.book for locus in element.loci)


class AnchorCandidate(NamedTuple):
    index: int
    claim: Claim
    qualification: str
    basis: str
    note: str
    reporting_exception: str | None
    display_qualification: str = ""


class AnchorContext(NamedTuple):
    """Dates of a named boundary anchor, never additional Psalm assertions."""

    element_key: str
    parent: Claim
    subject: str
    title: str
    direction: str
    candidates: tuple[AnchorCandidate, ...]


class Dossier(NamedTuple):
    """Everything the corpus answers about one proper's appointed Scripture.

    `state` says whether the calendar appoints this identity a formulary at
    all, so that "no dates" and "no formulary to date" are two answers rather
    than one silence, and `reason` carries the corpus-facing explanation of a
    negative state in the same way an element's `reason` carries the corpus's.
    """

    document: str
    calendar: str
    mass: str
    system: str
    profile: str
    state: str
    reason: str
    elements: tuple[Element, ...]
    appointment_dependencies: tuple[tuple[str, str], ...] = ()
    appointment_notes: tuple[str, ...] = ()
    profile_comparisons: tuple[ProfileComparison, ...] = ()
    comparison_dependencies: tuple[tuple[str, str], ...] = ()
    anchor_contexts: tuple[AnchorContext, ...] = ()
    presentation: str = ""
    orientation_contexts: tuple[_chronology.OrientationContext, ...] = ()
    orientation_subject_labels: dict[str, str] = {}
    orientation_settings: dict[str, _chronology.OrientationSetting] = {}
    orientation_calendar_estimates: dict[tuple[str, str, str], _chronology.OrientationCalendarEstimate] = {}

    def element(self, key: str) -> Element | None:
        for item in self.elements:
            if item.key == key:
                return item
        return None

    def book_scoped_elements(self) -> set[str]:
        """Mixed appointments that explicitly select a comparison by book."""
        return {
            item.element_key for item in self.profile_comparisons
            if not item.covers_element(self.element(item.element_key))
        }


class AnnotationClaim(NamedTuple):
    """One corpus assertion in its audit and publication forms.

    ``label`` remains the source's exact wording.  ``display_label`` is a
    deterministic projection of the structured date, never a replacement
    claim and never written back to the corpus.  Keeping both in the generated
    artifact makes abbreviation visible and mechanically reviewable.
    """

    subject: str
    title: str
    relation: str
    label: str
    display_label: str
    date: str
    precision: str
    disposition: str
    profile: str
    sources: tuple[str, ...]
    reaches: tuple[Reach, ...]


class AnnotationGroup(NamedTuple):
    """All candidates for one relation and subject, or one relation gap."""

    relation: str
    status: str
    reason: str
    claims: tuple[AnnotationClaim, ...]
    requested_profile: str = ""
    requested_profile_name: str = ""
    anchor_context: AnchorContext | None = None


class AnnotationElement(NamedTuple):
    """The annotation for one appointed scriptural proper element."""

    key: str
    name: str
    refs: tuple[str, ...]
    status: str
    groups: tuple[AnnotationGroup, ...]


class OrientationPassage(NamedTuple):
    element_key: str
    name: str
    refs: tuple[str, ...]
    loci: tuple[str, ...]


class OrientationRow(NamedTuple):
    """One temporal subject and answer, with exactly the passages it reaches."""

    key: str
    passages: tuple[OrientationPassage, ...]
    group: AnnotationGroup
    # orientation-v2's Passage cell; empty for v1, whose cell is unchanged.
    passage_display: str = ""
    context_label: str = ""
    context_sources: tuple[str, ...] = ()
    subject_label: str = ""
    passage_start: bool = True
    passage_end: bool = True
    setting_label: str = ""
    calendar_estimate: _chronology.OrientationCalendarEstimate | None = None


class AnnotationProjection(NamedTuple):
    """A stable publication projection of a proper chronology dossier."""

    document: str
    calendar: str
    mass: str
    system: str
    profile: str
    state: str
    reason: str
    elements: tuple[AnnotationElement, ...]
    appointment_dependencies: tuple[tuple[str, str], ...] = ()
    appointment_notes: tuple[str, ...] = ()
    comparison_dependencies: tuple[tuple[str, str], ...] = ()
    presentation: str = ""
    orientation_rows: tuple[OrientationRow, ...] = ()
    has_partial_comparisons: bool = False


# --- From a leaf id to its mass --------------------------------------------

# The identity prefix a leaf id carries. `tools/check-proper-identity` owns the
# grammar and the scope gate has already refused an unregistered one by the
# time anything here runs; this only needs the prefix in order to look the mass
# up, so it matches the prefix and nothing else about the slug.
PREFIX = re.compile(r"\A([0-9]{2}|[fm][0-9]{2})-")

# A ritual identity, which the calendar transcribed here appoints no mass entry
# for. See `formulary_state`.
RITUAL = re.compile(r"\Am[0-9]{2}\Z")

# The two answers to "does the calendar appoint this identity a formulary".
APPOINTED = "appointed"
NO_CALENDAR_FORMULARY = "no-calendar-formulary"


def formulary_state(document: str, root: Path = ROOT) -> tuple[str, str]:
    """`(state, reason)`: does the calendar appoint this identity a formulary?

    A ritual identity — `m01`, in `ritual/m01-nuptial-mass` — is appointed by
    a rite and not by a day, and the 1962 calendar transcribed in
    `src/sources/calendars` carries the book's temporal and sanctoral cycles.
    No mass entry there holds an `M` registry value, so there is no formulary
    for this wiring to resolve. `tools/check-proper-identity` meets the same
    gap from the other side and accepts an `m` prefix on its grammar alone;
    the comment "Why ritual identities stop at the grammar" in that tool is
    the full statement of why, and this is the same fact answered in this
    module's own terms.

    It is an ANSWER and not an error, because the two are not the same fact.
    An unregistered numeric identity is a leaf claiming to be a day the
    calendar does not have, and is refused. A ritual leaf is a real published
    document whose Scripture this repository's calendar sources do not
    encode: the honest record says exactly that, so a bound run can carry one
    instead of having no compliant path at all. What the record must not do
    is imply the rite appoints no Scripture — it appoints a great deal — so
    the reason travels with the state wherever the state is printed.
    """
    prefix = identity_prefix(document, root)
    if RITUAL.match(prefix):
        return NO_CALENDAR_FORMULARY, (
            f"identity {prefix!r} is a ritual Mass, appointed by a rite and "
            f"not by a day, and no mass entry in the {CALENDAR} calendar "
            f"carries an M registry value; this wiring reaches Scripture "
            f"through the calendar, so it can resolve no appointed loci here. "
            f"That is a limit of the calendar sources, not a statement that "
            f"the rite appoints no Scripture, and no date may be supplied "
            f"from anywhere else to fill it"
        )
    return APPOINTED, ""


def _base_document(document: str, root: Path = ROOT) -> str:
    """Drop an unqualified-collection language marker without opening extra files for default 1962 ids."""
    if document.startswith("liturgy/roman-rite/1962/propers/"):
        return document
    import _site_languages

    table = root if (root / _site_languages.RECORD).is_file() else _site_languages.ROOT
    try:
        return _site_languages.collection_identity(document, table)
    except ValueError as exc:
        raise ChronologyWiringError(str(exc)) from exc


def identity_prefix(document: str, root: Path = ROOT) -> str:
    """The catalog identity a leaf id claims, e.g. `54`."""
    if any(part in {"", ".", ".."} for part in document.split("/")):
        raise ChronologyWiringError(f"{document!r} does not name a supported proper family")
    base = _base_document(document, root)
    if not base.startswith("liturgy/roman-rite/1962/propers/"):
        raise ChronologyWiringError(f"{document!r} does not name a supported proper family")
    slug = base.rstrip("/").rpartition("/")[2]
    matched = PREFIX.match(slug)
    if matched is None:
        raise ChronologyWiringError(
            f"{document!r} does not name a 1962 proper leaf: its slug must "
            f"begin with a two-digit, f- or m-prefixed catalog identity"
        )
    return matched.group(1)


@lru_cache(maxsize=4)
def _calendar_document(root: Path) -> dict:
    return _calendars.load_document(root / CALENDARS, CALENDAR)


def mass_of(document: str, root: Path = ROOT) -> tuple[str, dict]:
    """The calendar mass entry whose registry value is this leaf's identity."""
    prefix = identity_prefix(document, root)
    calendar = _calendar_document(root)
    found = [
        (key, mass)
        for key, mass in _calendars.mass_index(calendar).items()
        if str(mass.get("registry") or "").lower() == prefix
    ]
    if not found:
        raise ChronologyWiringError(
            f"identity {prefix!r} is registered by no mass entry in the "
            f"{CALENDAR} calendar, so nothing here can name its appointed "
            f"Scripture"
        )
    if len(found) > 1:
        raise ChronologyWiringError(
            f"identity {prefix!r} is registered by {len(found)} mass entries "
            f"({', '.join(key for key, _ in found)}); one identity names one "
            f"formulary, and this one names more than one"
        )
    return found[0]


# --- From a mass to its loci ------------------------------------------------

SLUG = re.compile(r"[^a-z0-9]+")


def element_key(name: str) -> str:
    """The manifest's element key for a proper's printed name.

    `proper-components.toml` keys an element `introit`; the calendar prints it
    `Introit`. One rule, here, so the manifest and this record cannot come to
    spell the same element two ways.
    """
    return SLUG.sub("-", name.strip().lower()).strip("-")


@lru_cache(maxsize=1)
def _tokens() -> dict[str, str]:
    """Modern book name to the token every locus in this repository uses."""
    return {book["name"]: book["token"] for book in _canon.books()}


@lru_cache(maxsize=1)
def _verse_counts() -> dict[tuple[str, int], int]:
    """Only read when a citation leaves a range open at one end."""
    return _chronology.verse_counts()


def _loci_of(entry: dict, where: str) -> list[str]:
    """One citation's verses, as loci in the corpus's own spelling."""
    book = str(entry.get("book") or "")
    token = _tokens().get(book)
    if token is None:
        raise ChronologyWiringError(
            f"{where}: the calendar cites book {book!r}, which the canonical "
            f"book index does not name; a locus cannot be built from it"
        )
    out: list[str] = []
    for span in entry.get("ranges") or []:
        if not isinstance(span, dict):
            continue
        try:
            pieces = range_to_loci(span.get("begin") or {}, span.get("end"))
        except ValueError as exc:
            raise ChronologyWiringError(f"{where}: {exc}") from exc
        for piece in pieces:
            chapter = int(piece["chapter"])
            first = piece.get("first")
            last = piece.get("last")
            if first is None:
                first = 1
            if last is None:
                last = _verse_counts().get((token, chapter))
                if last is None:
                    raise ChronologyWiringError(
                        f"{where}: the canonical edition counts no verses at "
                        f"{token} {chapter}, so an open citation cannot be "
                        f"closed"
                    )
            out.extend(
                f"{token}.{chapter}.{verse}"
                for verse in range(int(first), int(last) + 1)
            )
    return out


def appointed(document: str, root: Path = ROOT) -> list[tuple]:
    """Each appointed element as `(key, name, refs, loci, citations)`, in missal order.

    `citations` are the same printed refs with their structured ranges, in the
    calendar's declared numbering, for orientation-v2's Passage display only.

    Elements the missal composes rather than quotes — Collect, Secret,
    Postcommunion — carry no Scripture and appear with no loci. They are kept
    in the list rather than dropped, because a record that showed only the
    scriptural elements would leave a reader unable to tell an element with no
    Scripture from one this pass forgot.
    """
    if formulary_state(document, root)[0] != APPOINTED:
        return []
    calendar = _calendar_document(root)
    numbering = str(calendar.get("psalm_numbering") or "")
    if numbering != REQUIRED_NUMBERING:
        raise ChronologyWiringError(
            f"the {CALENDAR} calendar declares psalm numbering {numbering!r} "
            f"and the chronology corpus answers in {REQUIRED_NUMBERING!r}; a "
            f"psalm locus may not cross that boundary unconverted, and this "
            f"wiring converts nothing"
        )
    key, mass = mass_of(document, root)
    entries, problems = _calendars.resolve_propers(calendar, mass)
    if problems:
        raise ChronologyWiringError(
            f"mass {key}: the calendar cannot resolve this formulary: "
            f"{'; '.join(problems)}"
        )
    # Calendar form ids distinguish repeated slots, even when their verses
    # agree. The Christmas leaf names its three Masses in missal order.
    forms = mass.get("forms") or []
    form_ids = {
        str(form["name"]): str(form["id"])
        for form in forms
        if isinstance(form, dict) and form.get("name") and form.get("id")
    }
    nativity = key == "nativitate-domini-octave"
    if nativity and (len(form_ids) != len(forms) or tuple(form_ids.values()) != NATIVITY_FORMS):
        raise ChronologyWiringError(f"mass {key}: expected night, dawn and day in order")
    out = []
    procession_number = 0
    for label, proper, _provenance in entries:
        name = str(proper.get("name") or "")
        form_id = form_ids.get(label)
        slot = element_key(name)
        if key == "palm-sunday" and slot == "procession-antiphon":
            # The Missal numbers these across the intervening hymn (833–841).
            # Keep even the antiphons without a citation in that numbering.
            procession_number += 1
            slot = f"{slot}-{procession_number}"
            name = f"{name} {procession_number}"
        if nativity and not form_id:
            raise ChronologyWiringError(f"mass {key}: unknown form {label!r}")
        if form_id:
            slot = f"{form_id}-{slot}"
            name = f"{form_id.title()} {name}" if nativity else f"{name} ({form_id.title()} Mass)"
        where = f"mass {key} proper {name!r}"
        refs: list[str] = []
        loci: list[str] = []
        citations: list[Citation] = []
        for entry in proper.get("verses") or []:
            if not isinstance(entry, dict):
                continue
            refs.append(str(entry.get("ref") or ""))
            queries = _loci_of(entry, where)
            # The calendar names the whole psalm. The Missal (831, pp. 131–132)
            # begins with Omnes gentes, not the inscription to the sons of Core.
            if (key == "palm-sunday" and slot == "second-antiphon-at-the-distribution-of-palms"
                    and refs[-1] == "Psalm 46" and queries == [f"Ps.46.{i}" for i in range(1, 11)]):
                queries = queries[1:]
            # Ecce advenit (1962, nos. 251 and 286) numbers the opening
            # petition as verse 1. The corpus counts the inscription alone
            # as 1 and includes both petitions in the envelope of verse 2.
            different_division = (
                slot == "introit" and queries == ["Ps.71.1"] and key in {
                    "epiphania-domini", "commemoratione-baptismatis-domini-nostri-iesu-christi",
                }
            )
            loci.extend(["Ps.71.2"] if different_division else queries)
            citations.append(Citation(refs[-1], str(entry.get("book") or ""), numbering,
                                      _citation_ranges(entry.get("ranges") or []), different_division))
        seen: dict[str, None] = {}
        for locus in loci:
            seen.setdefault(locus, None)
        out.append((slot, name, tuple(refs), tuple(seen), tuple(citations)))
    return out


def _citation_ranges(ranges: list) -> tuple:
    """Structured citation ranges as immutable `(chapter, verse, part)` endpoints.

    Display data only, built for every dossier: a span this cannot read is
    left out rather than refused, and orientation-v2 refuses the incomplete
    citation when it needs it (`_element_citations`). No v1 output reads it.
    """
    def edge(marker: dict, chapter: object):
        chapter = marker.get("chapter") or chapter
        verse = marker.get("verse")
        if not isinstance(chapter, int) or not (verse is None or isinstance(verse, int)):
            return None
        return (chapter, verse, str(marker.get("part") or ""))
    held = []
    for span in ranges:
        if not isinstance(span, dict) or not isinstance(span.get("begin"), dict):
            return ()
        begin = edge(span["begin"], None)
        end = edge(span.get("end") or span["begin"], begin[0] if begin else None)
        if begin is None or end is None:
            return ()
        held.append((begin, end))
    return tuple(held)


# The adapter's appointment note: `<key>: <ref>; <kind>; <system> numbering; ...`.
APPOINTMENT_NOTE = re.compile(
    r"\A(?P<key>[a-z0-9]+(?:-[a-z0-9]+)*): (?P<ref>.+); "
    r"(?:appointed|adaptation|identified-basis|response); (?P<system>[a-z]+) numbering; ")


def _postconciliar_citations(appointments: tuple, notes: tuple[str, ...]) -> dict[str, tuple[Citation, ...]]:
    """The adapter's validated citations, with the numbering each declares.

    The adapter's query-shaped return carries no per-citation numbering; its
    appointment notes, which it writes once per citation, do. The printed ref
    is the citation itself, optionally prefixed `Cf.`, and is parsed by the
    same canonical citation parser the adapter used.
    """
    import _proper_chronology_inputs

    parse = _proper_chronology_inputs._citations().parse_citation
    declared: dict[tuple[str, str], set[str]] = {}
    for note in notes:
        match = APPOINTMENT_NOTE.match(note)
        if match:
            declared.setdefault((match["key"], match["ref"]), set()).add(match["system"])
    held: dict[str, tuple[Citation, ...]] = {}
    for key, _name, refs, _loci in appointments:
        citations = []
        for ref in refs:
            # Display data only; an unreadable citation is held incomplete and
            # refused by orientation-v2 alone (`_element_citations`).
            systems = declared.get((key, ref), set())
            try:
                passage = parse(ref.removeprefix("Cf. "))
            except ValueError:
                passage = {"book": "", "ranges": []}
            citations.append(Citation(ref, passage["book"],
                                      next(iter(systems)) if len(systems) == 1 else "",
                                      _citation_ranges(passage["ranges"])))
        held[key] = tuple(citations)
    return held


# --- From loci to the corpus's answer ---------------------------------------


def _claims_at(locus: str, profile: str | None, corpus_root: Path | None) -> tuple[str, str, list[Claim]]:
    """`chronology()` for one locus, reduced to what this record carries."""
    answer = _chronology.chronology(locus, profile=profile, root=corpus_root)
    if not answer.resolved:
        return answer.status, answer.reason, []
    claims = [_assertion_claim(item, str(answer.locus), corpus_root) for item in answer.assertions]
    return answer.status, answer.note, claims


def _assertion_claim(item, locus: str, corpus_root: Path | None = None) -> Claim:
    corpus = _chronology.load(corpus_root)
    subject = corpus.events.get(item.subject) or corpus.units.get(item.subject)
    return Claim(
            relation=item.relation,
            subject=item.subject,
            title=item.title,
            label=item.claim.date.label,
            date=str(item.claim.date),
            precision=item.claim.date.precision,
            disposition=item.claim.disposition,
            answerability=item.claim.answerability,
            basis_class=item.claim.basis_class,
            profile=item.claim.profile,
            sources=tuple(item.claim.sources),
            reaches=(
                Reach(
                    locus=locus,
                    inherited=item.inherited,
                    scope=item.scope,
                ),
            ),
            derived=item.claim.date.derived,
            binding_sources=tuple(getattr(item, "binding_sources", ())),
            orientation_title=subject.orientation_title if subject else "",
            orientation_label=item.claim.orientation_label,
            orientation_qualification=(item.claim.orientation_qualification
                                       or item.claim.context_qualification),
            reporting_exception=item.claim.reporting_exception,
        )


def _anchor_contexts(elements: tuple[Element, ...], corpus_root: Path | None) -> tuple[AnchorContext, ...]:
    contexts = []
    for element in elements:
        # Only a boundary assertion common to every appointed locus may bring
        # its anchor into the element-wide projection. Never widen a mixed row.
        for parent in element.publication_claims:
            if parent.precision != "boundary" or not parent.reaches:
                continue
            locus = parent.reaches[0].locus
            answer = _chronology.chronology(locus, profile=parent.profile, root=corpus_root)
            for context in _chronology.anchor_contexts(answer, corpus_root):
                owner = _assertion_claim(context.parent, locus, corpus_root)
                if owner.identity_key() != parent.identity_key():
                    continue
                candidates = []
                for index, claim in context.claims:
                    projected = Claim(
                        relation="anchor-context", subject=context.subject,
                        title=context.title, label=claim.date.label,
                        date=str(claim.date), precision=claim.date.precision,
                        disposition=claim.disposition, answerability=claim.answerability,
                        basis_class=claim.basis_class, profile=claim.profile,
                        sources=claim.sources, reaches=(), derived=claim.derived,
                        orientation_title=_chronology.load(corpus_root).events[context.subject].orientation_title,
                        orientation_label=claim.orientation_label,
                        orientation_qualification=(claim.orientation_qualification
                                                   or claim.context_qualification),
                        reporting_exception=claim.reporting_exception,
                    )
                    candidates.append(AnchorCandidate(index, projected,
                        claim.context_qualification, claim.basis, claim.note,
                        claim.reporting_exception, claim.orientation_qualification))
                contexts.append(AnchorContext(element.key, parent, context.subject,
                    context.title, context.direction, tuple(candidates)))
    return tuple(contexts)


NONUNIFORM = "nonuniform"


def _claim_maps(
    answers: list[tuple[str, str, str, list[Claim]]],
) -> list[dict[tuple, tuple[Claim, ...]]]:
    """Assertion identities at each locus, without losing reach routes."""
    out: list[dict[tuple, tuple[Claim, ...]]] = []
    for _locus, _status, _reason, claims in answers:
        grouped: dict[tuple, list[Claim]] = {}
        for claim in claims:
            grouped.setdefault(claim.identity_key(), []).append(claim)
        out.append(
            {
                identity: tuple(candidates)
                for identity, candidates in grouped.items()
            }
        )
    return out


def _aggregate_claims(
    by_locus: list[dict[tuple, tuple[Claim, ...]]], identities: set[tuple]
) -> tuple[Claim, ...]:
    """Claims with every distinct locus-to-scope route retained."""
    aggregated: list[Claim] = []
    for identity in identities:
        first: Claim | None = None
        reaches: dict[tuple, Reach] = {}
        binding_sources: set[str] = set()
        for claims in by_locus:
            candidates = claims.get(identity)
            if candidates is None:
                continue
            for claim in candidates:
                if first is None:
                    first = claim
                for reach in claim.reaches:
                    reaches.setdefault(reach.sort_key(), reach)
                binding_sources.update(claim.binding_sources)
        if first is not None:
            aggregated.append(
                first._replace(
                    reaches=tuple(
                        reaches[key] for key in sorted(reaches)
                    ),
                    binding_sources=tuple(sorted(binding_sources)),
                )
            )
    return tuple(sorted(aggregated, key=Claim.sort_key))


def _all_claims(
    answers: list[tuple[str, str, str, list[Claim]]],
) -> tuple[Claim, ...]:
    """Every resolved assertion, including locus-specific ones."""
    by_locus = _claim_maps(answers)
    identities = set().union(*(set(claims) for claims in by_locus))
    return _aggregate_claims(by_locus, identities)


def _common_claims(
    answers: list[tuple[str, str, str, list[Claim]]],
) -> tuple[tuple[Claim, ...], str, str]:
    """Claims safe for one element-wide cell, plus its truthful status.

    A Date cell is labelled with the whole appointed element, not one verse of
    it. An assertion therefore survives only when every appointed locus
    supports the same assertion identity. Unioning the per-locus answers made
    a claim about one constituent look true of the entire cell.
    """
    if not answers:
        return (), "", ""

    by_locus = _claim_maps(answers)
    common = set(by_locus[0])
    for claims in by_locus[1:]:
        common.intersection_update(claims)
    held = _aggregate_claims(by_locus, common)

    union = set().union(*(set(claims) for claims in by_locus))
    omitted = union - common
    statuses = [status for _locus, status, _reason, _claims in answers]
    reasons = [
        reason
        for _locus, _status, reason, _claims in answers
        if reason
    ]

    if held:
        # The corpus owns this distinction too: a dated textual witness alone
        # is ``attestation-only`` and must not be relabelled as a composition
        # claim merely because both relations are part of textual history.
        status = _chronology._status_of(held)
        if omitted:
            detail = ", ".join(
                f"{locus}={locus_status}"
                for locus, locus_status, _reason, _claims in answers
            )
            return (
                held,
                status,
                "Only assertions supported at every appointed locus are "
                f"carried; locus-specific assertions were omitted ({detail}).",
            )
        return held, status, reasons[0] if reasons else ""

    if not union and len(set(statuses)) == 1:
        return (), statuses[0], reasons[0] if reasons else ""

    detail = ", ".join(
        f"{locus}={status}" for locus, status, _reason, _claims in answers
    )
    return (
        (),
        NONUNIFORM,
        "No single chronology assertion applies across every appointed "
        f"locus ({detail}); the element-wide Date cell must not print a "
        "locus-specific claim.",
    )


def _audit_status(
    answers: list[tuple[str, str, str, list[Claim]]],
) -> tuple[str, str]:
    """The strongest per-locus corpus answer, without publication inference."""
    if not answers:
        return "", ""
    statuses = [status for _locus, status, _reason, _claims in answers]
    status = min(
        statuses,
        key=lambda item: _chronology.STATUS_ORDER.get(item, 99),
    )
    reason = next(
        (
            reason
            for _locus, _status, reason, _claims in answers
            if reason
        ),
        "",
    )
    return status, reason


def _profile_comparisons(
    document: str,
    elements: tuple[Element, ...],
    default_profile: str,
    root: Path,
    provider: str,
    corpus_root: Path | None,
) -> tuple[tuple[ProfileComparison, ...], tuple[tuple[str, str], ...]]:
    """Load and resolve an optional, explicit evidence-profile comparison.

    The input selects one exact corpus subject and relation under one evidence
    profile for one appointed element or book within it. The query is repeated
    for every selected locus and intersected like the default publication answer. Nothing from
    this path is inserted into ``Element.publication_claims``: keeping the two
    collections separate is what prevents a comparison from becoming an ad hoc
    fallback or a silent cross-profile union.
    """
    import _proper_chronology_comparisons as comparison_inputs
    corpus = _chronology.load(corpus_root)
    by_key = {element.key: element for element in elements}
    try:
        rows, dependencies = comparison_inputs.load(
            document, root, provider, default_profile, corpus.profiles, elements
        )
    except ValueError as exc:
        raise ChronologyWiringError(str(exc)) from exc
    comparisons: list[ProfileComparison] = []
    for row in rows:
        key, element_key, profile, relation, subject, book = row
        where = f"{COMPARISONS_INPUT} comparison {key!r}"
        element = by_key[element_key]
        answers: list[tuple[str, str, str, list[Claim]]] = []
        for locus in element.loci:
            if book is not None and locus.partition(".")[0] != book:
                continue
            status, reason, claims = _claims_at(locus, profile, corpus_root)
            selected = [
                claim for claim in claims
                if claim.relation == relation and claim.subject == subject
            ]
            answers.append((locus, status, reason, selected))
        claims, status, reason = _common_claims(answers)
        if not claims:
            scope = f"{element_key!r} in {book!r}" if book else repr(element_key)
            raise ChronologyWiringError(
                f"{where}: {profile!r} returns no {relation!r} assertion for "
                f"{subject!r} at every locus of {scope}"
            )
        if any(claim.profile != profile for claim in claims):
            raise ChronologyWiringError(
                f"{where}: explicit evidence-profile query returned another profile"
            )
        # A reader is shown the profile's own reader-facing name, never its id;
        # a profile that declares none cannot be compared on a page.
        reader_name = str(
            (corpus.profiles.get(profile, {}).get("display") or {}).get(
                "reader_name", "")
        ).strip()
        if not reader_name:
            raise ChronologyWiringError(
                f"{where}: evidence profile {profile!r} declares no "
                f"display.reader_name in profiles.yaml, so a Date cell could "
                f"name it only by its id"
            )
        comparisons.append(ProfileComparison(
            key=key,
            element_key=element_key,
            requested_profile=profile,
            relation=relation,
            subject=subject,
            status=status,
            reason=reason,
            claims=claims,
            requested_profile_name=reader_name,
            book=book,
        ))

    return tuple(comparisons), dependencies


def dossier(
    document: str,
    root: Path = ROOT,
    profile: str | None = None,
    corpus_root: Path | None = None,
    provider: str = "claude",
) -> Dossier:
    """Everything the corpus answers about a proper's appointed Scripture."""
    # `_chronology.chronology` resolves an omitted profile to the corpus's
    # declared default. Resolve it once here as well, before any query or early
    # return, so the audit record names the policy that actually produced it
    # instead of recording the empty spelling by which the caller requested
    # that policy. `load` is cached, and every locus query reaches the same
    # cached corpus through the chronology seam below.
    effective_profile = profile or _chronology.load(corpus_root).default_profile
    inputs = None
    if document.startswith("liturgy/roman-rite/postconciliar/"):
        import _proper_chronology_inputs

        try:
            inputs = _proper_chronology_inputs.load(document, root, provider, _loci_of)
        except ValueError as exc:
            raise ChronologyWiringError(str(exc)) from exc
        state, reason = APPOINTED, ""
    else:
        state, reason = formulary_state(document, root)
    if state != APPOINTED:
        # Empty, and valid: the record exists, says which identity it is for,
        # and says in the corpus's absence why it lists nothing. A gate can
        # regenerate and compare it like any other, and a leaf carrying it
        # still may not print a chronology claim, because there is no element
        # for one to be true of.
        return Dossier(
            document=document,
            calendar=CALENDAR,
            mass="",
            system=REQUIRED_NUMBERING,
            profile=effective_profile,
            state=state,
            reason=reason,
            elements=(),
        )
    if inputs is None:
        mass_key, _mass = mass_of(document, root)
        appointments = appointed(document, root)
    else:
        mass_key = inputs.formula
        held_citations = _postconciliar_citations(inputs.elements, inputs.notes)
        appointments = [(*element, held_citations[element[0]]) for element in inputs.elements]
    elements = []
    for key, name, refs, loci, citations in appointments:
        answers: list[tuple[str, str, str, list[Claim]]] = []
        for locus in loci:
            status, reason, found = _claims_at(
                locus, effective_profile, corpus_root
            )
            answers.append((locus, status, reason, found))
        claims = _all_claims(answers)
        status, reason = _audit_status(answers)
        publication_claims, publication_status, publication_reason = (
            _common_claims(answers)
        )
        elements.append(
            Element(
                key=key,
                name=name,
                refs=refs,
                loci=loci,
                status=status,
                reason=reason,
                claims=claims,
                publication_status=publication_status,
                publication_reason=publication_reason,
                publication_claims=publication_claims,
                citations=citations,
            )
        )
    held_elements = tuple(elements)
    comparisons, comparison_dependencies = _profile_comparisons(
        document, held_elements, effective_profile, root, provider, corpus_root
    )
    return Dossier(
        document=document,
        calendar="postconciliar" if inputs is not None else CALENDAR,
        mass=mass_key,
        system=REQUIRED_NUMBERING,
        profile=effective_profile,
        state=state,
        reason=reason,
        elements=held_elements,
        appointment_dependencies=inputs.dependencies if inputs is not None else (),
        appointment_notes=inputs.notes if inputs is not None else (),
        profile_comparisons=comparisons,
        comparison_dependencies=comparison_dependencies,
        anchor_contexts=_anchor_contexts(held_elements, corpus_root),
        presentation=presentation_contract(root / "src" / provider / document),
        orientation_contexts=_chronology.load(corpus_root).orientation_contexts,
        orientation_subject_labels=_chronology.load(corpus_root).orientation_subject_labels,
        orientation_settings=_chronology.load(corpus_root).orientation_settings,
        orientation_calendar_estimates=_chronology.load(corpus_root).orientation_calendar_estimates,
    )


def presentation_contract(leaf: Path, *, required: bool = False,
                          current: bool = False) -> str:
    """Presentation opts in without changing the corpus answer or old artifacts.

    Every orientation presentation validates, so a published v1, v2 or v3
    leaf keeps regenerating its own bytes. `current` is the new-run gate: it requires the
    declaration and requires it to be `ORIENTATION_PRESENTATION`.
    """
    required = required or current
    path = leaf / "proper-components.toml"
    data = tomllib.loads(path.read_text()) if path.is_file() else {}
    # A leaf whose manifest cannot or does not declare a presentation (no
    # manifest, or one without the key -- every schema-1 manifest) reads the
    # header of its generated annotations. The generated Scriptural Date and
    # Location page writes orientation-v3 for every proper, so this is how a
    # legacy manifest's leaf states the rows its page prints.
    if "chronology_presentation" not in data and not required:
        generated = leaf / ANNOTATIONS_RECORD
        if generated.is_file():
            declarations = re.findall(r"^% presentation: (.*)$", generated.read_text(), re.M)
            if declarations:
                if len(declarations) != 1 or declarations[0] not in ORIENTATION_PRESENTATIONS:
                    raise ChronologyWiringError("unknown or repeated generated chronology presentation")
                # Before authoring creates the manifest, this generated header
                # selects format only. Currency still regenerates every byte
                # from the corpus, never trusting a claim in the carried file.
                return declarations[0]
    value = data.get("chronology_presentation", "")
    if not value and not required:
        return ""
    if value not in ORIENTATION_PRESENTATIONS or data.get("schema") != 2:
        raise ChronologyWiringError(
            f"chronology_presentation must be {ORIENTATION_PRESENTATION!r} "
            f"(or published {ORIENTATION_V1!r}/{ORIENTATION_V2!r}/{ORIENTATION_V3!r}) "
            "in a schema-2 proper-components.toml")
    if current and value != ORIENTATION_PRESENTATION:
        raise ChronologyWiringError(
            f"new proper-study runs require chronology_presentation = "
            f"{ORIENTATION_PRESENTATION!r}; {value!r} is retained for published leaves only")
    return value


# --- From the audit record to publication annotations ----------------------

ABSOLUTE_POINT = re.compile(
    r"\A(?P<about>about )?(?P<year>[0-9]+) "
    r"(?P<era>A\.D\.|B\.C\.|A\.M\.)\Z"
)
ABSOLUTE_SPAN = re.compile(
    r"\A(?P<first>[0-9]+) (?P<era>A\.D\.|B\.C\.|A\.M\.)(?:-| to )"
    r"(?P<last>[0-9]+) (?P=era)\Z"
)


def _is_century_notation(span: re.Match[str]) -> bool:
    """Whether interval endpoints only notate one or more whole centuries.

    The corpus profile's ``display.century_notation`` contract says these
    endpoints are storage normalization and neither endpoint is asserted. The
    A B.C. envelope starts on a hundred and ends on a year ending in 01; an
    A.D. or A.M. envelope runs in the other direction. Multi-century envelopes
    such as Job's retain the same signature.
    """
    first = int(span.group("first"))
    last = int(span.group("last"))
    if span.group("era") == "B.C.":
        return first % 100 == 0 and last % 100 == 1
    return first % 100 == 1 and last % 100 == 0


RELATION_LABELS = {
    "traditional-attribution": "Traditional attribution",
    "composition": "Composition",
    "final-formation": "Final formation",
    "textual-attestation": "Textual attestation",
    "narrated-event": "Event",
    "utterance": "Utterance",
    "historical-setting": "Historical setting",
    "superscription-setting": "Superscription setting",
    "retrospective-event": "Retrospective event",
    "prophecy-given": "Prophecy given",
    "prophetic-referent": "Prophetic referent",
}

# Publication orientation differs deliberately from the stable query order.
# An author's era, a passage's setting, and its writing answer separate asks.
ANNOTATION_RELATIONS = (
    "traditional-attribution",
    "superscription-setting",
    "historical-setting",
    "narrated-event",
    "utterance",
    "retrospective-event",
    "composition",
    "final-formation",
    "prophecy-given",
    "prophetic-referent",
    "textual-attestation",
)
ANNOTATION_RELATION_ORDER = {
    relation: index for index, relation in enumerate(ANNOTATION_RELATIONS)
}

# A prophetic fulfilment and an attributed author's era do not identify the
# historical occasion of the psalm's own scene.
PSALM_OCCASION_RELATIONS = frozenset({
    "historical-setting", "superscription-setting", "narrated-event",
    "retrospective-event", "utterance",
})

# An orientation row whose only dates were admitted by a reporting exception
# that the corpus has not yet qualified; see `orientation_rows`.
QUALIFICATION_PENDING = "qualification-pending"

GAP_DISPLAY = {
    QUALIFICATION_PENDING: "Date withheld until its source qualification is recorded",
    "undated-in-tradition": "Undated in the traditional chronology corpus",
    "research-pending": "Chronology research pending",
    "not-alignable": "Chronology not alignable",
    "textually-distinct": "Textually distinct chronology",
    NONUNIFORM: "No single date applies across every cited locus",
}


# A HEDGE ON THE YEAR. A span's structured endpoints cannot say that the source
# hedged them; only its words can, so the label is read for the source's own
# approximation word -- but only where the word governs a year. "around" and a
# printed "c."/"ca."/"circ." were missing until 2026-10-01, and "around A.D.
# 80–100" printed as the exact span "A.D. 80–100". A word that hedges
# something else does not make the year approximate: "about Easter A.D. 57"
# states the year and hedges the season. So "about", "around" and "circa"
# count only when what follows is a year, an era or "the year(s)", and "c.",
# "ca." and "circ." only before a year or an era, in lower case, because the
# "C." of "A. C. 1491" (ante Christum) is an era, not a hedge. "approximately"
# qualifies the figures it is printed with, wherever it stands ("from the year
# 90 to 100 (approximately)"). The content preflight reads printed prose by
# this same definition (`_date_signature`), so the page and the check cannot
# disagree about what a hedge is.
_ERA_TOKEN = r"(?:A\.\s?D\.|B\.\s?C\.|A\.\s?M\.)"
YEAR_HEDGE = re.compile(
    rf"(?i:\b(?:about|around|circa)\s+(?:the\s+)?(?:years?\s+)?"
    rf"(?:{_ERA_TOKEN}\s*)?[0-9])"
    r"|(?i:\bapprox(?:imately)?\b)"
    rf"|(?<![A-Za-z])(?:c|ca|circ)\.\s*~?\s*(?=[0-9]|{_ERA_TOKEN})"
)


def hedges_the_year(text: str) -> bool:
    """Whether printed date wording hedges its year, by `YEAR_HEDGE`."""
    return bool(YEAR_HEDGE.search(" ".join(text.replace("~", " ").split())))


def _sentence(text: str, initial: bool) -> str:
    """Source wording opening a sentence, or continuing one unchanged."""
    return text[:1].upper() + text[1:] if initial else text


def concise_display_label(claim: Claim, *, initial: bool = True) -> str:
    """A compact, deterministic display of one structured corpus date.

    A claim carrying a `derivation` is marked "(derived)" after its value,
    as a duration is marked "(duration)", because guidance §10 requires a
    derived claim to be "visibly derived wherever it is displayed". Until
    2026-10-01 the derived A.D. years of the Naim and Bread of Life events
    printed as bare years ("Event: A.D. 27."), indistinguishable from a year a
    source states; the word "derived" survived only in the sealed source label.
    A display that already opens with the word is not marked twice.
    """
    value = _concise_value(claim, initial=initial)
    if claim.derived and not re.match(r"(?i)derived\b", value):
        value += " (derived)"
    return value


def _concise_value(claim: Claim, *, initial: bool = True) -> str:
    """The concise display of the date itself, before any derivation mark.

    Absolute endpoints are merely respelled; no endpoint or precision is
    changed, and a span whose source label hedges it ("about", "around",
    "circa", "c.") keeps that hedge as "c.". A relative claim cannot safely
    be shortened by clipping the source sentence, because a second clause can
    hold a second bound. Its projection therefore retains the full source
    wording, changing only the initial capitalization and terminal
    punctuation, and only where the display opens its sentence: `initial` is
    false where a subject title and comma already precede it, so source
    wording continues the sentence in its own case ("…, post-A.D. 70 date").

    A duration says how long and never when (§10.0). It is displayed as the
    source's own words for the length, quoted because they are the source's
    and not this projection's, with "(duration)" after them. The relation
    label already stands before the colon, so a second label ("Prophecy
    given: Duration: …") is never printed, and the longer source sentence the
    corpus keeps as the duration's statement stays in the audit record.
    """
    point = ABSOLUTE_POINT.match(claim.date)
    if point:
        prefix = "c. " if point.group("about") else ""
        return f"{prefix}{point.group('era')} {point.group('year')}"
    span = ABSOLUTE_SPAN.match(claim.date)
    if span:
        if _is_century_notation(span):
            return _sentence(claim.label.strip(), initial)
        prefix = "c. " if hedges_the_year(claim.label) else ""
        return (
            f"{prefix}{span.group('era')} {span.group('first')}\N{EN DASH}"
            f"{span.group('last')}"
        )
    if claim.precision == "relative":
        return _sentence(claim.label.strip().rstrip("."), initial)
    if claim.precision == "boundary":
        return _sentence(claim.date.strip(), initial)
    if claim.precision == "duration":
        words = claim.label.strip().rstrip(".") or claim.date.strip()
        return (f"\N{LEFT DOUBLE QUOTATION MARK}{words}"
                f"\N{RIGHT DOUBLE QUOTATION MARK} (duration)")
    return claim.date


def _annotation_claim(claim: Claim, *, name_subject: bool = False) -> AnnotationClaim:
    if name_subject or claim.relation not in _chronology.TEXTUAL_RELATIONS:
        display = f"{claim.title}, {concise_display_label(claim, initial=False)}"
    else:
        display = concise_display_label(claim)
    return AnnotationClaim(
        subject=claim.subject,
        title=claim.title,
        relation=claim.relation,
        label=claim.label,
        display_label=display,
        date=claim.date,
        precision=claim.precision,
        disposition=claim.disposition,
        profile=claim.profile,
        sources=claim.sources,
        reaches=claim.reaches,
    )


def _group_status(claims: tuple[AnnotationClaim, ...]) -> str:
    """The most cautious disposition on this subject under one relation."""
    dispositions = {claim.disposition for claim in claims}
    if "disputed" in dispositions:
        return "disputed"
    if "preferred" in dispositions:
        return "preferred"
    return "alternate"


def _gap_group(relation: str, status: str, reason: str) -> AnnotationGroup:
    return AnnotationGroup(
        relation=relation,
        status=status or "research-pending",
        reason=reason,
        claims=(),
    )


def annotations(found: Dossier, *, presentation: str | None = None) -> AnnotationProjection:
    """Project a dossier into complete, grouped publication annotations.

    Only elements with appointed Scripture need a Date cell. Every candidate
    in the element-wide publication intersection occurs exactly once in its
    relation-and-subject group; locus-specific claims remain in ``Element.claims``
    and are never promoted to the whole Date cell. A Gospel also always carries
    a narrated-event group. When the corpus supplies only composition
    chronology, that empty group makes the missing event chronology explicit
    instead of letting the book's composition date masquerade as the episode's
    date. Psalm elements likewise disclose an unresolved historical occasion;
    neither an attribution nor a later prophetic referent fills that gap.
    """
    selected = found.presentation if presentation is None else presentation
    if selected not in ("", *ORIENTATION_PRESENTATIONS):
        raise ChronologyWiringError(f"unknown chronology presentation: {selected!r}")
    if found.presentation and selected != found.presentation:
        raise ChronologyWiringError("presentation disagrees with proper-components.toml")
    projected: list[AnnotationElement] = []
    for element in found.elements:
        if not element.loci:
            continue

        by_relation: dict[str, dict[str, list[Claim]]] = {}
        for claim in element.publication_claims:
            by_relation.setdefault(claim.relation, {}).setdefault(
                claim.subject, []
            ).append(claim)

        groups: list[AnnotationGroup] = []
        for relation, subjects in by_relation.items():
            for subject in sorted(subjects):
                held = tuple(
                    _annotation_claim(claim, name_subject=len(subjects) > 1)
                    for claim in sorted(
                        subjects[subject],
                        key=lambda claim: (
                            _chronology.DISPOSITIONS.index(claim.disposition),
                            claim.date,
                            claim.label,
                        ),
                    )
                )
                groups.append(
                    AnnotationGroup(
                        relation=relation,
                        status=_group_status(held),
                        reason="",
                        claims=held,
                    )
                )

        # An element-wide comparison remains its own generated group. It is never appended
        # to ``publication_claims`` or grouped with the default answer even
        # when subject and relation happen to be the same.
        for comparison in found.profile_comparisons:
            if comparison.element_key != element.key or not comparison.covers_element(element):
                continue
            held = tuple(
                _annotation_claim(claim, name_subject=True)
                for claim in sorted(
                    comparison.claims,
                    key=lambda claim: (
                        _chronology.DISPOSITIONS.index(claim.disposition),
                        claim.date,
                        claim.label,
                    ),
                )
            )
            groups.append(AnnotationGroup(
                relation=comparison.relation,
                status=comparison.status,
                reason=comparison.reason,
                claims=held,
                requested_profile=comparison.requested_profile,
                requested_profile_name=comparison.requested_profile_name,
            ))
        # A scriptural element with no assertions still needs a visible answer
        # in its Date cell.  Composition is the date of the text itself, and is
        # the only relation a bare corpus gap can honestly stand for here.
        if not groups:
            groups.append(
                _gap_group(
                    "composition",
                    element.publication_status,
                    element.publication_reason,
                )
            )

        # Gospel dossiers promise both the episode and the text's composition.
        # `composition-only` otherwise makes the first one disappear silently.
        if ((element.key == "gospel" or element.key in NATIVITY_GOSPELS)
                and "narrated-event" not in by_relation):
            has_locus_specific_event = any(
                claim.relation == "narrated-event"
                for claim in element.claims
            )
            if has_locus_specific_event:
                groups.append(
                    _gap_group(
                        "narrated-event",
                        NONUNIFORM,
                        "No single narrated-event assertion applies across "
                        "every cited locus; the audit record retains the "
                        "locus-specific event answers.",
                    )
                )
            else:
                groups.append(
                    _gap_group(
                        "narrated-event",
                        "research-pending",
                        "No narrated-event assertion applies to the appointed "
                        "Gospel loci; the corpus supplies no event date here.",
                    )
                )

        if (any(locus.startswith("Ps.") for locus in element.loci)
                and not PSALM_OCCASION_RELATIONS.intersection(by_relation)):
            partial = any(
                claim.relation in PSALM_OCCASION_RELATIONS
                for claim in element.claims
            )
            groups.append(_gap_group(
                "historical-setting",
                NONUNIFORM if partial else "research-pending",
                ("No single historical occasion assertion applies across every "
                 "cited locus; the audit record retains the passage-specific "
                 "answers." if partial else
                 "The selected chronology profile supplies no historical "
                 "occasion date for these Psalm loci. An attribution, textual "
                 "history, or prophetic referent does not date that occasion."),
            ))
        for context in found.anchor_contexts:
            if (context.element_key != element.key
                    or context.parent not in element.publication_claims):
                continue
            groups.append(AnnotationGroup(
                relation="anchor-context", status="context", reason="",
                claims=tuple(_annotation_claim(candidate.claim, name_subject=False)
                             ._replace(display_label=_anchor_candidate_display(candidate))
                             for candidate in context.candidates),
                anchor_context=context,
            ))
        groups.sort(
            key=lambda group: (
                ANNOTATION_RELATION_ORDER.get(group.relation, 999),
                group.relation,
                group.requested_profile,
                group.claims[0].subject if group.claims else "",
            )
        )
        projected.append(
            AnnotationElement(
                key=element.key,
                name=element.name,
                refs=element.refs,
                status=element.publication_status,
                groups=tuple(groups),
            )
        )

    return AnnotationProjection(
        document=found.document,
        calendar=found.calendar,
        mass=found.mass,
        system=found.system,
        profile=found.profile,
        state=found.state,
        reason=found.reason,
        elements=tuple(projected),
        appointment_dependencies=found.appointment_dependencies,
        appointment_notes=found.appointment_notes,
        comparison_dependencies=found.comparison_dependencies,
        presentation=selected,
        orientation_rows=orientation_rows(found, selected) if selected else (),
        has_partial_comparisons=bool(found.book_scoped_elements()),
    )


def _orientation_claim(claim: Claim) -> AnnotationClaim:
    # A recurring month/day has no year; its source names the calendar/month.
    # The normalized 01-14 alone would read as an unexplained modern date.
    value = (claim.orientation_label or
             (claim.label if claim.precision in {"month-day", "day"}
              else concise_display_label(claim)))
    if claim.derived and (claim.orientation_label or claim.precision in {"month-day", "day"}):
        value += " (derived)"
    if claim.reporting_exception and not claim.orientation_qualification:
        raise ChronologyWiringError(
            f"{claim.subject}: an orientation claim admitted by reporting exception "
            "requires a source-owned orientation_qualification or context_qualification")
    if claim.orientation_qualification:
        if value.endswith(" (derived)"):
            value = value.removesuffix(" (derived)") + f" (derived; {claim.orientation_qualification})"
        else:
            value += f" ({claim.orientation_qualification})"
    return _annotation_claim(claim)._replace(
        title=claim.orientation_title or claim.title, display_label=value)


def _locus_order(locus: str) -> tuple[int, int, int]:
    token, chapter, verse = locus.split(".")
    order = list(_tokens().values())
    return (order.index(token), int(chapter), int(verse))


def _passage_spans(loci: tuple[str, ...]) -> list[tuple[str, int, list[tuple[int, int]]]]:
    """Canonical loci as `(token, chapter, [(first, last), ...])` verse runs."""
    chapters: dict[tuple[str, str], list[int]] = {}
    for locus in sorted(set(loci), key=_locus_order):
        token, chapter, verse = locus.split(".")
        chapters.setdefault((token, chapter), []).append(int(verse))
    held = []
    for (token, chapter), verses in chapters.items():
        spans = []
        first = last = verses[0]
        for verse in verses[1:]:
            if verse == last + 1:
                last = verse
            else:
                spans.append((first, last))
                first = last = verse
        spans.append((first, last))
        held.append((token, int(chapter), spans))
    return held


def _spell_spans(token: str, chapter: int, spans: list[tuple[int, int]]) -> str:
    return f"{token} {chapter}:" + ",".join(
        str(first) if first == last else f"{first}–{last}" for first, last in spans)


def _passage_refs(loci: tuple[str, ...]) -> tuple[str, ...]:
    """Compact canonical query envelopes, never a second citation parser."""
    return tuple(_spell_spans(token, chapter, spans) for token, chapter, spans in _passage_spans(loci))


def _gospel_pericope(key: str, presentation: str) -> bool:
    """Whether an element narrates a Gospel episode needing an event row."""
    if presentation == ORIENTATION_V1:
        # The published v1 rule, retained byte for byte. It also catches
        # `gospel-acclamation`, which narrates no event; v2 corrects it.
        return key.startswith("gospel")
    if key in GOSPEL_PERICOPE_KEYS:
        return True
    if (key.startswith("gospel") or key.endswith("-gospel")) and key not in NON_PERICOPE_GOSPEL_KEYS:
        raise ChronologyWiringError(
            f"{key}: unclassified Gospel element key; name it in GOSPEL_PERICOPE_KEYS "
            "or NON_PERICOPE_GOSPEL_KEYS before projecting orientation rows")
    return False


def _orientation_contexts_by_locus(found: Dossier, presentation: str | None = None) -> tuple[dict, dict]:
    """Apply a narrow caption only when it describes the whole appointed book or psalm slice."""
    presentation = presentation or found.presentation or ORIENTATION_PRESENTATION
    contexts = {}
    passage_keys = {}
    for element in found.elements:
        passages = {}
        for locus in element.loci:
            point = _chronology.parse_locus(locus)
            passage = point.token, point.chapter if point.token == "Ps" else None
            passage_keys[element.key, locus] = passage
            passages.setdefault(passage, []).append((locus, point))
        for members in passages.values():
            for item in found.orientation_contexts:
                if presentation == ORIENTATION_V3 and item.since_presentation == ORIENTATION_V4:
                    continue
                covered = [locus for locus, point in members
                           if _chronology._scope_covers(item.scope, point.token, point.chapter, point.verse)]
                # The loader orders nested contexts by size. Prefer a
                # description of the entire appointment to any fallbacks
                # collected for just some of its verses.
                if len(covered) == len(members):
                    # A description of a complete processional psalm can
                    # mention verses absent from a shorter Sunday antiphon.
                    if item.exact_passage and len(set(covered)) != len({
                        (span.token, span.chapter, verse) for span in item.scope
                        for verse in range(span.first, span.last + 1)
                    }):
                        continue
                    for locus in covered:
                        contexts[element.key, locus] = item
                    break
                if not item.whole_passage:
                    for locus in covered:
                        contexts.setdefault((element.key, locus), item)
    return contexts, passage_keys


def orientation_rows(found: Dossier, presentation: str | None = None) -> tuple[OrientationRow, ...]:
    """Group equal answers, retaining each subject's exact locus reach.

    The intersection used by the legacy Date cell cannot orient a mixed
    appointment. Here each locus contributes its complete relation/subject
    candidate set. Only equal sets share a row; neither a union of alternatives
    nor a date from one part can be attributed to another part.

    `presentation` defaults to the dossier's declaration, and to v1 for a
    dossier that declares none.
    """
    selected = presentation or found.presentation or ORIENTATION_V1
    if selected not in ORIENTATION_PRESENTATIONS:
        raise ChronologyWiringError(f"unknown chronology presentation: {selected!r}")
    # v4 computes v3's rows and then puts their corpus wording in reader form.
    shared = shared_table(selected)
    held: dict[str, tuple[AnnotationGroup, dict[str, set[str]]]] = {}
    contexts, passage_keys = _orientation_contexts_by_locus(found, selected) if shared else ({}, {})
    book_scoped = found.book_scoped_elements() if shared else set()

    def passage_signature(element: Element, locus: str) -> tuple:
        """Keep a passage's complete answer together, not one matching date.

        Two Psalms sharing a collection bound need separate dossiers. Within
        one appointment, split only where the complete candidate set changes;
        otherwise a broad composition row overlaps a narrower event row.
        """
        claims = tuple(claim._replace(reaches=()) for claim in element.claims
                       if any(reach.locus == locus for reach in claim.reaches))
        comparisons = tuple(
            # The selector controls which loci carry the answer. Only the
            # answer itself enters the established row identity.
            comparison._replace(key="", element_key="", claims=matching)[:-1]
            for comparison in found.profile_comparisons if comparison.element_key == element.key
            if (matching := tuple(claim._replace(reaches=()) for claim in comparison.claims
                                  if any(reach.locus == locus for reach in claim.reaches))))
        anchors = tuple(context._replace(element_key="", parent=context.parent._replace(reaches=()))
                        for context in found.anchor_contexts if context.element_key == element.key
                        and any(reach.locus == locus for reach in context.parent.reaches))
        context = contexts.get((element.key, locus))
        return element.key, passage_keys[element.key, locus], claims, comparisons, anchors, context.evidence() if context else None

    # Equal answers separated by another answer must not jump over it. Walk
    # each component's appointed loci in order, retaining deliberate gaps in
    # its citation but opening a new group whenever its complete answer changes.
    partitions = {}
    if shared:
        for element in found.elements:
            previous = None
            run = 0
            for locus in sorted(element.loci, key=_locus_order):
                signature = passage_signature(element, locus)
                if signature != previous:
                    run += 1
                partitions[element.key, locus] = (signature, run)
                previous = signature

    if selected == ORIENTATION_V4:
        # Only a strictly nested reading can share its parent's answers.
        # Reuse a long-form partition at the same locus when the complete
        # evidence (including comparisons and episode) agrees. Its run
        # number still separates equal answers on opposite sides of a
        # different one. Both appointment keys retain their exact reaches.
        for long_key, short_key in GOSPEL_FORM_PAIRS:
            longer, shorter = found.element(long_key), found.element(short_key)
            if not longer or not shorter or not set(shorter.loci) < set(longer.loci):
                continue
            if (shorter.status, shorter.reason) != (longer.status, longer.reason):
                continue
            for locus in shorter.loci:
                parent = partitions[long_key, locus]
                child = partitions[short_key, locus]
                if parent[0][1:] == child[0][1:]:
                    partitions[short_key, locus] = parent

    def add(element: Element, loci: tuple[str, ...], group: AnnotationGroup) -> None:
        if shared:
            group = group._replace(claims=tuple(claim._replace(
                display_label=re.sub(r"(?<=\d)-(?=\d)", "\N{EN DASH}", claim.display_label))
                for claim in group.claims))
        semantic = (group.relation, group.status, group.requested_profile,
                    tuple(claim._replace(reaches=()) for claim in group.claims),
                    group.anchor_context._replace(element_key="")
                    if group.anchor_context else None)
        if shared:
            semantic += (partitions[element.key, loci[0]],)
        if shared and group.relation == "narrated-event" and not group.claims:
            context = contexts.get((element.key, loci[0]))
            # Different known episodes must never consolidate merely because
            # neither has a date. Distinct appointed forms retain their owner.
            semantic += (context.evidence() if context else None,)
        key = "row-" + hashlib.sha256(json.dumps(semantic).encode()).hexdigest()[:16]
        if key not in held:
            held[key] = (group, {})
        previous, passages = held[key]
        # Merge the audit reaches too: consolidation does not discard warrants.
        claims = tuple(a._replace(reaches=tuple(sorted(set(a.reaches + b.reaches))))
                       for a, b in zip(previous.claims, group.claims))
        held[key] = (previous._replace(claims=claims), passages)
        passages.setdefault(element.key, set()).update(loci)

    for element in found.elements:
        for locus in element.loci:
            groups: dict[tuple[str, str], list[Claim]] = {}
            for claim in element.claims:
                if any(reach.locus == locus for reach in claim.reaches):
                    groups.setdefault((claim.relation, claim.subject), []).append(claim)
            for (relation, _subject), candidates in groups.items():
                if any(claim.reporting_exception and not claim.orientation_qualification
                       for claim in candidates):
                    # A date admitted only by a reporting exception may not be
                    # printed without its source-owned qualification. Until
                    # the corpus records one, the row says the date is pending
                    # rather than printing the subject's other alternatives
                    # alone or refusing the whole table.
                    add(element, (locus,), _gap_group(relation, QUALIFICATION_PENDING, ""))
                    continue
                claims = tuple(_orientation_claim(claim)._replace(
                    reaches=tuple(reach for reach in claim.reaches if reach.locus == locus))
                    for claim in sorted(candidates, key=lambda claim: (
                        _chronology.DISPOSITIONS.index(claim.disposition), claim.date, claim.label)))
                add(element, (locus,), AnnotationGroup(
                    relation, _group_status(claims), "", claims))
            relations = {relation for relation, _subject in groups}
            if locus.startswith("Ps.") and not relations & PSALM_OCCASION_RELATIONS:
                add(element, (locus,), _gap_group("historical-setting", "research-pending", ""))
            if _gospel_pericope(element.key, selected) and "narrated-event" not in relations:
                add(element, (locus,), _gap_group("narrated-event", "research-pending", ""))
            if not groups:
                add(element, (locus,), _gap_group("composition", element.status, element.reason))
        for comparison in found.profile_comparisons:
            if comparison.element_key != element.key:
                continue
            for locus in element.loci:
                claims = tuple(_orientation_claim(claim)._replace(
                    reaches=tuple(reach for reach in claim.reaches if reach.locus == locus))
                    for claim in comparison.claims
                    if any(reach.locus == locus for reach in claim.reaches))
                if claims:
                    add(element, (locus,), AnnotationGroup(
                        comparison.relation, _group_status(claims), comparison.reason, claims,
                        comparison.requested_profile, comparison.requested_profile_name))
        for context in found.anchor_contexts:
            if context.element_key != element.key:
                continue
            claims = tuple(_orientation_claim(candidate.claim)._replace(
                display_label=_orientation_anchor_value(candidate))
                for candidate in context.candidates)
            loci = tuple(locus for locus in element.loci
                         if any(reach.locus == locus for reach in context.parent.reaches))
            if not loci:
                continue
            group = AnnotationGroup("anchor-context", "context", "", claims, anchor_context=context)
            if shared:
                for locus in loci:
                    add(element, (locus,), group)
            else:
                add(element, loci, group)

    rows = []
    for key, (group, by_element) in held.items():
        passages = []
        displays = []
        for element in found.elements:
            if element.key not in by_element:
                continue
            loci = tuple(sorted(by_element[element.key], key=_locus_order))
            whole = set(loci) == set(element.loci)
            refs = element.refs if whole else _passage_refs(loci)
            if selected != ORIENTATION_V1:
                citations = _element_citations(element) if whole else _envelope_citations(loci)
                if not whole and (element.key in book_scoped or
                                  any(c.different_division for c in element.citations)):
                    printed = _printed_partial_verses(element, loci)
                    if printed:
                        citations = printed
                        refs = tuple(citation.ref for citation in printed)
                if selected == ORIENTATION_V4:
                    displays.append(_passage_display_v4(element.name, citations, found.calendar))
                else:
                    display = _passage_display_v3 if shared else _passage_display_v2
                    displays.append(display(element.name, citations))
            passages.append(OrientationPassage(element.key, element.name, refs, loci))
        coverage = tuple((p.element_key, p.refs, p.loci) for p in passages)
        row_key = "row-" + hashlib.sha256(json.dumps((key, coverage)).encode()).hexdigest()[:16]
        setting = (found.orientation_settings.get(group.claims[0].subject)
                   if shared and group.claims else None)
        if setting and setting.relation != group.relation:
            setting = None
        estimate = (found.orientation_calendar_estimates.get((
            group.claims[0].subject, group.relation, group.claims[0].profile))
            if shared and group.claims and not group.anchor_context else None)
        if (selected == ORIENTATION_V4 and len(passages) == 2
                and passages[0].loci == passages[1].loci):
            # Avoid repeating a shared reference while keeping both labels.
            first, second = (text.removeprefix(p.name + ": ") for text, p in zip(displays, passages))
            if first == second:
                displays = [f"{passages[0].name} and {passages[1].name}: {first}"]
        rows.append(OrientationRow(row_key, tuple(passages), group,
                                   "; ".join(dict.fromkeys(displays)),
                                   "", setting.sources if setting else (),
                                   found.orientation_subject_labels.get(group.claims[0].subject, "")
                                   if shared and group.claims else "",
                                   setting_label=setting.label if setting else "",
                                   calendar_estimate=estimate))
    ordered = sorted(rows, key=lambda row: (
        min(_locus_order(locus) for passage in row.passages for locus in passage.loci),
        tuple(p.element_key for p in row.passages) if shared else (),
        ANNOTATION_RELATION_ORDER.get(row.group.relation, 999),
        row.group.requested_profile,
        row.group.claims[0].subject if row.group.claims else "", row.key))
    if shared:
        undated_occasions = {row.passages for row in ordered if not row.group.claims
                             and row.group.relation in {"historical-setting", "narrated-event"}}
        for index, row in enumerate(ordered):
            start = index == 0 or row.passages != ordered[index - 1].passages
            end = index == len(ordered) - 1 or row.passages != ordered[index + 1].passages
            row = row._replace(passage_start=start, passage_end=end)
            # A shared passage has the same context in each appointed form.
            occasion = row.group.relation in {"historical-setting", "narrated-event", "superscription-setting"}
            textual = row.group.relation in {
                "composition", "final-formation", "traditional-attribution", "textual-attestation"
            }
            # An event can span several episodes, each with its own caption.
            # Keep its claims, setting and date when adding the description.
            passage = row.passages[0]
            context = contexts.get((passage.element_key, passage.loci[0]))
            if context and (
                (occasion and (not row.group.claims or (start and context.dated_occasion)))
                or (start and row.group.relation == "utterance" and context.dated_occasion)
                or (start and textual and row.passages not in undated_occasions)
            ):
                row = row._replace(context_label=context.label, context_sources=tuple(
                    dict.fromkeys(context.sources + row.context_sources)))
            ordered[index] = row
    if selected == ORIENTATION_V4:
        ordered = [_reader_row(row) for row in ordered]
    return tuple(ordered)


def _orientation_anchor_value(candidate: AnchorCandidate) -> str:
    """The source owns abbreviation; absent it, preserve the full caveat."""
    qualification = candidate.display_qualification or candidate.qualification
    value = concise_display_label(candidate.claim)
    return f"{value} ({qualification})" if qualification else value


def passage_block_table(found: AnnotationProjection) -> bool:
    """Give long orientation tables a spanning cell for each appointed passage."""
    return shared_table(found.presentation) and len(found.orientation_rows) > 24


def orientation_subject(row: OrientationRow, presentation: str = "", *, brief: bool = False) -> str:
    group = row.group
    if group.anchor_context:
        return (f"Historical background: {group.claims[0].title}; "
                f"setting {group.anchor_context.direction} this event, "
                "possibly in the same year")
    heading = _group_heading(group)
    if shared_table(presentation) and group.relation == "narrated-event":
        heading = "Narrated event"
    if presentation == ORIENTATION_V3 and group.requested_profile == "catholic-critical-v1":
        heading = f"{_relation_label(group.relation)}, Catholic critical comparison"
    if presentation == ORIENTATION_V4 and group.requested_profile:
        heading = (f"{_relation_label(group.relation)} "
                   f"({reader_profile_name(group.requested_profile, group.requested_profile_name)}, for comparison)")
    if brief:
        heading = {"Narrated event": "Event", "Historical setting": "Setting",
                   "Traditional attribution": "Attribution", "Composition": "Writing",
                   "Composition, Catholic critical comparison": "Catholic critical dating",
                   "Composition (modern Catholic scholarship, for comparison)":
                       "Writing (modern scholarship)"}.get(heading, heading)
    if brief and orientation_date(row, compact=True).startswith("Disputed: "):
        heading += " (disputed)"
    if not group.claims:
        return f"{heading}: {row.context_label}" if row.context_label else heading
    subject = f"{heading}: {row.subject_label or group.claims[0].title}"
    if row.setting_label:
        subject += f"; {row.setting_label}"
    return f"{row.context_label}. {subject}" if row.context_label else subject


def compact_orientation_rows(found: AnnotationProjection) -> tuple[OrientationRow, ...]:
    """Compact candidates within each row, never suppress a distinct question."""
    return found.orientation_rows


def orientation_date(row: OrientationRow, *, compact: bool = False, dispute_in_subject: bool = False) -> str:
    group = row.group
    if not group.claims:
        if group.status == QUALIFICATION_PENDING:
            return "Date pending its source qualification"
        return "Occasion date unresolved" if group.relation == "historical-setting" else "Date unresolved"
    if compact and row.calendar_estimate:
        return orientation_calendar_date(row)
    prefix = "Disputed: " if _group_status(group.claims) == "disputed" and not dispute_in_subject else ""
    display = _orientation_candidate_display if compact else _candidate_display
    value = display(group, lambda claim: claim.display_label)
    return ("" if value.startswith(("Proposals span ", "Numerical proposal: ")) else prefix) + value


def orientation_calendar_date(row: OrientationRow) -> str:
    """The corpus's reviewed calendar wording, including its claim-local limit."""
    estimate = row.calendar_estimate
    if estimate is None:
        raise ChronologyWiringError(f"{row.key}: no calendar estimate")
    return estimate.label + (f" ({estimate.qualification})" if estimate.qualification else "")


def orientation_passage(row: OrientationRow) -> str:
    if row.passage_display:
        return row.passage_display
    return "; ".join(dict.fromkeys(
        f"{passage.name}: {', '.join(passage.refs)}" for passage in row.passages))


# --- orientation-v2 Passage display -----------------------------------------
#
# Display only. The refs, loci and row keys above are untouched; these
# functions decide how a reader sees the same citation.

PSALMS_BOOK = "Psalms"
SYSTEM_NAMES = {"vulgate": "Vulgate", "hebrew": "Hebrew"}
VERSE_RANGE_HYPHEN = re.compile(r"(?<=[0-9])([a-z]?)-(?=[0-9])")


def _element_citations(element: Element) -> tuple[Citation, ...]:
    if (tuple(citation.ref for citation in element.citations) != element.refs
            or any(not citation.book or not citation.ranges or citation.system not in SYSTEM_NAMES
                   for citation in element.citations)):
        raise ChronologyWiringError(
            f"{element.key}: orientation-v2 needs each printed ref's structured "
            "citation and declared numbering")
    return element.citations


def _printed_partial_verses(element: Element, loci: tuple[str, ...]) -> tuple[Citation, ...]:
    """Recover printed verse parts when a row covers one book's complete appointment."""
    book = loci[0].partition(".")[0]
    book_loci = {locus for locus in element.loci if locus.partition(".")[0] == book}
    if book_loci != set(loci):
        return ()
    printed = tuple(citation for citation in element.citations if _tokens().get(citation.book) == book)
    has_verse_part = any(edge[2] for citation in printed for span in citation.ranges for edge in span)
    return printed if has_verse_part or any(c.different_division for c in printed) else ()


def _envelope_citations(loci: tuple[str, ...]) -> tuple[Citation, ...]:
    """A split row's canonical whole-verse envelopes, in the corpus numbering."""
    books = {token: book for book, token in _tokens().items()}
    citations = []
    for token, chapter, spans in _passage_spans(loci):
        # Only a split display is rebuilt from Clementine query envelopes.
        # Restore the continuous verse numbers of the printed concordance
        # before asking for their Hebrew equivalents (see the adapter).
        if token == "Ps" and chapter in (115, 147):
            import _psalms
            start, _ = _psalms.psalm_extent(chapter, REQUIRED_NUMBERING)
            spans = [(a + start - 1, b + start - 1) for a, b in spans]
        ranges = tuple(((chapter, first, ""), (chapter, last, "")) for first, last in spans)
        citations.append(Citation(_spell_spans(token, chapter, spans), books.get(token, token),
                                  REQUIRED_NUMBERING, ranges))
    return tuple(citations)


def _dash_ranges(ref: str) -> str:
    """A printed verse range with the en dash the rest of the page uses."""
    return VERSE_RANGE_HYPHEN.sub("\\1\N{EN DASH}", ref)


def _psalm_chapter_spans(begin: tuple, end: tuple, system: str):
    """Close whole-psalm edges and divide a range at each psalm boundary."""
    import _psalms

    spans = []
    for chapter in range(begin[0], end[0] + 1):
        extent = _psalms.psalm_extent(chapter, system)
        if extent is None:
            raise ChronologyWiringError(f"{SYSTEM_NAMES[system]} Psalm {chapter} does not exist")
        first = begin if chapter == begin[0] and begin[1] is not None else (chapter, extent[0], "")
        last = end if chapter == end[0] and end[1] is not None else (chapter, extent[1], "")
        spans.append((first, last))
    return spans


def _marker(edge: tuple) -> dict[str, object]:
    chapter, verse, part = edge
    return {"chapter": chapter, "verse": verse, **({"part": part} if part else {})}


def _edge(marker: dict) -> tuple[int, int, str]:
    return (int(marker["chapter"]), int(marker["verse"]), str(marker.get("part") or ""))


def _spell_psalm_pieces(pieces: list[tuple[tuple, tuple]]) -> str:
    """`10:1–4; 11:2, 5`: verse letters kept, chapters stated once each."""
    blocks: list[str] = []
    chapter = None
    for begin, end in pieces:
        first = f"{begin[1]}{begin[2]}"
        span = first if begin[1:] == end[1:] else f"{first}\N{EN DASH}{end[1]}{end[2]}"
        if begin[0] != chapter:
            blocks.append(f"{begin[0]}:{span}")
            chapter = begin[0]
        else:
            blocks[-1] += f", {span}"
    return "; ".join(blocks)


def psalm_numbering_note(citation: Citation, *, explicit_chapters: bool = False) -> str:
    """Name a psalm citation's numbering and the other system's psalm.

    Vulgate and Hebrew psalm numbers differ across most of the psalter, and a
    reader cannot see which one a bare `Psalm 32` uses. The conversion is
    `_psalms`', the one concordance this repository keeps. When the verses keep
    their numbers only the other psalm number is given, as the Nova Vulgata
    prints `PSALMUS 11 (10)`; when they do not, the whole converted address is
    given, part letters included, as the Ordo prints `(gr. 15-20)`.
    """
    if citation.book != PSALMS_BOOK:
        return ""
    import _psalms

    source = citation.system
    if source not in SYSTEM_NAMES:
        raise ChronologyWiringError(f"{citation.ref}: unknown psalm numbering {source!r}")
    other = "hebrew" if source == "vulgate" else "vulgate"
    pairs = []
    for begin, end in citation.ranges:
        for first, last in _psalm_chapter_spans(begin, end, source):
            try:
                converted, _caveats = _psalms.convert_range(
                    PSALMS_BOOK, _marker(first), _marker(last), source, other)
            except _psalms.NumberingError as exc:
                raise ChronologyWiringError(f"{citation.ref}: {exc}") from exc
            pairs.append(((first, last), [(_edge(p["begin"]), _edge(p["end"])) for p in converted]))
    mapping: dict[int, set[int]] = {}
    for (first, _last), pieces in pairs:
        mapping.setdefault(first[0], set()).update(piece[0][0] for piece in pieces)
    same_verses = all(len(pieces) == 1 and pieces[0][0][1:] == first[1:] and pieces[0][1][1:] == last[1:]
                      for (first, last), pieces in pairs)
    named, named_other = SYSTEM_NAMES[source], SYSTEM_NAMES[other]
    if same_verses and all(len(targets) == 1 for targets in mapping.values()):
        # The concordance can agree on the psalm number while a printed
        # witness divides its verses differently (notably the end of Ps 2).
        # The current reader names the counterpart chapter even in this case.
        if not explicit_chapters and all(targets == {chapter} for chapter, targets in mapping.items()):
            return f"({named} and {named_other} numbering agree)"
        chapters = ", ".join(str(next(iter(mapping[chapter]))) for chapter in mapping)
        return f"({named} numbering; {named_other} {chapters})"
    address = _spell_psalm_pieces([piece for _pair, pieces in pairs for piece in pieces])
    return f"({named} numbering; {named_other} {address})"


def _passage_display_v2(name: str, citations: tuple[Citation, ...]) -> str:
    """One passage: en-dash ranges, and each psalm citation's numbering named.

    A run of citations that share one note carries it once, after the last.
    """
    notes = [psalm_numbering_note(citation) for citation in citations]
    items = []
    for index, citation in enumerate(citations):
        text = _dash_ranges(citation.ref)
        following = notes[index + 1] if index + 1 < len(notes) else None
        if notes[index] and notes[index] != following:
            text += " " + notes[index]
        items.append(text)
    return f"{name}: {', '.join(items)}"


@lru_cache(maxsize=1)
def _short_book_names() -> dict[str, str]:
    """Conventional short forms from the canon's existing book tokens."""
    return {book["name"]: re.sub(r"^(\d)(?=[A-Za-z])", r"\1 ", book["token"])
            + ("" if book["token"] == book["name"] else ".") for book in _canon.books()}


def _citation_display_v3(citation: Citation) -> str:
    """One citation as the v3 Passage cell spells it, before its numbering note."""
    text = citation.ref
    book = citation.book
    short = _short_book_names().get(book, book)
    # A split row's envelope is spelled with the corpus token ("Ps 8:2",
    # "Tob 12:6"); it takes the same short name as an appointed citation,
    # so one book is never printed two ways in one table.
    token = _tokens().get(book, "")
    # "Cf. " belongs to the citation; the book name after it is spelled
    # as any other in the table.
    cf, text = ("Cf. ", text[4:]) if text.startswith("Cf. ") else ("", text)
    if book == "Psalms":
        text = re.sub(r"^Psalms?\b", "Ps.", text)
        text = re.sub(r"^Ps(?= )", "Ps.", text)
    elif text.startswith(book + " "):
        text = short + text[len(book):]
    elif token and token != book and text.startswith(token + " "):
        text = short + text[len(token):]
    text = cf + text
    # Parsed appointment parts include suffixes such as 1bc, not just 1b.
    return re.sub(r"(?<=[0-9])([a-z]*)-(?=[0-9])", lambda match: match[1] + "\N{EN DASH}", text)


def _short_numbering_note(citation: Citation, *, explicit_chapters: bool = False) -> str:
    """A psalm citation's numbering note in the table's short form: "(Heb.; Vg. 97)"."""
    note = psalm_numbering_note(citation, explicit_chapters=explicit_chapters)
    if note:
        note = note.replace("Vulgate", "Vg.").replace("Hebrew", "Heb.")
        note = note.replace(" numbering", "").replace(" and ", "/").replace(" agree", "")
    return note


def _passage_display_v3(name: str, citations: tuple[Citation, ...]) -> str:
    items = []
    for citation in citations:
        text = _citation_display_v3(citation)
        note = _short_numbering_note(citation)
        if note:
            text += " " + note
        items.append(text)
    return f"{name}: {', '.join(items)}"


# The book as a citation spells it before its first chapter: "Isa", "Lk.",
# "1 Cor", "Song of Songs".
CITED_BOOK = re.compile(r"(?:[1-4] ?)?[A-Za-z][A-Za-z.']*(?: [A-Za-z][A-Za-z.']*)*(?= [0-9])")


def _book_by_name(citation: Citation) -> Citation:
    """The citation with an alias of its book respelled as the book's name.

    v3 abbreviates a book only where the ref spells its name or corpus token,
    so an alias the canonical citation parser accepts ("Isa", "Lk") printed as
    written beside "Gen." and "Eph.". Spelled by name it takes the table's one
    abbreviation. Only a spelling the parser itself resolves to the citation's
    book is replaced; anything else is left as printed. A psalm keeps v3's own
    rule ("Psalm", "Psalms" and "Ps" all print "Ps."), so a leaf that cites no
    other alias never loads the parser. Display only: the ref held by the row
    key, the record and the queries is unchanged.
    """
    cf, text = ("Cf. ", citation.ref[4:]) if citation.ref.startswith("Cf. ") else ("", citation.ref)
    spelled = CITED_BOOK.match(text)
    if (spelled is None or citation.book == PSALMS_BOOK or citation.book not in _tokens()
            or spelled[0] in (citation.book, _tokens()[citation.book])):
        return citation
    import _proper_chronology_inputs

    try:
        named = _proper_chronology_inputs._citations().canonical_book(spelled[0])
    except ValueError:
        return citation
    if named != citation.book:
        return citation
    return citation._replace(ref=cf + named + text[spelled.end():])


@lru_cache(maxsize=1)
def reader_book_names() -> dict[str, str]:
    """Canonical book name -> the short name `orientation-v4` prints.

    v3's short names add an abbreviation period to every token that differs
    from the book's name. "Kings" in "2 Kings" (the Douay name of 2 Samuel)
    is a whole word of the book's own title, not an abbreviation, so it takes
    none: "2 Kings 7:1", never "2 Kings. 7:1".
    """
    names = {}
    for book in _canon.books():
        short = _short_book_names()[book["name"]]
        word = re.sub(r"^[0-9]", "", book["token"])
        if short.endswith(".") and re.search(rf"\b{re.escape(word)}\b", book.get("title", "")):
            short = short[:-1]
        names[book["name"]] = short
    return names


def _passage_display_v4(name: str, citations: tuple[Citation, ...], calendar: str = CALENDAR) -> str:
    """v3's Passage cell in reader form.

    A book the citation spells by an alias takes the table's abbreviation
    ("Isa 61:10" prints "Is. 61:10"); a whole-word book name is left
    unpunctuated ("2 Kings 7:1"); and consecutive citations that share one
    numbering note carry it once, after the last, as v2 did
    ("Ps. 98:1, 2–3ab, 3cd–4, Ps. 98:1 (Heb.; Vg. 97)").

    A postconciliar appointment is cited from the Lectionary, whose reader
    knows 2 Samuel as 2 Samuel and "2 Kings" as another book. Where the Douay
    name would be the canonical name of a different book, its Passage cell
    keeps the book name the appointment itself uses: "2 Samuel 7:1–5", never
    "2 Kings 7:1–5". A 1962 table keeps the Douay names throughout.
    """
    citations = tuple(_book_by_name(citation) for citation in citations)
    notes = [_short_numbering_note(citation, explicit_chapters=True) for citation in citations]
    items = []
    for index, citation in enumerate(citations):
        text = _citation_display_v3(citation)
        following = notes[index + 1] if index + 1 < len(notes) else None
        if notes[index] and notes[index] != following:
            text += " " + notes[index]
        items.append(text)
    display = f"{name}: {', '.join(items)}"
    canonical = set(_tokens())
    for citation in citations:
        short = _short_book_names().get(citation.book, citation.book)
        reader = reader_book_names().get(citation.book, short)
        if calendar == "postconciliar" and reader in canonical and reader != citation.book:
            reader = citation.book
        if reader != short:
            display = re.sub(rf"(?<![\w.]){re.escape(short)}(?= [0-9])", reader, display)
    return display


def _reader_row(row: OrientationRow) -> OrientationRow:
    """An `orientation-v4` row: v3's row with its corpus wording in reader form.

    Only visible wording changes. Raw source labels, sources, reaches, row keys
    and order are v3's, so the sealed audit arguments are unchanged.
    """
    group = row.group
    claims = tuple(claim._replace(title=reader_text(claim.title),
                                  display_label=reader_text(claim.display_label))
                   for claim in group.claims)
    estimate = row.calendar_estimate
    if estimate is not None:
        estimate = estimate._replace(date=estimate.date._replace(label=reader_text(estimate.date.label)),
                                     qualification=reader_text(estimate.qualification))
    return row._replace(
        group=group._replace(claims=claims),
        # A liturgical label may itself cite verses, even in a shared cell.
        passage_display=_dash_ranges(row.passage_display),
        context_label=reader_text(row.context_label),
        subject_label=reader_text(row.subject_label),
        setting_label=reader_text(row.setting_label),
        calendar_estimate=estimate)


def annotation_payload(found: AnnotationProjection) -> dict[str, object]:
    """The JSON-ready annotation contract, with source and display labels."""
    visible = {row.key for row in compact_orientation_rows(found)}
    return {
        "status": "ok",
        "schema": _annotation_schema(found),
        "projection_type": ANNOTATIONS_TYPE,
        "document": found.document,
        "calendar": found.calendar,
        "mass": found.mass,
        "system": found.system,
        "profile": found.profile,
        "formulary": found.state,
        "formulary_reason": found.reason,
        "generated_by": ANNOTATIONS_GENERATOR,
        **({"appointment_dependencies": dict(found.appointment_dependencies),
            "appointment_notes": list(found.appointment_notes)}
           if found.appointment_dependencies else {}),
        **({"comparison_dependencies": dict(found.comparison_dependencies)}
           if found.comparison_dependencies else {}),
        **({"presentation": found.presentation,
            "orientation_rows": [
                {"key": row.key, "passages": [passage._asdict() for passage in row.passages],
                 "relation": row.group.relation,
                 "subject": row.group.claims[0].subject if row.group.claims else "",
                 "requested_profile": row.group.requested_profile,
                 "passage_display": orientation_passage(row),
                 "subject_display": orientation_subject(row, found.presentation, brief=passage_block_table(found)),
                 **({"context_sources": list(row.context_sources)} if row.context_sources else {}),
                 **({"calendar_estimate": {
                     "subject": row.calendar_estimate.subject,
                     "relation": row.calendar_estimate.relation,
                     "profile": row.calendar_estimate.profile,
                     "kind": row.calendar_estimate.kind,
                     "anchor": row.calendar_estimate.anchor,
                     "date": str(row.calendar_estimate.date),
                     "label": row.calendar_estimate.label,
                     "qualification": row.calendar_estimate.qualification,
                     "sources": list(row.calendar_estimate.sources),
                     "inputs": list(row.calendar_estimate.inputs),
                 }} if row.calendar_estimate else {}),
                 **({"displayed": row.key in visible} if shared_table(found.presentation) else {}),
                 "date_display": orientation_date(row, compact=shared_table(found.presentation), dispute_in_subject=passage_block_table(found))}
                for row in found.orientation_rows]}
           if found.presentation else {}),
        "elements": [
            {
                "key": element.key,
                "name": element.name,
                "refs": list(element.refs),
                "status": element.status,
                "groups": [
                    {
                        "relation": group.relation,
                        "status": group.status,
                        "reason": group.reason,
                        "requested_profile": group.requested_profile,
                        **({"anchor_context": _anchor_payload(group.anchor_context)}
                           if group.anchor_context else {}),
                        "claims": [
                            {
                                "subject": claim.subject,
                                "title": claim.title,
                                "relation": claim.relation,
                                # The corpus/source's exact words.  The
                                # display label below is only a projection.
                                "label": claim.label,
                                "display_label": claim.display_label,
                                "date": claim.date,
                                "precision": claim.precision,
                                "disposition": claim.disposition,
                                "profile": claim.profile,
                                "sources": list(claim.sources),
                                "reaches": [
                                    {
                                        "locus": reach.locus,
                                        "inherited": reach.inherited,
                                        "scope": reach.scope,
                                    }
                                    for reach in claim.reaches
                                ],
                            }
                            for claim in group.claims
                        ],
                    }
                    for group in element.groups
                ],
            }
            for element in found.elements
        ],
    }


def _relation_label(relation: str) -> str:
    return RELATION_LABELS.get(relation, relation.replace("-", " ").title())


def _gap_display(group: AnnotationGroup, *, comparison_enabled: bool = False) -> str:
    if group.relation == "historical-setting" and group.status == "research-pending":
        return "Occasion date unresolved"
    if group.relation == "historical-setting" and group.status == NONUNIFORM:
        return "No single occasion date applies across every cited locus"
    if group.relation == "narrated-event" and group.status == "research-pending":
        return ("Narrated event date unresolved" if comparison_enabled else
                "No narrated-event date in the chronology corpus")
    if group.relation == "narrated-event" and group.status == NONUNIFORM:
        return "No single narrated-event assertion applies across every cited locus"
    return GAP_DISPLAY.get(group.status, group.status.replace("-", " ").capitalize())


def _group_heading(group: AnnotationGroup) -> str:
    """The visible relation label, naming a comparison's profile for a reader.

    A comparison is headed by its relation and then, in parentheses, the
    requested evidence profile's `display.reader_name` and the words "for
    comparison", so it can neither be mistaken for the default answer nor
    print an internal id: "Composition (Catholic critical chronology, for
    comparison)". The profile id, the chronology status and the source ids
    remain in the group's and claim's sealed macro arguments for audit.
    """
    if group.anchor_context:
        return f"Historical background: {group.anchor_context.title}"
    relation = _relation_label(group.relation)
    if group.requested_profile:
        name = group.requested_profile_name or group.requested_profile
        relation = f"{relation} ({name}, for comparison)"
    return relation


def _group_qualifier(group: AnnotationGroup) -> str:
    """The disposition word after the heading; nothing when preferred.

    A default group's status is already the most cautious disposition among
    its claims. A comparison's status is the chronology status its query
    returned ("composition-only"), which is audit vocabulary and not a
    disposition, so its visible word is computed from its claims instead.
    """
    status = (_group_status(group.claims) if group.requested_profile
              else group.status)
    return f" -- {status}" if status != "preferred" else ""


def _group_display(group: AnnotationGroup, *, comparison_enabled: bool = False) -> str:
    relation = _group_heading(group)
    if group.anchor_context:
        return f"{relation}: {_candidate_display(group, lambda claim: claim.display_label)}. {_anchor_caution(group.anchor_context)}"
    if not group.claims:
        return f"{relation} -- {_gap_display(group, comparison_enabled=comparison_enabled)}."
    values = _candidate_display(group, lambda claim: claim.display_label)
    sentence = f"{relation}{_group_qualifier(group)}: {values}"
    return sentence if sentence.endswith((".", "?", "!", "\N{HORIZONTAL ELLIPSIS}")) else sentence + "."


def _annotation_schema(found: AnnotationProjection) -> int:
    if found.presentation:
        return ORIENTATION_SCHEMA
    if any(group.anchor_context for element in found.elements for group in element.groups):
        return ANCHOR_CONTEXT_SCHEMA
    return ANNOTATIONS_SCHEMA if found.comparison_dependencies else LEGACY_ANNOTATIONS_SCHEMA


def _anchor_candidate_display(candidate: AnchorCandidate) -> str:
    value = concise_display_label(candidate.claim)
    return f"{value} ({candidate.qualification})" if candidate.qualification else value


def _anchor_caution(context: AnchorContext) -> str:
    return (f"The represented event is {context.direction} this historical event. "
            "These dates belong to that historical event, not to the passage or its "
            "composition. Both events could occur in the same year.")


def _anchor_payload(context: AnchorContext) -> dict[str, object]:
    return {
        "element_key": context.element_key,
        "parent": {key: getattr(context.parent, key) for key in Claim._fields
                   if key not in UNRECORDED_CLAIM_FIELDS},
        "parent_reaches": [reach._asdict() for reach in context.parent.reaches],
        "subject": context.subject, "title": context.title,
        "direction": context.direction,
        "candidates": [
            {**{key: getattr(candidate.claim, key) for key in Claim._fields
                if key not in UNRECORDED_CLAIM_FIELDS},
             "index": candidate.index, "qualification": candidate.qualification,
             "basis": candidate.basis, "note": candidate.note,
             "reporting_exception": candidate.reporting_exception}
            for candidate in context.candidates
        ],
    }


def render_annotations_text(found: AnnotationProjection) -> str:
    """A compact human-readable view of the annotation projection."""
    if found.presentation:
        return "\n".join(
            f"{row.key}\n  {orientation_passage(row)}\n  {orientation_subject(row, found.presentation, brief=passage_block_table(found))}\n  {orientation_date(row, compact=shared_table(found.presentation), dispute_in_subject=passage_block_table(found))}"
            for row in compact_orientation_rows(found)) + "\n"
    if not found.elements:
        return (found.reason or "No scriptural element resolved for this formulary") + "\n"
    lines: list[str] = []
    for element in found.elements:
        lines.append(element.key)
        lines.extend(
            f"  {_group_display(group, comparison_enabled=bool(found.comparison_dependencies))}"
            for group in element.groups
        )
    return "\n".join(lines) + "\n"


TEX_ESCAPE = {
    "\\": r"\textbackslash{}",
    "{": r"\{",
    "}": r"\}",
    "#": r"\#",
    "$": r"\$",
    "%": r"\%",
    "&": r"\&",
    "_": r"\_",
    "^": r"\textasciicircum{}",
    "~": r"\textasciitilde{}",
    "\N{EN DASH}": "--",
    "\N{EM DASH}": "---",
    "\N{HORIZONTAL ELLIPSIS}": "...",
    # A duration's display quotes the source; TeX's own quotation ligatures,
    # as the leaves' prose writes them.
    "\N{LEFT DOUBLE QUOTATION MARK}": "``",
    "\N{RIGHT DOUBLE QUOTATION MARK}": "''",
}


def tex_escape(value: str) -> str:
    """Plain corpus text made safe inside one generated TeX argument."""
    return "".join(TEX_ESCAPE.get(char, char) for char in value)


def _date_tex(value: str) -> str:
    text = tex_escape(value)
    text = re.sub(r"(A\.[DM]\.|B\.C\.) (?=[0-9])", r"\1~", text)
    return re.sub(r"\bc\. (?=(?:A\.[DM]\.|B\.C\.|[0-9]))", "c.~", text)


def _tex_claim(claim: AnnotationClaim, *, date_typography: bool = False) -> str:
    arguments = (
        claim.subject,
        claim.relation,
        claim.profile,
        claim.disposition,
        claim.label,
        claim.display_label,
    )
    reach_provenance = "".join(
        "\\chronologyannotationreach"
        f"{{{tex_escape(reach.locus)}}}"
        f"{{{tex_escape(reach.scope)}}}"
        f"{{{'true' if reach.inherited else 'false'}}}"
        for reach in claim.reaches
    )
    return reach_provenance + "\\chronologyannotationclaim" + "".join(
        "{" + (_date_tex(value) if date_typography and index == 5 else tex_escape(value)) + "}"
        for index, value in enumerate(arguments)
    )


def _tex_comparison_claim(
    claim: AnnotationClaim, requested_profile: str, *, date_typography: bool = False
) -> str:
    """A comparison claim with its requested profile and sources sealed in."""
    arguments = (
        claim.subject,
        claim.relation,
        requested_profile,
        claim.profile,
        claim.disposition,
        ";".join(claim.sources),
        claim.label,
        claim.display_label,
    )
    reach_provenance = "".join(
        "\\chronologyannotationreach"
        f"{{{tex_escape(reach.locus)}}}"
        f"{{{tex_escape(reach.scope)}}}"
        f"{{{'true' if reach.inherited else 'false'}}}"
        for reach in claim.reaches
    )
    return reach_provenance + "\\chronologyannotationcomparisonclaim" + "".join(
        "{" + (_date_tex(value) if date_typography and index == 7 else tex_escape(value)) + "}"
        for index, value in enumerate(arguments)
    )


def _candidate_display(group: AnnotationGroup, render_claim,
                       render_repeat=lambda claim: "") -> str:
    """All candidates, compactly labelled when dispositions differ.

    Each disposition word ends in a colon, so a source label that opens with a
    capital or a clause of its own is never run into it ("Preferred: In the
    eighth year of his reign; alternatives: A.M. 3405, B.C. 597"). The word
    agrees in number with what follows it; the source labels are untouched.

    A candidate whose display repeats, ignoring case, one already shown is not
    shown again: two sources stating one thing are one value to a reader, not
    a disagreement. Until 2026-10-01 the Holy Family's Communion printed
    "Preferred: When he was twelve years old; alternative: When he was twelve
    years old" -- Luke 2:42 and the Catholic Encyclopedia repeating it. Claims
    are ordered strongest disposition first, so the value stays under the
    strongest disposition stating it, and `render_repeat` appends the
    repeating claim straight after it: nothing for a reader, and in TeX its
    sealed macro with an empty display, so no assertion leaves the artifact.
    """
    shown: dict[str, int] = {}
    rendered: list[list[str]] = []
    dispositions: list[str] = []
    for claim in group.claims:
        key = claim.display_label.casefold()
        if key in shown:
            rendered[shown[key]].append(render_repeat(claim))
            continue
        shown[key] = len(rendered)
        rendered.append([render_claim(claim)])
        dispositions.append(claim.disposition)
    buckets = {
        disposition: [
            "".join(parts)
            for parts, held in zip(rendered, dispositions)
            if held == disposition
        ]
        for disposition in _chronology.DISPOSITIONS
    }
    nonempty = [name for name, values in buckets.items() if values]
    if len(nonempty) == 1:
        return "; ".join(buckets[nonempty[0]])

    labels = {  # (one value, several values)
        "preferred": ("preferred", "preferred"),
        "alternate": ("alternative", "alternatives"),
        "disputed": ("disputed", "disputed"),
    }
    segments = [
        f"{labels[name][len(buckets[name]) > 1]}: {', '.join(buckets[name])}"
        for name in nonempty
    ]
    segments[0] = segments[0][:1].upper() + segments[0][1:]
    return "; ".join(segments)


def _orientation_estimates(group: AnnotationGroup) -> tuple[tuple[str, tuple[AnnotationClaim, ...]], ...]:
    """The labelled extent of calendar proposals, never a replacement claim.

    An envelope can include gaps between proposals: its label says what it
    bounds, rather than asserting a continuous candidate interval. Relative
    alternatives remain in the evidence when a numerical overview exists.
    Spanning events and century notation keep their own semantics. Profiles,
    dispositions, eras and source qualifications are never combined.
    """
    if group.anchor_context:
        return tuple((claim.display_label, (claim,)) for claim in group.claims)
    buckets: dict[tuple, list[tuple[int, int, int, AnnotationClaim]]] = {}
    values: list[tuple[int, str, tuple[AnnotationClaim, ...]]] = []
    for index, claim in enumerate(group.claims):
        point = ABSOLUTE_POINT.fullmatch(claim.date)
        span = ABSOLUTE_SPAN.fullmatch(claim.date)
        if (claim.precision not in {"year", "approximate-year", "interval"}
                or not (point or span) or (span and _is_century_notation(span))):
            values.append((index, claim.display_label, (claim,)))
            continue
        plain = _concise_value(claim)
        if not claim.display_label.startswith(plain):
            values.append((index, claim.display_label, (claim,)))
            continue
        suffix = claim.display_label[len(plain):]
        matched = point or span
        era = matched.group("era")
        first = int(point.group("year") if point else span.group("first"))
        last = int(point.group("year") if point else span.group("last"))
        low, high = sorted((-first, -last) if era == "B.C." else (first, last))
        key = claim.subject, claim.relation, claim.profile, claim.disposition, era, suffix
        buckets.setdefault(key, []).append((low, high, index, claim))

    grouped: list[tuple[int, str, tuple[AnnotationClaim, ...]]] = []
    for key, candidates in buckets.items():
        members = tuple(item[3] for item in sorted(candidates, key=lambda item: item[2]))
        first_index = min(item[2] for item in candidates)
        # A relative alternative is not an extra calendar proposal. It remains
        # a sealed assertion and a full evidence note; no arithmetic converts
        # its anchor into a numerical endpoint here.
        relative = [(index, claim) for index, _, held in values for claim in held
                    if claim.precision in {"relative", "boundary"}
                    and (claim.subject, claim.relation, claim.profile, claim.disposition) == key[:4]
                    and not key[-1] and claim.display_label == _concise_value(claim)]
        if relative:
            indexes = {index for index, _ in relative}
            values = [item for item in values if item[0] not in indexes]
        if len({claim.display_label.casefold() for claim in members}) == 1 and not relative:
            grouped.append((first_index, members[0].display_label, members))
            continue
        low, high = min(item[0] for item in candidates), max(item[1] for item in candidates)
        era, suffix = key[-2:]
        first, last = (-low, -high) if era == "B.C." else (low, high)
        about = any(hedges_the_year(claim.display_label) for claim in members)
        years = str(first) if first == last else f"{first}\N{EN DASH}{last}"
        heading = "Numerical proposal: " if first == last else "Proposals span "
        label = f"{heading}{'c. ' if about else ''}{era} {years}{suffix}"
        grouped.append((first_index, label, members + tuple(claim for _, claim in relative)))
    return tuple((label, members) for _, label, members in sorted(values + grouped, key=lambda item: item[0]))


def _orientation_candidate_display(group: AnnotationGroup, render_claim,
                                   render_repeat=lambda claim: "") -> str:
    """Render the summary, sealing every contributing claim independently."""
    summaries = []
    evidence = {}
    for label, members in _orientation_estimates(group):
        summary = members[0]._replace(display_label=label)
        summaries.append(summary)
        evidence[id(summary)] = members

    def visible(summary):
        members = evidence[id(summary)]
        return render_claim(summary) + "".join(render_repeat(claim) for claim in members[1:])

    def repeated(summary):
        return "".join(render_repeat(claim) for claim in evidence[id(summary)])

    return _candidate_display(group._replace(claims=tuple(summaries)), visible, repeated)


def _tex_group(group: AnnotationGroup, *, comparison_enabled: bool = False) -> str:
    relation = r"\textbf{" + tex_escape(_group_heading(group)) + "}"
    if group.anchor_context:
        context = group.anchor_context
        candidates = {id(claim): candidate
                      for claim, candidate in zip(group.claims, context.candidates)}
        def render_anchor(claim: AnnotationClaim, *, repeated: bool = False) -> str:
            candidate = candidates[id(claim)]
            return (r"\chronologyannotationanchorclaim" + "".join(
                "{" + tex_escape(str(value)) + "}" for value in (
                    context.subject, candidate.index, claim.profile,
                    claim.disposition, ",".join(claim.sources), candidate.claim.basis_class,
                    claim.label, candidate.qualification,
                    "" if repeated else claim.display_label)))
        values = _candidate_display(group, render_anchor,
                                    lambda claim: render_anchor(claim, repeated=True))
        visible = f"{relation}: {values}. {tex_escape(_anchor_caution(context))}"
        return (r"\chronologyannotationanchorgroup" + "".join(
            "{" + tex_escape(value) + "}" for value in (
                context.parent.subject, context.parent.relation, context.parent.profile,
                context.parent.label, context.subject, context.direction, group.status))
                + "{" + visible + "}")
    if not group.claims:
        visible = (
            f"{relation} -- "
            f"{_gap_display(group, comparison_enabled=comparison_enabled)}."
        )
    else:
        render_claim = (
            (lambda claim: _tex_comparison_claim(
                claim, group.requested_profile
            )) if group.requested_profile else _tex_claim
        )
        values = _candidate_display(
            group, render_claim,
            lambda claim: render_claim(claim._replace(display_label="")))
        plain_values = _candidate_display(group, lambda claim: claim.display_label)
        visible = f"{relation}{_group_qualifier(group)}: {values}"
        if not plain_values.endswith((".", "?", "!", "\N{HORIZONTAL ELLIPSIS}")):
            visible += "."
    macro = ("\\chronologyannotationcomparisongroup"
             if group.requested_profile else "\\chronologyannotationgroup")
    profile = (f"{{{tex_escape(group.requested_profile)}}}"
               if group.requested_profile else "")
    return (macro + profile + f"{{{tex_escape(group.relation)}}}"
            f"{{{tex_escape(group.status)}}}" f"{{{visible}}}")


def render_annotations_tex(found: AnnotationProjection) -> str:
    """Canonical generated TeX definitions for a proper's Date cells."""
    lines = [
        "% Generated. Do not edit.",
        "% Deterministic projection of research/chronology.toml.",
        f"% schema: {_annotation_schema(found)}",
        f"% document: {found.document}",
        f"% generated-by: {ANNOTATIONS_GENERATOR}",
        # These are intentionally `newcommand`, not `providecommand`. This
        # generated artifact owns the public annotation seam and is input once;
        # a prior definition must make TeX fail rather than silently replace
        # the checked display with unchecked content.
        r"\newcommand{\chronologyannotationclaim}[6]{#6}",
        r"\newcommand{\chronologyannotationreach}[3]{}",
        r"\newcommand{\chronologyannotationgroup}[3]{#3}",
        r"\newcommand{\chronologyannotation}[1]{%",
        r"  \ifcsname triptychchronologyannotation@#1\endcsname",
        r"    \csname triptychchronologyannotation@#1\endcsname",
        r"  \else",
        r"    \PackageError{triptych}{No chronology annotation for #1}{}%",
        r"  \fi}",
    ]
    if any(group.anchor_context for element in found.elements for group in element.groups):
        lines[6:6] = [
            r"\newcommand{\chronologyannotationanchorclaim}[9]{#9}",
            r"\newcommand{\chronologyannotationanchorgroup}[8]{#8}",
        ]
    if found.comparison_dependencies:
        lines[6:6] = [
            r"\newcommand{\chronologyannotationcomparisonclaim}[8]{#8}",
        ]
        group_at = lines.index(
            r"\newcommand{\chronologyannotationgroup}[3]{#3}"
        ) + 1
        lines[group_at:group_at] = [
            r"\newcommand{\chronologyannotationcomparisongroup}[4]{#4}",
        ]
    if found.appointment_dependencies:
        lines.extend(f"% appointment-dependency: {path} sha256={digest}"
                     for path, digest in found.appointment_dependencies)
        lines.extend(f"% appointment-note: {tex_escape(note)}"
                     for note in found.appointment_notes)
    if found.comparison_dependencies:
        lines.extend(f"% comparison-dependency: {path} sha256={digest}"
                     for path, digest in found.comparison_dependencies)
    for element in found.elements:
        lines.extend(
            (
                f"% {element.key}: {tex_escape(element.name)}",
                "\\expandafter\\def\\csname "
                f"triptychchronologyannotation@{tex_escape(element.key)}"
                r"\endcsname{%",
            )
        )
        for index, group in enumerate(element.groups):
            spacer = r"\space " if index else ""
            lines.append(
                f"  {spacer}{_tex_group(group, comparison_enabled=bool(found.comparison_dependencies))}%"
            )
        lines.append("}")
    if found.presentation:
        lines.extend([
            f"% presentation: {found.presentation}",
            r"\newcommand{\chronologyorientationrow}[2]{%",
            r"  \ifcsname triptychchronologyorientation@#1\endcsname",
            r"    \csname triptychchronologyorientation@#1\endcsname{#2}%",
            r"  \else",
            r"    \PackageError{triptych}{No chronology orientation row for #1}{}%",
            r"  \fi}",
        ])
        visible_rows = {row.key: row for row in compact_orientation_rows(found)}
        for row in found.orientation_rows:
            row = visible_rows.get(row.key, row)
            group = row.group
            shared = shared_table(found.presentation)
            if group.anchor_context:
                context = group.anchor_context
                def render_claim(claim, *, repeated=False):
                    candidate = context.candidates[group.claims.index(claim)]
                    return r"\chronologyannotationanchorclaim" + "".join(
                        "{" + (_date_tex(str(value)) if shared and index == 8 else tex_escape(str(value))) + "}"
                        for index, value in enumerate((
                            context.subject, candidate.index, claim.profile,
                            claim.disposition, ",".join(claim.sources), candidate.claim.basis_class,
                            claim.label, candidate.qualification,
                            "" if repeated else claim.display_label)))
                values = _candidate_display(group, render_claim,
                    lambda claim: render_claim(claim, repeated=True))
            else:
                render_claim = (lambda claim: _tex_comparison_claim(claim, group.requested_profile, date_typography=shared)
                                if group.requested_profile else _tex_claim(claim, date_typography=shared))
                display = _orientation_candidate_display if shared else _candidate_display
                values = (display(group, render_claim,
                    lambda claim: render_claim(claim._replace(display_label="")))
                    if group.claims else tex_escape(orientation_date(row)))
            if shared and row.calendar_estimate:
                # The reviewable calendar wording is a projection over the
                # unchanged assertions. Keep each original claim sealed with
                # an empty visible value instead of forging a replacement.
                values = (_date_tex(orientation_calendar_date(row))
                          + "".join(render_claim(claim._replace(display_label=""))
                                    for claim in group.claims))
            elif (group.claims and _group_status(group.claims) == "disputed"
                  and not (shared and _orientation_candidate_display(
                      group, lambda claim: claim.display_label).startswith(
                          ("Proposals span ", "Numerical proposal: ")))):
                if not passage_block_table(found):
                    values = "Disputed: " + values
            passage = tex_escape(orientation_passage(row)) if not shared or row.passage_start else ""
            blocks = passage_block_table(found)
            if blocks and row.passage_start:
                passage = r"\chronologystartpassage{" + passage + "}"
            if blocks:
                end = r"\\\chronologyendpassage{}%" if row.passage_end else r"\\*%"
            elif shared:
                end = r"\\[.3em]%" if row.passage_end else r"\\*[.1em]%"
            else:
                end = r"\\[.25em]%"
            context = tex_escape(orientation_subject(row, found.presentation, brief=blocks))
            cells = (r"\chronologypassagecells{" + context + "}{" + values + "}"
                     if blocks else context + (" & " if shared else ". #1 & ") + values)
            lines.extend([
                "\\expandafter\\def\\csname "
                f"triptychchronologyorientation@{row.key}" + r"\endcsname#1{%",
                passage + " & " + cells + end,
                "}",
            ])
    return "\n".join(lines) + "\n"


def render_orientation_table(found: AnnotationProjection) -> str:
    """The complete provider-neutral table, with no author-controlled cells.

    The sealed row definitions retain every claim, source, qualification and
    exact locus reach. This companion owns selection and order too. Existing
    v1/v2 artifacts remain unchanged until explicitly migrated.
    """
    if not shared_table(found.presentation):
        raise ChronologyWiringError("a shared chronology table requires orientation-v3 or later")
    table = "chronologysharedtable"
    layout = ""
    if passage_block_table(found):
        table, layout = "chronologypassagetable", "chronology-passage-table"
    elif found.has_partial_comparisons:
        table, layout = "chronologycomparisontable", "chronology-comparison-table"
    return "\n".join([
        "% Generated. Do not edit.",
        f"% Complete {found.presentation} table; wording, dates and order belong to the corpus.",
        *([r"\input{common/" + layout + "}"] if layout else []),
        rf"\begin{{{table}}}",
        *(line for index, row in enumerate(compact_orientation_rows(found))
          for line in (([r"\midrule"] if index and row.passage_start else [])
                       + [r"\chronologyorientationrow{" + row.key + "}{}"])),
        rf"\end{{{table}}}",
        *([r"{\footnotesize Psalm numbering: Vg. = Vulgate; Heb. = Hebrew.\par}"]
          if any(locus.startswith("Ps.") for row in found.orientation_rows
                 for passage in row.passages for locus in passage.loci) else []),
        "",
    ])


def annotations_path(leaf: Path) -> Path:
    return leaf / ANNOTATIONS_RECORD


# --- Rendering the record ---------------------------------------------------

HEADER = """\
# Generated. Do not edit.
#
# What the Scripture chronology corpus answers about this proper's appointed
# loci, written by `{generator}` and held
# against the corpus by `check-content-preflight`. Every {claim_field}
# here is the corpus's, carried so that the guide's prose can be regenerated
# without re-researching the fact: `guidance/scripture-chronology.md` §14.
#
# `formulary` is `appointed` when {appointment_source} appoints this identity a Mass
# formulary, and `no-calendar-formulary` when it does not — a ritual Mass,
# appointed by a rite rather than by a day, which the calendar sources here do
# not encode. In that state the record lists no element, `formulary_reason`
# says why, and no date may be supplied from anywhere else to fill the gap.
#
# `label` is the source's own words and the only value a manually authored
# guide may display. `date` is the normalized form, for comparison and never
# for a manual page. The sole permitted display exception is the deterministic
# `tools/tpt proper-chronology annotations` projection: it may render its
# concise `display_label` because the same generated contract retains the raw
# `label` and claim `profile`. No manual consumer may mint or edit one. An
# element's `claims` are the full audit union of assertions resolved at any of
# its appointed loci; each claim's nested `reaches` records every locus, corpus
# scope, and inheritance route by which it was returned. `publication_claims`
# is the exact across-all-loci intersection that the generated one-cell
# annotation may display. `status` and `reason` summarize the audit answer;
# `publication_status` and `publication_reason` describe that safe
# intersection. An element with no `status` cites no Scripture; one whose
# publication status is
# `undated-in-tradition` or `research-pending` has no date to print, and the
# guide states that absence rather than filling it. `nonuniform` means its loci
# have chronology but share no one assertion an element-wide Date cell could
# truthfully print.
"""

COMPARISON_HEADER = """\
#
# `profile_comparisons` are separately requested evidence-profile answers.
# They never alter `profile`, `claims`, or `publication_claims`. Each row names
# the exact requested evidence profile, element, relation, subject, returned
# leaf-profile claim and source ids; its input file is fingerprinted below.
"""

ANCHOR_CONTEXT_HEADER = """\
#
# `anchor_contexts` are one-hop evidence about a boundary's named event anchor.
# They are not assertions about the appointed locus, its utterance, or its
# composition, and do not alter elements' publication_claims. The relation is
# to the anchor event, not a strict numerical year bound; it can occur within
# that anchor's year. Candidates retain their profile, source qualification,
# and disposition without era conversion or harmonizing alternative years.
"""


def _string(value: str) -> str:
    """A TOML basic string. Every escape TOML requires, and no others."""
    out = []
    for char in value:
        if char == "\\":
            out.append("\\\\")
        elif char == '"':
            out.append('\\"')
        elif char == "\n":
            out.append("\\n")
        elif char == "\r":
            out.append("\\r")
        elif char == "\t":
            out.append("\\t")
        elif ord(char) < 0x20 or ord(char) == 0x7F:
            out.append(f"\\u{ord(char):04X}")
        else:
            out.append(char)
    return '"' + "".join(out) + '"'


def _array(values) -> str:
    return "[" + ", ".join(_string(str(value)) for value in values) + "]"


def _field(name: str, value) -> str:
    if isinstance(value, bool):
        return f"{name} = {'true' if value else 'false'}"
    if isinstance(value, (tuple, list)):
        return f"{name} = {_array(value)}"
    if isinstance(value, int):
        return f"{name} = {value}"
    return f"{name} = {_string(str(value))}"


def _render_claim(lines: list[str], table: str, claim: Claim) -> None:
    """Append one claim and its complete reach provenance as TOML tables."""
    lines.append("")
    lines.append(f"[[{table}]]")
    for name in Claim._fields:
        if name not in UNRECORDED_CLAIM_FIELDS:
            lines.append(_field(name, getattr(claim, name)))
    for reach in claim.reaches:
        lines.append("")
        lines.append(f"[[{table}.reaches]]")
        for name in Reach._fields:
            lines.append(_field(name, getattr(reach, name)))


def render(found: Dossier) -> str:
    """The record's canonical bytes. One dossier renders one way, always."""
    header = HEADER.format(
        generator=GENERATOR,
        claim_field="chronology claim" if found.appointment_dependencies else "field",
        appointment_source="the reviewed edition input" if found.appointment_dependencies else "the calendar",
    )
    if found.comparison_dependencies:
        header += COMPARISON_HEADER
    if found.anchor_contexts:
        header += ANCHOR_CONTEXT_HEADER
    lines = [header, ""]
    lines.append(_field(
        "schema",
        ANCHOR_CONTEXT_SCHEMA if found.anchor_contexts else
        RECORD_SCHEMA if found.comparison_dependencies else LEGACY_RECORD_SCHEMA,
    ))
    lines.append(_field("record_type", RECORD_TYPE))
    lines.append(_field("document", found.document))
    lines.append(_field("calendar", found.calendar))
    lines.append(_field("mass", found.mass))
    lines.append(_field("system", found.system))
    lines.append(_field("profile", found.profile))
    lines.append(_field("formulary", found.state))
    lines.append(_field("formulary_reason", found.reason))
    lines.append(_field("generated_by", GENERATOR))
    if found.appointment_dependencies:
        lines.append(_field("appointment_notes", found.appointment_notes))
        for path, digest in found.appointment_dependencies:
            lines.extend(("", "[[appointment_dependencies]]",
                          _field("path", path), _field("sha256", digest)))
    for path, digest in found.comparison_dependencies:
        lines.extend(("", "[[comparison_dependencies]]",
                      _field("path", path), _field("sha256", digest)))
    for element in found.elements:
        lines.append("")
        lines.append("[[elements]]")
        lines.append(_field("key", element.key))
        lines.append(_field("name", element.name))
        lines.append(_field("refs", element.refs))
        lines.append(_field("loci", element.loci))
        lines.append(_field("status", element.status))
        lines.append(_field("reason", element.reason))
        lines.append(_field("publication_status", element.publication_status))
        lines.append(_field("publication_reason", element.publication_reason))
        for claim in element.claims:
            _render_claim(lines, "elements.claims", claim)
        for claim in element.publication_claims:
            _render_claim(lines, "elements.publication_claims", claim)
    for comparison in found.profile_comparisons:
        lines.append("")
        lines.append("[[profile_comparisons]]")
        if comparison.book is not None:
            lines.append(_field("book", comparison.book))
        for name in (
            "key", "element_key", "requested_profile", "relation", "subject",
            "status", "reason",
        ):
            lines.append(_field(name, getattr(comparison, name)))
        for claim in comparison.claims:
            _render_claim(lines, "profile_comparisons.claims", claim)
    for context in found.anchor_contexts:
        payload = _anchor_payload(context)
        lines.extend(("", "[[anchor_contexts]]"))
        for name in ("element_key", "subject", "title", "direction"):
            lines.append(_field(name, payload[name]))
        lines.extend(("", "[anchor_contexts.parent]"))
        for name, value in payload["parent"].items():
            lines.append(_field(name, value))
        for reach in payload["parent_reaches"]:
            lines.extend(("", "[[anchor_contexts.parent.reaches]]"))
            for name, value in reach.items():
                lines.append(_field(name, value))
        for candidate in payload["candidates"]:
            lines.extend(("", "[[anchor_contexts.candidates]]"))
            for name, value in candidate.items():
                if value is not None:
                    lines.append(_field(name, value))
    return "\n".join(lines) + "\n"


def record_path(leaf: Path) -> Path:
    return leaf / RECORD


# --- What the computation reads ---------------------------------------------
#
# A review seal that names the computation's code but not its data misses most
# of what a chronology answer rests on. For one postconciliar leaf the record
# and annotations opened 1,576 files beneath src/ -- the corpus, the canonical
# book index, the Clementine chapters whose verse counts close an open citation,
# and three editions' verse texts behind the Psalter concordance -- and the run
# that wrote it learned that only from a reviewer, then traced them by hand.
# Listing them here by hand would be the second source of truth
# `guidance/the-shape.md` §2 predicts will disagree, so they are read off the
# computation itself: it runs in a fresh interpreter with an audit hook
# installed before any repository module is imported, and every file it opens
# is reported.
#
# Two things would make that report lie, and both are closed. `_calendars`
# parses a large YAML or TOML file through a JSON cache under build/, so with a
# warm cache the computation opens the cache entry and not the calendar; the
# probe runs with that cache off, and a read that still lands under build/ is
# refused rather than reported in a source's place. And whether Python opens a
# module's source or a compiled copy depends on the state of __pycache__; the
# probe reads no compiled copy, so every module it imports is compiled from its
# source, and the files it compiles are reported as code, apart from data.
#
# What the answer cites is not what it opens: a claim names source ids, and
# their records are never read to compute it. A source-library id is reported
# as an id, for a seal to follow into the library with its ancestry. Scripture
# cited as its own witness is a tracked bible file instead, and is reported as
# that file: `bible:<edition>:<locus>` is the edition's chapter record, which
# `_chronology._bible_source_locus_problem` reads to admit the source, and
# `bible.<edition>` the edition's index, whose presence admits it.

_READS_HOOK = """\
import json, os, sys
opened, compiled = [], []
def _hook(event, args):
    if event == "open" and args and isinstance(args[0], (str, bytes, os.PathLike)):
        opened.append(os.fsdecode(args[0]))
    elif event == "compile" and len(args) > 1 and isinstance(args[1], (str, bytes, os.PathLike)):
        compiled.append(os.fsdecode(args[1]))
sys.addaudithook(_hook)
sys.path.insert(0, sys.argv[1])
import _proper_chronology
"""

_READS_PROBE = _READS_HOOK + """\
try:
    traced = _proper_chronology._traced(
        sys.argv[2], sys.argv[3], sys.argv[4], opened, compiled)
except _proper_chronology.ChronologyWiringError as error:
    # Expected source refusals keep the diagnostic computation_reads consumes,
    # without traceback formatting probing a synthetic source filename.
    kind = type(error)
    print(f"{kind.__module__}.{kind.__qualname__}: {error}", file=sys.stderr)
    raise SystemExit(1) from None
print(json.dumps(traced))
"""


_BATCH_READS_PROBE = _READS_HOOK + """\
requests = json.load(sys.stdin)
results = _proper_chronology._fork_traces(
    sys.argv[2], requests, int(sys.argv[3]), opened, compiled)
print(json.dumps(results))
"""


def _fork_traces(root_text, requests, jobs, opened, compiled):
    """Fork independent leaf calculations immediately after their common reads."""
    import gc
    import multiprocessing
    import tempfile

    root = Path(root_text)
    # This is the unconditional first read in dossier(), with its exact cache
    # key. Only these actual audited opens/compiles are inherited by every
    # leaf. A worker runs one document and exits, including on refusal.
    _chronology.load(None if root == ROOT else root / "src/sources/chronology")
    prefix_opens, prefix_compiles = tuple(opened), tuple(compiled)
    context = multiprocessing.get_context("fork")

    def run(document, provider, output):
        opened[:] = prefix_opens
        compiled[:] = prefix_compiles
        try:
            trace = _traced(root_text, document, provider, opened, compiled)
        except ChronologyWiringError as error:
            kind = type(error)
            trace = f"{kind.__module__}.{kind.__qualname__}: {error}"
        output.write_text(json.dumps(trace), encoding="utf-8")

    results = []
    gc.freeze()
    try:
        with tempfile.TemporaryDirectory() as temporary:
            for start in range(0, len(requests), jobs):
                paths = [Path(temporary) / str(i)
                         for i in range(start, min(start + jobs, len(requests)))]
                workers = []
                try:
                    for (document, provider), path in zip(requests[start:], paths):
                        worker = context.Process(target=run, args=(document, provider, path))
                        worker.start()
                        workers.append(worker)
                    for worker in workers:
                        worker.join(200)
                        if worker.exitcode != 0:
                            raise ChronologyWiringError("a chronology trace worker failed")
                finally:
                    for worker in workers:
                        if worker.is_alive():
                            worker.terminate()
                        worker.join()
                        worker.close()
                results.extend(json.loads(path.read_text(encoding="utf-8")) for path in paths)
    finally:
        gc.unfreeze()
    return results


def _probe_environment(no_bytecode):
    return {
        **os.environ,
        "TRIPTYCH_YAML_CACHE": "0",
        # An empty bytecode tree: every module is compiled from source.
        "PYTHONPYCACHEPREFIX": no_bytecode,
        "PYTHONDONTWRITEBYTECODE": "1",
    }


def batch_computation_reads(requests, root: Path, jobs: int):
    """One result or source refusal per (document, provider), in request order."""
    import tempfile

    with tempfile.TemporaryDirectory() as no_bytecode:
        completed = subprocess.run(
            [sys.executable, "-c", _BATCH_READS_PROBE, str(Path(__file__).resolve().parent),
             str(Path(root).resolve()), str(jobs)],
            cwd=root, env=_probe_environment(no_bytecode), input=json.dumps(requests),
            capture_output=True, text=True, check=True,
            timeout=200 * (1 + (len(requests) + jobs - 1) // jobs),
        )
    results = json.loads(completed.stdout)
    return [
        ChronologyWiringError(f"{document}: the chronology computation could not be traced: {value}")
        if isinstance(value, str) else value
        for (document, _provider), value in zip(requests, results, strict=True)
    ]


def computation_reads(
    document: str, root: Path = ROOT, provider: str = "claude"
) -> dict[str, list[str]]:
    """What the leaf's chronology record and annotations are computed from.

    `reads` is every data file the computation opens and `modules` every
    repository file it compiles as code, both relative to `root`. `sources` is
    the source-library ids its claims cite, and `source_files` the tracked bible
    files that hold the Scripture they cite as a witness. The computation is the
    one `tools/tpt proper-chronology record` and `annotations` run, and it is
    run, not modelled.
    """
    import tempfile

    with tempfile.TemporaryDirectory() as no_bytecode:
        completed = subprocess.run(
            [sys.executable, "-c", _READS_PROBE, str(Path(__file__).resolve().parent),
             str(Path(root).resolve()), document, provider],
            cwd=root,
            env=_probe_environment(no_bytecode),
            capture_output=True,
            text=True,
            timeout=200,
            check=False,
        )
    if completed.returncode:
        lines = completed.stderr.strip().splitlines() or ["no output"]
        raise ChronologyWiringError(
            f"{document}: the chronology computation could not be traced: {lines[-1]}"
        )
    return json.loads(completed.stdout)


def _traced(
    root_text: str, document: str, provider: str, opened: list[str], compiled: list[str]
) -> dict[str, list[str]]:
    """Run the computation, then sort what it opened into data and code."""
    root = Path(root_text).resolve()
    found = dossier(
        document,
        root=root,
        # As `tools/proper-chronology` does: the installed corpus unless the
        # root is a fixture that carries its own.
        corpus_root=None if root == ROOT else root / "src/sources/chronology",
        provider=provider,
    )
    render(found)
    projection = annotations(found)
    render_annotations_tex(projection)
    if shared_table(found.presentation):
        render_orientation_table(projection)
    claims = [claim for element in found.elements for claim in element.claims]
    claims += [claim for item in found.profile_comparisons for claim in item.claims]
    claims += [candidate.claim for context in getattr(found, "anchor_contexts", ())
               for candidate in context.candidates]

    def resolved(name: str) -> Path:
        path = Path(name)
        return (path if path.is_absolute() else Path.cwd() / path).resolve()

    code = {resolved(name) for name in compiled if not name.startswith("<")}
    code.update(
        Path(module.__file__).resolve()
        for module in list(sys.modules.values())
        if isinstance(getattr(module, "__file__", None), str)
    )
    interpreter = {
        os.fspath(Path(entry).resolve())
        for entry in (sys.prefix, sys.base_prefix, sys.exec_prefix,
                      *site.getsitepackages(), site.getusersitepackages())
    }
    interpreter_prefixes = tuple(os.path.join(entry, "") for entry in interpreter)

    def interpreter_path(path: Path) -> bool:
        name = os.fspath(path)
        return name in interpreter or name.startswith(interpreter_prefixes)

    reads: set[str] = set()
    for name in dict.fromkeys(opened):
        path = resolved(name)
        if (not path.is_file() or path in code or "__pycache__" in path.parts
                or interpreter_path(path)):
            continue
        if path.is_relative_to(root):
            relative = path.relative_to(root)
            if relative.parts[:1] == ("build",):
                raise ChronologyWiringError(
                    f"{document}: the chronology computation read {relative.as_posix()}, "
                    f"a derived copy under build/, in place of a tracked source"
                )
            reads.add(relative.as_posix())
        elif path.is_relative_to(ROOT):
            raise ChronologyWiringError(
                f"{document}: the chronology computation read "
                f"{path.relative_to(ROOT).as_posix()} outside the root it was asked "
                f"about, {root}"
            )
    modules = {
        path.relative_to(root).as_posix()
        for path in code
        if path.is_relative_to(root) and path.is_file()
        # A virtualenv may live under the checkout's .scratch directory;
        # its installed packages are interpreter inputs, just as for reads.
        and not interpreter_path(path)
    }
    sources, source_files = set(), set()
    cited_sources = {source for claim in claims
                    for source in (*claim.sources, *getattr(claim, "binding_sources", ()))}
    cited_sources.update(source for row in projection.orientation_rows for source in row.context_sources)
    cited_sources.update(source for row in projection.orientation_rows if row.calendar_estimate
                         for source in row.calendar_estimate.sources)
    for source in cited_sources:
        if source.startswith("bible:"):
            _, edition, raw = (source.split(":", 2) + ["", ""])[:3]
            locus = _chronology.parse_locus(raw, f"{document}: cited source {source!r}")
            name = f"src/sources/bibles/{edition}/chapters/{locus.token}/{locus.chapter}.json"
        elif source.startswith("bible."):
            name = f"src/sources/bibles/{source.removeprefix('bible.')}/index.yaml"
        else:
            sources.add(source)
            continue
        if not edition_file_is_tracked(root, name):
            raise ChronologyWiringError(
                f"{document}: cited source {source!r} names no tracked bible file ({name})"
            )
        source_files.add(name)
    return {
        "reads": sorted(reads),
        "modules": sorted(modules),
        "sources": sorted(sources),
        "source_files": sorted(source_files),
    }


def edition_file_is_tracked(root: Path, name: str) -> bool:
    """Whether a cited bible file is a file inside the bible tree, as named."""
    path = (root / name).resolve()
    return path.is_file() and path.is_relative_to((root / "src/sources/bibles").resolve())
