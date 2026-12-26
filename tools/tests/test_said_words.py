"""What a Missal's printed alternatives become on one day, or in one Mass."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
CALENDARS = ROOT / "src/sources/calendars"
sys.path.insert(0, str(ROOT / "scripts"))
import _calendar_titles
import _calendars as C
import _said_words as W

EASTER = "2026-04-05"
BLAISE = {"en": "Blaise", "la": {"gen": "Blásii", "abl": "Blásio"}, "several": False, "martyr": True, "bishop": True}
BEDE = {"en": "Bede", "la": {}, "several": False, "martyr": False, "bishop": False}


def chant(latin: str, english: str | None = None, name: str = "Offertory") -> dict:
    rows = [{"lang": "en", "text": english}] if english else []
    return W.state_chant_words({"name": name, "text": latin, "translations": rows}, "roman-1962")


def on(proper: dict, date: str | None) -> tuple[str, ...]:
    said = C.without_unsaid_words(proper, date)
    return (said["text"], *(row["text"] for row in said["translations"]))


def prayer(text: str, saint: dict | None, lang: str = "la", commemorated: bool | None = False) -> str:
    row = {"text": text, W.SAID_WORDS: W.prayer_words(text, lang, saint)}
    return W.said_text(row, text, commemorated)


class ChantWords(unittest.TestCase):
    def test_the_paschal_alleluia_is_said_in_its_season_only(self) -> None:
        proper = chant("Verba prima. (T. P. Allelúja, allelúja.) Ps. 64, 2. Verba altera. (T. P. Alleluia.)",
                       "First words, (P. T. Alleluia, alleluia.) Ps. 64:2. More words (In Paschal time, Alleluia)!")
        for date, said in (("2026-04-03", False), ("2026-04-04", True), ("2026-05-30", True), ("2026-05-31", False)):
            with self.subTest(date=date):
                self.assertEqual(on(proper, date), (
                    "Verba prima. Allelúja, allelúja. Verba altera. Alleluia.",
                    "First words, alleluia, alleluia. More words, alleluia!",
                ) if said else ("Verba prima. Verba altera.", "First words. More words!"))

    def test_a_view_without_a_date_keeps_the_printed_bracket(self) -> None:
        self.assertEqual(on(chant("Verba. (T. P. Alleluia.)"), None), ("Verba. (T. P. Alleluia.)",))

    def test_the_english_follows_the_latin(self) -> None:
        plain = chant("Verba prima. (T. P. Alleluia.)", "First words, alleluia.")
        self.assertEqual(on(plain, "2026-09-03")[1], "First words.")
        self.assertEqual(on(plain, EASTER)[1], "First words, alleluia.")
        always = chant("Verba prima, alleluia.", "First words. (P. T. Alleluia.)")
        self.assertEqual(on(always, "2026-09-03")[1], "First words. Alleluia.")
        self.assertEqual(on(always, None)[1], "First words. Alleluia.")

    def test_the_gloria_patri_of_an_introit_is_said_whole(self) -> None:
        for name, latin, english, whole in (
            ("Introit", "Verba. ℣. Gloria Patri.", "Words. V. Glory.", True),
            ("Introit (Tempore paschali)", "Verba. V. Gloria\nPatri.", "Words. ℣. Glory be to the Father.", True),
            ("Introit", "Verba. ℣. Glória Patri.", "Words. V. Glory be to the Father.", True),
            ("Introit", "Verba.", "Give glory. Words.", False),
            ("Gradual", "Verba. ℣. Gloria Patri.", "Words. V. Glory.", False),
        ):
            with self.subTest(name=name, latin=latin):
                proper = chant(latin, english, name)
                self.assertEqual((proper["text"], proper["translations"][0]["text"]), (latin, english))
                self.assertEqual([text.count("Amen.") for text in on(proper, None)], [int(whole)] * 2)
                if whole:
                    self.assertTrue(on(proper, EASTER)[1].endswith("℣. " + W.GLORIA_PATRI["en"])
                                    or on(proper, EASTER)[1].endswith("V. " + W.GLORIA_PATRI["en"]))

    def test_the_gloria_patri_is_the_one_the_books_print(self) -> None:
        ledger = tomllib.loads((ROOT / "src/sources/inventories/roman-1962-proper-translations-v1.toml").read_text())
        advent = next(row for row in ledger["entries"] if (row["mass"], row["proper"]) == ("advent-1", "Introit"))
        self.assertTrue(advent["translations"][0]["text"].endswith("V. " + W.GLORIA_PATRI["en"]))
        texts = " ".join(path.read_text(encoding="utf-8") for path in sorted(
            (ROOT / "src/sources/works/catholic-church/missale-romanum/editions").glob("1922-tours-mame*/artifacts/*ordinary*/text.tsv")))
        if not texts:
            self.skipTest("the works are not in this checkout")
        self.assertIn(W.GLORIA_PATRI["la"], W.folded(texts))

    def test_a_psalm_label_is_no_part_of_the_chant(self) -> None:
        proper = chant("Requiem dona eis. Ps. 64, 2–3. Te decet hymnus.", "Give rest. Ps. A hymn becometh Thee.")
        self.assertEqual(proper["text"], "Requiem dona eis. Ps. 64, 2–3. Te decet hymnus.")
        for date in (None, EASTER):
            self.assertEqual(on(proper, date), ("Requiem dona eis. Te decet hymnus.", "Give rest. A hymn becometh Thee."))

    def test_the_reader_and_the_terminal_say_the_same(self) -> None:
        proper = {**chant("Verba. (T. P. Allelúja.) Ps. 64, 2. Altera, (T. P. Alleluia.)", "Words, alleluia. Ps. More, alleluia."),
                  "heading": {"text": "Offertory", "said": W.EASTERTIDE["roman-1962"]}}
        dates = [None, "2026-04-03", "2026-04-04", "2026-05-30", "2026-05-31"]
        script = """
