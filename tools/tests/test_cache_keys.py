#!/usr/bin/env python3
"""A cache key must cover every tree its derivation reads.

The disk caches under `build/` all work the same way: a derivation is expensive,
its inputs are tracked files, and the key is a `tree_fingerprint` of those
files. The failure mode is not that a cache is slow or missing. It is that the
key covers less than the derivation reads, so an edit the derivation would have
noticed leaves the cache answering from before it.

That happened here. The source-library cache keyed on `src/sources`, but the
library also reads `src/gpt` and `src/claude` for publication
bindings. A binding added under a publication root left the cache serving the
registry from before it, and a ledger row naming the new artifact came back
"is not registered" --- a stale answer wearing the costume of a real finding,
which is the one defect `guidance/the-shape.md` says this repository exists to
refuse.

These tests are the guard. Each builds a sandbox with all three roots, takes
the cache key, changes one file under one root, and requires the key to move.
A key that ignores a root fails here rather than in whichever tool next asks it
a question.
"""

from __future__ import annotations

from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from _source_records import Descriptor, RowIndex, StoredRecords  # noqa: E402
from _tooling import cached_json, prune_cache, tree_fingerprint  # noqa: E402

# The roots `source-library.load_library` reads, and therefore the roots every
# derivation over it must be keyed by.
LIBRARY_ROOTS = ("src/sources", "src/gpt", "src/claude", "src/gemini")


LOADER = SourceFileLoader("cache_keys_source_library", str(ROOT / "tools/source-library"))
SOURCE_LIBRARY = module_from_spec(spec_from_loader(LOADER.name, LOADER))
sys.modules[LOADER.name] = SOURCE_LIBRARY
LOADER.exec_module(SOURCE_LIBRARY)


def sandbox_repository(where: Path) -> Path:
    """A repository shaped enough for a cache key: all three roots, one file each."""
    for relative in LIBRARY_ROOTS:
        directory = where / relative
        directory.mkdir(parents=True)
        (directory / "record.toml").write_text("id = 'one'\n", encoding="utf-8")
    return where


class TreeFingerprintTests(unittest.TestCase):
    """The primitive every key is built from."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = sandbox_repository(Path(self.tmp.name))
        self.roots = [self.repo / relative for relative in LIBRARY_ROOTS]

    def test_the_same_tree_fingerprints_the_same_way_twice(self) -> None:
        """Otherwise the cache it guards would never hit."""
        first, counted = tree_fingerprint(self.roots)
        again, again_counted = tree_fingerprint(self.roots)
        self.assertEqual(first, again)
        self.assertEqual(counted, again_counted)
        self.assertEqual(counted, len(LIBRARY_ROOTS))

    def test_changed_content_moves_the_fingerprint(self) -> None:
        for relative in LIBRARY_ROOTS:
            with self.subTest(root=relative):
                before, _ = tree_fingerprint(self.roots)
                target = self.repo / relative / "record.toml"
                target.write_text("id = 'two'\n", encoding="utf-8")
                self.assertNotEqual(
                    before, tree_fingerprint(self.roots)[0],
                    f"an edit under {relative} left the fingerprint standing")

    def test_a_new_file_moves_the_fingerprint(self) -> None:
        before, _ = tree_fingerprint(self.roots)
        (self.repo / "src/gpt" / "added.toml").write_text("id = 'x'\n", encoding="utf-8")
        self.assertNotEqual(before, tree_fingerprint(self.roots)[0])


class SourceLibraryRecordsKeyTests(unittest.TestCase):
    """The library's cache is keyed by everything the library reads."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = sandbox_repository(Path(self.tmp.name))
        # The floor exists so a throwaway sandbox is never cached; this test is
        # about the key, so it is lowered for the length of the test only.
        lowered = patch.object(SOURCE_LIBRARY, "LIBRARY_CACHE_FLOOR", 0)
        lowered.start()
        self.addCleanup(lowered.stop)

    def key(self) -> Path | None:
        return SOURCE_LIBRARY._library_cache_entry(self.repo, False)

    def test_every_root_the_library_reads_is_in_the_key(self) -> None:
        """The regression this file exists for: `src/gpt` was not in it."""
        for relative in LIBRARY_ROOTS:
            with self.subTest(root=relative):
                before = self.key()
                self.assertIsNotNone(before)
                (self.repo / relative / "record.toml").write_text(
                    f"id = 'changed-{relative}'\n", encoding="utf-8")
                self.assertNotEqual(
                    before, self.key(),
                    f"a change under {relative} did not move the cache key, so "
                    f"the cache would answer from before it")

    def test_an_unchanged_tree_keeps_its_key(self) -> None:
        self.assertEqual(self.key(), self.key())

    def test_the_floor_keeps_a_small_tree_out_of_the_cache(self) -> None:
        with patch.object(SOURCE_LIBRARY, "LIBRARY_CACHE_FLOOR", 10_000):
            self.assertIsNone(self.key())


