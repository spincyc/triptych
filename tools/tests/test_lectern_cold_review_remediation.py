"""Regression suite for Lane D TUI Cold Review remediation & parity invariants."""
from __future__ import annotations

import datetime as dt
import importlib.util
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

TEXTUAL = importlib.util.find_spec("textual") is not None
NODE = shutil.which("node") is not None


class MissalPresentationUnitTests(unittest.TestCase):
    def test_compline_theme_has_accessible_accent_and_monochrome_footer_keys(self) -> None:
        from lectern.theme import THEMES

        compline = next(t for t in THEMES if t.name == "triptych-compline")
        self.assertEqual(compline.variables["day-color"], "#b8b8cc")
        self.assertEqual(compline.variables["propers-color"], "#b8b8cc")
        self.assertEqual(compline.variables["footer-key-foreground"], "#ffffff")
        self.assertEqual(compline.variables["hotkey"], "#ffffff")

    def test_rubric_brackets_never_bleed_onto_metadata_credits_or_statutory_notices(self) -> None:
        from lectern.missal import blocks
        from lectern.widgets import Ink

        sample = [
            {
                "tag": "p",
                "classes": ["ordinary-element", "is-rubric", "text-side-label"],
                "runs": [{"text": "Latin · own · qualified public domain", "classes": ["is-rubric", "text-side-label"]}],
            },
            {
                "tag": "p",
                "classes": ["ordinary-element", "is-rubric", "composed"],
                "runs": [{"text": "Sacerdos paratus cum ingreditur ad altare.", "classes": ["is-rubric", "composed"]}],
            },
            {
                "tag": "p",
                "classes": ["ordinary-element", "is-rubric", "composed-note", "ordinary-reading-source"],
                "runs": [{"text": "Source: Missale Romanum 1962", "classes": ["is-rubric", "composed-note", "ordinary-reading-source"]}],
            },
            {
                "tag": "p",
                "classes": ["ordinary-element", "is-rubric", "composed-note", "latin-rights-qualification"],
                "runs": [{"text": "Published on a qualified basis (publication policy priority 6).", "classes": ["is-rubric", "latin-rights-qualification"]}],
            },
        ]
        ink = blocks(Ink(), sample, missal_mode=True)
        lines = ink.content().plain.splitlines()
        self.assertEqual(lines[0], "Latin · own · qualified public domain")
        self.assertEqual(lines[1], "[ Sacerdos paratus cum ingreditur ad altare. ]")
        self.assertEqual(lines[2], "Source: Missale Romanum 1962")
        # Verbatim statutory notice preserved without crimson rubric brackets!
        self.assertEqual(lines[3], "Published on a qualified basis (publication policy priority 6).")
        self.assertFalse(any(p[0].startswith("[") and "priority 6" in str(ink.content().plain)
                             for p in ink.parts if isinstance(p, tuple) and "Latin" in p[0]))

    def test_composed_label_hidden_in_both_read_and_missal_modes(self) -> None:
        from lectern.missal import blocks
        from lectern.widgets import Ink

        sample = [{"tag": "p", "classes": ["composed-label"], "runs": [
            {"text": "Prayer", "classes": ["composed-label"]},
        ]}]
        for mode in (False, True):
            with self.subTest(missal_mode=mode):
                out = blocks(Ink(), sample, missal_mode=mode).content().plain
                self.assertNotIn("Prayer", out)

    def test_complete_ratios_omitted_and_partial_ratios_retained(self) -> None:
        from lectern.missal import format_coverage_notice, is_complete_notice
        from lectern.surfaces.propers import _format_browse_counts

        complete = "Latin Propers: 4/4 represented texts, 4/4 uses available. 6 Bible reconstructions."
        formatted = format_coverage_notice(complete)
        self.assertNotIn("4/4", formatted)
        self.assertIn("all represented texts available", formatted)
        self.assertTrue(is_complete_notice(complete))

        partial = "English Propers: 1/4 represented texts, 1/4 uses available. Not all of it is this Missal’s own wording."
        self.assertIn("1/4", format_coverage_notice(partial))
        self.assertFalse(is_complete_notice(partial))

        browse_complete = _format_browse_counts([
            {"lang": "la", "available": 3, "occurrences": 3},
            {"lang": "en", "available": 3, "occurrences": 3},
        ])
        self.assertEqual(browse_complete, "LA · EN")
        browse_partial = _format_browse_counts([
            {"lang": "la", "available": 3, "occurrences": 3},
            {"lang": "en", "available": 1, "occurrences": 3},
        ])
        self.assertEqual(browse_partial, "LA · EN 1/3")

    def test_external_href_renders_osc8_link_and_ctrl_o_hint(self) -> None:
        from lectern.missal import blocks
        from lectern.widgets import Ink

        sample = [{"tag": "p", "classes": [], "runs": [
            {"text": "Read in the U.S. English Missal", "tags": ["p", "a"],
             "classes": ["published-prayer-link"], "href": "https://rmhealey.com/docs/RMU/#A1"},
        ]}]
        ink = blocks(Ink(), sample)
        plain = ink.content().plain
        self.assertIn("Read in the U.S. English Missal", plain)
        self.assertIn("[Ctrl+O]", plain)
        self.assertTrue(any(isinstance(part, tuple) and 'link="https://rmhealey.com/docs/RMU/#A1"' in part[1]
                            for part in ink.parts))

    def test_dl_dt_dd_renders_aligned_two_column_rows(self) -> None:
        from lectern.missal import blocks
        from lectern.widgets import Ink

        sample = [
            {"tag": "dt", "classes": ["study-facts"], "runs": [{"text": "Edition", "classes": []}]},
            {"tag": "dd", "classes": ["study-facts"], "runs": [{"text": "roman-1962", "classes": []}]},
            {"tag": "dt", "classes": ["study-facts"], "runs": [{"text": "Availability reason", "classes": []}]},
            {"tag": "dd", "classes": ["study-facts"], "runs": [{"text": "unavailable", "classes": []}]},
            {"tag": "dt", "classes": ["study-facts"], "runs": [{"text": "Unavailable state", "classes": []}]},
            {"tag": "dd", "classes": ["study-facts"], "runs": [{"text": "unavailable", "classes": []}]},
        ]
        lines = blocks(Ink(), sample).content().plain.splitlines()
        self.assertEqual(len(lines), 2)
        self.assertIn("Edition", lines[0])
        self.assertIn("roman-1962", lines[0])
        self.assertIn("Availability reason", lines[1])

    def test_inline_choices_use_bullets_instead_of_colliding_digits(self) -> None:
        from lectern.missal import choices
        from lectern.widgets import Ink

        view = {
            "state": {"ordinary": False},
            "unresolvedChoices": [{
                "id": "proper-form:all-souls",
                "reason": "Three Masses are appointed.",
                "options": [{"id": "first"}, {"id": "second"}],
            }],
            "mass": {"forms": [{"id": "first", "name": "First Mass"}, {"id": "second", "name": "Second Mass"}]},
        }
        plain = choices(Ink(), view).content().plain
        self.assertIn("• First Mass", plain)
        self.assertIn("• Second Mass", plain)
        self.assertNotIn("1. First Mass", plain)
        self.assertNotIn("   first", plain)

    def test_raw_audit_json_and_sha256_hidden_by_default_and_revealed_with_toggle(self) -> None:
        from lectern.missal import filter_study_audit

        raw = [{"tag": "p", "classes": ["composed-note"], "runs": [{
            "text": 'Helpful scholarly note. No donor fanout is performed in this batch. '
                    '[{"source_word_1_based": 20, "target": "x"}] wraps and final LF, SHA256 6393934d1234567890abcdef.',
            "classes": ["composed-note"],
        }]}]
        hidden = filter_study_audit(raw, show_audit=False)
        shown = filter_study_audit(raw, show_audit=True)
        hidden_text = "".join(r["text"] for b in hidden for r in b["runs"])
        shown_text = "".join(r["text"] for b in shown for r in b["runs"])
        self.assertIn("Helpful scholarly note.", hidden_text)
        self.assertNotIn("source_word_1_based", hidden_text)
        self.assertNotIn("6393934d1234567890abcdef", hidden_text)
        self.assertIn("source_word_1_based", shown_text)
        self.assertIn("6393934d1234567890abcdef", shown_text)


