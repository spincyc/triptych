"""Story of Salvation reading-plan iCalendar (.ics) generator.

Builds deterministic, RFC 5545 CRLF, 75-octet-folded yearly 12-month `.ics`
calendar feeds (2026-2036) for all three cumulative tracks of *The Story of
Salvation* (`src/sources/reading-plans/narrative-spine.yaml`). English feeds
use Douay-Rheims (Challoner) and Spanish feeds use Torres Amat.

- `landmarks` (48 readings): 4 readings per month (1st, 8th, 15th, 22nd) across
  all 12 months, with the full Scripture readings embedded (< 1 MB).
- `story` (120 readings): 10 readings per month (1st, 4th, 7th, ..., 28th)
  across all 12 months, with the full Scripture readings embedded (< 1 MB).
- `full-account` (365 readings): daily Jan 1 - Dec 31 (with Feb 29 in leap
  years carrying a dedicated Catch-Up & Reflection Day so readings stay on the
  exact same calendar dates every year):
    - `full-account-{Y}-q1..q4.ics`: 4 quarterly embedded feeds (< 1 MB each,
      Google Calendar 1 MB safe)
    - `full-account-{Y}.ics`: single full-year embedded feed (for
      Apple Calendar, Outlook, Thunderbird, Fastmail, and desktop clients)
    - `full-account-links-{Y}.ics`: single full-year links-only feed
      (Google Calendar 1 MB safe)

To guarantee zero text truncation in Google Calendar (which enforces an
~8,192-character per-event `DESCRIPTION` limit), every embedded reading whose
formatted description exceeds `MAX_EVENT_DESCRIPTION_CHARS` (7,600 chars) is
automatically split at clean chapter/paragraph/verse boundaries into same-day
`Part 1 of N` / `Part 2 of N` transparent all-day `VEVENT`s.
"""
from __future__ import annotations

import calendar
from collections.abc import Iterator
from dataclasses import dataclass, replace
from datetime import date, timedelta
from functools import lru_cache
import hashlib
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from typing import Any

import _calendar_ics as cal_ics
import _site_languages

ROOT = Path(__file__).resolve().parents[1]
PLAN_PATH = ROOT / "src/sources/reading-plans/narrative-spine.yaml"
DEFAULT_EDITION = "douay-rheims"
SPANISH_EDITION = "torres-amat"
DEFAULT_FIRST_YEAR = cal_ics.DEFAULT_FIRST_YEAR
DEFAULT_LAST_YEAR = cal_ics.DEFAULT_LAST_YEAR
SITE_ORIGIN = cal_ics.SITE_ORIGIN
SITE_NAME = cal_ics.SITE_NAME
DETERMINISTIC_DTSTAMP = cal_ics.DETERMINISTIC_DTSTAMP

# Google Calendar enforces ~8,192 characters per event DESCRIPTION and ~1 MB per
# subscribed .ics file. Keeping each event <= 7,600 chars leaves > 590 chars of
# safety headroom while splitting cleanly on verse boundaries.
MAX_EVENT_DESCRIPTION_CHARS = 7600
GOOGLE_SAFE_FEED_BYTES = 1_000_000

DOUAY_RIGHTS_LINE = (
    "Scripture text: Douay-Rheims Bible (Challoner revision, 1749–1752; public domain worldwide)."
)
FEED_RIGHTS_NOTICE = (
    " Reading sequence, headings, and notes: Triptych (CC BY 4.0). "
    "Scripture text: Douay-Rheims Bible, Challoner revision (public domain worldwide)."
)
TORRES_AMAT_RIGHTS_LINE = (
    "Biblia de Félix Torres Amat (1883–1884), de dominio público en Estados Unidos. "
    "Transcripción de Emendatio (CC0 1.0)."
)
SPANISH_FEED_RIGHTS_NOTICE = (
    " El orden de las lecturas, los títulos y las notas son obra de Triptych (CC BY 4.0). "
    + TORRES_AMAT_RIGHTS_LINE
)

TIER_RANK = {"landmarks": 0, "story": 1, "full-account": 2}
TIER_LABELS = {
    "landmarks": "Landmarks",
    "story": "The Story",
    "full-account": "The Full Account",
}
SPANISH_TIER_LABELS = {
    "landmarks": "Hitos",
    "story": "La historia",
    "full-account": "El relato completo",
}
TIER_SLUGS = ("landmarks", "story", "full-account")

