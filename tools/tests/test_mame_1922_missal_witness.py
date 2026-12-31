#!/usr/bin/env python3
"""Keep the exact Mame witness, page bounds, and target-edition gate honest."""

from __future__ import annotations

import tomllib
import unittest
from pathlib import Path

import yaml


import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _product_data import read_edition

ROOT = Path(__file__).resolve().parents[2]
EDITION_DIR = (
    ROOT
    / "src/sources/works/catholic-church/missale-romanum/editions"
    / "1922-tours-mame-editio-quarta-iuxta-typicam"
)
ARTIFACT_PATH = EDITION_DIR / "artifacts/ia-scan-pdf-9873693a/artifact.toml"
PASSAGES = EDITION_DIR / "passages"
CALENDAR = ROOT / "src/sources/calendars/postconciliar/propers.yaml"
PROPERS_GUIDANCE = ROOT / "guidance/propers-for-agents.md"
ACQUISITION = (
    ROOT
    / "src/sources/inventories/postconciliar-sanctoral-acquisition-v1.toml"
)
# Edition records are packed since 2026-12-12 (ae175ad49e).
STRUCTURE_EDITION = (
    "catholic-church/missale-romanum/1922-1922-tours-mame-editio-quarta-iuxta-typicam.json"
)

EDITION_ID = (
    "edition.catholic-church.missale-romanum."
    "1922-tours-mame-editio-quarta-iuxta-typicam"
)
ARTIFACT_ID = (
    "artifact.catholic-church.missale-romanum."
    "1922-tours-mame-editio-quarta-iuxta-typicam.ia-scan-pdf-9873693a"
)
DIGEST = "9873693a2937c6a573ed050351b30c545b7464b87b06390785e504fb0aac7005"


def load(path: Path) -> dict:
    with path.open("rb") as handle:
        return tomllib.load(handle)


