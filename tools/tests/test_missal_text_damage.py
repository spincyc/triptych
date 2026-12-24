#!/usr/bin/env python3
"""Typing and scanning damage must not return to the Roman 1962 prayers or to either older Ordinary.

Each rule names a kind of damage a reader met on the page in December 2026. A place where the witness itself prints
the odd form is listed with its page, so that the list says exactly what the page still shows and why. A new hit is
either damage, to be corrected at its source, or another reading of the witness, to be added here with its page.
"""
from __future__ import annotations

import json
import re
import sys
import tomllib
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
PROPERS = ROOT / "src/sources/calendars/roman-1962/propers.yaml"
ENGLISH = ROOT / "src/sources/inventories/roman-1962-proper-translations-v1.toml"
CUMMISKEY = "edition.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861"

PLUS = re.compile(r"\+")
STOP_INSIDE = re.compile(r"(?<![\w℣℟])[\w’']{2,}\.\s+(?=[a-zæœ])")
SHORTENED = re.compile(r"\b(?:conf|bp|abp|virg|mart)\.")
ET_CETERA = re.compile(r"&c")
DOUBLE_MARK = re.compile(r"[,;:]\s*[,;:.]|[^\n ] {2,}[^ ]")
FINAL_COMMA = re.compile(r",\s*\Z")
SAME_LA = re.compile(r"\bPer eu[nm]dem\b[^.]*\.?\s*\Z")
SAME_EN = re.compile(r"\bsame\b[^.]*\.(?:\s*R\. Amen\.)?\s*\Z")
THROUGH_EN = re.compile(r"\b(?:Through our Lord|Thro['’])\.?[^.]*\s*\Z")
ORATIONS = re.compile(r"Collect|Secret|Postcommunion|Oratio|Prayer|Blessing")

# Lasance 1945, p. 874: "Through our Lord." beside "Per eúmdem Dóminum." in the facing Latin.
# The printing of 1946 does the same on pp. 1495 and 828.
WITNESS_CONCLUSION = {
    ("comm-s-canuti-regis-martyris", "main", "Collect"),
    ("prayers-saints-intercession", "main", "Collect"),
    ("prayers-saints-intercession-other", "main", "Collect"),
}
# The Palm Sunday responsory is study English, and its Latin repeats its respond with a cue.
WITNESS_ET_CETERA = {("palm-sunday", "main", "Responsory at the Entrance into the Church")}
# A head that the common continuation completes.
CONTINUED = {("easter-vigil", "main", "Communicantes of the Easter Vigil")}
# Rubrics of the 1861 lay missal that abbreviate a title or refer to a page of that book.
ORDINARY_STOP_INSIDE = {
    ("roman-1962", "oblatio/rubrica-incensatio-altaris"), ("roman-1962", "oblatio/rubrica-lavabo"),
    ("roman-pre-1955", "oblatio/rubrica-incensatio-altaris"), ("roman-pre-1955", "oblatio/rubrica-lavabo"),
    ("roman-pre-1955", "oblatio/rubrica-collecta-concede"),
    # "Ps. cxvii." and "etc. ut infra", as printed.
    ("roman-1962", "aspersio/vidi-aquam"), ("roman-pre-1955", "aspersio/vidi-aquam"),
    ("roman-pre-1955", "aspersio/rubrica-aspersio"),
}
ORDINARY_ET_CETERA = {
    ("roman-pre-1955", "conclusio/et-famulos"), ("roman-pre-1955", "conclusio/rubrica-postcommunio-paschalis"),
    ("roman-pre-1955", "oblatio/rubrica-secreta-concede"),
}


def masses(value):
    if isinstance(value, dict):
        if "key" in value and "propers" in value:
            yield value
        for child in value.values():
            yield from masses(child)
    elif isinstance(value, list):
        for child in value:
            yield from masses(child)


