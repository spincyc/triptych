#!/usr/bin/env python3
"""Regression checks for the Ordinary layer, and for the page that shows it.

The interesting failures here are not crashes. They are a prayer served under
the wrong name and a surface-limited text escaping its source-study quarantine,
and neither would raise anything.

Two of the checks below exist because of specific, recorded near-misses. The
1861 Canon and the postconciliar Eucharistic Prayer I differ at eleven places,
among them both consecratory forms, so serving the one as the other would put a
wrong text at the most consequential locus in the rite; `test_prayer_one_is_not
_the_1861_canon` holds that boundary. Surface-specific permissions are retained
only in source-study records, while the assembled Ordinary exposes a typed,
provider-neutral absence and no recoverable text or attribution.

The browser half runs the real `day.js` and `ordinary-seating.js` under node
against the real generated files, for the reason `calendar-rubrics check` runs
`assembly-model.js` that way: a Python re-implementation would drift from the
page.
"""

from argparse import Namespace
from collections import Counter
from copy import deepcopy

import csv
import hashlib
import importlib.machinery
import importlib.util
import json
import shutil
import subprocess
import tempfile
import tomllib
import unittest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import browser_data_root, read_json

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _gzip_packs

DATA = browser_data_root(ROOT) / 'structure/ordinary'
PROPERS = browser_data_root(ROOT) / 'structure/propers'


def read_proper_structure(calendar: str) -> dict:
    return read_json(f"structure/propers/{calendar}.json", ROOT)


def read_proper_mass(calendar: str, key: str) -> dict:
    packed = PROPERS / "mass-packs" / calendar / f"{_gzip_packs.bucket_name(key, _gzip_packs.MASS_PACKS_BUCKETS)}.json.gz"
    if packed.is_file():
        return _gzip_packs.read_json_or_gz(packed)[key]["mass"]
    return json.loads((PROPERS / "mass" / calendar / f"{key}.json").read_text(encoding="utf-8"))["mass"]
DAY_JS = ROOT / "src" / "web" / "browser" / "liturgy" / "day.js"
DAY_HTML = ROOT / "src" / "web" / "browser" / "liturgy" / "day.html"
FORMULARY_JS = ROOT / "src" / "web" / "browser" / "liturgy" / "liturgy.js"
FORMULARY_HTML = ROOT / "src" / "web" / "browser" / "liturgy" / "index.html"
FORMULARY_READER_JS = (
    ROOT / "src" / "web" / "browser" / "liturgy" / "propers-reader.js"
)
READING_CONTENTS_JS = (
    ROOT / "src" / "web" / "browser" / "liturgy" / "reading-contents.js"
)
PLACEMENT_NOTES_JS = (
    ROOT / "src" / "web" / "browser" / "liturgy" / "proper-placement-notes.js"
)
DAY_MISSAL_CSS = ROOT / "src" / "web" / "browser" / "liturgy" / "day-missal.css"
TOOL = ROOT / "tools" / "mass-ordinary"
POST_INVENTORY = (
    ROOT / "src" / "sources" / "inventories" / "postconciliar-ordo-missae-v1.toml"
)
ROMAN_1962_INVENTORY = (
    ROOT / "src" / "sources" / "inventories" / "roman-1962-ordo-missae-v1.toml"
)

ICEL_SOURCE_ID = (
    "edition.international-commission-on-english-in-the-liturgy."
    "music-for-the-roman-missal.2010-chants-web-2026-08-21"
)
ICEL_ACKNOWLEDGEMENT = (
    "Excerpts from the English translation of The Roman Missal © 2010, "
    "International Commission on English in the Liturgy Corporation. "
    "All rights reserved."
)
ICEL_ARTIFACT_SUFFIXES = (
    "greeting", "penitential-act", "kyrie", "gloria", "liturgy-word", "credo-1",
    "orate-fratres", "preface-dialogue", "sanctus", "memorial-acclamation",
    "doxology", "lords-prayer", "sign-of-peace", "agnus-dei", "communion",
    "blessing", "dismissal",
)
ELLC_SOURCE_ID = (
    "edition.english-language-liturgical-consultation.praying-together.1998"
)

# `qualified-public-domain` (publication policy priority 6) is publishable only
# beside its record's verbatim notice; `tools/mass-ordinary` enforces that.
PUBLISHABLE = {"public-domain", "project-created", "qualified-public-domain"}


def load(name: str) -> dict:
    return json.loads((DATA / (name + ".json")).read_text(encoding="utf-8"))


def elements(file: dict):
    for section in file["sections"]:
        for element in section["elements"]:
            yield element


