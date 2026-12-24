"""The sprinkling, the Communion of the faithful and the prayers after Low Mass.

None of them is a part of every Mass, and no date says when they are used. The
Order of Mass page states it; the day page leaves them out.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
INVENTORIES = ROOT / "src/sources/inventories"
WORKS = ROOT / "src/sources/works"
RECEIPT = ROOT / "workflows/reviews/mass-occasional-parts-second-reading-2026-12-23/receipt.json"
LITURGY = ROOT / "src/web/browser/liturgy"
NODE = shutil.which("node")
sys.path.insert(0, str(ROOT / "scripts"))
from _reader_publication_products import _tool  # noqa: E402

BOOKS = ("roman-1962", "roman-pre-1955")
FAITHFUL = "communio/communio-fidelium-"
SAID = {
    "sunday-sprinkling": "aspersio/",
    "sunday-sprinkling-in-paschal-time": "aspersio/",
    "communion-of-the-faithful": FAITHFUL,
    "prayers-after-low-mass": "preces-post-missam/",
}


def inventory(key: str) -> dict:
    return tomllib.loads((INVENTORIES / f"{key}-ordo-missae-v1.toml").read_text(encoding="utf-8"))


def occasion_of(element: dict) -> str | None:
    return next((one["occasion"] for one in element["conditions"] if one["kind"] == "occasional"), None)


class OccasionalParts(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tool = _tool(ROOT, "mass-ordinary")
        held = cls.enterClassContext(tempfile.TemporaryDirectory())
        subprocess.run([sys.executable, str(ROOT / "tools/mass-ordinary"), "structure", "--out", held],
                       cwd=ROOT, check=True, capture_output=True, text=True)
        cls.paths = {key: Path(held) / f"structure/ordinary/{key}.json" for key in BOOKS}
        cls.files = {key: json.loads(path.read_text(encoding="utf-8")) for key, path in cls.paths.items()}
        cls.parts = {key: {one["key"]: one for section in file["sections"] for one in section["elements"]}
                     for key, file in cls.files.items()}

    def text(self, book: str, key: str, lang: str) -> str:
        return next(one["text"] for one in self.parts[book][key]["translations"] if one["lang"] == lang)

    def test_they_stand_at_their_places_and_name_their_occasion(self) -> None:
        for book, count in (("roman-1962", (16, 7, 6)), ("roman-pre-1955", (11, 12, 6))):
            with self.subTest(book=book):
                sections = [one["key"] for one in self.files[book]["sections"]]
                self.assertEqual((sections[0], sections[-1]), ("aspersio", "preces-post-missam"))
                order = list(self.parts[book])
                found = {key: occasion_of(one) for key, one in self.parts[book].items() if occasion_of(one)}
                self.assertEqual(tuple(sum(key.startswith(head) for key in found) for head in
                                       ("aspersio/", FAITHFUL, "preces-post-missam/")), count)
                self.assertEqual(sum(count), len(found))
                self.assertTrue(all(key.startswith(SAID[occasion]) for key, occasion in found.items()))
                # After the Precious Blood and before the last ablution.
                faithful = [order.index(key) for key in found if key.startswith(FAITHFUL)]
                self.assertEqual(faithful, list(range(faithful[0], faithful[0] + len(faithful))))
                self.assertGreater(faithful[0], order.index("communio/domine-non-sum-dignus"))

    def test_the_two_books_differ_before_the_communion_of_the_faithful(self) -> None:
        # Rubricae generales (1960) n. 503: "omissis confessione et absolutione".
        confession = {FAITHFUL + one for one in ("confiteor", "rubrica-absolutio", "misereatur", "indulgentiam")}
        self.assertLessEqual(confession, set(self.parts["roman-pre-1955"]))
        self.assertTrue(confession.isdisjoint(self.parts["roman-1962"]))
        for book in BOOKS:
            self.assertEqual(self.text(book, FAITHFUL + "ecce-agnus-dei", "la"),
                             "Ecce Agnus Dei, ecce qui tollit peccáta mundi.")
            self.assertEqual(self.text(book, FAITHFUL + "corpus-domini", "la"),
                             "Corpus Dómini nostri Jesu Christi custódiat ánimam tuam in vitam ætérnam. Amen.")
            self.assertIn("allelúja, allelúja.", self.text(book, "aspersio/vidi-aquam", "la"))

    def test_the_prayers_are_printed_texts_and_only_rubrics_have_study_english(self) -> None:
        for book in BOOKS:
            for key, one in self.parts[book].items():
                if not occasion_of(one):
                    continue
                with self.subTest(book=book, key=key):
                    sides = {side["lang"]: side for side in one["translations"]}
                    self.assertEqual(set(sides), {"en", "la"})
                    study = sides["en"]["rights"] == "project-created"
                    self.assertEqual(study, one["kind"] in ("rubric", "heading"))
                    self.assertEqual(one["absent"]["spanish"], "spanish-study-unavailable")

    def test_the_statements_say_when_and_fold_what_is_outside_the_order(self) -> None:
        for book in BOOKS:
            with self.subTest(book=book):
                groups = self.files[book]["undated"]["groups"]
                over = lambda key: [one for one in groups if key in one["elements"]]  # noqa: E731
                self.assertTrue(any(one.get("folded") and "Sunday" in one["text"] for one in over("aspersio/asperges-me")))
                self.assertTrue(any(one.get("folded") and "Not in the Missal" in one["text"]
                                    for one in over("preces-post-missam/salve-regina")))
                communion = over(FAITHFUL + "ecce-agnus-dei")
                self.assertTrue(communion and not any(one.get("folded") for one in communion))
                self.assertIn("receive Communion", communion[0]["text"])
                leo = " ".join(one["text"] for one in over("preces-post-missam/ave-maria"))
                self.assertEqual("1960" in leo, book == "roman-1962")

    @unittest.skipUnless(NODE, "node is not installed")
    def test_no_dated_mass_shows_them_or_reports_them_missing(self) -> None:
        script = """
