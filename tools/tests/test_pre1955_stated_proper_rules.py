"""The older book's own rule replaces an inherited one only where it is stated."""
from __future__ import annotations

import copy
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _calendars as C

BASE, TARGET = "roman-1962", "roman-pre-1955"
KEY = "fixture-saint"
BASIS = "Technical rule; no historical rule is asserted."
OWN = "Technical rule of the older book, with its page."
SEASONS = {"after-pentecost": "regular", "lent": "tract", "paschaltide": "paschal"}


def facts(name, edition):
    return {name: {"edition": edition, "values": ["regular", "tract", "paschal"],
                   "season_values": dict(SEASONS), "basis": BASIS}}


def row(name, text, kind=None, group=None, option=None, when=None, anchor=None):
    held = {"name": name, "source": "composed", "text": f"Technical body of {text}."}
    if kind:
        rule = {"kind": kind, "group": group, "basis": BASIS}
        if option:
            rule["option"] = option
        if anchor:
            rule["anchor"] = {"mass": KEY, "form_id": "main", "proper": anchor, "occurrence": 1}
        if when:
            rule["when"] = {"fact": "later-season", "in": when}
        held["ordinary_disposition"] = rule
    return held


def source():
    mass = {"key": KEY, "name": "Technical saint", "registry": KEY, "kind": "common", "propers": [
        row("Epistle", "the first Epistle", "alternative", "epistle", "first", anchor="Epistle"),
        row("Epistle (altera)", "the other Epistle", "alternative", "epistle", "other", anchor="Epistle"),
        row("Gradual", "the Gradual", "conditional", "gradual", when=["regular", "tract"]),
        row("Alleluia", "the Alleluia", "alternative", "acclamation", "regular", ["regular"], "Alleluia"),
        row("Tract", "the Tract", "alternative", "acclamation", "tract", ["tract"], "Alleluia"),
        row("Gospel", "the Gospel"),
        row("Secret", "the first Secret", "conditional", "secret", when=["paschal"]),
        row("Secret", "the second Secret", "conditional", "outside", when=["regular", "tract"]),
        row("Communion", "the Communion", "conditional", "outside", when=["regular", "tract"])]}
    return {"calendar": BASE, "psalm_numbering": "vulgate",
            "proper_appointment_facts": facts("later-season", BASE),
            "sections": {"common": {"kind": "common", "masses": [mass]}}}


def place(proper, occurrence=1, **mode):
    return {"proper": proper, "occurrence": occurrence, **mode}


def acclamation():
    return [place("Alleluia", **{"in": ["regular"]}), place("Tract", **{"in": ["tract"]})]


def readings():
    return [place("Epistle", choice=True), place("Epistle (altera)", choice=True)]


def merged(places, base=None, **changes):
    base = base or source()
    entry = {"mass": KEY, "form_id": "main", "fact": "older-season", "basis": OWN, "places": places,
             "compared_with": C.compared_rule_sha256(C.mass_index(source())[KEY], "main", places), **changes}
    return C._apply_departures({"calendar": TARGET, "psalm_numbering": "vulgate", "sections": {},
                                "proper_appointment_facts": facts("older-season", TARGET),
                                "stated_proper_rules": [entry]}, base, BASE)


def rows(document):
    found = {}
    for proper in C.mass_index(document)[KEY]["propers"]:
        found.setdefault(proper["name"], []).append(proper)
    return found


