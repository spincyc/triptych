"""Attestation batches: every row is recomputed, and no class outruns its evidence.

The fixture is two real Masses of the first batch with their own small body
artifact. Its review is an implementation fixture, not a source acceptance.
"""
from __future__ import annotations

import copy
import hashlib
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
import json
from pathlib import Path
import sys
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tools/tests"))
import _calendars
import _missal_coverage as coverage
import _proper_latin as latin
import _proper_target_attestations as attested
import _proper_target_overrides as frozen
from test_pre1955_target_overrides import dump

BATCH = "sundays-and-feasts-of-the-lord"
MASSES = ["epiphany-3", "lent-3"]
PRAYERS = ("Collect", "Secret", "Postcommunion")
PAGE, SCAN, SPOTS = "page-images-read", "typeset-and-scan-text", "typeset-and-scan-text-spots-read"


class AttestationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.calendar_root = ROOT / "src/sources/calendars"
        cls.document = _calendars.load_document(cls.calendar_root, attested.CALENDAR)
        cls.registered, problems = latin._source_library_records(cls.calendar_root)
        if problems:
            raise AssertionError(problems)
        path = ROOT / "src/sources/inventories" / f"{attested.CALENDAR}{attested.INFIX}{BATCH}{attested.SUFFIX}"
        cls.real = tomllib.loads(path.read_text())
        cls.real_lines = attested.body_lines(ROOT, cls.real["body"], cls.registered)

    def setUp(self):
        room = tempfile.TemporaryDirectory()
        self.addCleanup(room.cleanup)
        self.root = Path(room.name)
        self.calendars = self.root / "src/sources/calendars"
        self.calendars.mkdir(parents=True)
        (self.root / "src/sources/inventories/reviews").mkdir(parents=True)
        self.sources = self.registered.copy()
        self.doc = copy.deepcopy(self.document)
        self.data = copy.deepcopy({key: value for key, value in self.real.items()
                                   if key not in ("entries", "unresolved")})
        rows = [dict(row) for row in copy.deepcopy(self.real["entries"]) if row["mass"] in MASSES]
        # The prayers alone; the chants of these Masses stand unresolved here.
        chants = [{**{field: row[field] for field in (*attested.COORDINATE, "base_text_sha256")},
                   "reason": "not-collated", "detail": "Fixture."}
                  for row in rows if row["proper"] not in PRAYERS]
        self.data.update(masses=list(MASSES), batch="fixture",
                         entries=[row for row in rows if row["proper"] in PRAYERS],
                         unresolved=[dict(row) for row in copy.deepcopy(self.real["unresolved"])
                                     if row["mass"] in MASSES] + chants)
        for side in ("witness", "control"):
            passages = self.data[side]["passages"]
            self.data[side]["passages"] = {"page_images": passages["page_images"]}
        self.data.pop("second_control", None)
        self.lines = [self.real_lines[row["line"] - 1] for row in self.data["entries"]]
        for number, row in enumerate(self.data["entries"], start=1):
            row["line"] = number
        self.data["review"] = {"path": "src/sources/inventories/reviews/fixture.toml", "sha256": ""}
        self.receipt = {"schema": attested.REVIEW_SCHEMA, "batch": "fixture", "disposition": "accepted",
                        "independent": True, "reviewer": "Implementation fixture; no source acceptance",
                        "method": "Fixture.", "entries_sha256": "", "spot_reads": [],
                        "page_reads": [attested.row_name(row) for row in self.data["entries"]
                                       if row["evidence"] == PAGE],
                        "sample": {"selection": "Fixture.", "rows": [], "misses": []}}

    def text(self, index, value):
        self.lines[index] = value
        self.data["entries"][index]["text_sha256"] = frozen.digest(value.encode())

    def machine(self, index=0, evidence=SCAN):
        """Restate one row as a machine collation, with a passage that says so."""
        for side in ("witness", "control"):
            table = self.data[side]
            source = self.sources[table["passages"]["page_images"]]
            identifier = f"passage.fixture.{side}.text-layers"
            self.sources[identifier] = {**{key: value for key, value in source.items() if key != "verified_on"},
                                        "id": identifier, "states": ["cataloged", "acquired"]}
            table["passages"]["text_layers"] = identifier
        row = self.data["entries"][index]
        row["evidence"] = evidence
        self.receipt["page_reads"].remove(attested.row_name(row))
        if evidence == SPOTS:
            row["spots_read"] = ["quaesumus"]
            self.receipt["spot_reads"].append(attested.row_name(row))
        return row

    def save(self, *, pin=True):
        payload = ("\n".join(self.lines) + "\n").encode()
        path = self.root / "src/sources/fixture.txt"
        path.write_bytes(payload)
        passage = self.registered[self.real["body"]["passage_id"]]
        artifact = self.registered[self.real["body"]["artifact_id"]]
        self.sources["artifact.fixture.body"] = {
            **artifact, "id": "artifact.fixture.body", "path": "src/sources/fixture.txt",
            "sha256": frozen.digest(payload), "byte_size": len(payload)}
        self.sources["passage.fixture.body"] = {
            **passage, "id": "passage.fixture.body", "artifact_id": "artifact.fixture.body",
            "artifact_sha256": frozen.digest(payload), "physical_line_ranges": [[1, len(self.lines)]]}
        self.data["body"] = {"passage_id": "passage.fixture.body", "artifact_id": "artifact.fixture.body"}
        if pin:
            self.receipt["entries_sha256"] = attested.digest_rows(self.data["entries"])
            self.data["evidence_sha256"] = attested.evidence_fingerprint(
                ["passage.fixture.body", "artifact.fixture.body",
                 *sorted(self.data["witness"]["passages"].values()),
                 *sorted(self.data["control"]["passages"].values())], self.sources)
        review = self.root / self.data["review"]["path"]
        review.write_text(dump(self.receipt))
        self.data["review"]["sha256"] = frozen.digest(review.read_bytes())
        self.path = self.root / "src/sources/inventories" / f"{attested.CALENDAR}{attested.INFIX}fixture{attested.SUFFIX}"
        self.path.write_text(dump(self.data))

    def load(self):
        return attested.load(self.root, self.calendars, attested.CALENDAR, self.doc, self.sources,
                             row_problems=latin._row_problems, source_problems=latin._source_record_problems)

    def accepted(self):
        self.save()
        rows, problems = self.load()
        self.assertEqual(problems, [])
        return rows

    def refused(self, reason, **options):
        self.save(**options)
        rows, problems = self.load()
        self.assertEqual(rows, [])
        self.assertIn(reason, " ".join(problems))

    def test_accepted_rows_change_only_their_own_bodies(self):
        rows = self.accepted()
        self.assertEqual(len(rows), 6)
        changed = attested.apply(self.doc, rows)
        self.assertEqual(self.doc, self.document)
        before, after = list(latin.body_owners(self.doc)), list(latin.body_owners(changed))
        self.assertEqual([one[0] for one in before], [one[0] for one in after])
        self.assertEqual({one[0].mass for one, other in zip(before, after) if one != other}, set(MASSES))
        held, older = (attested.owners(one, set(MASSES)) for one in (changed, self.doc))
        for row in rows:
            self.assertIn("1922", row["context"]["evidence"])
            self.assertEqual(row["provenance"]["publication_basis"], "public-domain")
            place = tuple(row[field] for field in attested.COORDINATE)
            owner = held[place][0]
            same = attested.words(older[place][0]["text"]) == attested.words(row["text"])
            self.assertEqual(owner.get("_same_words_as_sha256"), row["base_text_sha256"] if same else None)
            self.assertEqual(attested.public_context(owner["_target_witness_context"]),
                             attested.public_context(row["context"]))

    def test_pending_review_releases_nothing(self):
        self.receipt.update(disposition="pending", independent=False, reviewer="")
        self.assertEqual(self.accepted(), [])

    def test_stale_bodies_unknown_and_repeated_owners_are_refused(self):
        row = self.data["entries"][0]
        for field, value, reason in (("base_text_sha256", "0" * 64, "stale inherited body"),
                                     ("text_sha256", "0" * 64, "does not match its hash"),
                                     ("mass", "advent-9", "unknown owner"),
                                     ("form_id", "other", "unknown owner"),
                                     ("occurrence", 2, "unknown owner")):
            with self.subTest(field=field):
                held = row[field]
                row[field] = value
                self.refused(reason)
                row[field] = held
        self.data["entries"].append(dict(row))
        self.refused("repeated owner")

    def test_every_body_of_a_named_mass_is_accounted_for(self):
        self.data["entries"].pop()
        self.lines.pop()
        self.receipt["page_reads"].pop()
        self.refused("neither attested nor unresolved")

    def test_a_body_line_without_a_row_is_refused(self):
        self.lines.append("Deus, qui nescitur. Per Dóminum.")
        self.refused("belongs to no attested row")

    def test_unresolved_rows_need_a_known_reason_and_no_second_owner(self):
        row = self.data["entries"].pop()
        self.lines.pop()
        self.receipt["page_reads"].pop()
        absent = {field: row[field] for field in (*attested.COORDINATE, "base_text_sha256")}
        self.data["unresolved"].append({**absent, "reason": "different-words", "detail": "Fixture."})
        self.assertEqual(len(self.accepted()), 5)
        self.data["unresolved"][-1]["reason"] = "too-hard"
        self.refused("known reason")
        self.data["unresolved"][-1].update(reason="different-words",
                                           **{field: self.data["entries"][0][field] for field in attested.COORDINATE})
        self.refused("repeats an owner")

    def test_missing_unpinned_or_dependent_review_is_refused(self):
        self.save()
        (self.root / self.data["review"]["path"]).unlink()
        self.assertEqual(self.load()[0], [])
        self.receipt["independent"] = False
        self.refused("independent reviewer")
        self.receipt["independent"] = True
        self.save()
        self.data["entries"][0]["note"] = "Changed after review."
        self.refused("does not pin", pin=False)

    def test_changed_words_are_refused_whatever_the_hashes_say(self):
        text = self.lines[0]
        self.assertIn("propítius", text)
        self.text(0, text.replace("propítius", "cleméntis"))
        self.refused("stated variants")

    def test_spelling_accents_and_pointing_are_not_wording(self):
        self.assertEqual(attested.words("Quǽsumus, cœléstia natalícia sollémnia Genetrícis: ejus."),
                         attested.words("quaesumus caelestia natalitia solemnia genitricis eius"))
        for one, other in (("laetemur", "laetamur"), ("et", "ex"), ("indulgentia", "indulgentiae")):
            self.assertNotEqual(attested.words(one), attested.words(other))

    def test_a_variant_is_stated_and_read_on_page_images(self):
        row = self.data["entries"][0]
        self.text(0, self.lines[0].replace("propítius", "cleméntis"))
        row["variants"] = [{"inherited": "propitius", "witness": "clementis"}]
        rows = self.accepted()
        self.assertIn("clementis for propitius", rows[0]["provenance"]["provenance_evidence"])
        row["variants"] = [{"inherited": "sempiterne", "witness": "clementis"}]
        self.refused("does not account for")
        row["variants"] = [{"inherited": "propitius", "witness": "clementis"}]
        self.machine()
        self.refused("read on both page images")

    def test_a_variant_may_not_be_claimed_where_the_words_agree(self):
        self.data["entries"][0]["variants"] = [{"inherited": "omnipotens", "witness": "omnipotens"}]
        self.refused("may not claim a variant")

    def test_machine_collation_says_it_is_one(self):
        row = self.machine()
        rows = {attested.row_name(one): one for one in self.accepted()}
        one = rows[attested.row_name(row)]
        self.assertIn("not read", one["context"]["evidence"])
        self.assertEqual(one["provenance"]["provenance_confidence"], "medium")
        self.assertNotIn("read on the page images", one["provenance"]["provenance_evidence"])

    def test_read_spots_are_named_in_row_and_review(self):
        row = self.machine(evidence=SPOTS)
        self.assertEqual(len(self.accepted()), 6)
        self.receipt["spot_reads"] = []
        self.refused("does not record this row")
        self.receipt["spot_reads"] = [attested.row_name(row)]
        del row["spots_read"]
        self.refused("spots_read belongs")

    def test_a_page_reading_needs_its_receipt_and_verified_passages(self):
        self.receipt["page_reads"].pop()
        self.refused("does not record this row")
        self.receipt["page_reads"].append(attested.row_name(self.data["entries"][-1]))
        identifier = self.data["control"]["passages"]["page_images"]
        self.sources[identifier] = {**self.sources[identifier], "states": ["cataloged", "acquired"]}
        self.refused("must record its inspected, verified reading")

    def test_a_text_layer_passage_may_not_claim_a_reading(self):
        self.machine()
        identifier = self.data["witness"]["passages"]["text_layers"]
        self.sources[identifier] = {**self.sources[identifier],
                                    "states": ["cataloged", "acquired", "inspected"]}
        self.refused("recorded as acquired, not as read")

    def test_a_class_without_a_passage_in_both_printings_is_refused(self):
        self.machine()
        del self.data["control"]["passages"]["text_layers"]
        self.refused("no source passage in both printings")

    def test_witness_and_control_identities_are_closed(self):
        label = self.data["witness"]["label"]
        self.data["witness"]["label"] = "Vatican 1920"
        self.refused("not the accepted pre-1955 witness")
        self.data["witness"]["label"] = label
        artifact = self.data["control"]["artifact_id"]
        self.sources[artifact] = {**self.sources[artifact], "rights_status": "unresolved"}
        self.refused("public-domain printing")

    def test_corrections_stay_visible_and_keep_to_their_basis(self):
        row = self.data["entries"][0]
        fix = {"printed": "propitins", "read": "propítius", "basis": "control-page-image"}
        row["corrections"] = [fix]
        self.assertIn("correct propitins to propítius", " ".join(self.accepted()[0]["provenance"]["transformations"]))
        fix["basis"] = "pointing"
        self.refused("may not change a word")
        fix["basis"] = "concluding-formula"
        self.refused("only the conclusion")
        fix["basis"] = "control-page-image"
        self.machine()
        self.refused("needs a page reading")

    def test_words_only_one_printing_has_need_a_page_reading(self):
        row = self.data["entries"][0]
        row["corrections"] = [{"printed": "propítius (commemoratiónem)", "read": "propítius",
                               "basis": "control-omits"}]
        said = " ".join(self.accepted()[0]["provenance"]["transformations"])
        self.assertIn("(control-omits)", said)
        self.machine()
        self.refused("read on both page images")

    def test_a_conclusion_holds_only_formula_words(self):
        row = self.data["entries"][0]
        row["conclusion"] = self.lines[0].split(" ", 3)[-1]
        self.refused("concluding formula")

    def test_a_changed_evidence_graph_is_refused(self):
        self.save()
        identifier = self.data["witness"]["passages"]["page_images"]
        self.sources[identifier] = {**self.sources[identifier], "locus": "Another page"}
        rows, problems = self.load()
        self.assertEqual(rows, [])
        self.assertIn("evidence graph has changed", " ".join(problems))

    def test_one_mass_belongs_to_one_batch(self):
        self.save()
        second = self.path.with_name(self.path.name.replace("fixture", "second"))
        receipt = {**self.receipt, "batch": "second"}
        review = self.root / "src/sources/inventories/reviews/second.toml"
        review.write_text(dump(receipt))
        second.write_text(dump({**self.data, "batch": "second", "review": {
            "path": "src/sources/inventories/reviews/second.toml", "sha256": frozen.digest(review.read_bytes())}}))
        rows, problems = self.load()
        self.assertEqual(rows, [])
        self.assertIn("two attestation batches", " ".join(problems))

    def test_a_frozen_owner_is_never_attested_again(self):
        row = dict(self.data["entries"][0], mass="pentecost", proper="Collect", occurrence=1)
        owner, _ = attested.owners(self.doc, {"pentecost"})["pentecost", "main", "Collect", "", "", 1]
        row["base_text_sha256"] = frozen.digest(owner["text"].encode())
        petition = attested.split(self.lines[0], row["conclusion"])
        self.assertTrue(petition)
        text = next(one["text"] for one in latin.target_overrides(
            self.calendar_root, attested.CALENDAR, document=self.document, registered_sources=self.registered)[0]
            if (one["mass"], one["proper"]) == ("pentecost", "Collect"))
        self.data["masses"].append("pentecost")
        self.lines[0] = text
        self.data["entries"][0] = {**row, "text_sha256": frozen.digest(text.encode()), "conclusion": "",
                                   "inherited_conclusion": ""}
        self.receipt["page_reads"][0] = attested.row_name(row)
        self.save()
        self.assertEqual(self.load()[0], [])


