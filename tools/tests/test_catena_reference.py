"""What a typed Bible reference is read as, and that numbering is never guessed.

The browser's own module runs once under node. The canon, the names each book
goes by and every numbering fact are taken from tracked tables, not restated.
"""
from __future__ import annotations

import csv
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODULE = ROOT / "src/web/browser/catena/catena-reference.js"
DOUAY = ROOT / (
    "src/sources/works/english-college-of-douay/douay-rheims-bible/"
    "editions/challoner-gutenberg-1581/artifacts"
)
PROPERS = ROOT / "src/sources/calendars/postconciliar/propers.yaml"
NODE = shutil.which("node")

RUN = """
const R = require(process.argv[1]);
const { canon, texts, prefixes } = JSON.parse(require('fs').readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify({
  read: texts.map((text) => R.parseReference(text, canon)),
  offered: prefixes.map((one) => R.suggest(one[0], canon, one[1]))
}));
"""


def table(pattern: str) -> list[dict[str, str]]:
    (path,) = DOUAY.glob(pattern)
    with path.open(encoding="utf-8") as handle:
        rows = (line for line in handle if not line.startswith("#"))
        return list(csv.DictReader(rows, delimiter="\t"))


BOOKS = table("book-index-*/book-index.tsv")
CANON = [
    {
        "token": row["token"], "name": row["modern_name"], "title": row["douay_title"],
        "chapters": int(row["chapters"]), "last_chapter": int(row["chapters"]),
    }
    for row in BOOKS
]


def brief(answer: dict) -> str:
    place = lambda one: f"{one['book']} {one['chapter']}" + (f":{one['verses']}" if one["verses"] else "")
    if answer["kind"] == "exact":
        return place(answer)
    if answer["kind"] == "choice":
        return " | ".join(place(one) for one in answer["options"])
    if answer["kind"] == "unknown":
        return "unknown: " + answer["part"]
    return answer["kind"]


