#!/usr/bin/env python3
"""Nobody following Mass on a phone loses the page or their place.

The browser tests serve the shipped Day and Propers controllers in the page the
site publishes (site header, `#main-content` wrapper and its skip link) over a
small made-up corpus, so they need Chromium and Node but no generated data. The
calendar arithmetic is the shipped module's; only `derive` is replaced, because
the rules it reads are data.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _cdp_drive import act, drive, wait

ROOT = Path(__file__).resolve().parents[2]
LITURGY = "src/web/browser/liturgy/"
DATA = "fixture-data/"
DAY = "/" + LITURGY + "day.html?data=/fixture-data"
PROPERS = "/" + LITURGY + "index.html?data=/fixture-data"
PLACE = ROOT / LITURGY / "reader-place.js"

NAMES = {"advent-1": "First Sunday of Advent", "advent-2": "Second Sunday of Advent",
         "advent-3": "Third Sunday of Advent", "feria": "a feria of Advent",
         "nativity": "The Nativity"}
LUCY = "S. Luciae V. et M."
PARTS = ("Entrance Antiphon", "Collect", "Prayer over the Offerings", "Communion Antiphon",
         "Prayer after Communion")


def mass(key: str) -> dict:
    def propers(form: str) -> list[dict]:
        return [{
            **({} if form == "Mass" else {"form_id": form}), "name": part, "source": "composed", "lang": "la",
            "text": f"{NAMES[key]} {form} {part}. " + "Deus, qui nobis dedisti. " * 60,
        } for part in PARTS]
    row = {"key": key, "kind": "seasonal", "name": NAMES[key], "season": "advent",
           "date": None, "registry": key, "takes_from": None, "common_from": None,
           "common_sets": None, "text_status": None}
    if key == "nativity":
        row["forms"] = [{"id": one, "name": f"Mass {one}", "ordinal": n, "propers": propers(one)}
                        for n, one in enumerate(("night", "dawn", "day"), 1)]
        row["propers"] = [one for form in row["forms"] for one in form["propers"]]
        return row
    return {**row, "propers": propers("Mass")}


def structure(calendar: str) -> dict:
    return {"schema": "triptych-propers-structure/v1", "calendar": calendar, "edition": calendar,
            "numbering": "hebrew", "translations": [], "masses": [mass(key) for key in NAMES] + (
                [{**mass("feria"), "key": "lucy", "name": LUCY, "registry": "lucy",
                  "titles": {"la": "Sanctae Luciae Virginis et Martyris"}}] if calendar == "roman-1962" else [])}


# Sundays of the fixture's Advent have their own Mass; every other day is a feria.
# On 14 December the older book alone leaves two Masses open.
DERIVE = """
;(function (root) {
  const held = root.MassAssembly;
  const days = {'2026-11-29': 'advent-1', '2026-12-06': 'advent-2', '2026-12-13': 'advent-3',
    '2026-12-25': 'nativity'};
  const names = %s;
  root.MassAssembly = Object.freeze(Object.assign({}, held, {derive(input) {
    const key = days[input.date] || 'feria';
    const row = {id: key, key: key, name: names[key], label: names[key], state: 'said',
      why: 'the fixture appoints it', formulary: {kind: 'own', key: key, name: names[key]}};
    const two = input.date === '2026-12-14' && input.rubrics.calendar === 'roman-1962' &&
      [['feria', names.feria], ['lucy', %s]].map(([id, name]) => ({id, key: id, name, label: name,
        state: 'option', why: 'the fixture allows it', formulary: {kind: 'own', key: id, name}}));
    return {date: input.date, weekday: held.weekdayOf(input.date), calendar: input.rubrics.calendar,
      edition: input.rubrics.calendar, advisory: '', season: 'advent', week: 1, liturgicalYear: null,
      options: [{option: null, settled: !two, unsettled: [],
        choice: two ? {id: 'two', what: 'the fixture leaves two Masses free', among: two} : null,
        winner: two ? null : row, candidates: two || [row],
        readable: two || [row], losers: [], orations: {}, ceilings: {}, season: 'advent'}]};
  }}));
}(globalThis));
""" % (json.dumps(NAMES), json.dumps(LUCY))


def published(page: str) -> str:
    """The page as the site build publishes it, around the reader's own markup."""
    source = (ROOT / LITURGY / page).read_text(encoding="utf-8")
    link = 'class="skip-link" href="#reader-document"'
    assert source.count(link) == 1
    source = source.replace(link, 'class="skip-link" href="#main-content"')
    source = source.replace("</a>\n", '</a>\n<header class="site-header"><a href="/">Site</a></header>\n'
                            '<div id="main-content" class="page-shell" tabindex="-1">\n', 1)
    source = source.replace('<link rel="stylesheet"', '<link rel="stylesheet" href="/assets/site.css">\n'
                            '<link rel="stylesheet"', 1)
    return source.replace("<script", '</div>\n<footer class="site-footer">Site</footer>\n<script', 1)


