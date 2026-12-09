"""Story of Salvation reading-plan iCalendar (.ics) generator.

Builds deterministic, RFC 5545 CRLF, 75-octet-folded yearly 12-month `.ics`
calendar feeds (2026-2036) for all three cumulative tracks of *The Story of
Salvation* (`src/sources/reading-plans/narrative-spine.yaml`):

- `landmarks` (48 readings): 4 readings per month (1st, 8th, 15th, 22nd) across
  all 12 months, with full Douay-Rheims (Challoner) Scripture embedded (< 1 MB).
- `story` (120 readings): 10 readings per month (1st, 4th, 7th, ..., 28th)
  across all 12 months, with full Douay-Rheims Scripture embedded (< 1 MB).
- `full-account` (365 readings): daily Jan 1 - Dec 31 (with Feb 29 in leap
  years carrying a dedicated Catch-Up & Reflection Day so readings stay on the
  exact same calendar dates every year):
    - `full-account-{Y}-q1..q4.ics`: 4 quarterly embedded feeds (< 750 KB each,
      Google Calendar 1 MB safe)
    - `full-account-{Y}.ics`: single full-year embedded feed (~2.4 MB, for
      Apple Calendar, Outlook, Thunderbird, Fastmail, and desktop clients)
    - `full-account-links-{Y}.ics`: single full-year links-only feed (~240 KB,
      Google Calendar 1 MB safe)

To guarantee zero text truncation in Google Calendar (which enforces an
~8,192-character per-event `DESCRIPTION` limit), every embedded reading whose
formatted description exceeds `MAX_EVENT_DESCRIPTION_CHARS` (7,600 chars) is
automatically split at clean chapter/paragraph/verse boundaries into same-day
`Part 1 of N` / `Part 2 of N` transparent all-day `VEVENT`s.
"""
from __future__ import annotations

import calendar
from dataclasses import dataclass
from datetime import date, timedelta
from functools import lru_cache
import hashlib
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
from typing import Any

import _calendar_ics as cal_ics

ROOT = Path(__file__).resolve().parents[1]
PLAN_PATH = ROOT / "src/sources/reading-plans/narrative-spine.yaml"
DEFAULT_EDITION = "douay-rheims"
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