@unittest.skipUnless(TEXTUAL and NODE, "Textual and node are required")
class ColdReviewIntegrationTests(unittest.IsolatedAsyncioTestCase):
    async def settle(self, app, pilot) -> None:
        from lectern.snapshot import _settle

        await _settle(app, pilot)

    async def test_all_souls_forms_appear_once_and_selected_form_follows_into_browse(self) -> None:
        from textual.widgets import OptionList
        from lectern.app import TriptychApp
        from lectern.snapshot import _text

        app = TriptychApp(start="propers", intent={"calendar": "postconciliar",
                          "mass": "commemoration-all-faithful-departed-all-souls"})
        async with app.run_test(size=(80, 24)) as pilot:
            await self.settle(app, pilot)
            self.assertIn("Choose a Mass form  [s]", _text(app, styles=False))
            await pilot.press("s")
            self.assertEqual([label for _, label in app.screen.options],
                             ["First Mass", "Second Mass", "Third Mass"])
            self.assertIsNone(app.screen.query_one(OptionList).highlighted)
            await pilot.press("home", "down", "enter")
            await self.settle(app, pilot)
            self.assertIn("Second Mass  [s] change form", _text(app, styles=False))
            await pilot.press("s")
            self.assertEqual([label for _, label in app.screen.options],
                             ["First Mass", "Second Mass (selected)", "Third Mass"])
            await pilot.press("escape", "f")
            await self.settle(app, pilot)
            listing = app.query_one("#propers-list", OptionList)
            self.assertIn("Second Mass", str(listing.highlighted_option.prompt))

    async def test_christmas_form_change_discards_only_the_previous_forms_proper_choice(self) -> None:
        from textual.widgets import OptionList
        from lectern.app import TriptychApp
        from lectern.snapshot import _text

        app = TriptychApp(start="day", intent={"calendar": "postconciliar", "date": "2026-12-25",
                          "ordinary": True, "variants": {"eucharistic-prayer": "ep-ii"}})
        async with app.run_test(size=(80, 24)) as pilot:
            await self.settle(app, pilot)
            day = app.current()
            self.assertIn("The Nativity of the Lord", _text(app, styles=False))
            self.assertNotIn("Takes the Mass of", _text(app, styles=False))

            async def select(kind, candidate):
                await pilot.press("s")
                options = app.screen.query_one(OptionList)
                index = next(i for i, (value, _) in enumerate(app.screen.options)
                             if value and value[2:4] == (kind, candidate))
                options.highlighted = options.get_option_index(str(index))
                await pilot.press("enter")
                await self.settle(app, pilot)

            await select("proper-form", "night")
            self.assertIn("Mass during the Night  [s] change form", _text(app, styles=False))
            antiphon = next(e for e in day.source_rows()[0]["events"] if e.get("kind") == "proper-choice")
            await select("proper-choice", (antiphon["id"], antiphon["options"][0]["id"]))
            self.assertIn(antiphon["id"], day.selection()["properChoices"])
            await select("proper-form", "day")
            row, = day.source_rows()
            self.assertEqual(row["resolved"]["form"], "day")
            self.assertTrue(row["events"])
            self.assertNotIn("properChoices", day.selection())
            self.assertEqual(day.selection()["variants"], {"eucharistic-prayer": "ep-ii"})
            self.assertIn("Mass during the Day  [s] change form", _text(app, styles=False))

    async def test_finding_of_the_cross_retains_the_additional_rogation_and_returns_to_the_feast(self) -> None:
        from textual.widgets import OptionList
        from lectern.app import TriptychApp
        from lectern.snapshot import _text

        app = TriptychApp(start="day", intent={"calendar": "roman-pre-1955", "date": "2027-05-03",
                                               "orations": "en"})
        async with app.run_test(size=(80, 24)) as pilot:
            await self.settle(app, pilot)
            day = app.current()
            row, = day.source_rows()
            row_on_calendar = row["resolved"]
            self.assertEqual(row_on_calendar["formulary"], "invention-holy-cross")
            self.assertEqual(row["resolved"]["standing"], "said")
            proper = next(event for event in row["events"] if event.get("slot") == "Collect")
            self.assertIn("in the remarkable finding of the saving cross", " ".join(
                run["text"] for block in proper["blocks"] for run in block["runs"]))
            await pilot.press("s")
            index = next(i for i, (_, label) in enumerate(app.screen.options)
                         if "Rogation" in label and "additional" in label)
            app.screen.query_one(OptionList).highlighted = index
            await pilot.press("enter")
            await self.settle(app, pilot)
            row, = day.source_rows()
            self.assertEqual(row["resolved"]["standing"], "additional")
            self.assertEqual(row["resolved"]["formulary"], "rogation-mass")
            self.assertIn("Epistle", [event["slot"] for event in row["events"]])
            self.assertIn("Gospel", [event["slot"] for event in row["events"]])
            self.assertIn("Additional Mass", _text(app, styles=False))
            await pilot.press("s")
            listing = app.screen.query_one(OptionList)
            index = next(i for i, (_, label) in enumerate(app.screen.options)
                         if label == "Return to the calendar appointment")
            listing.highlighted = listing.get_option_index(str(index))
            await pilot.press("enter")
            await self.settle(app, pilot)
            self.assertEqual(day.source_rows()[0]["resolved"], row_on_calendar)

    async def test_palm_sunday_opens_the_blessing_and_returns_to_the_same_dated_mass(self) -> None:
        from lectern.app import TriptychApp

        app = TriptychApp(start="day", intent={"calendar": "roman-pre-1955", "date": "2027-03-21"})
        async with app.run_test(size=(100, 28)) as pilot:
            await self.settle(app, pilot)
            day = app.current()
            initial, = day.source_rows()
            self.assertEqual(initial["resolved"]["formulary"], "palm-sunday")
            self.assertEqual(initial["precedingService"]["mass"], "blessing-of-palms")
            self.assertNotIn("blessing-of-palms", [offer["key"] for offer in initial["branch"]["readable"]])
            self.assertIn("Open the preceding Blessing and Procession of Palms", app.query_one("#day-text-a").content.plain)
            await pilot.press("P")
            await self.settle(app, pilot)
            self.assertEqual(app.current().view["key"], "blessing-of-palms")
            slots = [event["slot"] for event in app.current().view["events"]]
            self.assertEqual(slots[0], "Antiphon")
            self.assertIn("Gospel", slots)
            self.assertTrue(app.current().return_from_day)
            await pilot.press("1")
            await self.settle(app, pilot)
            self.assertIs(app.current(), day)
            self.assertEqual(day.date.isoformat(), "2027-03-21")
            self.assertEqual(day.source_rows()[0]["resolved"]["formulary"], "palm-sunday")

    async def test_earlier_dated_commemoration_reads_whole_and_names_its_common_in_study(self) -> None:
        from lectern.app import TriptychApp

        key = "comm-s-hygini-papae-martyris"
        app = TriptychApp(start="day", intent={"calendar": "roman-pre-1955", "date": "2027-01-11", "mass": key})
        async with app.run_test(size=(100, 28)) as pilot:
            await self.settle(app, pilot)
            row, = app.current().source_rows()
            self.assertEqual(row["resolved"]["standing"], "commemorated")
            self.assertNotIn("partialReading", row)
            slots = [event.get("slot") for event in row["events"]]
            for slot in ("Introit", "Collect", "Gospel", "Communion", "Postcommunion"):
                self.assertIn(slot, slots)
            loci = [link["locus"] for link in row["missalWitnessLinks"]]
            self.assertTrue(any("Common of one or more Supreme Pontiffs" in locus for locus in loci), loci)
            await pilot.press("d")
            await self.settle(app, pilot)
            for locus in loci:
                self.assertIn(locus, app.screen.body.plain)

    async def test_an_uncertain_part_is_marked_in_its_place_and_keeps_its_related_reading(self) -> None:
        """No Mass is held in part today, so the two partial views are made from a whole one."""
        from copy import deepcopy
        from lectern import bridge, missal
        from lectern.app import TriptychApp
        from lectern.surfaces.propers import Propers

        whole = bridge.call("liturgy", "propers", "roman-pre-1955", "mass-of-the-lords-supper", {"orations": "en"})
        self.assertNotIn("partialReading", whole)
        readings = [event for event in whole["events"] if event.get("slot") in ("Epistle", "Gospel")]
        self.assertEqual(len(readings), 2)
        uncertain = "It is not certain that this missal uses this text here."
        related = {"label": "Gradual · 1962 typical edition · related Latin text",
                   "readerUrl": "index.html#constructed"}
        cases = (("rite-scripture", "Scripture from this rite", []),
                 ("related-edition-propers", "Part of this Mass",
                  [{"beforeEventId": readings[1]["id"], "label": "Gradual", "rows": [],
                    "relatedReadings": [related]}]))
        with patch.object(Propers, "start", lambda self: None):
            app = TriptychApp(start="propers")
            async with app.run_test(size=(100, 28)) as pilot:
                await self.settle(app, pilot)
                for kind, title, positions in cases:
                    with self.subTest(kind=kind):
                        view = {**deepcopy(whole), "events": deepcopy(readings), "partialReading": {
                            "kind": kind, "description": "A constructed description.",
                            "basis": "A constructed basis.", "positions": positions}}
                        app.current().show(view)
                        await self.settle(app, pilot)
                        drawn = app.query_one("#propers-text").content.plain
                        self.assertIn(title, drawn)
                        self.assertIn("A constructed description.", drawn)
                        self.assertNotIn("A constructed basis.", drawn)
                        self.assertEqual(drawn.count(uncertain), len(positions))
                        if positions:
                            self.assertLess(drawn.index(uncertain), drawn.index("Gospel"))
                            self.assertIn(related, list(missal.related_readings(view)))

    async def test_related_latin_readings_open_the_exact_donor_or_historical_passage(self) -> None:
        from textual.widgets import OptionList
        from lectern.app import TriptychApp

        async def choose(app, pilot, predicate):
            index = next(i for i, (value, label) in enumerate(app.screen.options) if predicate(value, str(label)))
            listing = app.screen.query_one(OptionList)
            listing.highlighted = listing.get_option_index(str(index))
            await pilot.press("enter")
            await self.settle(app, pilot)

        samples = [("assumptione-beatae-mariae-virginis", "Postcommunion",
                    "proper/roman-1962/assumptione-beatae-mariae-virginis/010"),
                   ("s-clementis-i-papae-martyris", "Secret", "proper/roman-1962/s-clementis-i-papae-martyris/008"),
                   ("lent-3-thursday", "Introit", None)]
        for key, role, location in samples:
            with self.subTest(key=key):
                app = TriptychApp(start="propers", intent={"calendar": "roman-pre-1955", "mass": key, "orations": "la"})
                async with app.run_test(size=(100, 28)) as pilot:
                    await self.settle(app, pilot)
                    initial = app.current().view
                    if not location:
                        witness = next(link for link in initial["missalWitnessLinks"] if link.get("passage_id"))
                        await pilot.press("ctrl+o")
                        await self.settle(app, pilot)
                        if app.screen.__class__.__name__ == "Pick":
                            await choose(app, pilot, lambda _value, label: witness["locus"] in label)
                        self.assertEqual(app.screen.url, witness["url"])
                        await pilot.press("escape")
                    await pilot.press(",")
                    await choose(app, pilot, lambda value, label: value == "related_readings")
                    if app.screen.__class__.__name__ == "Pick":
                        await choose(app, pilot, lambda _value, label: label.startswith(role + " · ") and
                                     ("related Latin text" if location else "historical text") in label)
                    if location:
                        view = app.current().view
                        self.assertEqual(view["calendar"], "roman-1962")
                        self.assertEqual(view["state"]["orations"], "la")
                        event = next(e for e in view["events"] if e["id"] == location)
                        self.assertEqual(event["slot"], role)
                    else:
                        self.assertEqual(app.current().surface_id(), "sources")
                        self.assertIn("lent", str(app.current().passage).lower())
                        self.assertIn("mame", str(app.current().passage).lower())

    async def test_ordinary_picker_follows_each_territory_and_requires_a_mass_ordinary(self) -> None:
        from textual.widgets import OptionList
        from lectern.app import TriptychApp

        app = TriptychApp(start="day", intent={"calendar": "postconciliar", "date": "2027-05-30",
                          "ordinary": True, "variants": {"penitential-act": "pa-ii"}})
        async with app.run_test(size=(120, 36)) as pilot:
            await self.settle(app, pilot)
            day = app.current()
            await pilot.press("s")
            offers = [(index, value[1], label) for index, (value, label) in enumerate(app.screen.options)
                      if value and value[2:4] == ("ordinary-variant", ("eucharistic-prayer", "ep-iv"))]
            self.assertEqual([(territory, label) for _, territory, label in offers], [
                ("corpus-christi-thursday", "IV"),
                ("corpus-christi-transferred-to-sunday", "IV — not settled for this day"),
            ])
            listing = app.screen.query_one(OptionList)
            listing.highlighted = listing.get_option_index(str(offers[0][0]))
            await pilot.press("enter")
            await self.settle(app, pilot)
            row, = day.source_rows()
            self.assertEqual(row["option"], "corpus-christi-thursday")
            self.assertIn("ordinary-element/prex-eucharistica/prex-eucharistica-iv",
                          [event["id"] for event in row["events"]])
            self.assertEqual(day.selection()["variants"]["penitential-act"], "pa-ii")

            day.go(dt.date(2027, 3, 26))
            await self.settle(app, pilot)
            options, _, _ = day.offers("postconciliar")
            self.assertFalse(any(value and value[2] == "ordinary-variant" for value, _ in options))

            # The Paschal dismissal has already been appointed.
            day.go(dt.date(2027, 5, 16))
            await self.settle(app, pilot)
            options, _, _ = day.offers("postconciliar")
            offered = {value[3][0] for value, _ in options if value and value[2] == "ordinary-variant"}
            self.assertIn("eucharistic-prayer", offered)
            self.assertNotIn("dismissal-form", offered)

    async def test_earlier_priest_dismissal_shows_the_appointed_witness_turn(self) -> None:
        from textual.widgets import OptionList
        from lectern.app import TriptychApp
        from lectern.snapshot import _text

        appointments = [
            ("day", "2027-01-04", "octave-holy-innocents", "latin-and-selected",
             "Go, you are dismissed.", "Ite missa est.", "Let us bless the Lord."),
            ("day", "2027-01-05", "vigil-epiphany", "selected",
             "Go, you are dismissed.", None, "Let us bless the Lord."),
            ("propers", None, "rogation-mass", "latin-and-selected",
             "Let us bless the Lord.", "Benedicamus Domino.", "Go, you are dismissed."),
        ]
        for entrance, date, mass, display, english, latin, other in appointments:
            with self.subTest(entrance=entrance, mass=mass):
                intent = {"calendar": "roman-pre-1955", "mass": mass, "ordinary": True,
                          "orations": "en", "ordinaryLang": "en", "textDisplay": display}
                if date:
                    intent["date"] = date
                app = TriptychApp(start=entrance, intent=intent)
                async with app.run_test(size=(120, 42)) as pilot:
                    await self.settle(app, pilot)
                    row, = app.current().source_rows()
                    dismissal = next(e for e in row["events"] if e["id"].endswith("/dominus-vobiscum-ite-missa-est"))
                    rendered = " ".join(run["text"] for block in dismissal["blocks"] for run in block["runs"])
                    self.assertIn(english, dismissal["text"]["text"])
                    self.assertIn(english, rendered)
                    self.assertNotIn(other, rendered)
                    self.assertNotIn("(or)", rendered)
                    if latin:
                        self.assertIn(latin, rendered)
                        self.assertNotIn("(vel)", rendered)
                    await pilot.press("i")
                    index = next(i for i, (key, _) in enumerate(app.screen.options) if key.endswith(dismissal["id"]))
                    app.screen.query_one(OptionList).highlighted = index
                    await pilot.press("enter")
                    await self.settle(app, pilot)
                    self.assertIn(english, _text(app, styles=False))

    async def test_dismissal_opens_the_selected_language_source_in_each_reader(self) -> None:
        from lectern.app import TriptychApp
        from lectern.dialogs import MissalSource
        from textual.widgets import OptionList

        for entrance in ("day", "propers"):
            for option, element in (("dismissal-gospel", "dimissio-evangelium"),
                                    ("dismissal-glorifying", "dimissio-glorificando")):
                for language, suffix in (("en", "#dismissal"), ("la", "#page=12")):
                    with self.subTest(entrance=entrance, option=option, language=language):
                        target = {"date": "2027-11-28"} if entrance == "day" else {"mass": "advent-1", "cycle": "B"}
                        app = TriptychApp(start=entrance, intent=target | {
                            "calendar": "postconciliar", "ordinary": True, "ordinaryLang": language,
                            "textDisplay": "selected", "variants": {"dismissal-form": option}})
                        async with app.run_test(size=(80, 30)) as pilot:
                            await self.settle(app, pilot)
                            surface = app.current()
                            row, = surface.source_rows()
                            event = next(e for e in row["events"] if e["id"].endswith("/" + element))
                            links = {run["href"] for block in event["blocks"] for run in block["runs"]
                                     if run.get("href") and "published-prayer-link" in run.get("classes", [])}
                            self.assertEqual(len(links), 1)
                            link, = links
                            self.assertTrue(link.endswith(suffix), link)
                            await pilot.press("i")
                            index = next(i for i, (key, _) in enumerate(app.screen.options) if key.endswith(event["id"]))
                            app.screen.query_one(OptionList).highlighted = index
                            await pilot.press("enter")
                            await self.settle(app, pilot)
                            await pilot.press("ctrl+o")
                            await self.settle(app, pilot)
                            self.assertIsInstance(app.screen, MissalSource)
                            self.assertEqual(app.screen.url, link)

    async def test_whole_rite_links_its_facsimile_and_shares_the_exact_formulary(self) -> None:
        from lectern import bridge
        from lectern.app import TriptychApp
        from lectern.snapshot import _text

        mass = "mass-of-the-lords-supper"
        calendar = "roman-pre-1955"
        app = TriptychApp(start="propers", intent={"calendar": calendar, "mass": mass})
        async with app.run_test(size=(100, 28)) as pilot:
            await self.settle(app, pilot)
            view = app.current().view
            slots = [event.get("slot") for event in view["events"]]
            for slot in ("Collect", "Epistle", "Gospel", "Hymn at the Procession"):
                self.assertIn(slot, slots)
            self.assertNotIn("Scripture from this rite", _text(app, styles=False))
            content = app.query_one("#propers-text").content
            opening = next(link for link in view["missalWitnessLinks"] if link.get("rite_opening"))
            self.assertIn(opening["locus"], content.plain)
            self.assertTrue(any(opening["url"] in str(span.style) for span in content.spans))
            await pilot.press("d")
            await self.settle(app, pilot)
            for link in view["missalWitnessLinks"]:
                self.assertIn(link["locus"], app.screen.body.plain)
            route = bridge.call("liturgy", "readerUrl", "propers", calendar, mass, {}, None)
            intent = bridge.call("liturgy", "openReaderLink", route, "propers")["intent"]
            self.assertEqual((intent["calendar"], intent["mass"]), (calendar, mass))

    async def test_60x16_day_shows_title_and_opening_liturgical_text_above_fold(self) -> None:
        from lectern.app import TriptychApp
        from lectern.snapshot import _text

        app = TriptychApp(start="day", intent={"calendar": "roman-1962", "date": "2026-11-29"},
                          today=dt.date(2026, 11, 29))
        async with app.run_test(size=(60, 16)) as pilot:
            await self.settle(app, pilot)
            drawn = _text(app, styles=False)
            self.assertIn("First Sunday of Advent", drawn)
            self.assertIn("Introit", drawn)
            self.assertTrue("To thee" in drawn or "Ad te levavi" in drawn or "Psalm" in drawn, drawn)

    async def test_wide_bilingual_missal_renders_side_by_side_without_rubric_bleed(self) -> None:
        from lectern.app import TriptychApp
        from lectern.snapshot import _text

        app = TriptychApp(
            start="day",
            intent={"calendar": "roman-1962", "date": "2026-05-24", "ordinary": True,
                    "orations": "en", "ordinaryLang": "en", "textDisplay": "latin-and-selected"},
            today=dt.date(2026, 5, 24),
        )
        async with app.run_test(size=(140, 40)) as pilot:
            await self.settle(app, pilot)
            drawn = _text(app, styles=False)
            self.assertEqual(app.current().reading_panel().scroll_y, 0)
            self.assertIn("Sunday 24 May 2026", drawn)
            self.assertIn("│", drawn)
            self.assertIn("Latin", drawn)
            self.assertIn("English", drawn)
            self.assertIn("English Ordinary", drawn)
            self.assertIn("Bilingual", drawn)
            self.assertNotIn("[ Latin", drawn)
            self.assertNotIn("[ Source:", drawn)
            self.assertNotIn("[ Published on a qualified basis", drawn)

    async def test_contents_has_zero_raw_ordinary_ids_and_marks_here_at_top(self) -> None:
        from lectern.app import TriptychApp
        from lectern.dialogs import Pick
        from lectern.snapshot import _text

        app = TriptychApp(
            start="day",
            intent={"calendar": "roman-1962", "date": "2026-05-24", "ordinary": True},
            today=dt.date(2026, 5, 24),
        )
        async with app.run_test(size=(140, 40)) as pilot:
            await self.settle(app, pilot)
            await pilot.press("i")
            await self.settle(app, pilot)
            self.assertIsInstance(app.screen, Pick)
            labels = [label.plain if hasattr(label, "plain") else str(label)
                      for _, label in app.screen.options]
            self.assertTrue(labels)
            self.assertFalse(any("ordinary-element/" in lbl for lbl in labels), labels[:15])
            self.assertTrue(any("· here" in lbl for lbl in labels), labels[:5])
            self.assertIn("· here", _text(app, styles=False))

    async def test_settings_modal_does_not_clip_at_140x40_and_choose_deduplicates_proper_choice(self) -> None:
        from lectern.app import TriptychApp
        from lectern.dialogs import Pick
        from lectern.snapshot import _text
        from textual.widgets import OptionList

        app = TriptychApp(
            start="day",
            intent={"calendar": "postconciliar", "date": "2027-02-26", "ordinary": True},
            today=dt.date(2027, 2, 26),
        )
        async with app.run_test(size=(140, 40)) as pilot:
            await self.settle(app, pilot)
            await pilot.press("comma")
            await self.settle(app, pilot)
            self.assertIsInstance(app.screen, Pick)
            self.assertIsNotNone(app.screen.query_one(OptionList).highlighted)
            drawn = _text(app, styles=False)
            self.assertIn("Read source texts", drawn)
            self.assertIn("[Ctrl+O]", drawn)
            self.assertIn("open", drawn)
            await pilot.press("escape", "s")
            await self.settle(app, pilot)
            self.assertIsInstance(app.screen, Pick)
            self.assertTrue(app.screen.sections)
            labels = [str(lbl) for _, lbl in app.screen.options]
            pray_matches = [lbl for lbl in labels if "Pray (optional)" in lbl]
            self.assertEqual(len(pray_matches), 1, labels)
            self.assertTrue(any(lbl.startswith("IV — not settled for this day") for lbl in labels), labels)

    async def test_read_mode_study_omits_ordinary_advisory_and_uses_contextual_tabs(self) -> None:
        from lectern.app import TriptychApp
        from lectern.dialogs import StudyDialog

        app = TriptychApp(
            start="day",
            intent={"calendar": "roman-1962", "date": "2026-05-24"},
            today=dt.date(2026, 5, 24),
        )
        async with app.run_test(size=(140, 40)) as pilot:
            await self.settle(app, pilot)
            await pilot.press("d")
            await self.settle(app, pilot)
            self.assertIsInstance(app.screen, StudyDialog)
            body = app.screen.body.plain
            self.assertNotIn("A pre-1955 lay hand missal's Ordinary", body)
            self.assertIn("Study overview", body)
            await pilot.press("2")
            await self.settle(app, pilot)
            self.assertIn("Introit", app.screen.body.plain)

    async def test_wide_navigation_rail_stays_open_when_picking_formulary_and_folds_in_day_compare(self) -> None:
        from lectern.app import TriptychApp
        from lectern.surface import shown

        app = TriptychApp(start="propers", intent={"calendar": "roman-1962"}, today=dt.date(2026, 5, 24))
        async with app.run_test(size=(140, 40)) as pilot:
            await self.settle(app, pilot)
            await pilot.press("enter")
            await self.settle(app, pilot)
            self.assertTrue(shown(app.query_one("#propers-left")))
            self.assertIsNotNone(app.current().reading)

        app2 = TriptychApp(start="day", intent={"calendar": "roman-1962", "date": "2026-10-25"},
                           today=dt.date(2026, 10, 25))
        async with app2.run_test(size=(140, 40)) as pilot:
            await self.settle(app2, pilot)
            self.assertTrue(shown(app2.query_one("#day-left")))
            await pilot.press("v")
            await self.settle(app2, pilot)
            self.assertFalse(shown(app2.query_one("#day-left")))

    async def test_topbar_preserves_surface_accent_and_month_keyboard_preview_works(self) -> None:
        from lectern.app import TriptychApp
        from lectern.month import Month
        from textual.widgets import Static

        app = TriptychApp(start="day", intent={"calendar": "postconciliar", "date": "2026-11-13"},
                          today=dt.date(2026, 11, 13))
        async with app.run_test(size=(140, 40)) as pilot:
            await self.settle(app, pilot)
            svg = app.export_screenshot()
            self.assertIn("#c9a227", svg.lower())
            # IGMR 363 weekday uses quiet · rather than alarming ?
            month_widget = app.query_one(Month)
            mark = app.current().mark(dt.date(2026, 11, 13))
            self.assertIsNotNone(mark)
            self.assertEqual(mark[0], "·")
            month_widget.focus()
            await pilot.pause()
            await pilot.press("right", "right")
            await pilot.pause()
            self.assertEqual(month_widget.cursor, dt.date(2026, 11, 15))
            preview = str(app.query_one("#day-preview", Static).render())
            self.assertIn("Sun 15 Nov", preview)
            self.assertIn("Thirty-third", preview)

    async def test_propers_browse_christological_header_60x16_rows_and_where(self) -> None:
        from lectern.app import TopBar, TriptychApp
        from textual.widgets import OptionList

        app = TriptychApp(start="propers", intent={"calendar": "roman-1962"})
        async with app.run_test(size=(60, 16)) as pilot:
            await self.settle(app, pilot)
            self.assertIn("Roman Missal (1962)", app.query_one(TopBar).where)
            listing = app.query_one("#propers-list", OptionList)
            self.assertEqual(str(listing.get_option_at_index(0).prompt).strip().lower(), "christological")
            self.assertGreaterEqual(listing.region.height, 4)

    async def test_preference_persistence_round_trips_and_defers_to_explicit_intent(self) -> None:
        from lectern.app import TriptychApp
        from lectern.surfaces.day import Day

        with tempfile.TemporaryDirectory() as tmp:
            prefs_file = Path(tmp) / "lectern.json"
            app1 = TriptychApp(start="day", intent={"date": "2026-11-29"},
                               today=dt.date(2026, 11, 29), persist=True, prefs_path=prefs_file)
            async with app1.run_test(size=(120, 40)) as pilot:
                await self.settle(app1, pilot)
                await pilot.press("T", "o")
                await self.settle(app1, pilot)
                self.assertEqual(app1.theme, "triptych-vellum")
                self.assertEqual(app1.query_one(Day).orations, "en")
            self.assertTrue(prefs_file.is_file())

            # Second session restores saved theme & orations when not overridden by intent.
            app2 = TriptychApp(start="day", intent={"date": "2026-11-29"},
                               today=dt.date(2026, 11, 29), persist=True, prefs_path=prefs_file)
            async with app2.run_test(size=(120, 40)) as pilot:
                await self.settle(app2, pilot)
                self.assertEqual(app2.theme, "triptych-vellum")
                self.assertEqual(app2.query_one(Day).orations, "en")

            # Explicit URL/CLI intent overrides saved preferences (Vision Invariant #6).
            app3 = TriptychApp(start="day", intent={"date": "2026-11-29", "orations": "la"},
                               theme="triptych-compline", today=dt.date(2026, 11, 29),
                               persist=True, prefs_path=prefs_file)
            async with app3.run_test(size=(120, 40)) as pilot:
                await self.settle(app3, pilot)
                self.assertEqual(app3.theme, "triptych-compline")
                self.assertEqual(app3.query_one(Day).orations, "la")


if __name__ == "__main__":
    unittest.main()
