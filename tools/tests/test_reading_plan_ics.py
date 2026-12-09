#!/usr/bin/env python3
"""Unit and integration tests for scripts/_reading_plan_ics.py and tools/reading-plan-ics."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _reading_plan_ics as rp_ics  # noqa: E402


def _unfold_ics(raw: bytes) -> list[str]:
    assert b"\r\n" in raw, "ICS must use CRLF line endings"
    stripped = raw.replace(b"\r\n", b"")
    assert b"\n" not in stripped and b"\r" not in stripped, "bare LF or CR found in ICS"
    text = raw.decode("utf-8")
    physical = text.split("\r\n")
    assert physical[-1] == "", "ICS must end with trailing CRLF"
    physical = physical[:-1]
    for idx, line in enumerate(physical, start=1):
        octets = len(line.encode("utf-8"))
        assert octets <= 75, f"line {idx} exceeds 75 UTF-8 octets ({octets}): {line!r}"
    unfolded: list[str] = []
    for line in physical:
        if line.startswith((" ", "\t")) and unfolded:
            unfolded[-1] += line[1:]
        else:
            unfolded.append(line)
    return unfolded


class ReadingPlanIcsTests(unittest.TestCase):
    def test_year_pacing_and_leap_day_invariants(self) -> None:
        # Landmarks: 48 readings spread 4/month Jan-Dec
        lm_dates = rp_ics.schedule_dates("landmarks", 48, 2027)
        self.assertEqual(len(lm_dates), 48)
        self.assertEqual(len({d.month for d in lm_dates}), 12)
        self.assertEqual(lm_dates[0].isoformat(), "2027-01-01")
        self.assertEqual(lm_dates[-1].isoformat(), "2027-12-22")

        # The Story: 120 readings spread 10/month Jan-Dec
        st_dates = rp_ics.schedule_dates("story", 120, 2027)
        self.assertEqual(len(st_dates), 120)
        self.assertEqual(len({d.month for d in st_dates}), 12)
        self.assertEqual(st_dates[0].isoformat(), "2027-01-01")
        self.assertEqual(st_dates[-1].isoformat(), "2027-12-28")

        # Full Account: 365 readings aligned on identical dates in common & leap years
        fa_2027 = rp_ics.schedule_dates("full-account", 365, 2027)
        fa_2028 = rp_ics.schedule_dates("full-account", 365, 2028)
        self.assertEqual(len(fa_2027), 365)
        self.assertEqual(len(fa_2028), 365)
        self.assertEqual([(d.month, d.day) for d in fa_2027], [(d.month, d.day) for d in fa_2028])

        # Leap year carries a Catch-Up & Reflection Day on Feb 29
        evs_2028_q1 = rp_ics.build_year_events(rp_ics.FEEDS_BY_ID["full-account-q1"], 2028, repo_root=ROOT)
        feb29 = [e for e in evs_2028_q1 if e["date"] == "2028-02-29"]
        self.assertEqual(len(feb29), 1)
        self.assertIn("Catch-Up", feb29[0]["summary"])

    def test_every_reading_verse_preserved_across_part_splits(self) -> None:
        resolved = rp_ics.load_resolved_plan(str(ROOT))
        events = rp_ics.build_year_events(rp_ics.FEEDS_BY_ID["full-account"], 2027, repo_root=ROOT)
        by_order: dict[int, list[dict]] = {}
        for ev in events:
            by_order.setdefault(ev["order"], []).append(ev)
        self.assertEqual(len(by_order), 365)
        for reading in resolved["readings"]:
            parts = by_order[reading["order"]]
            joined = "\n".join(p["description"] for p in parts)
            # Every verse marker [v] and first/last verse text must appear verbatim without truncation
            for p in parts:
                self.assertLessEqual(
                    len(p["description"]),
                    rp_ics.MAX_EVENT_DESCRIPTION_CHARS,
                    f"order {reading['order']} exceeded Google Calendar event cap",
                )
            first_v = reading["verses"][0]
            last_v = reading["verses"][-1]
            self.assertIn(f"[{first_v[2]}] {first_v[3].strip()}", joined)
            self.assertIn(f"[{last_v[2]}] {last_v[3].strip()}", joined)
            # Canonical deep link uses global order
            self.assertEqual(
                parts[0]["url"],
                f"{rp_ics.SITE_ORIGIN}/scripture/track.html#tier=full-account&reading={reading['order']}",
            )

    def test_all_google_safe_feeds_under_1mb_and_valid_rfc5545(self) -> None:
        for feed in rp_ics.PUBLISHED_FEEDS:
            for y in (2027, 2028):
                events = rp_ics.build_year_events(feed, y, repo_root=ROOT)
                source_url = f"{rp_ics.SITE_ORIGIN}/{feed.route(y)}"
                raw = rp_ics.render_ics_bytes(feed=feed, year=y, events=events, source_url=source_url)
                if feed.google_safe:
                    self.assertLess(
                        len(raw),
                        rp_ics.GOOGLE_SAFE_FEED_BYTES,
                        f"{feed.filename(y)} exceeds Google Calendar 1 MB limit",
                    )
                unfolded = _unfold_ics(raw)
                self.assertEqual(unfolded[0], "BEGIN:VCALENDAR")
                self.assertEqual(unfolded[-1], "END:VCALENDAR")
                self.assertIn("REFRESH-INTERVAL;VALUE=DURATION:P1D", unfolded)
                self.assertIn("X-PUBLISHED-TTL:PT24H", unfolded)
                self.assertIn(f"URL:{source_url}", unfolded)
                self.assertEqual(unfolded.count("BEGIN:VEVENT"), len(events))
                self.assertEqual(unfolded.count("END:VEVENT"), len(events))
                uids = [line[4:] for line in unfolded if line.startswith("UID:")]
                self.assertEqual(len(uids), len(set(uids)), f"duplicate UIDs in {feed.filename(y)}")

    def test_cli_check_day_generate_and_determinism(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p1 = Path(tmp) / "run1"
            p2 = Path(tmp) / "run2"
            res = subprocess.run(
                [sys.executable, str(ROOT / "tools/reading-plan-ics"), "day", "--date", "2027-01-01", "--feed", "landmarks", "--json"],
                check=True,
                capture_output=True,
                text=True,
            )
            payload = json.loads(res.stdout)
            self.assertEqual(payload["status"], "ok")
            self.assertEqual(len(payload["calendars"][0]["events"]), 1)
            self.assertIn("In the beginning God created heaven, and earth", payload["calendars"][0]["events"][0]["description"])

            for out in (p1, p2):
                subprocess.run(
                    [sys.executable, str(ROOT / "tools/reading-plan-ics"), "generate", "--feed", "landmarks", "--first", "2027", "--last", "2027", "--out", str(out), "--json"],
                    check=True,
                    capture_output=True,
                    text=True,
                )
            self.assertEqual(
                (p1 / "landmarks-2027.ics").read_bytes(),
                (p2 / "landmarks-2027.ics").read_bytes(),
                "generated .ics must be byte-for-byte deterministic",
            )


if __name__ == "__main__":
    unittest.main()