class Lines(StoredRecords):
    def decode(self, line):
        return json.loads(line)


class StoredRecordsTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.entry = Path(directory.name) / "records"
        self.plain = {f"passage.{i}": {"text": f"Édition {i} aaaa", "metadata": [i, None]}
                      for i in range(32)}
        rows, body = RowIndex(), b""
        for key, record in self.plain.items():
            line = json.dumps([key, record]).encode() + b"\n"
            rows.add(key, line)
            body += line
        self.index, self.size = rows.as_json(), len(body)
        self.entry.write_bytes(body)

    def records(self):
        return Lines(self.entry, Descriptor(self.entry), self.index, 0, self.size)

    def test_only_the_records_asked_for_are_decoded(self):
        records = self.records()
        with patch.object(json, "loads", side_effect=json.loads) as decode:
            self.assertEqual(len(records), 32)
            self.assertEqual(list(records), list(self.plain))
            self.assertIn("passage.3", records)
            self.assertNotIn("passage.99", records)
            self.assertIsNone(records.get("passage.99"))
            self.assertEqual(decode.call_count, 0)
            self.assertIs(records["passage.3"], records["passage.3"])
            self.assertEqual(decode.call_count, 1)
        self.assertEqual(records, self.plain)

    def test_a_damaged_record_is_refused_and_its_cache_is_not_offered_again(self):
        self.entry.write_bytes(self.entry.read_bytes().replace(b"aaaa", b"aaab", 1))
        records = self.records()
        self.assertEqual(records["passage.7"], self.plain["passage.7"])
        with self.assertRaisesRegex(ValueError, "passage.0 was damaged"):
            records.get("passage.0")
        self.assertFalse(self.entry.exists())

    def test_an_index_that_does_not_fit_its_file_is_refused(self):
        keys, lengths, digests = (self.index[one] for one in ("keys", "lengths", "digests"))
        for damaged in ({"keys": keys[:-1]}, {"lengths": lengths[:-1]}, {"digests": digests[:-2]},
                        {"keys": keys[:-1] + keys[:1]}, {"lengths": [1] + lengths[1:]}):
            with self.subTest(damaged=list(damaged)), self.assertRaises(ValueError):
                Lines(self.entry, Descriptor(self.entry), self.index | damaged, 0, self.size)

    def test_a_copy_is_independent_and_an_open_reader_survives_pruning(self):
        records = self.records()
        self.entry.unlink()
        for changed in (records.copy(), copy.copy(records), copy.deepcopy(records)):
            changed["passage.1"]["text"] = "changed"
            changed["passage.new"] = {"text": "new"}
            del changed["passage.2"]
            self.assertEqual(len(changed), 32)
            self.assertNotIn("passage.2", changed)
            self.assertEqual(changed["passage.new"], {"text": "new"})
        self.assertEqual(records, self.plain)


class CacheWritePathTests(unittest.TestCase):
    """The write path, which a warm checkout never exercises.

    A cache that is already populated returns before it ever reaches the code
    that fills it, so a defect there survives every run on a developer's
    machine and every run in this suite. One did: the prune helper was deleted
    with the block above it, and `load_library` went on calling the name for a
    week of green runs, failing only the first time somebody cleared `build/`.
    These tests take the write path deliberately, against a temporary
    directory.
    """

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.where = Path(self.tmp.name)

    def test_a_value_is_built_once_and_read_back(self) -> None:
        calls = []

        def build():
            calls.append(1)
            return {"rows": [1, 2, 3]}

        first = cached_json(self.where, "key", build)
        second = cached_json(self.where, "key", build)
        self.assertEqual(first, second)
        self.assertEqual(len(calls), 1, "the second call rebuilt instead of reading")

    def test_a_value_json_cannot_carry_is_never_cached(self) -> None:
        """It is rebuilt every time rather than coming back subtly changed."""
        calls = []

        def build():
            calls.append(1)
            return {1: "an integer key json would return as a string"}

        self.assertEqual(cached_json(self.where, "k", build), {1: "an integer key json would return as a string"})
        self.assertEqual(cached_json(self.where, "k", build), {1: "an integer key json would return as a string"})
        self.assertEqual(len(calls), 2, "a value that cannot round-trip was cached")

    def test_pruning_keeps_the_newest_and_removes_the_rest(self) -> None:
        for index in range(6):
            cached_json(self.where, f"key-{index}", lambda: {"n": index}, keep=2)
        remaining = sorted(path.name for path in self.where.glob("*.json"))
        self.assertEqual(len(remaining), 2, remaining)

    def test_prune_survives_a_directory_that_is_not_there(self) -> None:
        prune_cache(self.where / "absent", keep=1)


if __name__ == "__main__":
    unittest.main()