QUARTER_MONTHS: dict[int, tuple[int, int, int]] = {
    1: (1, 2, 3),
    2: (4, 5, 6),
    3: (7, 8, 9),
    4: (10, 11, 12),
}
QUARTER_LABELS: dict[int, str] = {
    1: "Q1 (Jan–Mar)",
    2: "Q2 (Apr–Jun)",
    3: "Q3 (Jul–Sep)",
    4: "Q4 (Oct–Dec)",
}
SPANISH_QUARTER_LABELS = {
    1: "T1 (enero–marzo)",
    2: "T2 (abril–junio)",
    3: "T3 (julio–septiembre)",
    4: "T4 (octubre–diciembre)",
}


class ReadingPlanIcsError(ValueError):
    """Raised when a Story of Salvation calendar feed fails validation."""


@dataclass(frozen=True)
class FeedSpec:
    id: str
    tier: str
    mode: str  # "embedded" | "links"
    quarter: int | None  # 1..4 for quarterly chunks, else None
    google_safe: bool
    title: str
    subtitle: str
    language: str = "en-US"

    @property
    def spanish(self) -> bool:
        return self.language == "es-US"

    @property
    def edition_id(self) -> str:
        return SPANISH_EDITION if self.spanish else DEFAULT_EDITION

    @property
    def plan_name(self) -> str:
        return "La historia de la salvación" if self.spanish else "The Story of Salvation"

    @property
    def tier_label(self) -> str:
        return (SPANISH_TIER_LABELS if self.spanish else TIER_LABELS)[self.tier]

    @property
    def prefix(self) -> str:
        return _site_languages.language(self.language).prefix

    def filename(self, year: int) -> str:
        if self.quarter is not None:
            return f"{self.tier}-{year}-q{self.quarter}.ics"
        if self.mode == "links":
            return f"{self.tier}-links-{year}.ics"
        return f"{self.tier}-{year}.ics"

    def route(self, year: int) -> str:
        return f"{self.prefix}scripture/calendars/{self.filename(year)}"


PUBLISHED_FEEDS: tuple[FeedSpec, ...] = (
    FeedSpec(
        id="landmarks",
        tier="landmarks",
        mode="embedded",
        quarter=None,
        google_safe=True,
        title="Landmarks (48 readings)",
        subtitle="4 readings/month (1st, 8th, 15th, 22nd) · full Douay-Rheims text embedded · single file",
    ),
    FeedSpec(
        id="story",
        tier="story",
        mode="embedded",
        quarter=None,
        google_safe=True,
        title="The Story (120 readings)",
        subtitle="10 readings/month (every 3rd day) · full Douay-Rheims text embedded · single file",
    ),
    FeedSpec(
        id="full-account-q1",
        tier="full-account",
        mode="embedded",
        quarter=1,
        google_safe=True,
        title="The Full Account — Q1 (Jan–Mar)",
        subtitle="Daily readings (Days 1–90) · full Douay-Rheims text embedded · Google Calendar safe (< 1 MB)",
    ),
    FeedSpec(
        id="full-account-q2",
        tier="full-account",
        mode="embedded",
        quarter=2,
        google_safe=True,
        title="The Full Account — Q2 (Apr–Jun)",
        subtitle="Daily readings (Days 91–181) · full Douay-Rheims text embedded · Google Calendar safe (< 1 MB)",
    ),
    FeedSpec(
        id="full-account-q3",
        tier="full-account",
        mode="embedded",
        quarter=3,
        google_safe=True,
        title="The Full Account — Q3 (Jul–Sep)",
        subtitle="Daily readings (Days 182–273) · full Douay-Rheims text embedded · Google Calendar safe (< 1 MB)",
    ),
    FeedSpec(
        id="full-account-q4",
        tier="full-account",
        mode="embedded",
        quarter=4,
        google_safe=True,
        title="The Full Account — Q4 (Oct–Dec)",
        subtitle="Daily readings (Days 274–365) · full Douay-Rheims text embedded · Google Calendar safe (< 1 MB)",
    ),
    FeedSpec(
        id="full-account",
        tier="full-account",
        mode="embedded",
        quarter=None,
        google_safe=False,
        title="The Full Account — Full Year (Apple / Outlook / Desktop)",
        subtitle="All 365 daily readings in one file (~2.4 MB) · full Douay-Rheims text embedded",
    ),
    FeedSpec(
        id="full-account-links",
        tier="full-account",
        mode="links",
        quarter=None,
        google_safe=True,
        title="The Full Account — Full Year (Citations & Links Only)",
        subtitle="All 365 daily citations, notes, and direct web links in one lightweight file (< 270 KB)",
    ),
)
FEEDS_BY_ID: dict[str, FeedSpec] = {f.id: f for f in PUBLISHED_FEEDS}


