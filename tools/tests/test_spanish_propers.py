"""The Spanish hand missal is a separate witness for each exact Latin prayer."""
import tomllib
import unittest
from unittest.mock import patch

from tools.tests.test_missal_coverage import tool


class HistoricalPrayers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.propers = tool("mass-propers")
        cls.root = cls.propers.DEFAULT_ROOT
        ledger = cls.root.parent / "inventories/roman-1962-proper-translations-v1.toml"
        records = tomllib.loads(ledger.read_text(encoding="utf-8"))
        cls.witness, = (s for s in records["sources"] if s["id"] == "vilarino-1923")
        cls.records = {}
        for path in (cls.root.parent / "works/remigio-vilarino").rglob("*.toml"):
            record = tomllib.loads(path.read_text(encoding="utf-8"))
            cls.records[record["id"]] = record

    def prayers(self, calendar="roman-1962", *, witness=None, records=None):
        # Isolate edition, transcription and image checks from the large Latin
        # library. The complete producer checks each Latin body as well.
        with (patch.object(self.propers, "_source_library_records", return_value=(records or self.records, [])),
              patch.object(self.propers, "study_translation_source_context", return_value=({}, {}, {})),
              patch.object(self.propers, "checked_latin_body") as checked):
            rows = dict(self.propers.spanish_orations(witness or self.witness, self.root, calendar, None))
            self.assertEqual(len(rows), checked.call_count)
            return rows, {call.args[0]["source_latin_sha256"] for call in checked.call_args_list}

    def test_recensions_and_nativity_forms_have_independent_evidence(self):
        missal, hashes = self.prayers()
        bonn, earlier_hashes = self.prayers("roman-pre-1955")
        self.assertEqual((len(missal), len(bonn)), (180, 12))
        self.assertTrue(earlier_hashes.isdisjoint(hashes))
        self.assertNotIn(("advent-2", "main", "Secret", "all", 1), missal)
        self.assertNotIn(("advent-4", "main", "Collect", "all", 1), bonn)
        collects = [missal["nativitate-domini-octave", form, "Collect", "all", 1]["text"]
                    for form in ("night", "dawn", "day")]
        self.assertEqual(len(set(collects)), 3)

    def test_stale_text_or_wrong_scanned_page_cannot_supply_a_translation(self):
        with self.assertRaisesRegex(ValueError, "stale Spanish"):
            self.prayers(witness=dict(self.witness, spanish_orations_sha256="0" * 64))
        records = self.records.copy()
        key = next(k for k in records if ".verify-advent-1--main--collect--" in k)
        records[key] = dict(records[key], artifact_page_ranges=[[148, 148]])
        with self.assertRaisesRegex(ValueError, "PDF page"):
            self.prayers(records=records)

    def test_spanish_does_not_inherit_an_english_harvest_note(self):
        prayers, _ = self.prayers()
        identity = ("advent-1", "main", "Collect", "all", 1)
        translation = prayers[identity]
        entry = {"translations": [{"lang": "en", "text": "English"}, translation],
                 "witness_note": "English note"}
        proper = self.propers.carry_translations(
            "roman-1962", identity[:3], {}, {identity: entry}, [], (*identity[:3], 1),
            {self.witness["source_id"]: self.witness},
        )
        text, label, note = self.propers.select_texts(proper, "es")[0]
        self.assertTrue(text.startswith("Te rogamos, Señor"))
        self.assertIn("Vilariño", label)
        self.assertEqual(note, self.witness["caution"])
        self.assertIn("English note", self.propers.select_texts(proper, "en")[0][2])