class OrdinaryStructure(unittest.TestCase):
    """What the generated files must say, whatever the page does with them."""

    def setUp(self) -> None:
        if not DATA.is_dir():
            self.skipTest("no ordinary layer written; run `tools/tpt mass-ordinary structure`")
        calendars = [row["calendar"] for row in load("index")["calendars"]]
        self.files = {calendar: load(calendar) for calendar in calendars}

    def test_every_element_has_text_or_a_stated_reason(self) -> None:
        """The one thing this layer must never emit is a silent gap."""
        for name, file in self.files.items():
            for element in elements(file):
                if not element["translations"]:
                    self.assertTrue(
                        element["absent"]["english"],
                        f"{name}: {element['key']} has no English and names no reason",
                    )

    def test_no_witness_reaches_the_page_without_publishable_rights(self) -> None:
        for name, file in self.files.items():
            for witness in file["translations"]:
                self.assertIn(witness["rights"], PUBLISHABLE, name)
                if witness["rights"] == "qualified-public-domain":
                    self.assertTrue(witness.get("acknowledgement"),
                                    f"{name}: a qualified witness must carry its notice")
            for element in elements(file):
                for translation in element["translations"] or []:
                    self.assertIn(translation["rights"], PUBLISHABLE,
                                  f"{name}: {element['key']}")

    def test_surface_limited_rights_never_reach_the_assembled_ordinary(self) -> None:
        """A permission for another surface is not an assembled-data right."""
        for name, file in self.files.items():
            for witness in file["translations"]:
                self.assertNotEqual(witness["rights"], "licensed-free", name)
            for element in elements(file):
                for translation in element["translations"] or []:
                    self.assertNotEqual(
                        translation["rights"], "licensed-free",
                        f"{name}: {element['key']}",
                    )

    def test_restricted_provenance_never_enters_the_public_payload(self) -> None:
        """Restricted provenance stays source-only; public absence is text-free."""
        with POST_INVENTORY.open("rb") as handle:
            source = tomllib.load(handle)
        restricted = source["restricted_witnesses"]
        self.assertEqual(len(restricted), 1)
        icel = restricted[0]
        self.assertEqual(icel["id"], ICEL_SOURCE_ID)
        self.assertEqual(icel["lang"], "en")
        self.assertEqual(icel["state"], "rights-restricted")
        self.assertEqual(icel["acknowledgement"], ICEL_ACKNOWLEDGEMENT)
        prefix = "artifact." + ICEL_SOURCE_ID.removeprefix("edition.") + "."
        self.assertEqual(icel["artifacts"], [prefix + one for one in ICEL_ARTIFACT_SUFFIXES])

        file = self.files["postconciliar"]
        serialized = json.dumps(file, ensure_ascii=False, sort_keys=True)
        self.assertNotIn(ICEL_SOURCE_ID, serialized)
        self.assertNotIn(ICEL_ACKNOWLEDGEMENT, serialized)
        self.assertNotIn(icel["label"], serialized)
        self.assertNotIn(ELLC_SOURCE_ID, serialized)
        self.assertNotIn("English Language Liturgical Consultation", serialized)
        self.assertNotIn("International Commission on English", serialized)
        self.assertNotIn("licensed-free", serialized)
        # Exact accepted source offers: independently reviewed historical
        # witnesses and separately labelled project studies never clear ICEL.
        cummiskey = "edition.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861"
        # 2026-11-12: the first n. 131 private-preparation petition joins
        # Cummiskey in both languages, while In spiritu humilitatis leaves the
        # Cummiskey Latin for the collated Pustet 1862 body
        # (missal-english-completion-2026-10-29/postconciliar/
        # 2026-11-12-ordinary-preparation-admission.json and
        # ordinary-in-spiritu-2008-source-admission-2026-11-12.json).
        # 2026-11-14 (public-domain witness campaign and the installed Lava me
        # package): the Pustet 1862 paschal dismissal, the Wroclaw antiphonary
        # Lava me, the 1946 Lasance printing and three new study Englishes.
        expected_witnesses = {
            ("edition.triptych.ordinary-study-spanish.2026-12-16", "es"): 42,
            ("edition.remigio-vilarino.devocionario-completo.1923-bilbao-quinta", "es"): 4,
            (cummiskey, "en"): 24, (cummiskey, "la"): 24,
            ("edition.triptych.postconciliar-kyrie-greek-study-arrangement.study-arrangement-20261124", "la"): 1,
            ("edition.catholic-church.missale-romanum.pustet-ratisbon-1862", "la"): 2,
            ("edition.anonymous.antiphonarium-wroclaw-r503.1375-1400-manuscript", "la"): 1,
            ("edition.anselm-schott.das-vollstandige-romische-messbuch.herder-second-revised-1929", "la"): 1,
            ("edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945-printing-1946", "en"): 3,
            ("edition.triptych.postconciliar-ordinary-fraction-perceptio-study-english-20261114.study-english-20261114", "en"): 2,
            ("edition.triptych.postconciliar-ordinary-lava-me-study-english-20261112.study-english-20261112", "en"): 1,
            ("edition.triptych.postconciliar-ordinary-ancient-frames-study-english-20261030.study-english-20261030", "en"): 5,
            ("edition.catholic-church.breviarium-romanum.blackwood-bute-winter-1908", "en"): 1,
            ("edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945", "en"): 7,
            ("edition.triptych.english-completion-20261030-kyrie-sixfold-study-arrangement.study-arrangement-20261030", "en"): 1,
            ("edition.triptych.postconciliar-coldrev-2026-11-25-ordinary-qpd.2026-11-25-communicantes-qpd", "la"): 1,
            ("edition.triptych.postconciliar-coldrev-2026-11-25-prefaces.2026-11-25-four-mame-prefaces-la", "la"): 4,
            ("edition.triptych.postconciliar-coldrev-2026-11-25-prefaces.2026-11-25-joseph-prefaces-study-en", "en"): 2,
            ("edition.triptych.postconciliar-common-communicantes-study-english-20261030.study-english-20261030", "en"): 1,
            ("edition.triptych.postconciliar-ordinary-domine-qui-dixisti-study-english-20261030.study-english-20261030", "en"): 1,
            ("edition.triptych.postconciliar-ordinary-peace-invitation-study-english-20261030.study-english-20261030", "en"): 1,
            ("edition.triptych.postconciliar-ordinary-supplices-study-english-20261030.study-english-20261030", "en"): 1,
            ("edition.catholic-church.vulgata-clementina.ebible-latvuc", "la"): 4,
            ("edition.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam", "la"): 7,
            ("edition.archdiocese-of-milan.missale-ambrosianum.milan-de-sirturis-1712", "la"): 1,
            ("edition.catholic-church.breviarium-romanum.pustet-ratisbon-pars-hiemalis-1888", "la"): 1,
        }
        self.assertEqual({(row["source_id"], row["lang"]): row["held"]
                          for row in file["translations"]}, expected_witnesses)
        expected_absences = {
            # 2026-11-14: the fraction formula moved here from the retired
            # no-antecedent-witness key (its Pustet 1862 collation is made).
            "antecedent-diverges-at-named-words": (
                4, "rights-restricted", "rights-withheld"
            ),
            # 2026-10-19 (C2 G5): the appointed Pentecost Preface and paschal
            # dismissal stand-ins add two English rights absences and two
            # Latin publication-unresolved absences. 2026-11-14: the paschal
            # dismissal now holds the Pustet 1862 Latin and the 1946 Lasance
            # English, so one of each remains.
            "appointed-text-printed-with-formulary": (
                1, "unresolved", "rights-unresolved"
            ),
            "approved-english-publication-restriction": (
                11, "rights-restricted", "rights-withheld"
            ),
            # 2026-11-14: Lava me holds the Wroclaw antiphonary Latin.
            "editio-typica-new-matter": (
                13, "rights-restricted", "rights-withheld"
            ),
            "element-spans-mixed-availability": (3, "unavailable", "model-gap"),
            "element-spans-mixed-matter": (3, "unavailable", "model-gap"),
            "no-fixed-text": (3, "unavailable", "not-applicable"),
            # The n. 131 parent is now a text-free structural anchor in both
            # languages; its old quiet-prayer and divergence reasons move to
            # the unavailable second alternative, so those counts hold.
            "not-a-text": (28, "unavailable", "not-applicable"),
            "spanish-misal-restricted": (21, "rights-restricted", "rights-withheld"),
            "spanish-outside-ordinary": (7, "unavailable", "outside-layer"),
            "official-exemplar-not-carried": (5, "unavailable", "witness-gap"),
            # 2026-11-14: Lava me and the two Fraction/Perceptio prayers hold
            # study English.
            "priest-prayer-said-quietly": (1, "unavailable", "no-exemplar"),
            "proper-text-outside-ordinary": (6, "unavailable", "outside-layer"),
        }
        self.assertEqual(
            {
                row["key"]: (row["count"], row["state"], row["kind"])
                for row in file["absences"]
            },
            expected_absences,
        )
        for absence in file["absences"]:
            self.assertEqual(set(absence), {"key", "label", "count", "state", "kind"})
            self.assertTrue(absence["label"].strip())
            self.assertEqual(
                absence["state"],
                {
                    "rights-withheld": "rights-restricted",
                    "rights-unresolved": "unresolved",
                }.get(absence["kind"], "unavailable"),
            )
        affected = [
            element for element in elements(file)
            if element["absent"]["english"]
            == "approved-english-publication-restriction"
        ]
        # Independent old-source joins do not publish the approved English;
        # the remaining restricted nodes retain text-free typed absences.
        # Two of the four ordinary dismissal formulas still need English.
        self.assertEqual(len(affected), 11)
        for element in affected:
            self.assertFalse(
                any(row["lang"] == "en" for row in (element["translations"] or [])),
                element["key"],
            )

        languages = {one["lang"]: one for one in file["languages"]}
        # All 61 original IDs remain; nine source-complete child boundaries
        # refine three preserved structural parents (eight plus bishop), and
        # the 2026-11-12 n. 131 admission adds two alternatives under the
        # preserved private-preparation parent, the first held in both
        # languages and the second wholly absent. 2026-11-14: the paschal
        # dismissal and Lava me gain both languages, Fraction and Perceptio
        # English. 2026-11-25: 8 historical Prefaces (LA+EN) and QPD Latin
        # communicantes (n. 86) bring totals to 48/80 EN and 45/80 LA.
        self.assertEqual((languages["en"]["held"], languages["en"]["elements"]),
                         (50, 83))
        self.assertEqual((languages["la"]["held"], languages["la"]["elements"]),
                         (47, 83))
        self.assertEqual(languages["en"]["elements"] - languages["en"]["held"], 33)
        self.assertEqual(languages["la"]["elements"] - languages["la"]["held"], 36)
        held_elements = [one for one in elements(file) if one["translations"]]
        wholly_absent = [one for one in elements(file) if not one["translations"]]
        self.assertEqual((len(held_elements), len(wholly_absent)), (50, 33))

        self.assertEqual({row["lang"] for row in source["witnesses"]}, {"la", "en", "es"})
        self.assertEqual(len({(row["id"], row["lang"]) for row in source["witnesses"]}),
                         len(source["witnesses"]))
        self.assertEqual(
            {absence["kind"] for absence in source["absences"]},
            {
                "model-gap", "no-exemplar", "not-applicable", "outside-layer",
                "rights-withheld", "witness-gap",
                # 2026-10-19 (C2 G5): a formulary's appointed Preface and
                # dismissal, whose publication basis is not established.
                "rights-unresolved",
            },
        )
        source_elements = [element for section in source["sections"]
                           for element in section.get("elements", [])]
        english_keys = {row["key"] for row in source_elements if "english" in row}
        latin_keys = {row["key"] for row in source_elements if "latin" in row}
        self.assertLessEqual(latin_keys, english_keys)
        # 2026-11-25: communicantes n. 86 now holds QPD Latin, leaving three
        # English-only study renderings.
        self.assertEqual(english_keys - latin_keys,
                         {"domine-iesu-christe-qui-dixisti",
                          "fractio", "perceptio-corporis-et-sanguinis"})

    def test_dismissal_bodies_follow_the_selected_formula_and_its_source(self) -> None:
        file = self.files["postconciliar"]
        group = next(group for group in file["variants"] if group["group"] == "dismissal-form")
        self.assertEqual([opt["id"] for opt in group["options"]], [
            "dismissal-mass-ended", "dismissal-gospel", "dismissal-glorifying", "dismissal-peace",
        ])
        rows = {
            row["alternatives"][0]["option"]: row for row in elements(file)
            if any(alt["group"] == "dismissal-form" for alt in row.get("alternatives", []))
        }
        self.assertEqual(set(rows), {opt["id"] for opt in group["options"]})
        for option, row in rows.items():
            with self.subTest(option=option):
                self.assertEqual([(r["kind"], r["variable"]) for r in row["conditions"]],
                                 [("unappointed", "dismissal")])
                if option in {"dismissal-gospel", "dismissal-glorifying"}:
                    self.assertFalse(row["translations"])
                    self.assertEqual(row["absent"], {"english": "approved-english-publication-restriction",
                                                    "latin": "editio-typica-new-matter",
                                                    "spanish": "spanish-misal-restricted"})
                    continue
                sides = {side["lang"]: side for side in row["translations"]}
                first = option == "dismissal-mass-ended"
                self.assertEqual(sides["la"]["text"].splitlines(),
                                 ["Ite, missa est." if first else "Ite in pace.", "R. Deo grátias."])
                self.assertEqual(sides["en"]["text"].splitlines(),
                                 ["P. Go, the Mass is ended." if first else "Go in peace.", "R. Thanks be to God."])
                self.assertEqual(sides["la"]["target_wording"], "word-exact")
                self.assertEqual(sides["en"]["relation"], "antecedent")
                for side in sides.values():
                    self.assertEqual([turn["speaker"] for turn in side["turns"]], ["deacon-or-priest", "all"])
                    if not first:
                        self.assertIn("Sant 2, 16" if side["lang"] == "es" else "James 2:16",
                                      side["reading_note"])

    def test_modern_kyrie_keeps_the_historical_greek_in_six_target_turns(self) -> None:
        kyrie = next(item for item in elements(self.files["postconciliar"])
                     if item["key"] == "ritus-initiales/kyrie")
        sides = {row["lang"]: row for row in kyrie["translations"]}
        greek = sides["la"]
        self.assertEqual(greek["target_wording"], "word-exact")
        self.assertIn("glj.htm#b41", greek["collation_finding"])
        self.assertIn("Greek in Latin characters", greek["reading_note"])
        self.assertEqual(greek["text"].splitlines(), ["Kyrie eleison."] * 2
                         + ["Christe eleison."] * 2 + ["Kyrie eleison."] * 2)
        for side in (greek, sides["en"], sides["es"]):
            self.assertEqual([turn["dialogue_role"] for turn in side["turns"]],
                             ["versicle", "response"] * 3)
            self.assertTrue(all(turn["speaker"] is None for turn in side["turns"]))
        self.assertEqual(kyrie["conditions"][0]["options"], ["pa-iii"])

    def test_postconciliar_english_remains_literal_historical_source(self) -> None:
        source = tomllib.loads(POST_INVENTORY.read_text())
        source_elements = {section["key"] + "/" + row["key"]: row
                           for section in source["sections"]
                           for row in section["elements"]}
        witness = next(row for row in source["witnesses"] if row["lang"] == "en")
        self.assertIn("Historical English antecedent", witness["label"])
        self.assertIn("NOT the approved", witness["label"])
        base = ROOT / "src/sources/works/eugene-cummiskey/roman-missal-english-laity/editions/philadelphia-1861/artifacts"
        artifacts = {}
        for directory in base.iterdir():
            path = directory / "artifact.toml"
            if path.exists():
                record = tomllib.loads(path.read_text())
                artifacts[record["id"]] = record
        # Nineteen original literal joins stay immutable. The twentieth,
        # Agnus, deliberately changes witness to supply all three invocations.
        original_keys = {
            "ritus-initiales/gloria-in-excelsis", "symbolum/symbolum-nicaenum",
            "praeparatio-donorum/in-spiritu-humilitatis", "praeparatio-donorum/orate-fratres",
            "prex-eucharistica/praefationis-dialogus", "prex-eucharistica/sanctus",
            "prex-eucharistica/doxologia", "ritus-communionis/pater-noster",
            "ritus-communionis/pax-domini", "ritus-communionis/purificatio",
        } | {"prex-eucharistica/" + key for key in
             ("te-igitur", "memento-domine", "hanc-igitur", "quam-oblationem",
              "unde-et-memores", "supra-quae", "memento-etiam", "nobis-quoque", "per-quem")}
        found = {}
        for element in elements(self.files["postconciliar"]):
            if element["key"] not in original_keys:
                continue
            english = next((row for row in element["translations"] or []
                            if row["lang"] == "en"), None)
            if english is None:
                continue
            found[element["key"]] = english
            self.assertEqual(english["source_id"], witness["id"])
            self.assertEqual(english["rights"], "public-domain")
            self.assertEqual((english["relation"], english["collation"]),
                             ("antecedent", "uncollated"))
            self.assertNotIn("target_wording", english)
            self.assertNotIn("collation_finding", english)
            self.assertIn("NOT THE APPROVED ENGLISH", english["note"])
            self.assertIn("1861", english["note"])
            block = source_elements[element["key"]]["english"]
            self.assertEqual(english["reading_note"], block["reading_note"])
            self.assertIn("Historical English (Cummiskey, 1861)", english["reading_note"])
            self.assertIn("not the approved 2011 translation", english["reading_note"])
            artifact = artifacts[block["artifact"]]
            self.assertEqual(artifact["rights_status"], "public-domain")
            self.assertEqual(artifact["rights_jurisdiction"], "United States")
            payload = ROOT / artifact["path"]
            self.assertEqual(hashlib.sha256(payload.read_bytes()).hexdigest(), artifact["sha256"])
            with payload.open() as handle:
                rows = list(csv.DictReader(handle, delimiter="\t"))
            expected = "\n".join(row["english"].strip()
                                 for key in block["elements"]
                                 for row in rows if row["element_key"] == key)
            self.assertEqual(english["text"], expected, element["key"])
        self.assertEqual(set(found), original_keys)
        pater = found["ritus-communionis/pater-noster"]
        self.assertIn("P. Amen.", pater["text"])
        self.assertIn("additional priest P. Amen.", pater["note"])
        self.assertIn("source-only", pater["note"])
        self.assertIn("SOURCE-ONLY DIVISION AND ENDING", pater["reading_note"])
        self.assertIn("additional priest Amen", pater["reading_note"])
        self.assertNotIn("turns", pater)
        agnus_element = next(row for row in elements(self.files["postconciliar"])
                             if row["key"] == "ritus-communionis/agnus-dei")
        agnus = next(row for row in agnus_element["translations"] if row["lang"] == "en")
        self.assertEqual(agnus["source_id"],
                         "edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945")
        self.assertEqual(hashlib.sha256(agnus["text"].encode()).hexdigest(),
                         "7dbcb574c3ea80f09b5e1dd9ca93e54878bbf58c6eb7bc4fc31d772ec867cc8b")
        self.assertNotIn("*", agnus["text"])
        self.assertEqual(len(agnus["turns"]), 3)
        self.assertTrue(all(row["speaker"] is None and row["dialogue_role"] is None
                            for row in agnus["turns"]))
        self.assertIn("not approved Missal English", agnus["reading_note"])
        # Full English never rewrites the literal abbreviated Latin witness.
        old_latin = next(row for row in agnus_element["translations"] if row["lang"] == "la")
        self.assertEqual(old_latin["text"].count("*"), 3)
        for key in ("hanc-igitur", "memento-etiam", "nobis-quoque"):
            self.assertIn("target", found["prex-eucharistica/" + key]["note"])
            self.assertRegex(found["prex-eucharistica/" + key]["note"], r"parenthesised|optional")

    def test_structured_turns_are_lossless_translation_local_metadata(self) -> None:
        """The generator preserves source rows; it never invents turn text."""
        found = []
        allowed_speakers = {None, "all", "priest", "server", "bishop",
                            "communicant", "deacon-or-priest", "lector", "deacon"}
        allowed_roles = {None, "versicle", "response"}
        for calendar, file in self.files.items():
            for element in elements(file):
                self.assertNotIn("turns", element, f"{calendar}: {element['key']}")
                for translation in element["translations"] or []:
                    turns = translation.get("turns")
                    if turns is None:
                        continue
                    found.append((calendar, element["key"], translation["lang"], turns))
                    self.assertTrue(turns)
                    keys = [turn["key"] for turn in turns]
                    self.assertEqual(len(keys), len(set(keys)))
                    self.assertEqual(
                        "\n".join(turn["text"] for turn in turns),
                        translation["text"],
                        f"{calendar}: {element['key']}: {translation['lang']}",
                    )
                    for turn in turns:
                        self.assertEqual(
                            set(turn),
                            {"key", "speaker", "dialogue_role", "action",
                             "printed_marker", "text"} | ({"gloss"} if turn.get("gloss") is True else set()),
                        )
                        # The reviewed marker is the row's own head letter,
                        # one space, then spoken matter; the row text itself
                        # is never shortened in the generated data.
                        self.assertIn(turn["printed_marker"], (None, "P.", "R."))
                        if turn["printed_marker"] is not None:
                            self.assertTrue(
                                turn["text"].startswith(turn["printed_marker"] + " "),
                                (calendar, element["key"], turn["key"]),
                            )
                        else:
                            self.assertNotRegex(turn["text"], r"^(?:[PRVS]\.|[℣℟])")
                        self.assertRegex(turn["key"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                        self.assertIn(turn["speaker"], allowed_speakers)
                        self.assertIn(turn["dialogue_role"], allowed_roles)
                        self.assertIn(turn["action"], (None, True))
                        self.assertIsInstance(turn["text"], str)
                        self.assertTrue(turn["text"])
                        if turn["action"] is True:
                            self.assertIsNone(turn["speaker"])
                            self.assertIsNone(turn["dialogue_role"])

        reached = {(calendar, key, lang) for calendar, key, lang, _turns in found}
        roman_elements = {
            "praeparatio/confiteor-sacerdotis": "priest",
            "praeparatio/confiteor-ministrorum": "server",
            "oblatio/laus-tibi-christe": "server",
            "oblatio/suscipiat-dominus": "server",
            "conclusio/deo-gratias": "server",
        }
        expected = {
            (calendar, key, lang)
            for calendar in ("roman-1962", "roman-pre-1955")
            for key in roman_elements
            for lang in ("en", "la")
        } | {("postconciliar", "praeparatio-donorum/orate-fratres", "la")} | {
            # 2026-10-19 (C3): the Canon's proper forms carry the inline rubric
            # for the joining of the hands as an action turn.
            ("roman-1962", "canon/communicantes-continuatio", "la"),
            ("roman-1962", "canon/hanc-igitur-pascha-pentecoste", "la"),
        } | {
            # 2026-10-19 (C4 step 2): the reviewed child rows of ten printed
            # dialogue blocks, in both 1861-derived frames and both columns,
            # and the postconciliar Latin antecedent Preface dialogue and Pax.
            (calendar, key, lang)
            for calendar in ("roman-1962", "roman-pre-1955")
            for key in (
                "praeparatio/introibo-ad-altare-dei",
                "praeparatio/judica-me-deus",
                "praeparatio/emitte-lucem-tuam",
                "praeparatio/confitebor-tibi-in-cithara",
                "praeparatio/gloria-patri",
                "praeparatio/introibo-ad-altare-dei-repetitio",
                "oblatio/per-omnia-saecula",
                "oblatio/sursum-corda",
                "communio/pax-domini",
                "conclusio/dominus-vobiscum-ite-missa-est",
            )
            for lang in ("en", "la")
        } | {
            ("postconciliar", "prex-eucharistica/praefationis-dialogus", "la"),
            ("postconciliar", "ritus-communionis/pax-domini", "la"),
            ("postconciliar", "prex-eucharistica/doxologia", "la"),
        } | {
            ("postconciliar", key, "en")
            for key in ("praeparatio-donorum/orate-fratres",
                        "prex-eucharistica/praefationis-dialogus",
                        "ritus-communionis/pax-domini", "prex-eucharistica/doxologia")
        } | {
            # The 1962 n. 1016 Adjutorium has its own two source-backed turns;
            # the pre-1955 frame still uses the unchanged block artifact.
            ("roman-1962", key, lang)
            for key in ['praeparatio/adjutorium-nostrum', 'praeparatio/deus-tu-conversus', 'praeparatio/ostende-nobis', 'praeparatio/domine-exaudi', 'praeparatio/dominus-vobiscum', 'praeparatio/misereatur-tui', 'praeparatio/misereatur-vestri', 'praeparatio/indulgentiam', 'praeparatio/kyrie-eleison', 'praeparatio/christe-eleison', 'praeparatio/kyrie-eleison-repetitio', 'praeparatio/dominus-vobiscum-post-gloriam', 'oblatio/dominus-vobiscum-ante-evangelium', 'oblatio/dominus-vobiscum-ante-offertorium', 'conclusio/dominus-vobiscum-ante-postcommunionem', 'canon/per-omnia-saecula', 'communio/pater-noster', 'communio/per-omnia-saecula-post-libera-nos', 'conclusio/requiescant-in-pace', 'conclusio/initium-sancti-evangelii']
            for lang in ("en", "la")
        }
        # Exact accepted source fragments add explicit target actors; source
        # P./R. letters remain markers and do not create functional roles.
        expected |= {
            ("postconciliar", key, lang)
            for key in ("ritus-initiales/signum-crucis",
                        "ritus-initiales/greeting-trinitarian", "ritus-initiales/greeting-grace-peace",
                        "ritus-initiales/greeting-lord", "ritus-initiales/greeting-bishop",
                        "ritus-initiales/greeting-response", "ritus-initiales/kyrie", "ritus-communionis/offerte-vobis-pacem",
                        "ritus-communionis/ecce-agnus", "ritus-communionis/beati-ad-cenam",
                        "ritus-communionis/domine-non-sum-dignus") for lang in ("en", "la")
        } | {("postconciliar", key, "en") for key in
             ("ritus-communionis/agnus-dei",
              "ritus-communionis/domine-iesu-christe-qui-dixisti")} | {
            # 2026-11-14: the paschal dismissal's held Pustet 1862 Latin and
            # 1946 Lasance English each carry the dismissal and its response.
            ("postconciliar", "ritus-conclusionis/" + key, lang)
            for key in ("dimissio", "dimissio-in-pace", "dimissio-appointed") for lang in ("en", "la")
        }
        # C26 joins are independently checked single-actor Latin bodies;
        # Cummiskey's source-owned English has no new turn partition here.
        expected |= {
            ("roman-1962", "oblatio/" + key, "la")
            for key in ("munda-cor-meum", "dominus-sit-in-corde-meo", "per-evangelica-dicta", "accendat-in-nobis")
        }
        # C26 optional source presentation: English has one source-grounded
        # priest-with-assistants turn; the separate Latin remains priest only.
        expected.add(("roman-1962", "oblatio/per-evangelica-dicta", "en"))
        expected.add(("roman-1962", "canon/communicantes-continuatio", "en"))
        # Each checked Lasance replacement has its own exact, language-local
        # source partition, including single-actor prayers.
        inventory = tomllib.loads(ROMAN_1962_INVENTORY.read_text())
        replacements = [
            (section["key"], row)
            for section in inventory["sections"]
            for row in section.get("english_replacements", [])
        ]
        # 2026-11-14: the eleven 1962 Preface headings take a study English of
        # the Missal's own heading and rubric; a head is not spoken and has no
        # turn partition, so it is counted apart from the Lasance prayers.
        headings = [(section, row) for section, row in replacements
                    if section == "praefatio" and row["element"].endswith("-heading")]
        self.assertEqual(len(headings), 11)
        replacements = [one for one in replacements if one not in headings]
        self.assertEqual(len(replacements), 118)
        replacement_keys = {("roman-1962", section + "/" + row["element"], "en")
                            for section, row in replacements}
        expected |= replacement_keys
        # 2026-11-12 ordinary-eight + 2026-11-25 exact-target Latin upgrades:
        # 21 existing 1962 Latin bodies are replaced by Mame 1922 source rows
        # with their own reviewed turns. The original 8 remain bound to the
        # parser review's exact new_source_turns.
        latin_replacements = [
            (section["key"], row)
            for section in inventory["sections"]
            for row in section.get("latin_replacements", [])
        ]
        self.assertEqual(len(latin_replacements), 21)
        latin_replacement_keys = {("roman-1962", section + "/" + row["element"], "la")
                                  for section, row in latin_replacements}
        expected |= latin_replacement_keys
        replacement_keys = replacement_keys | latin_replacement_keys
        review = json.loads((ROOT / (
            "workflows/reviews/missal-reader-resume-2026-11-12/ordinary-eight/"
            "parser-review.json")).read_text(encoding="utf-8"))
        reviewed_turns = {("roman-1962", row["key"], "la"): row["turns"]
                          for row in review["record"]["checks"]["new_source_turns"]}
        self.assertLessEqual(set(reviewed_turns), latin_replacement_keys)
        found_turns = {(calendar, key, lang): turns for calendar, key, lang, turns in found}
        for reach, turns in reviewed_turns.items():
            self.assertEqual(
                [{field: turn.get(field) for field in
                  ("action", "dialogue_role", "key", "printed_marker", "speaker", "text")}
                 for turn in found_turns[reach]],
                turns, reach)
        # 2026-11-12 Roman Ordinary Latin admission: each complete historical
        # Preface and the final blessing carries its own source-row turns
        # (missal-reader-resume-2026-11-12/ordinary-latin/admission.json), and
        # the source-appointed prayer-over-the-people cue element has priest
        # and deacon-or-priest cues in both languages (roman-1962 inventory
        # proper_rites, RGMR 506; Ritus servandus XI.2-3).
        expected |= {
            ("roman-1962", "praefatio/" + key, "la")
            for key in ("praefatio-sacro-corde", "praefatio-christo-rege",
                        "praefatio-sancto-ioseph", "praefatio-defunctis")
        } | {("roman-1962", "conclusio/benedicat-vos-omnipotens-deus", "la")} | {
            ("roman-1962", "conclusio/oratio-super-populum-cues", lang) for lang in ("en", "la")
        }
        # Independently image-reviewed complete historical Prefaces also have
        # their own single source-body turn in the pre-1955 frame.  Bind the
        # accepted source bytes and full prayer bodies, not just the inventory
        # declarations, while retaining every earlier structured-turn control.
        reviewed_prefaces = (
            ("a", "7161b9dba1175c18457a3ec5fb756ce989e024c5f97d1ac824c06636d3cb7b3c",
             ("praefatio-de-ss-trinitate", "praefatio-de-nativitate",
              "praefatio-de-epiphania", "praefatio-de-quadragesima",
              "praefatio-de-sancta-cruce")),
            ("b", "2894c6e547aafe3fd42688ac97173717fdea8b66842a1ac2172b926677beec6c",
             ("praefatio-paschalis", "praefatio-de-ascensione",
              "praefatio-de-beata-maria-virgine", "praefatio-de-apostolis")),
        )
        preface_turns = {(calendar, key, lang): turns
                         for calendar, key, lang, turns in found}
        for group, accepted_sha256, keys in reviewed_prefaces:
            source = ROOT / (
                "src/sources/works/francis-xavier-lasance/the-new-roman-missal/"
                "editions/benziger-revised-1945/artifacts/"
                f"english-completion-20261029-ordinary-prefaces-complete-{group}-en/text.tsv"
            )
            self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(), accepted_sha256)
            with source.open(newline="") as stream:
                source_rows = {row["element_key"]: row["english"]
                               for row in csv.DictReader(stream, delimiter="\t")}
            self.assertEqual(set(source_rows), set(keys))
            for key in keys:
                reach = ("roman-pre-1955", "praefatio/" + key, "en")
                expected.add(reach)
                turns = preface_turns[reach]
                self.assertEqual([turn["key"] for turn in turns], ["source-body"])
                self.assertEqual([turn["text"] for turn in turns], [source_rows[key]])
                self.assertTrue(all(turn["speaker"] is None and
                                    turn["dialogue_role"] is None and
                                    turn["printed_marker"] is None and
                                    turn["action"] is None for turn in turns))
        # The source-specific Agnus Dei of a Requiem has its three petitions
        # and its own ending in both of the admitted language witnesses.
        expected.update(("roman-1962", "communio/agnus-dei-defunctorum", lang) for lang in ("en", "la"))
        # The Spanish study partitions each selected source with turns.
        # Vilariño’s four Prefaces are whole paragraphs from a separate book.
        spanish = {(calendar, key, "es") for calendar, key, lang in expected
                   if lang == "la" and not (calendar == "roman-1962" and key in {
                       "praefatio/praefatio-de-nativitate", "praefatio/praefatio-de-sancta-cruce",
                       "praefatio/praefatio-de-quadragesima", "praefatio/praefatio-defunctis"})}
        self.assertEqual(reached, expected | spanish)
        # Postconciliar: speakers priest/all; roles only where the 2002
        # Praefationes print versicle and response marks, none for the Pax.
        by_reach = {(calendar, key, lang): turns for calendar, key, lang, turns in found}
        self.assertEqual(
            [(turn["speaker"], turn["dialogue_role"], turn["printed_marker"])
             for turn in by_reach[("postconciliar", "prex-eucharistica/praefationis-dialogus", "la")]],
            [("priest", "versicle", "P."), ("all", "response", "R.")] * 3,
        )
        self.assertEqual(
            [(turn["speaker"], turn["dialogue_role"], turn["printed_marker"])
             for turn in by_reach[("postconciliar", "ritus-communionis/pax-domini", "la")]],
            [("priest", None, "P."), ("all", None, "R.")],
        )
        doxology = by_reach[("postconciliar", "prex-eucharistica/doxologia", "la")]
        # Three source fragments retain the two contiguous target speaker spans;
        # they remain one doxology event. The 2002 target has no V./R. marks.
        self.assertEqual(
            [(turn["speaker"], turn["dialogue_role"], turn["printed_marker"])
             for turn in doxology],
            [("priest", None, None), ("priest", None, "P."), ("all", None, "R.")],
        )
        self.assertEqual(
            [turn["key"] for turn in doxology],
            ["priest-doxology", "priest-conclusion", "people-amen"],
        )
        post_turns = next(
            turns for calendar, key, lang, turns in found
            if (calendar, key, lang)
            == ("postconciliar", "praeparatio-donorum/orate-fratres", "la")
        )
        self.assertEqual(
            [(turn["key"], turn["speaker"], turn["dialogue_role"], turn["action"])
             for turn in post_turns],
            # 2026-10-19 (C4): speakers only. The 2002 Ordo n. 29 (artifact
            # p. 310) prints rubrics naming the priest and the people and no
            # versicle or response mark, so the roles once declared here, which
            # had no stated basis, were withdrawn; turns_basis records the page.
            [("priest-summons", "priest", None, None),
             ("people-response", "all", None, None)],
        )
        self.assertTrue(post_turns[1]["text"].startswith("R. Suscipiat"))
        self.assertEqual([turn["printed_marker"] for turn in post_turns], [None, "R."])
        def voices(rows):
            return [(r["key"], r["speaker"], r["dialogue_role"], r["action"], r["printed_marker"])
                    for r in rows]

        for calendar, key, lang, turns in found:
            if lang == "es":
                self.assertEqual(voices(turns), voices(by_reach[calendar, key, "la"]))
                continue
            if key.startswith("canon/") and any(turn["action"] is True for turn in turns):
                self.assertEqual(
                    [(turn["key"], turn["speaker"], turn["action"]) for turn in turns],
                    [("oratio", "priest", None), ("iungit-manus", None, True),
                     ("conclusio", None, None)],
                    (calendar, key, lang),
                )
                continue
            # The divided dialogue blocks are held to their partitions by
            # tests/tools/mass-ordinary.test; these are the single-row turns.
            if (calendar.startswith("roman-") and key in roman_elements
                    and (calendar, key, lang) not in replacement_keys):
                self.assertEqual(len(turns), 1, (calendar, key, lang))
                self.assertEqual(turns[0]["speaker"], roman_elements[key])
                self.assertEqual(
                    turns[0]["dialogue_role"],
                    "response" if (calendar, key)
                    == ("roman-1962", "conclusio/deo-gratias") else None,
                )
                # The book's P. marks the priest's row and R. the server's;
                # declaring either never supplies a dialogue role.
                self.assertEqual(
                    turns[0]["printed_marker"],
                    "P." if roman_elements[key] == "priest" else "R.",
                    (calendar, key, lang),
                )

        # Unjoined approved English has neither text nor turns. The historical
        # English joins above have independent source-row partitions.
        post = self.files["postconciliar"]
        post_by_key = {element["key"]: element for element in elements(post)}
        key = "symbolum/symbolum-apostolicum"
        apostles = next(row for row in post_by_key[key]["translations"] if row["lang"] == "en")
        self.assertEqual(apostles["source_id"],
                         "edition.catholic-church.breviarium-romanum.blackwood-bute-winter-1908")
        self.assertEqual((apostles["relation"], apostles["collation"]),
                         ("antecedent", "uncollated"))
        self.assertNotIn("turns", apostles)
        self.assertIn("not approved", apostles["reading_note"])
        for calendar in ("roman-pre-1955",):
            opaque = next(
                element for element in elements(self.files[calendar])
                # The 1962 frame now has reviewed Adjutorium child rows; the
                # pre-1955 witness still holds this as one opaque block.
                if element["key"] == "praeparatio/adjutorium-nostrum"
            )
            for translation in opaque["translations"] or []:
                self.assertNotIn("turns", translation, f"{calendar}: opaque {translation['lang']}")

    def test_postconciliar_n_130_is_the_single_received_agnus_dei(self) -> None:
        """One received text at n. 130 must not acquire an invented alternative."""
        post = list(elements(self.files["postconciliar"]))
        self.assertEqual(
            [one["key"] for one in post if one["locus"] == "n. 130"],
            ["ritus-communionis/agnus-dei"],
        )
        self.assertNotIn(
            "ritus-communionis/agnus-dei-forma-altera",
            {one["key"] for one in post},
        )

    def test_element_keys_are_unique_across_sections(self) -> None:
        """The 1861 book says `Gloria Patri` twice; the keys must still differ."""
        for name, file in self.files.items():
            keys = [element["key"] for element in elements(file)]
            self.assertEqual(len(keys), len(set(keys)), name)

    def test_roman_1962_absence_split_is_target_local_and_exhaustive(self) -> None:
        """One witness's 1962 classifications do not rewrite its older frame."""
        roman = self.files["roman-1962"]
        self.assertEqual(
            {row["key"]: row["count"] for row in roman["absences"]},
            {
                "appointment-not-established": 9,
                # The Joseph continuation now has a separately identified
                # project study rendering, with its action kept nonspoken.
                "communicantes-continuation-english-lacks-1962-clause": 0,
                # 2026-11-12 Roman Ordinary Latin admission (missal-reader-
                # resume-2026-11-12/ordinary-latin/admission.json): Mame 1922
                # supplies the final blessing's Latin and Herder 1929 or Mame
                # 1922 the four complete Prefaces, so both 1962 gaps close.
                # 2026-11-14 (public-domain witness campaign, Ordinary lane):
                # the 1962 Missal's own rubrics and Preface headings, on the
                # qualified basis, give Latin to the 1861 rubric rows and the
                # three remaining no-facing-Latin rows; the lay missal's own
                # apparatus has no Missal counterpart and is classified so.
                "lay-apparatus-no-missal-counterpart": 13,
                "spanish-study-unavailable": 29,
                "no-facing-latin": 0,
                "not-in-the-1962-ordo": 0,
                "preface-not-in-witness": 0,
                "proper-canon-form-not-held": 0,
                "proper-communicantes-english-variant": 0,
                "witness-own-english": 0,
            },
        )
        self.assertEqual(sum(row["count"] for row in roman["absences"]), 51)
        by_key = {element["key"]: element for element in elements(roman)}
        self.assertEqual(
            by_key["oblatio/accendat-in-nobis"]["absent"]["latin"],
            None,
        )
        # 2026-10-19 (C2 G6): both not-in-the-1962-ordo orations are excluded,
        # so the class now accounts only for source rows, not emitted elements.
        self.assertNotIn("conclusio/postcommunio-mundet", by_key)
        self.assertNotIn("conclusio/et-famulos", by_key)
        self.assertEqual(
            by_key["praefatio/rubrica-nota-asterisci"]["absent"]["latin"],
            "lay-apparatus-no-missal-counterpart",
        )

        pre = self.files["roman-pre-1955"]
        self.assertEqual(
            {row["key"]: row["count"] for row in pre["absences"]},
            # 2026-10-19 (C2 G5): the recension's own appointment stand-ins.
            {
                "appointment-not-established": 9,
                "no-facing-latin": 83,
                "spanish-study-unavailable": 93,
                "preface-not-in-witness": 4,
                "proper-canon-form-not-held": 6,
            },
        )

    def test_pre1955_proper_canon_english_keeps_one_historical_witness(self) -> None:
        pre = {row["key"]: row for row in elements(self.files["roman-pre-1955"])}
        artifact = ROOT / (
            "src/sources/works/gaspar-lefebvre/daily-missal-with-vespers/"
            "editions/saint-andre-lohmann-1925/artifacts/"
            "english-completion-20261029-ordinary-proper-canon/text.tsv")
        with artifact.open(newline="") as stream:
            expected = {row["element_key"]: row for row in csv.DictReader(stream, delimiter="\t")}
        for key, source in expected.items():
            row = next(one for one in pre["canon/" + key]["translations"] if one["lang"] == "en")
            self.assertEqual(row["text"], source["english"])
            self.assertEqual((row["rights"], row["relation"], row["collation"]),
                             ("public-domain", "antecedent", "uncollated"))
            self.assertNotIn("target_wording", row)
            self.assertNotIn("Joseph", row["text"])
            self.assertTrue(row["text"].endswith("Through the same Christ our Lord. Amen."))
            self.assertEqual(pre["canon/" + key]["absent"]["latin"], "proper-canon-form-not-held")
        easter = next(one for one in pre["canon/communicantes-pascha"]["translations"] if one["lang"] == "en")
        self.assertEqual(easter["applicability"]["calendar"], "roman-pre-1955")
        self.assertNotIn("holy-saturday", easter["applicability"]["formularies"])
        self.assertNotIn("night", easter["text"])

    def test_1962_continuation_is_study_english_with_nonspoken_action(self) -> None:
        file = self.files["roman-1962"]
        roman = {row["key"]: row for row in elements(file)}
        row = next(one for one in roman["canon/communicantes-continuatio"]["translations"] if one["lang"] == "en")
        self.assertEqual((row["rights"], row["relation"]), ("project-created", "own"))
        witness = next(one for one in file["translations"]
                       if one["source_id"] == row["source_id"] and one["lang"] == "en")
        self.assertIn("study English", witness["label"])
        self.assertIn("not for recitation", witness["caution"])
        self.assertEqual(row["reading_note"], "Triptych study translation. This English is not approved for liturgical use or recitation.")
        self.assertNotIn("target_wording", row)
        self.assertEqual([(one["key"], one["action"]) for one in row["turns"]],
                         [("oratio", None), ("iungit-manus", True), ("conclusio", None)])
        self.assertTrue(row["turns"][0]["text"].startswith("and also of blessed Joseph,"))
        self.assertEqual(row["turns"][1]["text"], "He joins his hands.")
        self.assertEqual(row["turns"][2]["text"], "Through the same Christ our Lord. Amen.")
        self.assertTrue(all(one["dialogue_role"] is None for one in row["turns"]))

    def test_new_historical_prefaces_keep_complete_source_bodies(self) -> None:
        artifact = ROOT / (
            "src/sources/works/francis-xavier-lasance/the-new-roman-missal/"
            "editions/benziger-revised-1945/artifacts/"
            "english-completion-20261029-ordinary-prefaces-en/text.tsv")
        with artifact.open(newline="") as stream:
            expected = {row["element_key"]: row["english"] for row in csv.DictReader(stream, delimiter="\t")}
        # 2026-11-12 Roman Ordinary Latin admission (workflows/reviews/
        # missal-reader-resume-2026-11-12/ordinary-latin/admission.json):
        # the 1962 frame alone joins each complete historical Latin body; the
        # pre-1955 frame keeps its typed Latin gap.
        mame = "edition.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam"
        herder = "edition.anselm-schott.das-vollstandige-romische-messbuch.herder-second-revised-1929"
        latin_1962 = {"praefatio-sacro-corde": herder, "praefatio-christo-rege": herder,
                      "praefatio-sancto-ioseph": mame, "praefatio-defunctis": mame}
        self.assertEqual(set(expected), set(latin_1962))
        for calendar in ("roman-1962", "roman-pre-1955"):
            by_key = {row["key"]: row for row in elements(self.files[calendar])}
            for key, text in expected.items():
                row = next(one for one in by_key["praefatio/" + key]["translations"] if one["lang"] == "en")
                self.assertEqual(row["text"], text)
                self.assertEqual((row["rights"], row["relation"], row["collation"]),
                                 ("public-domain", "antecedent", "uncollated"))
                self.assertNotIn("target_wording", row)
                latin = [one for one in by_key["praefatio/" + key]["translations"] if one["lang"] == "la"]
                if calendar == "roman-1962":
                    self.assertIsNone(by_key["praefatio/" + key]["absent"]["latin"], key)
                    self.assertEqual([one["source_id"] for one in latin], [latin_1962[key]], key)
                    self.assertEqual((latin[0]["rights"], latin[0]["relation"]),
                                     ("public-domain", "antecedent"), key)
                else:
                    self.assertEqual(latin, [], key)
                    self.assertEqual(by_key["praefatio/" + key]["absent"]["latin"], "preface-not-in-witness")
            joseph = next(one for one in by_key["praefatio/praefatio-sancto-ioseph"]["translations"] if one["lang"] == "en")
            self.assertEqual(joseph["applicability"]["calendar"], calendar)
            self.assertEqual(joseph["applicability"]["formularies"], ["s-ioseph-sponsi-beatae-mariae-virginis"])
            self.assertIn("festivity (veneration)", joseph["text"])
            self.assertNotIn("solemnity", joseph["text"])

    def test_only_the_postconciliar_missal_offers_bounded_choices(self) -> None:
        """The 1962 Missal has one Canon, so it must offer nothing to choose."""
        self.assertEqual(self.files["roman-1962"]["variants"], [])
        groups = self.files["postconciliar"]["variants"]
        # 2026-11-12 private-preparation admission: n. 131 prints two quiet
        # prayers separated by Vel, an explicit alternative whose first form
        # is only the display default (2026-11-12-ordinary-preparation-
        # admission.json under missal-english-completion-2026-10-29).
        self.assertEqual(
            [one["group"] for one in groups],
            ["penitential-act", "creed", "eucharistic-prayer", "salutatio-form",
             "private-preparation", "dismissal-form"],
        )
        self.assertTrue(all(one["mode"] == "one-of" for one in groups))
        defaults = {
            one["group"]: [option["id"] for option in one["options"] if option["default"]]
            for one in groups
        }
        self.assertEqual(
            defaults,
            {
                "penitential-act": ["pa-i"],
                "creed": ["creed-nicene"],
                "eucharistic-prayer": ["ep-i"],
                "salutatio-form": ["greeting-trinitarian"],
                "private-preparation": ["preparation-domine"],
                "dismissal-form": ["dismissal-mass-ended"],
            },
        )
        preparation = next(row for row in groups if row["group"] == "private-preparation")
        self.assertEqual([option["id"] for option in preparation["options"]],
                         ["preparation-domine", "preparation-perceptio"])

        greetings = next(row for row in groups if row["group"] == "salutatio-form")
        bishop = next(row for row in greetings["options"] if row["id"] == "greeting-bishop")
        self.assertFalse(bishop["default"])
        self.assertIn("Bishop only", bishop["name"])

    def test_choice_memberships_and_conditions_are_structural(self) -> None:
        post = {one["key"]: one for one in elements(self.files["postconciliar"])}
        expected = {
            "ritus-initiales/actus-paenitentialis-i":
                [{"group": "penitential-act", "option": "pa-i"}],
            "ritus-initiales/actus-paenitentialis-ii":
                [{"group": "penitential-act", "option": "pa-ii"}],
            "ritus-initiales/actus-paenitentialis-iii":
                [{"group": "penitential-act", "option": "pa-iii"}],
            "symbolum/symbolum-nicaenum":
                [{"group": "creed", "option": "creed-nicene"}],
            "symbolum/symbolum-apostolicum":
                [{"group": "creed", "option": "creed-apostles"}],
        }
        for key, alternatives in expected.items():
            self.assertEqual(post[key]["alternatives"], alternatives, key)
        conditioned = {
            key: condition
            for key, element in post.items()
            for condition in element["conditions"]
        }
        self.assertEqual(
            conditioned["ritus-initiales/kyrie"]["kind"], "omit-when-option"
        )
        self.assertEqual(
            conditioned["liturgia-verbi/lectio-secunda"]["predicates"],
            ["second-reading-appointed"],
        )
        self.assertEqual(
            conditioned["prex-eucharistica/prex-eucharistica-iv"]["predicates"],
            ["mass-has-no-proper-preface", "principal-sunday-in-ordinary-time"],
        )
        self.assertTrue(
            all(condition["unknown"] == "unresolved" for condition in conditioned.values())
        )

    def test_prayer_one_is_not_the_1861_canon(self) -> None:
        """The divergence that makes this the worst possible substitution.

        Twelve received children remain. Nine literal1861 joins stay qualified;
        Supplices has a separately verified1922 witness, and Common has a
        bounded fresh English study only. Qui-pridie is still unfilled in this
        checkpoint. Nothing promotes these sources to approved target English.
        """
        found = [
            one for one in elements(self.files["postconciliar"])
            if {"group": "eucharistic-prayer", "option": "ep-i"}
            in one["alternatives"]
        ]
        self.assertEqual(len(found), 12)
        for prayer in found:
            english = next((row for row in prayer["translations"] or []
                            if row["lang"] == "en"), None)
            if prayer["key"].rsplit("/", 1)[-1] == "qui-pridie":
                self.assertIsNone(english, prayer["key"])
                self.assertEqual(prayer["absent"]["english"], "official-exemplar-not-carried")
            elif prayer["key"].rsplit("/", 1)[-1] in {"communicantes", "supplices"}:
                self.assertEqual(english["relation"], "own")
                self.assertEqual(english["rights"], "project-created")
                self.assertIn("Not approved", english["reading_note"])
                self.assertIsNone(prayer["absent"]["english"])
                self.assertNotIn("target_wording", english)
                if prayer["key"].endswith("communicantes"):
                    self.assertIn("common form only", english["reading_note"])
                    self.assertIn("Seasonal proper forms remain unfilled", english["reading_note"])
            else:
                self.assertEqual((english["relation"], english["collation"]),
                                 ("antecedent", "uncollated"))
                self.assertIn("NOT THE APPROVED ENGLISH", english["note"])
                self.assertIsNone(prayer["absent"]["english"])
        latin = {
            prayer["key"]: next(
                (row for row in (prayer["translations"] or []) if row["lang"] == "la"),
                None,
            )
            for prayer in found
        }
        self.assertEqual(sum(row is not None for row in latin.values()), 11)
        self.assertEqual(
            [key for key, row in latin.items()
             if row is not None and row["collation"] == "collated"],
            [key for key, row in latin.items() if row is not None],
        )
        self.assertEqual(
            {
                prayer["key"]: prayer["absent"]["latin"]
                for prayer in found if latin[prayer["key"]] is None
            },
            {
                "prex-eucharistica/qui-pridie": "editio-typica-new-matter",
            },
        )

        supplices = latin["prex-eucharistica/supplices"]
        self.assertEqual(supplices["source_id"],
                         "edition.catholic-church.missale-romanum.1922-tours-mame-editio-quarta-iuxta-typicam")
        self.assertEqual(supplices["collation"], "collated")
        self.assertIn("perferri", supplices["text"])
        self.assertNotIn("praeferri", supplices["text"])
        self.assertNotIn("Per eumdem", supplices["text"])
        self.assertIn("conclusion is omitted", supplices["reading_note"])

    def test_every_language_names_the_side_that_records_its_absence(self) -> None:
        """A language on offer must be able to say why it is empty.

        The page offers the reader every language declared here, including ones
        no word of which is held, because choosing an empty language is how the
        reason for the emptiness becomes visible. That only works if the join
        holds: each language names one side of `absent`, every element carries
        exactly those sides, and a language holding nothing carries a reason on
        every element rather than on most of them.
        """
        for name, file in self.files.items():
            langs = [one["lang"] for one in file["languages"]]
            self.assertEqual(len(langs), len(set(langs)), name)
            sides = {one["absent"] for one in file["languages"]}
            self.assertEqual(len(sides), len(langs), f"{name}: two languages share a side")
            for element in elements(file):
                self.assertEqual(set(element["absent"]), sides, f"{name}: {element['key']}")
            for one in file["languages"]:
                held = sum(any(translation["lang"] == one["lang"]
                               for translation in element["translations"] or [])
                           for element in elements(file))
                self.assertEqual(one["held"], held, f"{name}: {one['lang']} miscounted")
                for element in elements(file):
                    if any(row["lang"] == one["lang"]
                           for row in (element["translations"] or [])):
                        continue
                    self.assertTrue(
                        element["absent"][one["absent"]],
                        f"{name}: {element['key']} is silent in {one['lang']} "
                        "and names no reason",
                    )

    def test_spanish_studies_preserve_source_scope_without_claiming_target_authority(self):
        prefaces = ROOT / ("src/sources/works/remigio-vilarino/devocionario-completo/editions/"
                           "1923-bilbao-quinta/artifacts/four-prefaces-es/text.tsv")
        with prefaces.open(encoding="utf-8") as handle:
            historical = {row["text"] for row in csv.DictReader(handle, delimiter="\t")}
        self.assertEqual(len(historical), 4)
        for name, file in self.files.items():
            quoted = set()
            for element in elements(file):
                rows = {row["lang"]: row for row in element["translations"] or []}
                if "es" not in rows:
                    continue
                latin, study = rows["la"], rows["es"]
                self.assertIn(latin["rights"], ("public-domain", "project-created"))
                self.assertIsNone(element["absent"]["spanish"])
                self.assertNotIn("target_wording", study)
                self.assertEqual(study["collation"], "uncollated")
                self.assertEqual(study.get("applicability"), latin.get("applicability"))
                self.assertEqual([span["said"] for span in study.get("conditional_spans", [])],
                                 [span["said"] for span in latin.get("conditional_spans", [])])
                self.assertEqual("through" in study, "through" in latin)
                offer = next(row for row in element["coverage"]["languages"] if row["lang"] == "es")
                self.assertEqual(offer["availability"], "available")
                if study["rights"] == "project-created":
                    self.assertEqual(offer["relationship"], "study-translation")
                    self.assertIn("Sin aprobación litúrgica", study["reading_note"])
                else:
                    self.assertEqual(offer["relationship"], "historical-antecedent")
                    self.assertIn("remigio-vilarino.", study["source_id"])
                    quoted.add(study["text"])
            self.assertEqual(quoted, set() if name == "roman-pre-1955" else historical)

    def test_the_index_names_every_calendar(self) -> None:
        listed = {row["calendar"] for row in load("index")["calendars"]}
        self.assertEqual(listed, set(self.files))


class OrdinarySlots(unittest.TestCase):
    """Where a proper of the day sits in the frame.

    These hold the declaration, not the page. A seat that resolves to nothing,
    a proper claimed by two seats, or seats that run backwards would each put a
    prayer somewhere plausible and wrong without anything failing.
    """

    def setUp(self) -> None:
        if not DATA.is_dir():
            self.skipTest("no ordinary layer written; run `tools/tpt mass-ordinary structure`")
        calendars = [row["calendar"] for row in load("index")["calendars"]]
        self.files = {calendar: load(calendar) for calendar in calendars}

    def test_every_seat_names_an_element_the_frame_shows(self) -> None:
        for name, file in self.files.items():
            keys = {element["key"]: element for element in elements(file)}
            for slot in file["slots"]:
                self.assertIn(slot["anchor"], keys, f"{name}: seat {slot['key']}")
                self.assertFalse(
                    keys[slot["anchor"]]["alternatives"],
                    f"{name}: seat {slot['key']} would vanish with a choice of prayer",
                )
                self.assertIn(slot["where"], ("before", "after"), f"{name}: {slot['key']}")

    def test_a_proper_has_one_seat(self) -> None:
        for name, file in self.files.items():
            claimed = [proper for slot in file["slots"] for proper in slot["propers"]]
            self.assertEqual(len(claimed), len(set(claimed)), name)

    def test_the_seats_run_forward_through_the_frame(self) -> None:
        """The file's order is the order of the rite, and is checked to be."""
        for name, file in self.files.items():
            order = {element["key"]: index for index, element in enumerate(elements(file))}
            reached = -1
            for slot in file["slots"]:
                at = order[slot["anchor"]] + (1 if slot["where"] == "after" else 0)
                self.assertGreaterEqual(at, reached, f"{name}: seat {slot['key']} runs backwards")
                reached = at

    def test_a_seat_says_which_rubric_puts_it_there(self) -> None:
        for name, file in self.files.items():
            if not file["slots"]:
                continue
            self.assertTrue(file["slots_derived_from"],
                            f"{name}: seats are declared and no book is named for them")
            for slot in file["slots"]:
                self.assertTrue(slot["locus"], f"{name}: seat {slot['key']} cites nothing")

    def test_the_seats_name_propers_the_corpus_actually_carries(self) -> None:
        """A seat for a proper name no mass uses is a seat that never fills.

        This checks the slot vocabulary. A partial recension is checked
        against the canonical corpus-wide vocabulary because an unrepresented
        formulary cannot supply names of its own. A complete recension must
        supply every slot name from its own corpus.
        """
        corpus_names = set()
        for path in (*PROPERS.glob("*.json"), *PROPERS.glob("*.json.gz")):
            if path.name == "index.json":
                continue
            corpus = _gzip_packs.read_json_or_gz(path)
            corpus_names.update(
                proper.get("name")
                for mass in corpus.get("masses", [])
                for proper in mass.get("propers", [])
            )
        for name, file in self.files.items():
            path = PROPERS / (name + ".json")
            if not path.is_file():
                path = PROPERS / (name + ".json.gz")
            if not path.is_file():
                self.skipTest("no propers layer written")
            corpus = _gzip_packs.read_json_or_gz(path)
            used = {proper.get("name")
                    for mass in corpus.get("masses", [])
                    for proper in mass.get("propers", [])}
            proper_coverage = (
                (corpus.get("recension_coverage") or {})
                .get("domains", {})
                .get("propers", {})
                .get("state")
            )
            if proper_coverage in {"none", "partial", "structural-only", "inherited-uncollated"}:
                used = corpus_names
            for slot in file["slots"]:
                for proper in slot["propers"]:
                    self.assertIn(proper, used, f"{name}: seat {slot['key']} awaits {proper!r}")


class OrdinaryTool(unittest.TestCase):
    """The generator refuses what it must refuse."""

    @classmethod
    def setUpClass(cls) -> None:
        loader = importlib.machinery.SourceFileLoader("mass_ordinary_test", str(TOOL))
        spec = importlib.util.spec_from_loader(loader.name, loader)
        cls.tool_module = importlib.util.module_from_spec(spec)
        loader.exec_module(cls.tool_module)

    def test_spanish_study_rejects_changed_sources_and_unexplained_gaps(self):
        tool = self.tool_module
        key = "praeparatio/in-nomine-patris"
        source = {"calendar": "roman-1962"}
        element = next(e for e in elements(load(source["calendar"])) if e["key"] == key)
        latin, spanish = (next(r for r in element["translations"] if r["lang"] == lang)
                          for lang in ("la", "es"))
        inventory = tomllib.loads(ROMAN_1962_INVENTORY.read_text())
        witness = next(w for w in inventory["witnesses"] if w["id"] == spanish["source_id"])
        match = witness["study_rows"][key]
        sources = ROOT / "src/sources"
        manifest = sources / ("works/triptych/ordinary-study-spanish/editions/2026-12-16/"
                              "artifacts/ordinary-study-es/artifact.toml")
        record = tomllib.loads(manifest.read_text()) | {"_source_root": sources}
        library = {record["id"]: record}

        def assemble(base=latin, selection=match):
            frame = element | {"translations": [base], "absent": {}}
            witnesses = {} if selection is None else {
                (witness["id"], "es"): witness | {"study_rows": {key: selection}}}
            tool.attach_spanish_study(source, [{"elements": [frame]}], witnesses,
                                      {}, {}, library, "test")
            return frame["translations"][-1]

        self.assertEqual(assemble(), spanish)
        with self.assertRaisesRegex(tool.SourceError, "source or selection changed"):
            assemble(latin | {"text": latin["text"] + "!"})
        with self.assertRaisesRegex(tool.SourceError, "source or selection changed"):
            assemble(selection=match | {"element": "praeparatio-psalmus-xlii-heading"})
        with self.assertRaisesRegex(tool.SourceError, "unavailable Spanish Ordinary basis"):
            assemble(latin | {"rights": "qualified-public-domain"})
        with self.assertRaisesRegex(tool.SourceError, "no Spanish text or absence"):
            assemble(selection=None)

    def test_special_mass_chants_and_optional_prayers_use_their_appointed_seats(self):
        ordinary = json.loads((DATA / "postconciliar.json").read_text())
        for key in ("presentation-lord", "ash-wednesday", "lent-1-saturday"):
            with self.subTest(mass=key):
                propers = read_proper_mass("postconciliar", key)["propers"]
                self.tool_module.check_form_seating(
                    ordinary, propers, key, mass=key, full=True,
                )

    def test_nativity_vigil_ordinary_requires_native_office_and_known_prefaces(self):
        tool = self.tool_module
        path = ROOT / "src/sources/inventories/roman-pre-1955-ordo-missae-v1.toml"
        source = tomllib.loads(path.read_text())
        appointments = tool.appointment_table(source, path.name)
        rule = tool.nativity_vigil_ordinary(source, appointments, path.name)["nativity_vigil_ordinary"]
        self.assertEqual(rule["sunday-nativity-vigil"], {"creed": True, "preface": "trinitate"})
        self.assertEqual(rule["weekday-nativity-vigil"], {"creed": False, "preface": "communis"})
        for override in ({"calendar": "roman-1962"}, {"nativity_vigil_ordinary": rule | {"form_id": "other"}},
                         {"nativity_vigil_ordinary": rule | {"weekday-nativity-vigil": {"creed": False, "preface": "unknown"}}}):
            with self.subTest(override=override), self.assertRaises(tool.SourceError):
                tool.nativity_vigil_ordinary(source | override, appointments, path.name)

    def test_hymns_depend_on_the_principal_1962_office_or_special_rite(self):
        tool = self.tool_module
        sources = ROOT / "src/sources"
        path = sources / "inventories/roman-1962-ordo-missae-v1.toml"
        source = tomllib.loads(path.read_text())
        rules = tool.hymn_rule_table(source, sources, path.name)["hymn_rules"]
        rows = rules["primary"]
        for key, expected in {
            "advent-1": ("office", False, True),
            "lent-4-wednesday": ("office", False, False),
            "pentecost-ember-wednesday": ("office", True, True),
            "s-barnabae-apostoli": ("office", True, True),
            "conversione-s-pauli-apostoli": ("office", True, False),
            "s-annae-matris-beatae-mariae-virginis": ("office", True, False),
            "vigil-of-pentecost": ("ritual", True, False),
            "rogation-mass": ("votive", False, False),
            "commemoratione-omnium-fidelium-defunctorum": ("requiem", False, False),
            "missa-de-s-maria-in-sabbato-3": ("office", True, False),
            "mass-of-the-first-sunday-after-epiphany": ("feria", None, None),
            "comm-s-donati-episcopi-martyris": ("undetermined", None, None),
        }.items():
            with self.subTest(key=key):
                self.assertEqual(tuple(rows[key][field] for field in ("use", "gloria", "creed")), expected)
        self.assertIn({"from": "12-25", "to": "01-13"}, rules["ferial_gloria_spans"])
        self.assertIn({"anchor": "pentecost", "from": 0, "to": 6}, rules["creed_octave_spans"])
        self.assertEqual(tool.hymn_rule_table({"calendar": "roman-pre-1955"}, sources, "fixture"), {})

    def test_preliminary_lessons_bind_the_entire_form_in_order(self):
        tool = self.tool_module
        sources = ROOT / "src/sources"
        path = sources / "inventories/roman-1962-ordo-missae-v1.toml"
        inventory = tomllib.loads(path.read_text())
        frames = tool.lesson_frame_table(inventory, sources, path.name)
        artifact = next(sources.glob("works/*/*/editions/*/artifacts/ember-preliminary-lesson-cues-*/artifact.toml"))
        witness = {**tomllib.loads(artifact.read_text()), "_source_root": sources}
        cues = tool.lesson_cues(inventory, {witness["id"]: witness}, path.name)
        self.assertEqual(cues["lesson_frame_cues"], {
            "oremus": {"la": "Oremus.", "en": "Let us pray."},
            "kneel": {"la": "Flectamus genua.", "en": "Let us kneel."},
            "rise": {"la": "Levate.", "en": "Arise."},
        })
        self.assertIn("in silence", cues["lesson_frame_note"]["en"])
        self.assertEqual(len(frames), 14)
        self.assertEqual(len({row["mass"] for row in frames}), 10)
        inherited = tool._calendars.mass_index(
            tool._calendars.load_document(sources / "calendars", "roman-pre-1955"))
        for row in frames:
            with self.subTest(mass=row["mass"], form=row["form_id"]):
                count = 5 if row["form_id"] == "longer" else 1
                self.assertEqual(row["preliminary"].count("Oratio"), count - 1)
                self.assertEqual(len(row["preliminary"]), 3 * count)
                self.assertEqual(row["gloria"], row["mass"].startswith("pentecost-"))
                self.assertEqual(row["preparation"], "oremus" if row["gloria"] else "kneel-rise")
                mass = inherited[row["mass"]]
                form = next((f for f in mass.get("forms", []) if f["id"] == row["form_id"]), None)
                self.assertEqual(tool.effective_ordinary_frame(mass, form, row["mass"])["applicability"],
                                 "unavailable")
        first = frames[0]
        with self.assertRaisesRegex(tool.SourceError, "complete Proper order"):
            tool.lesson_frame_table({**inventory, "lesson_frames": [
                {**first, "preliminary": first["preliminary"][:-1]}]}, sources, path.name)

    def test_holy_wednesday_seats_the_lessons_passion_and_final_prayer(self):
        script = r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const P = require('./src/web/browser/liturgy/reader-proper-payload.js');
const S = require('./src/web/browser/liturgy/ordinary-seating.js');
const [ordinaryPath, propersDir, calendar, key] = process.argv.slice(1);
const ordinary = JSON.parse(fs.readFileSync(ordinaryPath));
const packed = path.join(propersDir, 'mass-packs', calendar, P.bucketName(key, P.DEFAULT_PACK_BUCKETS) + '.json.gz');
const mass = fs.existsSync(packed)
  ? JSON.parse(zlib.gunzipSync(fs.readFileSync(packed)).toString('utf8'))[key].mass
  : JSON.parse(fs.readFileSync(path.join(propersDir, 'mass', calendar, key + '.json'))).mass;
const context = {calendar: ordinary.calendar, mass: mass.key, formId: 'main', properRows: mass.propers};
const facts = S.predicateFacts({date: '2027-03-24', appointments: mass.ordinary_appointments});
facts['proper-rite-context'] = context;
const shown = S.shownElements(ordinary, null, facts);
const placed = S.seatPropers(mass.propers, S.seats(ordinary, shown, context));
const events = S.massEvents(shown, placed);
const propers = events.filter(event => event.kind === 'proper');
assert(!mass.ordinary_frame || mass.ordinary_frame.applicability === 'full');
assert.deepEqual(propers.map(event => event.proper.name), [
  'Introit', 'Collect', 'First Lesson', 'Gradual', 'Oratio', 'Second Lesson', 'Tract',
  'Passion according to Luke', 'Offertory', 'Secret', 'Communion', 'Postcommunion', 'Oratio super populum'
]);
assert(propers.every(event => event.placement === 'seated'));
assert.deepEqual(propers.slice(1, 8).map(event => event.seat.key), [
  'preliminary-lessons', 'preliminary-lessons', 'preliminary-lessons',
  'collecta', 'epistola', 'graduale', 'evangelium'
]);
assert.equal(propers[1].seat.lessonPreparation.kneel.la, 'Flectamus genua.');
assert.equal(propers[4].seat.lessonPreparation.kneel, null);
assert.equal(propers[12].seat.key, 'oratio-super-populum');
const order = events.map(event => event.element?.key || event.proper?.name).filter(Boolean);
const sequence = [
  'praeparatio/kyrie-eleison-repetitio', 'Collect', 'First Lesson', 'Gradual',
  'praeparatio/dominus-vobiscum-post-gloriam', 'Oratio', 'Second Lesson', 'Tract',
  'oblatio/munda-cor-meum', 'oblatio/iube-domine-benedicere', 'oblatio/dominus-sit-in-corde-meo',
  'Passion according to Luke', 'oblatio/dominus-vobiscum-ante-offertorium',
  'Postcommunion', 'conclusio/oratio-super-populum-cues', 'Oratio super populum'
];
assert.deepEqual(order.filter(label => sequence.includes(label)), sequence);
const ordinaryKeys = shown.map(row => row.element.key);
for (const key of ['rubrica-munda-cor-meum', 'dominus-vobiscum-ante-evangelium',
                   'rubrica-evangelium-proprium', 'rubrica-post-evangelium', 'laus-tibi-christe',
                   'rubrica-cum-sacerdote', 'per-evangelica-dicta']) {
  assert(!ordinaryKeys.includes('oblatio/' + key), key);
}
const request = shown.find(row => row.element.key === 'oblatio/iube-domine-benedicere').element;
assert.equal(request.speaker, 'priest');
assert.deepEqual(Object.fromEntries(request.translations.map(row => [row.lang, row.text])),
  {la: 'Jube Dómine benedícere.', en: 'Vouchsafe, O Lord, to bless me.'});
assert(!S.shownElements(ordinary).some(row => row.element.key === request.key));
"""
        completed = subprocess.run(
            ["node", "-e", script, str(DATA / "roman-1962.json"),
             str(PROPERS), "roman-1962", "holy-wednesday"],
            cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)

    def test_ash_wednesday_and_presentation_chants_take_their_own_ritual_seats(self):
        script = r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const P = require('./src/web/browser/liturgy/reader-proper-payload.js');
const S = require('./src/web/browser/liturgy/ordinary-seating.js');
const [ordinaryPath, propersDir] = process.argv.slice(1);
const ordinary = JSON.parse(fs.readFileSync(ordinaryPath));
function assemble(key, choices) {
  const packed = path.join(propersDir, 'mass-packs', 'postconciliar', P.bucketName(key, P.DEFAULT_PACK_BUCKETS) + '.json.gz');
  const mass = fs.existsSync(packed)
    ? JSON.parse(zlib.gunzipSync(fs.readFileSync(packed)).toString('utf8'))[key].mass
    : JSON.parse(fs.readFileSync(path.join(propersDir, 'mass', 'postconciliar', key + '.json'))).mass;
  const context = {calendar: ordinary.calendar, mass: key, formId: 'main', choices};
  const prepared = S.prepareProperAppointments(mass.propers, context);
  const rite = {...context, properRows: prepared.rows, properSelections: prepared.selections};
  const shown = S.shownElements(ordinary, null, {'proper-rite-context': rite,
    'second-reading-appointed': prepared.rows.some(row => row.proper.name === 'Second Reading')});
  const seated = S.seatPropers(prepared.rows, S.seats(ordinary, shown, rite), null, prepared.selections);
  S.assertCompleteSeating(seated);
  return S.massEvents(shown, seated);
}
const ashes = assemble('ash-wednesday', {});
const distributions = ashes.filter(x => x.group?.startsWith('distribution-'));
assert.equal(distributions.length, 4);
assert.deepEqual(distributions.map(x => x.selection.state), Array(4).fill('required'));
assert(distributions.every(x => x.seat.key === 'chants-at-imposition'));
assert.match(distributions[0].seat.frameNote.text, /after the homily/i);
const labels = ashes.map(x => x.element?.key || x.group);
assert(labels.indexOf('liturgia-verbi/homilia') < labels.indexOf(distributions[0].group));
assert(labels.indexOf(distributions[3].group) < labels.indexOf('symbolum/oratio-universalis'));
assert(!labels.includes('symbolum/symbolum-nicaenum'));
assert(!labels.includes('ritus-initiales/kyrie'));
for (const lighting of ['printed-antiphon', 'other-suitable-chant']) {
  for (const procession of ['lumen-with-canticle','adorna','other-suitable-chant']) {
    const events = assemble('presentation-lord', {
      'main/presentation-candle-lighting': lighting, 'main/presentation-procession-chant': procession
    });
    const order = events.map(x => x.group || x.proper?.name || x.element?.key);
    const expected = ['presentation-candle-lighting','ritus-initiales/signum-crucis',
      'presentation-procession-chant','Entrance Antiphon','ritus-initiales/gloria-in-excelsis','Collect'];
    assert.deepEqual(order.filter(name => expected.includes(name)),expected);
    assert(!order.includes('ritus-initiales/kyrie'));
    for (const [group, selected] of [[expected[0], lighting], [expected[2], procession]]) {
      const event = events.find(x => x.group === group);
      assert.equal(event.selection.option,selected);
      assert(event.seat.frameNote.text);
    }
  }
}
"""
        result = subprocess.run(
            ["node", "-e", script, str(DATA / "postconciliar.json"),
             str(PROPERS)],
            cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_evening_maundy_branches_preserve_the_printed_canon_and_endings(self):
        script = r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const P = require('./src/web/browser/liturgy/reader-proper-payload.js');
const S = require('./src/web/browser/liturgy/ordinary-seating.js');
const [ordinaryPath, propersDir, calendar, key] = process.argv.slice(1);
const ordinary = JSON.parse(fs.readFileSync(ordinaryPath));
const packed = path.join(propersDir, 'mass-packs', calendar, P.bucketName(key, P.DEFAULT_PACK_BUCKETS) + '.json.gz');
const mass = fs.existsSync(packed)
  ? JSON.parse(zlib.gunzipSync(fs.readFileSync(packed)).toString('utf8'))[key].mass
  : JSON.parse(fs.readFileSync(path.join(propersDir, 'mass', calendar, key + '.json'))).mass;
const dismissal = 'main/maundy-dismissal';
const mandatum = 'main/maundy-mandatum';
for (const choice of [null, 'solemn', 'authorized-low-mass']) {
  for (const washing of ['with-foot-washing', 'without-foot-washing']) {
    const choices = {[mandatum]: washing};
    if (choice) choices[dismissal] = choice;
    const context = {calendar: ordinary.calendar, mass: mass.key, formId: 'main', choices};
    const p = S.prepareProperAppointments(mass.propers, context);
    const rite = {...context, properRows: p.rows, properSelections: p.selections};
    const facts = S.predicateFacts({date: '2027-03-25', appointments: mass.ordinary_appointments});
    facts['proper-rite-context'] = rite;
    const shown = S.shownElements(ordinary, null, facts);
    const seats = S.seats(ordinary, shown, rite);
    const placed = S.seatPropers(p.rows, seats, null, p.selections);
    S.assertCompleteSeating(placed);
    const events = S.massEvents(shown, placed);
    const simple = events.flatMap(event => event.kind === 'proper_choice'
        ? event.options.find(option => option.id === event.selection.option).rows.map(row => row.proper.name)
        : [event.element?.key || event.proper?.name]).filter(Boolean);
    const low = choice === 'authorized-low-mass';
    assert.equal(p.selections[dismissal].option, low ? choice : 'solemn');
    assert.equal(simple.includes('conclusio/benedicat-vos-omnipotens-deus'), low);
    assert.equal(simple.includes('conclusio/initium-sancti-evangelii'), low);
    assert.equal(simple.includes('Hymn at the Translation of the Blessed Sacrament'), !low);
    assert.equal(simple.includes('Without the washing of feet'), washing === 'without-foot-washing');
    assert.equal(simple.filter(name => name.startsWith('Mandatum Antiphon')).length, washing === 'with-foot-washing' ? 8 : 0);
    const required = ['Gospel', washing === 'with-foot-washing' ? 'Prayer of the Mandatum' : 'Without the washing of feet',
      'oblatio/dominus-vobiscum-ante-offertorium', 'Offertory', 'Secret', 'canon/et-omnium-circumstantium',
      'Communicantes', 'Hanc igitur', 'Quam oblationem', 'Qui pridie',
      'communio/rubrica-agnus-dei', 'Agnus Dei', 'communio/domine-jesu-christe-fili-dei-vivi',
      'Communion', 'Postcommunion', low ? 'Dismissal at the permitted Low Mass' : 'Dismissal at the solemn Mass',
      'conclusio/placeat-tibi-sancta-trinitas'];
    assert.deepEqual(simple.filter(name => required.includes(name)), required);
    assert(!simple.some(name => ['canon/hanc-igitur','canon/forma-corporis','communio/agnus-dei',
      'communio/domine-jesu-christe-qui-dixisti','conclusio/dominus-vobiscum-ite-missa-est'].includes(name)));
    for (const event of events.filter(event => event.proper?.name?.startsWith('Hymn at the Translation'))) {
      assert.equal(event.seat.region, 'after-frame');
    }
  }
}
"""
        completed = subprocess.run(
            ["node", "-e", script, str(DATA / "roman-1962.json"),
             str(PROPERS), "roman-1962", "mass-of-the-lords-supper"],
            cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)

    def test_palm_and_tuesday_passion_readings_at_both_reader_entrances(self):
        completed = subprocess.run(
            ["node", str(ROOT / "tools/tests/roman_1962_passion_readings.cjs"),
             str(DATA.parent), str(DATA.parent)], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)

    def test_reading_note_is_literal_optional_language_local_provenance(self) -> None:
        tool = self.tool_module
        qualification = "  Historical source only.\nThe source ending remains.  "
        relations = ({}, {"relation": "own"},
                     {"relation": "antecedent", "collation": "uncollated",
                      "note": "Full source and target comparison remains open."})
        for relation in relations:
            with self.subTest(relation=relation):
                base = tool.relation_of(relation, "unit", "en", "synthetic")
                self.assertNotIn("reading_note", base)
                marked = tool.relation_of(relation | {"reading_note": qualification},
                                          "unit", "en", "synthetic")
                self.assertEqual(marked, base | {"reading_note": qualification})
                self.assertNotIn("reading_note", tool.relation_of(
                    relation, "unit", "la", "synthetic"))
                for invalid in (None, False, 7, [], {}, "", " \n\t"):
                    with self.subTest(invalid=invalid), self.assertRaisesRegex(
                        tool.SourceError, "reading_note"
                    ):
                        tool.relation_of(relation | {"reading_note": invalid},
                                         "unit", "en", "synthetic")
        section = {"key": "source", "english": {
            "relation": "own", "reading_note": qualification}}
        self.assertEqual(tool.artifact_provenance(section, "en", "source/unit", "synthetic"),
                         {"relation": "own", "reading_note": qualification})
        with self.assertRaisesRegex(tool.SourceError, "also declares note"):
            tool.artifact_provenance({"key": "source", "english": {
                **section["english"], "note": "An own relation has no collation note."}},
                "en", "source/unit", "synthetic")

    def test_written_files_are_current(self) -> None:
        run = subprocess.run(
            ["python3", str(TOOL), "check", "--json"],
            capture_output=True, text=True, cwd=ROOT, check=False)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        payload = json.loads(run.stdout)
        self.assertEqual(payload["stale"], [],
                         "regenerate with `tools/tpt mass-ordinary structure`")
        self.assertEqual(payload["seating"]["failures"], 0)
        self.assertGreater(payload["seating"]["full_forms"], 0)
        self.assertGreater(payload["seating"]["nonfull_forms"], 0)
        self.assertEqual(
            payload["seating"]["full_forms"],
            sum(row["full_forms"] for row in payload["seating"]["calendars"]),
        )
        self.assertEqual(
            payload["seating"]["nonfull_forms"],
            sum(row["nonfull_forms"] for row in payload["seating"]["calendars"]),
        )

    def matthias_seating_case(self):
        ordinary = load("roman-1962")
        payload = read_proper_structure("roman-1962")
        mass = next(row for row in payload["masses"]
                    if row["key"] == "s-matthiae-apostoli")
        # Keep the real published candidates and source facts; scope only the
        # calendar input to the single Mass whose cross-layer join regressed.
        calendar = {**payload, "masses": [mass]}
        form = {"mass": mass["key"], "form_id": "main",
                "where": "roman-1962/s-matthiae-apostoli/main",
                "full": True, "propers": mass["propers"]}
        return ordinary, calendar, form

    def test_matthias_normal_paschal_candidates_have_exact_ordinary_seats(self) -> None:
        tool = self.tool_module
        ordinary, calendar, form = self.matthias_seating_case()
        facts = calendar["proper_appointment_facts"]
        summary = {"mass": "s-matthiae-apostoli", "form_id": "main",
                   "candidates": 14, "conditional_rows": 1,
                   "choice_groups": 4, "diagnostics": []}
        self.assertEqual(tool.check_appointment_seating(ordinary, [form], facts), [summary])
        self.assertEqual(tool.check_calendar_seating(ordinary, calendar), {
            "calendar": "roman-1962", "full_forms": 1, "nonfull_forms": 0,
            "failures": 0, "source_appointments": [summary]})
        rows = form["propers"]
        self.assertEqual([row["name"] for row in rows], [
            "Introit", "Introit", "Collect", "Epistle", "Gradual", "Tract",
            "Alleluia (Tempore paschali)", "Gospel", "Offertory", "Offertory",
            "Secret", "Communion", "Communion", "Postcommunion"])
        regime = "roman-1962-common-chant-regime"
        outside = {"fact": regime, "in": ["advent", "regular", "tract"]}
        paschal = {"fact": regime, "in": ["paschal"]}
        common = "commune-martyrum-tempore-paschali-1"
        for role in ["Introit", "Offertory", "Communion"]:
            with self.subTest(role=role):
                own, borrowed = [row for row in rows if row["name"] == role]
                anchor = {"mass": form["mass"], "form_id": "main",
                          "proper": role, "occurrence": 1}
                self.assertEqual(own["appointment_identity"], anchor)
                self.assertEqual(borrowed["appointment_identity"],
                                 {**anchor, "occurrence": 2})
                self.assertIsNone(own["taken_from"])
                # AP562/p481/L, after2225, explicitly appoints these normal
                # Paschal chants from Protexisti, Common Martyrs I[15]. The
                # preceding2225 paragraph is a separate votive-only direction.
                self.assertEqual(borrowed["taken_from"], {
                    "mass": common, "form": "", "proper": role,
                    "citation": "Missale Romanum1962 artifact562/printed481 left, "
                    "after2225: tempore paschali, ex Missa Protexisti de Communi "
                    "Martyrum I loco[15]"})
                basis = own["ordinary_disposition"]["basis"]
                for row, option, when in [(own, "outside-paschal", outside),
                                          (borrowed, "paschal", paschal)]:
                    self.assertEqual(row["ordinary_disposition"], {
                        "kind": "alternative", "group": "seasonal-" + role.lower(),
                        "option": option, "basis": basis, "anchor": anchor,
                        "when": when})
        groups = {}
        for row in rows:
            disposition = row.get("ordinary_disposition") or {}
            if disposition.get("kind") == "alternative":
                groups.setdefault(disposition["group"], set()).add(disposition["option"])
        self.assertEqual(groups, {"seasonal-" + role: {"outside-paschal", "paschal"}
                                  for role in ["introit", "acclamation", "offertory", "communion"]})
        conditional = [row for row in rows
                       if (row.get("ordinary_disposition") or {}).get("kind") == "conditional"]
        self.assertEqual([row["name"] for row in conditional], ["Gradual"])
        self.assertEqual(conditional[0]["ordinary_disposition"]["when"], outside)
        alleluia = next(row for row in rows if row["name"] == "Alleluia (Tempore paschali)")
        self.assertEqual(alleluia["taken_from"]["mass"], common)
        self.assertEqual(alleluia["taken_from"]["proper"], "Alleluia")
        self.assertEqual(alleluia["ordinary_disposition"]["when"], paschal)

    def test_matthias_inactive_or_unknown_options_cannot_evade_exact_seat_guards(self) -> None:
        tool = self.tool_module
        ordinary, calendar, form = self.matthias_seating_case()
        original_facts = calendar["proper_appointment_facts"]
        regime = "roman-1962-common-chant-regime"
        false_facts = deepcopy(original_facts)
        held = false_facts[regime]
        # Synthetic negative-control fact: the Paschal options are known false.
        # The unmodified publisher facts leave season explicitly unknown here.
        held.pop("season_values")
        held["mass_values"] = {form["mass"]: {
            "value": "regular", "basis": "Synthetic known non-Paschal guard control."}}
        for state, facts in [("unknown", original_facts), ("false", false_facts)]:
            for role in ["Introit", "Offertory", "Communion", "mixed-seat"]:
                with self.subTest(applicability=state, corruption=role):
                    bad = deepcopy(form)
                    group = "seasonal-" + ("introit" if role == "mixed-seat" else role.lower())
                    row = next(one for one in bad["propers"]
                               if (one.get("ordinary_disposition") or {}).get("group") == group
                               and one["ordinary_disposition"]["option"] == "paschal")
                    row["name"] = ("Communion" if role == "mixed-seat"
                                   else role + " (Tempore paschali)")
                    message = ("anchored Proper group must share one established semantic seat"
                               if role == "mixed-seat" else
                               "alternative Proper group must share one usable semantic Ordinary seat")
                    with self.assertRaisesRegex(tool.SourceError, message):
                        tool.check_appointment_seating(ordinary, [bad], facts)

    def test_john_damascene_paschal_offertory_has_an_exact_declared_seat(self) -> None:
        tool = self.tool_module
        ordinary = tool.build(Namespace(root=str(ROOT / "src/sources"),
                                        calendar="roman-1962"))[0]
        payload = read_proper_structure("roman-1962")
        mass = next(row for row in payload["masses"]
                    if row["key"] == "s-ioannis-damasceni-confessoris-ecclesiae-doctoris")
        form = {"mass": mass["key"], "form_id": "main",
                "where": "roman-1962/" + mass["key"] + "/main",
                "full": True, "propers": mass["propers"]}
        slot = next(row for row in ordinary["slots"] if row["key"] == "offertorium")
        self.assertEqual(slot["propers"], ["Offertory"])
        self.assertFalse(slot["qualified"], "the native seat must not admit arbitrary qualifiers")
        summary = {"mass": mass["key"], "form_id": "main", "candidates": 12,
                   "conditional_rows": 1, "choice_groups": 2, "diagnostics": []}
        self.assertEqual(tool.check_appointment_seating(
            ordinary, [form], payload["proper_appointment_facts"]), [summary])
        branches = [row for row in mass["propers"]
                    if (row.get("ordinary_disposition") or {}).get("group")
                    == "john-damascene-offertory"]
        self.assertEqual([row["name"] for row in branches], ["Offertory", "Offertory"])
        self.assertEqual([row["appointment_identity"]["occurrence"] for row in branches], [1, 2])
        self.assertEqual([row["ordinary_disposition"]["option"] for row in branches],
                         ["non-paschal-base", "paschal-body-gap"])
        # The exact seat still supplies no words: the newly admitted complete
        # Paschal body comes from its separately qualified source artifact.
        source_path = ROOT / (
            "src/sources/works/triptych/roman-1962-latin-proper-editorial-projection/"
            "editions/2026-10-29-editorial-projection/artifacts/"
            "damascene-paschal-offertory-qualified-e88531b6/latin.txt")
        self.assertEqual(hashlib.sha256(source_path.read_bytes()).hexdigest(),
                         "e88531b6aff711ffb42e4d411fc44e81d0f07c5836d36e34fe3570b33a8a3c96")
        self.assertEqual(branches[1]["text"], source_path.read_text())
        self.assertIsNone(branches[1]["text_status"])
        self.assertEqual(branches[1]["latin"]["publication"]["basis"],
                         "qualified-nonoriginal-adaptation")
        self.assertIn("not holder permission", branches[1]["latin"]["publication"]["notice"])
        self.assertEqual([row["ordinary_disposition"]["when"]["in"] for row in branches],
                         [["tract"], ["paschal"]])

    def test_john_damascene_foreign_offertory_seat_does_not_authorize_execution(self) -> None:
        tool = self.tool_module
        ordinary = tool.build(Namespace(root=str(ROOT / "src/sources"),
                                        calendar="roman-pre-1955"))[0]
        payload = read_proper_structure("roman-pre-1955")
        mass = next(row for row in payload["masses"]
                    if row["key"] == "s-ioannis-damasceni-confessoris-ecclesiae-doctoris")
        form = {"mass": mass["key"], "form_id": "main",
                "where": "roman-pre-1955/" + mass["key"] + "/main",
                "full": True, "propers": mass["propers"]}
        before = deepcopy(mass)
        summary = tool.check_appointment_seating(
            ordinary, [form], payload.get("proper_appointment_facts", {}))[0]
        self.assertEqual((summary["candidates"], summary["choice_groups"]), (12, 2))
        notices = {row["sourceIndex"]: row for row in summary["diagnostics"]}
        for index in [7, 8]:
            self.assertEqual(notices[index], {
                "kind": "unsupported-foreign-source-applicability", "sourceIndex": index,
                "source_edition": "roman-1962", "target_edition": "roman-pre-1955"})
        self.assertEqual(mass, before)
        harness = r"""
const assert = require('node:assert/strict');
const S = require(process.argv[1]);
let text = '';
process.stdin.on('data', chunk => { text += chunk; });
process.stdin.on('end', () => {
  const p = JSON.parse(text);
  const shown = p.ordinary.sections.flatMap(section =>
    section.elements.map(element => ({section, element})));
  const seating = S.seats(p.ordinary, shown);
  for (const row of p.rows) {
    assert.equal(row.appointment_applicability.state, 'unresolved');
    assert(S.usableSlotOf(seating, row.name) >= 0);
    assert.throws(() => S.prepareProperAppointments([row], {
      calendar: 'roman-pre-1955', entrance: 'propers'}), /foreign-source/);
    assert.throws(() => S.unframedEvents([row]), /foreign-source/);
    assert.throws(() => S.properUnits([row], seating), /foreign-source/);
  }
});
"""
        checked = subprocess.run(["node", "-e", harness, str(tool.SEATING_MODEL)],
                                 input=json.dumps({"ordinary": ordinary,
                                                   "rows": mass["propers"][7:9]}),
                                 text=True, capture_output=True, timeout=20, check=False)
        self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
    def damascene_seating_case(self):
        ordinary = load("roman-1962")
        payload = read_proper_structure("roman-1962")
        mass = next(row for row in payload["masses"]
                    if row["key"] == "s-ioannis-damasceni-confessoris-ecclesiae-doctoris")
        return ordinary, payload, {
            "mass": mass["key"], "form_id": "main",
            "where": "roman-1962/" + mass["key"] + "/main",
            "full": True, "propers": mass["propers"],
        }

    def test_damascene_offertory_keeps_exact_seats_and_distinct_body_owners(self) -> None:
        tool = self.tool_module
        ordinary, payload, form = self.damascene_seating_case()
        expected = {"mass": form["mass"], "form_id": "main", "candidates": 12,
                    "conditional_rows": 1, "choice_groups": 2, "diagnostics": []}
        self.assertEqual(tool.check_appointment_seating(
            ordinary, [form], payload["proper_appointment_facts"]), [expected])
        rows = [row for row in form["propers"] if
                (row.get("ordinary_disposition") or {}).get("group") == "john-damascene-offertory"]
        self.assertEqual([row["name"] for row in rows], ["Offertory", "Offertory"])
        anchor = {"mass": form["mass"], "form_id": "main", "proper": "Offertory", "occurrence": 1}
        self.assertEqual([row["appointment_identity"] for row in rows],
                         [anchor, {**anchor, "occurrence": 2}])
        for row, option, regime in zip(rows, ["non-paschal-base", "paschal-body-gap"],
                                       ["tract", "paschal"]):
            disposition = row["ordinary_disposition"]
            self.assertEqual(disposition["anchor"], anchor)
            self.assertEqual(disposition["option"], option)
            self.assertEqual(disposition["when"],
                             {"fact": "roman-1962-common-chant-regime", "in": [regime]})
        base, paschal = rows
        self.assertEqual(hashlib.sha256(base["text"].encode()).hexdigest(),
                         "b06720237c7314a55174aecedcabdbac4dbbbbd6fa43b11c160c689b703340b4")
        source_path = ROOT / (
            "src/sources/works/triptych/roman-1962-latin-proper-editorial-projection/"
            "editions/2026-10-29-editorial-projection/artifacts/"
            "damascene-paschal-offertory-qualified-e88531b6/latin.txt")
        self.assertEqual(hashlib.sha256(source_path.read_bytes()).hexdigest(),
                         "e88531b6aff711ffb42e4d411fc44e81d0f07c5836d36e34fe3570b33a8a3c96")
        self.assertEqual(paschal["text"], source_path.read_text())
        self.assertIsNone(paschal["text_status"])
        self.assertIsNone(paschal["untranslated"])
        self.assertEqual(paschal["latin"]["publication"]["source_ids"], [
            "artifact.triptych.roman-1962-latin-proper-editorial-projection."
            "editorial-projection-2026-10-29.damascene-paschal-offertory-qualified-e88531b6"])
        self.assertEqual(paschal["latin"]["publication"]["basis"],
                         "qualified-nonoriginal-adaptation")
        self.assertEqual(base["latin"]["publication"]["basis"], "public-domain")
        self.assertNotEqual(base["latin"]["publication"]["source_ids"],
                            paschal["latin"]["publication"]["source_ids"])
        self.assertEqual([(row["lang"], row["rights"]) for row in paschal["translations"]],
                         [("en", "project-created")])
        self.assertIn("not approved", paschal["translations"][0]["caution"])
        self.assertEqual(base["translations"][0]["source_id"],
                         "edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945")

    def test_damascene_inactive_and_unknown_paschal_option_keeps_seat_guards(self) -> None:
        tool = self.tool_module
        ordinary, payload, form = self.damascene_seating_case()
        unknown = payload["proper_appointment_facts"]
        inactive = deepcopy(unknown)
        fact = inactive["roman-1962-common-chant-regime"]
        fact.pop("season_values")
        fact["mass_values"] = {form["mass"]: {
            "value": "tract", "basis": "Synthetic known non-Paschal guard control."}}
        for state, facts in [("unknown", unknown), ("inactive", inactive)]:
            self.assertEqual(tool.check_appointment_seating(
                ordinary, [form], facts)[0]["candidates"], len(form["propers"]))
            for name, message in [
                ("Offertory (Tempore paschali)", "share one usable semantic Ordinary seat"),
                ("Communion", "share one established semantic seat"),
            ]:
                with self.subTest(applicability=state, corruption=name):
                    bad = deepcopy(form)
                    row = next(row for row in bad["propers"] if
                               (row.get("ordinary_disposition") or {}).get("option") == "paschal-body-gap")
                    row["name"] = name
                    with self.assertRaisesRegex(tool.SourceError, message):
                        tool.check_appointment_seating(ordinary, [bad], facts)

    def test_cross_layer_seating_refuses_unknown_backward_and_stale_rows(self) -> None:
        tool = self.tool_module
        ordinary = {
            "calendar": "synthetic",
            "slots": [
                {"key": "first", "propers": ["First"], "qualified": False},
                {"key": "second", "propers": ["Second"], "qualified": False},
            ],
        }
        with self.assertRaisesRegex(tool.SourceError, "has no Ordinary seat"):
            tool.check_form_seating(
                ordinary, [{"name": "Unknown"}], "synthetic/mass/main", full=True
            )
        with self.assertRaisesRegex(tool.SourceError, "runs backward"):
            tool.check_form_seating(
                ordinary,
                [{"name": "Second"}, {"name": "First"}],
                "synthetic/mass/main",
                full=True,
            )
        with self.assertRaisesRegex(tool.SourceError, "stale because"):
            tool.check_form_seating(
                ordinary,
                [{
                    "name": "First",
                    "ordinary_disposition": {
                        "kind": "unplaced", "group": "outside-rite",
                        "region": "before-frame", "basis": "Synthetic locus.",
                    },
                }],
                "synthetic/mass/main",
                full=True,
            )

    def test_cross_layer_seating_refuses_singleton_and_mixed_seat_choices(self) -> None:
        tool = self.tool_module
        ordinary = {
            "calendar": "synthetic",
            "slots": [
                {"key": "first", "propers": ["First"], "qualified": False},
                {"key": "second", "propers": ["Second"], "qualified": False},
            ],
        }

        def choice(name: str, option: str) -> dict:
            return {
                "name": name,
                "ordinary_disposition": {
                    "kind": "alternative", "group": "reading-choice",
                    "option": option, "basis": "Synthetic source choice.",
                },
            }

        with self.assertRaisesRegex(tool.SourceError, "at least two distinct options"):
            tool.check_form_seating(
                ordinary, [choice("First", "long")],
                "synthetic/mass/main", full=True,
            )
        with self.assertRaisesRegex(tool.SourceError, "spans Ordinary slots"):
            tool.check_form_seating(
                ordinary, [choice("First", "long"), choice("Second", "short")],
                "synthetic/mass/main", full=True,
            )

    def test_cross_layer_seating_refuses_stale_generated_propers_shape(self) -> None:
        tool = self.tool_module
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            target = out / "structure" / "propers" / "synthetic.json"
            target.parent.mkdir(parents=True)
            target.write_text(
                json.dumps({
                    "schema": "triptych-propers-structure/retired",
                    "calendar": "synthetic", "masses": [],
                }),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(tool.SourceError, "stale generated Propers"):
                tool.read_propers_structure(out, "synthetic")

    def test_roman_1962_source_absences_partition_all_english_only_rows(self) -> None:
        """The six target exclusions do not erase their source classifications."""
        tool = self.tool_module
        source = tool.read_toml(ROMAN_1962_INVENTORY)
        library = tool.artifact_records(ROOT / "src" / "sources")
        counts = Counter()
        for section in source["sections"]:
            english = {
                row["element_key"] for row in tool.payload_rows(library[section["artifact"]])
            }
            latin = {
                row["element_key"]
                for row in tool.payload_rows(library[section["artifact_latin"]])
            }
            missing = english - latin
            overrides = section.get("absent_latin_by_element", {})
            self.assertLessEqual(set(overrides), missing, section["key"])
            counts.update(overrides.get(key, section["absent_latin"]) for key in missing)
        self.assertEqual(
            counts,
            # 2026-11-14: thirteen of the 1861 witness's own-English rows are
            # its lay apparatus, which no Missal prints (the total stays 83).
            Counter({
                "lay-apparatus-no-missal-counterpart": 13,
                "no-facing-latin": 8,
                "not-in-the-1962-ordo": 4,
                "witness-own-english": 58,
            }),
        )

    def test_artifact_latin_absence_overrides_are_closed(self) -> None:
        tool = self.tool_module
        section = {
            "key": "synthetic",
            "absent_latin_by_element": {"english-only": "specific-gap"},
        }
        absences = {"default-gap": {}, "specific-gap": {}}
        self.assertEqual(
            tool.artifact_latin_absence_overrides(
                section, {"english-only", "held"}, {"held"}, absences,
                "synthetic.toml",
            ),
            {"english-only": "specific-gap"},
        )
        invalid = (
            ({}, "empty or malformed"),
            ([], "empty or malformed"),
            ({"missing": "specific-gap"}, "does not hold"),
            ({"held": "specific-gap"}, "already holds text"),
            ({"english-only": "undeclared"}, "does not state"),
            ({"english-only": "   "}, "has no reason"),
        )
        for declared, message in invalid:
            with self.subTest(declared=declared):
                with self.assertRaisesRegex(tool.SourceError, message):
                    tool.artifact_latin_absence_overrides(
                        section | {"absent_latin_by_element": declared},
                        {"english-only", "held"}, {"held"}, absences,
                        "synthetic.toml",
                    )

    def test_coverage_is_language_relation_absence_and_exclusion_aware(self) -> None:
        run = subprocess.run(
            ["python3", str(TOOL), "coverage", "--json"],
            capture_output=True, text=True, cwd=ROOT, check=False,
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        rows = {row["calendar"]: row for row in json.loads(run.stdout)["coverage"]}
        required = {
            "calendar", "elements", "witnesses", "language_coverage",
            "relation_coverage", "absent", "language_absences", "exclusions",
            "typed_coverage",
        }
        for calendar, row in rows.items():
            self.assertEqual(set(row), required, calendar)
            self.assertEqual(row["typed_coverage"]["counts"]["occurrences"], row["elements"])
            for language in row["typed_coverage"]["languages"]:
                original = next(item for item in row["language_coverage"]
                                if item["lang"] == language["lang"])
                self.assertEqual(language["available"], original["held"])
            for language in row["language_coverage"]:
                self.assertEqual(
                    language["held"] + language["missing"], row["elements"], calendar
                )
                self.assertEqual(language["absent"], language["missing"], calendar)
                self.assertEqual(
                    sum(
                        relation["count"] for relation in row["relation_coverage"]
                        if relation["lang"] == language["lang"]
                    ),
                    # Availability counts elements once; a single element may
                    # offer distinct witnesses with disjoint named formularies.
                    sum(witness["held"] for witness in row["witnesses"]
                        if witness["lang"] == language["lang"]),
                    calendar,
                )
                self.assertEqual(
                    sum(
                        absence["count"] for absence in row["language_absences"]
                        if absence["lang"] == language["lang"]
                    ),
                    language["missing"],
                    calendar,
                )
            for absence in row["language_absences"]:
                self.assertGreater(absence["count"], 0, calendar)
                self.assertEqual(
                    set(absence), {"key", "label", "lang", "count", "state", "kind"}
                )
            for absence in row["absent"]:
                self.assertEqual(
                    absence["count"],
                    sum(
                        part["count"] for part in row["language_absences"]
                        if part["key"] == absence["key"]
                    ),
                    f"{calendar}: {absence['key']}",
                )

        roman = rows["roman-1962"]
        self.assertEqual(
            [(one["lang"], one["held"], one["missing"])
             for one in roman["language_coverage"]],
            # Chrism now carries its separately proved old-source Latin and
            # study English. The disjoint May1 offer adds no calendar seat.
            # 2026-11-12: the prayer-over-the-people cue element is held in
            # both languages, and four Prefaces plus the final blessing gain
            # their admitted historical Latin (ordinary-latin/admission.json).
            # 2026-11-14: the 1962 Missal's own rubrics and Preface headings
            # (qualified basis) give 52 more elements Latin; 13 of the 16 left
            # are the lay missal's apparatus, which no Missal prints.
            [("en", 201, 3), ("la", 188, 16), ("es", 172, 32)],
        )
        self.assertEqual(
            [one["key"] for one in roman["exclusions"]],
            [
                # 2026-10-19 (C2 G6): the second-Postcommunion regime and the
                # added prayer Et famulos, on the verified 1962 Ordo passages.
                "conclusio/et-famulos",
                "conclusio/oratio-et-famulos-heading",
                "conclusio/postcommunio-mundet",
                "conclusio/rubrica-oratio-addita",
                "conclusio/rubrica-postcommunio-paschalis",
                "conclusio/rubrica-postcommunio-secunda",
                "oblatio/a-cunctis",
                "oblatio/nota-incarnationis",
                "oblatio/rubrica-collecta-concede",
                "oblatio/rubrica-secreta",
                "oblatio/rubrica-secreta-concede",
                "oblatio/secreta-ii",
            ],
        )
        for exclusion in roman["exclusions"]:
            self.assertEqual(exclusion["state"], "not-in-target-recension")
            self.assertFalse(
                any("text" in evidence for evidence in exclusion["evidence"]),
                exclusion["key"],
            )
            self.assertEqual(exclusion["sources"], sorted(set(exclusion["sources"])))

    def test_show_selects_one_option_and_surfaces_unknown_applicability(self) -> None:
        def show(*options: str) -> subprocess.CompletedProcess:
            command = [
                "python3", str(TOOL), "show", "--calendar", "postconciliar",
                "--no-rubrics",
            ]
            for option in options:
                command.extend(("--variant", option))
            return subprocess.run(
                command, capture_output=True, text=True, cwd=ROOT, check=False,
            )

        default = show()
        self.assertEqual(default.returncode, 0, default.stdout + default.stderr)
        self.assertIn("\n  Penitential Act, form I (all)\n", default.stdout)
        self.assertNotIn("\n  Penitential Act, form II (all)\n", default.stdout)
        self.assertNotIn("\n  Penitential Act, form III (all)\n", default.stdout)
        self.assertIn("Eucharistic Prayer I — Te igitur", default.stdout)
        self.assertNotIn("Eucharistic Prayer IV (priest)", default.stdout)
        self.assertIn("applicability unresolved: second-reading-appointed", default.stdout)

        selected = show("pa-iii", "ep-iv")
        self.assertEqual(selected.returncode, 0, selected.stdout + selected.stderr)
        self.assertIn("\n  Penitential Act, form III (all)\n", selected.stdout)
        self.assertNotIn("\n  Penitential Act, form I (all)\n", selected.stdout)
        self.assertNotIn("Kyrie eleison", selected.stdout)
        self.assertNotIn("\n  Eucharistic Prayer IV (priest)\n", selected.stdout)
        self.assertNotIn("Eucharistic Prayer I —", selected.stdout)
        self.assertIn(
            "Eucharistic Prayer IV: applicability unresolved: "
            "mass-has-no-proper-preface, principal-sunday-in-ordinary-time",
            selected.stdout,
        )

        unknown = show("not-an-option")
        self.assertEqual(unknown.returncode, 2, unknown.stdout + unknown.stderr)
        self.assertIn("no variant option", unknown.stderr)

    def test_check_distinguishes_stale_and_current_output_in_both_tiers(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            shutil.copytree(PROPERS, out / "structure" / "propers")
            stale = subprocess.run(
                ["python3", str(TOOL), "check", "--out", str(out), "--json"],
                capture_output=True, text=True, cwd=ROOT, check=False,
            )
            self.assertEqual(stale.returncode, 1, stale.stdout + stale.stderr)
            self.assertTrue(json.loads(stale.stdout)["stale"])

            written = subprocess.run(
                ["python3", str(TOOL), "structure", "--out", str(out)],
                capture_output=True, text=True, cwd=ROOT, check=False,
            )
            self.assertEqual(written.returncode, 0, written.stdout + written.stderr)
            for json_tier in (False, True):
                command = ["python3", str(TOOL), "check", "--out", str(out)]
                if json_tier:
                    command.append("--json")
                current = subprocess.run(
                    command, capture_output=True, text=True, cwd=ROOT, check=False,
                )
                self.assertEqual(current.returncode, 0, current.stdout + current.stderr)
                if json_tier:
                    self.assertEqual(json.loads(current.stdout)["stale"], [])
                else:
                    self.assertIn("the written files are current", current.stdout)

    def test_unscoped_writer_prunes_only_owned_orphan_json(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            shutil.copytree(PROPERS, out / "structure" / "propers")
            written = subprocess.run(
                ["python3", str(TOOL), "structure", "--out", str(out), "--json"],
                capture_output=True, text=True, cwd=ROOT, check=False,
            )
            self.assertEqual(written.returncode, 0, written.stdout + written.stderr)
            ordinary = out / "structure" / "ordinary"
            orphan = ordinary / "retired-calendar.json"
            unrelated = ordinary / "keep-me.txt"
            orphan.write_text("{}\n", encoding="utf-8")
            unrelated.write_text("not owned by mass-ordinary\n", encoding="utf-8")

            scoped = subprocess.run(
                ["python3", str(TOOL), "check", "--calendar", "postconciliar",
                 "--out", str(out), "--json"],
                capture_output=True, text=True, cwd=ROOT, check=False,
            )
            self.assertEqual(scoped.returncode, 0, scoped.stdout + scoped.stderr)
            self.assertEqual(json.loads(scoped.stdout)["stale"], [])
            subprocess.run(
                ["python3", str(TOOL), "structure", "--calendar", "postconciliar",
                 "--out", str(out), "--json"],
                capture_output=True, text=True, cwd=ROOT, check=True,
            )
            self.assertTrue(orphan.is_file(), "scoped structure must not prune")

            stale = subprocess.run(
                ["python3", str(TOOL), "check", "--out", str(out), "--json"],
                capture_output=True, text=True, cwd=ROOT, check=False,
            )
            self.assertEqual(stale.returncode, 1, stale.stdout + stale.stderr)
            self.assertEqual(
                json.loads(stale.stdout)["stale"],
                ["structure/ordinary/retired-calendar.json"],
            )

            refreshed = subprocess.run(
                ["python3", str(TOOL), "structure", "--out", str(out), "--json"],
                capture_output=True, text=True, cwd=ROOT, check=False,
            )
            self.assertEqual(refreshed.returncode, 0, refreshed.stdout + refreshed.stderr)
            self.assertEqual(
                json.loads(refreshed.stdout)["removed"], [str(orphan)]
            )
            self.assertFalse(orphan.exists())
            self.assertTrue(unrelated.is_file(), "unowned files must survive pruning")

    def test_artifact_payloads_resolve_against_the_passed_source_root(self) -> None:
        tool = self.tool_module
        with tempfile.TemporaryDirectory() as directory:
            source_root = Path(directory) / "alternate-sources"
            artifact_dir = source_root / "works" / "synthetic"
            artifact_dir.mkdir(parents=True)
            (artifact_dir / "rows.tsv").write_text(
                "element_key\tseq\ttext\nmarker\t1\talternate root\n",
                encoding="utf-8",
            )
            (artifact_dir / "artifact.toml").write_text(
                'id = "artifact.synthetic.alternate-root"\n'
                'path = "src/sources/works/synthetic/rows.tsv"\n',
                encoding="utf-8",
            )

            records = tool.artifact_records(source_root)
            record = records["artifact.synthetic.alternate-root"]
            self.assertEqual(record["_source_root"], source_root.resolve())
            self.assertEqual(tool.payload_rows(record)[0]["text"], "alternate root")

    def test_artifact_sections_require_explicit_language_provenance(self) -> None:
        tool = self.tool_module
        witness_id = "edition.synthetic.witness"
        english_id = "artifact.synthetic.english"
        latin_id = "artifact.synthetic.latin"
        with tempfile.TemporaryDirectory() as directory:
            source_root = Path(directory)
            (source_root / "english.tsv").write_text(
                "element_key\tkind\tenglish\tlatin_incipit\tprinted_page\tspeaker\tnotes\n"
                "oratio\tprayer\tEnglish words.\tOratio\t1\tpriest\t\n",
                encoding="utf-8",
            )
            (source_root / "latin.tsv").write_text(
                "element_key\tlatin\n"
                "oratio\tOratio Latina.\n",
                encoding="utf-8",
            )
            library = {
                english_id: {
                    "id": english_id, "path": "english.tsv",
                    "_source_root": source_root,
                },
                latin_id: {
                    "id": latin_id, "path": "latin.tsv",
                    "_source_root": source_root,
                },
            }
            witnesses = {
                (witness_id, "en"): {
                    "lang": "en", "rights": "public-domain",
                    "artifacts": [english_id],
                },
                (witness_id, "la"): {
                    "lang": "la", "rights": "public-domain",
                    "artifacts": [latin_id],
                },
            }
            section = {
                "key": "synthetic",
                "artifact": english_id,
                "witness": witness_id,
                "artifact_latin": latin_id,
                "english": {
                    "relation": "antecedent",
                    "collation": "uncollated",
                    "note": "An identified antecedent; this comparison is uncollated.",
                },
                "latin": {
                    "relation": "antecedent",
                    "collation": "collated",
                    "collation_finding": "research/finding.md:1",
                    "note": "An identified antecedent with a cited collation.",
                },
            }

            built, exclusions = tool.from_artifact(
                section, witnesses, {}, {}, library, "synthetic.toml"
            )
            self.assertEqual(exclusions, [])
            translations = {
                row["lang"]: row for row in built[0]["translations"]
            }
            self.assertEqual(
                {
                    key: translations["en"][key]
                    for key in ("relation", "collation", "note")
                },
                section["english"],
            )
            self.assertEqual(
                {
                    key: translations["la"][key]
                    for key in (
                        "relation", "collation", "collation_finding", "note",
                    )
                },
                section["latin"],
            )

            for side in ("english", "latin"):
                missing = dict(section)
                missing.pop(side)
                with self.subTest(missing=side):
                    with self.assertRaisesRegex(
                        tool.SourceError, rf"no \[{side}\] provenance block"
                    ):
                        tool.from_artifact(
                            missing, witnesses, {}, {}, library, "synthetic.toml"
                        )

            invalid = dict(section)
            invalid["english"] = section["english"] | {"grade": "uncollated"}
            with self.assertRaisesRegex(tool.SourceError, "unknown fields grade"):
                tool.from_artifact(
                    invalid, witnesses, {}, {}, library, "synthetic.toml"
                )

            contradictory = dict(section)
            contradictory["english"] = {
                "relation": "own", "collation": "uncollated",
            }
            with self.assertRaisesRegex(tool.SourceError, "relation is own"):
                tool.from_artifact(
                    contradictory, witnesses, {}, {}, library, "synthetic.toml"
                )

    def test_artifact_sections_refuse_an_unreasoned_latin_gap(self) -> None:
        tool = self.tool_module
        witness_id = "edition.synthetic.witness"
        artifact_id = "artifact.synthetic.english-only"
        with tempfile.TemporaryDirectory() as directory:
            source_root = Path(directory)
            (source_root / "english.tsv").write_text(
                "element_key\tkind\tenglish\n"
                "oratio\tprayer\tEnglish words.\n",
                encoding="utf-8",
            )
            library = {
                artifact_id: {
                    "id": artifact_id, "path": "english.tsv",
                    "_source_root": source_root,
                },
            }
            witnesses = {
                (witness_id, "en"): {
                    "lang": "en", "rights": "project-created",
                    "artifacts": [artifact_id],
                },
            }
            section = {
                "key": "synthetic", "artifact": artifact_id,
                "witness": witness_id, "english": {"relation": "own"},
            }
            with self.assertRaisesRegex(tool.SourceError, "has no Latin"):
                tool.from_artifact(
                    section, witnesses, {}, {}, library, "synthetic.toml"
                )

            section["absent_latin"] = "no-facing-latin"
            built, exclusions = tool.from_artifact(
                section, witnesses, {},
                {"no-facing-latin": {"kind": "witness-gap"}},
                library, "synthetic.toml",
            )
            self.assertEqual(exclusions, [])
            self.assertEqual(built[0]["absent"]["latin"], "no-facing-latin")
            self.assertEqual(built[0]["translations"][0]["relation"], "own")

    def test_artifact_exclusions_consume_rows_without_publishing_text(self) -> None:
        tool = self.tool_module
        witness_id = "edition.synthetic.witness"
        english_id = "artifact.synthetic.exclusion-en"
        latin_id = "artifact.synthetic.exclusion-la"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "english.tsv").write_text(
                "element_key\tseq\tkind\tenglish\tlatin_incipit\tprinted_page\tspeaker\tnotes\n"
                "kept\t10\tprayer\tKept English.\tServata\t1\tpriest\t\n"
                "removed\t20\tprayer\tSecret excluded words.\tRemota\t2\tpriest\t\n",
                encoding="utf-8",
            )
            (root / "latin.tsv").write_text(
                "element_key\tseq\tlatin\n"
                "kept\t10\tServata Latina.\n"
                "removed\t20\tVerba remota secreta.\n",
                encoding="utf-8",
            )
            library = {
                english_id: {"id": english_id, "path": "english.tsv", "_source_root": root},
                latin_id: {"id": latin_id, "path": "latin.tsv", "_source_root": root},
            }
            witnesses = {
                (witness_id, "en"): {
                    "lang": "en", "rights": "public-domain", "artifacts": [english_id],
                },
                (witness_id, "la"): {
                    "lang": "la", "rights": "public-domain", "artifacts": [latin_id],
                },
            }
            section = {
                "key": "synthetic", "artifact": english_id, "witness": witness_id,
                "artifact_latin": latin_id,
                "english": {"relation": "own"}, "latin": {"relation": "own"},
                "exclusions": [{"element": "removed", "basis": "Target edition, locus 1."}],
            }
            built, exclusions = tool.from_artifact(
                section, witnesses, {}, {}, library, "synthetic.toml"
            )
            self.assertEqual([one["key"] for one in built], ["synthetic/kept"])
            self.assertEqual([one["key"] for one in exclusions], ["synthetic/removed"])
            self.assertEqual(exclusions[0]["state"], "not-in-target-recension")
            self.assertEqual(exclusions[0]["sources"], [witness_id])
            self.assertEqual(
                [one["lang"] for one in exclusions[0]["evidence"]], ["en", "la"]
            )
            serialized = json.dumps(exclusions, ensure_ascii=False)
            self.assertNotIn("Secret excluded words", serialized)
            self.assertNotIn("Verba remota secreta", serialized)

            invalid = (
                ([{"element": "missing", "basis": "Citation."}], "does not hold"),
                ([{"element": "removed", "basis": ""}], "has no basis"),
                ([{"element": "removed", "basis": "A."},
                  {"element": "removed", "basis": "B."}], "excludes removed twice"),
                ([{"element": "removed", "basis": "A.", "note": "free prose"}],
                 "unknown fields note"),
            )
            for declarations, message in invalid:
                with self.subTest(message=message):
                    with self.assertRaisesRegex(tool.SourceError, message):
                        tool.from_artifact(
                            section | {"exclusions": declarations}, witnesses, {}, {},
                            library, "synthetic.toml",
                        )

    def test_junctions_projections_and_conditional_words_are_closed(self) -> None:
        """C3, 2026-10-19: a cut is an exact prefix; a projection must be word-exact."""
        tool = self.tool_module
        witness_id = "edition.synthetic.witness"
        projection_id = "edition.synthetic.projection"
        english_id = "artifact.synthetic.junction-en"
        latin_id = "artifact.synthetic.junction-la"
        projected_id = "artifact.synthetic.projected-la"
        appointments = {"canon_form": {
            "variable": "canon_form", "options": [{"id": "proper"}, {"id": "common"}],
            "default": "common", "spans": [],
        }}
        appointed = [{"kind": "appointed", "variable": "canon_form", "options": ["proper"],
                      "basis": "Synthetic heading."}]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "english.tsv").write_text(
                "element_key\tseq\tkind\tenglish\tlatin_incipit\tprinted_page\tspeaker\tnotes\n"
                "whole\t10\tprayer\tAlpha beta. * Gamma [delta] epsilon.\tAlpha\t1\tpriest\t\n",
                encoding="utf-8",
            )
            (root / "latin.tsv").write_text(
                "element_key\tseq\tlatin\nwhole\t10\tUnus duo. * Tres [quattuor] quinque.\n",
                encoding="utf-8",
            )
            (root / "projected.tsv").write_text(
                "element_key\tseq\tlatin\ncontinued\t1\tSex septem.\ncontinued\t2\tIungit manus.\n",
                encoding="utf-8",
            )
            library = {
                english_id: {"id": english_id, "path": "english.tsv", "_source_root": root},
                latin_id: {"id": latin_id, "path": "latin.tsv", "_source_root": root},
                projected_id: {"id": projected_id, "path": "projected.tsv", "_source_root": root},
            }
            witnesses = {
                (witness_id, "en"): {"lang": "en", "rights": "public-domain", "artifacts": [english_id]},
                (witness_id, "la"): {"lang": "la", "rights": "public-domain", "artifacts": [latin_id]},
                (projection_id, "la"): {"lang": "la", "rights": "project-created",
                                        "artifacts": [projected_id]},
            }
            absences = {"gap": {"key": "gap", "kind": "witness-gap", "what": "Synthetic."}}
            collated = {"relation": "antecedent", "collation": "collated",
                        "collation_finding": "passage.synthetic", "note": "Synthetic note.",
                        "target_wording": "word-exact"}
            continued = {
                "key": "continued", "after": "whole", "kind": "prayer", "speaker": "priest",
                "absent_english": "gap", "conditions": appointed,
                "latin": {"witness": projection_id, "artifact": projected_id,
                          "elements": ["continued"], "column": "latin"} | collated,
                "latin_turns": [{"key": "oratio", "seq": [1], "speaker": "priest"},
                                {"key": "rubrica", "seq": [2], "action": True}],
            }
            section = {
                "key": "synthetic", "artifact": english_id, "witness": witness_id,
                "artifact_latin": latin_id,
                "english": {"relation": "own"}, "latin": {"relation": "own"},
                "junctions": [{"element": "whole", "through": {"en": "beta.", "la": "duo."},
                               "basis": "Target locus."}],
                "element_provenance": [{"element": "whole", "lang": "la"} | collated],
                "inserted": [continued, {
                    "key": "opening", "before": "whole", "kind": "prayer", "name": "Opening",
                    "text_of": "whole", "through": {"en": "Alpha", "la": "Unus"},
                    "conditions": appointed,
                }],
            }
            built, _ = tool.from_artifact(section, witnesses, {}, absences, library,
                                          "synthetic.toml", {}, appointments)
            by_key = {one["key"]: one for one in built}
            self.assertEqual(list(by_key), ["synthetic/opening", "synthetic/whole",
                                            "synthetic/continued"])
            whole = {row["lang"]: row for row in by_key["synthetic/whole"]["translations"]}
            self.assertEqual(whole["la"]["text"], "Unus duo.")
            self.assertEqual(whole["la"]["coverage_relationship"], "exact-target")
            self.assertEqual(whole["en"]["relation"], "own")
            opening = {row["lang"]: row["text"] for row in by_key["synthetic/opening"]["translations"]}
            self.assertEqual(opening, {"en": "Alpha", "la": "Unus"})
            cont = by_key["synthetic/continued"]
            self.assertIsNone(cont["name"])
            self.assertEqual(cont["absent"], {"english": "gap", "latin": None})

            spans = {"conditional_spans": [{
                "element": "whole", "lang": "la", "text": "[quattuor]",
                "said": {"anchor": "pentecost", "from": -1, "to": 6},
                "rubric": "Said in the window.", "locus": "Target locus."}]}
            plain = {key: value for key, value in section.items() if key != "junctions"}
            built, _ = tool.from_artifact(plain | spans, witnesses, {}, absences, library,
                                          "synthetic.toml", {}, appointments)
            latin = next(row for row in built[1]["translations"] if row["lang"] == "la")
            self.assertEqual(latin["conditional_spans"][0]["said"]["from"], -1)

            def without_wording(block: dict) -> dict:
                return {key: value for key, value in block.items() if key != "target_wording"}

            invalid = (
                ({"junctions": [{"element": "whole", "through": {"en": "a", "la": "duo."},
                                 "basis": "B."}]}, "occurs 2 times|exactly once"),
                ({"junctions": [{"element": "whole", "through": {"la": "duo."},
                                 "basis": "B."}]}, "would pair unlike texts"),
                ({"junctions": [{"element": "whole", "through": {"en": "epsilon.", "la": "quinque."},
                                 "basis": "B."}]}, "cuts nothing"),
                ({"element_provenance": [{"element": "whole", "lang": "la",
                                          "relation": "antecedent", "collation": "uncollated",
                                          "note": "N.", "target_wording": "word-exact"}]},
                 "without a collation"),
                ({"inserted": [continued | {"latin": without_wording(continued["latin"])}]},
                 "without a collated word-exact"),
                ({"inserted": [{key: value for key, value in continued.items()
                                if key != "absent_english"}]}, "names no absence"),
                (spans | {"conditional_spans": [spans["conditional_spans"][0] | {"text": "absent"}]},
                 "exactly once"),
                (spans | {"conditional_spans": [spans["conditional_spans"][0]
                                                | {"said": {"anchor": "nowhere", "from": 0, "to": 1}}]},
                 "declared anchor"),
            )
            for change, message in invalid:
                with self.subTest(message=message):
                    with self.assertRaisesRegex(tool.SourceError, message):
                        tool.from_artifact(section | change, witnesses, {}, absences, library,
                                           "synthetic.toml", {}, appointments)

    def test_artifact_section_turns_partition_source_rows_not_prose(self) -> None:
        tool = self.tool_module
        witness_id = "edition.synthetic.witness"
        english_id = "artifact.synthetic.turn-en"
        latin_id = "artifact.synthetic.turn-la"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "english.tsv").write_text(
                "element_key\tseq\tkind\tenglish\tprinted_page\tspeaker\n"
                "dialogue\t10\tdialogue\tPriest calls.\t1\tpriest\n"
                "dialogue\t20\tdialogue\tPeople answer.\t1\tall\n"
                "opaque\t30\tdialogue\tP. Embedded call. R. Embedded answer.\t2\tall\n",
                encoding="utf-8",
            )
            (root / "latin.tsv").write_text(
                "element_key\tseq\tlatin\n"
                "dialogue\t10\tSacerdos vocat.\n"
                "dialogue\t20\tPopulus respondet.\n"
                "opaque\t30\tP. Vocatio inclusa. R. Responsum inclusum.\n",
                encoding="utf-8",
            )
            library = {
                english_id: {"id": english_id, "path": "english.tsv", "_source_root": root},
                latin_id: {"id": latin_id, "path": "latin.tsv", "_source_root": root},
            }
            witnesses = {
                (witness_id, "en"): {
                    "lang": "en", "rights": "project-created", "artifacts": [english_id],
                },
                (witness_id, "la"): {
                    "lang": "la", "rights": "project-created", "artifacts": [latin_id],
                },
            }
            parts = [
                {"key": "priest-call", "seq": [10], "speaker": "priest",
                 "dialogue_role": "versicle"},
                {"key": "people-answer", "seq": [20], "speaker": "all",
                 "dialogue_role": "response"},
            ]
            section = {
                "key": "synthetic", "artifact": english_id, "witness": witness_id,
                "artifact_latin": latin_id,
                "english": {"relation": "own"}, "latin": {"relation": "own"},
                "turn_partitions": [
                    {"element": "dialogue", "lang": "en", "parts": parts,
                     "basis": "Synthetic book prints versicle and response marks."},
                    {"element": "dialogue", "lang": "la", "parts": parts,
                     "basis": "Synthetic book prints versicle and response marks."},
                ],
            }
            built, exclusions = tool.from_artifact(
                section, witnesses, {}, {}, library, "synthetic.toml"
            )
            self.assertEqual(exclusions, [])
            self.assertEqual(len(built), 2)
            for translation in built[0]["translations"]:
                self.assertEqual(
                    "\n".join(turn["text"] for turn in translation["turns"]),
                    translation["text"],
                )
            for translation in built[1]["translations"]:
                self.assertNotIn("turns", translation)
            bad = dict(section)
            bad["turn_partitions"] = [
                {"element": "dialogue", "lang": "en", "parts": [
                    {"key": "invented-first", "seq": [10]},
                    {"key": "invented-second", "seq": [10]},
                ]},
                section["turn_partitions"][1],
            ]
            with self.assertRaisesRegex(tool.SourceError, "does not exactly partition"):
                tool.from_artifact(bad, witnesses, {}, {}, library, "synthetic.toml")

            # A dialogue role is a reading of the controlling book's marks; a
            # partition that declares one without saying where is refused,
            # and an empty basis is no basis.
            for basis, message in ((None, "dialogue role without a basis"),
                                   ("  ", "empty basis")):
                unbased = dict(section)
                unbased["turn_partitions"] = [
                    {key: value for key, value in partition.items() if key != "basis"}
                    | ({} if basis is None else {"basis": basis})
                    for partition in section["turn_partitions"]
                ]
                with self.subTest(basis=basis), self.assertRaisesRegex(tool.SourceError, message):
                    tool.from_artifact(unbased, witnesses, {}, {}, library, "synthetic.toml")
            # Speakers alone need no basis.
            speakers_only = dict(section)
            speakers_only["turn_partitions"] = [
                {"element": "dialogue", "lang": lang, "parts": [
                    {key: value for key, value in part.items() if key != "dialogue_role"}
                    for part in parts
                ]}
                for lang in ("en", "la")
            ]
            built, _ = tool.from_artifact(
                speakers_only, witnesses, {}, {}, library, "synthetic.toml"
            )
            self.assertTrue(all(
                turn["dialogue_role"] is None
                for translation in built[0]["translations"]
                for turn in translation["turns"]
            ))

    def test_child_rows_split_turns_and_headings_lose_only_reviewed_cues(self) -> None:
        """C4 step 2: reviewed child rows, labels that are not cues, headings."""
        tool = self.tool_module
        witness_id = "edition.synthetic.witness"
        english_id = "artifact.synthetic.child-en"
        latin_id = "artifact.synthetic.child-la"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "english.tsv").write_text(
                "element_key\tseq\tkind\tenglish\tlatin_incipit\tprinted_page\tspeaker\n"
                "antiphon\t401\tdialogue\tAnth. Priest sings.\tAntiphona prima\t1\tpriest\n"
                "antiphon\t402\tdialogue\tR. Server sings.\t\t1\t\n"
                "headed\t5\tdialogue\tR. Server alone.\tR. Responsum solum\t1\tserver\n",
                encoding="utf-8",
            )
            (root / "latin.tsv").write_text(
                "element_key\tseq\tlatin\n"
                "antiphon\t401\tAnt. Sacerdos canit.\n"
                "antiphon\t402\tR. Minister canit.\n"
                "headed\t5\tR. Responsum solum.\n",
                encoding="utf-8",
            )
            library = {
                english_id: {"id": english_id, "path": "english.tsv", "_source_root": root},
                latin_id: {"id": latin_id, "path": "latin.tsv", "_source_root": root},
            }
            witnesses = {
                (witness_id, "en"): {
                    "lang": "en", "rights": "project-created", "artifacts": [english_id],
                },
                (witness_id, "la"): {
                    "lang": "la", "rights": "project-created", "artifacts": [latin_id],
                },
            }
            parts = [
                {"key": "priest-1", "seq": [401], "speaker": "priest"},
                {"key": "server-1", "seq": [402], "speaker": "server", "printed_marker": "R."},
            ]
            section = {
                "key": "synthetic", "artifact": english_id, "witness": witness_id,
                "artifact_latin": latin_id,
                "english": {"relation": "own"}, "latin": {"relation": "own"},
                "turn_partitions": [
                    {"element": "antiphon", "lang": "en", "parts": parts},
                    {"element": "antiphon", "lang": "la", "parts": parts},
                ],
                "incipit_markers": [{"element": "headed", "printed_marker": "R."}],
            }
            built, _ = tool.from_artifact(section, witnesses, {}, {}, library, "synthetic.toml")
            antiphon, headed = built
            # Several first-child-only element cells still give one element.
            self.assertEqual(antiphon["speaker"], "priest")
            self.assertEqual(antiphon["name"], "Antiphona prima")
            self.assertNotIn("incipit_printed_marker", antiphon)
            for translation in antiphon["translations"]:
                first, second = translation["turns"]
                # The antiphon label is printed matter, not a cue: no marker,
                # kept in the text, and not refused as an undeclared cue.
                self.assertIsNone(first["printed_marker"])
                self.assertTrue(first["text"].startswith(("Ant. ", "Anth. ")))
                self.assertEqual(second["printed_marker"], "R.")
                self.assertEqual(translation["text"], first["text"] + "\n" + second["text"])
            # The heading is set without the reviewed cue; the record keeps it.
            self.assertEqual(headed["name"], "Responsum solum")
            self.assertEqual(headed["latin_incipit"], "Responsum solum")
            self.assertEqual(headed["incipit_printed_marker"], "R.")

            undeclared = dict(section)
            del undeclared["incipit_markers"]
            with self.assertRaisesRegex(tool.SourceError, "undeclared printed cue"):
                tool.from_artifact(undeclared, witnesses, {}, {}, library, "synthetic.toml")
            for markers, message in (
                ([{"element": "headed", "printed_marker": "P."}], "does not open with that marker"),
                ([{"element": "headed", "printed_marker": "V."}], "one of P., R."),
                ([{"element": "absent", "printed_marker": "R."}], "does not hold"),
                ([{"element": "headed"}], "must carry exactly"),
            ):
                wrong = dict(section)
                wrong["incipit_markers"] = markers
                with self.subTest(markers=markers), self.assertRaisesRegex(tool.SourceError, message):
                    tool.from_artifact(wrong, witnesses, {}, {}, library, "synthetic.toml")

    def test_inline_turns_basis_is_a_stated_reading_or_nothing(self) -> None:
        tool = self.tool_module
        base = {"key": "dialogue", "kind": "dialogue", "speaker": "all",
                "absent_english": "gap", "absent_latin": "gap"}
        absences = {"gap": {"key": "gap", "kind": "witness-gap", "what": "Synthetic."}}
        for extra, message in (
            ({"turns_basis": " "}, "empty turns_basis"),
            ({"turns_basis": "Synthetic page."}, "declares no turns"),
        ):
            section = {"key": "synthetic", "elements": [base | extra]}
            with self.subTest(extra=extra), self.assertRaisesRegex(tool.SourceError, message):
                tool.from_inventory(section, {}, {}, absences, {}, {}, "synthetic.toml")

    def test_alternatives_conditions_and_unresolved_rights_are_closed(self) -> None:
        tool = self.tool_module
        source = {
            "variants": [{
                "group": "forms", "name": "Forms", "what": "One received form.",
                "options": [
                    {"id": "form-a", "name": "A", "default": True},
                    {"id": "form-b", "name": "B", "default": False},
                ],
            }]
        }
        groups, options = tool.variant_table(source, "synthetic")
        self.assertEqual(groups[0]["mode"], "one-of")
        legacy, alternatives = tool.element_alternatives(
            {"alternatives": [{"group": "forms", "option": "form-b"}]},
            options, "element", "synthetic",
        )
        self.assertIsNone(legacy)
        self.assertEqual(alternatives, [{"group": "forms", "option": "form-b"}])
        conditions = tool.element_conditions(
            {"conditions": [
                {"kind": "include-when-any", "predicates": ["second-reading-appointed"],
                 "basis": "Rubric 1."},
                {"kind": "omit-when-option", "group": "forms", "options": ["form-b"],
                 "basis": "Rubric 2."},
            ]},
            options, "element", "synthetic",
        )
        self.assertTrue(all(one["unknown"] == "unresolved" for one in conditions))
        with self.assertRaisesRegex(tool.SourceError, "more than once"):
            tool.element_alternatives(
                {"alternatives": [
                    {"group": "forms", "option": "form-a"},
                    {"group": "forms", "option": "form-b"},
                ]}, options, "element", "synthetic",
            )
        with self.assertRaisesRegex(tool.SourceError, "closed predicate table"):
            tool.element_conditions(
                {"conditions": [{"kind": "include-when-any",
                                  "predicates": ["prose-is-true"], "basis": "X"}]},
                options, "element", "synthetic",
            )
        unresolved = tool.absence_table(
            {"absences": [{"key": "rights-open", "kind": "rights-unresolved",
                            "label": "Publication basis is unresolved",
                            "what": "Authorization has not been established."}]},
            "synthetic",
        )
        self.assertEqual(unresolved["rights-open"]["kind"], "rights-unresolved")
        self.assertEqual(tool.absence_state("rights-unresolved"), "unresolved")
        self.assertEqual(tool.absence_state("rights-withheld"), "rights-restricted")
        self.assertEqual(tool.absence_state("witness-gap"), "unavailable")

    def test_duplicate_absence_keys_fail_closed_before_public_projection(self) -> None:
        tool = self.tool_module
        row = {
            "key": "provider-neutral-gap",
            "kind": "witness-gap",
            "label": "The witness has no facing text",
            "what": "The held witness carries no facing text.",
        }
        with self.assertRaisesRegex(
            tool.SourceError, "absence provider-neutral-gap is declared twice"
        ):
            tool.absence_table({"absences": [row, dict(row)]}, "synthetic")

    def test_structured_turns_are_exact_closed_and_source_row_owned(self) -> None:
        tool = self.tool_module
        with tempfile.TemporaryDirectory() as directory:
            fixture = Path(directory)
            (fixture / "rows.tsv").write_text(
                "element_key\tseq\ttext\n"
                "dialogue\t10\tServer call.\n"
                "dialogue\t20\tPriest response.\n"
                "dialogue\t30\tBow.\n",
                encoding="utf-8",
            )
            artifact_id = "artifact.synthetic.turns"
            library = {
                artifact_id: {
                    "id": artifact_id,
                    "path": "rows.tsv",
                    "_source_root": fixture,
                }
            }
            with self.subTest(source_root=fixture):
                entry = {
                    "english_turns": [
                        {
                            "key": "server-call", "seq": [10],
                            "speaker": "server", "dialogue_role": "versicle",
                        },
                        {
                            "key": "priest-response", "seq": [20],
                            "speaker": "priest", "dialogue_role": "response",
                        },
                        {"key": "bow", "seq": [30], "action": True},
                    ],
                    # A role states where the book prints its mark (C4,
                    # 2026-10-19); without this the turns are refused below.
                    "turns_basis": "Synthetic page, printing both marks.",
                }
                parent = "Server call.\nPriest response.\nBow."
                turns = tool.structured_turns(
                    entry, "english", library, artifact_id, ["dialogue"],
                    "text", "synthetic/dialogue", "synthetic", parent,
                )
                self.assertEqual(
                    turns,
                    [
                        {
                            "key": "server-call", "speaker": "server",
                            "dialogue_role": "versicle", "action": None,
                            "printed_marker": None, "text": "Server call.",
                        },
                        {
                            "key": "priest-response", "speaker": "priest",
                            "dialogue_role": "response", "action": None,
                            "printed_marker": None, "text": "Priest response.",
                        },
                        {
                            "key": "bow", "speaker": None,
                            "dialogue_role": None, "action": True,
                            "printed_marker": None, "text": "Bow.",
                        },
                    ],
                )
                self.assertEqual("\n".join(row["text"] for row in turns), parent)
                self.assertIsNone(
                    tool.structured_turns(
                        entry, "latin", library, artifact_id, ["dialogue"],
                        "text", "synthetic/dialogue", "synthetic", parent,
                    ),
                    "English turn metadata must not create Latin turns",
                )

                invalid = (
                    ({"english_turns": []}, "empty or malformed"),
                    ({"english_turns": [
                        {"key": "second", "seq": [20]},
                        {"key": "first", "seq": [10]},
                        {"key": "bow", "seq": [30]},
                    ]}, "does not exactly partition"),
                    ({"english_turns": [
                        {"key": "first", "seq": [10, 20]},
                        {"key": "again", "seq": [20, 30]},
                    ]}, "does not exactly partition"),
                    ({"english_turns": [
                        {"key": "same", "seq": [10]},
                        {"key": "same", "seq": [20, 30]},
                    ]}, "repeats turn key"),
                    ({"english_turns": [
                        {"key": "Not Kebab", "seq": [10, 20, 30]},
                    ]}, "kebab"),
                    ({"english_turns": [
                        {"key": "bad-speaker", "seq": [10, 20, 30],
                         "speaker": "unrecognized-actor"},
                    ]}, "has speaker"),
                    ({"english_turns": [
                        {"key": "bad-role", "seq": [10, 20, 30],
                         "dialogue_role": "reply"},
                    ]}, "has dialogue_role"),
                    ({"english_turns": [
                        {"key": "false-action", "seq": [10, 20, 30],
                         "action": False},
                    ]}, "action must be true or omitted"),
                    ({"english_turns": [
                        {"key": "mixed-action", "seq": [10, 20, 30],
                         "action": True, "speaker": "priest"},
                    ]}, "both an action and a spoken turn"),
                    ({"english_turns": [
                        {"key": "unknown-field", "seq": [10, 20, 30],
                         "offset": 0},
                    ]}, "unknown fields"),
                    ({"english_turns": [
                        {"key": "bad-marker", "seq": [10, 20, 30],
                         "speaker": "server", "printed_marker": "V."},
                    ]}, "has printed_marker"),
                    ({"english_turns": [
                        {"key": "marked-action", "seq": [10, 20, 30],
                         "action": True, "printed_marker": "R."},
                    ]}, "is an action and cannot carry"),
                    ({"english_turns": [
                        {"key": "absent-marker", "seq": [10, 20, 30],
                         "speaker": "server", "printed_marker": "R."},
                    ]}, "does not open with that marker"),
                    # 2026-10-19 (C4): a dialogue role with no stated basis,
                    # the shape the withdrawn Orate fratres roles had.
                    ({"english_turns": entry["english_turns"]},
                     "dialogue role in english_turns without a turns_basis"),
                )
                for bad_entry, message in invalid:
                    with self.subTest(message=message):
                        with self.assertRaisesRegex(tool.SourceError, message):
                            tool.structured_turns(
                                bad_entry, "english", library, artifact_id,
                                ["dialogue"], "text", "synthetic/dialogue",
                                "synthetic", parent,
                            )

                # A printed head letter is separated only by a reviewed
                # declaration, never inferred from the string, and a row that
                # opens with one undeclared is refused rather than rendered
                # under two cues.
                (fixture / "marked.tsv").write_text(
                    "element_key\tseq\ttext\n"
                    "marked\t10\tP. Priest summons.\n"
                    "marked\t20\tR. Server answer.\n",
                    encoding="utf-8",
                )
                marked_id = "artifact.synthetic.marked"
                library[marked_id] = {
                    "id": marked_id, "path": "marked.tsv", "_source_root": fixture,
                }
                marked_parent = "P. Priest summons.\nR. Server answer."
                marked = tool.structured_turns(
                    {"english_turns": [
                        {"key": "summons", "seq": [10], "speaker": "priest",
                         "printed_marker": "P."},
                        {"key": "answer", "seq": [20], "speaker": "server",
                         "printed_marker": "R."},
                    ]},
                    "english", library, marked_id, ["marked"], "text",
                    "synthetic/marked", "synthetic", marked_parent,
                )
                self.assertEqual(
                    [(row["printed_marker"], row["dialogue_role"], row["text"])
                     for row in marked],
                    [("P.", None, "P. Priest summons."),
                     ("R.", None, "R. Server answer.")],
                )
                with self.assertRaisesRegex(tool.SourceError, "undeclared printed cue"):
                    tool.structured_turns(
                        {"english_turns": [
                            {"key": "summons", "seq": [10], "speaker": "priest",
                             "printed_marker": "P."},
                            {"key": "answer", "seq": [20], "speaker": "server",
                             "dialogue_role": "response"},
                        ], "turns_basis": "Synthetic page, printing the mark."},
                        "english", library, marked_id, ["marked"], "text",
                        "synthetic/marked", "synthetic", marked_parent,
                    )

                with self.assertRaisesRegex(tool.SourceError, "without a english text block"):
                    tool.side_text(
                        {"english_turns": entry["english_turns"]}, "en",
                        {}, {}, {}, "synthetic/dialogue", "synthetic",
                    )

    def test_restricted_witness_validation_is_fail_closed(self) -> None:
        tool = self.tool_module
        witness_id = "edition.synthetic.restricted"
        artifact_id = "artifact.synthetic.restricted"
        entry = {
            "id": witness_id,
            "lang": "en",
            "state": tool.RESTRICTED_WITNESS_STATE,
            "label": "Restricted provenance",
            "acknowledgement": tool.ICEL_EXCERPT_ACKNOWLEDGEMENT,
            "caution": "Not a publication basis.",
            "artifacts": [artifact_id],
        }
        record = {
            "id": artifact_id,
            "rights_status": "restricted",
            "storage": tool.RESTRICTED_ARTIFACT_STORAGE,
            "indexable": False,
        }
        for rights_status in tool.RESTRICTED_ARTIFACT_RIGHTS:
            with self.subTest(rights_status=rights_status):
                restricted = tool.restricted_witness_table(
                    {"restricted_witnesses": [entry]},
                    {artifact_id: record | {"rights_status": rights_status}},
                    "synthetic",
                )
                self.assertEqual(set(restricted), {(witness_id, "en")})

        cases = (
            (entry | {"state": "licensed"}, record, "state = 'rights-restricted'"),
            (entry | {"acknowledgement": "Almost the prescribed notice."}, record,
             "exact prescribed excerpt acknowledgement"),
            (entry, record | {"rights_status": "public-domain"}, "rights_status"),
            (entry, record | {"storage": "tracked"}, "text-free restricted storage"),
            (entry, record | {"path": "payload.tsv"}, "text-free restricted storage"),
            (entry, record | {"indexable": True}, "text-free restricted storage"),
        )
        for bad_entry, bad_record, message in cases:
            with self.subTest(message=message):
                with self.assertRaisesRegex(tool.SourceError, message):
                    tool.restricted_witness_table(
                        {"restricted_witnesses": [bad_entry]},
                        {artifact_id: bad_record},
                        "synthetic",
                    )

        with self.assertRaisesRegex(tool.SourceError, "rights-restricted witness"):
            tool.side_text(
                {
                    "english": {
                        "witness": witness_id,
                        "artifact": artifact_id,
                        "element": "dialogue",
                    }
                },
                "en", {}, restricted, {artifact_id: record},
                "synthetic/dialogue", "synthetic",
            )


class OrdinaryPage(unittest.TestCase):
    """The real day.js, over the real files, under node.

    A stub DOM rather than a browser: what is being held is the join and the
    filtering, which are the parts that can be wrong without failing.
    """

    def setUp(self) -> None:
        if shutil.which("node") is None:
            self.skipTest("node is not installed")
        if not DATA.is_dir():
            self.skipTest("no ordinary layer written")

    def test_the_page_loads_the_shared_seating_before_its_renderer(self) -> None:
        page = DAY_HTML.read_text(encoding="utf-8")
        self.assertNotIn('<script src="day.js"></script>', page)
        self.assertLess(
            page.index('<script src="ordinary-seating.js"></script>'),
            page.index('<script src="reader-optional-runtime.js"></script>'),
        )
        loader = (DAY_HTML.parent / "reader-optional-runtime.js").read_text(encoding="utf-8")
        self.assertIn("new URL('day.js', doc.currentScript.src)", loader)
        self.assertIn("return state.options.ordinary ? loadOrdinary() : Promise.resolve(null);", loader)
        self.assertIn("if (root.TriptychOrdinaryRenderer) resolve(root.TriptychOrdinaryRenderer);", loader)
        self.assertLess(loader.index("script.onload = function ()"),
                        loader.index("doc.head.appendChild(script)"))
        controller = (DAY_HTML.parent / "day-reader.js").read_text(encoding="utf-8")
        ready = controller.index("await window.TriptychReaderOptionalRuntime?.forState(normalized.state);")
        self.assertLess(controller.index("const validation = Contract.validateReaderState(normalized.state);"), ready)
        self.assertLess(ready, controller.index("OrdinaryRenderer = window.TriptychOrdinaryRenderer;", ready))

    def test_definite_omission_dominates_unknown_conditions(self) -> None:
        script = r"""
const S = require('./src/web/browser/liturgy/ordinary-seating.js');
const file = {
  variants: [{group: 'choice', options: [
    {id: 'a', default: true}, {id: 'b', default: false}
  ]}],
  sections: [{key: 'section', elements: [{
    key: 'element', alternatives: [], conditions: [
      {kind: 'include-when-any', predicates: ['unknown-fact']},
      {kind: 'omit-when-option', group: 'choice', options: ['b']}
    ]
  }]}]
};
const definite = S.resolveElements(file, {choice: 'b'}, {});
const unresolved = S.resolveElements(file, {choice: 'a'}, {});
file.sections[0].elements[0].conditions.push(
  {kind: 'include-when-any', predicates: ['known-false']});
const laterFalse = S.resolveElements(
  file, {choice: 'a'}, {'known-false': false});
let conflict = null;
try { S.selectionMap(file, ['a', 'b']); }
catch (error) { conflict = String(error && error.message || error); }
process.stdout.write(JSON.stringify({
  definite, unresolved, laterFalse, conflict,
  adventSunday: S.predicateFacts({
    settled: true, weekday: 'sunday', season: 'advent',
    nature: 'solemnity-or-sunday'
  }),
  feast: S.predicateFacts({
    settled: true, weekday: 'thursday', season: 'ordinary-time', nature: 'feast'
  }),
  unsettled: S.predicateFacts({
    settled: false, weekday: 'sunday', season: 'ordinary-time', nature: 'sunday'
  })
}));
"""
        run = subprocess.run(
            ["node", "-e", script], capture_output=True, text=True,
            cwd=ROOT, check=False,
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        report = json.loads(run.stdout)
        self.assertEqual(report["definite"]["shown"], [])
        self.assertEqual(report["definite"]["unresolved"], [])
        self.assertEqual(report["unresolved"]["shown"], [])
        self.assertEqual(len(report["unresolved"]["unresolved"]), 1)
        self.assertEqual(report["laterFalse"]["shown"], [])
        self.assertEqual(report["laterFalse"]["unresolved"], [])
        self.assertIn("conflicting Ordinary options", report["conflict"])
        # Gospel-book facts remain explicitly unknown without source readings.
        # They must not infer a book from the calendar predicates alone.
        unknown_gospels = {"gospel-book-" + book: None
                           for book in ("matthew", "mark", "luke", "john")}
        self.assertEqual(
            report["adventSunday"],
            unknown_gospels | {
                "sunday-outside-advent-and-lent": False,
                "sunday-or-solemnity": True,
            },
        )
        self.assertEqual(
            report["feast"],
            unknown_gospels | {
                "sunday-outside-advent-and-lent": False,
                "solemnity-or-feast": True,
                "sunday-or-solemnity": False,
            },
        )
        self.assertEqual(report["unsettled"], unknown_gospels)

    def test_reading_first_hierarchy_and_event_sequence(self) -> None:
        """The Instrument keeps identity, reading, and actions in authored order."""
        page = DAY_HTML.read_text(encoding="utf-8")
        identity = page.index('<header class="reader-identity"')
        title = page.index('id="celebration-title"')
        notice = page.index('<p id="coverage-notice"')
        mass = page.index('<main id="reader-document"')
        actions = page.index('<nav class="reader-actions"')
        date_surface = page.index('<dialog id="date-surface"')
        self.assertLess(identity, title)
        self.assertLess(title, notice)
        self.assertLess(notice, mass)
        self.assertLess(mass, actions)
        self.assertLess(actions, date_surface)
        main_opening = page[mass:page.index(">", mass) + 1]
        self.assertIn('tabindex="-1"', main_opening)
        self.assertIn('aria-busy="true"', main_opening)
        notice_opening = page[notice:page.index(">", notice) + 1]
        self.assertIn('role="note"', notice_opening)
        self.assertIn(" hidden", notice_opening)
        self.assertEqual(page.count('data-reader-action="'), 5)
        # Study is a direct mode action; the four dialog actions keep their
        # existing aria-controls/expanded contract below.
        self.assertIn('data-reader-action="study" aria-current="false"', page)
        for action, surface in (
            ("date", "date"),
            ("contents", "contents"),
            ("mode", "mode"),
            ("details", "details"),
        ):
            button = page.index(f'data-reader-action="{action}"')
            button_opening = page[
                page.rfind("<button", 0, button):page.index(">", button) + 1
            ]
            self.assertIn(f'aria-controls="{surface}-surface"', button_opening)
            self.assertIn('aria-expanded="false"', button_opening)
        scripts = [
            '<script src="assembly-model.js"></script>',
            '<script src="ordinary-seating.js"></script>',
            '<script src="reader-optional-runtime.js"></script>',
            '<script src="reader-state.js"></script>',
            '<script src="reader-state-adapters.js"></script>',
            '<script src="reader-shell.js"></script>',
            '<script src="day-reader.js"></script>',
        ]
        positions = [page.index(script) for script in scripts]
        self.assertEqual(positions, sorted(positions))

        report = self.run_harness()
        sequence = report["pentecost_10_sequence"]
        digest = hashlib.sha256(
            json.dumps(sequence, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        ).hexdigest()
        # Re-pinned 2026-10-19 (C2 gaps G5 and G6), diffed against the HEAD
        # ec0816c59 harness: exactly 30 events left Pentecost X and one entered.
        # The 25 Preface rows the 1861 witness prints (eleven Prefaces with
        # their headings and notes) give way to the one typed stand-in
        # praefatio/praefatio-diei, since no formulary, span or default yet
        # appoints that Sunday's Preface; the Sanctus stays. The six conclusio
        # rows of the second-Postcommunion regime and Et famulos are excluded.
        # Every other event, and the common Communicantes and Hanc igitur, is
        # unchanged and in the same order.
        # Re-pinned 2026-10-19 (C2 Preface directions), diffed against the HEAD
        # 799988766 harness, whose digest was the one above: exactly two events
        # left and four entered, all in the Preface. The stand-in
        # praefatio/praefatio-diei and the Sanctus at the common Preface's seat
        # gave way to the 1861 witness's asterisk note, the Trinity Preface
        # heading and Preface, and the Sanctus after a proper Preface, because
        # the Sunday's formulary prints "Praefatio de Ssma Trinitate" (physical
        # PDF p. 471, printed p. 390; RGMR 494 b). Every other event is
        # unchanged and in the same order.
        # Re-pinned 2026-10-19 (C3 Ordinary variables), diffed against the HEAD
        # 839c4b6cd harness: exactly one event entered and none left. The
        # 1962 Canon continues every Communicantes with one shared
        # continuation carrying the clause naming Saint Joseph, so
        # canon/communicantes-continuatio now follows the common form, which
        # is carried as far as its printed junction. Every other event is
        # unchanged and in the same order.
        # Compared with upstream on 2026-11-24. This Sunday gains the priest’s
        # Gospel blessing request (Ordo Missae 1028). The two Requiem Agnus
        # directions and its two dismissal rows do not apply on Pentecost X.
        # Re-pinned 2026-12-23: the Collect is seated after the greeting that
        # introduces it (Ritus servandus V, 1), so the heading of the lessons
        # follows it. Nothing else moves.
        self.assertEqual(len(sequence), 175)
        self.assertEqual(
            digest,
            "ddc00343652668e67674a4ad20ef4ec24c91bb6dc74dd8ec921a156d236bf44b",
        )

        sequence = report["ot_18_sequence"]
        digest = hashlib.sha256(
            json.dumps(sequence, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        ).hexdigest()
        # Checkpoint35/70 adds these six displayed source children; the other
        # three new greeting options are unselected. Every old event remains
        # in its exact former order, including all Proper identities/seats.
        inserted = {
            "ordinary_element:ritus-initiales/signum-crucis",
            "ordinary_element:ritus-initiales/greeting-trinitarian",
            "ordinary_element:ritus-initiales/greeting-response",
            "ordinary_element:ritus-communionis/ecce-agnus",
            "ordinary_element:ritus-communionis/beati-ad-cenam",
            "ordinary_element:ritus-communionis/domine-non-sum-dignus",
        }
        self.assertEqual(set(sequence) & inserted, inserted)
        # 2026-11-12 private-preparation admission (workflows/reviews/
        # missal-english-completion-2026-10-29/postconciliar/
        # 2026-11-12-ordinary-preparation-admission.json): n. 131 becomes a
        # text-free parent with two alternatives; only the default first
        # petition is displayed, directly after its parent. The unselected
        # second alternative adds no event. All 67 old events keep their order.
        preparation = "ordinary_element:ritus-communionis/domine-fili-dei-vivi"
        self.assertEqual(
            sequence[sequence.index("ordinary_element:ritus-communionis/praeparatio-sacerdotis") + 1],
            preparation)
        self.assertNotIn("ordinary_element:ritus-communionis/perceptio-corporis-et-sanguinis",
                         sequence)
        retained = [event for event in sequence
                    if event not in inserted and event != preparation]
        self.assertEqual(len(retained), 67)
        self.assertEqual(hashlib.sha256(json.dumps(
            retained, ensure_ascii=False, separators=(",", ":")
        ).encode("utf-8")).hexdigest(),
            "4f42c01cea0d7a8b0d5eca7d7b56a08ab2fa61dadd9649c9468e1438ae7b6b49")
        self.assertEqual(len(sequence), 74)
        # Re-pinned 2026-12-23, diffed against the de5c44135 engine: exactly
        # three section headings now follow the prayer that closes the section
        # before them (Collect, Prayer over the Offerings, Prayer after
        # Communion). Every other event is unchanged and in the same order.
        for prayer, heading in (("Collect", "liturgia-verbi"),
                                ("Prayer over the Offerings", "prex-eucharistica"),
                                ("Prayer after Communion", "ritus-conclusionis")):
            self.assertEqual(sequence[sequence.index("proper:seated:" + prayer) + 1],
                             "begin_section:" + heading)
        self.assertEqual(
            digest,
            "579cf4d0bced21a791a9d69fb9eb7cbadb2b3460d7610e7580df59a1e2f5cafb",
        )
        self.assertNotIn("ordinary_element:ritus-initiales/greeting-bishop", sequence)
        pc = json.loads((DATA / "postconciliar.json").read_text())
        new_children = {event.removeprefix("ordinary_element:") for event in inserted} | {
            "ritus-initiales/greeting-grace-peace",
            "ritus-initiales/greeting-lord",
            "ritus-initiales/greeting-bishop",
            # The two n. 131 alternatives under the preserved parent key.
            "ritus-communionis/domine-fili-dei-vivi",
            "ritus-communionis/perceptio-corporis-et-sanguinis",
        }
        new_children.update({
            "prex-eucharistica/praefatio-" + preface for preface in (
                "bvm-i", "christ-the-king", "dead-i", "exaltation-cross", "lent-iv", "nativity-i",
                "saint-joseph-commemoration", "saint-joseph-solemnity",
            )
        })
        new_children.update({"ritus-conclusionis/dimissio-" + form
                             for form in ("evangelium", "glorificando", "in-pace")})
        all_keys = {element["key"] for section in pc["sections"]
                    for element in section["elements"]}
        self.assertEqual(len(all_keys), 83)
        self.assertEqual(all_keys & new_children, new_children)
        original_keys = sorted(all_keys - new_children)
        self.assertEqual(len(original_keys), 61)
        self.assertEqual(hashlib.sha256(json.dumps(
            original_keys, separators=(",", ":")
        ).encode("utf-8")).hexdigest(),
            "2c4da6a0867bfcda64e4f0543a2f7f7787b9ee7306dcc603f994cedf2fcd40f3")
        greeting = next(row for row in pc["variants"] if row["group"] == "salutatio-form")
        self.assertEqual([option["id"] for option in greeting["options"]
                          if option["default"]], ["greeting-trinitarian"])
        self.assertFalse(next(option for option in greeting["options"]
                              if option["id"] == "greeting-bishop")["default"])

    def test_ordered_mass_text_contract_for_both_missals(self) -> None:
        """Navigation must not alter the text-bearing event stream.

        The harness freezes the complete DOM-text projection, omitting nodes
        marked presentation-only. Opaque source signs keep their semantic glyph
        and hidden English name in this projection. Separate cue, source-row
        reconstruction and shared copy-owner checks hold those distinct layers.
        """
        report = self.run_harness()
        # Compared with the pinned 7285e3ec9 payloads on 2026-10-01: only
        # c2b1a271b's explicit Psalm numbering/title-unnumbered loci and the
        # collated ot-18 Communion group basis changed. Received prayer text,
        # translations, event order and counts are unchanged.
        # Re-pinned against d3c36e8ea on 2026-10-19 (C4 cue step). Sequences
        # are unchanged; received text changed in exactly three ways: a turn's
        # reviewed printed marker (the 1962 Confiteor, Laus tibi, Suscipiat and
        # Deo gratias rows; the postconciliar Suscipiat response) moved out of
        # the spoken words beside its one structured cue; the `all` Preface
        # dialogue and Pax regained their opening "Priest"; and a final word
        # label is no longer glued to its words ("ResponseAmen." became
        # "Response Amen."), matching every interior label.
        # Re-pinned 2026-10-19 (C2 gap G3): only the Collect, Secret and
        # Postcommunion English absences of Pentecost X changed state, from
        # rights-restricted to unavailable; count and order are unchanged.
        # Re-pinned 2026-10-19 (C2 gaps G5 and G6): the same 30 removals and
        # one typed stand-in as the sequence pin above, diffed against HEAD
        # ec0816c59; every retained event's received text is byte-identical.
        # Re-pinned 2026-10-19 (C2 Preface directions): the same two removals
        # and four additions as the sequence pin above, diffed against HEAD
        # 799988766; every retained event's received text is byte-identical.
        # Re-pinned 2026-10-19 (C3 Ordinary variables), diffed against HEAD
        # 839c4b6cd: the common Communicantes' received text now ends at its
        # printed junction, and one event entered after it, the continuation,
        # whose English is the typed absence
        # communicantes-continuation-english-lacks-1962-clause. Every other
        # event's received text is byte-identical.
        # Re-pinned 2026-10-19 (C4 step 2), diffed against HEAD 1107fdc1a: the
        # sequence is unchanged and exactly 15 events' received text changed,
        # each identical once cue labels, printed P./R. and whitespace are set
        # aside: the ten divided dialogue blocks (their word labels and printed
        # letters became one presentation-only cue per turn row) and five
        # headings that lost a reviewed printed cue (Dominus vobiscum before
        # the Gospel and the Offertory, Laus tibi, Suscipiat, and Per omnia
        # before the Pax).
        # Re-pinned 2026-10-20 (C4 G15): both streams keep their
        # liturgical words and order; typed absence prose now uses the
        # source-owned reader labels instead of storage keys.
        # Re-pinned 2026-10-20 (C4 Adjutorium): one 1962 element's received
        # cue words become the two structured turns established by n. 1016;
        # its 1861 spoken words and semantic event position are unchanged.
        # Re-pinned 2026-10-20 (C4 complete source-turn batch): source-owned
        # child rows replace interior speaker labels with presentation-only
        # cues. Kyrie translation glosses remain exact, named nonspoken notes.
        # Every source word and semantic event position is unchanged.
        # Replayed 2026-10-25: clean 6a1fe6e33 and the current frozen reader
        # produce identical complete 178/67 arrays. These pins include the
        # existing source-qualified R./V. presentation; its hidden role label
        # also enters this DOM-text projection. Copy is checked independently.
        # Re-pinned 2026-10-29 against 6aeb96a392: both old text pins replay
        # exactly, and all 178/67 semantic event positions remain unchanged.
        # Only 1962 event 109 gains the separately attributed Joseph study
        # rendering and its concise reading note. Eighteen exercised
        # postconciliar events gain literal 1861 English with visible historical
        # reading notes; no other event's DOM-text projection changes.
        # Replayed both prior text pins exactly from the sealed20/61 data
        # plus6aeb96a392 Proper inputs under this harness. At35/70 the Roman
        # stream changes only its complete source-owned Trinity Preface (98).
        # PC retains all67 old event IDs and inserts six source children:
        # Signum, greeting/response and three Communion invitations. Changed
        # retained bodies are the documented structural greeting/invitation
        # parents, source-qualified Kyrie/CommonCommunicantes/Supplices/peace
        # prayer/Offerte/fullLasanceAgnus, the Introit's structural notice, and
        # the two Proper orations' study-source labels. No other row changes.
        expected = {
            # The 1962 Missal p. 389 (artifact p. 470, n. 1532) specifies
            # Psalm 54:17-18, 20, 23 and 54:2 for this Introit. The held
            # 4b0d33fb baseline reproduces the old pin; only event 26's
            # citation bounds change. All 178 event positions, body words,
            # translation fields and the postconciliar stream stay identical.
            # Re-pinned 2026-11-14: only row 97 changes. The Trinity Preface
            # heading is now the 1962 Missal's own (study English of the
            # qualified Latin), its rubric set beneath the title, with its
            # source note and the qualified notice; all 178 positions hold.
            # The 175-event source comparison above also adds the historical
            # incense rubric's Requiem qualification and English attribution.
            # The current witnesses changed only the Sanctus, Communicantes and final dismissal rows.
            "pentecost_10_text": (
                175,
                "1111b5fc68efb9c88c61a17aefbad949b1f6dbed580b751009784fd9f074aecc",
            ),
            # Re-pinned 2026-10-19 (C4 step 2), diffed against HEAD 1107fdc1a:
            # the sequence is unchanged and only the Preface dialogue and the
            # Pax changed, by losing their "Priest"/"Response" word labels now
            # that each turn row carries one presentation-only cue.
            # Re-pinned 2026-10-20 (C4 doxology): only the doxology's
            # stored P./R. letters become independently checked speaker cues.
            # Three source fragments remain two target speaker spans inside
            # one unchanged event; all source words and event order survive.
            # Re-pinned 2026-10-21 against 1498adefe: exactly two of 67
            # events change, only in citation apparatus. The Entrance Antiphon
            # now carries source-checked Vulgate Psalm 69 / Hebrew Psalm 70;
            # the Communion alternative honors John 6's existing unrecorded
            # Hebrew-addressing stance through the shared citation owner.
            # All event positions and every non-citation field are unchanged.
            # Re-pinned 2026-11-13, diffed row by row against origin/main
            # d191a5e30d: one event enters (the selected n. 131 petition,
            # 2026-11-12-ordinary-preparation-admission.json) and its parent
            # becomes a text-free rubric without the old incipit; the seated
            # Collect gains its reviewed study Latin and English
            # (missal-reader-resume-2026-11-12/postconciliar-ten); and thirteen
            # typed not-a-text structural rows drop their redundant "Not
            # shown" notices, the contract tools/tests/
            # ordinary_structural_absence.mjs holds. No other row changes.
            # Re-pinned 2026-11-14: rows 33 and 70 (Prayer over the Offerings,
            # Prayer after Communion) carry the Latin the public-domain witness
            # campaign admitted; their English and every other row hold.
            # The English source consultation for Eucharistic Prayer I is the
            # only addition to the upstream DOM text at these 74 positions.
            # At row 72 the first ordinary dismissal now carries its historical
            # wording and a link to the published English. Its position holds.
            # Re-pinned 2026-12-23 with the sequence above: the same 74 rows,
            # byte for byte, with three section headings after the prayer that
            # closes the section before them.
            "ot_18_text": (
                74,
                "e403cd7e569a0eb2a9786162151464d703e39712977309f37fb167cd4af44535",
            ),
        }
        for key, (count, wanted_digest) in expected.items():
            rows = report[key]
            digest = hashlib.sha256(
                json.dumps(rows, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
            ).hexdigest()
            self.assertEqual(len(rows), count, key)
            self.assertEqual(digest, wanted_digest, key)

    def test_explicit_source_paths_are_prepared_before_ordinary_seating(self) -> None:
        report = self.run_harness()["source_path_controls"]
        self.assertEqual(report["principal"], {
            "main/easter-day-second-reading": {"state": "selected", "option": "colossians-3"},
            "main/easter-day-gospel": {"state": "selected", "option": "john-20"},
        })
        self.assertEqual(report["primary_names"].count("Second Reading"), 1)
        self.assertEqual(report["primary_names"].count("Gospel"), 1)
        self.assertEqual(report["vigil_material"], {"family": "cycles", "cycle": "A"})
        for key, reason in {
            "raw": "source path membership must be prepared",
            "missing": "fixture requires explicit resolved source appointments",
            "mixed": "mix incompatible correlated source paths",
            "unknown_evening": "source-condition-unresolved",
            "wrong_cycle": "source-path-inapplicable",
        }.items():
            self.assertIn(reason, report["refused"][key], key)

    def test_the_page_states_what_it_withholds(self) -> None:
        report = self.run_harness()
        self.assertNotIn("Lord, have mercy.", report["kyrie"])
        self.assertIn("Sixfold Triptych study arrangement", report["kyrie"])
        self.assertIn("not a verbatim 1861 Mass body or approved Missal English", report["kyrie"])
        self.assertEqual(report["kyrie"].count("Lord, have mercy upon us."), 4)
        self.assertEqual(report["kyrie"].count("Christ, have mercy upon us."), 2)
        self.assertNotIn("Not shown: its English.", report["kyrie"])
        turns = report["kyrie_greek"]["rendered_turns"]
        self.assertEqual([row["dialogue_role"] for row in turns], ["versicle", "response"] * 3)
        self.assertEqual([[cue["mark"] for cue in row["cues"]] for row in turns],
                         [["℣"], ["℟"]] * 3)
        self.assertTrue(all(row["speaker"] is None for row in turns))
        # Newly held study material does not clear the still-withheld memorial
        # acclamation or disclose restricted attribution through the renderer.
        self.assertIn("Not shown: its English.", report["withheld_memorial"])
        self.assertIn("Approved English text is not published here", report["withheld_memorial"])
        self.assertNotIn(ICEL_SOURCE_ID, report["withheld_memorial"])
        self.assertNotIn(ICEL_ACKNOWLEDGEMENT, report["withheld_memorial"])
        self.assertNotIn(ICEL_SOURCE_ID, report["kyrie"])
        self.assertNotIn(ICEL_ACKNOWLEDGEMENT, report["kyrie"])
        self.assertIn("Wherefore, we humbly pray and beseech Thee", report["te_igitur_1962"])
        self.assertNotIn("used by permission", report["te_igitur_1962"])

    def test_the_propers_are_read_in_the_order_the_mass_is_said(self) -> None:
        """The whole point of the frame, over the real Easter Sunday formulary.

        Not a spot check of two placements: the full reading order, so that a
        seat moved to a plausible neighbour fails here rather than serving a
        Mass whose parts are all present and in the wrong order.
        """
        report = self.run_harness()
        self.assertEqual(report["easter_1962"], [
            "Introit",
            "praeparatio/kyrie-eleison",
            "praeparatio/gloria-in-excelsis",
            "Collect",
            "Epistle",
            "Gradual", "Alleluia", "Sequence",
            "Gospel",
            "oblatio/credo-in-unum-deum",
            "Offertory",
            "Secret",
            # Easter Sunday's formulary prints the Paschal Preface (2026-10-19),
            # so the Sanctus is seated after that proper Preface
            # (praefatio/sanctus-post-praefationem, not a mark this list
            # tracks) and not at the common Preface's place.
            "canon/te-igitur",
            "canon/forma-corporis",
            "canon/forma-sanguinis",
            "communio/pater-noster",
            "communio/agnus-dei",
            "Communion",
            "Postcommunion",
            "conclusio/dominus-vobiscum-ite-missa-est",
        ])
        self.assertEqual(
            report["event_kinds"], ["begin_section", "ordinary_element", "proper"]
        )

    def test_stable_forms_are_seated_without_combining_their_propers(self) -> None:
        """Christmas's four authored forms remain four distinct Masses.

        Form identity supersedes the historical flattened projection: the
        seating engine receives exactly one form and must neither manufacture
        a composite frame nor discard a source row from that form.
        """
        report = self.run_harness()
        self.assertEqual(
            report["nativity_forms"],
            [
                {"id": "vigil", "broke": False, "seated": 11,
                 "before": 0, "after": 0, "total": 11},
                {"id": "night", "broke": False, "seated": 11,
                 "before": 0, "after": 0, "total": 11},
                {"id": "dawn", "broke": False, "seated": 10,
                 "before": 0, "after": 0, "total": 10},
                {"id": "day", "broke": False, "seated": 11,
                 "before": 0, "after": 0, "total": 11},
            ],
        )

    def test_an_outside_layer_element_still_holds_the_place_of_its_proper(self) -> None:
        """Absence does not forfeit a seat.

        The invariant Ordinary has a seat for the postconciliar Collect, but the
        variable prayer itself belongs to the Propers layer. The day's Collect
        is still set down immediately after that seat, so a reader sees the
        boundary between layers at the moment the prayer falls due.
        """
        report = self.run_harness()
        self.assertEqual(report["postconciliar_collect"],
                         ["ritus-initiales/collecta", "Collect"])

    def test_partial_language_coverage_keeps_source_qualification_and_gaps(self) -> None:
        """Partial language coverage stays visible and never becomes fallback.

        The 83-element Ordinary holds 50 English and 47 Latin-side readings.
        The remaining sides keep their typed source limits. Its older Our Father preserves its
        source-only extent. Neither frame silently falls back to another side.
        """
        report = self.run_harness()
        self.assertEqual(
            [one["lang"] for one in report["languages"]["postconciliar"]], ["en", "la", "es"])
        # 2026-11-12 private-preparation admission: n. 131 splits into a
        # text-free parent and two alternatives, and only the first carries
        # historical Latin and English (one more held side in each language).
        # 2026-11-14: the paschal dismissal, Lava me, Fraction and Perceptio.
        self.assertEqual(
            [one["held"] for one in report["languages"]["postconciliar"]], [50, 47, 46])
        # 2026-11-12 Roman Ordinary admissions: the source-appointed prayer
        # over the people adds one cue element held in both languages, and
        # four complete historical Prefaces plus the final blessing gain
        # Latin (missal-reader-resume-2026-11-12/ordinary-latin/admission.json).
        # 2026-11-14: the 1962 Missal's own rubrics and Preface headings
        # (qualified basis) give 52 more elements Latin.
        self.assertEqual(
            [one["held"] for one in report["languages"]["roman-1962"]], [201, 188, 172])
        self.assertEqual([one["elements"] for one in
                          report["languages"]["postconciliar"]], [83, 83, 83])
        # Chrism supplies one newly held side in each language. The two scoped
        # Joseph English offers occupy one counted element, not two elements.
        elements = report["languages"]["roman-1962"][1]["elements"]
        self.assertEqual(elements - 188, 16)

        pater = report["kyrie_in_each"]
        self.assertIn("Padre nuestro, que estás en los cielos", pater["es"])
        self.assertIn("Sin aprobación litúrgica", pater["es"])
        self.assertNotIn("Our Father, who art in heaven", pater["es"])
        self.assertIn("Our Father, who art in heaven", pater["en"])
        self.assertIn("Historical English (Cummiskey, 1861)", pater["en"])
        self.assertIn("SOURCE-ONLY DIVISION AND ENDING", pater["en"])
        self.assertIn("additional priest Amen", pater["en"])
        self.assertNotIn("Not shown: its English.", pater["en"])
        self.assertNotIn("Approved English text is not published here", pater["en"])
        self.assertIn("Pater noster, qui es in cœlis", pater["la"])
        self.assertNotIn("Not shown: its Latin.", pater["la"])

        greeting = report["greeting_in_each"]
        self.assertNotIn("The grace of our Lord Jesus Christ", greeting["en"])
        # A typed not-a-text structural parent has no missing words, so it
        # prints its name and incipit and no gap notice in either language
        # (tools/tests/ordinary_structural_absence.mjs owns the guards that
        # keep real and malformed gaps visible).
        for lang in ("en", "la"):
            self.assertTrue(greeting[lang].startswith("The Greeting"), lang)
            self.assertNotIn("Not shown:", greeting[lang])
            self.assertNotIn("The grace of our Lord Jesus Christ", greeting[lang])
        # Words now belong to independently sourced greeting/response children;
        # the preserved parent cannot copy a child or fall back across languages.
        self.assertIn("ordinary_element:ritus-initiales/greeting-trinitarian",
                      report["ot_18_sequence"])
        self.assertIn("ordinary_element:ritus-initiales/greeting-response",
                      report["ot_18_sequence"])

        # Held: the facing column was read, so the Latin stands in its own right
        # and no reason is offered for a silence there is not.
        canon = report["te_igitur_in_each"]
        self.assertIn("Wherefore, we humbly pray and beseech Thee", canon["en"])
        self.assertNotIn("Wherefore, we humbly pray and beseech Thee", canon["la"])
        self.assertIn("TE igitur, clementissime Pater", canon["la"])
        self.assertNotIn("Not shown: its Latin.", canon["la"])
        self.assertNotIn("The 1861 witness prints this block only in English", canon["la"])

        # Accendat's independently checked Mame Latin is now held. This does
        # not turn the old Cummiskey column into a witness for those words.
        accendat = report["accendat_in_each"]
        self.assertIn("May the Lord enkindle", accendat["en"])
        self.assertNotIn("May the Lord enkindle", accendat["la"])
        self.assertNotIn("Not shown: its Latin.", accendat["la"])
        self.assertIn("Accéndat in nobis", accendat["la"])
        self.assertNotIn("The 1861 witness prints this block only in English", accendat["la"])
        self.assertNotIn("editio-typica", accendat["la"])

    def test_the_reason_is_stated_once_and_referred_to_after_that(self) -> None:
        """State every absence reason once and refer to it from affected rows.

        New source bodies keep the older witness's own findings. Three English
        blocks lacking Latin and sixty-three English apparatus rows remain
        typed; six appointment stand-ins are model gaps. Held bodies cannot
        retain the absence they fill: since the 2026-11-12 Roman Ordinary Latin
        admission (missal-reader-resume-2026-11-12/ordinary-latin/
        admission.json) the four Preface gaps and the final blessing's English-
        only block hold Latin, and the frame's 201st element is the
        source-appointed prayer-over-the-people cue, held in both languages.
        Since 2026-11-14 the 1962 Missal's own rubrics and Preface headings
        (qualified basis) give Latin to the three English-only blocks and all
        but one own-English row; thirteen rows are the lay missal's apparatus.
        """
        report = self.run_harness()
        preamble = report["preamble_1962"]
        self.assertIn("The 1861 witness prints this block only in English — 0 of 204 elements", preamble)
        self.assertIn("This older oration is outside the 1962 Ordinary — 0 of 204 elements", preamble)
        self.assertIn("The 1861 lay witness supplies its own English heading or rubric — 0 of 204 elements",
                      preamble)
        self.assertIn("The 1861 lay missal's own apparatus; the Missal prints no Latin here — "
                      "13 of 204 elements", preamble)
        self.assertIn("This day’s Ordinary appointment is not established — 6 of 204 elements", preamble)
        self.assertIn("The appointed proper Canon form is not held here — 0 of 204 elements", preamble)
        self.assertIn("Held English differs from this proper Communicantes — 0 of 204 elements", preamble)
        self.assertIn(
            "The historical English lacks the 1962 Saint Joseph clause — 0 of 204 elements", preamble)
        self.assertIn("An exact source for this Preface is not joined in this language — 0 of 204 elements", preamble)
        self.assertNotIn("of 200 elements", preamble)
        self.assertNotIn("undefined", preamble)
        self.assertNotIn("The 1861 witness prints this block only in English", report["accendat_in_each"]["la"])
        self.assertNotIn("The 1861 witness prints this block only in English", report["te_igitur_in_each"]["la"])

    def test_the_speaker_is_named_and_a_name_is_not_a_mark(self) -> None:
        """Who is speaking, in words, and never a ℣ standing over a response.

        SUPERSEDES a ruling of this same test, 2026-08-01. It formerly held that
        the Ordinary set ℟ for the book's "R.". The maintainer's complaint was
        that the priest's and the server's parts could not be told apart and
        that the ℣/℟ letters were doing that job badly; the proposed fix, to set
        the book's "P." as ℣, would have introduced an error, and the evidence
        is in the book's own rows:

            priest   P. I confess to Almighty God, &c.
            server   R. May Almighty God be merciful to thee…
            server   R. I confess to Almighty God…
            priest   P. May Almighty God be merciful unto you…

        "P." marks the PRIEST and "R." marks a RESPONSE — two axes, printed in
        one column. In the fourth row the priest's line IS the response, so a ℣
        there would say "versicle" over a response. And in two rubric elements
        "P." is not a speaker mark at all but an abbreviation inside running
        text. So each is now set as the word it abbreviates.

        The marks are not merely dropped, which is the part that is easy to get
        wrong: 28 of the 39 marked elements hold a two-party dialogue inside ONE
        element, whose `speaker` field names the first line only. A leading mark
        is redundant with the speaker and goes; an INTERIOR mark is the only
        record that the speaker changed, and stays.

        Both halves of the original ruling that still hold are kept: the initial
        that is not a mark, and ℣/℟ outside the Ordinary, where `versicled` is
        untouched and the propers still use them.
        """
        report = self.run_harness()
        held = report["versicles_1861"]
        self.assertIn("Priest", held, "the speaker is named, not lettered")
        self.assertIn("Response", held)
        self.assertNotIn("R. And with thy spirit", held,
                         "the raw mark is never left in the reading face")
        self.assertNotIn("℣", held, "a versicle mark must never stand over a response")
        # The leading mark repeats the element's own speaker and is dropped;
        # what follows it is the words, not another tag.
        self.assertNotIn("Priest Priest", held)

        raw = report["raw_vr"]
        self.assertEqual(raw["source"], "V. Literal call. R. Literal response.")
        self.assertEqual(raw["received"],
                         "℣Versicle. Literal call. ℟Response. Literal response.",
                         "the raw Ordinary rendering retains every literal word")
        self.assertEqual(raw["turns"], [], "opaque text is never split into turns")
        self.assertEqual(raw["role_marks"], [
            {"glyphs": ["℣"], "hidden": ["true"], "labels": ["Versicle."], "languages": ["en"]},
            {"glyphs": ["℟"], "hidden": ["true"], "labels": ["Response."], "languages": ["en"]},
        ])
        self.assertEqual(raw["vr_marks"], 2, "literal V./R. retain their own signs")
        self.assertEqual(raw["cues"], ["P"], "priest is a speaker, not a versicle")
        self.assertEqual(report["role_copy"], {
            "prevented": True, "writes": [["text/plain", "℣ Literal call.\n℟ Literal response."]],
        }, "the shared copy owner keeps glyphs and words, without hidden labels")

    def test_explicit_turns_keep_role_speaker_accessibility_and_language_apart(self) -> None:
        """Structured turns are lossless presentation inside one element.

        The crossed server-versicle and priest-response rows prove the visible
        glyph comes only from the explicit dialogue role. Speaker-only rows
        prove a priest does not imply a versicle. Presentation cues have one
        accessible English name, are absent from the received text, and turn
        rows acquire neither event IDs nor semantic destinations.
        """
        report = self.run_harness()
        english = report["structured_english"]
        self.assertEqual(english["dialogue_count"], 1)
        self.assertEqual(
            english["received"],
            "Server call.Priest response.Priest part.Server part.Bow.",
        )
        self.assertEqual(
            english["turns"],
            [
                {
                    "speaker": "server", "dialogue_role": "versicle",
                    "action": None, "printed_marker": None,
                    "id": None, "semantic_id": None,
                    "labels": ["Versicle — Server"], "cue_langs": ["en"],
                    "cues": [{"mark": "℣", "aria_hidden": "true"}],
                    "texts": [{"lang": "en", "text": "Server call."}],
                    "received": "Server call.",
                },
                {
                    "speaker": "priest", "dialogue_role": "response",
                    "action": None, "printed_marker": None,
                    "id": None, "semantic_id": None,
                    "labels": ["Response — Priest"], "cue_langs": ["en"],
                    "cues": [{"mark": "℟", "aria_hidden": "true"}],
                    "texts": [{"lang": "en", "text": "Priest response."}],
                    "received": "Priest response.",
                },
                {
                    "speaker": "priest", "dialogue_role": None,
                    "action": None, "printed_marker": None,
                    "id": None, "semantic_id": None,
                    "labels": ["Priest"], "cue_langs": ["en"],
                    "cues": [{"mark": "P", "aria_hidden": "true"}],
                    "texts": [{"lang": "en", "text": "Priest part."}],
                    "received": "Priest part.",
                },
                {
                    "speaker": "server", "dialogue_role": None,
                    "action": None, "printed_marker": None,
                    "id": None, "semantic_id": None,
                    "labels": ["Server"], "cue_langs": ["en"],
                    "cues": [{"mark": "S", "aria_hidden": "true"}],
                    "texts": [{"lang": "en", "text": "Server part."}],
                    "received": "Server part.",
                },
                {
                    "speaker": None, "dialogue_role": None,
                    "action": "true", "printed_marker": None,
                    "id": None, "semantic_id": None,
                    "labels": [], "cue_langs": [], "cues": [],
                    "texts": [{"lang": "en", "text": "Bow."}],
                    "received": "Bow.",
                },
            ],
        )

        latin = report["structured_latin"]
        self.assertEqual(latin["dialogue_count"], 1)
        self.assertEqual(latin["received"], "Versus.Responsum.")
        self.assertEqual(
            [row["texts"] for row in latin["turns"]],
            [
                [{"lang": "la", "text": "Versus."}],
                [{"lang": "la", "text": "Responsum."}],
            ],
        )
        self.assertEqual([row["received"] for row in latin["turns"]],
                         ["Versus.", "Responsum."])
        self.assertNotEqual(len(english["turns"]), len(latin["turns"]),
                            "one language's turns must not leak into the other")

        real = report["real_orate_latin"]
        self.assertEqual(real["dialogue_count"], 1)
        self.assertEqual(
            [row["text"] for row in real["source_turns"]],
            real["source_text"].split("\n"),
        )
        # The generated row keeps the printed `R.`; the reader sets the
        # speaker's one cue and the spoken words, and records the separated
        # marker. Speakers only since 2026-10-19 (C4): the 2002 Ordo n. 29
        # prints no versicle or response mark, so no target role is inferred.
        # The antecedent's separately checked printed R. retains its sign.
        self.assertEqual(
            [
                (row["printed_marker"] or "") + (" " if row["printed_marker"] else "")
                + row["texts"][0]["text"]
                for row in real["rendered_turns"]
            ],
            [row["text"] for row in real["source_turns"]],
        )
        self.assertEqual(
            [row["printed_marker"] for row in real["rendered_turns"]], [None, "R."]
        )
        self.assertEqual(
            [
                (row["speaker"], row["dialogue_role"], row["labels"], row["cues"])
                for row in real["rendered_turns"]
            ],
            [
                (
                    "priest", None, ["Priest"],
                    [{"mark": "P", "aria_hidden": "true"}],
                ),
                (
                    "all", None, ["Response — All"],
                    [{"mark": "℟", "aria_hidden": "true"}],
                ),
            ],
        )
        self.assertTrue(real["rendered_turns"][1]["received"].startswith("Suscipiat"))
        self.assertTrue(all(
            row["id"] is None and row["semantic_id"] is None
            for row in real["rendered_turns"]
        ))

        # A declared marker steps aside only for a structured cue that fits it.
        marked = report["marked_synthetic"]
        self.assertEqual(
            [
                (row["printed_marker"], [cue["mark"] for cue in row["cues"]],
                 row["texts"][0]["text"])
                for row in marked["turns"]
            ],
            [
                ("R.", ["℟"], "Cued answer."),
                ("R.", ["℟"], "Uncued answer."),
                (None, ["P"], "P. Misdeclared row."),
            ],
        )
        self.assertEqual([row["labels"] for row in marked["turns"]],
                         [["Response — Server"], ["Response"], ["Priest"]])
        self.assertEqual([row["dialogue_role"] for row in marked["turns"]], [None] * 3,
                         "a printed sign never assigns a target dialogue role")
        self.assertEqual(english["copy"], {"prevented": False, "writes": []},
                         "the shared copy owner leaves Ordinary rows to native selection")

    def test_each_verified_turn_sets_exactly_one_visible_cue(self) -> None:
        """Confiteor, Suscipiat and Orate fratres: one cue, one label per turn.

        Before 2026-10-19 the 1962 Confiteor set a gutter P beside the printed
        "P.", the server's rows S beside "R.", and Orate fratres needed an
        event-specific stylesheet rule to hide its generated response glyph.
        The reviewed `printed_marker` now separates the book's letter, so the
        common representation alone yields one visible cue per turn. Its one
        accessible label is English; the spoken words keep the row's language.
        """
        report = self.run_harness()
        dialogues = report["real_dialogues"]
        self.assertEqual(len(dialogues), 72)
        priest_server = [("P", "Priest", "P."), ("℟", "Response — Server", "R.")]
        versicle_response = [("℣", "Versicle — Priest", "P."), ("℟", "Response — Server", "R.")]
        expected_cues = {
            # 2026-11-12 ordinary-eight: the 1962 Latin of this prayer and of
            # the Indulgentiam is the Mame 1922 source's own priest row, which
            # prints no P.; its separately printed R. Amen supplies no server
            # (workflows/reviews/missal-reader-resume-2026-11-12/ordinary-eight/
            # parser-review.json new_source_turns). Only the Latin keys use
            # these two rows; the 1962 English derives from its own source turns.
            "praeparatio/confiteor-sacerdotis": [("P", "Priest", None)],
            "praeparatio/confiteor-ministrorum": [("℟", "Response — Server", "R.")],
            "oblatio/suscipiat-dominus": [("S", "Server", None)],
            # Speakers only since 2026-10-19 (C4): n. 29 of the 2002 Ordo
            # prints no versicle or response mark; the antecedent's printed
            # R. retains its sign without assigning a target dialogue role.
            "praeparatio-donorum/orate-fratres": [
                ("P", "Priest", None),
                ("℟", "Response — All", "R."),
            ],
            # C4 step 2 (2026-10-19). The antiphon's Ant./Anth. is a label and
            # stays in the words; the Judica verses carry speakers only, as the
            # 1962 prints S./M. there; ℣/℟ only where the 1962 prints them.
            "praeparatio/introibo-ad-altare-dei": [("P", "Priest", None), ("℟", "Response — Server", "R.")],
            "praeparatio/judica-me-deus": [("P", "Priest", None), ("℟", "Response — Server", "R.")],
            "praeparatio/emitte-lucem-tuam": priest_server,
            "praeparatio/confitebor-tibi-in-cithara": priest_server,
            "praeparatio/gloria-patri": priest_server,
            "praeparatio/introibo-ad-altare-dei-repetitio": [
                ("P", "Priest", "P."), ("℟", "Response — Server", "R."),
            ],
            "praeparatio/adjutorium-nostrum": versicle_response,
            'praeparatio/deus-tu-conversus': [('℣', 'Versicle — Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'praeparatio/ostende-nobis': [('℣', 'Versicle — Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'praeparatio/domine-exaudi': [('℣', 'Versicle — Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'praeparatio/dominus-vobiscum': [('℣', 'Versicle — Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'praeparatio/misereatur-tui': [('℟', 'Response — Server', 'R.'), ('P', 'Priest', 'P.')],
            'praeparatio/misereatur-vestri': [('P', 'Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'praeparatio/indulgentiam': [('P', 'Priest', None), ('℟', 'Response', 'R.')],
            'praeparatio/kyrie-eleison': [('P', 'Priest', 'P.'), ('℟', 'Response — Server', 'R.'), ('P', 'Priest', 'P.')],
            'praeparatio/christe-eleison': [('℟', 'Response — Server', 'R.'), ('P', 'Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'praeparatio/kyrie-eleison-repetitio': [('P', 'Priest', 'P.'), ('℟', 'Response — Server', 'R.'), ('P', 'Priest', 'P.')],
            'praeparatio/dominus-vobiscum-post-gloriam': [('℣', 'Versicle — Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'oblatio/dominus-vobiscum-ante-evangelium': [('℣', 'Versicle — Priest', 'P.'), ('℟', 'Response — Server', 'R.'), ('P', 'Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'oblatio/dominus-vobiscum-ante-offertorium': [('℣', 'Versicle — Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'conclusio/dominus-vobiscum-ante-postcommunionem': [('P', 'Priest', None), ('℟', 'Response — Server', 'R.'), ('P', 'Priest', None)],
            'canon/per-omnia-saecula': [('P', 'Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'communio/pater-noster': [('P', 'Priest', None), ('℟', 'Response — Server', 'R.'), ('P', 'Priest', 'P.')],
            'communio/per-omnia-saecula-post-libera-nos': [('P', 'Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'conclusio/requiescant-in-pace': [('℣', 'Versicle — Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            'conclusio/initium-sancti-evangelii': [('℣', 'Versicle — Priest', 'P.'), ('℟', 'Response — Server', 'R.'), ('P', 'Priest', 'P.'), ('℟', 'Response — Server', 'R.')],
            "oblatio/per-omnia-saecula": versicle_response,
            "oblatio/sursum-corda": versicle_response * 3,
            "communio/pax-domini": [("P", "Priest", "P."), ("℟", "Response — Server", "R.")],
            "conclusio/dominus-vobiscum-ite-missa-est": [
                ("℣", "Versicle — Priest", None), ("℟", "Response — Server", "R."),
                ("P", "Priest", None), ("℟", "Response — Server", "R."),
            ],
            "conclusio/deo-gratias": [("℟", "Response — Server", "R.")],
            "prex-eucharistica/praefationis-dialogus": [
                ("℣", "Versicle — Priest", "P."), ("℟", "Response — All", "R."),
            ] * 3,
            "ritus-communionis/pax-domini": [("P", "Priest", "P."), ("℟", "Response — All", "R.")],
            "prex-eucharistica/doxologia": [
                ("P", "Priest", None), ("P", "Priest", "P."), ("℟", "Response — All", "R."),
            ],
        }
        antiphon = dialogues["roman-1962 praeparatio/introibo-ad-altare-dei la"]
        self.assertTrue(antiphon["rendered_turns"][0]["texts"][0]["text"].startswith("Ant. "))
        antiphon = dialogues["roman-1962 praeparatio/introibo-ad-altare-dei en"]
        self.assertTrue(antiphon["rendered_turns"][0]["texts"][0]["text"].startswith("I will go in"))
        for name, dialogue in dialogues.items():
            calendar, key, lang = name.split(" ")
            rows = [row for row in dialogue["rendered_turns"] if row.get("gloss") != "true"]
            spoken_source = [turn for turn in dialogue["source_turns"] if turn.get("gloss") is not True]
            wanted = expected_cues[key]
            if calendar == "roman-1962" and lang == "en":
                # The new witness supplies its own actors and roles. An
                # unassigned printed R. keeps its sign without inheriting
                # the old Server or manufacturing a target dialogue role.
                speakers = {"priest": ("P", "Priest"), "server": ("S", "Server"),
                            "all": ("All", "All")}
                roles = {"versicle": ("℣", "Versicle"), "response": ("℟", "Response")}
                wanted = []
                for source in spoken_source:
                    speaker = speakers.get(source["speaker"])
                    marker = source.get("printed_marker")
                    checked_sign = marker in {"V.", "R."} and source["text"].startswith(marker + " ")
                    role = roles.get(source["dialogue_role"]) or (
                        roles["versicle" if marker == "V." else "response"] if checked_sign else None)
                    mark = role[0] if role else speaker[0] if speaker else None
                    label = (role[1] + (" — " + speaker[1] if speaker else "")
                             if role else speaker[1] if speaker else None)
                    wanted.append((mark, label, source["printed_marker"] if mark else None))
            with self.subTest(dialogue=name):
                self.assertEqual(
                    [
                        (
                            row["cues"][0]["mark"] if row["cues"] else None,
                            row["labels"][0] if row["labels"] else None,
                            row["printed_marker"],
                        )
                        for row in rows
                    ],
                    wanted,
                )
                self.assertEqual(len(rows), len(spoken_source))
                for row, source in zip(rows, spoken_source):
                    marker = source.get("printed_marker")
                    checked_sign = marker in {"V.", "R."} and source["text"].startswith(marker + " ")
                    cued = bool(source["speaker"] or source["dialogue_role"] or checked_sign)
                    self.assertEqual(len(row["cues"]), int(cued),
                                     "one cue for a known actor, role or checked printed sign")
                    self.assertEqual(row["speaker"], source["speaker"])
                    self.assertEqual(row["dialogue_role"], source["dialogue_role"],
                                     "a source sign adds no target role or actor")
                    if cued:
                        self.assertEqual(row["cues"][0]["aria_hidden"], "true")
                    self.assertEqual(len(row["labels"]), int(cued), "one accessible label per cue")
                    self.assertEqual(row["cue_langs"], ["en"] if cued else [],
                                     "cue names retain their own English language")
                    self.assertEqual(row["texts"][0]["lang"], lang)
                    body = row["texts"][0]["text"]
                    # No printed cue letter survives in the spoken words, and
                    # the source row is recovered exactly from marker + body.
                    if cued:
                        self.assertNotRegex(body, r"^(?:[PRVS]\.|[℣℟])")
                    marker = row["printed_marker"]
                    self.assertEqual(
                        (marker + " " if marker and cued else "") + body, source["text"]
                    )
                    self.assertEqual(row["received"], body)

    def test_opaque_all_dialogue_keeps_its_opening_attribution(self) -> None:
        """An `all` element announces no opening speaker, so its P. survives.

        Regression for the recovery probe of 2026-10-19: the postconciliar
        Preface dialogue and Pax Domini suppressed the `all` opening cue and
        also removed the leading source P., so their first line had no
        attribution at all. The last word label is also kept apart from its
        words, as every interior label already was.
        """
        report = self.run_harness()
        opaque = report["opaque_all"]
        preface = opaque["preface"]
        self.assertEqual(preface["speaker"], "all")
        self.assertTrue(preface["source"].startswith("P. Dominus vobiscum."))
        self.assertEqual(preface["opening_cues"], 0)
        self.assertEqual(
            preface["received"],
            "Priest Dominus vobiscum. ℟Response. Et cum spiritu tuo. "
            "Priest Sursum corda. ℟Response. Habemus ad Dominum. "
            "Priest Gratias agamus Domino Deo nostro. ℟Response. Dignum et justum est.",
        )
        self.assertEqual(preface["tags"], ["Priest"] * 3)
        self.assertEqual(preface["role_marks"], [
            {"glyphs": ["℟"], "hidden": ["true"], "labels": ["Response."], "languages": ["en"]},
        ] * 3)
        # English word labels inside Latin words carry their own language.
        self.assertEqual(preface["body_lang"], "la")
        self.assertEqual(preface["tag_langs"], ["en"] * 3)

        pax = opaque["pax"]
        self.assertEqual(pax["speaker"], "all")
        self.assertEqual(pax["opening_cues"], 0)
        self.assertEqual(
            pax["received"], "Priest Pax Domini sit semper vobiscum. ℟Response. Et cum spiritu tuo."
        )
        self.assertEqual(pax["role_marks"], [
            {"glyphs": ["℟"], "hidden": ["true"], "labels": ["Response."], "languages": ["en"]},
        ])

        # Where the speaker IS announced, the redundant leading mark still goes.
        priest = opaque["priest_dominus_vobiscum"]
        self.assertEqual(priest["speaker"], "priest")
        self.assertEqual(priest["opening_cues"], 1)
        self.assertTrue(priest["source"].startswith("P. "))
        self.assertFalse(priest["received"].startswith("Priest Priest"))
        self.assertNotIn("P. ", priest["received"])

    def test_source_gloss_is_a_note_after_three_spoken_acclamations(self) -> None:
        report = self.run_harness()
        for key in ("kyrie-eleison", "christe-eleison", "kyrie-eleison-repetitio"):
            lasance = report["real_dialogues"]["roman-1962 praeparatio/" + key + " en"]
            self.assertEqual(len(lasance["rendered_turns"]), 3)
            self.assertTrue(all(not row.get("gloss") for row in lasance["source_turns"]))
            latin = report["real_dialogues"]["roman-1962 praeparatio/" + key + " la"]
            self.assertEqual(len(latin["rendered_turns"]), 3)
            self.assertTrue(all(row["dialogue_role"] is None for row in lasance["rendered_turns"] + latin["rendered_turns"]))
        # Lasance now prints the acclamations in English without a gloss.
        # Keep the nonspoken-gloss renderer contract with a technical fixture;
        # test_ordinary_source_gloss independently checks the old source rows.
        english = report["synthetic_gloss"]
        self.assertEqual(len(english["rendered_turns"]), 4)
        gloss = english["rendered_turns"][-1]
        source = english["source_turns"][-1]
        self.assertTrue(source["gloss"])
        self.assertEqual((gloss["gloss"], gloss["note_role"], gloss["note_label"]),
                         ("true", "note", "Source translation"))
        self.assertEqual((gloss["speaker"], gloss["dialogue_role"], gloss["printed_marker"], gloss["action"]),
                         (None, None, None, None))
        self.assertEqual(gloss["cues"], [])
        self.assertEqual(gloss["labels"], [])
        self.assertEqual(gloss["texts"], [{"lang": "en", "text": source["text"]}])
        self.assertEqual(gloss["received"], source["text"])
        self.assertIsNone(gloss["id"])
        self.assertIsNone(gloss["semantic_id"])

    def run_harness(self) -> dict:
        # Keep a real withheld-body control after the Kyrie gains a qualified
        # study arrangement. This probe changes no global harness or runtime.
        script = HARNESS.replace(
            "  kyrie: P.renderElement",
            "  withheld_memorial: P.renderElement(all(pc).find((e) => "
            "e.key === 'prex-eucharistica/mysterium-fidei'), pc).text(),\n"
            "  kyrie: P.renderElement", 1)
        self.assertNotEqual(script, HARNESS)
        run = subprocess.run(
            ["node", "-e", script],
            capture_output=True, text=True, cwd=ROOT, check=False)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        return json.loads(run.stdout)


class FormularyPage(unittest.TestCase):
    """The direct-formulary entrance shares the reading-first page hierarchy."""

    def test_title_first_hierarchy_and_closed_reader_surfaces(self) -> None:
        page = FORMULARY_HTML.read_text(encoding="utf-8")
        identity = page.index('<header class="reader-identity"')
        title = page.index('id="formulary-title"')
        notice = page.index('<p id="coverage-notice"')
        proper = page.index('<main id="reader-document"')
        actions = page.index('<nav class="reader-actions"')
        browse = page.index('<dialog id="browse-surface"')
        self.assertLess(identity, title)
        self.assertLess(title, notice)
        self.assertLess(notice, proper)
        self.assertLess(proper, actions)
        self.assertLess(actions, browse)
        self.assertEqual(page.count('data-reader-action="'), 5)
        # Study is a direct mode action; the four dialog actions keep their
        # existing aria-controls/expanded contract below.
        self.assertIn('data-reader-action="study" aria-current="false"', page)
        for action, surface in (
            ("browse", "browse"),
            ("contents", "contents"),
            ("mode", "mode"),
            ("details", "details"),
        ):
            button = page.index(f'data-reader-action="{action}"')
            button_opening = page[
                page.rfind("<button", 0, button):page.index(">", button) + 1
            ]
            self.assertIn(f'aria-controls="{surface}-surface"', button_opening)
            self.assertIn('aria-expanded="false"', button_opening)
            dialog = page.index(f'<dialog id="{surface}-surface"')
            dialog_opening = page[dialog:page.index(">", dialog) + 1]
            self.assertNotIn(" open", dialog_opening)
            self.assertLess(dialog, page.index("</dialog>", dialog))
        browse_end = page.index("</dialog>", browse)
        self.assertLess(browse, page.index('id="browse-form"'))
        self.assertLess(page.index('id="browse-form"'), browse_end)
        styles = [
            '<link rel="stylesheet" href="liturgy.css">',
            '<link rel="stylesheet" href="reader-shell.css">',
            '<link rel="stylesheet" href="propers-reader.css">',
            '<link rel="stylesheet" href="reader-instrument.css">',
        ]
        positions = [page.index(style) for style in styles]
        self.assertEqual(positions, sorted(positions))
        self.assertNotIn('<link rel="stylesheet" href="day-missal.css">', page)
        scripts = [
            '<script src="ordinary-seating.js"></script>',
            '<script src="reader-state.js"></script>',
            '<script src="reader-state-adapters.js"></script>',
            '<script src="reader-shell.js"></script>',
            '<script src="propers-reader.js"></script>',
        ]
        positions = [page.index(script) for script in scripts]
        self.assertEqual(positions, sorted(positions))
        self.assertNotIn('<script src="liturgy.js"></script>', page)

    def test_renderer_keeps_each_missals_propers_in_source_order(self) -> None:
        expected = {
            "roman-1962": (
                "advent-1",
                10,
                "9b8a7c8c853d9363ebeb2c5aa9c19292f3af0dc3e240c209c49a892c06941ee6",
            ),
            "postconciliar": (
                "ot-18",
                11,
                "3747fa005cf696dca44389aae29904967e4960187a866ac72928b8963846b4fd",
            ),
        }
        for missal, (key, count, wanted_digest) in expected.items():
            file = read_proper_structure(missal)
            mass = next(one for one in file["masses"] if one["key"] == key)
            names = [proper["name"] for proper in mass["propers"]]
            digest = hashlib.sha256(
                json.dumps(names, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
            ).hexdigest()
            self.assertEqual(len(names), count, missal)
            self.assertEqual(digest, wanted_digest, missal)

        source = FORMULARY_JS.read_text(encoding="utf-8")
        traversal = source.index("for (const proper of propers)")
        self.assertLess(source.index("formularyTitle.textContent"), traversal)
        self.assertLess(source.index("formularyMeta.textContent"), traversal)
        self.assertIn("reading.appendChild(T.renderProper(proper", source[traversal:])

    def test_text_bearing_proper_structures_remain_fixed(self) -> None:
        """Full Proper records retain their qualified English and provenance."""
        # The 2026-10-01 comparison against 7285e3ec9 found only c2b1a271b's
        # citation numbering and hebrew-unnumbered-titles loci additions:
        # 16 fields in Advent I and six in ot-18, with no prayer text or
        # translation/provenance change and the same ten/eleven Proper rows.
        # Re-pinned 2026-10-19 (C2 gap G3): Advent I's Collect, Secret and
        # Postcommunion English absences changed state from rights-restricted
        # to unavailable; nothing else in these rows changed.
        # Re-pinned 2026-10-21 against 1498adefe: Advent I changes only
        # Epistle.text and its explicit English absence, from d43007dd0's
        # independently collated 57-word Mame reading (exact-primary fixture).
        # OT-18 changes only its source-checked Psalm 69 numbering and the
        # shared owner's existing John 6 Hebrew-addressing refusal, covered by
        # the antiphon-numbering and Proper-citation-divergence regressions.
        # Every other field in this projection and all ten/eleven rows remain.
        # Checkpoint comparison against6aeb96a392 reproduces both old pins.
        # Advent I adds only the accepted study English Epistle and clears its
        # English absence. OT18 changes only the source labels on two existing
        # study-English orations; their Latin and English words are identical.
        # All10/11 Proper names, forms, order, citations and other fields remain.
        # Re-pinned 2026-11-13 against origin/main d191a5e30d: OT18 changes
        # only its Collect, which gains the reviewed remaining-five Latin study
        # reconstruction and study English and so loses its rights-restricted
        # English absence (missal-reader-resume-2026-11-12/postconciliar-ten/
        # source-contract-adoption.json). Every other field of all 11 rows
        # and the whole Advent I projection are unchanged.
        expected = {
            "roman-1962": (
                "advent-1",
                10,
                "e648631d469125047af4a9a53b89f3204b41f6ba69ea1cbb4ad505b49e30885b",
            ),
            # Re-pinned 2026-11-14: the public-domain witness campaign admits
            # the Latin of OT XVIII's Prayer over the Offerings and Prayer
            # after Communion (postconciliar Latin provenance, permitted);
            # their English and every other row are unchanged.
            "postconciliar": (
                "ot-18",
                11,
                "fec36be08b254095edde0c1200486cddf531d84eb73a8e487f0270998ae5e836",
            ),
        }
        keys = (
            "name", "form", "incipit", "text", "translations", "untranslated", "citations"
        )
        for missal, (key, count, wanted_digest) in expected.items():
            file = read_proper_structure(missal)
            mass = next(one for one in file["masses"] if one["key"] == key)
            rows = [{field: proper.get(field) for field in keys} for proper in mass["propers"]]
            digest = hashlib.sha256(
                json.dumps(
                    rows,
                    ensure_ascii=False,
                    separators=(",", ":"),
                    sort_keys=True,
                ).encode("utf-8")
            ).hexdigest()
            if missal == "roman-1962":
                epistle = next(row for row in rows if row["name"] == "Epistle")
                english = next(row for row in epistle["translations"] if row["lang"] == "en")
                self.assertEqual((english["rights"], english["source_label"]),
                                 ("project-created", "Triptych study English"))
                self.assertIn("not approved for liturgical use or recitation", english["caution"])
                self.assertFalse(epistle["untranslated"])
            else:
                for name in ("Prayer over the Offerings", "Prayer after Communion"):
                    proper = next(row for row in rows if row["name"] == name)
                    english = next(row for row in proper["translations"] if row["lang"] == "en")
                    self.assertEqual((english["rights"], english["source_label"]),
                        ("project-created", "Triptych, study translation from public-domain Latin"))
                collect = next(row for row in rows if row["name"] == "Collect")
                english = next(row for row in collect["translations"] if row["lang"] == "en")
                self.assertEqual((english["rights"], english["relation"], english["source_label"]),
                                 ("project-created", "variant",
                                  "Triptych study translation · qualified source basis"))
                self.assertIn("unapproved study rendering", english["caution"])
                self.assertIsNone(collect["untranslated"])
            self.assertEqual(len(rows), count, missal)
            self.assertEqual(digest, wanted_digest, missal)

    def test_day_reading_missal_hierarchy_and_event_contract_remain_fixed(self) -> None:
        page = DAY_HTML.read_text(encoding="utf-8")
        self.assertLess(page.index('id="celebration-title"'), page.index('id="reader-document"'))
        self.assertIn('data-reader-mode="read"', page)
        self.assertIn('data-reader-surface="contents"', page)
        self.assertIn('data-reader-surface="mode"', page)
        self.assertNotIn("annotation-control", page)
        self.assertNotIn("Annotation placeholder.", page)
        self.assertNotIn("annotation-control", DAY_JS.read_text(encoding="utf-8"))


class ReadingContentsPage(unittest.TestCase):
    """Generated navigation stays a DOM-only view of the rendered Mass."""

    def setUp(self) -> None:
        if shutil.which("node") is None:
            self.skipTest("node is not installed")

    def test_both_pages_load_a_closed_empty_semantic_contents_dialog(self) -> None:
        cases = (
            (DAY_HTML, '<script src="day-reader.js"></script>', "Mass contents"),
            (
                FORMULARY_HTML,
                '<script src="propers-reader.js"></script>',
                "Formulary contents",
            ),
        )
        for path, page_script, accessible_name in cases:
            page = path.read_text(encoding="utf-8")
            reading = page.index('<main id="reader-document"')
            action = page.index('data-reader-action="contents"')
            contents = page.index('<dialog id="contents-surface"')
            script = page.index(page_script)
            self.assertLess(reading, action, path.name)
            self.assertLess(action, contents, path.name)
            self.assertLess(reading, contents, path.name)
            self.assertLess(contents, script, path.name)
            action_opening = page[
                page.rfind("<button", 0, action):page.index(">", action) + 1
            ]
            self.assertIn('aria-controls="contents-surface"', action_opening, path.name)
            self.assertIn('aria-expanded="false"', action_opening, path.name)
            dialog_opening = page[contents:page.index(">", contents) + 1]
            self.assertIn('data-reader-surface="contents"', dialog_opening, path.name)
            self.assertIn(
                'aria-labelledby="contents-surface-title"', dialog_opening, path.name
            )
            self.assertNotIn(" open", dialog_opening, path.name)
            end = page.index("</dialog>", contents)
            heading = page.index('id="contents-surface-title"', contents)
            nav = page.index("<nav", heading)
            nav_open_end = page.index(">", nav)
            nav_close = page.index("</nav>", nav_open_end)
            self.assertLess(contents, heading, path.name)
            self.assertLess(heading, nav, path.name)
            self.assertLess(nav_close, end, path.name)
            nav_opening = page[nav:nav_open_end + 1]
            self.assertIn("data-reader-contents", nav_opening, path.name)
            self.assertIn(f'aria-label="{accessible_name}"', nav_opening, path.name)
            self.assertEqual(page[nav_open_end + 1:nav_close].strip(), "", path.name)
            self.assertNotIn(
                '<script src="reading-contents.js"></script>', page, path.name
            )

    def test_each_page_supplies_only_its_rendered_semantic_landmarks(self) -> None:
        day = DAY_JS.read_text(encoding="utf-8")
        self.assertIn("ReadingContents.rebuild({", day)
        self.assertIn(".ordinary-division", day)
        call = self._contents_call(day)
        self.assertIn(
            ".ordinary-frame > .annotated > .annotated-text > .proper > .proper-name",
            call,
        )
        self.assertNotIn(".ordinary-head", call)

        formulary = FORMULARY_JS.read_text(encoding="utf-8")
        call = self._contents_call(formulary)
        self.assertIn(".proper > .proper-name", call)
        self.assertNotIn(".ordinary-division", call)
        rendered = formulary.index("renderMass(mass, bible")
        self.assertLess(rendered, formulary.index("rebuildContents();", rendered))

    def test_rebuild_follows_dom_order_and_is_idempotent_without_hash_links(self) -> None:
        run = subprocess.run(
            ["node", "-e", CONTENTS_HARNESS],
            capture_output=True,
            text=True,
            cwd=ROOT,
            check=False,
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        report = json.loads(run.stdout)
        self.assertEqual(report["first_labels"], ["Beginning", "The Canon", "Gospel"])
        self.assertEqual(
            report["first_ids"],
            ["celebration-title", "reading-destination-02", "reading-destination-03"],
        )
        self.assertEqual(report["first_tabindexes"], ["-1", "-1", "-1"])
        self.assertEqual(report["hash_before"], report["hash_after"])
        self.assertTrue(report["scrolled"])
        self.assertTrue(report["focused"])

        self.assertEqual(report["second_labels"], ["Beginning", "Collect"])
        self.assertEqual(report["second_count"], 2)
        self.assertEqual(report["second_ids"], ["celebration-title", "reading-destination-02"])
        self.assertEqual(report["obsolete_id"], "")
        self.assertIsNone(report["obsolete_tabindex"])
        self.assertFalse(report["hidden_after_rebuild"])
        self.assertTrue(report["hidden_after_clear"])
        self.assertEqual(report["count_after_clear"], 0)

        source = READING_CONTENTS_JS.read_text(encoding="utf-8")
        self.assertNotIn("location.hash", source)
        self.assertNotIn("href", source)

    @staticmethod
    def _contents_call(source: str) -> str:
        start = source.index("ReadingContents.rebuild({")
        return source[start:source.index("});", start) + 3]


class ProperPlacementNotesPage(unittest.TestCase):
    """Placement notes report only facts carried by seated Proper events."""

    def setUp(self) -> None:
        if shutil.which("node") is None:
            self.skipTest("node is not installed")

    def test_day_alone_loads_placement_notes_before_its_renderer(self) -> None:
        day = DAY_HTML.read_text(encoding="utf-8")
        self.assertNotIn('proper-placement-notes.js', day)
        self.assertNotIn('<script src="day.js"></script>', day)
        self.assertLess(
            day.index('<script src="reader-optional-runtime.js"></script>'),
            day.index('<script src="day-reader.js"></script>'),
        )
        # Placement reasoning remains owned by the Day controller and comes
        # only from actual seated Proper events and their source loci.
        day_controller = (DAY_HTML.parent / "day-reader.js").read_text(encoding="utf-8")
        start = day_controller.index("function appendOrdinaryReasoning(")
        reasoning = day_controller[start:day_controller.index("\n  function ", start + 1)]
        self.assertIn("event.kind === 'proper' && event.seat && event.seat.locus", reasoning)
        self.assertIn("'Seated here by ' + event.seat.locus", reasoning)

        formulary = FORMULARY_HTML.read_text(encoding="utf-8")
        self.assertNotIn("proper-placement-notes", formulary)
        scripts = [
            '<script src="../shared/browser-core.js"></script>',
            '<script src="ordinary-seating.js"></script>',
            '<script src="reader-state.js"></script>',
            '<script src="reader-state-adapters.js"></script>',
            '<script src="reader-shell.js"></script>',
            '<script src="propers-reader.js"></script>',
        ]
        positions = [formulary.index(script) for script in scripts]
        self.assertEqual(positions, sorted(positions))
        for script in scripts:
            self.assertEqual(formulary.count(script), 1, script)
        self.assertNotIn('<script src="liturgy.js"></script>', formulary)

        # Bind the page to the controller it actually loads. This guards the
        # dependency contract and load order without pinning unrelated bytes in
        # either the HTML or a retired controller.
        controller = FORMULARY_READER_JS.read_text(encoding="utf-8")
        bindings = [
            "const T = window.Triptych;",
            "const Contract = window.LiturgyReaderState;",
            "const Adapters = window.LiturgyReaderStateAdapters;",
            "const Shell = window.TriptychReaderShell;",
        ]
        binding_positions = [controller.index(binding) for binding in bindings]
        self.assertEqual(binding_positions, sorted(binding_positions))

    def test_real_seats_supply_exact_factual_notes_and_no_placeholder(self) -> None:
        run = subprocess.run(
            ["node", "-e", PLACEMENT_NOTES_HARNESS],
            capture_output=True,
            text=True,
            cwd=ROOT,
            check=False,
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        report = json.loads(run.stdout)

        self.assertEqual(
            report["roman_note"],
            "Within the Ordinary, this Proper is seated after its declared anchor. "
            "Seat citation: Ritus servandus IV, 2.",
        )
        self.assertEqual(
            report["postconciliar_note"],
            "Within the Ordinary, this Proper is seated after its declared anchor. "
            "Seat citation: Ordo Missae nn. 14-16.",
        )
        self.assertIsNone(report["unseated"])
        self.assertIsNone(report["missing_locus"])
        self.assertTrue(report["events_unchanged"])
        self.assertNotIn("Annotation placeholder.", report["all_text"])

    def test_controls_are_idempotent_independent_and_keyboard_accessible(self) -> None:
        run = subprocess.run(
            ["node", "-e", PLACEMENT_NOTES_DOM_HARNESS],
            capture_output=True,
            text=True,
            cwd=ROOT,
            check=False,
        )
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        report = json.loads(run.stdout)

        self.assertEqual(report["control_count"], 2)
        self.assertEqual(report["note_ids"], [
            "proper-placement-note-01", "proper-placement-note-02"
        ])
        self.assertEqual(report["controls"], report["note_ids"])
        self.assertTrue(report["both_open"])
        self.assertFalse(report["first_open_after_escape"])
        self.assertTrue(report["second_still_open"])
        self.assertTrue(report["focus_restored"])
        self.assertEqual(report["hash_before"], report["hash_after"])
        self.assertEqual(report["heading_text"], "Introit")
        self.assertTrue(report["notes_are_siblings"])
        self.assertEqual(report["first_role"], "note")
        self.assertEqual(report["first_label"], "Show placement note for Introit")

    def test_notes_are_url_free_and_hidden_in_print(self) -> None:
        source = PLACEMENT_NOTES_JS.read_text(encoding="utf-8")
        self.assertNotIn("location", source)
        self.assertNotIn("history", source)
        self.assertNotIn("Annotation placeholder.", source)

        css = DAY_MISSAL_CSS.read_text(encoding="utf-8")
        self.assertIn('content: "Why here?"', css)
        print_at = css.index("@media print")
        print_css = css[print_at:]
        self.assertIn(".proper-placement-toggle", print_css)
        self.assertIn(".proper-placement-note", print_css)
        self.assertIn("display: none !important", print_css)

        self.assertEqual(
            hashlib.sha256(READING_CONTENTS_JS.read_bytes()).hexdigest(),
            "01067b1208dc6468aecd278328043acc83d3c2de31bd149b66f1ac0383340f3d",
        )


# A DOM small enough to write here and faithful enough to prove the join.
#
# The shared machinery is the REAL browser-core.js and not a second stub of it.
# What is being held is the join, the filtering and the setting, and every one
# of those runs partly in code both pages share: a stub of `notice` or of
# `versicled` would pass while the page they actually load did something else.
# Only the things that reach the network or the URL are replaced.
HARNESS = r"""
const readProductJSON = file => require(require('path').join(process.cwd(), 'tools/tests/_product_data.cjs')).readProductJSON(process.cwd(), file);

const fs = require('fs');
const documentListeners = {};
function node(tag) {
  return { nodeType: 1, tagName: tag.toUpperCase(), className: '', textContent: '', lang: null, hidden: false,
    children: [], attrs: {}, style: {},
    appendChild(c) { this.children.push(c); c.parentElement = this; return c; },
    get childNodes() {
      // A real textContent value is a text child, which the copy owner walks.
      return this.textContent ? [{nodeType: 3, nodeValue: this.textContent,
        parentElement: this}].concat(this.children) : this.children;
    },
    matches(selectors) {
      return selectors.split(',').some((selector) => {
        selector = selector.trim();
        if (selector.startsWith('.')) return hasClass(this, selector.slice(1));
        if (selector === '[data-copy="skip"]') return this.attrs['data-copy'] === 'skip';
        return this.tagName.toLowerCase() === selector;
      });
    },
    closest(selectors) { return this.matches(selectors) ? this
      : this.parentElement && this.parentElement.closest(selectors); },
    setAttribute(k, v) { this.attrs[k] = v; },
    hasAttribute(k) { return Object.hasOwn(this.attrs, k); },
    querySelectorAll() { return []; }, addEventListener() {},
    text() { let o = this.textContent || '';
      for (const c of this.children) o += (c.text ? c.text() : String(c.data || '')); return o; },
    receivedText() {
      if (this.attrs['data-presentation-only']) return '';
      let o = this.textContent || '';
      for (const c of this.children) {
        o += c.receivedText ? c.receivedText() : String(c.data || '');
      }
      return o;
    } };
}
const ids = {};
global.document = { createElement: node, createTextNode: (t) => ({
    nodeType: 3, nodeValue: t, data: t, text: () => t, receivedText: () => t }),
  createDocumentFragment: () => node('#fragment'),
  getElementById: (id) => (ids[id] = ids[id] || node('div')),
  body: { classList: { toggle() {} }, appendChild() {} },
  addEventListener(type, listener) { documentListeners[type] = listener; } };
global.getComputedStyle = (one) => ({
  display: ['P', 'DIV', 'BR'].includes(one.tagName) ? 'block' : 'inline', visibility: 'visible'
});
global.window = { location: { search: '' }, addEventListener() {},
  MassAssembly: { derive: () => ({}) }, matchMedia: null };
global.window.OrdinarySeating = require(
  './src/web/browser/liturgy/ordinary-seating.js');
global.window.LiturgyReaderStateAdapters = require(
  './src/web/browser/liturgy/reader-state-adapters.js');

eval(fs.readFileSync('src/web/browser/shared/browser-core.js', 'utf8'));
global.window.Triptych = Object.assign({}, global.window.Triptych, {
  fillSelect(s, i) { s.filled = i; }, loadJSON: async () => ({}),
  readHash: () => new Map(), writeHash() {}, onHashChange() {}, onArrowStep() {},
  loadBibles: async () => ({ ok: false, message: 'stub' }), fillBibleSelect() {},
  setInlineNotice() {}, fail() {}, statusLine() {} });

let src = fs.readFileSync('src/web/browser/liturgy/day.js', 'utf8');
src = src.replace('  start();',
  '  global.__probe = { renderElement, elementShows, state, ordinaryPreamble, ' +
  'seats, seatPropers, shownElements, massEvents };');
eval(src);
const P = global.__probe;
const read = (p) => readProductJSON(p);
const pc = read('src/web/data/structure/ordinary/postconciliar.json');
const tlm = read('src/web/data/structure/ordinary/roman-1962.json');
const all = (f) => f.sections.flatMap((s) => s.elements);
const hasClass = (n, wanted) => String(n.className || '').split(/\s+/).includes(wanted);
function descendants(root, wanted) {
  const out = [];
  function visit(one) {
    if (hasClass(one, wanted)) out.push(one);
    for (const child of one.children || []) visit(child);
  }
  visit(root);
  return out;
}
function roleMarks(root) {
  return descendants(root, 'vr-mark').map((one) => ({
    glyphs: descendants(one, 'vr-glyph').map((mark) => mark.text()),
    hidden: descendants(one, 'vr-glyph').map((mark) => mark.attrs['aria-hidden']),
    labels: descendants(one, 'visually-hidden').map((label) => label.text()),
    languages: descendants(one, 'visually-hidden').map((label) => label.lang)
  }));
}
// Invoke the shared copy listener. This proves its serialization/deferral
// decision; real native selection and AX are covered by test_reader_dialogue.
function ownerCopy(body) {
  const wrapper = node('div'); wrapper.className = 'reader-document';
  if (body.tagName === '#FRAGMENT') body.children.forEach((child) => wrapper.appendChild(child));
  else wrapper.appendChild(body);
  const range = {commonAncestorContainer: wrapper, intersectsNode: () => true,
    startContainer: wrapper, endContainer: wrapper, startOffset: 0, endOffset: wrapper.children.length};
  document.getSelection = () => ({isCollapsed: false, rangeCount: 1, getRangeAt: () => range});
  const result = {prevented: false, writes: []};
  documentListeners.copy({
    clipboardData: {setData(type, value) { result.writes.push([type, value]); }},
    preventDefault() { result.prevented = true; }
  });
  return result;
}
function dialogueReport(rendered) {
  return descendants(rendered, 'ordinary-turn').map((row) => ({
    speaker: row.attrs['data-speaker'] || null,
    dialogue_role: row.attrs['data-dialogue-role'] || null,
    action: row.attrs['data-action'] || null,
    printed_marker: row.attrs['data-printed-marker'] || null,
    ...(row.attrs['data-gloss'] === 'true' ? {gloss: 'true', note_role: row.attrs.role, note_label: row.attrs['aria-label']} : {}),
    id: row.attrs.id || null,
    semantic_id: row.attrs['data-semantic-id'] || null,
    labels: descendants(row, 'visually-hidden').map((one) => one.text()),
    cue_langs: descendants(row, 'ordinary-turn-cue').map((one) => one.lang),
    cues: descendants(row, 'cue-mark').map((one) => ({
      mark: one.attrs['data-cue'] || null,
      aria_hidden: one.attrs['aria-hidden'] || null
    })),
    texts: descendants(row, 'ordinary-turn-text').map((one) => ({
      lang: one.lang, text: one.text()
    })),
    received: row.receivedText()
  }));
}
/* The frame with a real formulary poured into it, as one flat sequence: a
   proper by its name, an element by its key. This is what the page renders, in
   the order it renders it. */
/* The Day's appointment context for one formulary on one civil date, built
   exactly as reader-state-adapters builds it: the formulary's own printed
   Ordinary appointments (the form's replacing the Mass's), the date and the
   owning liturgical year's anchors from the tracked calendar layer. */
function liturgicalYear(calendar, date) {
  const year = read('src/web/data/structure/calendar/' + calendar + '/' +
    date.slice(0, 4) + '.json');
  return year.liturgical_years.find((one) => one.begins <= date && date <= one.ends);
}
function dayPredicates(calendar, mass, form, date, prepared) {
  const owner = liturgicalYear(calendar, date);
  const appointments = {};
  [mass.ordinary_appointments, form && form.ordinary_appointments].forEach((rows) => {
    Object.keys(rows || {}).forEach((variable) => { appointments[variable] = rows[variable].option; });
  });
  const derived = require('./src/web/browser/liturgy/assembly-model.js').derive({
    date, year: read('src/web/data/structure/calendar/' + calendar + '/' + date.slice(0, 4) + '.json'),
    rubrics: read('src/web/data/structure/rubrics/' + calendar + '.json')
  });
  const branch = derived.options.find(one => one.readable.some(row => row.key === mass.key));
  const standing = branch && branch.readable.find(row => row.key === mass.key).state;
  const facts = global.window.OrdinarySeating.predicateFacts({
    date, anchors: owner && owner.anchors || null, appointments,
    office: branch && {settled: branch.settled, winner: branch.winner, standing, weekday: derived.weekday}
  });
  facts['proper-rite-context'] = {calendar, mass: mass.key, formId: form ? form.id : 'main',
    properRows: prepared.rows, properSelections: prepared.selections};
  return facts;
}
/* The production reader prepares source-owned appointments before framing.
   These renderer probes must cross that same shared boundary, with explicit
   fixture choices rather than a default for a source relation. */
function prepare(file, calendar, mass, form, date, choices) {
  const owner = date && liturgicalYear(calendar, date);
  const lectionary = owner && owner.lectionary || {};
  const prepared = window.OrdinarySeating.prepareProperAppointments(
    (form ? form.propers : mass.propers) || [], {
      calendar: calendar, entrance: 'day', mass: mass.key,
      formId: form ? form.id : 'main', sourcePaths: mass.proper_source_paths || [],
      calendarCycles: {sunday: lectionary.sunday || null, weekday: lectionary.weekday || null},
      date: date, season: owner && (owner.seasons || []).find(
        (one) => one.from <= date && date <= one.to)?.season || null,
      facts: file.proper_appointment_facts || {}, choices: choices || {}
    });
  if (prepared.unresolved.length || prepared.sourcePathUnresolved.length) {
    throw new Error('renderer fixture requires explicit resolved source appointments');
  }
  return prepared;
}
function pour(file, calendar, key, formId, date, choices) {
  const structure = read('src/web/data/structure/propers/' + calendar + '.json');
  const mass = structure.masses.find((m) => m.key === key);
  const form = formId && (mass.forms || []).find((one) => one.id === formId);
  if (formId && !form) throw new Error('missing stable form ' + key + '/' + formId);
  const prepared = prepare(structure, calendar, mass, form, date, choices);
  const frame = date
    ? global.window.OrdinarySeating.resolveElements(
      file, {}, dayPredicates(calendar, mass, form, date, prepared)).shown
    : P.shownElements(file);
  const placed = window.OrdinarySeating.seatPropers(
    prepared.rows, P.seats(file, frame), window.Triptych.isPlaceholder, prepared.selections);
  const events = P.massEvents(frame, placed);
  const out = [];
  for (const event of events) {
    if (event.kind === 'proper') out.push(event.proper.name);
    if (event.kind === 'proper_choice') {
      out.push('Choice: ' + event.group);
    }
    if (event.kind === 'ordinary_element') out.push(event.element.key);
  }
  const properCount = (event) => event.kind === 'proper_choice'
    ? event.options.reduce((total, option) => total + option.rows.length, 0)
    : event.kind === 'proper' ? 1 : 0;
  const count = (placement) => events.reduce((total, event) =>
    total + (event.placement === placement ? properCount(event) : 0), 0);
  const sequence = events.map((event) => {
    if (event.kind === 'begin_section') {
      return 'begin_section:' + event.section.key;
    }
    if (event.kind === 'ordinary_element') {
      return 'ordinary_element:' + event.element.key;
    }
    if (event.kind === 'proper_choice') {
      return 'proper_choice:' + event.placement + ':' + event.group + ':' +
        event.options.map((option) => option.id + '=' + option.rows.map(
          (row) => row.proper.name).join('+')).join('|');
    }
    return 'proper:' + event.placement + ':' + event.proper.name;
  });
  const text = events.map((event) => {
    if (event.kind === 'begin_section') return event.section.name;
    if (event.kind === 'ordinary_element') {
      return P.renderElement(event.element, file).receivedText();
    }
    if (event.kind === 'proper_choice') {
      return JSON.stringify({
        group: event.group, basis: event.basis,
        options: event.options.map((option) => ({
          id: option.id,
          propers: option.rows.map((row) => ({
            name: row.proper.name, form: row.proper.form,
            incipit: row.proper.incipit, text: row.proper.text,
            translations: row.proper.translations,
            untranslated: row.proper.untranslated,
            citations: row.proper.citations
          }))
        }))
      });
    }
    const proper = event.proper;
    return JSON.stringify({
      name: proper.name, form: proper.form, incipit: proper.incipit,
      text: proper.text, translations: proper.translations,
      untranslated: proper.untranslated, citations: proper.citations
    });
  });
  return { order: out, broke: placed.broke, seated: count('seated'),
    before: count('before'), after: count('after'),
    kinds: Array.from(new Set(events.map((event) => event.kind))).sort(),
    sequence: sequence, text: text };
}

// Landmarks of the frame, one per position the reading order names. Anything
// not a landmark and not a proper is dropped, so the assertion is about order.
const MARKS = new Set(['praeparatio/kyrie-eleison', 'praeparatio/gloria-in-excelsis',
  'oblatio/credo-in-unum-deum', 'praefatio/praefatio-communis', 'praefatio/sanctus',
  'canon/te-igitur', 'canon/forma-corporis', 'canon/forma-sanguinis',
  'communio/pater-noster', 'communio/agnus-dei',
  'conclusio/dominus-vobiscum-ite-missa-est']);
const easter = pour(tlm, 'roman-1962', 'easter-sunday', null, '2026-04-05');
const pentecost10 = pour(tlm, 'roman-1962', 'pentecost-10', null, '2026-08-02');
const ot18 = pour(pc, 'postconciliar', 'ot-18', null, '2026-08-02');
const nativity = ['vigil', 'night', 'dawn', 'day'].map((id) => ({
  id: id, result: pour(pc, 'postconciliar', 'nativity', id, '2026-12-25')
}));
const easterChoices = {
  'main/easter-day-second-reading': 'colossians-3',
  'main/easter-day-gospel': 'john-20'
};
const collect = pour(pc, 'postconciliar', 'easter-sunday', null, '2026-04-05', easterChoices).order;
const easterStructure = read('src/web/data/structure/propers/postconciliar.json');
const easterMass = easterStructure.masses.find((one) => one.key === 'easter-sunday');
const principal = prepare(easterStructure, 'postconciliar', easterMass, null, '2026-04-05', easterChoices);
const vigil = prepare(easterStructure, 'postconciliar', easterMass, null, '2026-04-05', {
  ...easterChoices, 'main/easter-day-gospel': 'easter-vigil-a'
});
function refuses(action) {
  try { action(); return ''; } catch (error) { return error.message; }
}
const sourcePathControls = {
  principal: principal.sourcePathSelections,
  primary_names: principal.rows.map((row) => row.proper.name),
  vigil_material: vigil.rows.find((row) => row.proper.name === 'Gospel').materialCycle,
  refused: {
    raw: refuses(() => P.seatPropers(easterMass.propers, P.seats(pc, P.shownElements(pc)))),
    missing: refuses(() => prepare(easterStructure, 'postconciliar', easterMass, null, '2026-04-05')),
    mixed: refuses(() => prepare(easterStructure, 'postconciliar', easterMass, null, '2026-04-05', {
      ...easterChoices, 'main/gospel': 'easter-vigil'
    })),
    unknown_evening: refuses(() => prepare(easterStructure, 'postconciliar', easterMass, null, '2026-04-05', {
      ...easterChoices, 'main/easter-day-gospel': 'evening-emmaus'
    })),
    wrong_cycle: refuses(() => prepare(easterStructure, 'postconciliar', easterMass, null, '2026-04-05', {
      ...easterChoices, 'main/easter-day-gospel': 'easter-vigil-b'
    }))
  }
};
const seat = collect.indexOf('ritus-initiales/collecta');

/* The same element read in each language the file declares, which is what the
   language control offers. Nothing is re-derived here: the languages come from
   the file, and the page is asked for each of them in turn. */
function inEach(file, key) {
  const element = all(file).find((e) => e.key === key);
  const out = {};
  for (const one of file.languages) {
    P.state.ordinaryLang = one.lang;
    out[one.lang] = P.renderElement(element, file).text();
  }
  P.state.ordinaryLang = null;
  return out;
}

/* Synthetic rows hold renderer semantics that must not depend on an artifact's
   current coverage. Each language owns an explicit, complete set of turns; a
   speaker and a dialogue role deliberately cross so neither can imply the
   other. */
const syntheticFile = {
  languages: [
    {lang: 'en', held: 1, elements: 1, absent: 'english'},
    {lang: 'la', held: 1, elements: 1, absent: 'latin'}
  ],
  translations: [], absences: []
};
const structured = {
  key: 'synthetic/structured', kind: 'dialogue', speaker: null,
  name: null, latin_incipit: null, locus: null, note: null, variant: null,
  absent: {english: null, latin: null},
  translations: [
    {lang: 'en', source_id: 'synthetic-en', rights: 'project-created',
      text: 'Server call.\nPriest response.\nPriest part.\nServer part.\nBow.',
      turns: [
        {key: 'server-call', speaker: 'server', dialogue_role: 'versicle',
          action: null, text: 'Server call.'},
        {key: 'priest-response', speaker: 'priest', dialogue_role: 'response',
          action: null, text: 'Priest response.'},
        {key: 'priest-part', speaker: 'priest', dialogue_role: null,
          action: null, text: 'Priest part.'},
        {key: 'server-part', speaker: 'server', dialogue_role: null,
          action: null, text: 'Server part.'},
        {key: 'bow', speaker: null, dialogue_role: null,
          action: true, text: 'Bow.'}
      ]},
    {lang: 'la', source_id: 'synthetic-la', rights: 'project-created',
      text: 'Versus.\nResponsum.',
      turns: [
        {key: 'versus', speaker: 'priest', dialogue_role: 'versicle',
          action: null, text: 'Versus.'},
        {key: 'responsum', speaker: 'all', dialogue_role: 'response',
          action: null, text: 'Responsum.'}
      ]}
  ]
};
P.state.ordinaryLang = 'en';
const structuredEnglish = P.renderElement(structured, syntheticFile);
P.state.ordinaryLang = 'la';
const structuredLatin = P.renderElement(structured, syntheticFile);
P.state.ordinaryLang = null;

/* Raw V./R. is intentionally opaque. The priest field may provide P as visual
   furniture, but it must not manufacture a versicle or split the source. */
const raw = {
  key: 'synthetic/raw', kind: 'dialogue', speaker: 'priest',
  name: null, latin_incipit: null, locus: null, note: null, variant: null,
  absent: {english: null, latin: 'synthetic'},
  translations: [{lang: 'en', source_id: 'synthetic-en',
    rights: 'project-created', text: 'V. Literal call. R. Literal response.'}]
};
P.state.ordinaryLang = 'en';
const rawRendered = P.renderElement(raw, syntheticFile);
P.state.ordinaryLang = null;
/* A declared printed marker is separated only where a structured cue stands
   in its place, and only when the declaration fits the row; otherwise the row
   is shown exactly as printed and keeps its one printed cue. */
const marked = {
  key: 'synthetic/marked', kind: 'dialogue', speaker: null,
  name: null, latin_incipit: null, locus: null, note: null, variant: null,
  absent: {english: null, latin: null},
  translations: [{lang: 'en', source_id: 'synthetic-en', rights: 'project-created',
    text: 'R. Cued answer.\nR. Uncued answer.\nP. Misdeclared row.',
    turns: [
      {key: 'cued', speaker: 'server', dialogue_role: null, action: null,
        printed_marker: 'R.', text: 'R. Cued answer.'},
      {key: 'uncued', speaker: null, dialogue_role: null, action: null,
        printed_marker: 'R.', text: 'R. Uncued answer.'},
      {key: 'misdeclared', speaker: 'priest', dialogue_role: null, action: null,
        printed_marker: 'R.', text: 'P. Misdeclared row.'}
    ]}]
};
P.state.ordinaryLang = 'en';
const markedRendered = P.renderElement(marked, syntheticFile);
P.state.ordinaryLang = null;

/* The three verified dialogues C4 names, rendered from the generated data. */
function realTurns(file, key, lang) {
  const element = all(file).find((e) => e.key === key);
  const held = (element.translations || []).find((one) => one.lang === lang);
  P.state.ordinaryLang = lang;
  const rendered = P.renderElement(element, file);
  P.state.ordinaryLang = null;
  return { source_turns: held.turns, rendered_turns: dialogueReport(rendered) };
}
const realDialogues = {};
const glossTurns = ['priest', 'server', 'priest'].map((speaker, index) => ({
  key: 'invocation-' + index, speaker: speaker, dialogue_role: null,
  action: null, printed_marker: null, text: 'Technical invocation.'
}));
glossTurns.push({key: 'source-gloss', speaker: null, dialogue_role: null,
  action: null, printed_marker: null, gloss: true, text: 'Technical translation.'});
const glossFile = {...syntheticFile, sections: [{elements: [{
  ...structured, key: 'synthetic/gloss',
  translations: [{lang: 'en', source_id: 'synthetic-en', rights: 'project-created',
    text: glossTurns.map((row) => row.text).join('\n'), turns: glossTurns}]
}]}]};
const syntheticGloss = realTurns(glossFile, 'synthetic/gloss', 'en');
for (const lang of ['en', 'la']) {
  for (const key of ['praeparatio/confiteor-sacerdotis',
    'praeparatio/confiteor-ministrorum', 'oblatio/suscipiat-dominus',
    // C4 step 2 (2026-10-19): the reviewed child rows of the dialogues.
    'praeparatio/introibo-ad-altare-dei', 'praeparatio/judica-me-deus',
    'praeparatio/emitte-lucem-tuam', 'praeparatio/confitebor-tibi-in-cithara',
    'praeparatio/gloria-patri', 'praeparatio/introibo-ad-altare-dei-repetitio',
    'praeparatio/adjutorium-nostrum',
    'praeparatio/deus-tu-conversus', 'praeparatio/ostende-nobis', 'praeparatio/domine-exaudi', 'praeparatio/dominus-vobiscum', 'praeparatio/misereatur-tui', 'praeparatio/misereatur-vestri', 'praeparatio/indulgentiam', 'praeparatio/kyrie-eleison', 'praeparatio/christe-eleison', 'praeparatio/kyrie-eleison-repetitio', 'praeparatio/dominus-vobiscum-post-gloriam', 'oblatio/dominus-vobiscum-ante-evangelium', 'oblatio/dominus-vobiscum-ante-offertorium', 'conclusio/dominus-vobiscum-ante-postcommunionem', 'canon/per-omnia-saecula', 'communio/pater-noster', 'communio/per-omnia-saecula-post-libera-nos', 'conclusio/requiescant-in-pace', 'conclusio/initium-sancti-evangelii',
    'oblatio/per-omnia-saecula', 'oblatio/sursum-corda', 'communio/pax-domini',
    'conclusio/dominus-vobiscum-ite-missa-est', 'conclusio/deo-gratias']) {
    realDialogues['roman-1962 ' + key + ' ' + lang] = realTurns(tlm, key, lang);
  }
}
for (const key of ['praeparatio-donorum/orate-fratres',
  'prex-eucharistica/praefationis-dialogus', 'ritus-communionis/pax-domini',
  'prex-eucharistica/doxologia']) {
  realDialogues['postconciliar ' + key + ' la'] = realTurns(pc, key, 'la');
}

/* Opaque `all` dialogues: no opening cue is set, so the leading P. is the
   first line's only attribution and must survive as its word label. */
function opaqueCues(file, key, lang) {
  const found = all(file).find((e) => e.key === key);
  // Since C4 step 2 no real `all` dialogue is opaque: the regression runs on
  // the same element as its source block stood before the child-row division,
  // the turns rejoined by the single spaces the division removed.
  const element = Object.assign({}, found, {
    translations: (found.translations || []).map((one) => one.turns
      ? Object.assign({}, one, { text: one.turns.map((t) => t.text).join(' '), turns: undefined })
      : one)
  });
  P.state.ordinaryLang = lang;
  const rendered = P.renderElement(element, file);
  P.state.ordinaryLang = null;
  const body = descendants(rendered, 'composed')[0];
  return {
    speaker: element.speaker,
    source: (element.translations || []).find((one) => one.lang === lang).text,
    received: body.receivedText(),
    opening_cues: descendants(rendered, 'is-opening-cue').length,
    tags: descendants(body, 'speaker-tag').map((one) => one.text()),
    tag_langs: descendants(body, 'speaker-tag').map((one) => one.lang),
    role_marks: roleMarks(body),
    body_lang: body.lang
  };
}
const opaqueAll = {
  preface: opaqueCues(pc, 'prex-eucharistica/praefationis-dialogus', 'la'),
  pax: opaqueCues(pc, 'ritus-communionis/pax-domini', 'la'),
  // A priest-announced element still drops its redundant leading mark.
  priest_dominus_vobiscum: opaqueCues(tlm, 'praeparatio/dominus-vobiscum', 'en')
};

const orateElement = all(pc).find(
  (e) => e.key === 'praeparatio-donorum/orate-fratres');
const orateLatin = (orateElement.translations || []).find((one) => one.lang === 'la');
P.state.ordinaryLang = 'la';
const orateRendered = P.renderElement(orateElement, pc);
P.state.ordinaryLang = null;

process.stdout.write(JSON.stringify({
  languages: { postconciliar: pc.languages, 'roman-1962': tlm.languages },
  kyrie_greek: realTurns(pc, 'ritus-initiales/kyrie', 'la'),
  kyrie_in_each: inEach(pc, 'ritus-communionis/pater-noster'),
  te_igitur_in_each: inEach(tlm, 'canon/te-igitur'),
  accendat_in_each: inEach(tlm, 'oblatio/accendat-in-nobis'),
  greeting_in_each: inEach(pc, 'ritus-initiales/salutatio'),
  preamble_1962: P.ordinaryPreamble(tlm).text(),
  versicles_1861: P.renderElement(
    all(tlm).find((e) => e.key === 'praeparatio/dominus-vobiscum'), tlm).text(),
  kyrie: P.renderElement(all(pc).find((e) => e.key.endsWith('/kyrie')), pc).text(),
  te_igitur_1962: P.renderElement(all(tlm).find((e) => e.key === 'canon/te-igitur'), tlm).text(),
  easter_1962: easter.order.filter((one) => MARKS.has(one) || one.indexOf('/') < 0),
  nativity_forms: nativity.map((one) => ({
    id: one.id, broke: one.result.broke,
    seated: one.result.seated, before: one.result.before,
    after: one.result.after,
    total: one.result.seated + one.result.before + one.result.after
  })),
  postconciliar_collect: collect.slice(seat, seat + 2),
  source_path_controls: sourcePathControls,
  event_kinds: easter.kinds,
  pentecost_10_sequence: pentecost10.sequence,
  pentecost_10_text: pentecost10.text,
  ot_18_sequence: ot18.sequence,
  ot_18_text: ot18.text,
  structured_english: {
    turns: dialogueReport(structuredEnglish),
    received: structuredEnglish.receivedText(),
    dialogue_count: descendants(structuredEnglish, 'ordinary-dialogue').length,
    copy: ownerCopy(structuredEnglish)
  },
  structured_latin: {
    turns: dialogueReport(structuredLatin),
    received: structuredLatin.receivedText(),
    dialogue_count: descendants(structuredLatin, 'ordinary-dialogue').length
  },
  raw_vr: {
    source: raw.translations[0].text,
    received: rawRendered.receivedText(),
    turns: dialogueReport(rawRendered),
    vr_marks: descendants(rawRendered, 'vr-mark').length,
    role_marks: roleMarks(rawRendered),
    cues: descendants(rawRendered, 'cue-mark').map((one) => one.attrs['data-cue'])
  },
  role_copy: ownerCopy(window.Triptych.versicled(raw.translations[0].text)),
  marked_synthetic: {
    turns: dialogueReport(markedRendered),
    received: markedRendered.receivedText()
  },
  real_dialogues: realDialogues,
  synthetic_gloss: syntheticGloss,
  opaque_all: opaqueAll,
  real_orate_latin: {
    source_text: orateLatin && orateLatin.text,
    source_turns: orateLatin && orateLatin.turns,
    rendered_turns: dialogueReport(orateRendered),
    dialogue_count: descendants(orateRendered, 'ordinary-dialogue').length
  }
}));
"""


CONTENTS_HARNESS = r"""
const fs = require('fs');

class Element {
  constructor(tag, text) {
    this.tagName = tag;
    this._text = text || '';
    this.children = [];
    this.attrs = {};
    this.listeners = {};
    this.hidden = false;
    this.ownerDocument = null;
    this.parent = null;
    this.removed = false;
    this.candidates = [];
  }
  get id() { return this.attrs.id || ''; }
  set id(value) { if (value) this.attrs.id = value; else delete this.attrs.id; }
  get textContent() {
    return this._text + this.children.filter((one) => !one.removed)
      .map((one) => one.textContent).join('');
  }
  set textContent(value) { this._text = value; this.children = []; }
  appendChild(child) {
    child.parent = this;
    child.ownerDocument = this.ownerDocument;
    this.children.push(child);
    return child;
  }
  replaceChildren(...children) {
    this.children = [];
    for (const child of children) this.appendChild(child);
  }
  setAttribute(name, value) { this.attrs[name] = String(value); }
  getAttribute(name) { return Object.hasOwn(this.attrs, name) ? this.attrs[name] : null; }
  hasAttribute(name) { return Object.hasOwn(this.attrs, name); }
  removeAttribute(name) { delete this.attrs[name]; }
  addEventListener(kind, listener) { this.listeners[kind] = listener; }
  click() { this.listeners.click(); }
  scrollIntoView() { this.scrolled = true; }
  focus() { this.focused = true; }
  remove() { this.removed = true; }
  querySelectorAll(selector) {
    if (selector === '.proper-ref') {
      return this.children.filter((one) => one.attrs.class === 'proper-ref' && !one.removed);
    }
    return this.candidates;
  }
  cloneNode(deep) {
    const copy = new Element(this.tagName, this._text);
    copy.attrs = Object.assign({}, this.attrs);
    if (deep) for (const child of this.children) copy.appendChild(child.cloneNode(true));
    return copy;
  }
}

const all = [];
const doc = {
  createElement(tag) { return register(new Element(tag)); },
  querySelectorAll(selector) {
    if (selector === '[id]') return all.filter((one) => one.id);
    const match = selector.match(/^\[([^\]]+)\]$/);
    return match ? all.filter((one) => one.hasAttribute(match[1])) : [];
  }
};
function register(node) { node.ownerDocument = doc; all.push(node); return node; }
function heading(label, reference) {
  const node = register(new Element('h2', label));
  if (reference) {
    const ref = register(new Element('span', reference));
    ref.setAttribute('class', 'proper-ref');
    node.appendChild(ref);
  }
  return node;
}

global.document = doc;
global.window = { location: { hash: '#date=2026-08-02&missal=roman-1962' } };
eval(fs.readFileSync('src/web/browser/liturgy/reading-contents.js', 'utf8'));

const beginning = heading('Tenth Sunday after Pentecost');
beginning.id = 'celebration-title';
const division = heading('The Canon');
const gospel = heading('Gospel', 'Matthew 1:1');
const collect = heading('Collect');
const reading = register(new Element('main'));
reading.candidates = [division, gospel];
const disclosure = register(new Element('details'));
disclosure.hidden = true;
const nav = register(new Element('nav'));
const options = { beginning, reading, disclosure, nav, selector: '.semantic-landmark' };

const first = window.ReadingContents.rebuild(options);
const hashBefore = window.location.hash;
nav.children[2].click();
const hashAfter = window.location.hash;
const report = {
  first_labels: nav.children.map((one) => one.textContent),
  first_ids: first.map((one) => one.id),
  first_tabindexes: first.map((one) => one.getAttribute('tabindex')),
  hash_before: hashBefore,
  hash_after: hashAfter,
  scrolled: gospel.scrolled === true,
  focused: gospel.focused === true
};

reading.candidates = [collect];
const second = window.ReadingContents.rebuild(options);
Object.assign(report, {
  second_labels: nav.children.map((one) => one.textContent),
  second_count: nav.children.length,
  second_ids: second.map((one) => one.id),
  obsolete_id: gospel.id,
  obsolete_tabindex: gospel.getAttribute('tabindex'),
  hidden_after_rebuild: disclosure.hidden
});
window.ReadingContents.clear(options);
report.hidden_after_clear = disclosure.hidden;
report.count_after_clear = nav.children.length;
process.stdout.write(JSON.stringify(report));
"""


PLACEMENT_NOTES_HARNESS = r"""
const readProductJSON = file => require(require('path').join(process.cwd(), 'tools/tests/_product_data.cjs')).readProductJSON(process.cwd(), file);

const fs = require('fs');
const Seating = require('./src/web/browser/liturgy/ordinary-seating.js');
global.window = {};
eval(fs.readFileSync(
  'src/web/browser/liturgy/proper-placement-notes.js', 'utf8'));

function events(calendar, massKey) {
  const ordinary = readProductJSON(
    'src/web/data/structure/ordinary/' + calendar + '.json');
  const structure = readProductJSON(
    'src/web/data/structure/propers/' + calendar + '.json');
  const mass = structure.masses.find((one) => one.key === massKey);
  const shown = Seating.shownElements(ordinary);
  const placed = Seating.seatPropers(mass.propers, Seating.seats(ordinary, shown));
  return Seating.massEvents(shown, placed);
}

const roman = events('roman-1962', 'pentecost-10');
const postconciliar = events('postconciliar', 'ot-18');
const romanIntroit = roman.find(
  (event) => event.kind === 'proper' && event.proper.name === 'Introit');
const postconciliarGospel = postconciliar.find(
  (event) => event.kind === 'proper' && event.proper.name === 'Gospel');
const before = JSON.stringify({romanIntroit, postconciliarGospel});

const romanFacts = window.ProperPlacementNotes.facts(romanIntroit);
const postconciliarFacts = window.ProperPlacementNotes.facts(postconciliarGospel);
const unseated = window.ProperPlacementNotes.facts({
  kind: 'proper', proper: {name: 'Unseated'}, placement: 'before', seat: null
});
const missingLocus = window.ProperPlacementNotes.facts({
  kind: 'proper', proper: {name: 'Uncited'}, placement: 'seated',
  seat: {where: 'after', locus: ''}
});

process.stdout.write(JSON.stringify({
  roman_note: romanFacts && romanFacts.text,
  postconciliar_note: postconciliarFacts && postconciliarFacts.text,
  unseated,
  missing_locus: missingLocus,
  events_unchanged: before === JSON.stringify({romanIntroit, postconciliarGospel}),
  all_text: [romanFacts && romanFacts.text, postconciliarFacts && postconciliarFacts.text]
    .filter(Boolean).join('\n')
}));
"""


PLACEMENT_NOTES_DOM_HARNESS = r"""
const fs = require('fs');

class Element {
  constructor(tag, text) {
    this.tagName = tag.toUpperCase();
    this._text = text || '';
    this.children = [];
    this.attrs = {};
    this.listeners = {};
    this.className = '';
    this.hidden = false;
    this.ownerDocument = null;
    this.parentElement = null;
  }
  get textContent() {
    return this._text + this.children.map((child) => child.textContent || '').join('');
  }
  set textContent(value) { this._text = String(value); this.children = []; }
  get id() { return this.getAttribute('id') || ''; }
  set id(value) { this.setAttribute('id', value); }
  get nextSibling() {
    if (!this.parentElement) return null;
    const at = this.parentElement.children.indexOf(this);
    return this.parentElement.children[at + 1] || null;
  }
  appendChild(child) {
    child.parentElement = this;
    child.ownerDocument = this.ownerDocument;
    this.children.push(child);
    return child;
  }
  insertBefore(child, before) {
    child.parentElement = this;
    child.ownerDocument = this.ownerDocument;
    const at = before ? this.children.indexOf(before) : -1;
    if (at < 0) this.children.push(child); else this.children.splice(at, 0, child);
    return child;
  }
  setAttribute(name, value) { this.attrs[name] = String(value); }
  getAttribute(name) {
    return Object.hasOwn(this.attrs, name) ? this.attrs[name] : null;
  }
  hasAttribute(name) { return Object.hasOwn(this.attrs, name); }
  addEventListener(kind, listener) { this.listeners[kind] = listener; }
  click() { this.listeners.click({currentTarget: this}); }
  keydown(key) {
    let prevented = false;
    this.listeners.keydown({
      key,
      currentTarget: this,
      preventDefault() { prevented = true; }
    });
    return prevented;
  }
  focus() { this.focused = true; this.ownerDocument.activeElement = this; }
  matches(selector) {
    const classMatch = selector.match(/^\.([a-z0-9-]+)$/);
    return Boolean(classMatch && this.className.split(/\s+/).includes(classMatch[1]));
  }
  querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
  querySelectorAll(selector) {
    const selectors = selector.split(',').map((one) => one.trim());
    const found = [];
    function visit(node) {
      for (const child of node.children) {
        if (selectors.some((one) => child.matches && child.matches(one))) found.push(child);
        visit(child);
      }
    }
    visit(this);
    return found;
  }
}

const all = [];
const document = {
  activeElement: null,
  createElement(tag) {
    const node = new Element(tag);
    node.ownerDocument = document;
    all.push(node);
    return node;
  }
};
global.document = document;
global.window = {location: {hash: '#date=2026-08-02&missal=roman-1962'}};
eval(fs.readFileSync(
  'src/web/browser/liturgy/proper-placement-notes.js', 'utf8'));

function proper(name) {
  const body = document.createElement('section');
  body.className = 'proper';
  const heading = document.createElement('h5');
  heading.className = 'proper-name';
  heading.textContent = name;
  body.appendChild(heading);
  return {body, heading};
}

const introit = proper('Introit');
const gospel = proper('Gospel');
const introitEvent = {
  kind: 'proper', proper: {name: 'Introit'}, placement: 'seated',
  seat: {where: 'after', locus: 'Ritus servandus IV, 2'}
};
const gospelEvent = {
  kind: 'proper', proper: {name: 'Gospel'}, placement: 'seated',
  seat: {where: 'after', locus: 'Ritus servandus VI, 2'}
};

window.ProperPlacementNotes.add({
  body: introit.body, event: introitEvent, noteId: 'proper-placement-note-01'
});
window.ProperPlacementNotes.add({
  body: introit.body, event: introitEvent, noteId: 'proper-placement-note-01'
});
window.ProperPlacementNotes.add({
  body: gospel.body, event: gospelEvent, noteId: 'proper-placement-note-02'
});

const controls = all.filter((node) => node.className === 'proper-placement-toggle');
const notes = all.filter((node) => node.className === 'proper-placement-note');
const hashBefore = window.location.hash;
controls[0].click();
controls[1].click();
const bothOpen = controls.every((one) => one.getAttribute('aria-expanded') === 'true');
controls[0].keydown('Escape');

process.stdout.write(JSON.stringify({
  control_count: controls.length,
  note_ids: notes.map((one) => one.id),
  controls: controls.map((one) => one.getAttribute('aria-controls')),
  both_open: bothOpen,
  first_open_after_escape: controls[0].getAttribute('aria-expanded') === 'true',
  second_still_open: controls[1].getAttribute('aria-expanded') === 'true',
  focus_restored: controls[0].focused === true && document.activeElement === controls[0],
  hash_before: hashBefore,
  hash_after: window.location.hash,
  heading_text: introit.heading.textContent,
  notes_are_siblings: notes[0].parentElement === introit.body &&
    notes[1].parentElement === gospel.body,
  first_role: notes[0].getAttribute('role'),
  first_label: controls[0].getAttribute('aria-label')
}));
"""


if __name__ == "__main__":
    unittest.main()
