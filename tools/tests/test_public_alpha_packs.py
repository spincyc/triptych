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
        import _gzip_packs
        inspect_pack = mock.Mock()
        with self.tool.held_repository_inputs():
            self.tool.web_data_files()  # Source validation has its own independent read.
            with mock.patch.object(_gzip_packs, "gunzip_bytes", wraps=_gzip_packs.gunzip_bytes) as read:
                self.assertEqual(self.tool.verify_web_data(output, inspect_pack=inspect_pack), [])
            compressed_reads = [call for call in read.call_args_list if _gzip_packs.is_gzip(call.args[0])]
            self.assertEqual(len(compressed_reads), 2)
            self.assertEqual(inspect_pack.call_count, 2)
            self.assertEqual({call.args[0] for call in inspect_pack.call_args_list}, {
                f"browse/structure/catena/apparatus-packs/{apparatus_bucket}.json.gz",
                f"browse/structure/sources/text-packs/{text_bucket}.json.gz",
            })

        # Reusing the Catena join's JSON cannot bypass Scripture validation.
        source_pack = output / f"browse/structure/sources/text-packs/{text_bucket}.json.gz"
        write_gzip_json(source_pack, {passage_id: {
            "text": "In principio", "token": "Gen", "loci": {"vulgate": [{"chapter": 0}]},
        }})
        errors = self.tool.verify_web_data(output)
        self.assertTrue(any("invalid chapter for Gen" in error for error in errors), errors)
        for invalid in (gzip_bytes(b'{"bad": "\xff"}'), gzip_bytes(b'{"bad":'), gzip_bytes(b"{}")[:-1]):
            source_pack.write_bytes(invalid)
            errors = self.tool.verify_web_data(output)
            self.assertTrue(any("cannot read" in error and source_pack.name in error for error in errors), errors)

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

    def test_pages_deployment_target_enforces_artifact_budgets(self) -> None:
        import stat as stat_mod
        from types import SimpleNamespace

        def fake_stat(size: int):
            return SimpleNamespace(st_mode=stat_mod.S_IFREG | 0o644, st_size=size)

        auth = {"conditions": []}
        ok_topo = {
            "index.html": fake_stat(1024),
            "PUBLICATION-MANIFEST.json": fake_stat(100_000),
            "SHA256SUMS": fake_stat(100_000),
        }
        self.tool.validate_deployment_target(auth, "github-pages", topology=ok_topo)

        with self.assertRaisesRegex(self.tool.ReleaseError, "uncompressed site size"):
            self.tool.validate_deployment_target(
                auth, "github-pages",
                topology={f"f{i}.bin": fake_stat(10_000_000) for i in range(81)},
            )
        with self.assertRaisesRegex(self.tool.ReleaseError, "site file count"):
            self.tool.validate_deployment_target(
                auth, "github-pages",
                topology={f"f{i}.txt": fake_stat(1) for i in range(20_000)},
            )
        with self.assertRaisesRegex(self.tool.ReleaseError, "single-file limit"):
            self.tool.validate_deployment_target(
                auth, "github-pages",
                topology={"huge.bin": fake_stat(20_000_000)},
            )
        with self.assertRaisesRegex(self.tool.ReleaseError, "PUBLICATION-MANIFEST.json"):
            self.tool.validate_deployment_target(
                auth, "github-pages",
                topology={"PUBLICATION-MANIFEST.json": fake_stat(5_000_000)},
            )
        with self.assertRaisesRegex(self.tool.ReleaseError, "SHA256SUMS"):
            self.tool.validate_deployment_target(
                auth, "github-pages",
                topology={"SHA256SUMS": fake_stat(5_000_000)},
            )

    def test_pages_budget_script_measures_tar_gz_and_enforces_limits(self) -> None:
        loader = importlib.machinery.SourceFileLoader(
            "test_pages_budget_script",
            str(REPOSITORY / ".github/scripts/check-pages-artifact-budget.py"),
        )
        spec = importlib.util.spec_from_loader(loader.name, loader)
        budget = importlib.util.module_from_spec(spec)
        loader.exec_module(budget)

        site = self.root / "budget-site"
        (site / "browse").mkdir(parents=True)
        (site / "index.html").write_text("<html>ok</html>\n", encoding="utf-8")
        (site / "PUBLICATION-MANIFEST.json").write_text("{}\n", encoding="utf-8")
        (site / "SHA256SUMS").write_text("0" * 64 + "  index.html\n", encoding="utf-8")
        (site / "browse/a.json.gz").write_bytes(gzip_bytes(b'{"a":1}\n'))

        metrics = budget.measure_site(site, measure_tar_gz=True)
        self.assertEqual(metrics["total_files"], 4)
        self.assertGreater(metrics["tar_gz_bytes"], 0)
        warnings, errors = budget.evaluate_budget(metrics)
        self.assertEqual((warnings, errors), ([], []))
        summary = budget.format_summary_markdown(metrics, warnings, errors)
        self.assertIn("Compressed tar.gz", summary)

        warnings, errors = budget.evaluate_budget(dict(metrics, tar_gz_bytes=599_999_999))
        self.assertTrue(any("compressed Pages tar.gz" in warning for warning in warnings))
        self.assertEqual(errors, [])
        bad_metrics = dict(metrics, tar_gz_bytes=600_000_000)
        _, bad_errors = budget.evaluate_budget(bad_metrics)
        self.assertTrue(any("compressed Pages tar.gz" in err for err in bad_errors), bad_errors)

    def test_browser_products_enforces_manifest_size_and_file_count_budgets(self) -> None:
        import _browser_products as bp
        bp._check_manifest_size(b"x" * 1000)
        with self.assertRaisesRegex(bp.ProductError, "exceeds limit"):
            bp._check_manifest_size(b"x" * bp.MANIFEST_BYTES_FAIL)
        with mock.patch.object(bp, "PRODUCT_FILES_FAIL", 1):
            recipe = {
                "id": "demo", "version": 1, "output_prefixes": ["demo"],
                "argv": ["tools/demo"], "input_trees": [], "input_files": [],
                "exclude_paths": [], "delivery": "browser-data",
            }
            inputs_body = {
                "schema": bp.INPUT_SCHEMA, "content": "0" * 64, "rights": "0" * 64,
                "generator": "0" * 64, "lock": "0" * 64, "membership": "0" * 64, "count": 0,
            }
            inputs = {**inputs_body, "sha256": bp._sha(bp._json(inputs_body))}
            files = {"demo/a.json": {"sha256": "0" * 64, "bytes": 2}}
            product = {
                "id": "demo", "inputs": inputs, "files": files, "count": 1, "bytes": 2,
                "path_set_sha256": bp._sha(bp._json(sorted(files))),
            }
            product["key"] = bp.family_identity(product, [recipe])
            manifest = {
                "schema": bp.SCHEMA,
                "inputs": bp._aggregate({"demo": inputs}),
                "recipes": [recipe],
                "products": [product],
                "proof": bp.PROOF,
                "editorial_approval": False,
            }
            with self.assertRaisesRegex(bp.ProductError, "exceeding limit"):
                bp._validate_manifest(manifest, current_recipes=False)
            # Migration path (`enforce_budgets=False`) still admits legacy manifests.
            bp._validate_manifest(manifest, current_recipes=False, enforce_budgets=False)


if __name__ == "__main__":
    unittest.main()
