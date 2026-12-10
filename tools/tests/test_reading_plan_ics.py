#!/usr/bin/env python3
"""Unit and integration tests for scripts/_reading_plan_ics.py and tools/reading-plan-ics."""
from __future__ import annotations

import importlib.machinery
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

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


class CalendarHubPageAndYearSelectorTests(unittest.TestCase):
    """Verify compact year-selector layout on both .ics calendar pages and JS runtime."""

    @classmethod
    def setUpClass(cls) -> None:
        loader = importlib.machinery.SourceFileLoader(
            "triptych_public_alpha_ics_ui", str(ROOT / "tools/public-alpha")
        )
        spec = importlib.util.spec_from_loader(loader.name, loader)
        module = importlib.util.module_from_spec(spec)
        loader.exec_module(module)
        cls.pa = module
        cls.auth = {
            "active": True,
            "duration": "perpetual",
            "effective_at": "2026-09-24T16:02:59-05:00",
            "expires_at": None,
            "timezone": "America/Chicago",
            "conditions": ["no-project-initiated-promotion"],
        }

    def test_rendered_calendar_pages_use_compact_per_year_panels_and_script(self) -> None:
        fake_lit = {
            f"liturgy/calendars/{p.id}-{y}.ics": {"bytes": b"x" * 900_000, "events": 480}
            for p in self.pa._calendar_ics.PUBLISHED_PROFILES
            for y in range(2026, 2037)
        }
        fake_rp = {
            f.route(y): {"bytes": b"x" * (2_500_000 if f.id == "full-account" else 500_000), "events": 100}
            for f in rp_ics.PUBLISHED_FEEDS
            for y in range(2026, 2037)
        }
        with mock.patch.object(
            self.pa, "native_print_pages",
            return_value={"readers": {}, "pages": {}, "source_paths": set()},
        ):
            lit_html = self.pa.render_calendar_ics_page(False, self.auth, fake_lit)
            rp_html = self.pa.render_reading_plan_ics_page(False, self.auth, fake_rp)
            rp_preview = self.pa.render_reading_plan_ics_page(True, self.auth, fake_rp)

        lit_parser = self.pa.LinkParser()
        lit_parser.feed(lit_html)
        self.assertEqual(lit_parser.duplicate_ids, [])
        self.assertIn('src="../../assets/calendar-ics.js" defer', lit_html)
        self.assertIn('data-ics-toolbar hidden', lit_html)
        self.assertEqual(lit_html.count('class="ics-year-panel"'), 11)
        self.assertEqual(len([u for u in lit_parser.links if u.endswith(".ics") and not u.startswith(("webcal://", "https://"))]), 33)
        self.assertEqual(len([u for u in lit_parser.links if u.startswith("webcal://")]), 33)
        self.assertEqual(len([u for u in lit_parser.links if u.startswith("https://calendar.google.com/")]), 33)

        rp_parser = self.pa.LinkParser()
        rp_parser.feed(rp_html)
        self.assertEqual(rp_parser.duplicate_ids, [])
        self.assertIn('src="../../assets/calendar-ics.js" defer', rp_html)
        self.assertIn('data-ics-toolbar hidden', rp_html)
        self.assertEqual(rp_html.count('class="ics-year-panel"'), 11)
        self.assertEqual(rp_html.count("Leap year · includes Feb 29 Catch-Up Day"), 3)
        self.assertEqual(len([u for u in rp_parser.links if u.endswith(".ics") and not u.startswith(("webcal://", "https://"))]), 88)
        self.assertEqual(len([u for u in rp_parser.links if u.startswith("webcal://")]), 88)
        self.assertEqual(len([u for u in rp_parser.links if u.startswith("https://calendar.google.com/")]), 77)

        # Preview mode omits Google Calendar / webcal links cleanly
        self.assertNotIn('href="webcal://', rp_preview)
        self.assertNotIn('href="https://calendar.google.com/', rp_preview)

    @unittest.skipIf(shutil.which("node") is None, "node is required for calendar-ics.js replay")
    def test_calendar_ics_js_year_selector_behavior(self) -> None:
        script_path = ROOT / "release/public-alpha/assets/calendar-ics.js"
        subprocess.run(["node", "--check", str(script_path)], check=True)
        runner = r"""
'use strict';
const fs = require('node:fs');
const vm = require('node:vm');
const scriptSrc = fs.readFileSync(process.argv[1], 'utf8');

function runCase(opts) {
  const listeners = new Map();
  function mk(tag, dataset) {
    const ls = new Map();
    const attrs = {};
    const cls = new Set();
    return {
      tagName: tag,
      dataset: Object.assign({}, dataset || {}),
      hidden: false,
      disabled: false,
      value: '',
      textContent: '',
      setAttribute(k, v) { attrs[k] = String(v); },
      getAttribute(k) { return attrs[k] || null; },
      classList: {
        toggle(c, f) { if (f) cls.add(c); else cls.delete(c); },
        contains(c) { return cls.has(c); }
      },
      addEventListener(t, fn) { if (!ls.has(t)) ls.set(t, []); ls.get(t).push(fn); },
      dispatch(t) { for (const fn of ls.get(t) || []) fn({ type: t }); }
    };
  }
  const years = ['2026','2027','2028','2029','2030','2031','2032','2033','2034','2035','2036'];
  const panels = years.map(y => mk('SECTION', { icsYear: y }));
  const select = mk('SELECT');
  const prevBtn = mk('BUTTON');
  const nextBtn = mk('BUTTON');
  const status = mk('SPAN');
  const pills = [...years, 'all'].map(y => mk('BUTTON', { icsPill: y }));
  const toolbar = mk('DIV');
  toolbar.hidden = true;
  toolbar.querySelector = sel => ({
    '[data-ics-select]': select,
    '[data-ics-prev]': prevBtn,
    '[data-ics-next]': nextBtn,
    '[data-ics-status]': status
  })[sel] || null;
  toolbar.querySelectorAll = sel => sel === '[data-ics-pill]' ? pills : [];

  const replaced = [];
  const win = {
    location: { pathname: '/scripture/calendars/index.html', search: opts.search || '', hash: opts.hash || '' },
    history: { replaceState(_s, _t, url) { replaced.push(url); win.location.hash = url.slice(url.indexOf('#')); } },
    addEventListener(t, fn) { if (!listeners.has(t)) listeners.set(t, []); listeners.get(t).push(fn); }
  };
  const doc = {
    readyState: 'complete',
    querySelector: sel => sel === '[data-ics-toolbar]' ? toolbar : null,
    querySelectorAll: sel => sel === '.ics-year-panel[data-ics-year]' ? panels : []
  };
  const ctx = vm.createContext({ window: win, document: doc, URLSearchParams, Date, Number, Set, Array });
  vm.runInContext(scriptSrc, ctx, { filename: 'calendar-ics.js' });

  const visible = () => panels.filter(p => !p.hidden).map(p => p.dataset.icsYear);
  const init = {
    toolbarHidden: toolbar.hidden,
    visible: visible(),
    selectVal: select.value,
    prevDisabled: prevBtn.disabled,
    nextDisabled: nextBtn.disabled,
    status: status.textContent
  };
  nextBtn.dispatch('click');
  const afterNext = { visible: visible(), hash: win.location.hash, replacedCount: replaced.length };
  pills.find(p => p.dataset.icsPill === 'all').dispatch('click');
  const afterAll = { visibleCount: visible().length, prevDisabled: prevBtn.disabled, nextDisabled: nextBtn.disabled, status: status.textContent };
  select.value = '2030';
  select.dispatch('change');
  const afterSelect = { visible: visible(), hash: win.location.hash };
  return { init, afterNext, afterAll, afterSelect };
}

console.log(JSON.stringify({
  defaultRun: runCase({}),
  hashRun: runCase({ hash: '#year=2028' }),
  queryRun: runCase({ search: '?year=2031' }),
  anchorRun: runCase({ hash: '#year-2035' }),
}));
"""
        res = subprocess.run(["node", "-e", runner, str(script_path)], check=True, capture_output=True, text=True)
        out = json.loads(res.stdout)
        # Default run unhides toolbar, selects single year, steps cleanly, toggles All, selects 2030
        self.assertFalse(out["defaultRun"]["init"]["toolbarHidden"])
        self.assertEqual(len(out["defaultRun"]["init"]["visible"]), 1)
        self.assertEqual(out["defaultRun"]["afterAll"]["visibleCount"], 11)
        self.assertTrue(out["defaultRun"]["afterAll"]["prevDisabled"])
        self.assertTrue(out["defaultRun"]["afterAll"]["nextDisabled"])
        self.assertEqual(out["defaultRun"]["afterSelect"]["visible"], ["2030"])
        self.assertEqual(out["defaultRun"]["afterSelect"]["hash"], "#year=2030")
        # Deep links via #year=, ?year=, and #year-YYYY
        self.assertEqual(out["hashRun"]["init"]["visible"], ["2028"])
        self.assertEqual(out["hashRun"]["afterNext"]["visible"], ["2029"])
        self.assertEqual(out["hashRun"]["afterNext"]["hash"], "#year=2029")
        self.assertEqual(out["queryRun"]["init"]["visible"], ["2031"])
        self.assertEqual(out["anchorRun"]["init"]["visible"], ["2035"])
        self.assertEqual(out["anchorRun"]["afterNext"]["visible"], ["2036"])


if __name__ == "__main__":
    unittest.main()
