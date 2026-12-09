"""In 1962, 24 December is the Vigil of the Nativity and never a feria.

RG 30 a (AAS 52 (1960) p. 601, passage
passage.holy-see.acta-apostolicae-sedis.volume-52-1960.rubricae-generales-n-30)
makes that vigil one of the first class, preferred to any feast and taking the
place of the Fourth Sunday of Advent. The ferial-formulary block therefore stops
at 23 December, and a 24 December that pointed a feria at the Fourth Sunday was
the defect this guards.
"""

from datetime import date
from importlib.machinery import SourceFileLoader
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
days = SourceFileLoader("calendar_days_nativity_vigil", str(ROOT / "tools/calendar-days")).load_module()

VIGIL = "vigil-nativity-lord"


def day(stamp: str, calendar: str) -> dict:
    payload = days.run_day(SimpleNamespace(date=stamp, root=str(days.DEFAULT_ROOT), calendar=calendar))
    row, = payload["days"]
    return row


class NativityVigilIsNeverAFeria(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = days.load_calendar(days.DEFAULT_ROOT, "roman-1962")

    def test_no_year_points_24_december_at_a_sunday_and_23_december_still_borrows(self):
        for ending in range(days.FIRST_YEAR, days.LAST_YEAR + 1):
            for target in ("roman-1962", "roman-pre-1955"):
                year = days.build_1962(ending, self.index["keys"], target)
                vigil, eve = date(ending - 1, 12, 24), date(ending - 1, 12, 23)
                with self.subTest(ending=ending, calendar=target):
                    self.assertNotIn(vigil, year.ferial)
                    if eve.weekday() != 6 and not year.has_own_temporal_mass(eve):
                        keys = [entry["key"] for entry in year.ferial[eve]]
                        self.assertIn(keys, (["advent-3"], ["advent-4"]))

    def test_weekday_vigil_carries_the_vigil_and_no_ferial_formulary(self):
        for stamp in ("2026-12-24", "2027-12-24"):
            for calendar in ("roman-1962", "roman-pre-1955"):
                with self.subTest(stamp=stamp, calendar=calendar):
                    row = day(stamp, calendar)
                    self.assertEqual(row["season"], "advent")
                    self.assertIn(VIGIL, [entry["key"] for entry in row["candidates"]])
                    self.assertEqual(row["ferial_formulary"], [])

    def test_sunday_vigil_is_unchanged(self):
        # 2028-12-24 is a Sunday. A Sunday was never a feria, and the two
        # candidates stand unranked because the guidance states no precedence.
        row = day("2028-12-24", "roman-1962")
        self.assertEqual([entry["key"] for entry in row["candidates"]], ["advent-4", VIGIL])
        self.assertFalse(row["ranked"])
        self.assertEqual(row["ferial_formulary"], [])

    def test_postconciliar_still_emits_no_ferial_formulary(self):
        row = day("2026-12-24", "postconciliar")
        self.assertEqual([entry["key"] for entry in row["candidates"]], ["advent-december-24"])
        self.assertEqual(row["ferial_formulary"], [])

    def test_check_refuses_a_window_that_reaches_the_vigil(self):
        self.assertEqual(days.check_ferial(self.index["keys"]), [])
        unbounded = tuple(
            ("advent", None, None) if name == "advent" else (name, start, end)
            for name, start, end in days.FERIAL_SEASONS_1962
        )
        with patch.object(days, "FERIAL_SEASONS_1962", unbounded):
            problems = days.check_ferial(self.index["keys"])
        self.assertIn(
            "2027: 2026-12-24 is the Vigil of the Nativity under RG 30 a, never a feria, "
            "and it carries a ferial formulary",
            problems,
        )
        too_narrow = tuple(
            ("advent", None, (12, 22)) if name == "advent" else (name, start, end)
            for name, start, end in days.FERIAL_SEASONS_1962
        )
        with patch.object(days, "FERIAL_SEASONS_1962", too_narrow):
            problems = days.check_ferial(self.index["keys"])
        self.assertIn("2027: 2026-12-23 is a feria of Advent and carries no ferial formulary", problems)


if __name__ == "__main__":
    unittest.main()