# Every book by the names people use: English, short forms, Douay, Latin, Spanish.
NAMES = {
    "Gen": "Genesis, Gn, Ge, Gén.", "Ex": "Exodus, Exod., Éxodo, Exo", "Lev": "Leviticus, Lv, Levítico",
    "Num": "Numbers, Nm, Números, Numeri", "Deut": "Deuteronomy, Dt, Deuteronomio, Deu",
    "Jos": "Joshua, Josue, Josué, Josh", "Judg": "Judges, Jgs, Jueces, Judicum, Jdg", "Ruth": "Ruth, Rt, Ru",
    "1Kings": "1 Samuel, 1 Sam, 1 Sm, I Samuel, First Samuel, 1Sa",
    "2Kings": "2 Samuel, 2 Sam, 2 Sm, II Samuelis, Second Samuel",
    "3Kings": "3 Kings, III Kings, 3 Reg., 3 Reyes", "4Kings": "4 Kings, IV Kings, 4 Reg., Fourth Kings",
    "1Par": "1 Chronicles, 1 Chr, 1 Chron., 1 Paralipomenon, 1 Crónicas",
    "2Par": "2 Chronicles, 2 Chr, II Paralipomenon, 2 Par., 2 Cr",
    "1Esd": "Ezra, Ezr, 1 Esdras, Esdras", "2Esd": "Nehemiah, Neh, Nehemias, 2 Esdras, Nehemías",
    "Tob": "Tobit, Tobias, Tb, Tobías", "Jdt": "Judith, Jdth, Judit", "Esth": "Esther, Est, Ester",
    "Job": "Job, Jb, Iob", "Ps": "Psalms, Psalm, Pss, Salmo, Psalmus", "Prov": "Proverbs, Prv, Pr, Proverbios",
    "Eccles": "Ecclesiastes, Eccl, Qoh, Qoheleth, Eclesiastés",
    "Cant": "Song of Songs, SoS, Canticles, Song of Solomon, Canticle of Canticles, Cantar de los Cantares, Sg",
    "Wis": "Wisdom, Wisdom of Solomon, Ws, Sapientia, Sabiduría",
    "Ecclus": "Sirach, Sir, Ecclesiasticus, Ecclus, Eclesiástico, Eccli., Ben Sira",
    "Is": "Isaiah, Isa, Isaias, Isaiae, Isaías", "Jer": "Jeremiah, Jeremias, Jr, Jeremías",
    "Lam": "Lamentations, Lamentaciones, Lm, Lamentations of Jeremiah", "Bar": "Baruch, Baruc, Bar.",
    "Ezech": "Ezekiel, Ezek, Ezechiel, Ezequiel", "Dan": "Daniel, Dn, Danielis",
    "Os": "Hosea, Hos, Osee, Oseas", "Joel": "Joel, Jl, Ioel", "Amos": "Amos, Am, Amós",
    "Abd": "Obadiah, Obad, Ob, Abdias, Abdías", "Jon": "Jonah, Jonas, Jonás", "Mich": "Micah, Mic, Mi, Micheas, Miqueas",
    "Nah": "Nahum, Na, Nahúm", "Hab": "Habakkuk, Habacuc, Hab", "Soph": "Zephaniah, Zeph, Zep, Sophonias, Sofonías",
    "Agg": "Haggai, Hag, Hg, Aggeus, Ageo", "Zach": "Zechariah, Zech, Zec, Zacharias, Zacarías",
    "Mal": "Malachi, Malachias, Malaquías", "1Mach": "1 Maccabees, 1 Macc, 1 Mc, 1 Machabees, 1 Macabeos",
    "2Mach": "2 Maccabees, 2 Macc, 2 Mc, II Machabees", "Matt": "Matthew, Mt, Mat, St. Matthew, Mateo",
    "Mark": "Mark, Mk, Marcos, Mc, Marc.", "Luke": "Luke, Lk, Luc., Lucas, Gospel of Luke",
    "John": "John, Jn, Jhn, Juan, Joan., Ioannes", "Acts": "Acts, Acts of the Apostles, Act., Hechos, Hch",
    "Rom": "Romans, Rom., Rm, Romanos", "1Cor": "1 Corinthians, I Cor, 1 Cor., First Corinthians, 1ª Corintios, ICor",
    "2Cor": "2 Corinthians, II Cor., 2 Co, Second Corinthians, 2nd Corinthians", "Gal": "Galatians, Ga, Gálatas",
    "Eph": "Ephesians, Ef, Efesios, Ephes.", "Phil": "Philippians, Php, Filipenses, Flp",
    "Col": "Colossians, Coloss., Colosenses", "1Thess": "1 Thessalonians, 1 Th, 1 Thes, 1 Tesalonicenses, 1Th",
    "2Thess": "2 Thessalonians, 2 Th, II Thess.", "1Tim": "1 Timothy, 1 Tm, 1 Timoteo", "2Tim": "2 Timothy, 2 Tm, II Tim.",
    "Tit": "Titus, Tit., Tito, Tt", "Philem": "Philemon, Phlm, Phm, Filemón",
    "Heb": "Hebrews, Hebr., Hebreos", "James": "James, Jas, Jac., Santiago", "1Pet": "1 Peter, 1 Pt, 1 Pedro, 1 Petri",
    "2Pet": "2 Peter, 2 Pt, II Pet.", "1John": "1 John, 1 Jn, I John, Primera de Juan", "2John": "2 John, 2 Jn, II Joannis",
    "3John": "3 John, 3 Jn, III John", "Jude": "Jude, Judas, Judae", "Apoc": "Revelation, Rev, Rv, Apocalypse, Apoc., Apocalipsis",
}

