"""A transferred Epiphany reads one Monday's season otherwise, and says so.

Where the Epiphany is kept on a Sunday falling on 7 or 8 January, the Baptism
of the Lord is kept on the Monday after it (General Introduction to the
Lectionary 104.1), and Christmas Time runs to the Baptism inclusive; Ordinary
Time begins on the Tuesday. The tool keeps its seasons and weeks on the 6
January basis, so `day` used to head that Monday "ordinary-time week 1" under
both options. It now states the transferred option's reading beside the 6
January one, on exactly that Monday and nowhere else, and keeps the existing
`season` and `week` for the consumers that read them.
"""

import contextlib
from datetime import date
from importlib.machinery import SourceFileLoader
import io
from pathlib import Path
import subprocess
from types import SimpleNamespace
import unittest

ROOT = Path(__file__).resolve().parents[2]
days = SourceFileLoader("calendar_days_season_otherwise", str(ROOT / "tools/calendar-days")).load_module()

MOVED = days.TERRITORIAL_OPTIONS["epiphany"][1]
OTHERWISE = {"season": "christmas", "territorial": MOVED, "week": None}


class Everything(set):
    def __contains__(self, item: object) -> bool:
        return True


def day(stamp: str, calendar: str = "postconciliar") -> dict:
    return days.run_day(SimpleNamespace(date=stamp, root=str(days.DEFAULT_ROOT), calendar=calendar))


class SeasonUnderEachEpiphanyOption(unittest.TestCase):
    def test_exactly_the_transferred_baptism_monday_differs_in_every_year(self):
        differing = []
        for ending in range(days.FIRST_YEAR, days.LAST_YEAR + 1):
            year = days.build_postconciliar(ending, Everything())
            moved = date.fromisoformat(year.facts["baptism_of_the_lord"])
            fixed = date.fromisoformat(year.facts["baptism_of_the_lord_january_6_form"])
            with self.subTest(ending=ending):
                if moved == fixed:
                    self.assertEqual(year.seasons_otherwise, {})
                    continue
                differing.append(ending)
                self.assertEqual(moved.weekday(), 0)
                self.assertEqual(year.seasons_otherwise, {moved: OTHERWISE})
                # The 6 January reading every consumer already reads is kept.
                self.assertEqual(year.season_of(moved), "ordinary-time")
                self.assertEqual(year.weeks[moved], 1)
        # The guidance's own count: the Epiphany Sunday falls on 7 or 8 January
        # in 29 of the 101 years of the span.
        self.assertEqual(len(differing), 29)
        self.assertIn(2023, differing)
        self.assertIn(2034, differing)
        self.assertNotIn(2028, differing)

    def test_day_states_both_readings_only_where_they_differ(self):
        for stamp in ("2023-01-09", "2034-01-09"):
            with self.subTest(stamp=stamp):
                row, = day(stamp)["days"]
                self.assertEqual((row["season"], row["week"]), ("ordinary-time", 1))
                self.assertEqual(row["season_otherwise"], OTHERWISE)
                tags = {entry["key"]: entry.get("territorial") for entry in row["candidates"]}
                self.assertEqual(tags["baptism-of-the-lord"], MOVED)
        for stamp in ("2023-01-08", "2023-01-10", "2034-01-08", "2028-01-09", "2028-01-10"):
            with self.subTest(stamp=stamp):
                row, = day(stamp)["days"]
                self.assertNotIn("season_otherwise", row)
        for calendar in ("roman-1962", "roman-pre-1955"):
            with self.subTest(calendar=calendar):
                row, = day("2023-01-09", calendar)["days"]
                self.assertNotIn("season_otherwise", row)

    def test_text_view_names_the_other_reading(self):
        payload = day("2023-01-09")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            days.render(payload, SimpleNamespace(json=False, format="text", root=str(days.DEFAULT_ROOT)))
        self.assertIn(
            ": ordinary-time week 1 (christmas under epiphany-transferred-to-sunday), "
            "liturgical year 2023",
            out.getvalue(),
        )

    def test_year_document_states_the_other_reading_beside_the_seasons(self):
        # `seasons` and `ordinary_time_weeks` stay on the 6 January basis. A
        # liturgical year whose Baptism moves to a Monday under the transferred
        # option gains `seasons_otherwise`, naming that Monday alone, so the
        # browser can derive it under that option in Christmas Time; no other
        # year gains a key.
        index = days.load_calendar(days.DEFAULT_ROOT, "postconciliar")
        built = days.build_years(index, [2023, 2024, 2028, 2029])
        days.with_fixed(index, [2023, 2028])
        base = {"anchors", "begins", "ends", "facts", "label", "lectionary",
                "ordinary_time_weeks", "seasons", "unresolved", "year"}
        expected = {2023: "2023-01-09", 2024: "2024-01-08", 2028: None, 2029: "2029-01-08"}
        for civil in (2023, 2028):
            document = days.year_document(index, civil, built)
            for summary in document["liturgical_years"]:
                monday = expected[summary["year"]]
                with self.subTest(civil=civil, year=summary["year"]):
                    if monday is None:
                        self.assertEqual(set(summary), base)
                        continue
                    self.assertEqual(set(summary), base | {"seasons_otherwise"})
                    self.assertEqual(
                        summary["seasons_otherwise"],
                        [dict(OTHERWISE, **{"from": monday, "to": monday})],
                    )


class ReaderDerivesEachOptionsSeason(unittest.TestCase):
    def test_each_branch_takes_its_own_options_season(self):
        from tools.tests._product_data import browser_data_root

        subprocess.run(
            ["node", str(ROOT / "tools/tests/transferred_baptism_season.cjs"),
             str(browser_data_root())],
            cwd=ROOT, check=True,
        )

if __name__ == "__main__":
    unittest.main()
