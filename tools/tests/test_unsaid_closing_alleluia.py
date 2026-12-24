"""A closing Alleluia is left out only where and when the book directs it."""
from __future__ import annotations

import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _calendars as C

DAYS = {"anchor": "easter", "from": -63, "to": -1}
ANCHORS = {"easter": "2026-04-05"}
RUBRIC = {"la": "Technical direction.", "en": "Technical direction in English.", "es": "Technical direction in Spanish."}
PRINTED = "Technical words\nof the antiphon, alleluia.\n"
ENGLISH = "Technical English words. Alleluia."


def source(text=PRINTED, **place):
    return {
        "unsaid_closing_alleluias": {"unsaid": dict(DAYS), "locus": "Technical book", "directions": [
            {**RUBRIC, "places": [{"mass": "common", "form_id": "main", "proper": "Offertory",
                                   "occurrence": 1, "page": 7, **place}]}]},
        "sections": {"common": {"kind": "common", "masses": [
            {"key": "common", "name": "Common", "propers": [{"name": "Offertory", "text": text}]},
            {"key": "saint", "name": "Saint", "propers": [
                {"name": "Offertory", "takes_from": {"mass": "common"}}]}]}}}


def published():
    document = source()
    rules = C.unsaid_alleluia_rules(document)
    proper = {"name": "Offertory", "text": PRINTED, "latin": {"text_sha256": "printed"},
              "translations": [{"language": "en", "text": ENGLISH}]}
    saint = C.mass_index(document)["saint"]
    return C.state_unsaid_alleluia(proper, rules, saint, "main", ("common", "main", "Offertory", 1))


