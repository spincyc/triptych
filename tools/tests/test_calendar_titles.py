"""Every celebration's English and Latin title, and the page that shows them."""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import read_json

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _calendar_titles  # noqa: E402
import _calendars  # noqa: E402

SOURCES = ROOT / "src/sources/calendars"
CALENDARS = ("roman-1962", "roman-pre-1955", "postconciliar")

NODE = r"""
const fs = require('fs'), vm = require('vm');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
class Node {
  constructor(tag) { this.tag = tag; this.kids = []; this.own = ''; this.className = ''; this.parent = null; }
  get textContent() { return this.own + this.kids.map(one => typeof one === 'string' ? one : one.textContent).join(''); }
  set textContent(value) { this.own = String(value); this.kids = []; }
  get classList() { return { contains: name => this.className.split(' ').includes(name) }; }
  get nextElementSibling() { return this.parent && this.parent.kids[this.parent.kids.indexOf(this) + 1] || null; }
  append(...rows) { rows.forEach(row => { if (row.tag) row.parent = this; this.kids.push(row); }); }
  appendChild(row) { this.append(row); return row; }
  after(row) { row.parent = this.parent; this.parent.kids.splice(this.parent.kids.indexOf(this) + 1, 0, row); }
  remove() { this.parent.kids.splice(this.parent.kids.indexOf(this), 1); this.parent = null; }
  removeAttribute(name) { delete this[name]; }
}
const document = { body: new Node('body'), getElementById: () => null, createElement: tag => new Node(tag) };
const window = { location: { search: '', hash: '' }, addEventListener() {} };
const context = vm.createContext({ window, document, console, URLSearchParams, setTimeout,
  history: { replaceState() {}, pushState() {} } });
context.globalThis = context;
vm.runInContext(fs.readFileSync('src/web/browser/shared/browser-core.js', 'utf8'), context);
const T = window.Triptych;
global.window = { Triptych: T };
global.document = document;
const Search = require('./src/web/browser/liturgy/proper-search.js');
const header = new Node('header'), h1 = new Node('h1');
header.append(h1, new Node('p'));
const out = { shown: [], found: {} };
for (const [languages, textDisplay, row] of input.shows) {
  T.useTitles({ masses: input.masses }, { languages: { orations: languages }, textDisplay });
  const tab = T.showTitle(h1, row);
  const aside = header.kids[1].classList.contains('celebration-aside') ? header.kids[1] : null;
  out.shown.push({ tab, heading: h1.textContent, lang: h1.lang || null, children: header.kids.length,
    aside: aside && aside.kids.filter(one => one.tag).map(one => [one.lang, one.textContent]) });
}
T.useTitles({ masses: input.masses }, { languages: { orations: 'en' } });
out.lines = input.masses.map(one => [false, true].map(bare => {
  const node = T.titleNode('span', one.name, null, bare);
  return [node.lang || null, node.textContent, node.kids.filter(kid => kid.tag).map(kid => kid.lang)];
}));
for (const query of input.queries) {
  out.found[query] = Search.find({ rows: input.masses }, query).map(one => one.row.key);
}
process.stdout.write(JSON.stringify(out));
"""

CHRISTMAS = {
    "key": "nativitate-domini-octave", "name": "In Nativitate Domini, with octave",
    "titles": {"la": "In Nativitate Domini", "en": "Christmas Day",
               "note": {"la": "Cum octava", "en": "With octave"}},
}
COMMON = {
    "key": "commune-unius-martyris-1", "name": "Commune Unius Martyris 1: Statuit",
    "titles": {"la": "Commune unius Martyris extra tempus paschale", "en": "Common of a Martyr Bishop",
               "note": {"la": "Pro Martyre Pontifice", "en": "First Mass"}, "incipit": "Statuit ei Dominus"},
}
CANDLEMAS = {
    "key": "candlemas", "name": "In Purificatione Beatae Mariae Virginis",
    "titles": {"la": "In Purificatione Beatae Mariae Virginis", "en": "Purification of the Blessed Virgin Mary"},
}
WEEKDAY = {"key": "ot-1-monday", "name": "Monday of the First Week in Ordinary Time",
           "titles": {"en": "Monday of the First Week in Ordinary Time"}}
UNTITLED = {"key": "plain", "name": "feria sine titulo"}


def show(shows: list, queries: tuple = ()) -> dict:
    run = subprocess.run(
        ["node", "-e", NODE], cwd=ROOT, text=True, capture_output=True, check=False,
        input=json.dumps({"masses": [CHRISTMAS, COMMON, CANDLEMAS, WEEKDAY, UNTITLED],
                          "shows": shows, "queries": list(queries)}))
    if run.returncode:
        raise AssertionError(run.stderr)
    return json.loads(run.stdout)