class LandedBatchTests(unittest.TestCase):
    """The tracked batches as they are served."""

    @classmethod
    def setUpClass(cls):
        cls.calendar_root = ROOT / "src/sources/calendars"
        rows, cls.problems = latin.target_overrides(cls.calendar_root, attested.CALENDAR)
        cls.rows = [row for row in rows if "context" in row]

    def test_every_batch_loads(self):
        self.assertEqual(self.problems, [])
        self.assertTrue(self.rows)

    def test_each_row_tells_its_reader_how_it_was_checked(self):
        for row in self.rows:
            public = attested.public_context(row["context"])
            self.assertEqual(set(public), {"scope", "label", "civil_date_authority", "evidence"})
            read = row["evidence"].startswith("page-images-read")
            self.assertEqual(not read, "not read for this prayer" in public["evidence"]
                             or "only the words the machine missed" in public["evidence"])

    def test_no_text_carries_a_stray_line_break_or_unfilled_misprint(self):
        for row in self.rows:
            self.assertEqual(row["text"], " ".join(row["text"].split()))


class PublicEvidenceTests(unittest.TestCase):
    def public(self, kind=SCAN):
        return {**frozen.PUBLIC_CONTEXT, "evidence": attested.EVIDENCE[kind].public}

    def record(self, context):
        return {"withheld": False, "target_context": context,
                "provenance": {"status": "collated", "relationship": "editorial-projection-exact-to-target"},
                "publication": {"status": "permitted", "basis": "public-domain"}}

    def test_only_a_known_method_projects(self):
        table = {"edition_id": frozen.CONTEXT["edition_id"], "artifact_id": frozen.CONTEXT["artifact_id"],
                 "artifact_sha256": frozen.CONTEXT["artifact_sha256"], "label": frozen.CONTEXT["label"]}
        context = attested.context_for(table, SCAN)
        self.assertEqual(attested.public_context(context), self.public())
        self.assertTrue(coverage.is_witness_state_body(self.record(self.public())))
        for changed in ({**context, "evidence": "checked by a friend"}, {**context, "extra": 1},
                        {**context, "civil_date_authority": 0}, dict(frozen.CONTEXT)):
            self.assertIsNone(attested.public_context(changed))
        self.assertFalse(coverage.is_witness_state_body(self.record({**self.public(), "evidence": "perfect"})))

    def test_cli_says_how_the_wording_was_checked(self):
        loader = SourceFileLoader("pre55_attestation_cli", str(ROOT / "tools/mass-propers"))
        spec = spec_from_loader(loader.name, loader)
        tool = module_from_spec(spec)
        sys.modules[spec.name] = tool
        loader.exec_module(tool)
        proper = {"name": "Collect", "source": "composed", "text": "Fixture.",
                  "latin": self.record(self.public()), "translations": []}
        study = {"source_latin_sha256": "a" * 64}
        self.assertFalse(tool.study_translation_matches_body(study, proper))
        spelled = {**proper, "_same_words_as_sha256": "a" * 64}
        self.assertTrue(tool.study_translation_matches_body(study, spelled))
        self.assertNotIn("_same_words_as_sha256", tool.rights_safe_copy(spelled))
        note = tool.select_texts(proper, "la")[0][2]
        self.assertIn("the page images were not read for this prayer", note)
        self.assertIn("its use on this civil date is unverified", note)


