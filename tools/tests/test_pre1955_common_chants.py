"""Dated Common referrals in the Bonn conformed missal and their seasonal scope."""
from __future__ import annotations

import copy
from datetime import date
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
import subprocess
import sys
import unittest

from tools.tests._product_data import browser_data_root

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _calendars as calendars


def load_tool(name):
    loader = SourceFileLoader("test_pre1955_" + name.replace("-", "_"), str(ROOT / "tools" / name))
    spec = spec_from_loader(loader.name, loader)
    module = module_from_spec(spec)
    sys.modules[spec.name] = module
    loader.exec_module(module)
    return module


class DatedCommonChants(unittest.TestCase):
    source = ROOT / "src" / "sources" / "calendars"
    edition = "roman-pre-1955"
    native = "roman-pre-1955-common-chant-regime"
    january = "roman-pre-1955-january-martyr-chant-regime"

    @classmethod
    def setUpClass(cls):
        cls.raw = calendars.load_document(cls.source, cls.edition, effective=False)
        cls.base = calendars.load_document(cls.source, "roman-1962")
        cls.document = calendars.load_document(cls.source, cls.edition)
        cls.masses = calendars.mass_index(cls.document)
        cls.days = load_tool("calendar-days")

        # The dated referrals alone, before the older book's own rules for the Commons.
        referrals = copy.deepcopy(cls.raw)
        referrals.pop("stated_proper_rules")
        cls.referrals = calendars._apply_departures(referrals, cls.base, "roman-1962")
        cls.referral_masses = calendars.mass_index(cls.referrals)

    def entries(self, key, referrals_only=False):
        document, masses = ((self.referrals, self.referral_masses) if referrals_only
                            else (self.document, self.masses))
        entries, errors = calendars.resolve_propers(document, masses[key], masses=masses)
        self.assertEqual(errors, [])
        return {proper["name"]: (proper, donor) for _, proper, donor in entries}

    def test_verified_referrals_bind_the_native_appointments_to_the_actual_donor(self):
        commons = self.raw["attested_common_chants"]["commons"]
        self.assertEqual({key: len(group["referrals"]) for key, group in commons.items()}, {
            "commune-unius-martyris-1": 1, "commune-unius-martyris-2": 1,
            "commune-summorum-pontificum": 22, "commune-confessoris-pontificis-1": 7,
            "commune-confessoris-non-pontificis-1": 14, "commune-confessoris-non-pontificis-2": 5,
            "commune-abbatum": 9, "commune-virginum-3": 10, "commune-doctorum-pontificis": 7,
            "commune-doctorum-non-pontificis": 6,
        })
        links = load_tool("mass-propers").missal_witness_links(self.source, self.edition, self.document)
        for common, group in commons.items():
            common_urls = {row["url"] for row in links[common, "main"]}
            for key, referral in group["referrals"].items():
                with self.subTest(common=common, mass=key):
                    self.assertEqual(self.masses[key]["date"], referral["date"])
                    urls = {row["url"] for row in links[key, "main"]}
                    self.assertTrue(any(url.endswith(f"#page={referral['page']}") for url in urls))
                    self.assertTrue(common_urls & urls)
                    entries = self.entries(key)
                    for role, evidence in group["verses"].items():
                        proper, donor = entries[role]
                        self.assertEqual((donor["mass"], donor["proper"]), (group.get("wording_owners", {}).get(role, common), role))
                        self.assertEqual(proper.appointment_identity,
                                         {"mass": common, "proper": role, "form_id": "main", "occurrence": 1})
                        rule = proper["ordinary_disposition"]
                        self.assertEqual(rule["when"]["fact"], group.get("fact", self.native))
                        self.assertIn(str(referral["page"]), rule["basis"])
                        self.assertFalse(getattr(proper, "appointment_applicability", None))
                        self.assertTrue(calendars._common_chant_evidence(proper.source_proper, evidence))
                        self.assertEqual(proper.get("text"), proper.source_proper.get("text"))
                        self.assertEqual(proper.get("verses"), proper.source_proper.get("verses"))
                    if group.get("fact") == self.january:
                        self.assertTrue(self.entries(key, True)["Epistle"][0].appointment_applicability)
                        self.assertFalse(getattr(entries["Epistle"][0], "appointment_applicability", None))

    def test_nonbishop_doctors_require_the_specific_terminal_paschaltide_referral(self):
        family = "commune-doctorum-non-pontificis"
        role = "Alleluia (Tempore paschali)"
        altered = copy.deepcopy(self.raw)
        altered["attested_common_chants"]["commons"][family]["wording_owners"][role] = "commune-summorum-pontificum"
        with self.assertRaisesRegex(ValueError, "wording referral"):
            calendars._apply_departures(altered, self.base, "roman-1962")
        anthony = "s-antonii-padua-confessoris-ecclesiae-doctoris"
        links = load_tool("mass-propers").missal_witness_links(self.source, self.edition, self.document)
        self.assertTrue(any("AAS-38-1946-ocr.pdf#page=291" in row["url"] for row in links[anthony, "main"]))
        self.assertTrue(any("Os justi" in row["locus"] for row in links[anthony, "main"]
                            if row["url"].endswith("#page=744")))

    def test_dated_referrals_alone_do_not_give_another_mass_the_seasonal_rule(self):
        for key in ["commune-summorum-pontificum", "s-damasi-i-papae-confessoris"]:
            with self.subTest(mass=key):
                proper, _ = self.entries(key, True)["Alleluia"]
                self.assertTrue(proper.appointment_applicability)
                self.assertNotIn("when", proper.get("ordinary_disposition", {}))
        facts = self.document["proper_appointment_facts"]
        self.assertIsNone(facts[self.native]["season_values"]["triduum"])
        self.assertIsNone(facts[self.january]["season_values"]["paschaltide"])

    def test_changed_referral_condition_range_or_composed_words_cannot_gain_authority(self):
        family = "commune-unius-martyris-2"
        receiver = "comm-s-telesphori-papae-martyris"
        for change in ["date", "source condition", "verse", "composed words"]:
            with self.subTest(change=change):
                raw = copy.deepcopy(self.raw)
                base = self.base
                common = raw["attested_common_chants"]["commons"][family]
                if change == "date":
                    common["referrals"][receiver]["date"] = "01-06"
                elif change == "source condition":
                    raw["attested_common_chants"]["roles"]["Alleluia"] = ["tract"]
                else:
                    base = copy.deepcopy(self.base)
                    resident = calendars.mass_index(base)[family]["propers"]
                    if change == "verse":
                        gradual = next(p for p in resident if p["name"] == "Gradual")
                        gradual["verses"][0]["ranges"][0]["begin"]["verse"] += 1
                    else:
                        next(p for p in resident if p["name"] == "Alleluia")["text"] += " adulteratum"
                with self.assertRaisesRegex(ValueError, "attested_common_chants"):
                    calendars._apply_departures(raw, base, "roman-1962")

    def test_dated_and_standalone_reader_executes_only_the_native_seasonal_branches(self):
        subprocess.run(["node", str(ROOT / "tools/tests/pre1955_common_chants.cjs"),
                        str(browser_data_root())], cwd=ROOT, check=True)

    def test_corrected_nominal_dates_grades_and_sunday_vigil_anticipation(self):
        target = self.days.load_calendar(self.source, self.edition)
        later = self.days.load_calendar(self.source, "roman-1962")
        angela = "s-angelae-mericiae-virginis"
        vianney = "s-ioannis-mariae-vianney-confessoris"
        cyriacus = "comm-ss-cyriaci-largi-smaragdi-martyrum"
        vigil = "vigil-saint-lawrence"
        for key, stamp, grade in [(angela, "05-31", "Duplex"), (vianney, "08-09", "Duplex"),
                                  (cyriacus, "08-08", "Semiduplex")]:
            self.assertEqual((target["masses"][key]["date"], target["masses"][key]["rank"]), (stamp, grade))
        self.assertEqual((later["masses"][angela]["date"], later["masses"][vianney]["date"]), ("06-01", "08-08"))
        for year in range(2026, 2038):
            with self.subTest(year=year):
                august8, august9 = date(year, 8, 8), date(year, 8, 9)
                fixed = self.days.fixed_dates(target, year)
                when = august8 if year in {2026, 2037} else august9
                self.assertEqual([day for day, rows in fixed.items() if any(row["key"] == vigil for row in rows)], [when])
                if when == august8:
                    self.assertIn("Bonn", next(row["rule"] for row in fixed[when] if row["key"] == vigil))
                self.assertIn(vianney, [row["key"] for row in fixed[august9]])
                self.assertIn(cyriacus, [row["key"] for row in fixed[august8]])
                self.assertIn(vigil, [row["key"] for row in self.days.fixed_dates(later, year)[august9]])