def _spanish_feed(feed: FeedSpec) -> FeedSpec:
    """Keep the same identifiers, pace and subscription options in both languages."""
    label = SPANISH_TIER_LABELS[feed.tier]
    if feed.quarter is not None:
        title = f"{label} — {SPANISH_QUARTER_LABELS[feed.quarter]}"
        subtitle = "Lecturas diarias · texto íntegro de Torres Amat · compatible con Google Calendar (< 1 MB)"
    elif feed.mode == "links":
        title = f"{label} — Año completo (solo citas y enlaces)"
        subtitle = "Citas, notas y enlaces a las 365 lecturas diarias en un solo archivo"
    elif feed.tier == "full-account":
        title = f"{label} — Año completo (Apple Calendar y Outlook)"
        subtitle = "Las 365 lecturas diarias con el texto íntegro de Torres Amat en un solo archivo"
    else:
        total, pace = (
            (48, "4 lecturas al mes (días 1, 8, 15 y 22)")
            if feed.tier == "landmarks" else (120, "10 lecturas al mes (cada tres días, del 1 al 28)")
        )
        title = f"{label} ({total} lecturas)"
        subtitle = f"{pace} · texto íntegro de Torres Amat · un solo archivo"
    return replace(feed, language="es-US", title=title, subtitle=subtitle)


FEEDS_BY_LANGUAGE = {
    "en-US": FEEDS_BY_ID,
    "es-US": {f.id: _spanish_feed(f) for f in PUBLISHED_FEEDS},
}
ALL_FEEDS = tuple(feed for feeds in FEEDS_BY_LANGUAGE.values() for feed in feeds.values())


def feeds_by_id(language: str = "en-US") -> dict[str, FeedSpec]:
    return FEEDS_BY_LANGUAGE[language]


@lru_cache(maxsize=1)
def _typeset_module():
    path = ROOT / "tools/typeset-bible"
    loader = SourceFileLoader("_reading_plan_ics_typeset_bible", str(path))
    spec = spec_from_loader(loader.name, loader)
    if spec is None:
        raise ReadingPlanIcsError(f"cannot load {path}")
    module = module_from_spec(spec)
    loader.exec_module(module)
    return module


@lru_cache(maxsize=2)
def load_resolved_plan(repo_root: str = str(ROOT), edition_id: str = DEFAULT_EDITION) -> dict[str, Any]:
    """Resolve all readings against the calendar's witness and matching plan text."""
    root = Path(repo_root)
    tb = _typeset_module()
    plan_path = root / PLAN_PATH.relative_to(ROOT)
    plan = tb.Plan(plan_path, language="es-US" if edition_id == SPANISH_EDITION else "en-US")
    volume = tb.Volume(plan, "full-account", edition_id, root / "src/sources/works", paragraphs=True)
    if volume.refused:
        raise ReadingPlanIcsError(
            f"{edition_id} refused {len(volume.refused)} readings; cannot build complete embedded calendars"
        )

    readings: list[dict[str, Any]] = []
    for period, rows in volume.periods:
        p_key = str(period["key"])
        p_label = str(period["label"])
        for row in rows:
            readings.append({
                "order": int(row["order"]),
                "tier": str(row["tier"]),
                "title": str(row["title"]),
                "book": str(row["book_label"]),
                "cited": str(row["cited"]),
                "note": str(row["note"] or "").strip(),
                "period_key": p_key,
                "period_label": p_label,
                "verses": list(row["verses"]),
            })
    return {
        "title": plan.title,
        "name": plan.name,
        "edition_id": edition_id,
        "edition_label": volume.edition.label,
        "edition": volume.edition,
        "bible": volume.bible,
        "paragraphs": volume.paragraphs,
        "readings": readings,
    }


def tier_readings(resolved: dict[str, Any], tier: str) -> list[dict[str, Any]]:
    """Return the cumulative ordered readings for one tier."""
    if tier not in TIER_RANK:
        raise ReadingPlanIcsError(f"unknown tier: {tier!r}")
    limit = TIER_RANK[tier]
    return [r for r in resolved["readings"] if TIER_RANK[r["tier"]] <= limit]