def responses() -> dict[str, str]:
    editions = ("postconciliar", "roman-1962")
    rows = [{"calendar": one, "edition": one, "edition_short": one} for one in editions]
    held = {
        DATA + "bibles.json": {"bibles": [{"id": "douay-rheims", "label": "Douay-Rheims", "language": "en",
                                           "numbering": "vulgate", "psalter": "gallican", "loci": "vulgate"}]},
        DATA + "structure/rubrics/index.json": {"calendars": rows},
        DATA + "structure/propers/index.json": {"default": "postconciliar", "missals": [
            {"id": one, "edition": one, "edition_short": one} for one in editions]},
        DATA + "structure/ordinary/index.json": {"calendars": []},
    }
    for one in editions:
        held[DATA + f"structure/rubrics/{one}.json"] = {"calendar": one, "edition": one}
        held[DATA + f"structure/propers/{one}.json"] = structure(one)
        for year in (2026, 2027):
            held[DATA + f"structure/calendar/{one}/{year}.json.gz"] = {
                "calendar": one, "civil_year": year, "days": {}}
    text = {path: json.dumps(value) for path, value in held.items()}
    text[DATA + "blank.html"] = "<!doctype html><title>Elsewhere</title>"
    text["assets/site.css"] = (ROOT / "release/public-alpha/assets/site.css").read_text(encoding="utf-8")
    text[LITURGY + "day.html"] = published("day.html")
    text[LITURGY + "index.html"] = published("index.html")
    text[LITURGY + "assembly-model.js"] = (
        ROOT / LITURGY / "assembly-model.js").read_text(encoding="utf-8") + DERIVE
    return text


STATE = """(() => {
  const day = Boolean(window.dayReaderDebug), debug = window.dayReaderDebug || window.propersReaderDebug;
  const notice = document.querySelector('.reader-notice');
  const shown = node => node && !node.hidden && node.getClientRects().length > 0;
  return {
    title: document.querySelector('.reader-identity h1').textContent,
    date: document.getElementById('celebration-date')?.textContent,
    hash: location.hash, y: Math.round(scrollY), height: document.documentElement.scrollHeight,
    busy: document.getElementById('reader-document').getAttribute('aria-busy'),
    reading: document.getElementById('reader-document').textContent,
    outcome: debug.outcome, error: debug.error, state: Boolean(debug.state),
    field: document.getElementById('reader-date')?.value,
    stepsLive: day && !document.getElementById('next-date').disabled &&
      !document.querySelector('.day-step-controls').hidden,
    focus: document.activeElement.id || document.activeElement.dataset.choiceOption ||
      document.activeElement.tagName,
    open: document.querySelector('dialog[open]')?.id || null,
    notice: shown(notice) ? notice.textContent : null,
    status: document.querySelector('.reader-status')?.textContent || null,
    recoveries: [...document.querySelectorAll('#reader-document .reader-recovery')].map(n => n.textContent),
    loads: Object.keys(debug.loads).length, renders: debug.renders
  };
})()"""
READER = "(window.dayReaderDebug || window.propersReaderDebug)"
READY = READER + "?.ready && document.querySelector('#reader-document[aria-busy=false]')"


def opening(url: str, name: str) -> list[dict]:
    return [{"do": "navigate", "url": "/fixture-data/blank.html"}, {"do": "navigate", "url": url},
            wait(READY), act(STATE, name)]


def doing(expression: str, name: str) -> list[dict]:
    """Do something that renders, and wait for that render."""
    return [act(f"window.before = {READER}.renders; {expression}; true"),
            wait(f"{READY} && {READER}.renders > window.before"), act(STATE, name)]


def pause(ms: int = 260) -> dict:
    return {"do": "sleep", "ms": ms}


def click(selector: str) -> str:
    return f"document.querySelector({json.dumps(selector)}).click()"


def scroll(top: int) -> dict:
    return act(f"scrollTo({{top: {top}, behavior: 'instant'}}); true")


def play(acts: list[dict], **plan) -> dict:
    """Run one scenario. `TRIPTYCH_READER_FILES` serves other controllers in
    place of these, to show that a test fails on the code it was written for."""
    files = json.loads(os.environ.get("TRIPTYCH_READER_FILES", "{}"))
    held = {**responses(), **plan.pop("responses", {})}
    for path in files:
        held.pop(path, None)
    return drive({"responses": held, "files": files, "acts": acts, **plan})


ADVENT = "date=2026-12-06&missal=postconciliar"


