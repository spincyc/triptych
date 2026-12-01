"""Consultation links must resolve to the registered artifact and an actual Mass form."""
from __future__ import annotations

import copy
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
loader = SourceFileLoader("missal_witness_link_producer", str(ROOT / "tools/mass-propers"))
spec = spec_from_loader(loader.name, loader)
producer = module_from_spec(spec)
loader.exec_module(producer)


class MissalWitnessLinks(unittest.TestCase):
    root = ROOT / "src/sources/calendars"
    document = {"sections": {"temporal": {"kind": "temporal", "masses": [
        {"key": "nativity", "forms": [{"id": "night"}, {"id": "dawn"}]}
    ]}}}
    artifact = {"record_type": "artifact", "sha256": "a" * 64,
                "source_url": "https://example.org/missal.pdf"}
    facsimile = {"edition_label": "Latin missal", "language": "la", "source_id": "artifact.test",
                 "sha256": "a" * 64, "page_count": 10,
                 "pages": [{"mass": "nativity", "form_id": "dawn", "locus": "Collect", "page": 4}]}

    def project(self, inventory):
        with patch.object(producer._calendars, "read_toml", return_value=inventory), \
                patch.object(producer, "_source_library_records", return_value=({"artifact.test": self.artifact}, [])):
            return producer.missal_witness_links(self.root, "roman-1962", self.document)

    def test_pre_1955_holy_week_opens_at_the_rite_in_the_bonn_witness(self):
        calendar = "roman-pre-1955"
        document = producer.load_calendar(self.root, calendar)
        links = producer.missal_witness_links(self.root, calendar, document)
        base = "https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page="
        for mass, page in {"palm-sunday": 275, "blessing-of-palms": 275,
                           "mass-of-the-lords-supper": 307, "good-friday": 315,
                           "easter-vigil": 335}.items():
            with self.subTest(mass=mass):
                opening, = (row for row in links[mass, "main"] if row.get("rite_opening"))
                self.assertEqual(opening["url"], base + str(page))
                self.assertEqual(opening["language"], "la")
        self.assertTrue(any(row["url"] == base + "282" and not row.get("rite_opening")
                            for row in links["palm-sunday", "main"]))

    def test_pre_1955_papal_links_follow_the_dated_witness(self):
        calendar = "roman-pre-1955"
        document = producer.load_calendar(self.root, calendar)
        links = producer.missal_witness_links(self.root, calendar, document)
        base = producer.load_calendar(self.root, "roman-1962")
        keys = {mass["key"] for _, mass in producer.masses_of(base)
                if (mass.get("takes_from") or {}).get("mass") == "commune-summorum-pontificum"}
        self.assertEqual(len(keys), 29)
        self.assertTrue(all((key, "main") in links for key in keys))

        def pages(key):
            return {int(row["url"].split("#page=")[1]): row["locus"]
                    for row in links[key, "main"]}

        for key, entry, common, chants, name in [
                ("comm-s-telesphori-papae-martyris", 152, 970, 971, "Sacerdotes Dei"),
                ("comm-s-hygini-papae-martyris", 163, 969, 969, "Statuit")]:
            witness = pages(key)
            self.assertEqual(set(witness), {entry, common, chants, 969, 975})
            self.assertIn(name, witness[entry])
            self.assertIn(name, witness[common])
            self.assertIn("Epistles and Gospel", witness[975])
        self.assertEqual(set(pages("s-pii-v-papae-confessoris")), {710, 1022, 1023})
        self.assertIn("Collect", pages("s-pii-v-papae-confessoris")[710])
        ambiguous = pages("comm-s-pii-i-papae-martyris")
        self.assertEqual(set(ambiguous), {724, 768, 791, 1114})
        self.assertIn("Statuit", ambiguous[768])
        self.assertTrue(all("Si diligis me" in ambiguous[p] for p in (724, 1114)))
        for name in ("Si diligis", "Statuit", "conflict"):
            self.assertIn(name, ambiguous[791])
        self.assertIn("Sacerdotes tui", pages("comm-s-silvestri-i-papae-confessoris")[144])
        self.assertIn("Septuagesima", pages("commune-summorum-pontificum")[1023])

    def test_earlier_dated_saints_open_their_own_page_and_preserve_printed_exceptions(self):
        calendar = "roman-pre-1955"
        links = producer.missal_witness_links(
            self.root, calendar, producer.load_calendar(self.root, calendar))
        base = "https://archive.org/download/MissaleRomanum1920/MissaleRomanum1920.pdf#page="
        for key, page, facts in [
                ("s-franciscae-romanae-viduae", 662, ["March 9", "Cognovi", "Collect"]),
                ("s-hermenegildi-martyris", 686, ["April 13", "In virtute", "Protexisti"]),
                ("comm-ss-alexandri-eventii-theoduli-martyrum", 708, ["May 3", "Sancti tui", "votive", "Sapientiam"]),
                ("s-venantii-martyris", 722, ["May 18", "Protexisti", "In virtute"]),
                ("s-antonii-padua-confessoris-ecclesiae-doctoris", 744, ["June 13", "older Os justi", "1946"]),
                ("comm-s-christophori-martyris", 811, ["July 25", "private Masses"]),
                ("beatae-mariae-virginis-a-rosario", 905, ["October 7", "private Masses", "first Mark"]),
                ("comm-ss-sergii-bacchi-marcelli-apuleii", 907, ["October 7", "Sapientiam"]),
                ("comm-s-theodori-martyris", 950, ["November 9", "Private Masses", "Lætabitur"]),
                ("s-ioannis-a-cruce-confessoris-ecclesiae", 963, ["November 24", "In medio", "Collect"])]:
            with self.subTest(mass=key):
                dated, = (row for row in links[key, "main"] if row["url"] == base + str(page))
                self.assertEqual((dated["scope"], dated["language"]), ("form", "la"))
                self.assertNotIn("proper_targets", dated)
                for fact in facts:
                    self.assertIn(fact, dated["locus"])
        for later in ("s-gregorii-barbadici-episcopi-confessoris",
                      "s-antonii-mariae-claret-episcopi-confessoris",
                      "s-laurentii-brundusio-confessoris-ecclesiae-doctoris"):
            self.assertFalse(any(row["url"].startswith(base) for row in links.get((later, "main"), [])))

    def test_advent_iv_collect_keeps_both_attributed_readings_at_their_own_pages(self):
        calendar = "roman-pre-1955"
        document = producer.load_calendar(self.root, calendar)
        sources = producer.missal_witness_links(self.root, calendar, document)["advent-4", "main"]
        self.assertEqual([(row["url"].split("#")[-1], row["reading"]) for row in sources], [
            ("page=119", "indulgéntiæ tuæ · Qui vivis et regnas."),
            ("page=130", "indulgéntia tuæ · Qui vivis."),
        ])
        for source in sources:
            self.assertEqual(source["proper_targets"], [{"role": "Collect", "occurrence": 1}])
        self.assertIsNone(producer.published_proper_source(sources, "Collect", 1, [], "la"))

    def test_dawn_page_does_not_qualify_the_night_form(self):
        rows = self.project({"facsimiles": [self.facsimile]})
        self.assertEqual(set(rows), {("nativity", "dawn")})
        link, = rows["nativity", "dawn"]
        self.assertEqual(link["url"], self.artifact["source_url"] + "#page=4")
        self.assertEqual(link["scope"], "form")
        self.assertEqual(link["locus"], "Collect (PDF p. 4)")

    def test_invalid_source_page_fingerprint_and_identity_fail(self):
        for field, value in [("sha256", "b" * 64), ("page", 0), ("page", 11), ("form_id", "day")]:
            broken = copy.deepcopy(self.facsimile)
            target = broken if field == "sha256" else broken["pages"][0]
            target[field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                self.project({"facsimiles": [broken]})

    def test_links_name_the_registered_document_and_preserve_distinct_languages(self):
        original = {"source_id": "artifact.test", "locus": "Mass antiphons", "mass": "nativity",
                    "form_id": "dawn", "language": "en", "url": self.artifact["source_url"] + "#page=4"}
        rows = self.project({"entries": [original], "facsimiles": [self.facsimile]})
        self.assertEqual([row["language"] for row in rows["nativity", "dawn"]], ["en", "la"])
        with self.assertRaises(ValueError):
            self.project({"entries": [dict(original, url="https://example.org/other.pdf#page=4")]})
        with self.assertRaises(ValueError):
            self.project({"entries": [original, original]})


    def test_related_1962_links_open_an_admitted_standalone_role(self):
        links = producer.mame_comparison_targets(self.root, "roman-1962")
        for mass, role in (("commune-dedicationis-ecclesiae", "Gradual"), ("commune-festorum-bmv", "Gradual"),
                           ("conversione-s-pauli-apostoli", "Alleluia"), ("conversione-s-pauli-apostoli", "Tract"),
                           ("s-ioachim-patris-beatae-mariae-virginis", "Alleluia")):
            self.assertNotIn((mass, "main", role, 1), links)
        _, direct = links["exaltatione-s-crucis", "main", "Communion", 1]
        self.assertEqual(direct["location"], "proper/roman-1962/exaltatione-s-crucis/009")
        _, chosen = links["commune-confessoris-pontificis-1", "main", "Alleluia (Tempore paschali)", 1]
        self.assertEqual(chosen["location"], "proper-choice/roman-1962/commune-confessoris-pontificis-1/main/confessoris-pontificis-1-post-epistle")
        self.assertTrue(chosen["option"])

    def test_tours_latin_consultations_name_the_exact_source_form_and_role(self):
        calendar = "roman-pre-1955"
        document = producer.load_calendar(self.root, calendar)
        links = producer.missal_witness_links(self.root, calendar, document)
        roles = {(mass, form, target["role"]): (row["passage_id"].split(".")[-1], row["url"].split("=")[-1])
                 for (mass, form), items in links.items() for row in items if row.get("passage_id")
                 for target in row["proper_targets"]}
        souls = "commemoratione-omnium-fidelium-defunctorum"
        expected = {(souls, form, role): ("all-souls-twelve-source-bodies-checked-2026-10-20", page)
                    for form, pages in {
                        "first": {"Collect": "1002", "Tract": "1003", "Sequence": "1003",
                                  "Offertory": "1004", "Secret": "1004", "Postcommunion": "1005"},
                        "second": dict.fromkeys(("Collect", "Secret", "Postcommunion"), "1005"),
                        "third": {"Collect": "1005", "Secret": "1006", "Postcommunion": "1006"},
                    }.items() for role, page in pages.items()}
        expected["vigil-nativity-lord", "main", "Alleluia"] = ("coldrev-1962-vigil-nativity-alleluia-la", "132")
        expected["lent-3-thursday", "main", "Introit"] = ("english-completion-20261029-temporal4-lent3-thursday-introit", "237")
        for role, page in (("Collect", "158"), ("Secret", "159"), ("Postcommunion", "160")):
            expected["vigil-epiphany", "main", role + " (S. Telesphori)"] = ("vigil-epiphany-telesphorus-" + role.lower(), page)
            expected["vigil-epiphany", "main", role + " (De S. Maria)"] = ("vigil-epiphany-mary-" + role.lower(), "150")
        for role, page in (("Collect", "879"), ("Secret", "880"), ("Postcommunion", "880")):
            expected["vigil-saint-matthias", "main", role] = ("vigil-saint-matthias-" + role.lower(), page)
        mark = "comm-s-marci-papae-confessoris"
        for role in ("Collect", "Secret", "Postcommunion"):
            expected[mark, "main", role] = ("october-mark-" + role.lower(), "847")
        self.assertEqual(roles, expected)
        inline = {(mass, target["role"]): row for (mass, _form), group in links.items()
                  for row in group if row.get("text") for target in row["proper_targets"]}
        self.assertEqual(set(inline), {(mass, role) for mass, form, role in expected
                                       if mass in {"vigil-epiphany", "vigil-saint-matthias", mark}})
        self.assertTrue(all(row["edition_label"] == "Tours, Mame (1922)" for row in inline.values()))
        matthias = "vigil-saint-matthias"
        self.assertTrue(inline[matthias, "Collect"]["text"].startswith("Da, quǽsumus, omnípotens Deus"))
        self.assertTrue(inline[matthias, "Collect"]["text"].endswith("Per."))
        for role in ("Secret", "Postcommunion"):
            self.assertTrue(inline[matthias, role]["text"].endswith("Per Dóminum."))
        self.assertIn("preces nostras: et, interveniénte", inline[mark, "Collect"]["text"])
        self.assertIn("sacrátæ plebis", inline[mark, "Secret"]["text"])
        self.assertTrue(inline[mark, "Postcommunion"]["text"].endswith("Per Dóminum nostrum."))
        mary = inline["vigil-epiphany", "Collect (De S. Maria)"]["text"]
        self.assertIn("præstitísti", mary)
        self.assertIn("fœcúnda", mary)
        self.assertTrue(mary.endswith("Qui tecum."))
        self.assertTrue(inline["vigil-epiphany", "Postcommunion (S. Telesphori)"]["text"].endswith("Per Dóminum."))
        self.assertTrue(inline["vigil-epiphany", "Postcommunion (De S. Maria)"]["text"].endswith("Per eúmdem Dóminum."))

    def test_published_prayer_links_require_the_exact_language_role_and_form(self):
        row = {"source_id": "artifact.test", "locus": "Dawn Mass, Collect", "mass": "nativity",
               "form_id": "dawn", "language": "en", "url": self.artifact["source_url"] + "#Dawn",
               "prayer_roles": ["Collect"]}
        projected = self.project({"entries": [row]})["nativity", "dawn"][0]
        self.assertEqual(projected["prayer_roles"], ["Collect"])
        for edit in [{"language": "la"}, {"prayer_roles": ["Entrance Antiphon"]},
                     {"prayer_roles": ["Collect", "Collect"]}, {"scope": "section", "form_id": "main"}]:
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                self.project({"entries": [row | edit]})


    def test_a_restricted_proper_uses_only_its_proven_occurrence_or_unambiguous_form(self):
        source = {"scope": "form", "language": "en", "source_id": "registered-pdf", "url": "https://example.org/lectionary#page=20"}
        target = {"role": "Verse Before the Gospel", "occurrence": 2}
        alternative = source | {"proper_targets": [target]}
        record = {"lang": "en", "cycle": "all", "extent": "body",
                  "reason": {"kind": "rights-withheld", "source_id": source["source_id"]}}
        consult = producer.published_proper_source
        self.assertEqual(consult([alternative], target["role"], 2, []), alternative)
        self.assertIsNone(consult([alternative], target["role"], 1, [record]))
        self.assertEqual(consult([source], target["role"], 1, [record]), source)
        self.assertIsNone(consult([source, source | {"url": "https://example.org/lectionary#page=21"}],
                                  target["role"], 1, [record]))

    def test_latin_and_english_target_their_exact_occurrence_independently(self):
        first = {"role": "Entrance Antiphon", "occurrence": 1}
        second = {"role": "Entrance Antiphon", "occurrence": 2}
        communion = {"role": "Communion Antiphon", "occurrence": 1}
        en = {"scope": "form", "language": "en", "source_id": "english", "proper_targets": [second, communion]}
        la = {"scope": "form", "language": "la", "source_id": "latin", "proper_targets": [second]}
        general = {"scope": "form", "language": "la", "source_id": "whole-form"}
        held = [la, en, general]
        lookup = producer.published_proper_source
        self.assertEqual(lookup(held, second["role"], 2, [], "la"), la)
        self.assertEqual(lookup(held, second["role"], 2, [], "en"), en)
        self.assertEqual(lookup(held, communion["role"], 1, [], "en"), en)
        self.assertIsNone(lookup(held, communion["role"], 1, [], "la"))
        self.assertIsNone(lookup(held, first["role"], 1, [], "la"))
        with self.assertRaisesRegex(ValueError, "conflicting printed la"):
            lookup([la, dict(la, source_id="other-latin")], second["role"], 2, [], "la")


class MemorialPrayers(unittest.TestCase):
    roles = ["Prayer over the Offerings", "Prayer after Communion"]

    def sources(self):
        return {"schema": 1, "current_feria": True, "rule_source_id": "girm363",
                "roles": self.roles, "common_groups": [
                    {"id": "bishop", "mass": "pastors", "form_ids": ["first"], "label": "For a bishop"}],
                "memorials": [{"mass": "saint", "common_group_ids": ["bishop"],
                               "source_id": "missal", "url": "https://example.org/missal#one",
                               "locus": "Collect and referral, p. 1"}]}

    def project(self, inventory, extra_own=()):
        records = {"girm363": {"record_type": "passage"},
                   "missal": {"record_type": "artifact", "source_url": "https://example.org/missal"}}
        document = {"sections": {
            "saints": {"kind": "sanctoral", "masses": [{"key": "saint",
                "propers": [{"name": role} for role in ("Collect", *extra_own)]}]},
            "commons": {"kind": "common", "masses": [{"key": "pastors", "forms": [
                {"id": "first", "propers": [{"name": role} for role in self.roles]}]}]}}}
        with patch.object(producer._calendars, "read_toml", return_value=inventory), \
                patch.object(producer, "_source_library_records", return_value=(records, [])):
            return producer.memorial_prayer_sources(MissalWitnessLinks.root, "postconciliar", document)

    def test_independent_sources_keep_the_memorial_collect(self):
        inventory = self.sources()
        row = self.project(inventory)["saint"]
        self.assertEqual(row["roles"], self.roles)
        self.assertTrue(row["current_feria"])
        self.assertEqual(row["groups"], inventory["common_groups"])
        with self.assertRaises(ValueError):
            self.project(inventory, extra_own=[self.roles[1]])

    def test_referral_requires_the_registered_edition_and_the_actual_form(self):
        for field in ("url", "form_ids", "rule_source_id"):
            inventory = self.sources()
            if field == "url":
                inventory["memorials"][0][field] = "https://example.org/other#one"
            elif field == "form_ids":
                inventory["common_groups"][0][field] = ["second"]
            else:
                inventory[field] = "missing"
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.project(inventory)


if __name__ == "__main__":
    unittest.main()