def schedule_dates(tier: str, count: int, year: int) -> list[date]:
    """Map a tier's readings evenly across all 12 months of `year`.

    - `landmarks` (48): 4 per month on days 1, 8, 15, 22 (Jan-Dec)
    - `story` (120): 10 per month on days 1, 4, 7, 10, 13, 16, 19, 22, 25, 28 (Jan-Dec)
    - `full-account` (365): every day Jan 1 - Dec 31, skipping Feb 29 on leap
      years (which carries a separate Catch-Up & Reflection Day event so all 365
      readings stay on identical calendar dates in every year).
    """
    if tier == "landmarks" and count == 48:
        return [date(year, m, d) for m in range(1, 13) for d in (1, 8, 15, 22)]
    if tier == "story" and count == 120:
        return [date(year, m, d) for m in range(1, 13) for d in (1, 4, 7, 10, 13, 16, 19, 22, 25, 28)]
    if tier == "full-account" and count == 365:
        out: list[date] = []
        cur = date(year, 1, 1)
        end = date(year, 12, 31)
        while cur <= end:
            if not (cur.month == 2 and cur.day == 29):
                out.append(cur)
            cur += timedelta(days=1)
        return out

    # General fallback if reading count ever changes: distribute evenly across 365 non-Feb-29 dates.
    non_leap_days: list[date] = []
    cur = date(year, 1, 1)
    while cur <= date(year, 12, 31):
        if not (cur.month == 2 and cur.day == 29):
            non_leap_days.append(cur)
        cur += timedelta(days=1)
    if count > len(non_leap_days):
        raise ReadingPlanIcsError(f"{tier} has {count} readings, exceeding 365 days")
    return [non_leap_days[int(round(i * (len(non_leap_days) - 1) / max(count - 1, 1)))] for i in range(count)]


def _reading_url(feed: FeedSpec, order: int | None = None) -> str:
    # English links honor a saved preference. Spanish links open the same
    # Torres Amat witness as the calendar, even with an English preference.
    url = f"{SITE_ORIGIN}/{feed.prefix}scripture/track.html#tier={feed.tier}"
    if order is not None:
        url += f"&reading={order}"
    if feed.spanish:
        url += f"&bible={feed.edition_id}"
    return url


def _format_verse_span_label(edition, bible, verses: list[tuple[str, int, int, str]]) -> str:
    """Concise citation label for a contiguous chunk of verses (e.g. '1 Kings 1:1–29')."""
    if not verses:
        return ""
    if edition.id == SPANISH_EDITION:
        return _typeset_module().carried_reference(edition, verses, bible)
    runs: list[tuple[str, int, int, int, int]] = []
    for token, ch, vn, _ in verses:
        if runs and runs[-1][0] == token and (
            (ch == runs[-1][3] and vn == runs[-1][4] + 1)
            or (ch == runs[-1][3] + 1 and vn == 1)
        ):
            t0, c0, v0, _, _ = runs[-1]
            runs[-1] = (t0, c0, v0, ch, vn)
        else:
            runs.append((token, ch, vn, ch, vn))
    parts: list[str] = []
    for token, c0, v0, c1, v1 in runs:
        name = edition.name_of(token)
        if c0 == c1:
            parts.append(f"{name} {c0}:{v0}" if v0 == v1 else f"{name} {c0}:{v0}–{v1}")
        else:
            parts.append(f"{name} {c0}:{v0}–{c1}:{v1}")
    return "; ".join(parts)


def _format_verses_text(edition, verses: list[tuple[str, int, int, str]], paragraphs: dict) -> str:
    """Format resolved verses with chapter headings, real paragraph breaks, and [v] numbers."""
    blocks: list[str] = []
    opened: tuple[str, int] | None = None
    cur_para: list[str] = []

    def flush():
        if cur_para:
            blocks.append(" ".join(cur_para))
            cur_para.clear()

    for token, ch, vn, text in verses:
        if opened != (token, ch):
            flush()
            opened = (token, ch)
            blocks.append(f"{edition.name_of(token)} {ch}")
        elif (token, ch, vn) in paragraphs:
            flush()
        cur_para.append(f"[{vn}] {text.strip()}")
    flush()
    return "\n\n".join(blocks)


