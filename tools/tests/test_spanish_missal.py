"""Exercise the published Day and Propers entrances with local Spanish sources."""

import shutil
import unittest
from urllib.parse import parse_qsl

from tools.tests._cdp_drive import act, drive, wait
from tools.tests._product_data import browser_data_root
from _bible_reader import EDITIONS, SOURCE_ROOT, load_verses


DAY = "/src/web/browser/liturgy/day.html?data=/src/web/data"
PROPERS = "/src/web/browser/liturgy/index.html?data=/src/web/data"
SPANISH = "bible=torres-amat&orations=es"
USCCB = "https://bible.usccb.org/es/bible/lecturas/"
ADVENT = "date=2026-11-29&missal=postconciliar&" + SPANISH
READER = "(window.dayReaderDebug || window.propersReaderDebug)"
READY = READER + "?.ready && document.querySelector('#reader-document[aria-busy=false]')"
MISSAL = """document.querySelector('[data-reader-action=mode]').click();
            document.querySelector('[data-mode=missal]').click()"""

# Read the rendered words separately from the event's edition and passage
# metadata. A correct selection in the URL can still yield the wrong text.
SNAPSHOT = """(() => {
  const reader = window.dayReaderDebug || window.propersReaderDebug;
  const events = reader.semantic?.events || [];
  const slot = id => events.find(e => e.semanticSlot?.identity?.id === id);
  const node = event => document.querySelector('[data-semantic-event-id="' + event?.id + '"]');
  const gospel = node(slot('gospel'));
  const collect = node(slot('collect'));
  const notice = document.querySelector('.reader-spanish-notice[lang=es]');
  const sign = document.querySelector(
    '[data-semantic-event-id$="/signum-crucis"] .composed,' +
    '[data-semantic-event-id$="/in-nomine-patris"] .composed');
  function verses(section) {
    return [...section?.querySelectorAll('.passage[lang=es] .verse') || []].map(verse => {
      const copy = verse.cloneNode(true);
      copy.querySelectorAll('.verse-num, .visually-hidden').forEach(n => n.remove());
      return copy.textContent.trim();
    });
  }
  return {
    outcome: reader.outcome, error: reader.error, hash: location.hash.slice(1),
    readings: [...document.querySelectorAll('a[href*="/es/bible/lecturas/"]')].map(a => a.href),
    music: notice?.querySelector('a[href*="musica-para-el-misal-romano"]')?.href,
    notice: notice?.textContent || '',
    loadedOrdinary: !!reader.loads['structure/ordinary/postconciliar.json.gz'],
    ordinary: reader.state?.languages?.ordinary,
    sign: sign?.lang, signText: sign?.textContent,
    edition: document.querySelector('#reader-bible').selectedOptions[0]?.textContent,
    gospel: slot('gospel')?.selected?.bible,
    heading: gospel?.querySelector('.proper-name')?.textContent,
    claim: !!gospel?.querySelector('[data-unit-claim=bible-reconstruction][lang=es]'),
    label: gospel?.querySelector('.passage[lang=es] .verse .visually-hidden')?.textContent.trim(),
    verses: verses(gospel),
    firstReading: verses(node(events.find(e => e.editionSlotLabel === 'First Reading'))),
    withheld: collect?.querySelector('[lang=es][data-unit-absence^="es:"]')?.textContent,
    collect: collect?.querySelector('.composed[lang=es]')?.textContent,
    latinOriginal: !!document.querySelector('.composed[lang=la][data-unit-original=la]'),
    englishSide: !!document.querySelector('[data-compare-side=en] .composed[lang=en]'),
    spanishSide: !!document.querySelector('[data-compare-side=es] :is(.unit-absence,.composed)[lang=es]'),
    borrowedEnglish: !!document.querySelector('[data-compare-side=es] .composed[lang=en]'),
    englishBodies: document.querySelectorAll('#reader-document :is(.composed,.passage)[lang=en]').length
  };
})()"""


def change(name, expression):
    """Await this navigation, even when the previous page was ready."""
    return [
        act(f"window.previousRender = {READER}.renders; " + expression),
        wait(f"{READY} && {READER}.renders > window.previousRender"),
        act(SNAPSHOT, name),
    ]