class ProperTextDamage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
        cls.latin = {}
        for mass in masses(yaml.load(PROPERS.read_text(encoding="utf-8"), Loader=loader)):
            for proper in mass["propers"]:
                if isinstance(proper.get("text"), str):
                    cls.latin.setdefault((mass["key"], "main", proper["name"]), proper["text"])
        cls.english = [((row["mass"], row.get("form_id", "main"), row["proper"]), text.get("source_id", ""), text["text"])
                       for row in tomllib.loads(ENGLISH.read_text(encoding="utf-8"))["entries"]
                       if "mass" in row for text in row.get("translations", ())
                       if text.get("lang") == "en" and text.get("text")]

    def hits(self, rule, languages=("la", "en"), allowed=frozenset()):
        rows = [("la", key, text) for key, text in self.latin.items()] if "la" in languages else []
        rows += [("en", key, text) for key, _, text in self.english] if "en" in languages else []
        return [(language, *key, text[max(0, found.start() - 20):found.end() + 20])
                for language, key, text in rows if key not in allowed for found in rule.finditer(text)]

    def test_the_sign_of_the_cross_is_not_a_plus_sign(self):
        self.assertEqual(self.hits(PLUS), [])

    def test_no_full_stop_stands_inside_a_sentence(self):
        self.assertEqual(self.hits(STOP_INSIDE), [])

    def test_no_title_is_shortened(self):
        self.assertEqual(self.hits(SHORTENED), [])
        self.assertEqual(self.hits(ET_CETERA, allowed=WITNESS_ET_CETERA), [])

    def test_marks_are_not_doubled_and_no_prayer_ends_in_a_comma(self):
        self.assertEqual(self.hits(DOUBLE_MARK), [])
        self.assertEqual(self.hits(FINAL_COMMA, allowed=CONTINUED), [])

    def test_the_abbreviated_through_comes_only_from_the_1861_book(self):
        others = [(key, source) for key, source, text in self.english
                  if re.search(r"\bThro['’]", text) and source != CUMMISKEY]
        self.assertEqual(others, [])

    def test_per_eundem_is_not_answered_by_through_our_lord(self):
        wrong = sorted({key for key, _, text in self.english
                        if ORATIONS.search(key[2]) and SAME_LA.search(self.latin.get(key, ""))
                        and THROUGH_EN.search(text) and not SAME_EN.search(text)})
        self.assertEqual(wrong, sorted(WITNESS_CONCLUSION))

    def test_corrected_readings(self):
        english = {(key[0], key[1], key[2]): text for key, _, text in self.english}
        self.assertIn("pietate concordes", self.latin["easter-monday", "main", "Postcommunion"])
        self.assertIn("aquam regenerationis operaris", self.latin["easter-vigil", "main", "Oration after the Second Prophecy"])
        self.assertIn("ignem sancti✠fica:", self.latin["easter-vigil", "main", "Blessing of the New Fire"])
        self.assertEqual(self.latin["easter-vigil", "main", "Blessing of the Baptismal Water"].count("✠"), 5)
        self.assertIn("O Lord, our God, and as", english["exaltatione-s-crucis", "main", "Postcommunion"])
        self.assertIn("all sin and by", english["commemoratione-omnium-fidelium-defunctorum", "third", "Postcommunion"])
        outside = english["commune-dedicationis-ecclesiae", "main", "Secret (Extra ecclesiam ipsam dedicatam)"]
        self.assertNotIn("temple", outside)


class OrdinaryTextDamage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.elements = [], {}
        for calendar in ("roman-1962", "roman-pre-1955"):
            document = json.loads((browser_data_root(ROOT) / f"structure/ordinary/{calendar}.json").read_text(encoding="utf-8"))
            for section in document["sections"]:
                for element in section["elements"]:
                    for text in element.get("translations") or ():
                        if text["lang"] in ("en", "la") and text.get("text"):
                            cls.rows.append((calendar, element["key"], text["lang"], text["text"]))
                            cls.elements[calendar, element["key"], text["lang"]] = text["text"]

    def hits(self, rule, allowed=frozenset()):
        return [(calendar, key, language, text[max(0, found.start() - 20):found.end() + 20])
                for calendar, key, language, text in self.rows if (calendar, key) not in allowed
                for found in rule.finditer(text)]

    def test_shared_rules(self):
        self.assertEqual(self.hits(PLUS), [])
        self.assertEqual(self.hits(DOUBLE_MARK), [])
        self.assertEqual(self.hits(SHORTENED), [])
        self.assertEqual(self.hits(STOP_INSIDE, ORDINARY_STOP_INSIDE), [])
        self.assertEqual(self.hits(ET_CETERA, ORDINARY_ET_CETERA), [])

    def test_no_rubric_sends_the_reader_to_a_page_of_another_book(self):
        shown = [row for row in self.rows if row[0] == "roman-1962"
                 and re.search(r"\bpage\b|\bN\. ?B\.|this mark|may be seen", row[3])]
        self.assertEqual(shown, [])

    def test_the_canon_keeps_its_signs_of_the_cross(self):
        # Mame 1922, pp. 301-310, and the 1962 typical edition agree on these numbers.
        counts = {"canon/te-igitur": 3, "canon/quam-oblationem": 5, "canon/qui-pridie": 1, "canon/simili-modo": 1,
                  "canon/unde-et-memores": 5, "canon/supplices": 2, "canon/per-quem": 3, "canon/per-ipsum": 5,
                  "communio/pax-domini": 3, "oblatio/veni-sanctificator": 1}
        for calendar in ("roman-1962", "roman-pre-1955"):
            for key, count in counts.items():
                with self.subTest(calendar=calendar, key=key):
                    self.assertEqual(self.elements[calendar, key, "la"].count("✠"), count)

    def test_the_command_to_drink_stands_before_the_form_of_the_chalice(self):
        for calendar in ("roman-1962", "roman-pre-1955"):
            with self.subTest(calendar=calendar):
                self.assertTrue(self.elements[calendar, "canon/simili-modo", "en"].endswith("Take ye; and drink ye all of this:"))
                self.assertTrue(self.elements[calendar, "canon/forma-sanguinis", "en"].startswith("For this is the Chalice of My"))


if __name__ == "__main__":
    unittest.main()
