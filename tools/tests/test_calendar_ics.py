#!/usr/bin/env python3
"""Unit and integration tests for scripts/_calendar_ics.py and tools/calendar-ics."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _calendar_ics as ics  # noqa: E402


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


class CompanionValidationTests(unittest.TestCase):
    def test_companions_and_verbatim_meditations_pass(self) -> None:
        report = ics.validate_companions(ROOT, verify_verbatim=True)
        self.assertTrue(report["ok"], f"companion errors: {report['errors'][:10]}")
        self.assertGreaterEqual(report["counts"]["subjects"], 380)
        self.assertGreaterEqual(report["counts"]["meditations"], 350)
        self.assertGreaterEqual(report["spanish_meditations"], 450)
        self.assertEqual(report["counts"]["groups_covered"], len(ics.VALID_GROUPS))

    def test_spanish_download_rejects_changed_words_and_attribution(self) -> None:
        relative = Path("src/sources/calendar-ics")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / relative, root / relative)
            (root / "src/sources/works").symlink_to(ROOT / "src/sources/works", target_is_directory=True)
            path = root / relative / "es-US/meditations/04-vida.yaml"
            original = path.read_text(encoding="utf-8")
            for changed, error in (
                (original.replace("text: '", "text: 'Palabras añadidas. ", 1), "verbatim mismatch"),
                (original.replace("Santa Teresa de Jesús", "San Agustín de Hipona", 1), "citation disagrees"),
            ):
                path.write_text(changed, encoding="utf-8")
                with self.assertRaisesRegex(ics.CalendarIcsError, error):
                    ics.load_companions(root, "es-US")

    def test_spanish_subjects_require_complete_localization(self) -> None:
        base = ROOT / "src/sources/calendar-ics/es-US"
        with self.assertRaisesRegex(ics.CalendarIcsError, "missing Spanish subjects"):
            ics._spanish_subjects(base, {**ics.load_companions()["subjects"], "new-saint": {}}, {})

    def test_companion_source_paths_excludes_readme(self) -> None:
        paths = ics.companion_source_paths(ROOT)
        self.assertTrue(all(p.endswith(".yaml") for p in paths))
        self.assertFalse(any(p.endswith("README.md") for p in paths))


class Rfc5545FormattingTests(unittest.TestCase):
    def test_escape_and_fold_multibyte_utf8(self) -> None:
        raw = "SUMMARY:" + ("Saint Thérèse — " * 12) + "a;b,c\\d\nnext"
        escaped = "SUMMARY:" + ics.escape_ical_text(("Saint Thérèse — " * 12) + "a;b,c\\d\nnext")
        folded = ics.fold_ical_line(escaped)
        for part in folded.split("\r\n"):
            self.assertLessEqual(len(part.encode("utf-8")), 75)
        self.assertIn("a\\;b\\,c\\\\d\\nnext", folded.replace("\r\n ", ""))
        self.assertNotEqual(raw, folded)


class CalendarDerivationAndIcsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.r62_meta, cls.r62_years = ics.resolve_span_events(
            ics.PROFILES_BY_ID["roman-1962"], 2026, 2036, repo_root=ROOT
        )
        cls.pc_univ_meta, cls.pc_univ_years = ics.resolve_span_events(
            ics.PROFILES_BY_ID["postconciliar-universal"], 2026, 2036, repo_root=ROOT
        )
        cls.pc_sun_meta, cls.pc_sun_years = ics.resolve_span_events(
            ics.PROFILES_BY_ID["postconciliar-sunday-transfers"], 2026, 2036, repo_root=ROOT
        )

    def _events_on(self, by_year: dict[int, list[dict]], iso: str) -> list[dict]:
        y = int(iso[:4])
        return [e for e in by_year[y] if e["date"] == iso]

    def test_every_day_2026_to_2036_invariants(self) -> None:
        for label, cal, by_year in (
            ("roman-1962", "roman-1962", self.r62_years),
            ("postconciliar-universal", "postconciliar", self.pc_univ_years),
            ("postconciliar-sunday-transfers", "postconciliar", self.pc_sun_years),
        ):
            prev_primary_med = None
            for y in range(2026, 2037):
                expected_days = 366 if (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else 365
                primaries = [e for e in by_year[y] if e["role"] == "primary"]
                self.assertEqual(len(primaries), expected_days, f"{label} {y}")
                seen_meds_on_day: dict[str, set[str]] = {}
                for ev in by_year[y]:
                    # B1: canonical hash URL contract for day.html
                    expected_url = f"{ics.SITE_ORIGIN}/liturgy/day.html#date={ev['date']}&missal={cal}"
                    self.assertEqual(ev["url"], expected_url)
                    self.assertIn(f"Today's Mass: {expected_url}", ev["description"])
                    self.assertIn("Meditation:", ev["description"])
                    self.assertIn("public domain", ev["description"])
                    # S4 / S-01 / S-03: no generic Liturgical Day or Solemnity / Sunday leakage
                    self.assertNotIn("Rank: Liturgical Day", ev["description"])
                    self.assertNotIn("Rank: Solemnity / Sunday", ev["description"])
                    self.assertNotIn("Rank: All Souls commemoration", ev["description"])
                    # S5: Weekday Cycle never on Sundays, Solemnities, Feasts, or All Souls
                    if any(
                        tok in ev["description"]
                        for tok in (
                            "Rank: Sunday (",
                            "Rank: Solemnity (",
                            "Rank: Feast (",
                            "Rank: Feast of the Lord (",
                            "Rank: Commemoration of All the Faithful Departed (",
                        )
                    ):
                        self.assertNotIn("Weekday Cycle", ev["description"], f"{label} {ev['date']}")
                    if ev["subjects"]:
                        self.assertRegex(ev["description"], r"About the (Saint|Saints|Feast):")
                    # S3 / S-16: no same-day duplicate meditation
                    day_set = seen_meds_on_day.setdefault(ev["date"], set())
                    self.assertNotIn(
                        ev["meditation_id"],
                        day_set,
                        f"{label} same-day meditation repeat on {ev['date']}: {ev['meditation_id']}",
                    )
                    day_set.add(ev["meditation_id"])
                    # Zero consecutive-day primary meditation repeats (including Dec 31 -> Jan 1)
                    if ev["role"] == "primary":
                        if prev_primary_med is not None:
                            self.assertNotEqual(
                                ev["meditation_id"],
                                prev_primary_med,
                                f"{label} consecutive meditation repeat on {ev['date']}: {prev_primary_med}",
                            )
                        prev_primary_med = ev["meditation_id"]

    def test_single_year_matches_multi_year_deterministically(self) -> None:
        # S1: single-year derivation must match multi-year slice byte-for-byte
        for prof_id, multi in (
            ("roman-1962", self.r62_years),
            ("postconciliar-universal", self.pc_univ_years),
            ("postconciliar-sunday-transfers", self.pc_sun_years),
        ):
            _, single = ics.resolve_span_events(ics.PROFILES_BY_ID[prof_id], 2036, 2036, repo_root=ROOT)
            self.assertEqual(single[2036], multi[2036], f"{prof_id} 2036 single vs multi mismatch")

    def test_1962_rubrics_commemorations_implied_borrowed_and_transfers(self) -> None:
        # 2026-03-04: Lent Wed + 2 commemorations (St. Casimir, St. Lucius I)
        evs = self._events_on(self.r62_years, "2026-03-04")
        self.assertEqual(len(evs), 3)
        self.assertEqual(evs[0]["role"], "primary")
        self.assertIn("Lent", evs[0]["summary"])
        sec_summaries = [e["summary"] for e in evs[1:]]
        self.assertTrue(any("Casimir" in s for s in sec_summaries))
        self.assertTrue(any("Lucius" in s for s in sec_summaries))

        # B3: privileged implied commemorations (Advent early, Advent late, Christmas octave)
        evs_and = self._events_on(self.r62_years, "2026-11-30")
        self.assertTrue(any("Commemoration: Feria of Advent" == e["summary"] for e in evs_and))
        evs_tho = self._events_on(self.r62_years, "2026-12-21")
        self.assertTrue(any("Commemoration: Greater Feria of Advent" == e["summary"] for e in evs_tho))
        evs_ste = self._events_on(self.r62_years, "2026-12-26")
        self.assertTrue(any("Commemoration: Octave of the Nativity of the Lord" == e["summary"] for e in evs_ste))

        # S2 & M2: massChoices (Passion Friday Seven Sorrows & Saturday Carmel) + capitalized title
        evs_pf = self._events_on(self.r62_years, "2026-03-27")
        sorrows = [e for e in evs_pf if "Seven Sorrows" in e["summary"]]
        self.assertEqual(len(sorrows), 1)
        self.assertTrue(sorrows[0]["summary"].startswith("Commemoration: The Seven Sorrows"))
        self.assertIn("separate festive Mass may be permitted locally", sorrows[0]["description"])
        evs_car = self._events_on(self.r62_years, "2033-07-16")
        carmel = [e for e in evs_car if "Mount Carmel" in e["summary"]]
        self.assertEqual(len(carmel), 1)
        self.assertIn("separate festive Mass may be permitted locally", carmel[0]["description"])

        # S7 / B-06: borrowed-Mass ferias carry clean English titles and accurate RGMR 299 note
        evs_jan2 = self._events_on(self.r62_years, "2026-01-02")
        self.assertNotIn("Octava Nativitatis Domini", evs_jan2[0]["summary"])
        self.assertNotIn("preceding Sunday", evs_jan2[0]["description"])
        evs_jan7 = self._events_on(self.r62_years, "2026-01-07")
        self.assertNotIn("In Epiphania Domini", evs_jan7[0]["summary"])
        self.assertNotIn("preceding Sunday", evs_jan7[0]["description"])
        evs_asc = self._events_on(self.r62_years, "2026-05-21")
        self.assertIn("Ascension", evs_asc[0]["summary"])
        self.assertNotIn("preceding Sunday", evs_asc[0]["description"])

        # S8: April 25 Greater Litanies commemoration carries subject blurb and distinct meditation
        evs_mk = self._events_on(self.r62_years, "2026-04-25")
        self.assertEqual(evs_mk[0]["summary"], "Saint Mark, Evangelist")
        gl = [e for e in evs_mk if e["summary"] == "Commemoration: Greater Litanies"]
        self.assertEqual(len(gl), 1)
        self.assertIn("About the Feast:", gl[0]["description"])

        # 2026-06-30: Comm. of St. Paul + attached St. Peter
        evs_pp = self._events_on(self.r62_years, "2026-06-30")
        self.assertEqual(len(evs_pp), 2)
        self.assertIn("Attached Commemoration:", evs_pp[1]["summary"])
        self.assertIn("no. 110", evs_pp[1]["description"])

        # 2026-08-01: Saturday Mass of Our Lady + Commemoration of Holy Maccabees (plural About the Saints)
        evs_sat = self._events_on(self.r62_years, "2026-08-01")
        self.assertEqual(len(evs_sat), 2)
        self.assertIn("Our Lady on Saturday", evs_sat[0]["summary"])
        self.assertIn("Maccabees", evs_sat[1]["summary"])
        self.assertIn("About the Saints:", evs_sat[1]["description"])

        # 2027-03-25 Holy Thursday (Chrism Mass additional + Annunciation transferred to 2027-04-05)
        evs_ht = self._events_on(self.r62_years, "2027-03-25")
        self.assertTrue(any("Chrism Mass" in e["summary"] and e["role"] == "secondary" for e in evs_ht))
        self.assertIn("2027-04-05", evs_ht[0]["description"])
        evs_ann = self._events_on(self.r62_years, "2027-04-05")
        self.assertIn("Annunciation", evs_ann[0]["summary"])

        # 2028 leap year: St. Matthias shifts from Feb 24 to Feb 25
        self.assertNotIn("Matthias", self._events_on(self.r62_years, "2028-02-24")[0]["summary"])
        self.assertIn("Matthias", self._events_on(self.r62_years, "2028-02-25")[0]["summary"])

        # 2033-06-24 Sacred Heart transfers Nativity of St. John the Baptist forward to Jun 25
        self.assertIn("Sacred Heart", self._events_on(self.r62_years, "2033-06-24")[0]["summary"])
        self.assertIn("John the Baptist", self._events_on(self.r62_years, "2033-06-25")[0]["summary"])

    def test_postconciliar_rubrics_colliding_memorials_ranks_and_territories(self) -> None:
        # B2: 2026-06-13 Immaculate Heart + St. Anthony colliding obligatory memorials
        evs_ih = self._events_on(self.pc_univ_years, "2026-06-13")
        self.assertEqual(len(evs_ih), 3)
        self.assertEqual(evs_ih[0]["role"], "primary")
        self.assertIn("Saturday of the Tenth Week in Ordinary Time", evs_ih[0]["summary"])
        self.assertIn("Rank: Weekday (Primary)", evs_ih[0]["description"])
        self.assertIn("2671/98/L", evs_ih[0]["description"])
        sec_titles = [e["summary"] for e in evs_ih[1:]]
        self.assertTrue(any("Immaculate Heart" in s and s.startswith("Optional Memorial:") for s in sec_titles))
        self.assertTrue(any("Anthony of Padua" in s and s.startswith("Optional Memorial:") for s in sec_titles))

        # S4: Ash Wednesday & Holy Monday retain Privileged Weekday rank; Christmas is Solemnity
        self.assertIn("Rank: Privileged Weekday (Primary)", self._events_on(self.pc_univ_years, "2026-02-18")[0]["description"])
        self.assertIn("Rank: Privileged Weekday (Primary)", self._events_on(self.pc_univ_years, "2026-03-30")[0]["description"])
        self.assertIn("Rank: Solemnity (Primary)", self._events_on(self.pc_univ_years, "2026-12-25")[0]["description"])
        self.assertIn("Rank: Sunday (Primary)", self._events_on(self.pc_univ_years, "2026-03-29")[0]["description"])

        # S6: Jan 5/7 post-Epiphany weekday titles normalized per territory
        self.assertEqual(
            self._events_on(self.pc_sun_years, "2026-01-05")[0]["summary"],
            "Monday after the Epiphany",
        )
        self.assertEqual(
            self._events_on(self.pc_univ_years, "2026-01-07")[0]["summary"],
            "7 January (Weekday after the Epiphany)",
        )

        # 2026-01-20: Weekday primary + Fabian and Sebastian as separate secondary VEVENTs
        evs = self._events_on(self.pc_univ_years, "2026-01-20")
        self.assertEqual(len(evs), 3)
        self.assertIn("Rank: Weekday (Primary)", evs[0]["description"])
        self.assertIn("Weekday Cycle II", evs[0]["description"])
        sec_summaries = [e["summary"] for e in evs[1:]]
        self.assertTrue(any("Optional Memorial:" in s and "Fabian" in s for s in sec_summaries))
        self.assertTrue(any("Optional Memorial:" in s and "Sebastian" in s for s in sec_summaries))

        # 2026-05-14: Ascension Thursday (universal) vs St. Matthias (sunday-transfers)
        self.assertIn("Ascension", self._events_on(self.pc_univ_years, "2026-05-14")[0]["summary"])
        self.assertIn("Matthias", self._events_on(self.pc_sun_years, "2026-05-14")[0]["summary"])
        self.assertIn("Ascension", self._events_on(self.pc_sun_years, "2026-05-17")[0]["summary"])

        # 2033-06-24 Sacred Heart anticipates Nativity of St. John the Baptist backward to Jun 23
        self.assertIn("John the Baptist", self._events_on(self.pc_univ_years, "2033-06-23")[0]["summary"])
        self.assertIn("Sacred Heart", self._events_on(self.pc_univ_years, "2033-06-24")[0]["summary"])

    def test_spanish_parity_and_citations_for_every_event(self) -> None:
        source = ics.load_companions(ROOT, "es-US")
        english = {
            "roman-1962": self.r62_years,
            "postconciliar-universal": self.pc_univ_years,
            "postconciliar-sunday-transfers": self.pc_sun_years,
        }
        uids = set()
        for profile in ics.profiles_for("es-US"):
            meta, years = ics.resolve_span_events(profile, 2026, 2036, repo_root=ROOT)
            previous = None
            for year, events in years.items():
                url = f"{ics.SITE_ORIGIN}/es/liturgy/calendars/{profile.id}-{year}.ics"
                raw = ics.render_ics_bytes(
                    meta=meta, profile=profile, span_label=str(year), events=events, source_url=url
                )
                self.assertLess(len(raw), 1_000_000, url)
                lines = _unfold_ics(raw)
                self.assertIn("URL:" + url, lines)
                self.assertIn("REFRESH-INTERVAL;VALUE=DURATION:P1D", lines)
                self.assertEqual(lines.count("BEGIN:VEVENT"), len(events))
                daily = set()
                for en, es in zip(english[profile.id][year], events, strict=True):
                    for key in ("date", "role", "key", "subjects"):
                        self.assertEqual(en[key], es[key])
                    self.assertTrue(es["uid"].startswith("es-" + profile.id + "-"))
                    self.assertNotIn(es["uid"], uids)
                    uids.add(es["uid"])
                    self.assertEqual(es["url"], en["url"] + "&bible=torres-amat&orations=es&ordinary-lang=es")
                    self.assertEqual(es["categories"], ics.es.CATEGORIES[en["categories"]])
                    body = es["description"]
                    self.assertTrue(body.startswith("Grado: "))
                    self.assertIn("Liturgia del día: " + es["url"], body)
                    self.assertNotRegex(body, r"Rank:|Season:|Today's Mass:|Meditation:|About the (Saint|Feast)")
                    mid = es["meditation_id"]
                    self.assertNotIn((es["date"], mid), daily)
                    daily.add((es["date"], mid))
                    if es["role"] == "primary":
                        self.assertNotEqual(previous, mid, es["date"])
                        previous = mid
                    passage = source["meditations"][mid]
                    self.assertIn(
                        f"Meditación:\n{passage['text'].strip()}\n— {passage['author']}, {passage['work']}, "
                        f"{passage['locus']} ({passage['edition']}, dominio público)", body
                    )
            if profile.id == "postconciliar-sunday-transfers":
                self.assertIn("Ascensión", self._events_on(years, "2026-05-17")[0]["summary"])
                self.assertIn("Bautismo", self._events_on(years, "2029-01-08")[0]["summary"])
                self.assertEqual("Lunes después de la Epifanía", self._events_on(years, "2026-01-05")[0]["summary"])
            if profile.id == "postconciliar-universal":
                self.assertIn("Ascensión", self._events_on(years, "2026-05-14")[0]["summary"])
                self.assertIn("Juan Bautista", self._events_on(years, "2033-06-23")[0]["summary"])
                jan20 = self._events_on(years, "2026-01-20")
                self.assertIn("Leccionario: Año A, ciclo ferial II", jan20[0]["description"])
                self.assertIn("Memoria libre: San Fabián", jan20[1]["summary"])
                self.assertIn("Memoria libre: San Sebastián", jan20[2]["summary"])

    def test_rfc5545_serialization_determinism_and_yearly_size_under_1mb(self) -> None:
        routes = ics.site_calendar_routes()
        self.assertCountEqual(routes, [
            f"{prefix}liturgy/calendars/{pid}-{year}.ics"
            for prefix in ("", "es/") for pid in ics.PROFILES_BY_ID for year in range(2026, 2037)
        ])
        # S12: verify every single-year .ics file stays under Google Calendar's 1 MB limit and carries live refresh headers
        for prof_id, meta, years in (
            ("roman-1962", self.r62_meta, self.r62_years),
            ("postconciliar-universal", self.pc_univ_meta, self.pc_univ_years),
            ("postconciliar-sunday-transfers", self.pc_sun_meta, self.pc_sun_years),
        ):
            prof = ics.PROFILES_BY_ID[prof_id]
            for y in range(2026, 2037):
                src_url = f"{ics.SITE_ORIGIN}/liturgy/calendars/{prof_id}-{y}.ics"
                raw = ics.render_ics_bytes(
                    meta=meta, profile=prof, span_label=str(y), events=years[y], source_url=src_url
                )
                self.assertLess(len(raw), 1_000_000, f"{prof_id}-{y}.ics exceeds 1 MB ({len(raw)} bytes)")
                if y == 2027 and prof_id == "roman-1962":
                    raw2 = ics.render_ics_bytes(
                        meta=meta, profile=prof, span_label=str(y), events=years[y], source_url=src_url
                    )
                    self.assertEqual(raw, raw2)
                    unfolded = _unfold_ics(raw)
                    self.assertEqual(unfolded[0], "BEGIN:VCALENDAR")
                    self.assertEqual(unfolded[-1], "END:VCALENDAR")
                    self.assertIn("REFRESH-INTERVAL;VALUE=DURATION:P1D", unfolded)
                    self.assertIn("X-PUBLISHED-TTL:PT24H", unfolded)
                    self.assertIn(f"URL:{src_url}", unfolded)
                    uids = [line[4:] for line in unfolded if line.startswith("UID:")]
                    self.assertEqual(len(uids), len(years[y]))
                    self.assertEqual(len(uids), len(set(uids)), "duplicate UIDs in ICS")
                    starts = [line.split(":", 1)[1] for line in unfolded if line.startswith("DTSTART;VALUE=DATE:")]
                    ends = [line.split(":", 1)[1] for line in unfolded if line.startswith("DTEND;VALUE=DATE:")]
                    self.assertEqual(len(starts), len(ends))
                    for s, e in zip(starts, ends):
                        ds = date(int(s[:4]), int(s[4:6]), int(s[6:8]))
                        de = date(int(e[:4]), int(e[4:6]), int(e[6:8]))
                        self.assertEqual(de, ds + timedelta(days=1))


class CalendarIcsCliTests(unittest.TestCase):
    def test_cli_day_generate_conflicts_and_plain_ascii(self) -> None:
        # S11: conflicting --profile and --calendar must fail closed with exit code 2
        bad = subprocess.run(
            [str(ROOT / "tools/calendar-ics"), "day", "--date", "2026-12-08", "--profile", "roman-1962", "--calendar", "postconciliar"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(bad.returncode, 2)

        # M7: --plain must emit pure ASCII even on accented saint names (e.g. St. Thérèse Oct 1)
        plain = subprocess.run(
            [str(ROOT / "tools/calendar-ics"), "day", "--date", "2026-10-01", "--profile", "postconciliar-universal", "--plain"],
            capture_output=True, text=True, check=True,
        )
        self.assertTrue(plain.stdout.isascii(), f"non-ASCII in --plain output: {plain.stdout!r}")

        proc = subprocess.run(
            [str(ROOT / "tools/calendar-ics"), "day", "--date", "2026-12-08", "--profile", "roman-1962", "--json"],
            capture_output=True, text=True, check=True,
        )
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["status"], "ok")
        self.assertEqual(payload["date"], "2026-12-08")
        self.assertIn("Immaculate Conception", payload["calendars"][0]["events"][0]["summary"])

        with tempfile.TemporaryDirectory() as tmp:
            gen = subprocess.run(
                [
                    str(ROOT / "tools/calendar-ics"),
                    "generate",
                    "--profile", "postconciliar-universal",
                    "--first", "2027",
                    "--last", "2028",
                    "--out", tmp,
                    "--json",
                ],
                capture_output=True, text=True, check=True,
            )
            gdata = json.loads(gen.stdout)
            self.assertEqual(gdata["files_written"], 3)
            for fname in (
                "postconciliar-universal-2027.ics",
                "postconciliar-universal-2028.ics",
                "postconciliar-universal-2027-2028.ics",
            ):
                p = Path(tmp) / fname
                self.assertTrue(p.is_file())
                _unfold_ics(p.read_bytes())

            # S11: --no-combined skips the combined file cleanly
            tmp2 = Path(tmp) / "no-comb"
            gen2 = subprocess.run(
                [
                    str(ROOT / "tools/calendar-ics"),
                    "generate",
                    "--profile", "roman-1962",
                    "--first", "2027",
                    "--last", "2028",
                    "--no-combined",
                    "--out", str(tmp2),
                    "--json",
                ],
                capture_output=True, text=True, check=True,
            )
            self.assertEqual(json.loads(gen2.stdout)["files_written"], 2)


if __name__ == "__main__":
    unittest.main()