@unittest.skipUnless(shutil.which("node"), "Chromium driver needs Node")
class SpanishMissal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        browser_data_root()  # Fail with the cache instructions before launching Chromium.
        cls.verses = load_verses(SOURCE_ROOT / EDITIONS["torres-amat"]["artifacts"])
        acts = [
            {"do": "navigate", "url": DAY + "#" + ADVENT}, wait(READY), act(SNAPSHOT, "read"),
            *change("missal", MISSAL),
            *change("next", "document.querySelector('#next-date').click()"),
        ]
        for name, selection in {
            # An address that names no view keeps the reader's last one.
            "thursday": "date=2026-04-02&missal=postconciliar&mode=read",
            "wednesday": "date=2026-12-16&missal=postconciliar&mode=read",
            "vigil": "date=2026-12-25&missal=postconciliar&mass=nativity&form=vigil&mode=read",
            "day": "date=2026-12-25&missal=postconciliar&mass=nativity&form=day&mode=read",
            "future": "date=2120-12-25&missal=postconciliar&mass=nativity&form=day&mode=read",
            "1962": "date=2026-11-29&missal=roman-1962&mode=missal",
            "older": "date=2026-11-29&missal=roman-pre-1955&mode=missal",
            "latin": "date=2026-11-29&missal=postconciliar&mode=missal&ordinary-lang=la",
        }.items():
            acts.extend(change(name, f"location.hash = '{selection}&{SPANISH}'"))
        acts.extend([
            *change("english", "location.hash = 'date=2026-11-29&missal=postconciliar"
                               "&bible=douay-rheims&orations=en&mode=read'"),
            *change("chooser", """
                document.querySelector('[data-reader-action=date]').click();
                const form = document.querySelector('#date-form');
                form.elements.bible.value = 'torres-amat';
                form.elements.orations.value = 'es';
                form.elements.orations.dispatchEvent(new Event('change', {bubbles: true}));
                form.requestSubmit();
            """),
            {"do": "navigate", "url": PROPERS + "#missal=postconciliar&type=seasonal"
                                       "&mass=advent-1&cycle=B&mode=read&" + SPANISH},
            wait(READY), act(SNAPSHOT, "propers"),
            *change("propers-missal", MISSAL),
            *change("compare", "location.hash = 'missal=roman-1962&type=seasonal&mass=trinity"
                               "&bible=douay-rheims&orations=en&mode=compare"
                               "&compare=oration-language&peer-orations=es'"),
        ])
        cls.rows = drive({"blocked": ["https://*"], "acts": acts})

    def test_study_text_matches_the_appointed_gospel(self):
        for name, book, chapter, first, last in (
            ("read", "Mark", 13, 33, 37), ("missal", "Mark", 13, 33, 37),
            ("propers", "Mark", 13, 33, 37), ("propers-missal", "Mark", 13, 33, 37),
            ("chooser", "Mark", 13, 33, 37), ("thursday", "John", 13, 1, 15),
            ("wednesday", "Luke", 7, 19, 23),
            ("1962", "Luke", 21, 25, 33), ("older", "Luke", 21, 25, 33),
        ):
            with self.subTest(view=name):
                row = self.rows[name]
                self.assertEqual(row["gospel"], "torres-amat")
                self.assertIn("Evangelio", row["heading"])
                self.assertTrue(row["claim"])
                self.assertEqual(row["label"], f"Versículo {first}.")
                self.assertEqual(row["verses"], [
                    self.verses[book, chapter, v] for v in range(first, last + 1)])
                if not name.startswith("propers"):  # Propers controls load on demand.
                    self.assertIn("Torres Amat", row["edition"])
                self.assertIn("Torres Amat", row["notice"])
                self.assertIn("para el estudio", row["notice"])
                self.assertEqual(row["englishBodies"], 0)

    def test_advent_weekday_includes_the_split_isaiah_verse(self):
        # The appointment ends at 45:25. Torres Amat divides verse 23 in two,
        # so the last line comes from its printed verse 26.
        printed = (6, 7, 8, 18, 21, 22, 23, 24, 25, 26)
        self.assertEqual(self.rows["wednesday"]["firstReading"],
                         [self.verses["Is", 45, v] for v in printed])

    def test_only_dated_postconciliar_readings_link_to_the_usccb(self):
        # USCCB's pages for Holy Thursday and Christmas offer multiple Masses.
        dates = {"read": "112926", "missal": "112926", "next": "113026", "thursday": "040226",
                 "wednesday": "121626", "day": "122526", "vigil": "122526", "latin": "112926",
                 "chooser": "112926"}
        for name, row in self.rows.items():
            with self.subTest(view=name):
                self.assertIn(row["outcome"], ("ready", "unresolved"), row.get("error"))
                expected = [USCCB + dates[name] + ".cfm"] if name in dates else []
                self.assertEqual(row["readings"], expected)
                if name in ("missal", "propers-missal", "next", "latin"):
                    self.assertEqual(row["music"], "https://www.usccb.org/es/prayer-and-worship/"
                                                   "the-mass/musica-para-el-misal-romano")
                else:
                    self.assertIsNone(row.get("music"))
                if expected:
                    self.assertIn("Leccionario", row["notice"])
                    self.assertIn("Lecturas del día en español (USCCB)", row["notice"])

    def test_advent_prayers_distinguish_translations_and_missing_text(self):
        self.assertIn("Todavía no está traducido aquí.", self.rows["read"]["withheld"])
        self.assertIsNone(self.rows["read"].get("collect"))
        self.assertTrue(self.rows["read"]["latinOriginal"])
        for name in ("1962", "older"):
            with self.subTest(missal=name):
                self.assertIn("Te rogamos, Señor, que ejercites tu poder", self.rows[name]["collect"])

    def test_compare_keeps_the_implicit_english_witness_on_its_own_side(self):
        row = self.rows["compare"]
        self.assertEqual(row["outcome"], "ready", row.get("error"))
        self.assertNotIn("translation-witness", dict(parse_qsl(row["hash"])))
        self.assertTrue(row["englishSide"])
        self.assertTrue(row["spanishSide"])
        self.assertFalse(row["borrowedEnglish"])

    def test_read_missal_and_explicit_language_selections(self):
        self.assertFalse(self.rows["read"]["loadedOrdinary"])
        self.assertIn("Ordinario y prefacios cantados", self.rows["missal"]["notice"])
        for name in ("missal", "propers-missal", "next", "1962", "older", "latin"):
            with self.subTest(view=name):
                row = self.rows[name]
                params = dict(parse_qsl(row["hash"]))
                self.assertEqual(params["bible"], "torres-amat")
                self.assertEqual(params["orations"], "es")
                self.assertEqual(row["ordinary"], "la" if name == "latin" else "es")
                self.assertEqual(row["sign"], row["ordinary"])
                if row["sign"] == "es":
                    self.assertIn("En el nombre del Padre", row["signText"])
                self.assertEqual(params["ordinary-lang"], row["ordinary"])
        self.assertEqual(self.rows["english"]["notice"], "")
        self.assertEqual(self.rows["english"]["gospel"], "douay-rheims")
        self.assertGreater(self.rows["english"]["englishBodies"], 0)