class StatedProperRules(unittest.TestCase):
    def refused(self, message, places, **changes):
        with self.assertRaisesRegex(ValueError, message):
            merged(places, **changes)

    def test_a_stated_place_takes_its_own_rule_and_another_still_stops(self):
        original = source()
        found = rows(merged(acclamation(), original))
        self.assertEqual(original, source())
        for name, values in (("Alleluia", ["regular"]), ("Tract", ["tract"])):
            proper = found[name][0]
            self.assertIsNone(proper.appointment_applicability)
            self.assertEqual(proper["ordinary_disposition"]["when"], {"fact": "older-season", "in": values})
            self.assertEqual(proper["ordinary_disposition"]["basis"], OWN)
            self.assertEqual(proper.appointment_identity,
                             {"mass": KEY, "form_id": "main", "proper": name, "occurrence": 1})
            self.assertEqual(proper["text"], proper.source_proper["text"])
        for name in ("Epistle", "Epistle (altera)", "Gradual", "Secret", "Communion"):
            self.assertEqual(found[name][0].appointment_applicability["reason"], "foreign-source-applicability")
            # Two Epistles stay marked as a choice; the later rule for it is not carried.
            left = found[name][0].get("ordinary_disposition", {})
            self.assertEqual(left.get("kind"), "alternative" if name.startswith("Epistle") else None)
            self.assertNotIn("when", left)

    def test_a_changed_later_rule_stops_loading_and_changed_words_do_not(self):
        changed = source()
        changed["sections"]["common"]["masses"][0]["propers"][4]["ordinary_disposition"]["when"]["in"] = ["paschal"]
        self.refused("has changed", acclamation(), base=changed)
        words = source()
        words["sections"]["common"]["masses"][0]["propers"][4]["text"] = "Other technical words."
        self.assertEqual(rows(merged(acclamation(), words))["Tract"][0]["text"], "Other technical words.")

    def test_a_choice_stays_one_whole_group(self):
        found = rows(merged(readings()))
        first, other = found["Epistle"][0], found["Epistle (altera)"][0]
        self.assertEqual([one["ordinary_disposition"]["option"] for one in (first, other)], ["first", "other"])
        for one in (first, other):
            self.assertNotIn("when", one["ordinary_disposition"])
            self.assertEqual(one["ordinary_disposition"]["group"], "epistle")
        self.refused("stated whole", readings()[:1])
        self.refused("stated whole", [readings()[0], place("Epistle (altera)", **{"in": ["regular"]})])
        self.refused("stated whole", [readings()[0], place("Epistle (altera)", appointed=False)])
        self.refused("stated whole", [readings()[0], place("Epistle (altera)", always=True)])
        self.refused("no such rule", [place("Gradual", choice=True)])

    def test_a_dropped_place_never_renumbers_another(self):
        found = rows(merged([place("Secret", 1, always=True), place("Secret", 2, appointed=False),
                             place("Communion", **{"in": ["regular", "tract"]})]))
        self.assertEqual([one["text"] for one in found["Secret"]], ["Technical body of the first Secret."])
        self.assertNotIn("ordinary_disposition", found["Secret"][0])
        self.assertIsNone(found["Secret"][0].appointment_applicability)
        self.assertEqual(found["Secret"][0].appointment_identity["occurrence"], 1)
        self.refused("renumber", [place("Secret", 1, appointed=False), place("Secret", 2, always=True)])

    def test_a_conditional_group_keeps_one_condition(self):
        self.refused("one condition", [place("Secret", 2, **{"in": ["tract"]}),
                                       place("Communion", **{"in": ["regular"]})])

    def test_an_unfounded_or_malformed_place_is_refused(self):
        gradual = [place("Gradual", **{"in": ["regular"]})]
        self.refused("no single unsettled", [place("Gospel", always=True)])
        self.refused("no single unsettled", [place("Gradual", 2, always=True)])
        self.refused("no single unsettled", gradual * 2)
        self.refused("unknown fact or value", gradual, fact="unheld-season")
        self.refused("unknown fact or value", [place("Gradual", **{"in": ["unheld"]})])
        self.refused("a place states one of", [place("Gradual")])
        self.refused("a place states one of", [place("Gradual", always=True, appointed=False)])
        self.refused("a place states one of", [place("Gradual", always=False)])
        self.refused("a place states one of", [place("Gradual", appointed=True)])
        self.refused("requires a Mass", gradual, basis=" ")
        self.refused("not a form inherited", gradual, mass="unheld-mass")
        self.refused("not a form inherited", gradual, form_id="unheld-form")

    def test_a_mass_keeps_its_own_texts_in_place_of_the_common(self):
        document = C.load_document(ROOT / "src/sources/calendars", TARGET)
        masses = C.mass_index(document)
        for key, names in {
            "commune-doctorum-non-pontificis": ("Gradual", "Alleluia", "Tract", "Alleluia (Tempore paschali)"),
            "comm-ss-euphemiae-virginis-luciae-geminiani": ("Gospel",),
        }.items():
            entries, problems = C.resolve_propers(document, masses[key], masses=masses)
            self.assertEqual(problems, [])
            for name in names:
                with self.subTest(mass=key, proper=name):
                    found = [proper for _, proper, _ in entries if proper["name"] == name]
                    self.assertEqual(len(found), 1)
                    self.assertEqual(found[0].appointment_identity["mass"], key)
                    self.assertIsNone(found[0].appointment_applicability)

    def test_hermenegild_keeps_his_own_prayers_at_every_season(self):
        document = C.load_document(ROOT / "src/sources/calendars", TARGET)
        propers = C.mass_index(document)["s-hermenegildi-martyris"]["propers"]
        base = C.mass_index(C.load_document(ROOT / "src/sources/calendars", BASE))["s-hermenegildi-martyris"]["propers"]
        for name in ("Secret", "Postcommunion"):
            with self.subTest(proper=name):
                held = [proper for proper in propers if proper["name"] == name]
                self.assertEqual(len(held), 1)
                self.assertNotIn("ordinary_disposition", held[0])
                self.assertEqual(held[0]["text"], next(one["text"] for one in base if one["name"] == name))

    def test_no_inherited_rule_of_a_held_mass_is_left_unread(self):
        document = C.load_document(ROOT / "src/sources/calendars", TARGET)
        left = [(key, proper["name"]) for key, mass in C.mass_index(document).items()
                for form in mass.get("forms") or [mass] for proper in form.get("propers") or []
                if getattr(proper, "appointment_applicability", None)]
        self.assertEqual(left, [])


if __name__ == "__main__":
    unittest.main()