# typed => read. "|" separates the options of a choice, in order.
CASES = """
Jn 3:16 => John 3:16
jn3.16 => John 3:16
JOHN 3,16 => John 3:16
Jn 3 16 => John 3:16
Jn 3v16 => John 3:16
John chapter 3 verse 16 => John 3:16
Jn 3, vv. 16-18 => John 3:16-18
Jn 3:16-18 => John 3:16-18
Jn 3:16–18 => John 3:16-18
Jn 3:16—18 => John 3:16-18
Jn 3 : 16 - 18 => John 3:16-18
John.3.16 => John 3:16
John iii. 16 => John 3:16
Matt. xxiv, 5 => Matt 24:5
Is. li. 3 => Is 51:3
Rom v 3 => Rom 5:3
The First Epistle of St. Paul to the Corinthians 13:4 => 1Cor 13:4
Epistola prima ad Corinthios 3 => 1Cor 3
1cor13 => 1Cor 13
1 John 4:8 => 1John 4:8
John 1 5 => John 1:5
John => John 1
Jn%203%3A16 => John 3:16
#ref=Jn+3:16 => John 3:16
#Jn 3:16 => John 3:16
(cf. Jn 3:16) => John 3:16
"Jn 3:16." => John 3:16
Jn 3:16 NIV => John 3:16
Jn 3:16a => John 3:16
Is 9:1b-4a => Is 9:1-4
Jn 3:16f => John 3:16-17
Jn 3:16ff => John 3:16
Ps 119:105-12 Hebrew => Ps 118:105-112
Jn 3:16-3:18 => John 3:16-18
Rom 7:15-8:4 => Rom 7
Rom 7,15-8,4 => Rom 7
Jn 3,16-18,20 => John 3:16-18
Gen 1-3 => Gen 1
Lk 15:11-32; Jn 3 => Luke 15:11-32
Jn 3:16 and Rom 5:8 => John 3:16
Mt 5:3, 6 => Matt 5:3
Mt 5:3-8,10 => Matt 5:3-8
Jude 3 => Jude 1:3
Jude 3-5 => Jude 1:3-5
Jude 1-5 => Jude 1:1-5
Jude v. 3 => Jude 1:3
Jude 1:3 => Jude 1:3
Jude 1 => Jude 1
Jude 2:3 => range
Philemon 8 => Philem 1:8
Obadiah 1:3 => Abd 1:3
3 Jn 5 => 3John 1:5
Gen 51 => range
Gen 0 => range
Gen 1:0 => range
Jn 22:1 => range
Jn 3:18-16 => range
Jn 99999999999999999999 => range
Ps 151 => range
Psalm 1 => Ps 1
Psalm 8 => Ps 8
Psalm 9 => Ps 9
Psalm 10 => Ps 9:22-39 | Ps 10
Psalm 10:5 => Ps 9:26 | Ps 10:5
Psalm 51 => Ps 50 | Ps 51
Psalm 51:12 => Ps 50:12 | Ps 51:12
Ps. cxviii. 105 => Ps 117:105 | Ps 118:105
Psalm 113 => Ps 112 | Ps 113
Psalm 114 => Ps 113:1-8 | Ps 114
Psalm 115 => Ps 113:9-26 | Ps 115
Psalm 115:12 => Ps 113:20 | Ps 115:3
Psalm 116 => Ps 114 | Ps 115 | Ps 116
Psalm 116:12 => Ps 115:3 | Ps 116:12
Psalm 116:5-12 => Ps 114:5-9 | Ps 115:1-3 | Ps 116:5-12
Psalm 117 => Ps 116 | Ps 117
Psalm 146 => Ps 145 | Ps 146
Psalm 147 => Ps 146 | Ps 147
Psalm 147:15 => Ps 147:4
Psalm 148 => Ps 148
Psalm 150 => Ps 150
Ps 50/51 => Ps 50
Ps 51/50 => Ps 50
Ps 50 (51) => Ps 50
Ps 51(50):12 => Ps 50:12
Ps 50:3 (51:3) => Ps 50:3
Ps 50 (Heb. 51) => Ps 50
Ps 118 [119]:105 => Ps 118:105
Ps 118 (119:105) => Ps 118:105
Ps 9/10 => Ps 9:22-39
Ps 113/115 => Ps 113:9-26
Ps 115/116 => Ps 115
Ps 50/53 => range
Ps 113B => Ps 113:9-26
Ps 9A => Ps 9
Ps 50-51 => Ps 49 | Ps 50
Ps 51 Vulgate => Ps 51
Ps 51 (Hebrew) => Ps 50
Ps 51:10 KJV => Ps 50:12
Joel 2:28 => Joel 2:28
Joel 3 => Joel 3 | Joel 2:28-32
Joel 3:1-5 => Joel 3:1-5 | Joel 2:28-32
Joel 3:12 => Joel 3:12
Joel 4 => Joel 3
Joel 4:12-21 => Joel 3:12-21
Joel 3:1 NABRE => Joel 2:28
Joel 5 => range
Malachi 3 => Mal 3
Mal 3:1-4 => Mal 3:1-4
Mal 3:19-20a => Mal 4:1-2
Mal 3:23-24 => Mal 4:5-6
Mal 3:13-20a => Mal 3:13-18
Malachi 4 => Mal 4
1 Kings 17 => 3Kings 17 | 1Kings 17
1Kings 17 => 3Kings 17 | 1Kings 17
2 Kings 5 => 4Kings 5 | 2Kings 5
1 Kgs 3 => 3Kings 3 | 1Kings 3
1 Reyes 3 => 3Kings 3 | 1Kings 3
First Kings 3:9 => 3Kings 3:9 | 1Kings 3:9
1 Kings 25 => 1Kings 25
2 Kings 25 => 4Kings 25
1 Kings 32 => range
1 Kings 17 RSV => 3Kings 17
1 Kings 17 Douay => 1Kings 17
1 Samuel 17 => 1Kings 17
3 Kings 17 => 3Kings 17
1 Esdras 3 => 1Esd 3
2 Esdras 5 => 2Esd 5
Ezra 5 => 1Esd 5
4 Esdras 2:36 => unknown: 4 Esdras
4 Maccabees 1 => unknown: 4 Maccabees
Corinthians 13 => 1Cor 13 | 2Cor 13
Corinthians 15 => 1Cor 15
Kings 3 => 3Kings 3 | 4Kings 3 | 1Kings 3 | 2Kings 3
Ez 5 => 1Esd 5 | Ezech 5
Ez 37 => Ezech 37
Jud 5 => Judg 5 | Jdt 5 | Jude 1:5
Hb 2 => Hab 2 | Heb 2
Hb 11:1 => Heb 11:1
Ec 3 => Eccles 3 | Ecclus 3
Ph 2 => Phil 2 | Philem 1:2
Susanna 5 => Dan 13:5
Bel and the Dragon => Dan 14
Bel 1:1 => Dan 13:65
Bel 1:2 => Dan 14:1
Letter of Jeremiah 5 => Bar 6:5
Jhon 3:16 => unknown: Jhon
hello => unknown: hello
3:16 => unknown: 3:16
16 => unknown: 16
??? => unknown: ???
1 Romans 3 => unknown: 1 Romans
4 John 2 => unknown: 4 John
Ezra-Nehemiah 3 => unknown: Ezra-Nehemiah
constructor 3 => unknown: constructor
%zz => unknown: zz
"""