@unittest.skipUnless(shutil.which("node"), "Chromium driver needs Node")
class ReaderKeepsThePageTest(unittest.TestCase):
    maxDiff = None

    def same_reading(self, before, after, *, place=True):
        for part in ("title", "date", "hash", "reading", "outcome", *(["y"] if place else [])):
            if part in before:
                self.assertEqual(after[part], before[part], part)

    def test_the_published_skip_link_never_replaces_the_mass(self):
        for url in (DAY + "#" + ADVENT, PROPERS + "#missal=postconciliar&type=seasonal&mass=advent-2"):
            with self.subTest(url=url):
                seen = play([
                    *opening(url, "before"),
                    act(click(".skip-link") + "; true"), pause(500), act(STATE, "skipped"),
                    act("location.hash = '#main-content'; true"), pause(500), act(STATE, "fragment"),
                    *opening(url + "&main-content=", "carried"),
                ])
                self.same_reading(seen["before"], seen["skipped"], place=False)
                self.assertEqual(seen["skipped"]["focus"], "reader-document")
                for part in ("title", "reading", "outcome", "state"):
                    self.assertEqual(seen["fragment"][part], seen["before"][part], part)
                self.assertNotIn("main-content", seen["fragment"]["hash"])

    def test_a_date_is_typed_whole_and_opens_on_enter(self):
        def typed(digits: str) -> list[dict]:
            return [{"do": "key", "key": one, "code": "Digit" + one, "text": one,
                     "virtualKeyCode": 48 + int(one)} for one in digits]
        enter = {"do": "key", "key": "Enter", "code": "Enter", "text": "\r", "virtualKeyCode": 13}
        field = ("(() => { const at = document.getElementById('reader-date');"
                 " return [at.value, dayReaderDebug.renders, document.querySelector('dialog[open]')?.id]; })()")
        seen = play([
            *opening(DAY + "#" + ADVENT, "before"),
            act(click("[data-reader-action=date]") + "; document.getElementById('reader-date').focus(); true"),
            act(field, "open"), *typed("12132026"), act(field, "typed"),
            act("window.before = dayReaderDebug.renders; true"), enter,
            wait(f"{READY} && dayReaderDebug.renders > window.before"), act(STATE, "after"),
            act(click("[data-reader-action=date]") + "; document.getElementById('reader-date').focus(); true"),
            *typed("122420"), enter, pause(), act(field, "short"),
        ])
        self.assertEqual(seen["typed"], ["2026-12-13", seen["open"][1], "date-surface"])
        self.assertEqual(seen["after"]["date"], "Sunday 13 December 2026")
        # Half a year is no date to open.
        self.assertEqual(seen["short"][1:], [seen["after"]["renders"], "date-surface"])

    def test_a_first_visit_says_which_missal_this_is_until_the_reader_chooses(self):
        line = ("(() => { const at = document.querySelector('.reader-first'); return !at || at.hidden ? null : "
                "[at.querySelector('p').textContent, Array.from(at.querySelectorAll('button')).filter(one => "
                "one.getClientRects().length).map(one => one.textContent + (one.getAttribute('aria-pressed') === 'true' "
                "? '*' : ''))]; })()")
        press = ("Array.from(document.querySelectorAll('.reader-first button'))"
                 ".find(one => one.textContent === '%s').click(); true")
        saved = "JSON.parse(localStorage.getItem('triptych:liturgy:preferences:v1') || '{}')"
        again = [*opening(DAY + "#date=2026-12-13", "later"), pause(600)]
        seen = play([
            *opening(DAY + "#date=2026-12-06", "before"), pause(600), act(line, "first"),
            act(press % "Latin"), pause(), act(line, "language"), act(saved, "savedLanguage"),
            act(press % "Present Missal (2008)"), pause(), act(line, "missal"), act(saved, "savedMissal"),
            act("document.activeElement.id", "focus"), *again, act(line, "again"),
            act("localStorage.clear(); true"), *again, act(line, "asked"),
            act(press % "Keep this"), act(line, "kept"), act(saved, "savedAll"),
            act("localStorage.clear(); true"), *opening(DAY + "#" + ADVENT, "named"), pause(600), act(line, "shared"),
        ])
        reading = "You are reading the postconciliar, with the prayers in Latin and Scripture in English."
        missals = ["Present Missal (2008)*", "Missal of 1962"]
        self.assertEqual(seen["first"], [reading, [*missals, "English", "Latin", "Both", "Keep this"]])
        self.assertEqual(seen["language"], [reading, [*missals, "Keep this"]], "an answered part goes")
        self.assertEqual(seen["savedLanguage"]["orations"], "la")
        self.assertNotIn("missal", seen["savedLanguage"])
        self.assertIsNone(seen["missal"])
        self.assertEqual(seen["savedMissal"]["missal"], "postconciliar")
        self.assertEqual(seen["focus"], "reader-document")
        self.assertIsNone(seen["again"], "a chosen missal is not asked about again")
        self.assertEqual(seen["asked"], seen["first"])
        self.assertIsNone(seen["kept"])
        self.assertEqual({key: seen["savedAll"][key] for key in ("missal", "bible", "orations")},
                         {"missal": "postconciliar", "bible": "douay-rheims", "orations": "la"})
        self.assertIsNone(seen["shared"], "an address that names its missal stands as it is")

    def test_the_side_panels_open_and_close_by_keyboard(self):
        key = {name: {"do": "key", "key": name, "code": name, "virtualKeyCode": code}
               for name, code in (("Escape", 27), ("Tab", 9))}
        at = ("(() => { const at = document.activeElement; return [at.id || at.textContent || at.tagName, "
              "[...document.querySelectorAll('[data-workspace-panel]')].map(one => !one.hidden)]; })()")
        button = "document.querySelector('[aria-controls=workspace-%s-wing]')"
        seen = play([
            *opening(DAY + "#" + ADVENT, "before"),
            *[step for name in ("contents", "inspector") for step in (
                act(f"{button % name}.focus(); {button % name}.click(); true"), act(at, name),
                key["Tab"], act(f"document.getElementById('workspace-{name}-wing').contains(document.activeElement)",
                                name + "Tab"),
                key["Escape"], act(at, name + "Closed"))],
        ])
        self.assertEqual(seen["contents"], ["workspace-contents-wing", [True, False]])
        self.assertEqual(seen["contentsClosed"], ["Contents", [False, False]])
        self.assertEqual(seen["inspector"], ["workspace-inspector-wing", [False, True]])
        self.assertEqual(seen["inspectorClosed"], ["Sources", [False, False]])
        self.assertTrue(seen["contentsTab"] and seen["inspectorTab"])

    def test_the_missal_menu_does_not_deny_a_version_before_a_mass_is_chosen(self):
        menu = ("(() => { document.querySelector('.ws-witness-chip').click(); const text = "
                "document.querySelector('.workspace-popover:not([hidden])').textContent;"
                " document.querySelector('.ws-witness-chip').click(); return text; })()")
        seen = play([
            *opening(DAY + "#date=2026-12-25&missal=postconciliar", "choice"), act(menu, "open"),
            *doing(click("[data-choice-option=dawn]"), "chosen"), act(menu, "after"),
        ])
        self.assertEqual(seen["choice"]["outcome"], "unresolved")
        self.assertIn("Choose a Mass first.", seen["open"])
        self.assertNotIn("No English version", seen["open"])
        self.assertIn("No English version of these prayers is held.", seen["after"])

    def test_quick_steps_each_count(self):
        """Five steps, four of them asked for while the new year is still loading."""
        seen = play([
            *opening(DAY + "#date=2026-12-31&missal=postconciliar", "before"),
            act("(async () => { for (let i = 0; i < 5; i += 1) { document.getElementById('next-date').click();"
                " await new Promise(done => setTimeout(done, 60)); } })()"),
            wait("document.getElementById('celebration-date').textContent.includes('2027')"),
            wait(READY), pause(600), act(STATE, "after"),
        ], delays=[{"match": "2027.json", "ms": 900}])
        self.assertEqual(seen["after"]["field"], "2027-01-05")
        self.assertEqual(seen["after"]["date"], "Tuesday 5 January 2027")
        self.assertEqual(seen["after"]["outcome"], "ready")

    def test_the_mass_stays_until_the_next_is_ready_and_then_opens_at_its_top(self):
        seen = play([
            *opening(DAY + "#date=2026-12-31&missal=postconciliar", "before"), scroll(300), pause(),
            act(click("#next-date") + "; true"), pause(80), act(STATE, "waiting"),
            wait(READY + " && location.hash.includes('2027-01-01') && "
                 "document.getElementById('celebration-date').textContent.includes('2027')"),
            act(STATE, "after"),
        ], delays=[{"match": "2027.json", "ms": 500}])
        self.assertEqual(seen["waiting"]["busy"], "true")
        self.assertEqual(seen["waiting"]["reading"], seen["before"]["reading"])
        self.assertEqual(seen["waiting"]["y"], 300)
        self.assertEqual(seen["waiting"]["field"], "2027-01-01")
        self.assertEqual(seen["after"]["y"], 0)
        self.assertEqual(seen["after"]["date"], "Friday 1 January 2027")

    def test_a_failed_step_keeps_the_mass_and_can_be_tried_again(self):
        block = {"do": "network", "urls": ["*2027.json*"]}
        seen = play([
            *opening(DAY + "#date=2026-12-31&missal=postconciliar", "before"), scroll(300), pause(), block,
            act(click("#next-date") + "; true"),
            wait("document.querySelector('.reader-notice button')"), wait(READY), act(STATE, "failed"),
            {"do": "network", "urls": []},
            *doing(click(".reader-notice button"), "retried"),
        ])
        failed = seen["failed"]
        for part in ("title", "date", "reading", "outcome", "y"):
            self.assertEqual(failed[part], seen["before" if part != "y" else "failed"][part], part)
        self.assertEqual(failed["y"], 300)
        self.assertIn("Friday 1 January 2027 could not be opened.", failed["notice"])
        self.assertNotIn("json", failed["notice"])
        self.assertEqual(failed["field"], "2027-01-01")
        self.assertTrue(failed["stepsLive"])
        self.assertEqual(seen["retried"]["date"], "Friday 1 January 2027")
        self.assertIsNone(seen["retried"]["notice"])

    def test_compare_that_does_not_open_leaves_the_address_of_the_page_that_stands(self):
        compare = ("date=2026-12-06&missal=postconciliar&mode=compare&compare=recension"
                   "&peer-missal=roman-1962&territory=universal")
        seen = play([
            *opening(DAY + "#" + ADVENT, "before"),
            {"do": "network", "urls": ["*reader-comparison.js*"]},
            act(f"location.hash = {json.dumps(compare)}; true"),
            wait("document.querySelector('.reader-notice button')"), wait(READY), act(STATE, "failed"),
            {"do": "network", "urls": []},
            *doing(click(".reader-notice button"), "retried"),
            act("document.querySelectorAll('.compare-unit').length", "units"),
        ])
        self.same_reading(seen["before"], seen["failed"], place=False)
        self.assertIn("could not be opened. The site did not send a usable answer.", seen["failed"]["notice"])
        self.assertIsNone(seen["retried"]["notice"])
        self.assertIn("mode=compare", seen["retried"]["hash"])
        self.assertEqual(seen["units"], len(PARTS))

    def test_compare_asks_which_mass_where_a_book_has_several(self):
        seen = play([
            *opening(DAY + "#date=2026-12-25&missal=postconciliar&mode=compare&compare=recension"
                     "&peer-missal=roman-1962&territory=universal", "open"),
            act("[...document.querySelectorAll('.compare-choices [data-compare-side]')]"
                ".map(n => n.querySelectorAll('.candidate-choice-option').length)", "offers"),
            *doing("document.querySelectorAll('.compare-choices [data-choice-option=dawn]')[1].click()", "one"),
            *doing(click(".compare-choices [data-choice-option=night]"), "both"),
            act("document.querySelectorAll('.compare-unit').length", "units"),
            *doing(click("#next-date"), "next"),
        ])
        self.assertEqual(seen["open"]["outcome"], "unresolved")
        self.assertEqual(seen["offers"], [3, 3])
        self.assertIn("peer-mass=nativity&peer-form=dawn", seen["one"]["hash"])
        self.assertNotRegex(seen["one"]["hash"], "&mass=")
        self.assertEqual((seen["both"]["outcome"], seen["units"]), ("ready", len(PARTS)))
        self.assertIn("&mass=nativity&form=night", seen["both"]["hash"])
        # The Mass of one day is no choice for the next.
        self.assertNotRegex(seen["next"]["hash"], "peer-mass|peer-form|&mass=")
        self.assertEqual(seen["next"]["outcome"], "ready")

    def test_compare_names_the_masses_of_the_second_book_by_its_own_titles(self):
        seen = play([
            *opening(DAY + "#date=2026-12-14&missal=postconciliar&mode=compare&compare=recension"
                     "&peer-missal=roman-1962&territory=universal", "open"),
            act("document.querySelector('.compare-choices').innerText", "asked"),
        ])
        self.assertEqual(seen["open"]["outcome"], "unresolved")
        self.assertIn("Sanctae Luciae Virginis et Martyris", seen["asked"])
        self.assertNotIn(LUCY, seen["asked"])

    def test_an_unpublished_year_is_said_in_plain_words(self):
        seen = play(opening(DAY + "#date=2015-05-05&missal=postconciliar", "refused"))["refused"]
        self.assertIn("has not been published here for 2015", seen["reading"])
        self.assertEqual(seen["recoveries"], ["Open today with my settings"])
        self.assertEqual(seen["field"], "2015-05-05")
        self.assertTrue(seen["stepsLive"])

    def test_one_stale_setting_is_refused_with_a_way_on(self):
        for stale in ("bible=nope", "mode=zzz", "mass=nonesuch", "orations=xx", "location=proper/none"):
            with self.subTest(stale=stale):
                seen = play([*opening(DAY + "#" + ADVENT + "&" + stale, "refused"),
                             *doing(click("#reader-document .reader-recovery"), "opened")])
                self.assertEqual(seen["refused"]["recoveries"],
                                 ["Open Sunday 6 December 2026 without that setting",
                                  "Open today with my settings"])
                self.assertEqual(seen["opened"]["title"], NAMES["advent-2"])
                self.assertNotIn(stale.split("=")[1], seen["opened"]["hash"])

    def test_a_propers_link_needs_only_its_mass(self):
        seen = play([*opening(PROPERS + "#missal=postconciliar&mass=advent-1", "short"),
                     *opening(PROPERS + "#missal=postconciliar&mass=nonesuch", "refused"),
                     act("[...document.querySelectorAll('#browse-surface select')].some(n => !n.disabled "
                         "&& n.options.length > 1)", "browse")])
        self.assertEqual(seen["short"]["title"], NAMES["advent-1"])
        self.assertIn("type=seasonal", seen["short"]["hash"])
        self.assertEqual(seen["refused"]["outcome"], "invalid")
        self.assertTrue(seen["browse"], "Browse stays usable after a refusal")

    def test_reload_and_back_return_to_the_place(self):
        seen = play([
            *opening(DAY + "#" + ADVENT, "before"), scroll(500), pause(500), act(STATE, "reading"),
            {"do": "reload"}, wait(READY), pause(400), act(STATE, "reloaded"),
            *doing(click("#next-date"), "next"),
            *doing("history.back()", "back"), pause(400), act(STATE, "back"),
        ])
        self.assertEqual(seen["reading"]["y"], 500)
        self.assertAlmostEqual(seen["reloaded"]["y"], 500, delta=2)
        self.assertEqual(seen["next"]["y"], 0)
        self.assertAlmostEqual(seen["back"]["y"], 500, delta=2)

    def test_one_status_region_names_the_day_and_its_mass(self):
        seen = play([*opening(DAY + "#" + ADVENT, "before"), *doing(click("#next-date"), "after"),
                     act("[...document.querySelectorAll('[role=status],[aria-live]')]"
                         ".filter(n => n.textContent.includes('December')).length", "regions")])
        self.assertIn("Monday 7 December 2026. A feria of Advent.", seen["after"]["status"])
        self.assertEqual(seen["after"]["title"], "A feria of Advent")
        self.assertEqual(seen["regions"], 1)

    def test_arrow_keys_step_only_from_the_top(self):
        key = {"do": "key", "key": "ArrowRight", "code": "ArrowRight", "virtualKeyCode": 39}
        seen = play([*opening(DAY + "#" + ADVENT, "before"), scroll(400), pause(), key, pause(400),
                     act(STATE, "reading"), scroll(0), pause(), key,
                     wait("location.hash.includes('2026-12-07')"), wait(READY), act(STATE, "top")])
        self.assertIn("2026-12-06", seen["reading"]["hash"])
        self.assertEqual(seen["top"]["date"], "Monday 7 December 2026")

    def test_a_display_option_leaves_its_sheet_open(self):
        events = "[...document.querySelectorAll('#reader-document [data-semantic-event-id]')]"
        read = (f"(window.held = window.held || {events}.find(n => n.getBoundingClientRect().bottom > 120)?.dataset.semanticEventId,"
                f" [window.held, Math.round({events}.find(n => n.dataset.semanticEventId === window.held)?.getBoundingClientRect().top)])")
        seen = play([*opening(DAY + "#" + ADVENT, "before"), scroll(400), pause(), act(read, "place"),
                     act(click("[data-reader-settings-open]") + "; true"), pause(),
                     act("document.getElementById('settings-view-missal').focus(); true"),
                     *doing(click("#settings-view-missal"), "after"), pause(), act(read, "kept")])
        self.assertEqual((seen["after"]["open"], seen["after"]["focus"]), ("settings-surface", "settings-view-missal"))
        self.assertIn("mode=missal", seen["after"]["hash"])
        self.assertTrue(seen["place"][0])
        self.assertAlmostEqual(seen["kept"][1], seen["place"][1], delta=40, msg="the same part of the Mass stays at hand")

    def test_why_this_mass_opens_once_and_only_when_asked_for(self):
        shown = ("[document.querySelector('.day-reasoning')?.open, (box => Boolean(box && box.top >= 0 && box.top < innerHeight))"
                 "(document.querySelector('.day-reasoning')?.getBoundingClientRect())]")
        def mode(name):
            return click("[data-reader-action=mode]") + "; " + click(f"[data-mode={name}]")
        seen = play([*opening(DAY + "#" + ADVENT, "before"), scroll(500), pause(),
                     act(click("[data-reader-settings-open]") + "; true"), pause(),
                     *doing(click("#settings-why"), "asked"), pause(), act(STATE, "asked"),
                     act(click("[data-settings-close]") + "; true"), pause(), act(shown, "opened"), scroll(500), pause(),
                     *doing(mode("study"), "study"), *doing(mode("read"), "read"), pause(), act(shown, "returned")])
        self.assertEqual(seen["asked"]["open"], "settings-surface", "one setting leaves the others at hand")
        self.assertEqual(seen["opened"], [True, True], "closing Settings leaves the reader at the explanation")
        self.assertLess(seen["asked"]["y"], 500)
        self.assertEqual(seen["returned"][1], False, "a change of view is not a new request for it")

    def test_each_christmas_mass_opens_in_one_step(self):
        seen = play([*opening(DAY + "#date=2026-12-25&missal=postconciliar", "choice"),
                     act("[...document.querySelectorAll('[data-choice-option]')].map(n => [n.tagName,"
                         " n.dataset.choiceOption])", "options"),
                     *doing(click("[data-choice-option=dawn]"), "dawn")])
        self.assertEqual(seen["options"], [["BUTTON", one] for one in ("night", "dawn", "day")])
        self.assertIn("form=dawn", seen["dawn"]["hash"])
        self.assertIn("The Nativity dawn Collect", seen["dawn"]["reading"])


    def test_a_step_away_and_back_opens_the_mass_that_was_chosen(self):
        seen = play([
            *opening(DAY + "#date=2026-12-25&missal=postconciliar", "before"),
            *doing(click("[data-choice-option=dawn]"), "chosen"), *doing(click("#next-date"), "next"),
            *doing(click("[data-day-step=prev]"), "back"),
            *doing(click("[data-day-step=prev]"), "earlier"),
        ])
        self.assertEqual(seen["before"]["outcome"], "unresolved")
        self.assertNotRegex(seen["next"]["hash"], "&(?:mass|form)=")
        self.assertIn("&mass=nativity&form=dawn", seen["back"]["hash"])
        self.assertEqual(seen["back"]["reading"], seen["chosen"]["reading"])
        self.assertNotRegex(seen["earlier"]["hash"], "&(?:mass|form)=")

    def test_a_link_that_names_a_place_still_opens_there(self):
        """The remembered place is for coming back; a link's own place wins."""
        seen = play([
            *opening(DAY + "#" + ADVENT, "before"), scroll(300), pause(500),
            act("[...document.querySelectorAll('#reader-document [data-semantic-event-id]')].at(-1)"
                ".dataset.semanticEventId", "last"),
            act("window.dayReaderDebug.state && true"),
            act("location.hash = location.hash + '&location=' + encodeURIComponent("
                "[...document.querySelectorAll('#reader-document [data-semantic-event-id]')].at(-1)"
                ".dataset.semanticEventId); true"),
            wait(READY), pause(700), act("location.href", "link"),
            {"do": "navigate", "url": "/fixture-data/blank.html"},
        ])
        fresh = play([{"do": "navigate", "url": "/fixture-data/blank.html"},
                      {"do": "navigate", "url": seen["link"][seen["link"].index("/src/"):]},
                      wait(READY), pause(500), act(STATE, "fresh"),
                      act("Math.round([...document.querySelectorAll('#reader-document "
                          "[data-semantic-event-id]')].at(-1).getBoundingClientRect().top)", "top"),
                      act("innerHeight", "screen")])
        self.assertGreater(fresh["fresh"]["y"], 600)
        self.assertLess(fresh["top"], fresh["screen"])

    def test_coming_back_online_opens_what_was_asked_for(self):
        seen = play([
            *opening(DAY + "#date=2026-12-31&missal=postconciliar", "before"),
            {"do": "network", "urls": ["*2027.json*"]},
            act(click("#next-date") + "; true"),
            wait("document.querySelector('.reader-notice button')"), wait(READY),
            {"do": "network", "urls": []},
            *doing("window.dispatchEvent(new Event('online'))", "online"),
        ])
        self.assertEqual(seen["online"]["date"], "Friday 1 January 2027")
        self.assertIsNone(seen["online"]["notice"])

    def test_a_part_of_the_reader_that_did_not_arrive_is_a_stated_error(self):
        for url in (DAY + "#" + ADVENT, PROPERS + "#missal=postconciliar&mass=advent-2"):
            with self.subTest(url=url):
                seen = play([
                    {"do": "network", "urls": ["*/oration-conclusions.js*"]},
                    {"do": "navigate", "url": url},
                    wait("document.querySelector('#reader-document .reader-recovery')"),
                    act("document.getElementById('reader-document').textContent", "text"),
                    act("document.getElementById('reader-document').getAttribute('aria-busy')", "busy"),
                ])
                self.assertIn("Part of this reader did not load", seen["text"])
                self.assertEqual(seen["busy"], "false")

    def test_the_focused_skip_link_is_in_front_of_the_masthead(self):
        for url in (DAY + "#" + ADVENT, PROPERS + "#missal=postconciliar&mass=advent-2"):
            with self.subTest(url=url):
                seen = play([*opening(url, "before"), {"do": "foreground"}, act("""(() => {
                  const link = document.querySelector('.skip-link'); link.focus();
                  if (!link.matches(':focus')) throw new Error('the page has no focus to show');
                  const box = link.getBoundingClientRect();
                  return document.elementFromPoint(box.left + box.width / 2, box.top + box.height / 2) === link;
                })()""", "front")])
                self.assertTrue(seen["front"])