TIER_RANK = {"landmarks": 0, "story": 1, "full-account": 2}
TIER_LABELS = {
    "landmarks": "Landmarks",
    "story": "The Story",
    "full-account": "The Full Account",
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

    def filename(self, year: int) -> str:
        if self.quarter is not None:
            return f"{self.tier}-{year}-q{self.quarter}.ics"
        if self.mode == "links":
            return f"{self.tier}-links-{year}.ics"
        return f"{self.tier}-{year}.ics"

    def route(self, year: int) -> str:
        return f"scripture/calendars/{self.filename(year)}"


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
    """Load and resolve all 365 readings once against the canonical Douay-Rheims witness."""
    root = Path(repo_root)
    tb = _typeset_module()
    plan = tb.Plan(root / "src/sources/reading-plans/narrative-spine.yaml")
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
                "book": str(row["book"]),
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


def _reading_url(tier: str, order: int) -> str:
    # Omit &bible= so subscribers who saved a preferred translation on mystago.gy
    # land directly in it, while new visitors default to Douay-Rheims.
    return f"{SITE_ORIGIN}/scripture/track.html#tier={tier}&reading={order}"


def _format_verse_span_label(edition, verses: list[tuple[str, int, int, str]]) -> str:
    """Concise citation label for a contiguous chunk of verses (e.g. '1 Kings 1:1–29')."""
    if not verses:
        return ""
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
    tier_label: str,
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
    header_bits = [
        f"Track: {tier_label} (Reading {step_num} of {total_steps})",
        f"Period: {period_label}",
        f"Passage: {cited}",
    ]
    if part_idx is not None and part_total is not None and part_total > 1:
        part_line = f"Part {part_idx} of {part_total}"
        if part_span:
            part_line += f" ({part_span})"
        header_bits.append(part_line)

    sections = ["\n".join(header_bits)]
    if note and (part_idx is None or part_idx == 1):
        sections.append(f"Note:\n{note}")
    if body_text:
        sections.append(body_text)
    footer = [f"Read online (all 7 translations & Catena commentary): {url}"]
    if body_text:
        footer.append(DOUAY_RIGHTS_LINE)
    sections.append("\n".join(footer))
    return "\n\n".join(sections)


def _split_verses_into_parts(
    *,
    edition,
    paragraphs: dict,
    verses: list[tuple[str, int, int, str]],
    tier_label: str,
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
        tier_label=tier_label,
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
            cand_span = _format_verse_span_label(edition, cand_verses)
            cand_desc = _build_description(
                tier_label=tier_label,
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
        span_label = _format_verse_span_label(edition, ch_verses)
        body = _format_verses_text(edition, ch_verses, paragraphs)
        desc = _build_description(
            tier_label=tier_label,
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
    repo_root: str, edition_id: str, tier: str
) -> dict[int, list[tuple[str, str]]]:
    """Pre-split and format every reading in `tier` once across all civil years.

    Returns `{order: [(span_label, description), ...]}` so generating 11 years
    of calendars never re-splits or re-formats the same Bible verses.
    """
    resolved = load_resolved_plan(repo_root, edition_id)
    edition = resolved["edition"]
    paragraphs = resolved["paragraphs"]
    items = tier_readings(resolved, tier)
    tier_label = TIER_LABELS[tier]
    total_steps = len(items)
    out: dict[int, list[tuple[str, str]]] = {}
    for step_num, reading in enumerate(items, start=1):
        url = _reading_url(tier, reading["order"])
        parts = _split_verses_into_parts(
            edition=edition,
            paragraphs=paragraphs,
            verses=reading["verses"],
            tier_label=tier_label,
            step_num=step_num,
            total_steps=total_steps,
            period_label=reading["period_label"],
            cited=reading["cited"],
            note=reading["note"],
            url=url,
        )
        out[reading["order"]] = [
            (_format_verse_span_label(edition, p_verses), desc) for p_verses, desc in parts
        ]
    return out


def build_year_events(
    feed: FeedSpec,
    year: int,
    *,
    repo_root: Path = ROOT,
    edition_id: str = DEFAULT_EDITION,
) -> list[dict[str, Any]]:
    """Build all deterministic VEVENT dicts for one feed and civil year."""
    resolved = load_resolved_plan(str(repo_root), edition_id)
    items = tier_readings(resolved, feed.tier)
    dates = schedule_dates(feed.tier, len(items), year)
    tier_label = TIER_LABELS[feed.tier]
    total_steps = len(items)
    allowed_months = set(QUARTER_MONTHS[feed.quarter]) if feed.quarter is not None else None
    precomputed = (
        _precomputed_embedded_parts(str(repo_root), edition_id, feed.tier)
        if feed.mode == "embedded"
        else None
    )

    events: list[dict[str, Any]] = []
    for step_num, (reading, ev_date) in enumerate(zip(items, dates), start=1):
        if allowed_months is not None and ev_date.month not in allowed_months:
            continue
        date_iso = ev_date.isoformat()
        url = _reading_url(feed.tier, reading["order"])
        base_summary = f"Story of Salvation ({step_num}/{total_steps}): {reading['title']} — {reading['cited']}"

        if feed.mode == "links":
            desc = _build_description(
                tier_label=tier_label,
                step_num=step_num,
                total_steps=total_steps,
                period_label=reading["period_label"],
                cited=reading["cited"],
                note=reading["note"],
                body_text=None,
                url=url,
            )
            events.append({
                "date": date_iso,
                "uid": f"story-of-salvation-{feed.id}-{ev_date.strftime('%Y%m%d')}-r{reading['order']}@mystago.gy",
                "summary": base_summary,
                "categories": f"STORY-OF-SALVATION,{feed.tier.upper()}",
                "url": url,
                "description": desc,
                "order": reading["order"],
                "step": step_num,
                "total_steps": total_steps,
                "period_label": reading["period_label"],
                "cited": reading["cited"],
                "title": reading["title"],
                "part": 1,
                "parts": 1,
            })
            continue

        assert precomputed is not None
        parts = precomputed[reading["order"]]
        n_parts = len(parts)
        for p_idx, (span_lbl, desc) in enumerate(parts, start=1):
            if n_parts == 1:
                summary = base_summary
                uid = f"story-of-salvation-{feed.id}-{ev_date.strftime('%Y%m%d')}-r{reading['order']}@mystago.gy"
            else:
                summary = (
                    f"Story of Salvation ({step_num}/{total_steps}, Part {p_idx}/{n_parts}): "
                    f"{reading['title']} — {span_lbl}"
                )
                uid = f"story-of-salvation-{feed.id}-{ev_date.strftime('%Y%m%d')}-r{reading['order']}-p{p_idx}@mystago.gy"
            events.append({
                "date": date_iso,
                "uid": uid,
                "summary": summary,
                "categories": f"STORY-OF-SALVATION,{feed.tier.upper()}",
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
        leap_url = f"{SITE_ORIGIN}/scripture/track.html#tier=full-account"
        leap_ev = {
            "date": leap_date.isoformat(),
            "uid": f"story-of-salvation-{feed.id}-{year}0229-leap-reflection@mystago.gy",
            "summary": "Story of Salvation (Leap Day): Catch-Up & Reflection Day",
            "categories": "STORY-OF-SALVATION,FULL-ACCOUNT,REFLECTION",
            "url": leap_url,
            "description": (
                f"Track: The Full Account ({year} Leap Day)\n"
                "Today is an open catch-up and reflection day so all 365 daily readings stay "
                "aligned to the same calendar dates in both common and leap years.\n\n"
                "Use today to catch up on any missed reading from Primeval History, the Patriarchs, "
                "or Egypt and Exodus, or revisit a favourite passage in prayer.\n\n"
                f"Open The Story of Salvation: {leap_url}"
            ),
            "order": 0,
            "step": 0,
            "total_steps": total_steps,
            "period_label": "Catch-Up & Reflection",
            "cited": "Leap Day Reflection",
            "title": "Catch-Up & Reflection Day",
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


def render_ics_bytes(
    *,
    feed: FeedSpec,
    year: int,
    events: list[dict[str, Any]],
    source_url: str | None = None,
) -> bytes:
    """Serialize Story of Salvation events into strict RFC 5545 UTF-8 CRLF bytes."""
    tier_label = TIER_LABELS[feed.tier]
    if feed.quarter is not None:
        calname = f"The Story of Salvation — {tier_label} {QUARTER_LABELS[feed.quarter]} ({year})"
    elif feed.mode == "links":
        calname = f"The Story of Salvation — {tier_label} Links ({year})"
    else:
        calname = f"The Story of Salvation — {tier_label} ({year})"

    caldesc = f"{feed.title}: {feed.subtitle}.{FEED_RIGHTS_NOTICE}"
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        f"PRODID:-//{SITE_NAME}//Story of Salvation Reading Plan//EN",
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
    folded = [cal_ics.fold_ical_line(line) for line in lines]
    return ("\r\n".join(folded) + "\r\n").encode("utf-8")


def site_reading_plan_calendar_routes(
    first_year: int = DEFAULT_FIRST_YEAR,
    last_year: int = DEFAULT_LAST_YEAR,
) -> list[str]:
    """Return every yearly Story of Salvation .ics route published under scripture/calendars/."""
    routes: list[str] = []
    for feed in PUBLISHED_FEEDS:
        for y in range(first_year, last_year + 1):
            routes.append(feed.route(y))
    return routes


def build_site_reading_plan_calendar_payloads(
    repo_root: Path = ROOT,
    *,
    first_year: int = DEFAULT_FIRST_YEAR,
    last_year: int = DEFAULT_LAST_YEAR,
) -> dict[str, dict[str, Any]]:
    """Build every published yearly Story of Salvation .ics payload deterministically."""
    payloads: dict[str, dict[str, Any]] = {}
    for feed in PUBLISHED_FEEDS:
        for y in range(first_year, last_year + 1):
            events = build_year_events(feed, y, repo_root=repo_root)
            rel = feed.route(y)
            source_url = f"{SITE_ORIGIN}/{rel}"
            data = render_ics_bytes(feed=feed, year=y, events=events, source_url=source_url)
            if feed.google_safe and len(data) >= GOOGLE_SAFE_FEED_BYTES:
                raise ReadingPlanIcsError(
                    f"{rel} is {len(data):,} bytes, exceeding Google Calendar's 1 MB ceiling"
                )
            payloads[rel] = {
                "feed": feed.id,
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
    return payloads


def generate_site_reading_plan_calendars(
    site_dir: Path,
    *,
    repo_root: Path = ROOT,
    first_year: int = DEFAULT_FIRST_YEAR,
    last_year: int = DEFAULT_LAST_YEAR,
) -> dict[str, dict[str, Any]]:
    """Write all published Story of Salvation yearly .ics feeds into site_dir/scripture/calendars/."""
    out_dir = site_dir / "scripture" / "calendars"
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest: dict[str, dict[str, Any]] = {}
    for feed in PUBLISHED_FEEDS:
        for y in range(first_year, last_year + 1):
            events = build_year_events(feed, y, repo_root=repo_root)
            rel = feed.route(y)
            source_url = f"{SITE_ORIGIN}/{rel}"
            data = render_ics_bytes(feed=feed, year=y, events=events, source_url=source_url)
            if feed.google_safe and len(data) >= GOOGLE_SAFE_FEED_BYTES:
                raise ReadingPlanIcsError(
                    f"{rel} is {len(data):,} bytes, exceeding Google Calendar's 1 MB ceiling"
                )
            (site_dir / rel).write_bytes(data)
            manifest[rel] = {
                "feed": feed.id,
                "tier": feed.tier,
                "mode": feed.mode,
                "quarter": feed.quarter,
                "google_safe": feed.google_safe,
                "year": y,
                "events": len(events),
                "split_days": sum(1 for e in events if e["parts"] > 1 and e["part"] == 1),
                "max_desc_chars": max((len(e["description"]) for e in events), default=0),
                "bytes": len(data),
                "url": source_url,
            }
    return manifest
