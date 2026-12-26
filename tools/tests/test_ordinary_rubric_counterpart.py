#!/usr/bin/env python3
"""A Missal rubric beside a lay paraphrase says it is not that English's source.

Batch B of the 2026-11-14 Ordinary integration joined the Missal's own Latin
rubric to 1861 lay-missal elements whose English paraphrases, rather than
translates, the direction at that place. `counterpart = "rubric-at-place"`
states that relation at the element; a heading whose 1861 English states a
superseded discipline may take an unpartitioned English replacement.
"""
import copy
import csv
import hashlib
import importlib.machinery
import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _qualified_public_domain  # noqa: E402


def load_tool():
    loader = importlib.machinery.SourceFileLoader("ordinary_rubric_counterpart", str(ROOT / "tools/mass-ordinary"))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    tool = importlib.util.module_from_spec(spec)
    loader.exec_module(tool)
    return tool


class RubricCounterpart(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tool = load_tool()

    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(dir=ROOT / ".scratch")
        self.addCleanup(self.directory.cleanup)
        root = Path(self.directory.name)
        (root / "latin.tsv").write_text("element_key\tseq\tlatin\nrubric\t1\tDeinde osculatur altare.\n")
        self.artifact = "artifact.synthetic.missal-rubric"
        self.witness = "edition.synthetic.missal"
        self.base = "edition.synthetic.lay-missal"
        self.library = {self.artifact: {"id": self.artifact, "path": "latin.tsv", "_source_root": root}}
        self.witnesses = {(self.witness, "la"): {"rights": "public-domain", "artifacts": [self.artifact]}}
        self.absences = {"lay-rubric": {"kind": "witness-gap"}}
        self.element = {
            "key": "section/rubric", "kind": "rubric", "speaker": None, "name": None,
            "conditions": [], "note": None,
            "absent": {"english": None, "latin": "lay-rubric"},
            "translations": [{"lang": "en", "source_id": self.base, "rights": "public-domain",
                              "text": "Then he kisses the Altar."}],
        }
        self.entry = {"element": "rubric", "latin": {
            "witness": self.witness, "artifact": self.artifact, "element": "rubric",
            "column": "latin", "relation": "antecedent", "collation": "collated",
            "collation_finding": "passage.synthetic.target", "target_wording": "word-exact",
            "counterpart": "rubric-at-place",
            "reading_note": "The Missal's rubric here; the English is a lay paraphrase, not its translation.",
            "note": "The Missal's own rubric at this place, not the source of the English.",
        }}

    def apply(self, entries, element=None):
        section = {"key": "section", "witness": self.base}
        section["additional_texts"] = entries
        elements = [copy.deepcopy(element or self.element)]
        self.tool.artifact_additional_texts(section, {"rubric"}, {}, elements, self.witnesses, {},
                                            self.library, self.absences, "synthetic")
        return elements[0]

    def test_counterpart_is_emitted_beside_the_untouched_lay_english(self):
        element = self.apply([self.entry])
        english, latin = element["translations"]
        self.assertEqual(english, self.element["translations"][0])
        self.assertEqual(latin["counterpart"], "rubric-at-place")
        self.assertEqual(latin["reading_note"], self.entry["latin"]["reading_note"])
        self.assertEqual(latin["coverage_relationship"], "exact-target")
        self.assertIsNone(element["absent"]["latin"])

    def test_absent_counterpart_makes_no_claim(self):
        block = {k: v for k, v in self.entry["latin"].items() if k != "counterpart"}
        latin = self.apply([{"element": "rubric", "latin": block}])["translations"][1]
        self.assertNotIn("counterpart", latin)

    def test_refused_without_its_conditions(self):
        no_note = {k: v for k, v in self.entry["latin"].items() if k != "reading_note"}
        cases = [
            ([{"element": "rubric", "latin": no_note}], None),
            ([{"element": "rubric", "latin": self.entry["latin"] | {"counterpart": "translation"}}], None),
            ([self.entry], self.element | {"kind": "prayer"}),
            ([self.entry], self.element | {"translations": [
                self.element["translations"][0] | {"source_id": "edition.synthetic.replacement"}]}),
            ([self.entry], self.element | {"translations": []}),
        ]
        for entries, element in cases:
            with self.subTest(entries=entries, element=element), self.assertRaises(self.tool.SourceError):
                if element is not None and element["kind"] == "prayer":
                    entries = [entries[0] | {"turns_basis": "Synthetic.",
                                             "latin_turns": [{"key": "one", "seq": [1]}]}]
                self.apply(entries, element)

    def test_only_an_additional_side_may_declare_it(self):
        with self.assertRaisesRegex(self.tool.SourceError, "outside an additional_texts side"):
            self.tool.side_text({"latin": self.entry["latin"]}, "la", self.witnesses, {},
                                self.library, "section/rubric", "synthetic")


    def insert(self, **change):
        entry = {"key": "missal-rubric", "after": "rubric", "kind": "rubric",
                 "every_mass_basis": "Synthetic Missal, page 1.", "absent_english": "lay-rubric",
                 "latin": {k: v for k, v in self.entry["latin"].items() if k != "counterpart"}} | change
        section = {"key": "section", "inserted": [{k: v for k, v in entry.items() if v is not None}]}
        _, after = self.tool.artifact_inserted(
            section, {"rubric"}, {}, self.absences, {}, {"preface": {}}, "synthetic",
            self.witnesses, {}, self.library)
        return after["rubric"][0]

    def test_a_missal_rubric_may_stand_in_every_mass_on_a_stated_basis(self):
        element = self.insert()
        self.assertEqual((element["kind"], element["name"], element["conditions"]), ("rubric", None, []))
        self.assertEqual([row["text"] for row in element["translations"]], ["Deinde osculatur altare."])
        self.assertEqual(element["absent"], {"english": "lay-rubric", "latin": None})

    def test_the_servers_answer_may_stand_in_every_mass_too(self):
        element = self.insert(kind="dialogue", speaker="server", name="x")
        self.assertEqual((element["kind"], element["speaker"], element["conditions"]), ("dialogue", "server", []))

    def test_nothing_else_stands_without_an_appointment(self):
        appointed = [{"kind": "unappointed", "variable": "preface", "basis": "Synthetic."}]
        for change, words in (
            ({"every_mass_basis": None}, "carries no appointment condition"),
            ({"every_mass_basis": " "}, "only a rubric with its own source text"),
            ({"kind": "prayer"}, "only a rubric with its own source text"),
            ({"kind": "heading"}, "only a rubric with its own source text"),
            ({"kind": "dialogue", "speaker": "priest", "name": "x"}, "only a rubric with its own source text"),
            ({"kind": "prayer", "every_mass_basis": None}, "carries no appointment condition"),
            ({"latin": None, "absent_latin": "lay-rubric", "name": "x"}, "only a rubric with its own source text"),
            ({"latin": None, "absent_english": None, "text_of": "rubric", "name": "x"},
             "only a rubric with its own source text"),
            ({"conditions": appointed}, "only a rubric with its own source text"),
        ):
            with self.subTest(change=change), self.assertRaisesRegex(self.tool.SourceError, words):
                self.insert(**change)


class UnspokenEnglishReplacement(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tool = load_tool()

    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(dir=ROOT / ".scratch")
        self.addCleanup(self.directory.cleanup)
        root = Path(self.directory.name)
        (root / "old.tsv").write_text(
            "element_key\tseq\tkind\tenglish\tlatin_incipit\tprinted_page\tspeaker\n"
            "heading\t1\theading\tOn every Sunday in the Year.\t\t1\t\n"
            "other\t2\trubric\tHe bows.\t\t1\t\n")
        (root / "latin.tsv").write_text("element_key\tlatin\nother\tInclinat se.\n")
        (root / "new.tsv").write_text("element_key\tseq\tenglish\nstudy\t1\tTHE PREFACE\nstudy\t2\tSaid on Sundays of the second class.\n")
        self.library = {}
        for name in ("old", "latin", "new"):
            identifier = "artifact.synthetic." + name
            self.library[identifier] = {"id": identifier, "path": name + ".tsv", "_source_root": root,
                                        "rights_status": "public-domain"}
        self.witnesses = {
            ("edition.synthetic.old", "en"): {"lang": "en", "rights": "public-domain",
                                              "artifacts": ["artifact.synthetic.old"]},
            ("edition.synthetic.old", "la"): {"lang": "la", "rights": "public-domain",
                                              "artifacts": ["artifact.synthetic.latin"]},
            ("edition.synthetic.study", "en"): {"lang": "en", "rights": "project-created",
                                                "artifacts": ["artifact.synthetic.new"]},
        }
        provenance = {"relation": "antecedent", "collation": "uncollated", "note": "Old lay English."}
        self.section = {"key": "synthetic", "witness": "edition.synthetic.old",
                        "artifact": "artifact.synthetic.old", "artifact_latin": "artifact.synthetic.latin",
                        "absent_latin": "gap", "english": provenance, "latin": provenance}
        self.entry = {
            "element": "heading",
            "replaces": {"witness": "edition.synthetic.old", "artifact": "artifact.synthetic.old",
                         "text_sha256": hashlib.sha256(b"On every Sunday in the Year.").hexdigest()},
            "english": {"witness": "edition.synthetic.study", "artifact": "artifact.synthetic.new",
                        "element": "study", "column": "english", "relation": "own",
                        "reading_note": "Study translation of the target heading."},
        }

    def build(self, section):
        return self.tool.from_artifact(section, self.witnesses, {}, {"gap": {"kind": "witness-gap"}},
                                       self.library, "synthetic.toml")

    def test_heading_takes_an_unpartitioned_replacement(self):
        element = self.build(self.section | {"english_replacements": [self.entry]})[0][0]
        english = element["translations"][0]
        self.assertEqual(english["source_id"], "edition.synthetic.study")
        self.assertEqual(english["text"], "THE PREFACE\nSaid on Sundays of the second class.")
        self.assertNotIn("turns", english)
        self.assertEqual(english["relation"], "own")

    def test_heading_replacement_refuses_turns_and_stale_bodies(self):
        cases = [
            self.entry | {"english_turns": [{"key": "one", "seq": [1]}]},
            self.entry | {"turns_basis": "Not applicable."},
            self.entry | {"replaces": self.entry["replaces"] | {"text_sha256": "0" * 64}},
        ]
        for entry in cases:
            with self.subTest(entry=entry), self.assertRaises(self.tool.SourceError):
                self.build(self.section | {"english_replacements": [entry]})


class TerminalNotice(unittest.TestCase):
    """The terminal readers print a witness's notice beside its words, as the browser does."""

    def test_notice_follows_the_words_of_its_witness_only(self):
        from _ordinary_text import element_lines, witness_notices
        from _tooling import Style
        ordinary = {"translations": [
            {"lang": "la", "source_id": "edition.synthetic.qualified", "acknowledgement": "Qualified notice."},
            {"lang": "la", "source_id": "edition.synthetic.plain", "acknowledgement": None},
        ]}
        notices = witness_notices(ordinary)
        style = Style("plain")
        for kind in ("rubric", "heading"):
            element = {"key": "s/e", "kind": kind, "translations": [
                {"lang": "la", "source_id": "edition.synthetic.qualified", "text": "Tunc celebrans."}]}
            with self.subTest(kind=kind):
                lines = "\n".join(element_lines(element, "la", style, notices=notices))
                self.assertIn("Notice: Qualified notice.", lines)
                self.assertNotIn("Notice:", "\n".join(element_lines(element, "la", style)))
        plain = {"key": "s/p", "kind": "rubric", "translations": [
            {"lang": "la", "source_id": "edition.synthetic.plain", "text": "Deinde."}]}
        self.assertNotIn("Notice:", "\n".join(element_lines(plain, "la", style, notices=notices)))

    def test_a_head_printed_with_its_rubric_rules_only_the_title(self):
        """The 1962 Preface titles carry their rubric on a second line."""
        from _ordinary_text import element_lines
        from _tooling import Style
        style = Style("plain")
        element = {"key": "praefatio/h", "kind": "heading", "translations": [
            {"lang": "la", "source_id": "edition.synthetic.missal",
             "text": "PRAEFATIO COMMUNIS\nSequens praefatio dicitur in Missis."}]}
        lines = element_lines(element, "la", style)
        title = lines.index("  PRAEFATIO COMMUNIS")
        self.assertEqual("  " + "-" * len("PRAEFATIO COMMUNIS"), lines[title + 1])
        self.assertEqual("    [ Sequens praefatio dicitur in Missis. ]", lines[title + 2])
        hidden = element_lines(element, "la", style, show_rubrics=False)
        self.assertIn("  PRAEFATIO COMMUNIS", hidden)
        self.assertFalse(any("Sequens" in line for line in hidden))
        browser = (ROOT / "src/web/browser/liturgy/day.js").read_text(encoding="utf-8")
        self.assertIn("'composed ordinary-head-rubric'", browser)


class InstalledOrdinary(unittest.TestCase):
    """The installed inventories keep each claim at its element."""

    @classmethod
    def setUpClass(cls):
        cls.tool = load_tool()
        library = cls.tool.artifact_records(ROOT / "src/sources")
        sources = ROOT / "src/sources"
        cls.roman = cls.tool.calendar_structure(
            sources, sources / "inventories/roman-1962-ordo-missae-v1.toml", library)
        cls.modern = cls.tool.calendar_structure(
            sources, sources / "inventories/postconciliar-ordo-missae-v1.toml", library)
        cls.older = cls.tool.calendar_structure(
            sources, sources / "inventories/roman-pre-1955-ordo-missae-v1.toml", library)

    @staticmethod
    def element(structure, key):
        return next(one for section in structure["sections"] for one in section["elements"]
                    if one["key"] == key)

    @staticmethod
    def side(element, lang):
        return next(row for row in element["translations"] if row["lang"] == lang)

    def test_missal_rubric_beside_lay_english_is_labelled(self):
        element = self.element(self.roman, "oblatio/rubrica-lavabo")
        latin = self.side(element, "la")
        self.assertEqual(latin["counterpart"], "rubric-at-place")
        self.assertIn("not a translation", latin["reading_note"])
        self.assertEqual(self.side(element, "en")["source_id"],
                         "edition.eugene-cummiskey.roman-missal-english-laity.philadelphia-1861")
        heading = self.side(self.element(self.roman, "canon/canon-heading"), "la")
        self.assertNotIn("counterpart", heading)

    def test_qualified_latin_and_study_english_carry_their_notices(self):
        witnesses = {(row["lang"], row["source_id"]): row for row in self.roman["translations"]}
        heading = self.element(self.roman, "praefatio/praefatio-de-nativitate-heading")
        latin, english = self.side(heading, "la"), self.side(heading, "en")
        self.assertEqual(latin["rights"], "qualified-public-domain")
        self.assertEqual(witnesses[("la", latin["source_id"])]["acknowledgement"],
                         _qualified_public_domain.notice("latin"))
        self.assertEqual(english["rights"], "project-created")
        self.assertEqual(witnesses[("en", english["source_id"])]["acknowledgement"],
                         _qualified_public_domain.notice("english_study"))
        self.assertTrue(english["text"].startswith("THE PREFACE OF THE NATIVITY OF THE LORD"))

    def test_lay_apparatus_and_requiem_rubric_keep_their_respective_sources(self):
        absences = {row["key"]: row for row in self.roman["absences"]}
        self.assertEqual(absences["lay-apparatus-no-missal-counterpart"]["kind"], "not-applicable")
        self.assertEqual(absences["lay-apparatus-no-missal-counterpart"]["count"], 6)
        element = self.element(self.roman, "communio/rubrica-oratio-omittenda")
        self.assertIsNone(element["absent"]["latin"])
        self.assertIn("præcedens Oratio", self.side(element, "la")["text"])
        self.assertIn("following", self.side(element, "en")["text"])
        self.assertIn("preceding prayer", self.side(element, "la")["reading_note"])

    def test_1920_order_takes_its_missing_latin_from_the_1922_missal(self):
        """Every join is a whole source row, and what the Missal lacks stays typed."""
        source = ROOT / (
            "src/sources/works/catholic-church/missale-romanum/editions/"
            "1922-tours-mame-editio-quarta-iuxta-typicam/artifacts/ordinary-1920-latin-20261223/text.tsv")
        with source.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE))
        held = {}
        for row in rows:
            held.setdefault(row["element_key"], []).append(row["latin"])
        self.assertEqual((len(rows), len(held)), (55, 36))
        ending = held.pop("canon-communicantes-continuatio")
        for key in ("canon-communicantes-ascensione", "canon-communicantes-pentecoste"):
            held[key] = held[key] + ending
        # Rubrics the lay book lacks are parts of their own, with study English.
        own = {"oblatio-rubrica-" + one for one in (
            "credo", "oblatio-hostiae", "oblatio-calicis", "praefatio", "orationes-secretae")}
        self.assertLessEqual(own, set(held))
        for key, texts in held.items():
            element = self.element(self.older, key.replace("-", "/", 1))
            latin = self.side(element, "la")
            with self.subTest(key=key):
                self.assertEqual(latin["text"], "\n".join(texts))
                self.assertEqual("counterpart" in latin, element["kind"] in ("rubric", "heading") and key not in own)
                if key in own:
                    self.assertEqual((element["kind"], element["name"], element["conditions"]), ("rubric", None, []))
                    self.assertEqual(self.side(element, "en")["rights"], "project-created")
        without = {element["key"]: element["absent"]["latin"]
                   for section in self.older["sections"] for element in section["elements"]
                   if (element["absent"] or {}).get("latin")}
        lay, added = "lay-apparatus-no-missal-counterpart", "et-famulos-not-in-the-missal"
        day = "appointment-not-established"
        self.assertEqual(without, {
            "oblatio/rubrica-cum-sacerdote": lay, "oblatio/credo-heading": lay,
            "oblatio/oblatio-hostiae-heading": lay, "oblatio/oblatio-calicis-heading": lay,
            "oblatio/rubrica-secreta-concede": lay, "oblatio/praefatio-heading": lay,
            "conclusio/rubrica-postcommunio-paschalis": lay,
            "conclusio/rubrica-oratio-addita": added, "conclusio/oratio-et-famulos-heading": added,
            "conclusio/et-famulos": added,
            "praefatio/praefatio-diei": day, "canon/communicantes-diei": day, "canon/hanc-igitur-diei": day})

    def test_the_missals_own_rubrics_stand_beside_the_lay_titles(self):
        """No long rubric is a title, and the Secret's stands before the Secret on every day."""
        beside = {"rubrica-credo": "credo-heading", "rubrica-oblatio-hostiae": "oblatio-hostiae-heading",
                  "rubrica-oblatio-calicis": "oblatio-calicis-heading",
                  "rubrica-orationes-secretae": "suscipiat-dominus", "rubrica-praefatio": "praefatio-heading"}
        for structure in (self.older, self.roman):
            order = [element["key"] for section in structure["sections"] for element in section["elements"]]
            secret = next(slot for slot in structure["slots"] if slot["key"] == "secreta")
            before = order.index(secret["anchor"]) - (secret["where"] == "before")
            self.assertEqual(order[before], "oblatio/rubrica-orationes-secretae")
            for key, neighbour in beside.items():
                with self.subTest(calendar=structure["calendar"], key=key):
                    self.assertEqual(order.index("oblatio/" + key), order.index("oblatio/" + neighbour) + 1)
                    element = self.element(structure, "oblatio/" + key)
                    self.assertTrue(self.side(element, "en")["reading_note"].startswith("Triptych study translation"))
                    latin = self.side(element, "la")
                    if structure is self.roman and key == "rubrica-oblatio-hostiae":
                        # The 1962 book words this rubric differently from 1922.
                        self.assertEqual((latin["relation"], latin["rights"]), ("own", "qualified-public-domain"))
                        self.assertTrue(latin["text"].startswith("Qua dicta, si est Missa solemnis"))
                        continue
                    self.assertEqual(latin.get("target_wording"), "word-exact" if structure is self.roman else None)

    def test_1920_preface_titles_do_not_claim_the_later_bonn_rubrics(self):
        headings = [element for section in self.older["sections"] if section["key"] == "praefatio"
                    for element in section["elements"] if element["kind"] == "heading"]
        self.assertEqual(len(headings), 11)
        for element in headings:
            latin = self.side(element, "la")
            with self.subTest(key=element["key"]):
                self.assertEqual((latin["collation"], latin["counterpart"]), ("uncollated", "rubric-at-place"))
                self.assertTrue(latin["text"].split("\n")[1].startswith("Sequens Præfatio dicitur"))

    def test_postconciliar_paschal_dismissal_is_carried_without_the_2008_option(self):
        element = self.element(self.modern, "ritus-conclusionis/dimissio-appointed")
        latin, english = self.side(element, "la"), self.side(element, "en")
        self.assertEqual(latin["text"], "Ite missa est, allelúja, allelúja.\nR. Deo grátias, allelúja, allelúja.")
        self.assertEqual(latin["target_wording"], "word-exact")
        self.assertEqual(english["text"],
                         "Go, the Mass is ended. Alleluia, alleluia.\nR. Thanks be to God. Alleluia, alleluia.")
        self.assertEqual([turn["speaker"] for turn in english["turns"]], ["deacon-or-priest", "all"])


if __name__ == "__main__":
    unittest.main()