const seating = require(process.argv[1]);
const {proper, dates, anchors} = JSON.parse(require('node:fs').readFileSync(0, 'utf8'));
console.log(JSON.stringify(dates.map((date) => seating.withoutUnsaidWords(proper, date ? {date, anchors} : null))));
"""
        run = subprocess.run(["node", "-e", script, str(ROOT / "src/web/browser/liturgy/ordinary-seating.js")],
                             input=json.dumps({"proper": proper, "dates": dates, "anchors": {"easter": EASTER}}),
                             capture_output=True, text=True, check=True)
        for date, shown in zip(dates, json.loads(run.stdout), strict=True):
            self.assertEqual((shown["text"], shown["translations"][0]["text"]), on(proper, date), date)
        self.assertEqual(C.without_unsaid_words(proper, EASTER)["heading"], {"text": "Offertory"})


class PrayerWords(unittest.TestCase):
    def test_a_name_stands_in_the_case_the_words_ask_for(self) -> None:
        self.assertEqual(prayer("Deus, qui nos beáti N. Mártyris tui; intercedénte beáto N. Mártyre.", BLAISE),
                         "Deus, qui nos beáti Blásii Mártyris tui; intercedénte beáto Blásio Mártyre.")
        self.assertEqual(prayer("Deus, qui nos beati N. Martyris tui", BLAISE), "Deus, qui nos beati Blasii Martyris tui")
        self.assertEqual(prayer("the feast of blessed N., Thy Martyr", BLAISE, "en"), "the feast of blessed Blaise, Thy Martyr")

    def test_an_uncertain_name_stays_as_printed(self) -> None:
        for text, lang, saint in (("per beátum N. Mártyrem", "la", BLAISE), ("fámulum tuum N.", "la", BLAISE),
                                  ("the feast of blessed N. and N.", "en", BLAISE), ("Por N. S. Jesucristo", "es", BLAISE),
                                  ("beáti N. Mártyris", "la", None)):
            with self.subTest(text=text):
                self.assertEqual(prayer(text, saint, lang), text)

    def test_the_rank_of_the_saint_settles_a_bracket(self) -> None:
        text = "per beatum N. (Martyrem tuum atque) Summum Pontificem"
        self.assertIn("(Martyrem tuum atque)", prayer(text, None))
        self.assertTrue(prayer(text, BLAISE).endswith("N. Martyrem tuum atque Summum Pontificem"))
        self.assertTrue(prayer(text, BEDE).endswith("N. Summum Pontificem"))
        self.assertEqual(prayer("Thy confessor and bishop (or confessor)", BEDE, "en"), "Thy confessor and confessor")
        self.assertEqual(prayer("blessed N. Thy Pontiff (or Confessor) and Doctor", BEDE, "en"), "blessed Bede Thy Confessor and Doctor")

    def test_a_name_keeps_only_the_comma_its_sentence_needs(self) -> None:
        for text, said in (("may the blessed abbot N., protect us", "may the blessed abbot Bede protect us"),
                           ("May the holy abbot N., we beseech Thee, pray", "May the holy abbot Bede, we beseech Thee, pray")):
            self.assertEqual(prayer(text, BEDE, "en"), said)

    def test_a_feast_said_and_a_feast_commemorated(self) -> None:
        text = "qui hanc solemnitatem (commemorationem) agimus"
        self.assertEqual(prayer(text, None, commemorated=False), "qui hanc solemnitatem agimus")
        self.assertEqual(prayer(text, None, commemorated=True), "qui hanc commemorationem agimus")
        self.assertEqual(prayer(text, None, commemorated=None), text)

    def test_companions_follow_the_saint_they_are_named_with(self) -> None:
        names = {"masses": {"a": {"en": "Placidus and His Companions"}, "b": {"en": "Ursula and Her Companions"},
                            "c": {"en": "Eustace and Companions"}}, "printed_for": {}}
        self.assertEqual([prayer("Thy holy Martyrs N. and N. praying", W.saint_of(names, {}, key, "Collect"), "en") for key in "abc"],
                         [f"Thy holy Martyrs {name} praying" for name in (
                             "Placidus and his companions", "Ursula and her companions", "Eustace and his companions")])

    def test_a_commemorated_prayer_keeps_its_own_words(self) -> None:
        # The feast's own Collect has other words when the feast is said, and the
        # page hands them on; they are no words of the prayer that follows it.
        feast = {"name": "Collect", "source": "composed", "text": "Deus, qui hanc solemnitatem agimus.",
                 W.SAID_WORDS: [{"start": 14, "end": 27, "said": "solemnitatem", "commemorated": "memoriam"}]}
        other = {"name": "Collect", "source": "composed", "text": "Auxilium tuum nobis impende."}
        script = r"""
