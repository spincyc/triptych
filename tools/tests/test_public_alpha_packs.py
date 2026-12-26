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

from _gzip_packs import MASS_PACKS_BUCKETS, bucket_name, bucket_name_at, canonical_json_bytes, gzip_bytes, write_gzip_json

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

    def make_packed_propers(self, *, extra_mass_in_pack: bool = False, mutate_mass=None, stray=None) -> None:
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
            "buckets": MASS_PACKS_BUCKETS,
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
                "titles": mass.get("titles"),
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
        bucket = bucket_name(mass["key"], MASS_PACKS_BUCKETS)
        pack = {mass["key"]: envelope}
        if extra_mass_in_pack:
            pack["rogue-mass"] = envelope
        self.write(f"src/web/data/structure/propers/{calendar}.json.gz", gzip_bytes(structure_body.encode("utf-8")))
        self.write_gz_json(f"src/web/data/structure/propers/reader/{calendar}.json.gz", reader)
        self.write_gz_json(f"src/web/data/structure/propers/catalog/{calendar}.json.gz", catalog)
        # Every bucket is a file; those without a Mass are empty.
        for index in range(MASS_PACKS_BUCKETS):
            name = bucket_name_at(index, MASS_PACKS_BUCKETS)
            body = pack if name == bucket else stray if stray and index == 0 else {}
            self.write_gz_json(f"src/web/data/structure/propers/mass-packs/{calendar}/{name}.json.gz", body)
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
        bucket = bucket_name("pentecost-sunday", MASS_PACKS_BUCKETS)
        self.assertIn(f"browse/structure/propers/mass-packs/roman-1962/{bucket}.json.gz", copied)

        self.make_packed_propers(extra_mass_in_pack=True)
        with self.assertRaisesRegex(self.tool.ReleaseError, "extra Masses"):
            self.tool.web_data_files()

        self.make_packed_propers(stray={"rogue-mass": {}})
        with self.assertRaisesRegex(self.tool.ReleaseError, "extra Masses"):
            self.tool.web_data_files()

        self.make_packed_propers(
            mutate_mass=lambda m: m["propers"][0]["translations"][0].update({"rights": "permission"})
        )
        with self.assertRaisesRegex(self.tool.ReleaseError, "permission-scoped rights"):
            self.tool.web_data_files()

    def replaced(self, data: Path, relative: str, body: object) -> Path:
        """A copy of a data root with one plain file changed."""
        import shutil
        copy = Path(tempfile.mkdtemp(dir=self.root)) / "browse"
        shutil.copytree(data, copy)
        (copy / relative).write_text(json.dumps(body), encoding="utf-8")
        return copy

    def test_a_catena_index_without_a_word_index_is_refused(self) -> None:
        data = self.root / "only-an-index"
        self.assertEqual(self.tool._verify_catena_search(data), [])
        (data / "structure/catena").mkdir(parents=True)
        (data / "structure/catena/index.json").write_text("{}")
        self.assertEqual(self.tool._verify_catena_search(data), ["structure/catena/search/index.json is missing"])

    def test_every_catena_passage_has_its_words_once_where_both_pages_look(self) -> None:
        passage_id = "passage.augustine.confessions.test.1"
        chapter = "structure/catena/chapters/01-gen/001.json.gz"
        part = "structure/catena/parts/01-gen/001-1.json.gz"
        bucket = f"structure/sources/text-packs/{bucket_name(passage_id, 256)}.json.gz"
        self.write_json("src/web/data/structure/catena/index.json", {
            "chapter_digits": 3,
            "chapter_packs": {"schema": "triptych-catena-chapter-packs/v1",
                              "prefix": "structure/catena/chapters/", "suffix": ".json.gz"},
            "text_parts": {"schema": "triptych-catena-text-parts/v1",
                           "prefix": "structure/catena/parts/", "suffix": ".json.gz"},
            "canon": [],
            "held": [{"token": "Gen", "path": "structure/catena/01-gen/", "present": [1]}],
        })
        self.write_json("src/web/data/structure/sources/index.json", {
            "text_packs": {"schema": "triptych-hash-packs/v1", "buckets": 256,
                           "prefix": "structure/sources/text-packs/", "suffix": ".json.gz"},
        })
        row = {"id": passage_id, "part": "01-gen/001-1"}
        words = {"id": passage_id, "text": "In principio fecit Deus", "acknowledgement": "test"}
        sound = {chapter: {"fragments": [row]}, part: {passage_id: words}, bucket: {passage_id: {"part": part}}}
        for relative, body in sound.items():
            self.write_gz_json(f"src/web/data/{relative}", body)
        output = self.root / "assembled"
        with mock.patch.object(self.tool, "web_browser_pages", return_value={}):
            self.tool.assemble_web_data(output, True, {})
        # The word index has its own tests, on a real build; here, that its fault is a fault of the artifact.
        search = mock.patch.object(self.tool, "_verify_catena_search", return_value=["the index is stale"])
        with search:
            self.assertEqual(self.tool.verify_web_data(output), ["the index is stale"])
        search = mock.patch.object(self.tool, "_verify_catena_search", return_value=[])
        search.start()
        self.addCleanup(search.stop)
        import _gzip_packs
        inspect_pack = mock.Mock()
        with self.tool.held_repository_inputs():
            self.tool.web_data_files()  # Source validation has its own independent read.
            with mock.patch.object(_gzip_packs, "gunzip_bytes", wraps=_gzip_packs.gunzip_bytes) as read:
                self.assertEqual(self.tool.verify_web_data(output, inspect_pack=inspect_pack), [])
            compressed_reads = [call for call in read.call_args_list if _gzip_packs.is_gzip(call.args[0])]
            self.assertEqual(len(compressed_reads), 3)
            self.assertEqual({call.args[0] for call in inspect_pack.call_args_list},
                             {f"browse/{relative}" for relative in sound})

        def errors_with(relative, body):
            path = output / "browse" / relative
            held = path.read_bytes()
            path.write_bytes(body) if isinstance(body, bytes) else write_gzip_json(path, body)
            try:
                return self.tool.verify_web_data(output)
            finally:
                path.write_bytes(held)

        # Reusing the Catena join's JSON cannot bypass Scripture validation.
        errors = errors_with(part, {passage_id: {
            **words, "token": "Gen", "loci": {"vulgate": [{"chapter": 0}]}}})
        self.assertTrue(any("invalid chapter for Gen" in error for error in errors), errors)
        for invalid in (gzip_bytes(b'{"bad": "\xff"}'), gzip_bytes(b'{"bad":'), gzip_bytes(b"{}")[:-1]):
            errors = errors_with(part, invalid)
            self.assertTrue(any("cannot read" in error and "001-1.json.gz" in error for error in errors), errors)

        for told, relative, body in (
            ("hold passages without words", part, {passage_id: {**words, "text": " "}}),
            ("name a text part that does not hold them", part, {}),
            ("name a text part that does not hold them", chapter, {"fragments": [{**row, "part": "01-gen/001-2"}]}),
            ("hold passages no chapter shows", chapter, {"fragments": []}),
            ("sources text packs do not point to", bucket, {}),
            ("sources text packs do not point to", bucket, {passage_id: words}),
            ("point to a part that does not hold the passage", bucket, {passage_id: {"part": part + "x"}}),
            ("neither words nor a pointer", bucket, {passage_id: {"part": part}, "passage.other": {"id": "x"}}),
        ):
            with self.subTest(told=told, relative=relative):
                errors = errors_with(relative, body)
                self.assertTrue(any(told in error for error in errors), errors)

        # An index that names no place for the chapters or the words says so, whatever else it names.
        for relative, name in (("structure/catena/index.json", "chapter_packs"), ("structure/catena/index.json", "text_parts"),
                               ("structure/sources/index.json", "text_packs")):
            index = json.loads((output / "browse" / relative).read_bytes())
            del index[name]
            with self.subTest(lost=name):
                self.assertIn(f"{relative}: missing {name} descriptor",
                              self.tool._verify_catena_text_parts(self.replaced(output / "browse", relative, index)))
        old = self.replaced(output / "browse", "structure/catena/index.json", {"canon": [], "held": [], "text_packs": {}})
        self.assertEqual(self.tool._verify_catena_text_parts(old),
                         ["structure/catena/index.json: missing chapter_packs descriptor"])

        missing = output / "browse" / chapter
        missing.rename(missing.with_name("002.json.gz"))
        errors = self.tool.verify_web_data(output)
        self.assertTrue(any("chapter shards missing" in error for error in errors), errors)
        self.assertTrue(any("the index does not record" in error for error in errors), errors)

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

        self.tool.validate_deployment_target(
            auth, "github-pages",
            topology={
                **{f"f{i}.bin": fake_stat(10_000_000) for i in range(84)},
                "tail.bin": fake_stat(9_999_999),
            },
        )
        with self.assertRaisesRegex(self.tool.ReleaseError, "uncompressed site size"):
            self.tool.validate_deployment_target(
                auth, "github-pages",
                topology={f"f{i}.bin": fake_stat(10_000_000) for i in range(85)},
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

        warnings, errors = budget.evaluate_budget(dict(metrics, total_bytes=849_999_999))
        self.assertTrue(any("uncompressed site size" in warning for warning in warnings))
        self.assertEqual(errors, [])
        _, bad_uncompressed = budget.evaluate_budget(dict(metrics, total_bytes=850_000_000))
        self.assertTrue(any("uncompressed site size" in err for err in bad_uncompressed), bad_uncompressed)

        warnings, errors = budget.evaluate_budget(dict(metrics, tar_gz_bytes=599_999_999))
        self.assertTrue(any("compressed Pages tar.gz" in warning for warning in warnings))
        self.assertEqual(errors, [])
        bad_metrics = dict(metrics, tar_gz_bytes=600_000_000)
        _, bad_errors = budget.evaluate_budget(bad_metrics)
        self.assertTrue(any("compressed Pages tar.gz" in err for err in bad_errors), bad_errors)


if __name__ == "__main__":
    unittest.main()
