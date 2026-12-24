"""Deterministic source-reader pack emission and corpus-cache guard tests."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.tests.test_source_reader_structure import reader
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

    def build(self, name, **options):
        out = self.root / name
        args = argparse.Namespace(**{"out": out, "strict": True, "check": False, **options})
        reader.run_structure(args)
        return {path.relative_to(out).as_posix(): path.read_bytes() for path in sorted(out.rglob("*-packs/*.json.gz"))}

    def test_text_pack_groups_languages_without_changing_lookup(self):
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
            body = self.build("first")[name]
            actual = packs.loads_json_or_gz(body)
            self.assertEqual(actual, expected)
            self.assertEqual(list(actual), ["passage.y", "passage.z", "passage.test"])
            path = self.root / "first" / name
            path.write_bytes(packs.gzip_bytes(packs.canonical_json_bytes(expected)))
            with self.assertRaisesRegex(reader.ReaderError, "drifted.*text-packs"):
                self.build("first", check=True)
            english["passages"].reverse()
            self.assertEqual(self.build("second")[name], body)

    def test_strict_structure_emits_deterministic_packs_and_check_passes(self):
        first = self.build("first")
        second = self.build("second")
        self.assertEqual(len(first), 2)
        self.assertEqual(first, second)
        self.build("first", check=True)
        self.passage["reading"]["text"] = "Different words."
        with self.assertRaisesRegex(reader.ReaderError, "drifted"):
            self.build("first", check=True)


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

    def test_the_words_stay_with_the_record_until_they_are_asked_for(self):
        record = {"id": "passage.a.b", "locus": "1", "text": "In princípio.", "transcription_segments": ["In", "princípio."]}
        reading = {"readable": True, "source": "transcription", "text": record["text"]}
        with patch.object(reader, "reading_of", return_value=reading):
            passage = reader._corpus_passage(None, record)
        self.assertEqual(list(passage), ["id", "locus", "reading"])
        self.assertIs(dict.__getitem__(passage["reading"], "text"), reader._parsed_cache.LATER)
        self.assertEqual(passage["reading"], reading)
        self.assertEqual(json.loads(json.dumps(passage)), {"id": "passage.a.b", "locus": "1", "reading": reading})
        self.assertEqual({**passage["reading"], "rights": "x"}["text"], record["text"])

    def test_lines_read_from_an_artifact_are_kept(self):
        reading = {"readable": True, "source": "physical-lines", "text": "In princípio."}
        with patch.object(reader, "reading_of", return_value=reading):
            self.assertIs(reader._corpus_passage(None, {"id": "passage.a.b"})["reading"], reading)


if __name__ == "__main__":
    unittest.main()