def pair(line: str) -> list[str]:
    return line.rsplit(" => ", 1)


@unittest.skipUnless(NODE, "node is required")
class CatenaReferenceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = [pair(line) for line in CASES.strip().splitlines()]
        cls.named = [(name.strip(), token) for token, names in NAMES.items() for name in names.split(",")]
        cls.own = [(row[key], row["token"]) for row in CANON for key in ("token", "name")]
        cls.recorded = [
            (name.strip(), row["token"]) for row in BOOKS
            for name in [row["missal_latin_abbreviation"], *row["alternate_names"].split(";")]
            if name.strip() and "(" not in name
        ]
        cls.psalms = table("psalm-numbering-*/psalm-numbering.tsv")
        texts = [text for text, _ in cls.cases + cls.named + cls.own + cls.recorded]
        texts += ["", "   "] + [f"Psalm {n}{suffix}" for n in range(1, 151) for suffix in ("", " Hebrew", " Vulgate", ":1 KJV")]
        texts += [f"Psalm {row['hebrew_psalm']}:{row['hebrew_verses']} Hebrew" for row in cls.psalms]
        texts += [f"{left}" for left, _ in cls.divergences()]
        cls.prefixes = [["jo", 9], ["1 ", 3], ["1 c", 9], ["josu", 9], ["john 3", 9], ["", 9], ["rev", 9], ["zzz", 9], ["kin", 9], ["1", 2]]
        run = subprocess.run(
            [NODE, "-e", RUN, str(MODULE)], capture_output=True, text=True, check=False, timeout=60,
            input=json.dumps({"canon": CANON, "texts": texts, "prefixes": cls.prefixes}),
        )
        if run.returncode:
            raise AssertionError(run.stderr)
        out = json.loads(run.stdout)
        cls.answers = dict(zip(texts, out["read"]))
        cls.offered = [[one["book"] for one in row] for row in out["offered"]]

    @staticmethod
    def divergences() -> list[tuple[str, str]]:
        """Joel and Malachi citations of one range, as the calendar resolves them."""
        text = PROPERS.read_text(encoding="utf-8")
        block = text[text.index("\ncitation_divergences:"):]
        one = r"((?:Joel|Malachi) \d+:\d+[a-z]?(?:-\d+[a-z]?)?)"
        return re.findall(rf"^    {one}: {one}$", block, re.M)

    def test_canon_is_whole(self):
        self.assertEqual(len(CANON), 73)
        self.assertEqual(set(NAMES), {row["token"] for row in CANON})

    def test_table(self):
        self.assertGreaterEqual(len(self.cases), 150)
        for text, expected in self.cases:
            with self.subTest(text=text):
                self.assertEqual(brief(self.answers[text]), expected)

    def test_every_book_by_its_names(self):
        for name, token in self.named:
            with self.subTest(name=name):
                self.assertEqual(brief(self.answers[name]), f"{token} 1")

    def test_canon_names_and_recorded_names_reach_their_own_book(self):
        # "1 Kings" is the Douay's 1 Samuel and everyone else's 3 Kings, so for
        # these the answer must be the choice, holding the book itself.
        for name, token in self.own + self.recorded:
            with self.subTest(name=name):
                answer = self.answers[name]
                if answer["kind"] == "choice":
                    self.assertRegex(name, r"^(?:[12] ?(?:Kings|Reg\.)|Jud|Ez)$")
                    self.assertIn(token, [one["book"] for one in answer["options"]])
                else:
                    self.assertEqual(brief(answer), f"{token} 1")

    def test_no_name_reaches_two_books_without_a_choice(self):
        seen: dict[str, set[str]] = {}
        for name, token in self.named + self.own + self.recorded:
            seen.setdefault(re.sub(r"[^a-z0-9]", "", name.lower()), set()).add(token)
        shared = {name: tokens for name, tokens in seen.items() if len(tokens) > 1}
        self.assertTrue(shared)
        for name, token in self.named + self.own + self.recorded:
            tokens = shared.get(re.sub(r"[^a-z0-9]", "", name.lower()))
            if tokens:
                with self.subTest(name=name):
                    self.assertEqual({one["book"] for one in self.answers[name]["options"]}, tokens)

    def test_psalm_numbering_is_the_recorded_table(self):
        """Every row of psalm-numbering.tsv, and no psalm silently renumbered."""
        by_hebrew: dict[int, set[int]] = {}
        for row in self.psalms:
            hebrew, vulgate = int(row["hebrew_psalm"]), int(row["vulgate_psalm"])
            by_hebrew.setdefault(hebrew, set()).add(vulgate)
            first, last = (int(n) for n in (row["vulgate_verses"].split("-") * 2)[:2])
            # The site counts these from 1 (catena scripture `canonical_bounds`).
            less = {115: 9, 147: 11}.get(vulgate, 0)
            verses = str(first - less) if first == last else f"{first - less}-{last - less}"
            text = f"Psalm {hebrew}:{row['hebrew_verses']} Hebrew"
            with self.subTest(text=text):
                self.assertEqual(brief(self.answers[text]), f"Ps {vulgate}:{verses}")
        for n in range(1, 151):
            with self.subTest(psalm=n):
                hebrew = self.answers[f"Psalm {n} Hebrew"]
                places = hebrew.get("options") or [hebrew]
                self.assertEqual({one["chapter"] for one in places}, by_hebrew[n])
                self.assertEqual(brief(self.answers[f"Psalm {n} Vulgate"]), f"Ps {n}")
                bare = self.answers[f"Psalm {n}"]
                self.assertEqual(bare["kind"], "exact" if by_hebrew[n] == {n} else "choice")
                offered = {one["chapter"] for one in bare.get("options") or [bare]}
                self.assertEqual(offered, by_hebrew[n] | {n})
                for one in bare.get("options", []):
                    self.assertTrue(one["why"])
                    self.assertEqual(one["incipit"], "")

    def test_unnumbered_titles_are_the_recorded_offsets(self):
        """Verse 1 of a KJV psalm, wherever the table gives one offset."""
        offsets: dict[int, set[str]] = {}
        first = {}
        for row in self.psalms:
            n = int(row["hebrew_psalm"])
            offsets.setdefault(n, set()).add(row["english_offset"] if row["english_offset_uniform"] == "yes" else "x")
            first.setdefault(n, row)
        for n, held in offsets.items():
            with self.subTest(psalm=n):
                self.assertEqual(len(held), 1)
                answer, offset = self.answers[f"Psalm {n}:1 KJV"], held.pop()
                if offset == "x":
                    self.assertIn("differently", answer["note"])
                    continue
                start = int(first[n]["vulgate_verses"].split("-")[0])
                self.assertEqual(answer["verses"], str(start + int(offset)))

    def test_joel_and_malachi_are_as_the_calendar_resolves_them(self):
        rows = self.divergences()
        self.assertGreater(len(rows), 6)
        for typed, resolved in rows:
            with self.subTest(typed=typed):
                book, place = re.sub(r"[a-z]\b", "", resolved).split(" ")
                answer = self.answers[typed]
                places = [f"{one['chapter']}:{one['verses']}" for one in answer.get("options") or [answer]]
                self.assertIn(place, places)

    def test_bel_and_susanna_are_the_recorded_table(self):
        rows = {(r[0], r[1], r[2]): (r[3], r[4], r[5]) for r in (
            (row["left_book"], row["left_chapter"], row["left_verses"], row["right_book"], row["right_chapter"], row["right_verses"])
            for row in self.deuterocanon())}
        self.assertEqual(rows[("Dan", "13", "1-64")], ("Sus", "1", "1-64"))
        self.assertEqual(rows[("Dan", "13", "65")], ("Bel", "1", "1"))
        self.assertEqual(rows[("Dan", "14", "1-41")], ("Bel", "1", "2-42"))

    @staticmethod
    def deuterocanon() -> list[dict[str, str]]:
        path = sorted(DOUAY.glob("deuterocanon-numbering-68ea757a/*.tsv"))[0]
        lines = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("#")]
        keys = ["left_system", "left_book", "left_chapter", "left_verses", "right_system", "right_book", "right_chapter", "right_verses"]
        return [dict(zip(keys, line.split("\t"))) for line in lines]

    def test_what_is_not_expressed_is_said(self):
        for text, start, words in (
            ("Rom 7:15-8:4", 15, "chapter 8"), ("Jn 3:16ff", 16, "Read on"),
        ):
            with self.subTest(text=text):
                self.assertEqual(self.answers[text]["from"], start)
                self.assertIn(words, self.answers[text]["note"])
        self.assertEqual(self.answers["Lk 15:11-32; Jn 3"]["rest"], "Jn 3")
        self.assertIn("Jn 3", self.answers["Lk 15:11-32; Jn 3"]["note"])
        self.assertIn("modern", self.answers["Psalm 9"]["note"])
        self.assertIn("3 Kings", self.answers["3 Kings 17"]["note"])
        self.assertIn("NABRE", self.answers["Malachi 3"]["note"])
        self.assertIn("NABRE", self.answers["Joel 4"]["note"])
        self.assertIn("Ezra", self.answers["1 Esdras 3"]["note"])
        self.assertIn("not in this canon", self.answers["4 Esdras 2:36"]["note"])

    def test_answers_keep_their_shape(self):
        self.assertEqual(self.answers[""], {"kind": "empty"})
        self.assertEqual(self.answers["   "], {"kind": "empty"})
        tokens = {row["token"]: row["chapters"] for row in CANON}
        for text, answer in self.answers.items():
            with self.subTest(text=text):
                if answer["kind"] == "range":
                    self.assertTrue(answer["message"])
                elif answer["kind"] == "unknown":
                    self.assertIn(answer["part"], text)
                    self.assertIsInstance(answer["suggestions"], list)
                for one in answer.get("options") or ([answer] if answer["kind"] == "exact" else []):
                    self.assertTrue(1 <= one["chapter"] <= tokens[one["book"]])
                    self.assertRegex(one["verses"], r"^(?:\d+(?:-\d+)?)?$")
                    self.assertTrue(one["label"])
                if answer["kind"] == "choice":
                    self.assertGreater(len(answer["options"]), 1)

    def test_a_slip_is_answered_with_the_near_books(self):
        self.assertIn({"book": "John", "name": "John"}, self.answers["Jhon 3:16"]["suggestions"])
        self.assertEqual(self.answers["hello"]["suggestions"], [])

    def test_suggest(self):
        jo, ones, corinth, josue, finished, empty, rev, nothing, kings, digit = self.offered
        self.assertEqual(set(jo[:5]), {"Jos", "Job", "Joel", "Jon", "John"})
        self.assertEqual(ones, ["1Kings", "3Kings", "1Par"])
        self.assertEqual(set(corinth), {"1Cor", "1Par"})
        self.assertEqual(josue, ["Jos"])
        self.assertEqual(finished, ["John"])
        self.assertEqual(empty, [])
        self.assertEqual(rev, ["Apoc"])
        self.assertEqual(nothing, [])
        self.assertEqual(set(kings), {"1Kings", "2Kings", "3Kings", "4Kings"})
        self.assertEqual(len(digit), 2)


if __name__ == "__main__":
    unittest.main()