def _build_description(
    *,
    feed: FeedSpec,
    step_num: int,
    total_steps: int,
    period_label: str,
    cited: str,
    note: str,
    body_text: str | None,
    url: str,
    part_idx: int | None = None,
    part_total: int | None = None,
    part_span: str | None = None,
) -> str:
    if feed.spanish:
        header_bits = [
            f"Nivel: {feed.tier_label} (lectura {step_num} de {total_steps})",
            f"Período: {period_label}",
            f"Pasaje: {cited}",
        ]
    else:
        header_bits = [
            f"Track: {feed.tier_label} (Reading {step_num} of {total_steps})",
            f"Period: {period_label}",
            f"Passage: {cited}",
        ]
    if part_idx is not None and part_total is not None and part_total > 1:
        part_line = f"Parte {part_idx} de {part_total}" if feed.spanish else f"Part {part_idx} of {part_total}"
        if part_span:
            part_line += f" ({part_span})"
        header_bits.append(part_line)

    sections = ["\n".join(header_bits)]
    if note and (part_idx is None or part_idx == 1):
        sections.append(f"Nota:\n{note}" if feed.spanish else f"Note:\n{note}")
    if body_text:
        sections.append(body_text)
    footer = [
        f"Leer en línea (ocho ediciones y comentarios de Catena Omnia en inglés): {url}" if feed.spanish
        else f"Read online (all 7 translations & Catena commentary): {url}"
    ]
    if body_text:
        footer.append(TORRES_AMAT_RIGHTS_LINE if feed.spanish else DOUAY_RIGHTS_LINE)
    sections.append("\n".join(footer))
    return "\n\n".join(sections)


def _split_verses_into_parts(
    *,
    edition,
    bible,
    paragraphs: dict,
    verses: list[tuple[str, int, int, str]],
    feed: FeedSpec,
    step_num: int,
    total_steps: int,
    period_label: str,
    cited: str,
    note: str,
    url: str,
    max_chars: int = MAX_EVENT_DESCRIPTION_CHARS,
) -> list[tuple[list[tuple[str, int, int, str]], str]]:
    """Split a reading cleanly at chapter/paragraph/verse boundaries so every part <= max_chars."""
    whole_body = _format_verses_text(edition, verses, paragraphs)
    whole_desc = _build_description(
        feed=feed,
        step_num=step_num,
        total_steps=total_steps,
        period_label=period_label,
        cited=cited,
        note=note,
        body_text=whole_body,
        url=url,
    )
    if len(whole_desc) <= max_chars:
        return [(verses, whole_desc)]

    # Group verses into atomic verse items, preferring breaks at chapter or paragraph starts.
    chunks: list[list[tuple[str, int, int, str]]] = []
    remaining = list(verses)
    part_no = 1
    while remaining:
        probe_note = note if part_no == 1 else ""
        # Find largest prefix k of remaining whose actual rendered DESCRIPTION <= max_chars.
        lo, hi = 1, len(remaining)
        best = 1
        while lo <= hi:
            mid = (lo + hi) // 2
            cand_verses = remaining[:mid]
            cand_text = _format_verses_text(edition, cand_verses, paragraphs)
            cand_span = _format_verse_span_label(edition, bible, cand_verses)
            cand_desc = _build_description(
                feed=feed,
                step_num=step_num,
                total_steps=total_steps,
                period_label=period_label,
                cited=cited,
                note=probe_note,
                body_text=cand_text,
                url=url,
                part_idx=part_no,
                part_total=9,
                part_span=cand_span,
            )
            if len(cand_desc) <= max_chars:
                best = mid
                lo = mid + 1
            else:
                hi = mid - 1
        if best < len(remaining):
            # Prefer a chapter boundary or paragraph boundary within the last 25% of `best`
            floor_idx = max(1, int(best * 0.72))
            chosen = best
            for idx in range(best, floor_idx - 1, -1):
                prev_v = remaining[idx - 1]
                next_v = remaining[idx]
                if prev_v[0] != next_v[0] or prev_v[1] != next_v[1]:
                    chosen = idx
                    break
            else:
                for idx in range(best, floor_idx - 1, -1):
                    next_v = remaining[idx]
                    if (next_v[0], next_v[1], next_v[2]) in paragraphs:
                        chosen = idx
                        break
            best = chosen
        chunks.append(remaining[:best])
        remaining = remaining[best:]
        part_no += 1

    # Final render with exact part_total and strict <= max_chars assertion
    out: list[tuple[list[tuple[str, int, int, str]], str]] = []
    total_parts = len(chunks)
    for idx, ch_verses in enumerate(chunks, start=1):
        span_label = _format_verse_span_label(edition, bible, ch_verses)
        body = _format_verses_text(edition, ch_verses, paragraphs)
        desc = _build_description(
            feed=feed,
            step_num=step_num,
            total_steps=total_steps,
            period_label=period_label,
            cited=cited,
            note=note if idx == 1 else "",
            body_text=body,
            url=url,
            part_idx=idx,
            part_total=total_parts,
            part_span=span_label,
        )
        if len(desc) > max_chars:
            raise ReadingPlanIcsError(
                f"Reading {cited} part {idx}/{total_parts} exceeded {max_chars} chars ({len(desc)})"
            )
        out.append((ch_verses, desc))
    return out