class Mame1922WitnessTests(unittest.TestCase):
    def test_exact_printing_is_not_misregistered_as_the_typical_edition(self) -> None:
        edition = load(EDITION_DIR / "edition.toml")

        self.assertEqual(edition["id"], EDITION_ID)
        self.assertEqual(edition["work_id"], "work.catholic-church.missale-romanum")
        self.assertEqual(edition["date"], "1922")
        self.assertIn("Alfred Mame", edition["publication"])
        self.assertIn("Editio quarta juxta typicam Vaticanam", edition["publication"])
        self.assertIn("not a typical edition", edition["authority"])
        self.assertNotEqual(
            edition["id"],
            "edition.catholic-church.missale-romanum.vatican-typica-1920",
        )

    def test_whole_pdf_identity_and_rights_are_exact(self) -> None:
        artifact = load(ARTIFACT_PATH)

        self.assertEqual(artifact["schema"], 2)
        self.assertEqual(artifact["id"], ARTIFACT_ID)
        self.assertEqual(artifact["edition_id"], EDITION_ID)
        self.assertEqual(artifact["storage"], "remote")
        self.assertEqual(artifact["rights_status"], "public-domain")
        self.assertEqual(artifact["rights_jurisdiction"], "United States")
        self.assertEqual(artifact["sha256"], DIGEST)
        self.assertEqual(artifact["byte_size"], 51_720_493)
        self.assertEqual(artifact["page_count"], 1_162)
        self.assertEqual(
            artifact["source_url"],
            "https://archive.org/download/missaleromanum0000unse/"
            "missaleromanum0000unse.pdf",
        )
        # Rationale corrected 2026-10-26 (8d7e3b301) with an unchanged
        # public-domain outcome: workflows/reviews/missal-reader-completion-2026-10-26/
        # mame-rights-rationale-correction.json, installed by the accepted
        # latin-twelve-admission-adoption.json. The withdrawn pre-1996 premise stays out.
        self.assertIn("no remaining United States copyright term in 2026", artifact["rights_basis"])
        self.assertNotIn("no subsisting term to restore", artifact["rights_basis"])
        self.assertIn("not Internet Archive availability", artifact["rights_basis"])

    def test_visual_passage_bounds_keep_universal_and_appendix_claims_apart(
        self,
    ) -> None:
        expected = {
            "title-imprint-and-conformity.toml": [[13, 13], [15, 15]],
            "may-20-to-25-universal-sanctoral.toml": [[712, 713]],
            "saint-bede-venerable.toml": [[715, 716]],
            "saint-rita-cascia-pro-aliquibus-locis.toml": [[1109, 1111]],
        }
        passages = {name: load(PASSAGES / name) for name in expected}

        for name, ranges in expected.items():
            with self.subTest(passage=name):
                passage = passages[name]
                self.assertEqual(passage["artifact_id"], ARTIFACT_ID)
                self.assertEqual(passage["artifact_sha256"], DIGEST)
                self.assertEqual(passage["artifact_page_ranges"], ranges)
                self.assertEqual(
                    passage["states"],
                    ["cataloged", "acquired", "inspected", "verified"],
                )
                self.assertEqual(passage["verified_on"], "2026-08-27")
                self.assertNotIn("text", passage)

        universal = passages["may-20-to-25-universal-sanctoral.toml"]["context"]
        rita = passages["saint-rita-cascia-pro-aliquibus-locis.toml"]["context"]
        bede = passages["saint-bede-venerable.toml"]["context"]
        self.assertIn("no 22 May entry", universal)
        self.assertIn("This is not an absence from the book", universal)
        self.assertIn("Missae pro aliquibus locis", rita)
        for oration in ("Collect", "Secret", "Postcommunion"):
            self.assertIn(oration, rita)
        self.assertIn("Collect, Secret, and Postcommunion", bede)
        for context in (rita, bede):
            self.assertIn("does not establish identity", context)

    def test_postconciliar_records_bind_findings_without_importing_prayers(self) -> None:
        calendar = CALENDAR.read_text(encoding="utf-8")
        calendar_data = yaml.safe_load(calendar)
        masses = {
            mass["key"]: mass
            for section in calendar_data["sections"].values()
            for mass in section["masses"]
        }
        acquisition = load(ACQUISITION)
        mame = next(
            row
            for row in acquisition["works"]
            if row["id"] == "missale-romanum-1922-mame"
        )

        self.assertEqual(mame["registered_as"], ARTIFACT_ID)
        self.assertTrue(mame["surveyed"])
        self.assertTrue(mame["redistributable"])
        self.assertFalse(mame["landed"])
        self.assertIn("Exact target-edition collation remains open", mame["why_not"])
        self.assertIn(
            "acquisition question for Bede and Rita is closed",
            acquisition["open_items"]["historical_oration_collation"],
        )
        rita = masses["saint-rita-cascia-religious"]
        bede_notes = masses["saint-bede-venerable-priest-doctor-church"]["notes"]
        fatima = masses["our-lady-fatima"]
        # Since 2026-11-24 (da95b1f251) the notes of Rita and Fatima name the
        # 2002 Missal, which has a proper Collect for each, and Rita's no longer
        # names the 1922 antecedent. That finding stands in the acquisition
        # record and the passage itself. The Collects are held and withheld:
        # neither their words nor a historical prayer may stand in the calendar.
        self.assertIn(
            "Rita in Missae pro aliquibus locis",
            " ".join(acquisition["open_items"]["historical_oration_collation"].split()),
        )
        for mass in (rita, fatima):
            with self.subTest(mass=mass["key"]):
                self.assertIn("2002 Missal supplies a proper Collect", mass["notes"])
                self.assertIn("complete 2008 formulary remains unverified", mass["notes"])
                self.assertEqual([proper["name"] for proper in mass["propers"]], ["Collect"])
                collect = mass["propers"][0]
                self.assertEqual(collect["text_status"]["state"], "unavailable")
                self.assertEqual(collect["text_status"]["body_status"], "held-unpublished")
                self.assertEqual(
                    [reason["kind"] for reason in collect["text_status"]["reasons"]],
                    ["rights-withheld"],
                )
                self.assertFalse({"text", "translations", "incipit"} & set(collect))
        self.assertIn(
            "1922-tours-mame-editio-quarta-iuxta-typicam.saint-bede-venerable",
            bede_notes,
        )
        self.assertNotIn("1922-tours-mame", fatima["notes"])
        self.assertIn("no prayer body is imported", bede_notes)

    def test_browser_source_binding_is_identity_only(self) -> None:
        structure = read_edition(STRUCTURE_EDITION, ROOT)

        self.assertEqual(structure["edition"]["id"], EDITION_ID)
        # Four passages were registered with the witness on 2026-08-27
        # (598e6da6e) and a fifth on 2026-08-28 (f96727106). The 1962 Latin
        # witness backfill of 2026-09-03/04 added forty (694129798, ba31b45d0,
        # 7ceab2f2a, 8e8b5575b) and 3c886a866 rebuilt the projection over them.
        # The 2026-10-01 page readings added the Seven Sorrows and Hilary
        # Secrets and Angela Merici's orations as three further identity-only
        # witnesses. They do not make the remote facsimile payload readable.
        # 2026-10-19 (C3 1962 Pentecost) added two: the Pentecost chants and
        # readings, and the Pentecost Preface and proper Canon forms.
        # 2026-10-20..26 missal-reader recoveries (0c66f19e3 through da270a039)
        # added 125, and the All Saints research evidence (9ff79af29) six.
        tracked = sorted(PASSAGES.glob("*.toml"))
        # The Order of Mass registered from this printing on 2026-12-23 adds 83:
        # one passage for each of its 82 units and one for the page facsimile.
        # Holy Week before 1955 (2026-12-23) and the older Latin of prayers and
        # antiphons (2026-12-24, b5da6910f5 and others) keep adding to them, so
        # 264 is the least there may be; the lists themselves are compared below.
        self.assertGreaterEqual(len(tracked), 264)
        recoveries = {
            "comm-septem-dolorum-beatae-mariae-virginis-orations.toml": "artifact PDF p. 677",
            "s-hilarii-episcopi-confessoris-ecclesiae-doctoris-orations.toml": "artifact PDF p. 904",
            "s-angelae-mericiae-virginis-orations.toml": "artifact PDF p. 719",
        }
        for filename, locus in recoveries.items():
            with self.subTest(recovery=filename):
                passage = load(PASSAGES / filename)
                self.assertEqual(passage["artifact_id"], ARTIFACT_ID)
                self.assertEqual(passage["artifact_sha256"], DIGEST)
                self.assertEqual(passage["verified_on"], "2026-10-01")
                self.assertIn(locus, passage["locus"])
        self.assertEqual(
            sorted(passage["id"] for passage in structure["passages"]),
            sorted(load(path)["id"] for path in tracked),
        )
        # Since 2026-10-20 most new passages bind bounded derivative artifacts
        # of this edition rather than the whole PDF. Each binding must match its
        # tracked passage record; the whole remote PDF (at first 57 passages: the
        # 50 above plus seven from 0c66f19e3, 2eee59d23, e7b48b050 and f3f59d483;
        # more since 2026-12-23) stays
        # identity-only, and only tracked public-domain derivatives are readable.
        self.assertEqual(
            {passage["id"]: passage["artifact_id"] for passage in structure["passages"]},
            {load(path)["id"]: load(path)["artifact_id"] for path in tracked},
        )
        artifacts = {
            record["id"]: record
            for record in map(load, (EDITION_DIR / "artifacts").glob("*/artifact.toml"))
        }
        whole = [p for p in structure["passages"] if p["artifact_id"] == ARTIFACT_ID]
        self.assertGreaterEqual(len(whole), 57)
        for passage in whole:
            self.assertFalse(passage["readable"])
            self.assertEqual(passage["withheld"], "storage")
            self.assertNotIn("text", passage)
            self.assertNotIn("text_path", passage)
        for passage in structure["passages"]:
            artifact = artifacts[passage["artifact_id"]]
            self.assertEqual(artifact["edition_id"], EDITION_ID)
            self.assertEqual(artifact["rights_status"], "public-domain")
            if passage["readable"]:
                self.assertEqual(artifact["storage"], "tracked")

    def test_guidance_closes_acquisition_without_claiming_target_collation(self) -> None:
        guidance = PROPERS_GUIDANCE.read_text(encoding="utf-8")

        self.assertIn(
            "31 of 53 now have a located public-domain historical source", guidance
        )
        self.assertIn("0 remain undecided as acquisition questions", guidance)
        self.assertIn("Target-edition\ncollation is a separate gate", guidance)
        self.assertIn("[79]-[81]", guidance)
        self.assertNotIn("WITH NO FULL-TEXT ARTIFACT", guidance)


if __name__ == "__main__":
    unittest.main()
