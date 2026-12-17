"""A previous Sources pack can save compression only after a strict replay."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.tests.test_source_reader_structure import reader
import _browser_product_recipes as recipes
import _gzip_packs as packs


class SourcePackTests(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / ".scratch/readerpack"
        scratch.mkdir(parents=True, exist_ok=True)
        temporary = tempfile.TemporaryDirectory(dir=scratch)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.work = dict(id="work.test", title="Work", author="Author", category="treatise",
                         languages=["la"], alternate_titles=[], description=None)
        self.passage = dict(id="passage.test", locus="1", reading=dict(
            readable=True, source="inline", text="In princípio.", rights="public-domain"))
        self.edition = dict(id="edition.test", title="Edition", language="la", date="1918",
                            year=1918, directory="editions/test/", file="1918.json", artifacts=[],
                            editors=[], translators=[], authority=None, jurisdiction=None,
                            publication=None, passages=[self.passage])
        self.work["editions"] = [self.edition]
        self.enterContext(patch.object(reader, "ROOT", self.root))
        self.enterContext(patch.object(reader, "load", return_value=SimpleNamespace(root=self.root)))
        self.enterContext(patch.object(reader, "corpus", return_value=[self.work]))

    def build(self, name, candidates=None, **options):
        out = self.root / name
        args = argparse.Namespace(**{"out": out, "strict": True, "check": False, **options})
        reader.run_structure(args, cached_source_packs=candidates)
        return {path.relative_to(out).as_posix(): path for path in out.rglob("*-packs/*.json.gz")}

    def test_text_pack_groups_languages_without_changing_lookup_or_cache_checks(self):
        first = dict(self.passage, id="passage.z")
        second = dict(self.passage, id="passage.y")
        english = dict(self.edition, id="edition.en", language="en", file="en.json",
                       passages=[first, second])
        self.work["editions"].append(english)
        self.work["languages"].append("en")
        expected = {p["id"]: reader.text_payload(self.work, edition, p)
                    for edition in self.work["editions"] for p in edition["passages"]}
        with patch.object(reader, "TEXT_PACK_BUCKETS", 1):
            name = "structure/sources/text-packs/00.json.gz"
            path = self.build("first")[name]
            actual = packs.read_json_or_gz(path)
            self.assertEqual(actual, expected)
            self.assertEqual(list(actual), ["passage.y", "passage.z", "passage.test"])
            english["passages"].reverse()
            self.assertEqual(self.build("second")[name].read_bytes(), path.read_bytes())
            self.build("third", {name: path})
            path.write_bytes(packs.gzip_bytes(packs.canonical_json_bytes(expected)))
            with self.assertRaisesRegex(reader.ReaderError, "differs"):
                self.build("stale", {name: path})

    def test_partial_reuse_still_derives_current_editions_and_checks_all_bytes(self):
        original = self.build("first")
        self.assertEqual(len(original), 2)
        self.edition["title"] = "Edited title"
        text = {name: path for name, path in original.items() if "/text-packs/" in name}
        with patch.object(packs, "gzip_bytes", wraps=packs.gzip_bytes) as compress:
            current = self.build("second", text)
            self.assertEqual(compress.call_count, 2)  # discovery and edition
            self.build("third", current)
            self.assertEqual(compress.call_count, 3)  # discovery alone
        self.build("second", check=True)
        self.build("third", check=True)
        self.assertEqual(len(current), 2)
        self.assertEqual(len(text), 1)

    def test_changed_text_or_rights_rejects_a_prior_pack_and_preserves_working_output(self):
        previous = self.build("first")
        text = {name: path for name, path in previous.items() if "/text-packs/" in name}
        self.build("working")
        target = self.root / "working" / reader.STRUCTURE_RELATIVE
        before = reader._existing(target)
        self.passage["reading"]["text"] = "Different words."
        with self.assertRaisesRegex(reader.ReaderError, "differs"):
            self.build("working", text)
        self.passage["reading"] = dict(readable=False, withheld="rights", reason="Restricted")
        with self.assertRaisesRegex(reader.ReaderError, "unexpected cached"):
            self.build("working", text)
        self.assertEqual(before, reader._existing(target))
        self.assertEqual(list(target.parent.iterdir()), [target])

    def test_corrupt_or_redirected_candidates_fail_without_recompression(self):
        previous = self.build("first")
        name, path = next(iter(previous.items()))
        for body in (b"not gzip", path.read_bytes()[:-2]):
            with self.subTest(body=body[:10]), self.assertRaisesRegex(reader.ReaderError, "invalid cached"):
                path.write_bytes(body)
                self.build("broken", previous)
        link = self.root / "link"
        link.symlink_to(path.parent, target_is_directory=True)
        with self.assertRaisesRegex(reader.ReaderError, "unsafe"):
            self.build("broken", {name: link / path.name})

    def test_pack_reuse_cannot_seed_a_record_check_or_non_strict_build(self):
        previous = self.build("first")
        with self.assertRaisesRegex(recipes.RecipeError, "cold source packs"):
            recipes.generate(self.root, self.root / "new", ["sources"],
                             cached_source_packs=previous, record_jobs=1)
        for options in ({"check": True}, {"strict": False}):
            with self.subTest(options=options), self.assertRaisesRegex(reader.ReaderError, "strict build"):
                self.build("first", previous, **options)

    def test_recipe_passes_staged_paths_only_to_strict_sources_child(self):
        tool = self.root / "tools/source-reader"
        tool.parent.mkdir()
        tool.write_text(
            "from pathlib import Path\n"
            "def main(argv, *, cached_source_packs):\n"
            "    assert argv[:3] == ['structure', '--strict', '--out']\n"
            "    assert cached_source_packs == {'pack': Path(argv[-1]) / 'candidate'}\n"
            "    Path(argv[-1], 'seen').touch()\n")
        recipe = next(item for item in recipes.RECIPES if item["id"] == "sources")
        command, stdin = recipes._command(self.root, self.root, recipe,
                                          cached_source_packs={"pack": self.root / "candidate"})
        subprocess.run(command, cwd=self.root, input=stdin, text=True, check=True)
        self.assertTrue((self.root / "seen").exists())


class CorpusCacheTests(unittest.TestCase):
    def test_large_libraries_skip_disk_cache_and_fingerprint_by_default(self):
        with patch.dict(os.environ), patch.object(reader, "CORPUS_CACHE_RECORD_LIMIT", 1), \
                patch.object(reader, "tree_fingerprint") as fingerprint, \
                patch.object(reader, "_corpus", return_value=[]) as derive:
            os.environ.pop("TRIPTYCH_CORPUS_CACHE", None)
            library = SimpleNamespace(records={"one": object()})
            self.assertEqual(reader.corpus(library), [])
            derive.assert_called_once_with(library)
            fingerprint.assert_not_called()