@lru_cache(maxsize=8)
def _precomputed_embedded_parts(
    repo_root: str, language: str, tier: str
) -> dict[int, list[tuple[str, str]]]:
    """Pre-split and format every reading in `tier` once across all civil years.

    Returns `{order: [(span_label, description), ...]}` so generating 11 years
    of calendars never re-splits or re-formats the same Bible verses.
    """
    # Quarter feeds share the full year's passages and split boundaries.
    feed = feeds_by_id(language)[tier]
    resolved = load_resolved_plan(repo_root, feed.edition_id)
    edition = resolved["edition"]
    bible = resolved["bible"]
    paragraphs = resolved["paragraphs"]
    items = tier_readings(resolved, tier)
    total_steps = len(items)
    out: dict[int, list[tuple[str, str]]] = {}
    for step_num, reading in enumerate(items, start=1):
        url = _reading_url(feed, reading["order"])
        parts = _split_verses_into_parts(
            edition=edition,
            bible=bible,
            paragraphs=paragraphs,
            verses=reading["verses"],
            feed=feed,
            step_num=step_num,
            total_steps=total_steps,
            period_label=reading["period_label"],
            cited=reading["cited"],
            note=reading["note"],
            url=url,
        )
        out[reading["order"]] = [
            (_format_verse_span_label(edition, bible, p_verses), desc) for p_verses, desc in parts
        ]
    return out


