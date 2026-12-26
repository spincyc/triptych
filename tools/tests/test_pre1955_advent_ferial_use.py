"""Pre-1955 Advent chant use belongs to the witnessed Mass and selected office."""
import copy
import subprocess
import sys
import unittest
from pathlib import Path

from tools.tests._product_data import browser_data_root

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _calendars as C

EDITION = "roman-pre-1955"
FACT = "roman-pre-1955-advent-sunday-alleluia-use"
CALENDARS = ROOT / "src/sources/calendars"


class Pre1955AdventUse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.recension = C.load_document(CALENDARS, EDITION, effective=False)
        cls.base = C.load_document(CALENDARS, "roman-1962")

    def test_four_attested_conditions_keep_the_original_wording_owner(self):
        document = C._apply_departures(self.recension, self.base, "roman-1962")
        masses = C.mass_index(document)
        base = C.mass_index(self.base)
        anchors = []
        for mass in masses.values():
            for row in mass.get("propers") or []:
                condition = (row.get("ordinary_disposition") or {}).get("when") or {}
                if condition.get("fact") != FACT:
                    continue
                self.assertEqual(condition["in"], ["chant-present"])
                coordinate = row.appointment_identity
                self.assertEqual(coordinate, {"mass": mass["key"], "form_id": "main",
                                              "proper": "Alleluia", "occurrence": 1})
                self.assertIsNone(row.appointment_applicability)
                self.assertEqual(mass[C.RECENSION]["text_from"], "roman-1962")
                self.assertIs(row.source_proper, base[mass["key"]]["propers"][4])
                anchors.append(mass["key"])
        self.assertEqual(sorted(anchors), [f"advent-{i}" for i in range(1, 5)])
        vigil_fact = "roman-pre-1955-nativity-vigil-alleluia-use"
        direct = {item["disposition"]["when"]["fact"] for item in document["attested_proper_conditions"]}
        self.assertEqual(direct, {FACT, vigil_fact, "roman-pre-1955-march-joseph-chant-regime"})
        self.assertTrue(direct.issubset(document["proper_appointment_facts"]))
        vigil = masses["vigil-nativity-lord"]["propers"][4]
        self.assertEqual(vigil["ordinary_disposition"]["when"], {"fact": vigil_fact, "in": ["chant-present"]})
        self.assertIs(vigil.source_proper, base["vigil-nativity-lord"]["propers"][4])
        recension = copy.deepcopy(self.recension)
        recension.pop("stated_proper_rules")
        document = C._apply_departures(recension, self.base, "roman-1962")
        reference = C.mass_index(document)["commune-summorum-pontificum"]
        self.assertTrue(any(getattr(p, "appointment_applicability", None) for p in reference["propers"]))

    def test_joseph_binds_the_printed_verses_and_both_alternative_identities(self):
        key = "s-ioseph-sponsi-beatae-mariae-virginis"
        expected = {"Gradual": "outside-paschal", "Tract": "outside-paschal",
                    "Alleluia (Tempore paschali)": "paschal"}
        effective = C._apply_departures(self.recension, self.base, "roman-1962")
        for row in C.mass_index(effective)[key]["propers"]:
            if row["name"] in expected:
                self.assertEqual(row["ordinary_disposition"]["when"],
                                 {"fact": "roman-pre-1955-march-joseph-chant-regime", "in": [expected[row["name"]]]})
                self.assertIsNone(row.appointment_applicability)
        for field, value in (("verses", ["Psalms 111:1-2"]), ("option", "paschal")):
            with self.subTest(field=field):
                recension = copy.deepcopy(self.recension)
                tract = next(row for row in recension["attested_proper_conditions"]
                             if row["appointment"]["mass"] == key and row["appointment"]["proper"] == "Tract")
                (tract if field == "verses" else tract["disposition"])[field] = value
                with self.assertRaisesRegex(ValueError, "does not match"):
                    C._apply_departures(recension, self.base, "roman-1962")

    def test_another_source_row_or_predicate_cannot_release_a_foreign_condition(self):
        for key, replacement in (
            ("incipit", "different opening"),
            ("appointment", {"mass": "advent-2", "form_id": "main", "proper": "Alleluia", "occurrence": 1}),
            ("source_when", {"fact": "different-regime", "in": ["chant-present"]}),
        ):
            with self.subTest(key=key):
                target = copy.deepcopy(self.recension)
                target["attested_proper_conditions"][0][key] = replacement
                with self.assertRaisesRegex(ValueError, "checked source condition"):
                    C._apply_departures(target, self.base, "roman-1962")
        target = copy.deepcopy(self.recension)
        target["attested_proper_conditions"][0]["disposition"]["when"]["fact"] = "roman-1962-advent-sunday-alleluia-use"
        with self.assertRaisesRegex(ValueError, "target-owned fact"):
            C._apply_departures(target, self.base, "roman-1962")

    def test_explicitly_unguarded_resident_row_cannot_consume_an_existing_rule(self):
        target = copy.deepcopy(self.recension)
        target["attested_proper_conditions"][0]["source_when"] = None
        with self.assertRaisesRegex(ValueError, "checked source condition"):
            C._apply_departures(target, self.base, "roman-1962")

    def test_dated_sunday_ferial_reuse_and_other_offices(self):
        subprocess.run(["node", str(ROOT / "tools/tests/pre1955_advent_ferial_use.cjs"),
                        str(browser_data_root())], cwd=ROOT, check=True)


if __name__ == "__main__":
    unittest.main()