class UnsaidClosingAlleluia(unittest.TestCase):
    def test_a_taker_keeps_the_printed_text_and_its_marked_ending(self) -> None:
        proper = published()
        self.assertEqual(proper["text"], PRINTED)
        self.assertEqual(proper["unsaid_rubric"], RUBRIC)
        self.assertEqual(proper["conditional_spans"], [
            {"text": ", alleluia.\n", "close": ".", "unsaid": DAYS, "locus": "Technical book, PDF 7"}])
        self.assertEqual(proper["translations"][0]["conditional_spans"][0]["text"], " Alleluia.")

    def test_a_translation_may_bracket_what_the_latin_says_all_year(self) -> None:
        document = source()
        rules, saint = C.unsaid_alleluia_rules(document), C.mass_index(document)["saint"]
        proper = C.state_unsaid_alleluia(
            {"name": "Offertory", "text": PRINTED, "translations": [{"text": "Technical English words. (P. T. Alleluia.)"}]},
            rules, saint, "main", ("common", "main", "Offertory", 1))
        for date, shown in (("2026-02-01", "Technical English words."), ("2026-09-03", "Technical English words. Alleluia.")):
            self.assertEqual(C.without_unsaid_words(proper, date)["translations"][0]["text"], shown)

    def test_another_text_of_the_same_name_is_left_alone(self) -> None:
        document = source()
        rules = C.unsaid_alleluia_rules(document)
        common = C.mass_index(document)["common"]
        paschal = {"name": "Offertory", "text": "Technical words, alleluia, alleluia."}
        self.assertEqual(
            C.state_unsaid_alleluia(paschal, rules, common, "main", ("paschal", "main", "Offertory", 1)), paschal)

    def test_only_the_named_days_lose_it_in_every_language(self) -> None:
        for date, cut in (("2026-01-31", False), ("2026-02-01", True), ("2026-04-04", True), ("2026-04-05", False)):
            with self.subTest(date=date):
                said = C.without_unsaid_words(published(), date)
                self.assertEqual(said["text"], "Technical words\nof the antiphon." if cut else PRINTED)
                self.assertEqual(said["translations"][0]["text"], "Technical English words." if cut else ENGLISH)
                self.assertEqual("source_text_sha256" in said["latin"], cut)

    def test_the_reader_leaves_out_the_same_words(self) -> None:
        proper = published()
        dates = ["2026-01-31", "2026-02-01", "2026-04-04", "2026-04-05"]
        script = """
const seating = require(process.argv[1]);
const {proper, dates, anchors} = JSON.parse(require('node:fs').readFileSync(0, 'utf8'));
console.log(JSON.stringify(dates.map((date) => seating.withoutUnsaidWords(proper, {date, anchors}))));
"""
        run = subprocess.run(
            ["node", "-e", script, str(ROOT / "src/web/browser/liturgy/ordinary-seating.js")],
            input=json.dumps({"proper": proper, "dates": dates, "anchors": ANCHORS}),
            capture_output=True, text=True, check=True)
        for date, shown in zip(dates, json.loads(run.stdout), strict=True):
            said = C.without_unsaid_words(proper, date)
            self.assertEqual(shown["text"], said["text"])
            self.assertEqual(shown["translations"], said["translations"])

    def test_the_text_for_another_season_is_left_alone(self) -> None:
        document = source(mass="martyrs")
        masses = document["sections"]["common"]["masses"]
        masses += [{"key": "paschal", "name": "Paschal Common", "propers": [
                       {"name": "Offertory", "text": "Other technical words, alleluia, alleluia."}]},
                   {"key": "martyrs", "name": "Martyrs", "propers": [
                       {"name": "Offertory", "text": PRINTED},
                       {"name": "Offertory", "takes_from": {"mass": "paschal"}}]}]
        rules, martyrs = C.unsaid_alleluia_rules(document), masses[-1]
        own, other = {"name": "Offertory", "text": PRINTED}, {"name": "Offertory", "text": masses[-2]["propers"][0]["text"]}
        self.assertIn("conditional_spans", C.state_unsaid_alleluia(
            own, rules, martyrs, "main", ("martyrs", "main", "Offertory", 1)))
        self.assertIs(C.state_unsaid_alleluia(
            other, rules, martyrs, "main", ("paschal", "main", "Offertory", 1)), other)

    def test_any_other_ending_stops_loading(self) -> None:
        for text in ("Technical words.", "Technical words. (T. P. Alleluia.)", "Technical words, alleluia, alleluia."):
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, "one plain Alleluia"):
                C.unsaid_alleluia_rules(source(text))

    def test_a_recension_may_bracket_only_the_words_of_its_base(self) -> None:
        document = source("Technical words. (T. P. Alleluia.)")
        common = C.mass_index(document)["common"]
        common["recension"] = {"text_from": "base"}
        rules, held = C.unsaid_alleluia_rules(document), ("common", "main", "Offertory", 1)
        own = {"name": "Offertory", "text": PRINTED, "translations": [{"text": "Words. (P. T. Alleluia.)"}]}
        self.assertIn("conditional_spans", C.state_unsaid_alleluia(own, rules, common, "main", held))
        with self.assertRaisesRegex(ValueError, "one plain Alleluia"):
            C.state_unsaid_alleluia({**own, "text": "Technical words. (T. P. Alleluia.)"}, rules, common, "main", held)

    def test_a_taker_may_say_it_only_on_the_named_days(self) -> None:
        document = source(mass="saint")
        direction = document["unsaid_closing_alleluias"]["directions"][0]
        direction["said"] = {"anchor": "easter", "from": -1, "to": 55}
        rules, saint = C.unsaid_alleluia_rules(document), C.mass_index(document)["saint"]
        held = ("common", "main", "Offertory", 1)
        proper = C.state_unsaid_alleluia({"name": "Offertory", "text": PRINTED, "translations": [{"text": ENGLISH}]},
                                         rules, saint, "main", held)
        for date, cut in (("2026-01-31", True), ("2026-04-03", True), ("2026-04-04", False), ("2026-05-30", False), ("2026-06-01", True)):
            with self.subTest(date=date):
                said = C.without_unsaid_words(proper, date)
                self.assertEqual(said["text"], "Technical words\nof the antiphon." if cut else PRINTED)
                self.assertEqual(said["translations"][0]["text"], "Technical English words." if cut else ENGLISH)
        common = C.mass_index(document)["common"]
        self.assertNotIn("conditional_spans", C.state_unsaid_alleluia(
            {"name": "Offertory", "text": PRINTED}, rules, common, "main", held))
        direction["said"] = {"anchor": "easter", "from": 55, "to": -1}
        with self.assertRaisesRegex(ValueError, "days counted from easter"):
            C.unsaid_alleluia_rules(document)

    def test_a_place_without_a_held_text_stops_loading(self) -> None:
        with self.assertRaisesRegex(ValueError, "no single held text"):
            C.unsaid_alleluia_rules(source(proper="Communion"))
        twice = source()
        places = twice["unsaid_closing_alleluias"]["directions"][0]["places"]
        places.append(copy.deepcopy(places[0]))
        with self.assertRaisesRegex(ValueError, "no single held text"):
            C.unsaid_alleluia_rules(twice)


if __name__ == "__main__":
    unittest.main()