class MovedStructureTests(unittest.TestCase):
    """A marked place follows its word when a witness spells the text otherwise."""

    OLD = "Alleluia. (Hic genuflectitur) V. Veni, Sancte Spiritus. Alleluia. Amen."
    NEW = "Allelúja. (Hic genuflectitur)V. Veni Sancte Spíritus. Allelúja. Amen."

    def structure(self):
        return {"text_sha256": hashlib.sha256(self.OLD.encode()).hexdigest(), "checked": "Page 1.",
                "stanzas": [{"offset": 0, "opens": "Alleluia."},
                            {"offset": self.OLD.index("Alleluia. Amen"), "opens": "Alleluia. Amen."}],
                "actions": [{"kind": "rubric", "offset": 10, "text": "(Hic genuflectitur)"}]}

    def test_places_are_found_again_by_their_words(self):
        moved = attested.moved_structure(self.structure(), self.OLD, self.NEW)
        self.assertEqual(moved["text_sha256"], hashlib.sha256(self.NEW.encode()).hexdigest())
        self.assertEqual(moved["stanzas"][1], {"offset": self.NEW.index("Allelúja. Amen"), "opens": "Allelúja. Amen."})
        self.assertEqual(moved["actions"][0]["offset"], self.NEW.index("(Hic"))

    def test_nothing_is_carried_to_other_words(self):
        self.assertIsNone(attested.moved_structure(self.structure(), self.OLD, self.NEW.replace("Veni", "Veni, veni")))


if __name__ == "__main__":
    unittest.main()