@unittest.skipUnless(shutil.which("node"), "needs Node")
class VestmentColoursTest(unittest.TestCase):
    """The colour shown is the Mass's own, or the day's where it has no Mass."""

    def said(self, winner: dict, key: str | None, date: str) -> str:
        rubrics = {
            "keys": {
                "palm-sunday": {"colour": {"uses": [
                    {"colour": "red", "part": "Procession"}, {"colour": "violet", "part": "Mass"}]}},
                "advent-3": {"colour": {"uses": [
                    {"colour": "violet"}, {"colour": "rose", "optional": True}]}},
                "uncoloured": {}},
            "colours": {"days": {
                "epiphanytide-feria": {"uses": [{"colour": "green"}], "before": {
                    "date": "01-14", "uses": [{"colour": "white"}]}},
                "saturday_office": {"uses": [{"colour": "white"}]}}}}
        script = (f"const P=require({json.dumps(str(PLACE))});"
                  f"console.log(P.colourText(P.coloursOf({json.dumps(rubrics)},{json.dumps(winner)},"
                  f"{json.dumps(key)},{json.dumps(date)})))")
        return subprocess.run(["node", "-e", script], text=True, capture_output=True,
                              check=True).stdout.strip()

    def test_before_a_mass_is_chosen_the_colours_of_all_are_said_or_none(self):
        white, violet = ({"uses": [{"colour": one}]} for one in ("white", "violet"))
        parts = {"uses": [{"colour": "red", "part": "Procession"}, {"colour": "violet", "part": "Mass"}]}
        for offered, words in (([white, white], "White"), ([violet, white], "Violet or white"),
                               ([parts], "Red (Procession), violet (Mass)"), ([parts, white], ""),
                               ([white, None], ""), ([], "")):
            script = (f"const P=require({json.dumps(str(PLACE))});"
                      f"console.log(P.colourText(P.eitherColour({json.dumps(offered)})))")
            self.assertEqual(subprocess.run(["node", "-e", script], text=True, capture_output=True,
                                            check=True).stdout.strip(), words)

    def test_a_mass_has_its_own_colours_and_a_feria_the_days(self):
        feria = {"id": "implied:epiphanytide-feria"}
        for winner, key, date, words in (
                ({"id": "x"}, "palm-sunday", "2027-03-21", "Red (Procession), violet (Mass)"),
                ({"id": "x"}, "advent-3", "2027-12-12", "Violet or rose"),
                (feria, None, "2027-01-12", "White"),
                (feria, None, "2027-01-20", "Green"),
                ({"id": "implied:x", "office": {}}, None, "2027-07-10", "White"),
                ({"id": "x"}, "uncoloured", "2027-07-10", "")):
            with self.subTest(key=key, date=date):
                self.assertEqual(self.said(winner, key, date), words)


class LandmarksTest(unittest.TestCase):
    """Each named place is a stable key of the edition's own Ordinary inventory."""

    def test_every_landmark_is_in_the_inventory_of_its_editions(self):
        marks = json.loads(subprocess.run(
            ["node", "-e", f"console.log(JSON.stringify(require({json.dumps(str(PLACE))}).LANDMARKS))"],
            text=True, capture_output=True, check=True).stdout)
        for edition, family in (("roman-1962", "roman"), ("roman-pre-1955", "roman"),
                                ("postconciliar", "postconciliar")):
            inventory = (ROOT / f"src/sources/inventories/{edition}-ordo-missae-v1.toml").read_text(
                encoding="utf-8")
            named = [mark for mark in marks if mark.get(family)]
            self.assertGreaterEqual(len(named), 12, edition)
            for mark in named:
                with self.subTest(edition=edition, landmark=mark["en"]):
                    self.assertTrue(any(f'"{key.split("/")[-1]}"' in inventory or f'"{key}"' in inventory
                                        for key in mark[family]), mark[family])


if __name__ == "__main__":
    unittest.main()
