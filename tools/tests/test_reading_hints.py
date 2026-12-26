#!/usr/bin/env python3
"""The plain hints of the readings a reader may choose, and the notes above them."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _calendars  # noqa: E402
import _reading_hints  # noqa: E402

CALENDARS = ROOT / "src/sources/calendars"


class ReadingHints(unittest.TestCase):
    def test_a_list_of_readings_has_all_its_hints_and_no_hint_is_idle(self) -> None:
        # A place where one text has no hint falls back to setting out every text.
        hints = _reading_hints.read_reading_hints(CALENDARS)
        used = set()
        document = _calendars.load_document(CALENDARS, "postconciliar")
        index = _calendars.mass_index(document)
        for body in document["sections"].values():
            if body["kind"] not in _reading_hints.KINDS:
                continue
            for mass in body["masses"]:
                rows, problems = _calendars.resolve_propers(document, mass, masses=index)
                self.assertEqual(problems, [], mass["key"])
                places: dict[tuple, dict[str, str | None]] = {}
                for form, proper, _ in rows:
                    group = (proper.get(_calendars.ORDINARY_DISPOSITION) or {}).get("group")
                    reference = _reading_hints.reference_of(proper)
                    places.setdefault((form, group), {})[reference] = _reading_hints.hint_for(
                        hints, body["kind"], proper)
                for place, held in places.items():
                    with self.subTest(mass=mass["key"], place=place):
                        self.assertIn(None in held.values(), (False, not any(held.values())), held)
                    used |= {reference for reference, hint in held.items() if hint}
        self.assertEqual(set(hints) - used, set())

    def test_only_an_offered_reading_of_a_mass_no_day_appoints_has_a_hint(self) -> None:
        hints = {"Micah 6:6-8": "What God asks"}
        offered = {"name": "First Reading", "verses": [{"ref": "Micah 6:6-8"}],
                   "ordinary_disposition": {"kind": "alternative"}}
        self.assertEqual(_reading_hints.hint_for(hints, "common", offered), "What God asks")
        self.assertIsNone(_reading_hints.hint_for(hints, "sanctoral", offered))
        self.assertIsNone(_reading_hints.hint_for(hints, "common", {**offered, "ordinary_disposition": {}}))
        self.assertIsNone(_reading_hints.hint_for(hints, "common", {**offered, "name": "Communion Antiphon"}))

    def test_the_table_refuses_an_empty_or_overlong_hint(self) -> None:
        for words in ("''", "x" * (_reading_hints.LONGEST + 1)):
            with tempfile.TemporaryDirectory() as folder, self.subTest(words=words):
                (Path(folder) / _reading_hints.FILE).write_text(
                    f"schema: {_reading_hints.SCHEMA}\nhints:\n  Micah 6:6-8: {words}\n", encoding="utf-8")
                with self.assertRaises(ValueError):
                    _reading_hints.read_reading_hints(Path(folder))

    def test_a_note_above_a_mass_needs_its_words_and_its_place_in_the_book(self) -> None:
        note = {"words": "Any of them may be chosen.", "locus": "71"}
        self.assertEqual(_calendars.reader_notes({"reader_notes": [note]}), [note])
        self.assertEqual(_calendars.reader_notes({}), [])
        for held in ([], [{"words": "No place."}], [{**note, "words": " "}]):
            with self.subTest(held=held), self.assertRaises(ValueError):
                _calendars.reader_notes({"reader_notes": held})


if __name__ == "__main__":
    unittest.main()