def build_year_events(
    feed: FeedSpec,
    year: int,
    *,
    repo_root: Path = ROOT,
) -> list[dict[str, Any]]:
    """Build all deterministic VEVENT dicts for one feed and civil year."""
    resolved = load_resolved_plan(str(repo_root), feed.edition_id)
    items = tier_readings(resolved, feed.tier)
    dates = schedule_dates(feed.tier, len(items), year)
    total_steps = len(items)
    allowed_months = set(QUARTER_MONTHS[feed.quarter]) if feed.quarter is not None else None
    precomputed = (
        _precomputed_embedded_parts(str(repo_root), feed.language, feed.tier)
        if feed.mode == "embedded"
        else None
    )

    if feed.spanish:
        uid_prefix = f"story-of-salvation-es-{feed.id}"
        categories = f"{feed.plan_name.upper()},{feed.tier_label.upper()}"
        summary_name = feed.plan_name
        part_label = "parte"
    else:
        uid_prefix = f"story-of-salvation-{feed.id}"
        categories = f"STORY-OF-SALVATION,{feed.tier.upper()}"
        summary_name = "Story of Salvation"
        part_label = "Part"

    events: list[dict[str, Any]] = []
    for step_num, (reading, ev_date) in enumerate(zip(items, dates), start=1):
        if allowed_months is not None and ev_date.month not in allowed_months:
            continue
        date_iso = ev_date.isoformat()
        url = _reading_url(feed, reading["order"])
        base_uid = f"{uid_prefix}-{ev_date.strftime('%Y%m%d')}-r{reading['order']}"

        if precomputed is None:
            desc = _build_description(
                feed=feed,
                step_num=step_num,
                total_steps=total_steps,
                period_label=reading["period_label"],
                cited=reading["cited"],
                note=reading["note"],
                body_text=None,
                url=url,
            )
            parts = [(reading["cited"], desc)]
        else:
            parts = precomputed[reading["order"]]

        n_parts = len(parts)
        for p_idx, (span_lbl, desc) in enumerate(parts, start=1):
            step = f"{step_num}/{total_steps}"
            uid = base_uid
            citation = reading["cited"]
            if n_parts > 1:
                step += f", {part_label} {p_idx}/{n_parts}"
                uid += f"-p{p_idx}"
                citation = span_lbl
            events.append({
                "date": date_iso,
                "uid": f"{uid}@mystago.gy",
                "summary": f"{summary_name} ({step}): {reading['title']} — {citation}",
                "categories": categories,
                "url": url,
                "description": desc,
                "order": reading["order"],
                "step": step_num,
                "total_steps": total_steps,
                "period_label": reading["period_label"],
                "cited": reading["cited"],
                "title": reading["title"],
                "part": p_idx,
                "parts": n_parts,
            })

    # On leap years, insert a peaceful Catch-Up & Reflection Day on Feb 29 for full-account
    if (
        feed.tier == "full-account"
        and calendar.isleap(year)
        and (allowed_months is None or 2 in allowed_months)
    ):
        leap_date = date(year, 2, 29)
        leap_url = _reading_url(feed)
        if feed.spanish:
            leap_title = "Lecturas pendientes y reflexión"
            leap_summary = f"{feed.plan_name} (29 de febrero): {leap_title}"
            leap_description = (
                f"Nivel: {feed.tier_label} (29 de febrero de {year})\n"
                "Hoy no hay lectura asignada. Así, las 365 lecturas caen en las mismas "
                "fechas todos los años, incluso en los bisiestos.\n\n"
                "Pueden ponerse al día con las lecturas pendientes o volver a un pasaje "
                "que les haya ayudado a orar.\n\n"
                f"Abrir «{feed.plan_name}»: {leap_url}"
            )
        else:
            leap_title = "Catch-Up & Reflection Day"
            leap_summary = f"Story of Salvation (Leap Day): {leap_title}"
            leap_description = (
                f"Track: The Full Account ({year} Leap Day)\n"
                "Today is an open catch-up and reflection day so all 365 daily readings stay "
                "aligned to the same calendar dates in both common and leap years.\n\n"
                "Use today to catch up on any missed reading from Primeval History, the Patriarchs, "
                "or Egypt and Exodus, or revisit a favourite passage in prayer.\n\n"
                f"Open The Story of Salvation: {leap_url}"
            )
        leap_ev = {
            "date": leap_date.isoformat(),
            "uid": f"{uid_prefix}-{year}0229-leap-reflection@mystago.gy",
            "summary": leap_summary,
            "categories": categories + (",REFLEXIÓN" if feed.spanish else ",REFLECTION"),
            "url": leap_url,
            "description": leap_description,
            "order": 0,
            "step": 0,
            "total_steps": total_steps,
            "period_label": leap_title if feed.spanish else "Catch-Up & Reflection",
            "cited": "Reflexión del 29 de febrero" if feed.spanish else "Leap Day Reflection",
            "title": leap_title,
            "part": 1,
            "parts": 1,
        }
        # Insert chronologically right after Feb 28
        insert_at = next(
            (i for i, e in enumerate(events) if e["date"] > leap_date.isoformat()),
            len(events),
        )
        events.insert(insert_at, leap_ev)

    return events


@lru_cache(maxsize=1024)
def _fold_description(line: str, spanish: bool) -> str:
    """Keep repeated words intact for compression across long Spanish passages.

    The English feeds retain their published folding. A continuation space
    counts against the 75-octet limit and disappears on unfolding. Keep the
    original space in the preceding chunk, including before a long URL.
    """
    if not spanish:
        return cal_ics.fold_ical_line(line)
    data = line.encode("utf-8")
    chunks = []
    start = 0
    while start < len(data):
        limit = start + (74 if chunks else 75)
        if limit >= len(data):
            chunks.append(data[start:])
            break
        end = data.rfind(b" ", start, limit) + 1
        if end <= start:
            end = limit
            while data[end] & 0xC0 == 0x80:
                end -= 1
        chunks.append(data[start:end])
        start = end
    return b"\r\n ".join(chunks).decode("utf-8")


