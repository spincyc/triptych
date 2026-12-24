"""A second, later control: what it may settle, and every way it is refused.

The fixture is the two Masses of the attestation tests, with an invented extract of a
later printing. Its review is an implementation fixture, not a source acceptance.
"""
from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tools/tests"))
import _proper_target_attestations as attested
import _proper_target_overrides as frozen
import test_pre1955_target_attestations as base

LATER, THREE = "page-images-read-schott-1929", "page-images-read-three-printings"
EDITION, ARTIFACT, PASSAGE = "edition.fixture.later", "artifact.fixture.later", "passage.fixture.later"
PLACE = "printed p. [269], PDF p. 1483, left column"
PRAYERS = ("Collect", "Secret", "Postcommunion")


class SecondControlTests(unittest.TestCase):
    setUpClass = classmethod(base.AttestationTests.setUpClass.__func__)
    text, load = base.AttestationTests.text, base.AttestationTests.load
    accepted, refused = base.AttestationTests.accepted, base.AttestationTests.refused

    def setUp(self):
        base.AttestationTests.setUp(self)
        # The prayers alone; the chants of these Masses stand unresolved here.
        rows = self.data["entries"]
        self.lines = [line for line, row in zip(self.lines, rows) if row["proper"] in PRAYERS]
        self.data["unresolved"] += [
            {**{key: row[key] for key in (*attested.COORDINATE, "base_text_sha256")},
             "reason": "not-collated", "detail": "Fixture."}
            for row in rows if row["proper"] not in PRAYERS]
        self.data["entries"] = [row for row in rows if row["proper"] in PRAYERS]
        for number, row in enumerate(self.data["entries"], start=1):
            row["line"] = number
        self.receipt["page_reads"] = [attested.row_name(row) for row in self.data["entries"]]
        for side in ("witness", "control"):
            table = self.data[side]["passages"]
            self.data[side]["passages"] = {"page_images": table["page_images"]}
        self.extract = [self.lines[0], self.lines[1]]
        self.artifact = {"rights_status": "public-domain", "storage": "tracked"}
        self.passage = {"states": ["cataloged", "acquired", "inspected", "verified"],
                        "verified_on": "2026-12-23"}
        self.table = {"label": "Later printing", "passages": {"page_images": PASSAGE}}
        self.language = "la-de"

    def later(self, index=0):
        """Rest one row on the later printing alone."""
        row = self.data["entries"][index]
        row.pop("control_place")
        row.update(evidence=LATER, second_control_place=PLACE, second_control_line=index + 1)
        return row

    def three(self, witness, control, second, index=0):
        row = self.data["entries"][index]
        row.update(evidence=THREE, second_control_place=PLACE, second_control_line=index + 1,
                   readings={"witness": witness, "control": control, "second_control": second})
        return row

    def save(self, *, pin=True):
        payload = ("\n".join(self.extract) + "\n").encode()
        path = self.root / "src/sources/later.txt"
        path.write_bytes(payload)
        digest = frozen.digest(payload)
        self.sources[EDITION] = {"id": EDITION, "record_type": "edition", "language": self.language}
        self.sources[ARTIFACT] = {"id": ARTIFACT, "record_type": "artifact", "edition_id": EDITION,
                                  "path": "src/sources/later.txt", "sha256": digest,
                                  "byte_size": len(payload), "media_type": "text/plain; charset=utf-8",
                                  **self.artifact}
        self.sources[PASSAGE] = {"id": PASSAGE, "record_type": "passage", "edition_id": EDITION,
                                 "artifact_id": ARTIFACT, "artifact_sha256": digest,
                                 "physical_line_ranges": [[1, len(self.extract)]], **self.passage}
        if self.table is not None:
            self.data["second_control"] = {"edition_id": EDITION, "artifact_id": ARTIFACT,
                                           "artifact_sha256": digest, **self.table}
        base.AttestationTests.save(self, pin=pin)
        if pin and self.table is not None:
            passages = [value for side in ("witness", "control")
                        for value in sorted(self.data[side]["passages"].values())]
            self.data["evidence_sha256"] = attested.evidence_fingerprint(
                ["passage.fixture.body", "artifact.fixture.body", *passages,
                 *sorted(self.data["second_control"]["passages"].values())], self.sources)
            self.path.write_text(base.dump(self.data))

    # What it may do.

    def test_a_text_the_1922_book_lacks_never_cites_it(self):
        self.later()
        decision = self.accepted()[0]["provenance"]
        self.assertIn("1929 Schott missal", decision["provenance_evidence"])
        self.assertEqual(decision["publication_locator"], f"Schott 1929, {PLACE}.")
        self.assertIn(PASSAGE, decision["publication_source_ids"])
        self.assertNotIn(self.data["control"]["passages"]["page_images"],
                         decision["publication_source_ids"])

    def test_three_readings_are_told_to_the_reader(self):
        word = self.lines[0].split()[1].strip(",.;:")
        self.three("alíter", word, word)["corrections"] = [
            {"printed": "alíter", "read": word, "basis": "two-controls"}]
        said = self.accepted()[0]["provenance"]["provenance_evidence"]
        for part in ("Bonn prints «alíter»", f"1922 Tours missal «{word}»", f"1929 Schott missal «{word}»"):
            self.assertIn(part, said)

    def test_a_batch_without_a_second_control_is_as_before(self):
        self.table = None
        self.assertEqual(len(self.accepted()), 6)

    # The table.

    def test_the_whole_scan_or_a_restricted_book_is_no_control(self):
        self.later()
        for change in ({"rights_status": "restricted"}, {"storage": "restricted"}):
            with self.subTest(change):
                before = dict(self.artifact)
                self.artifact.update(change)
                self.refused("tracked public-domain extract")
                self.artifact = before

    def test_the_table_is_closed(self):
        self.later()
        self.table["remark"] = "no"
        self.refused("missing or unknown fields")

    def test_an_edition_without_latin_is_refused(self):
        self.later()
        self.language = "de"
        self.refused("artifact identity is not current")

    def test_only_a_page_image_reading_is_cited(self):
        self.later()
        self.table["passages"] = {"page_images": PASSAGE, "text_layers": PASSAGE}
        self.refused("only a page-image reading")

    def test_a_passage_of_another_artifact_is_refused(self):
        self.later()
        self.passage["artifact_id"] = "artifact.fixture.body"
        self.refused("does not belong to its extract")

    def test_an_unread_passage_is_refused(self):
        self.later()
        self.passage["states"] = ["cataloged", "acquired"]
        self.refused("inspected, verified reading")

    def test_a_changed_extract_is_refused(self):
        self.later()
        self.save()
        (self.root / "src/sources/later.txt").write_text("Alia verba.\n")
        rows, problems = self.load()
        self.assertEqual(rows, [])
        self.assertIn("extract has changed", " ".join(problems))

    # The row.

    def test_the_class_needs_the_table(self):
        self.later()
        self.table = None
        self.refused("needs a second control")

    def test_a_row_on_the_later_printing_may_not_name_a_1922_place(self):
        row = self.later()
        row["control_place"] = "printed p. 100, PDF p. 214, left column"
        self.refused("missing or unknown fields")

    def test_a_row_states_its_later_place_and_line(self):
        for field in ("second_control_place", "second_control_line"):
            with self.subTest(field):
                row = self.data["entries"][0]
                before = dict(row)
                self.later().pop(field)
                self.refused("missing or unknown fields")
                self.data["entries"][0] = before

    def test_an_ordinary_row_may_not_name_a_later_place(self):
        self.data["entries"][0]["second_control_place"] = PLACE
        self.refused("missing or unknown fields")

    def test_a_malformed_later_place_is_refused(self):
        self.later()["second_control_place"] = "somewhere"
        self.refused("printed place names")

    def test_the_extract_must_print_the_words(self):
        self.later()
        self.extract[0] = self.extract[0].replace(self.extract[0].split()[1], "alíter", 1)
        self.refused("does not print these words")

    def test_a_line_outside_the_passage_is_refused(self):
        self.later()
        self.passage["physical_line_ranges"] = [[2, 2]]
        self.refused("no such line")

    def test_a_page_reading_is_on_record(self):
        self.later()
        self.receipt["page_reads"].pop(0)
        self.refused("among its page_reads")

    # The three readings.

    def test_three_readings_need_two_that_agree(self):
        self.three("unum", "duo", "tria")
        self.refused("two that agree against one")

    def test_three_equal_readings_settle_nothing(self):
        self.three("unum", "unum", "unum")
        self.refused("two that agree against one")

    def test_a_missing_reading_is_refused(self):
        self.three("unum", "duo", "")
        self.refused("the reading of each")

    def test_a_reading_of_the_later_printing_alone_is_refused(self):
        self.three("unum", "unum", "duo")
        self.refused("settles nothing")

    def test_the_text_follows_the_two_that_agree(self):
        self.three("unum", "duo", "unum")
        self.refused("must follow the two printings that agree")

    def test_a_two_controls_correction_needs_a_lone_witness(self):
        word = self.lines[0].split()[1].strip(",.;:")
        row = self.three(word, "alíter", word)
        row["corrections"] = [{"printed": "alíter", "read": word, "basis": "two-controls"}]
        self.refused("where the witness stands alone")
        row.pop("corrections")
        row["readings"] = {"witness": "alíter", "control": word, "second_control": word}
        self.refused("where the witness stands alone")

    def test_a_two_controls_correction_needs_three_printings(self):
        word = self.lines[0].split()[1].strip(",.;:")
        self.data["entries"][0]["corrections"] = [
            {"printed": "alíter", "read": word, "basis": "two-controls"}]
        self.refused("needs a reading of three printings")


if __name__ == "__main__":
    unittest.main()
