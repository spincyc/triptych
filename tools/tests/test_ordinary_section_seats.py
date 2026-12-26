"""A Proper stands on the side of a section heading its own seat declares."""

from __future__ import annotations

import json
import subprocess
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEATING = ROOT / "src/web/browser/liturgy/ordinary-seating.js"

PROBE = """
const Seating = require(process.argv[1]);
const cases = JSON.parse(process.argv[2]);
const shown = [
  {section: 'word', element: {key: 'word/oremus'}},
  {section: 'gifts', element: {key: 'gifts/first'}},
  {section: 'gifts', element: {key: 'gifts/last'}},
  {section: 'rite', element: {key: 'rite/first'}},
];
process.stdout.write(JSON.stringify(cases.map(({buckets, before, after}) => Seating.massEvents(shown, {
  before: before || [], after: after || [],
  buckets: new Map(Object.entries(buckets).map(([at, rows]) => [Number(at), rows])),
}).map((event) => event.kind === 'begin_section' ? '# ' + event.section
  : event.kind === 'ordinary_element' ? event.element.key
  : event.kind === 'proper_choice' ? '? ' + event.group : event.proper.name))));
"""


def row(name: str, where: str | None = None, *, before_section: str | None = None) -> dict:
    seat = None
    if where:
        seat = {"key": name.lower(), "where": where}
        if before_section:
            seat["beforeSection"] = before_section
    return {"kind": "proper", "proper": {"name": name}, "sourceIndex": 0, "seat": seat}


class SectionSeats(unittest.TestCase):
    def events(self, *cases: dict) -> list[list[str]]:
        run = subprocess.run(["node", "-e", PROBE, str(SEATING), json.dumps(cases)],
                             capture_output=True, text=True, check=False)
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_a_seat_after_the_last_element_closes_that_section(self) -> None:
        [events] = self.events({"buckets": {1: [row("Collect", "after")]}})
        self.assertEqual(events[:4], ["# word", "word/oremus", "Collect", "# gifts"])

    def test_a_seat_before_the_first_element_opens_that_section(self) -> None:
        [events] = self.events({"buckets": {3: [row("Prayer over the People", "before")]}})
        self.assertEqual(events[-3:], ["# rite", "Prayer over the People", "rite/first"])

    def test_two_seats_at_one_boundary_take_their_own_sides_in_order(self) -> None:
        [events] = self.events({"buckets": {3: [row("Prayer after Communion", "after"),
                                                 row("Prayer over the People", "before")]}})
        self.assertEqual(events[-4:], ["Prayer after Communion", "# rite",
                                       "Prayer over the People", "rite/first"])

    def test_a_declared_place_before_the_section_is_kept(self) -> None:
        [events] = self.events({"buckets": {3: [row("Chant", "before", before_section="rite")]}})
        self.assertEqual(events[-3:], ["Chant", "# rite", "rite/first"])

    def test_a_row_without_a_seat_rides_with_the_row_above_it(self) -> None:
        after, before = self.events(
            {"buckets": {1: [row("Collect", "after"), row("Second Collect")]}},
            {"buckets": {1: [row("Reading", "before"), row("Verse")]}})
        self.assertEqual(after[1:5], ["word/oremus", "Collect", "Second Collect", "# gifts"])
        self.assertEqual(before[1:5], ["word/oremus", "# gifts", "Reading", "Verse"])

    def test_a_choice_is_seated_like_the_text_it_offers(self) -> None:
        choice = {"kind": "proper_choice", "group": "collect-choice", "options": [],
                  "seat": {"key": "collecta", "where": "after"}}
        [events] = self.events({"buckets": {1: [choice]}})
        self.assertEqual(events[1:4], ["word/oremus", "? collect-choice", "# gifts"])

    def test_no_heading_moves_inside_a_section_or_reorders_the_texts(self) -> None:
        [events] = self.events({"buckets": {2: [row("Offertory", "after"), row("Secret", "before")]},
                                "before": [row("Asperges")], "after": [row("Blessing")]})
        self.assertEqual(events, ["Asperges", "# word", "word/oremus", "# gifts", "gifts/first",
                                  "Offertory", "Secret", "gifts/last", "# rite", "rite/first", "Blessing"])

    def test_each_edition_says_the_collect_before_the_readings_begin(self) -> None:
        inventories = ROOT / "src/sources/inventories"
        for name in ("roman-1962", "roman-pre-1955", "postconciliar"):
            with self.subTest(edition=name):
                document = tomllib.loads((inventories / f"{name}-ordo-missae-v1.toml").read_text(encoding="utf-8"))
                # The slots stand in the book's order.
                place = {name: at for at, one in enumerate(document["slots"]) for name in one.get("propers", [])}
                self.assertLess(place["Collect"], min(place[name] for name in ("Epistle", "First Reading")
                                                      if name in place))


if __name__ == "__main__":
    unittest.main()