const seating = require(process.argv[1]), file = require(process.argv[2]);
const out = ['pentecost-10', 'easter-sunday', 'commemoratione-omnium-fidelium-defunctorum'].map((mass) => {
  const all = seating.resolveElements(file, {}, {'proper-rite-context':
    {calendar: file.calendar, mass, formId: 'main', properRows: []}});
  return all.shown.map((row) => row.element.key).concat(all.unresolved.map((row) => row.element));
});
process.stdout.write(JSON.stringify(out));"""
        for book in BOOKS:
            ran = subprocess.run([NODE, "-e", script, str(LITURGY / "ordinary-seating.js"), str(self.paths[book])],
                                 capture_output=True, text=True, check=False)
            self.assertEqual(ran.returncode, 0, ran.stderr)
            for keys in json.loads(ran.stdout):
                self.assertFalse([key for key in keys if key.startswith(tuple(SAID.values()))], book)

    def test_an_unknown_occasion_or_a_bare_insertion_is_refused(self) -> None:
        entry = {"key": "x", "kind": "rubric",
                 "conditions": [{"kind": "occasional", "occasion": "weddings", "basis": "n. 1"}]}
        with self.assertRaisesRegex(self.tool.SourceError, "names occasion 'weddings'"):
            self.tool.element_conditions(entry, {}, "x", "demo")
        source, file = inventory("roman-1962"), self.files["roman-1962"]
        table = source["undated"]
        low = next(one for one in table["rules"] if one.get("occasion") == "prayers-after-low-mass")
        rest = [one for one in table["rules"] if one is not low]
        outside = next(one for one in rest if one.get("predicate"))
        for rules, words in (
            (rest, "without a statement"),
            ([*rest, low | {"folded": " "}], "folded label"),
            ([*(one for one in rest if one is not outside), low, outside | {"folded": "x"}], "fold only an occasion"),
            ([*rest, low | {"predicate": "1962-requiem"}], "name one predicate, rite, occasion"),
        ):
            with self.subTest(words=words), self.assertRaisesRegex(self.tool.SourceError, words):
                self.tool.undated_table(source | {"undated": table | {"rules": rules}}, file["sections"], file["slots"],
                                        {one["variable"]: one for one in file["appointments"]}, "demo")

    def test_the_second_reading_is_of_these_exact_texts(self) -> None:
        receipt = json.loads(RECEIPT.read_text(encoding="utf-8"))
        total = 0
        for row in receipt["artifacts"]:
            (path,) = WORKS.glob(f"*/*/editions/*/artifacts/{row['artifact'].rsplit('.', 1)[1]}/text.tsv")
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), row["text_sha256"], row["artifact"])
            with path.open(encoding="utf-8", newline="") as stream:
                rows = list(csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE))
            self.assertEqual(len(rows), row["rows"], row["artifact"])
            total += len(rows)
        self.assertEqual(total, receipt["result"]["rows"])


if __name__ == "__main__":
    unittest.main()