def render_ics_bytes(
    *,
    feed: FeedSpec,
    year: int,
    events: list[dict[str, Any]],
    source_url: str | None = None,
) -> bytes:
    """Serialize Story of Salvation events into strict RFC 5545 UTF-8 CRLF bytes."""
    tier_label = feed.tier_label
    if feed.quarter is not None:
        labels = SPANISH_QUARTER_LABELS if feed.spanish else QUARTER_LABELS
        tier_label += " " + labels[feed.quarter]
    elif feed.mode == "links":
        tier_label += " (enlaces)" if feed.spanish else " Links"
    calname = f"{feed.plan_name} — {tier_label} ({year})"
    if feed.spanish:
        product = f"{feed.plan_name} - Plan de lectura//ES"
        caldesc = f"{feed.title}: {feed.subtitle}.{SPANISH_FEED_RIGHTS_NOTICE}"
    else:
        product = "Story of Salvation Reading Plan//EN"
        caldesc = f"{feed.title}: {feed.subtitle}.{FEED_RIGHTS_NOTICE}"
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        f"PRODID:-//{SITE_NAME}//{product}",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "REFRESH-INTERVAL;VALUE=DURATION:P1D",
        "X-PUBLISHED-TTL:PT24H",
        f"X-WR-CALNAME:{cal_ics.escape_ical_text(calname)}",
        f"X-WR-CALDESC:{cal_ics.escape_ical_text(caldesc)}",
    ]
    if source_url:
        lines.append(f"URL:{source_url}")

    for ev in events:
        start_d = date.fromisoformat(ev["date"])
        end_d = start_d + timedelta(days=1)
        lines.extend([
            "BEGIN:VEVENT",
            f"UID:{ev['uid']}",
            f"DTSTAMP:{DETERMINISTIC_DTSTAMP}",
            f"DTSTART;VALUE=DATE:{start_d.strftime('%Y%m%d')}",
            f"DTEND;VALUE=DATE:{end_d.strftime('%Y%m%d')}",
            "TRANSP:TRANSPARENT",
            f"SUMMARY:{cal_ics.escape_ical_text(ev['summary'])}",
            f"CATEGORIES:{ev['categories']}",
            f"URL:{ev['url']}",
            f"DESCRIPTION:{cal_ics.escape_ical_text(ev['description'])}",
            "END:VEVENT",
        ])

    lines.append("END:VCALENDAR")
    folded = [
        _fold_description(line, feed.spanish) if line.startswith("DESCRIPTION:") else cal_ics.fold_ical_line(line)
        for line in lines
    ]
    return ("\r\n".join(folded) + "\r\n").encode("utf-8")


def site_reading_plan_calendar_routes(
    first_year: int = DEFAULT_FIRST_YEAR,
    last_year: int = DEFAULT_LAST_YEAR,
) -> list[str]:
    """Return every published yearly .ics route in both site languages."""
    return [feed.route(y) for feed in ALL_FEEDS for y in range(first_year, last_year + 1)]


def _site_payloads(
    repo_root: Path, first_year: int, last_year: int,
) -> Iterator[tuple[str, dict[str, Any]]]:
    for feed in ALL_FEEDS:
        for y in range(first_year, last_year + 1):
            events = build_year_events(feed, y, repo_root=repo_root)
            rel = feed.route(y)
            source_url = f"{SITE_ORIGIN}/{rel}"
            data = render_ics_bytes(feed=feed, year=y, events=events, source_url=source_url)
            if feed.google_safe and len(data) >= GOOGLE_SAFE_FEED_BYTES:
                raise ReadingPlanIcsError(
                    f"{rel} is {len(data):,} bytes, exceeding Google Calendar's 1 MB ceiling"
                )
            yield rel, {
                "feed": feed.id,
                "language": feed.language,
                "edition_id": feed.edition_id,
                "tier": feed.tier,
                "mode": feed.mode,
                "quarter": feed.quarter,
                "google_safe": feed.google_safe,
                "year": y,
                "events": len(events),
                "split_days": sum(1 for e in events if e["parts"] > 1 and e["part"] == 1),
                "max_desc_chars": max((len(e["description"]) for e in events), default=0),
                "bytes": data,
                "sha256": hashlib.sha256(data).hexdigest(),
                "url": source_url,
            }


def build_site_reading_plan_calendar_payloads(
    repo_root: Path = ROOT,
    *,
    first_year: int = DEFAULT_FIRST_YEAR,
    last_year: int = DEFAULT_LAST_YEAR,
) -> dict[str, dict[str, Any]]:
    """Build every published yearly Story of Salvation .ics payload deterministically."""
    return dict(_site_payloads(repo_root, first_year, last_year))


def generate_site_reading_plan_calendars(
    site_dir: Path,
    *,
    repo_root: Path = ROOT,
    first_year: int = DEFAULT_FIRST_YEAR,
    last_year: int = DEFAULT_LAST_YEAR,
) -> dict[str, dict[str, Any]]:
    """Write each language's feeds under its own scripture/calendars/ directory."""
    manifest: dict[str, dict[str, Any]] = {}
    for rel, payload in _site_payloads(repo_root, first_year, last_year):
        path = site_dir / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        data = payload.pop("bytes")
        path.write_bytes(data)
        manifest[rel] = {**payload, "bytes": len(data)}
    return manifest
