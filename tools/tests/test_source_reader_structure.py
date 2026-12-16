#!/usr/bin/env python3
"""`source-reader structure` writes only unsealed working output."""
from __future__ import annotations

import argparse
import importlib.machinery
import importlib.util
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

loader = importlib.machinery.SourceFileLoader("structure_reader_under_test", str(ROOT / "tools/source-reader"))
spec = importlib.util.spec_from_loader(loader.name, loader)
reader = importlib.util.module_from_spec(spec)
sys.modules[loader.name] = reader
loader.exec_module(reader)


class StructureOutputTests(unittest.TestCase):
    """`structure` writes only an unsealed working root, never a sealed cache."""

    def setUp(self):
        scratch = ROOT / ".scratch/source-reader-structure-tests"
        scratch.mkdir(parents=True, exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(dir=scratch, prefix="test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)

    def arguments(self, **values):
        return argparse.Namespace(**{"out": None, "check": False, **values})

    def test_versions_require_review_and_readable_endpoints_in_both_directions(self):
        # The English excerpt is filed under an anthology and translates two
        # separately reviewed original passages. Equal loci confer no link.
        def edition(ident, passages, language, translators=()):
            return dict(id=ident, title=ident, date=None, language=language,
                        translators=list(translators),
                        passages=[dict(id=pid, locus="1", reading={"readable": allowed})
                                  for pid, allowed in passages])

        works = [
            {"editions": [edition("latin", [("a", True), ("b", True), ("secret", False)], "la")]},
            {"editions": [edition("anthology", [("e", True), ("elsewhere", True)], "en", ["Smith", "Jones"]),
                          edition("later", [("f", True), ("withheld", False)], "en", ["Brown"])]},
        ]
        register = self.root / "src/sources/commentary/fragment-loci.yaml"
        register.parent.mkdir(parents=True)
        register.write_text("""schema: triptych-commentary-fragment-loci/v1
fragments:
- passage_id: a
  english_versions:
  - {passage_id: e, coverage: excerpt, basis: collated}
  - {passage_id: f, coverage: whole, basis: collated}
  - {passage_id: withheld, coverage: whole, basis: collated}
- passage_id: b
  english_versions: [{passage_id: e, coverage: excerpt, basis: collated}]
- passage_id: secret
  english_versions: [{passage_id: e, coverage: whole, basis: collated}]
- {passage_id: e, passage_translators: [Jones]}
- {passage_id: f}
- {passage_id: withheld}
""")
        versions = reader.reviewed_versions(self.root, works)
        outgoing = versions["latin"]["passages"]["a"]
        self.assertEqual([(row["passage_id"], row["coverage"]) for row in outgoing],
                         [("e", "excerpt"), ("f", "whole")])
        self.assertEqual(outgoing[0]["translators"], ["Jones"])
        incoming = versions["anthology"]["passages"]
        self.assertEqual(set(incoming), {"e"})
        self.assertEqual([(row["passage_id"], row["role"], row["coverage"]) for row in incoming["e"]],
                         [("a", "original", "excerpt"), ("b", "original", "excerpt")])
        self.assertEqual(set(versions["latin"]["passages"]), {"a", "b"})
        self.assertEqual(set(versions["later"]["passages"]), {"f"})

    def test_cold_producer_needs_no_descriptor_or_previous_projection(self):
        target = self.root / ".scratch/new-working-data"
        with mock.patch.object(reader, "ROOT", self.root), mock.patch.object(reader, "load", return_value=object()), mock.patch.object(reader, "corpus", return_value=[]), mock.patch("_browser_products.load_manifest", side_effect=AssertionError("old descriptor required")):
            answer = reader.run_structure(self.arguments(out=str(target)))
            checked = reader.run_structure(self.arguments(out=str(target), check=True))
        self.assertEqual(answer["status"], "ok")
        self.assertEqual(checked["status"], "ok")
        self.assertEqual(answer["files"], 1)
        self.assertTrue((target / "structure/sources/index.json").is_file())
        self.assertFalse((self.root / "src/web/data").exists())

    def test_default_producer_uses_the_shared_unsealed_working_root(self):
        selected = self.root / ".scratch/selected-cache"
        with mock.patch.dict(os.environ, {"TRIPTYCH_BROWSER_DATA_ROOT": str(selected)}), mock.patch.object(reader, "ROOT", self.root), mock.patch.object(reader, "load", return_value=object()), mock.patch.object(reader, "corpus", return_value=[]):
            reader.run_structure(self.arguments())
        self.assertTrue((selected.with_name("selected-cache-work") / "structure/sources/index.json").is_file())
        self.assertFalse(selected.exists())

    def test_ordinary_producer_cannot_modify_sealed_cache(self):
        selected = self.root / ".scratch/selected-cache"
        with mock.patch.dict(os.environ, {"TRIPTYCH_BROWSER_DATA_ROOT": str(selected)}), mock.patch.object(reader, "ROOT", self.root), mock.patch.object(reader, "load", side_effect=AssertionError("generator should not run")), self.assertRaisesRegex(reader.ReaderError, "outside the sealed"):
            reader.run_structure(self.arguments(out=str(selected / "key/data")))
        self.assertFalse(selected.exists())

    def test_old_sealed_cache_stays_protected_after_environment_change(self):
        original = self.root / ".scratch/old-cache"
        original.mkdir(parents=True)
        (original / ".browser-products-cache-v1").write_text("")
        with mock.patch.dict(os.environ, {"TRIPTYCH_BROWSER_DATA_ROOT": str(self.root / ".scratch/new-cache")}), mock.patch.object(reader, "ROOT", self.root), self.assertRaisesRegex(reader.ReaderError, "outside the sealed"):
            reader.run_structure(self.arguments(out=str(original / "key/data")))

    def test_output_option_keeps_its_value_before_the_verb(self):
        with mock.patch.object(reader, "run_verb_cli", side_effect=lambda **values: values["parser"].parse_args(values["argv"])):
            output = reader.main(["--out", "chosen-output", "structure"])
        self.assertEqual(output.out, "chosen-output")
        self.assertFalse(hasattr(output, "cache_root"))

    def test_packed_structure_emits_gzip_buckets_and_check_detects_drift_and_orphans(self):
        import json
        import _gzip_packs
        from types import SimpleNamespace

        works = [{
            "id": "work.test.alpha",
            "title": "Alpha",
            "author": "Test Author",
            "category": "patristic",
            "languages": ["en"],
            "alternate_titles": [],
            "description": "Desc",
            "editions": [{
                "id": "edition.test.alpha.2020",
                "title": "Alpha 2020",
                "language": "en",
                "date": "2020",
                "year": 2020,
                "publication": "Test Pub",
                "editors": [],
                "translators": [],
                "authority": None,
                "jurisdiction": None,
                "notes": None,
                "directory": "editions/test/alpha/",
                "file": "2020.json",
                "artifacts": [{
                    "id": "artifact.test.alpha.2020.body",
                    "artifact_type": "text",
                    "media_type": "text/plain",
                    "rights_status": "public-domain",
                    "rights_jurisdiction": "global",
                    "rights_basis": "Public domain.",
                    "storage": "tracked",
                    "source_url": "https://example.org/alpha",
                    "retrieved": None,
                    "byte_size": 12,
                    "page_count": None,
                    "notes": None,
                }],
                "passages": [
                    {
                        "id": "passage.test.alpha.2020.1",
                        "locus": "1",
                        "states": ["verified"],
                        "verified_on": None,
                        "context": "Ctx",
                        "notes": None,
                        "reading": {
                            "readable": True,
                            "artifact_id": "artifact.test.alpha.2020.body",
                            "artifact_type": "text",
                            "media_type": "text/plain",
                            "rights": "public-domain",
                            "rights_basis": "Public domain.",
                            "rights_jurisdiction": "global",
                            "storage": "tracked",
                            "source_url": "https://example.org/alpha",
                            "segment_id": None,
                            "source": "inline",
                            "text": "Hello packed sources.",
                        },
                    },
                    {
                        "id": "passage.test.alpha.2020.2",
                        "locus": "2",
                        "states": [],
                        "verified_on": None,
                        "reading": {
                            "readable": False,
                            "artifact_id": "artifact.test.alpha.2020.body",
                            "artifact_type": "text",
                            "media_type": "text/plain",
                            "rights": "restricted",
                            "rights_jurisdiction": "global",
                            "storage": "remote",
                            "source_url": "https://example.org/alpha",
                            "segment_id": None,
                            "withheld": "rights",
                            "reason": "Restricted.",
                        },
                    },
                ],
            }],
        }]
        target = self.root / ".scratch/packed-working-data"
        fake_lib = SimpleNamespace(root=self.root)
        with mock.patch.object(reader, "ROOT", self.root), \
                mock.patch.object(reader, "load", return_value=fake_lib), \
                mock.patch.object(reader, "corpus", return_value=works):
            written = reader.run_structure(self.arguments(out=str(target)))
            checked = reader.run_structure(self.arguments(out=str(target), check=True))
            self.assertEqual(written["status"], "ok")
            self.assertEqual(checked["status"], "ok")
            self.assertEqual(written["files"], 4)  # index.json + catalogue/0000.json.gz + 1 ed pack + 1 text pack
            sources_dir = target / "structure/sources"
            index = json.loads((sources_dir / "index.json").read_text(encoding="utf-8"))
            self.assertEqual(index["text_packs"], {
                "schema": "triptych-hash-packs/v1", "buckets": 512,
                "prefix": "structure/sources/text-packs/", "suffix": ".json.gz",
            })
            self.assertEqual(index["edition_packs"], {
                "schema": "triptych-hash-packs/v1", "buckets": 256,
                "prefix": "structure/sources/edition-packs/", "suffix": ".json.gz",
            })
            self.assertEqual(index["shards"], [{"path": "structure/sources/catalogue/0000.json.gz", "works": 1}])
            self.assertFalse((sources_dir / "editions").exists())
            self.assertFalse((sources_dir / "text").exists())
            # Stale .json.gz orphan is caught by --check.
            orphan = sources_dir / "text-packs/999.json.gz"
            orphan.write_bytes(b"stale")
            with self.assertRaisesRegex(reader.ReaderError, "drifted"):
                reader.run_structure(self.arguments(out=str(target), check=True))
            orphan.unlink()
            # Re-run reproduces exact bytes.
            before = reader._existing(sources_dir)
            reader.run_structure(self.arguments(out=str(target)))
            self.assertEqual(before, reader._existing(sources_dir))