const fs = require('node:fs'), path = require('node:path'), vm = require('node:vm');
const [root, feast, other] = [process.argv[1], ...process.argv.slice(2).map(JSON.parse)];
const dom = require(path.join(root, 'scripts/lectern/dom.js'));
Object.assign(globalThis, {document: dom.document, window: globalThis, location: {search: '', hash: '', pathname: '/'},
  history: {replaceState() {}, pushState() {}}, addEventListener() {}});
vm.runInThisContext(fs.readFileSync(path.join(root, 'src/web/browser/shared/browser-core.js'), 'utf8'));
const structure = {calendar: 'demo', masses: [{key: 'feast', propers: [feast]}, {key: 'other', propers: [other]}]};
const node = globalThis.Triptych.renderProper(feast, {}, null, {orations: 'la', eventId: 'proper/demo/feast/001', structure,
  partName: 'Feast only', partOf: 'Feast form', unsaid: {proper: {...feast, said_words: [{start: 14, end: 27, said: 'solemnitatem'}]}},
  orationGroups: [{kind: 'commemoration', count: 1, locus: 'n. 1', position: 2, members: [{id: 'proper/demo/other/001',
    sourceHooks: [{kind: 'proper-structure', id: 'demo/other/001'}]}]}]});
const words = (one) => dom.read(one).map((block) => block.runs.map((run) => run.text).join('')).join('\n');
console.log(JSON.stringify([words(node), words(node.querySelector('.commemorated-oration'))]));
"""
        done = subprocess.run(["node", "-e", script, str(ROOT), json.dumps(feast), json.dumps(other)],
                              capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        page, commemoration = json.loads(done.stdout)
        self.assertIn("solemnitatem", page)
        self.assertIn("Auxilium tuum nobis", commemoration)
        for words in ("solemnitatem", "Feast only", "Feast form"):
            self.assertNotIn(words, commemoration)

    def test_the_words_of_the_place_stand_in_brackets(self) -> None:
        full, short = "Annue, nostris: ut, quicumque placeamus; ut, dum adjuvánte.", "Annue, nostris: ut, dum adjuvante."
        rows = W.words_of_place(full, short)
        self.assertEqual(W.said_text({"text": full, W.SAID_WORDS: rows}, full),
                         "Annue, nostris: (ut, quicumque placeamus;) ut, dum adjuvánte.")
        self.assertEqual(W.words_of_place("Bow down, (that all may please Thee) that we", "Bow down, that we"), [])
        with self.assertRaisesRegex(ValueError, "more than one group"):
            W.words_of_place("one two three four", "one three five")

    def test_another_ending_keeps_the_marks_before_it(self) -> None:
        text = "beati N. Martyris. Per Dominum."
        row = {"text": text, W.SAID_WORDS: W.prayer_words(text, "la", BLAISE)}
        self.assertEqual(W.said_text(row, text, False, spoken="beati N. Martyris. Per Dominum nostrum."),
                         "beati Blasii Martyris. Per Dominum nostrum.")

    def test_offsets_count_as_the_browser_counts(self) -> None:
        text = "\U0001d54a beati N. Martyris"
        self.assertEqual(W.prayer_words(text, "la", BLAISE), [{"start": 9, "end": 11, "said": "Blasii"}])
        self.assertEqual(prayer(text, BLAISE), "\U0001d54a beati Blasii Martyris")


class Names(unittest.TestCase):
    def test_every_name_is_in_the_title_of_its_mass(self) -> None:
        used = set()
        for calendar in ("roman-1962", "roman-pre-1955"):
            titles = _calendar_titles.titles_of(CALENDARS, calendar)
            table = W.read_names(CALENDARS, titles)
            used |= set(table["masses"]) & set(titles)
        self.assertEqual(used, set(table["masses"]))

    def test_a_name_from_another_title_stops_loading(self) -> None:
        titles = {"comm-s-blasii-episcopi-martyris": {"en": "Saint Giles", "la": "S. Aegidii"}}
        with self.assertRaisesRegex(ValueError, "not in the English title"):
            W.read_names(CALENDARS, titles)

    def test_a_part_taken_from_a_common_has_its_plain_heading(self) -> None:
        self.assertEqual(W.heading_of("Secret (Pro Martyre tantum)", "roman-1962", borrowed=True, alone=True), {"text": "Secret"})
        for borrowed, alone in ((False, True), (True, False)):
            self.assertIsNone(W.heading_of("Secret (Pro Martyre tantum)", "roman-1962", borrowed=borrowed, alone=alone))
        self.assertEqual(W.heading_of("Alleluia (Tempore paschali)", "roman-1962", borrowed=False, alone=False),
                         {"text": "Alleluia", "said": W.EASTERTIDE["roman-1962"]})


if __name__ == "__main__":
    unittest.main()
