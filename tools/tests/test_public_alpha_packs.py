"""Tests for packed Bible books, packed propers validation, and Catena->Sources pack joins."""

from __future__ import annotations

import hashlib
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

REPOSITORY = Path(__file__).resolve().parents[2]
if str(REPOSITORY / "scripts") not in sys.path:
    sys.path.insert(0, str(REPOSITORY / "scripts"))

from _gzip_packs import bucket_name, canonical_json_bytes, gzip_bytes, write_gzip_json

try:
    from .test_public_alpha_quarantine import install_test_quarantine
except ImportError:
    from test_public_alpha_quarantine import install_test_quarantine


def _compact(payload: object) -> str:
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


class PublicAlphaPacksTest(unittest.TestCase):
    def setUp(self) -> None:
        scratch = Path(os.environ.get(
            "PUBLIC_ALPHA_PACKS_TEST_SCRATCH", ".scratch/tests/public-alpha-packs"
        ))
        if not scratch.is_absolute():
            scratch = REPOSITORY / scratch
        scratch.mkdir(parents=True, exist_ok=True)
        temporary = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        loader = importlib.machinery.SourceFileLoader(
            "test_public_alpha_packs_tool", str(REPOSITORY / "tools/public-alpha")
        )
        spec = importlib.util.spec_from_loader(loader.name, loader)
        self.assertIsNotNone(spec)
        self.tool = importlib.util.module_from_spec(spec)
        loader.exec_module(self.tool)
        self.tool.ROOT = self.root
        self.quarantined = "PROJECT-CREATED QUARANTINED PACKS TEST PAYLOAD"
        install_test_quarantine(self.tool, self.root, self.quarantined)
        for directory in self.tool.WEB_BROWSER_DIRECTORIES:
            self.write(f"src/web/browser/{directory}/fixture.css", b"/* fixture */\n")
        self.write_json("src/web/data/bibles.json", {
            "bibles": [{"id": "douay-rheims", "numbering": "vulgate"}],
        })
        self.write_json("src/sources/bibles/douay-rheims/chapters/Gen/1.json", {
            "book": "Gen", "chapter": 1, "verses": {"1": "In the beginning"},
        })

    def write(self, relative: str, data: bytes) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def write_json(self, relative: str, payload: object) -> Path:
        return self.write(relative, (_compact(payload) + "\n").encode("utf-8"))

    def write_gz_json(self, relative: str, payload: object) -> Path:
        path = self.root / relative
        write_gzip_json(path, payload)
        return path

    def make_packed_propers(self, *, extra_mass_in_pack: bool = False, mutate_mass=None) -> None:
        calendar = "roman-1962"
        mass = {
            "key": "pentecost-sunday",
            "name": "Pentecost Sunday",
            "kind": "sunday",
            "season": "paschaltide",
            "date": None,
            "common_from": None,
            "common_sets": [],
            "takes_from": None,
            "registry": None,
            "text_status": "available",
            "coverage": {"denominator": "represented-units", "languages": []},
            "propers": [{
                "name": "Collect",
                "text": "Deus, qui hodierna die",
                "translations": [{"lang": "en", "text": "O God, who on this day", "rights": "public-domain"}],
            }],
        }
        if mutate_mass is not None:
            mutate_mass(mass)
        structure = {
            "schema": "triptych-propers-structure/v1",
            "calendar": calendar,
            "edition": "Missale Romanum 1962",
            "edition_short": "1962",
            "numbering": "vulgate",
            "translations": [],
            "languages": ["la", "en"],
            "coverage": {"denominator": "represented-units", "languages": []},
            "masses": [mass],
        }
        structure_body = _compact(structure) + "\n"
        source_sha256 = hashlib.sha256(structure_body.encode("utf-8")).hexdigest()
        mass_packs = {
            "schema": "triptych-hash-packs/v1",
            "buckets": 16,
            "prefix": f"structure/propers/mass-packs/{calendar}/",
            "suffix": ".json.gz",
        }
        reader_unsigned = dict(
            structure,
            reader_index=True,
            source_sha256=source_sha256,
            mass_packs=mass_packs,
            masses=[{
                **{k: v for k, v in mass.items() if k != "propers"},
                "payload": f"structure/propers/mass/{calendar}/{mass['key']}.json",
            }],
        )
        generation = hashlib.sha256((_compact(reader_unsigned) + "\n").encode("utf-8")).hexdigest()
        reader = dict(reader_unsigned, generation=generation)
        catalog = {
            "schema": "triptych-propers-read-catalog/v1",
            "calendar": calendar,
            "generation": generation,
            "structure": {k: v for k, v in structure.items() if k != "masses"},
            "masses": [{
                "key": mass["key"],
                "name": mass["name"],
                "kind": mass["kind"],
                "season": mass["season"],
                "date": mass["date"],
                "listing": mass.get("listing"),
                "coverage": mass["coverage"],
                "forms": [],
            }],
        }
        envelope = {
            "schema": "triptych-propers-read-mass/v1",
            "calendar": calendar,
            "generation": generation,
            "mass": mass,
        }
        bucket = bucket_name(mass["key"], 16)
        pack = {mass["key"]: envelope}
        if extra_mass_in_pack:
            pack["rogue-mass"] = envelope
        self.write(f"src/web/data/structure/propers/{calendar}.json.gz", gzip_bytes(structure_body.encode("utf-8")))
        self.write_gz_json(f"src/web/data/structure/propers/reader/{calendar}.json.gz", reader)
        self.write_gz_json(f"src/web/data/structure/propers/catalog/{calendar}.json.gz", catalog)
        self.write_gz_json(f"src/web/data/structure/propers/mass-packs/{calendar}/{bucket}.json.gz", pack)
        self.write_json("src/web/data/structure/propers/index.json", {
            "default": calendar,
            "missals": [{
                "id": calendar,
                "edition": structure["edition"],
                "edition_short": structure["edition_short"],
                "structure_file": f"structure/propers/{calendar}.json.gz",
                "read_payload": {
                    "catalog": f"structure/propers/catalog/{calendar}.json.gz",
                    "mass_prefix": f"structure/propers/mass/{calendar}/",
                    "mass_packs": mass_packs,
                },
                "reader_index": True,
                "reader_file": f"structure/propers/reader/{calendar}.json.gz",
            }],
        })

    def test_packed_propers_passes_validation_and_rejects_extra_or_restricted_entries(self) -> None:
        self.make_packed_propers()
        copied = self.tool.web_data_files()
        bucket = bucket_name("pentecost-sunday", 16)
        self.assertIn(f"browse/structure/propers/mass-packs/roman-1962/{bucket}.json.gz", copied)

        self.make_packed_propers(extra_mass_in_pack=True)
        with self.assertRaisesRegex(self.tool.ReleaseError, "extra Masses"):
            self.tool.web_data_files()

        self.make_packed_propers(
            mutate_mass=lambda m: m["propers"][0]["translations"][0].update({"rights": "permission"})
        )
        with self.assertRaisesRegex(self.tool.ReleaseError, "permission-scoped rights"):
            self.tool.web_data_files()

    def test_catena_apparatus_pack_requires_matching_sources_text_pack_entry(self) -> None:
        passage_id = "passage.augustine.confessions.test.1"
        apparatus_bucket = bucket_name(passage_id, 128)
        text_bucket = bucket_name(passage_id, 512)
        self.write_json("src/web/data/structure/catena/index.json", {
            "apparatus_packs": {
                "schema": "triptych-hash-packs/v1",
                "buckets": 128,
                "prefix": "structure/catena/apparatus-packs/",
                "suffix": ".json.gz",
            },
            "text_packs": {
                "schema": "triptych-hash-packs/v1",
                "buckets": 512,
                "prefix": "structure/sources/text-packs/",
                "suffix": ".json.gz",
            },
            "canon": [],
        })
        self.write_gz_json(
            f"src/web/data/structure/catena/apparatus-packs/{apparatus_bucket}.json.gz",
            {passage_id: {"id": passage_id, "acknowledgement": "test"}},
        )
        self.write_gz_json(
            f"src/web/data/structure/sources/text-packs/{text_bucket}.json.gz",
            {passage_id: {"id": passage_id, "text": "In principio fecit Deus"}},
        )
        output = self.root / "assembled"
        with mock.patch.object(self.tool, "web_browser_pages", return_value={}):
            self.tool.assemble_web_data(output, True, {})
        self.assertEqual(self.tool.verify_web_data(output), [])

        # Removing the passage text from sources breaks cross-family verification.
        write_gzip_json(
            output / f"browse/structure/sources/text-packs/{text_bucket}.json.gz",
            {},
        )
        errors = self.tool.verify_web_data(output)
        self.assertTrue(any("absent from sources text packs" in err and passage_id in err for err in errors), errors)

        # Duplicating canonical text inside catena apparatus packs is refused.
        write_gzip_json(
            output / f"browse/structure/catena/apparatus-packs/{apparatus_bucket}.json.gz",
            {passage_id: {"id": passage_id, "text": "duplicated text"}},
        )
        errors = self.tool.verify_web_data(output)
        self.assertTrue(any("must not duplicate canonical passage text" in err for err in errors), errors)

    def test_unpublishable_edition_under_books_is_rejected(self) -> None:
        output = self.root / "assembled-unpub"
        with mock.patch.object(self.tool, "web_browser_pages", return_value={}):
            self.tool.assemble_web_data(output, True, {})
        write_gzip_json(output / "browse/unoffered/books/Gen.json.gz", {"chapters": {}})
        errors = self.tool.verify_web_data(output)
        self.assertTrue(any("unpublishable editions" in err and "unoffered" in err for err in errors), errors)


if __name__ == "__main__":
    unittest.main()
