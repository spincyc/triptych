"""A Mass with a Gospel says what stands before it, or why it cannot."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _calendars  # noqa: E402

BEFORE = ("Gospel Acclamation", "Verse Before the Gospel")
COMPOSED = """
advent-1-tuesday advent-1-wednesday advent-1-friday advent-2-monday advent-2-tuesday advent-2-wednesday
advent-2-friday advent-3-tuesday advent-3-friday advent-december-17 advent-december-18 advent-december-19
advent-december-20 advent-december-21 advent-december-22 advent-december-23 advent-december-24
christmas-january-5 christmas-december-30 ot-3-wednesday ot-16-wednesday ot-17-tuesday
blessed-virgin-mary-mother-church exaltation-holy-cross nativity-blessed-virgin-mary our-lady-sorrows
saint-mary-magdalene saint-matthew-apostle-evangelist saints-simon-jude-apostles
dedication-basilicas-saints-peter-paul-apostles saint-john-apostle-evangelist holy-innocents-martyrs
""".split()


class AcclamationSlots(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        document = _calendars.read_yaml(ROOT / "src/sources/calendars/postconciliar/propers.yaml")
        cls.masses = {mass["key"]: mass for body in document["sections"].values() for mass in body.get("masses") or []}

    def test_the_slot_stands_before_the_gospel_with_its_reason(self) -> None:
        self.assertEqual(len(COMPOSED), 32)
        for key in COMPOSED:
            with self.subTest(mass=key):
                propers = self.masses[key]["propers"]
                names = [proper["name"] for proper in propers]
                self.assertEqual(names.count("Gospel Acclamation"), 1)
                slot = propers[names.index("Gospel Acclamation")]
                self.assertEqual(names[names.index("Gospel Acclamation") + 1], "Gospel")
                self.assertEqual(slot["source"], "composed")
                self.assertNotIn("verses", slot)
                self.assertEqual(slot["text_status"]["state"], "unavailable")
                self.assertTrue(slot["text_status"]["reasons"])

    def test_no_mass_has_a_gospel_with_nothing_before_it(self) -> None:
        silent = [
            key for key, mass in self.masses.items()
            if (names := [str(proper["name"]) for proper in mass.get("propers") or []])
            and "Gospel" in names and not any(name.startswith(BEFORE) for name in names)
        ]
        # At the Vigil the solemn Alleluia is sung with Psalm 118, which has its own slot.
        self.assertEqual(silent, ["easter-vigil"])


if __name__ == "__main__":
    unittest.main()