class TitleTableTests(unittest.TestCase):
    def test_tables_cover_every_mass_in_both_languages_or_list_the_gap(self) -> None:
        for calendar in CALENDARS:
            with self.subTest(calendar=calendar):
                keys = set(_calendars.mass_index(_calendars.load_document(SOURCES, calendar)))
                self.assertTrue(keys)
                self.assertEqual(_calendar_titles.problems(SOURCES, calendar, keys), [])
                self.assertEqual(set(_calendar_titles.titles_of(SOURCES, calendar)), keys)

    def test_a_missing_mixed_or_unsourced_title_is_reported(self) -> None:
        sources = {"missal": {"artifact": "x"}, "project": {"what": "x"}}
        check = _calendar_titles._check_title
        self.assertIsNone(check({"text": "In Nativitate Domini", "from": "missal", "at": 98}, "la", sources))
        for language, value in (
            ("la", {"text": "In Nativitate Domini, with octave", "from": "missal", "at": 98}),
            ("en", {"text": "Comm. of Saint Blase", "from": "missal", "at": 98}),
            ("la", {"text": "In Nativitate Domini", "from": "project"}),
            ("la", {"text": "In Nativitate Domini", "from": "missal"}),
            ("en", {"text": "Christmas Day", "from": "project", "at": 98}),
            ("en", {"text": "Christmas Day", "from": "elsewhere", "at": 98}),
        ):
            with self.subTest(value=value):
                self.assertIsNotNone(check(value, language, sources))


class ReaderDataTitleTests(unittest.TestCase):
    def test_every_openable_mass_has_a_title_that_tells_it_from_the_rest(self) -> None:
        for calendar in CALENDARS:
            masses = read_json(f"structure/propers/{calendar}.json", ROOT)["masses"]
            expected = _calendar_titles.titles_of(SOURCES, calendar)
            labels: Counter = Counter()
            for mass in masses:
                titles = mass.get("titles") or {}
                with self.subTest(calendar=calendar, key=mass["key"]):
                    self.assertEqual(titles, expected[mass["key"]])
                    self.assertTrue(titles.get("en") or titles.get("la"))
                for language in {"en", "la"} & set(titles):
                    labels[(language, titles[language], (titles.get("note") or {}).get(language),
                            titles.get("incipit"), mass.get("date"), mass.get("season"))] += 1
            self.assertEqual([label for label, count in labels.items() if count > 1], [], calendar)

    def test_the_calendar_names_no_day_without_a_title(self) -> None:
        """The day's rubrics carry a name alone; it must lead to one title."""
        for calendar in CALENDARS:
            titles: dict = {}
            for mass in read_json(f"structure/propers/{calendar}.json", ROOT)["masses"]:
                if mass["kind"] in {"votive", "occasional-prayers"}:
                    continue  # no day of the calendar names one
                titles.setdefault(mass["name"], []).append(mass["titles"])
            self.assertEqual([name for name, held in titles.items()
                              if any(one != held[0] for one in held)], [], calendar)


class ReaderTitleTests(unittest.TestCase):
    def test_the_heading_follows_the_language_switch(self) -> None:
        out = show([
            ["en", "selected", CHRISTMAS], ["la", "selected", CHRISTMAS],
            ["en", "latin-and-selected", CANDLEMAS], ["es", "selected", CANDLEMAS],
            ["en", "selected", CANDLEMAS],
        ])["shown"]
        english, latin, both, spanish, plain = out
        self.assertEqual((english["heading"], english["lang"], english["aside"]),
                         ("Christmas Day", "en", [["en", "With octave"]]))
        self.assertEqual((latin["heading"], latin["lang"], latin["aside"]),
                         ("In Nativitate Domini", "la", [["la", "Cum octava"]]))
        self.assertEqual(english["tab"], "Christmas Day (With octave)")
        # Both follows the page, which sets Latin first.
        self.assertEqual((both["lang"], both["aside"]), ("la", [["en", CANDLEMAS["titles"]["en"]]]))
        self.assertEqual((spanish["lang"], spanish["aside"]), ("en", [["la", CANDLEMAS["titles"]["la"]]]))
        # One quiet line at most, and none left behind.
        self.assertEqual([one["children"] for one in out], [3, 3, 3, 3, 2])
        self.assertIsNone(plain["aside"])

    def test_a_gap_shows_the_other_language_and_a_plain_name_stays(self) -> None:
        latin, both, plain, named = show([
            ["la", "selected", WEEKDAY], ["en", "latin-and-selected", WEEKDAY],
            ["la", "selected", UNTITLED], ["en", "selected", CHRISTMAS["name"]],
        ])["shown"]
        self.assertEqual((latin["heading"], latin["lang"]), (WEEKDAY["name"], "en"))
        self.assertEqual((both["heading"], both["lang"], both["aside"]), (WEEKDAY["name"], "en", None))
        self.assertEqual((plain["heading"], plain["lang"]), ("Feria sine titulo", None))
        self.assertEqual(named["heading"], "Christmas Day")

    def test_a_line_keeps_note_and_incipit_apart_and_in_their_language(self) -> None:
        lines = show([])["lines"]
        self.assertEqual(lines[1], [
            ["en", "Common of a Martyr Bishop (First Mass · Statuit ei Dominus)", ["la"]],
            ["en", "Common of a Martyr Bishop", []]])
        self.assertEqual(lines[4], [[None, "feria sine titulo", []]] * 2)

    def test_search_finds_a_day_by_either_title_or_its_name(self) -> None:
        found = show([], ("Christmas Day", "in nativitate domini", "with octave",
                          "purification of the blessed virgin", "purificatione beatae"))["found"]
        self.assertEqual(found["Christmas Day"][0], CHRISTMAS["key"])
        self.assertEqual(found["in nativitate domini"][0], CHRISTMAS["key"])
        self.assertEqual(found["with octave"], [CHRISTMAS["key"]])
        self.assertEqual(found["purification of the blessed virgin"], [CANDLEMAS["key"]])
        self.assertEqual(found["purificatione beatae"], [CANDLEMAS["key"]])


if __name__ == "__main__":
    unittest.main()
