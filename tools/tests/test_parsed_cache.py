"""The parsed-YAML cache may save time; it may never change what a caller reads."""

import collections
import copy
import datetime
import json
import operator
import os
import pickle
import subprocess
import sys
import tempfile
import threading
import types
import unittest
import zlib
from pathlib import Path
from unittest import mock

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _parsed_cache as cache  # noqa: E402

ROW = "- id: passage.{n}\n  author: Origen of Alexandria\n  when: 2026-12-23\n  verses: [1, {n}]\n  basis: \"Expounds “In principio”, v. {n}.\"\n"
BIG = "".join(ROW.format(n=n) for n in range(600))


class Counting:
    """The YAML module, counting how often it really parses."""

    CSafeLoader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    SafeLoader = yaml.SafeLoader
    __version__ = yaml.__version__

    def __init__(self):
        self.parsed = 0

    def load(self, *args, **kwargs):
        self.parsed += 1
        return yaml.load(*args, **kwargs)


class ParsedCacheTests(unittest.TestCase):
    def setUp(self):
        held = tempfile.TemporaryDirectory()
        self.addCleanup(held.cleanup)
        self.root = Path(held.name)
        self.file = self.root / "rows.yaml"
        self.file.write_text(BIG, encoding="utf-8")
        self.yaml = Counting()
        kept = {k: v for k, v in os.environ.items() if k not in {"TRIPTYCH_PARSED_CACHE", "TRIPTYCH_YAML_CACHE"}}
        patch = mock.patch.dict(os.environ, kept, clear=True)
        patch.start()
        self.addCleanup(patch.stop)

    def read(self):
        return cache.load_yaml(self.file, self.root, self.yaml)

    def entries(self):
        return sorted((self.root / "build/parsed-cache").glob("*"))

    def test_a_second_read_parses_nothing_and_gives_the_same_value(self):
        plain = yaml.load(BIG, Loader=yaml.SafeLoader)
        self.assertEqual(self.read(), plain)
        self.assertEqual(self.read(), plain)
        self.assertEqual(self.yaml.parsed, 1)
        self.assertEqual(self.read()[0]["when"], datetime.date(2026, 12, 23))

    def test_changed_bytes_of_the_same_size_and_date_are_parsed_again(self):
        self.read()
        before = self.file.stat()
        self.file.write_text(BIG.replace("passage.0\n", "passage.X\n", 1), encoding="utf-8")
        os.utime(self.file, ns=(before.st_atime_ns, before.st_mtime_ns))
        self.assertEqual(self.file.stat().st_size, before.st_size)
        self.assertEqual(self.read()[0]["id"], "passage.X")
        self.assertEqual(len(self.entries()), 1, "the new version replaces the old entry")

    def test_bytes_the_caller_has_checked_are_what_is_parsed(self):
        plain = self.read()
        self.file.write_text(BIG.replace("passage.0\n", "passage.X\n", 1), encoding="utf-8")
        given = cache.load_yaml(self.file, self.root, self.yaml, body=BIG.encode("utf-8"))
        self.assertEqual(given, plain)
        self.assertEqual(self.yaml.parsed, 1, "the kept parse of those bytes serves")
        self.assertEqual(self.read()[0]["id"], "passage.X")

    def test_every_caller_gets_its_own_objects(self):
        first = self.read()
        first[0]["author"] = "changed"
        first[1]["verses"].append(99)
        again = self.read()
        self.assertEqual(again[0]["author"], "Origen of Alexandria")
        self.assertEqual(again[1]["verses"], [1, 1])

    def test_repeated_text_is_held_once(self):
        self.read()
        rows = self.read()
        self.assertIs(rows[0]["author"], rows[599]["author"])

    def test_aliases_stay_aliases(self):
        self.file.write_text("a: &x [1, 2]\nb: *x\npad: \"" + "p" * cache.SMALLEST + "\"\n", encoding="utf-8")
        for value in (self.read(), self.read()):
            self.assertIs(value["a"], value["b"])

    def test_a_damaged_entry_is_parsed_again(self):
        self.read()
        whole = self.entries()[0].read_bytes()
        for damaged in (whole[:len(whole) // 2], b"", b"noise", whole[:120] + b"\xff" * 50):
            self.entries()[0].write_bytes(damaged)
            self.assertEqual(self.read()[5]["id"], "passage.5")
        self.assertEqual(self.yaml.parsed, 5)

    def test_one_changed_byte_is_noticed_though_the_entry_still_loads(self):
        plain = self.read()
        body = self.entries()[0].read_bytes()
        for old, new in ((b"passage.577", b"passage.578"), (b"v. 12.", b"v. 13.")):
            self.assertEqual(body.count(old), 1)
            self.entries()[0].write_bytes(body.replace(old, new))
            self.assertEqual(self.read(), plain)
        self.assertEqual(self.yaml.parsed, 3)
        self.assertEqual(self.read(), plain)
        self.assertEqual(self.yaml.parsed, 3, "the entry was put right")

    def test_an_entry_cannot_run_code(self):
        self.read()
        seal = self.entries()[0].read_bytes()[: len(cache.FORMAT) + 65]
        mark = self.root / "ran"

        class Evil:
            def __reduce__(self):
                return os.mkdir, (str(mark),)

        evil = pickle.dumps(Evil())
        self.entries()[0].write_bytes(seal + cache._check(evil) + evil)
        self.assertEqual(self.read()[5]["id"], "passage.5")
        self.assertFalse(mark.exists())

    def test_a_file_that_is_not_yaml_fails_as_before_and_is_not_kept(self):
        self.file.write_text(BIG + "a: [unclosed\n", encoding="utf-8")
        for _ in range(2):
            with self.assertRaises(yaml.YAMLError):
                self.read()
        self.assertEqual(self.entries(), [])

    def test_it_can_be_off_unwritable_or_elsewhere(self):
        for name, value in (("TRIPTYCH_PARSED_CACHE", "off"), ("TRIPTYCH_YAML_CACHE", "0")):
            with mock.patch.dict(os.environ, {name: value}):
                self.read(), self.read()
        self.assertEqual((self.yaml.parsed, self.entries()), (4, []))
        (self.root / "in-the-way").write_text("a file, not a directory")
        with mock.patch.dict(os.environ, TRIPTYCH_PARSED_CACHE=str(self.root / "in-the-way")):
            self.assertEqual(len(self.read()), 600)
        with mock.patch.dict(os.environ, TRIPTYCH_PARSED_CACHE=str(self.root / "other")):
            self.read()
        self.assertEqual(len(list((self.root / "other").iterdir())), 1)

    def test_a_small_file_makes_no_entry(self):
        self.file.write_text("a: 1\n", encoding="utf-8")
        self.assertEqual(self.read(), {"a": 1})
        self.assertEqual(self.entries(), [])


class RecordTests(unittest.TestCase):
    def records(self):
        made = cache.Records(self.root)
        self.addCleanup(made.close)
        return made

    def setUp(self):
        held = tempfile.TemporaryDirectory()
        self.addCleanup(held.cleanup)
        self.root = Path(held.name)
        kept = {k: v for k, v in os.environ.items() if k not in {"TRIPTYCH_PARSED_CACHE", "TRIPTYCH_YAML_CACHE"}}
        patch = mock.patch.dict(os.environ, kept, clear=True)
        patch.start()
        self.addCleanup(patch.stop)
        self.file = self.root / "one.toml"
        self.file.write_text('id = "passage.one"\nwhen = 2026-12-23\ntext = """\nIn principio\n"""\n', encoding="utf-8")

    def test_a_second_process_reads_the_kept_record_and_a_changed_file_is_read_again(self):
        first = self.records()
        found, key = first.load(str(self.file))
        self.assertEqual(found, {"id": "passage.one", "when": datetime.date(2026, 12, 23), "text": "In principio\n"})
        first.flush()
        other = self.records()
        with mock.patch.object(cache.tomllib, "loads", side_effect=AssertionError("parsed again")):
            self.assertEqual(other.load(str(self.file)), (found, key))
            self.assertEqual(other.again(key), found)
        before = self.file.stat()
        self.file.write_text(self.file.read_text().replace("one", "two"), encoding="utf-8")
        os.utime(self.file, ns=(before.st_atime_ns, before.st_mtime_ns))
        self.assertEqual(other.load(str(self.file))[0]["id"], "passage.two")
        self.assertEqual(other.again(key)["id"], "passage.one", "the first bytes are still what they were")

    def test_every_caller_gets_its_own_record(self):
        records = self.records()
        records.load(str(self.file))[0]["text"] = "changed"
        self.assertEqual(records.load(str(self.file))[0]["text"], "In principio\n")

    def test_a_missing_or_broken_file_is_no_record(self):
        records = self.records()
        self.assertEqual(records.load(str(self.root / "none.toml")), (None, None))
        self.file.write_text('id = "unclosed\n')
        self.assertEqual(records.load(str(self.file)), (None, None))
        self.file.write_bytes(b'id = "\xff"\n')
        self.assertEqual(records.load(str(self.file)), (None, None))

    def test_a_store_that_is_off_damaged_or_unwritable_only_costs_time(self):
        with mock.patch.dict(os.environ, TRIPTYCH_PARSED_CACHE="off"):
            off = self.records()
            found, key = off.load(str(self.file))
            self.assertEqual((found["id"], off.keeps(key), off.again(key)), ("passage.one", False, None))
            self.assertFalse(off.keeps_most([self.file]))
        self.assertFalse((self.root / "build").exists())
        (self.root / "in-the-way").write_text("a file, not a directory")
        with mock.patch.dict(os.environ, TRIPTYCH_PARSED_CACHE=str(self.root / "in-the-way")):
            self.assertEqual(self.records().load(str(self.file))[0]["id"], "passage.one")
        bad = self.root / "bad"
        bad.mkdir()
        (bad / cache.Records.FILE).write_bytes(b"not a database" * 400)
        with mock.patch.dict(os.environ, TRIPTYCH_PARSED_CACHE=str(bad)):
            self.assertEqual(self.records().load(str(self.file))[0]["id"], "passage.one")

    def test_a_damaged_entry_is_parsed_again_and_put_right(self):
        first = self.records()
        found, key = first.load(str(self.file))
        first.flush()
        for damage in (b"", b"not compressed", zlib.compress(b"not a record"), zlib.compress(key + pickle.dumps([1])),
                       zlib.compress(pickle.dumps(found))):
            with self.subTest(damage[:14]):
                first._open().execute("UPDATE body SET value = ?", (damage,))
                self.assertIsNone(self.records().again(key))
                mending = self.records()
                self.assertEqual(mending.load(str(self.file)), (found, key))
                mending.flush()
                self.assertEqual(self.records().again(key), found)
        self.assertEqual(first._open().execute("SELECT count(*) FROM body").fetchone(), (1,))

    def test_an_entry_cannot_run_code(self):
        records = self.records()
        _, key = records.load(str(self.file))
        mark = self.root / "ran"

        class Evil:
            def __reduce__(self):
                return os.mkdir, (str(mark),)

        records._new[key] = zlib.compress(key + pickle.dumps(Evil()))
        self.assertIsNone(records.again(key))
        self.assertEqual(records.load(str(self.file))[0]["id"], "passage.one")
        self.assertFalse(mark.exists())

    def two(self):
        other = self.root / "two.toml"
        other.write_text('id = "passage.two"\ntext = "Second"\n', encoding="utf-8")
        records = self.records()
        keys = [records.load(str(path))[1] for path in (self.file, other)]
        records.flush()
        return records, dict(zip(("passage.one", "passage.two"), zip((self.file, other), keys)))

    def test_a_row_found_under_another_records_key_is_not_taken_for_it(self):
        for wrong in ("UPDATE place SET id = 3 - id", "UPDATE place SET id = 2"):
            with self.subTest(wrong):
                records, held = self.two()
                records._open().execute(wrong)
                for name, (path, _) in held.items():
                    self.assertEqual(self.records().load(str(path))[0]["id"], name)
                mending = self.records()
                for path, _ in held.values():
                    mending.load(str(path))
                mending.flush()
                after = self.records()
                self.assertEqual([after.again(key)["id"] for _, key in held.values()], list(held))

    def test_a_full_store_starts_again(self):
        records, held = self.two()
        records.close()
        (_, first), (path, second) = held.values()
        with mock.patch.object(cache, "LARGEST", 1):
            full = self.records()
            self.assertEqual((full.keeps(first), full.keeps(second)), (False, False))
            self.assertEqual(full.load(str(path))[0]["id"], "passage.two")
            full.flush()
        after = self.records()
        self.assertEqual((after.keeps(first), after.keeps(second)), (False, True))

    def test_it_is_judged_by_the_files_as_they_are_and_not_by_what_it_once_held(self):
        paths = [self.root / f"{n}.toml" for n in range(200)]
        records = self.records()
        for n, path in enumerate(paths):
            path.write_text(f'id = "{n}"\n')
            records.load(str(path))
        self.assertTrue(records.keeps_most(paths))
        for path in paths[:100]:
            path.write_text(path.read_text() + "n = 1\n")
        self.assertFalse(records.keeps_most(paths))
        self.assertFalse(records.keeps_most([]))
        with mock.patch.object(records, "_maker", b"another Python"):
            self.assertFalse(records.keeps_most(paths[100:]))


class ReadAheadTests(unittest.TestCase):
    def test_every_file_comes_back_in_order_and_an_unreadable_one_as_its_error(self):
        with tempfile.TemporaryDirectory() as held:
            paths = [Path(held) / f"{n}.toml" for n in range(300)]
            for n, path in enumerate(paths):
                if n != 150:
                    path.write_bytes(b"%d" % n)
            read = list(cache.read_ahead(paths))
        self.assertEqual([path for path, _ in read], paths)
        self.assertIsInstance(read[150][1], FileNotFoundError)
        self.assertEqual([body for n, (_, body) in enumerate(read) if n != 150],
                         [b"%d" % n for n in range(300) if n != 150])

    def test_it_does_not_run_far_ahead_of_its_reader(self):
        asked = []

        def paths():
            for n in range(5000):
                asked.append(n)
                yield f"/nowhere/{n}"

        reading = cache.read_ahead(paths())
        next(reading)
        self.assertLessEqual(len(asked), cache.AHEAD)
        reading.close()


class WarmerTests(unittest.TestCase):
    def test_the_rest_of_a_directory_is_read_once_after_enough_requests(self):
        with tempfile.TemporaryDirectory() as held:
            for n in range(70):
                (Path(held) / f"{n}.toml").write_text("x")
            read, done = [], threading.Event()

            def body(path):
                read.append(path)
                if len(read) >= 70:
                    done.set()

            warmer = cache.Warmer()
            with mock.patch.object(cache, "_body", body):
                for _ in range(cache.Warmer.ENOUGH - 1):
                    warmer.asked(held)
                self.assertEqual(read, [])
                for _ in range(50):
                    warmer.asked(held)
                self.assertTrue(done.wait(10))
            self.assertEqual(sorted(read), sorted(str(one) for one in Path(held).iterdir()))
            warmer.asked("/nowhere")

    def test_it_never_delays_the_end_of_a_program(self):
        code = ("import sys, time; sys.path.insert(0, sys.argv[1]); import _parsed_cache as c; "
                "c._body = lambda path: time.sleep(60); w = c.Warmer(); [w.asked(sys.argv[1]) for _ in range(20)]")
        subprocess.run([sys.executable, "-c", code, str(ROOT / "scripts")], check=True, timeout=20)


class LazyRecordTests(unittest.TestCase):
    """The Catena's record mapping holds few records and still answers for all of them."""

    def setUp(self):
        import _catena
        self.catena = _catena
        held = tempfile.TemporaryDirectory()
        self.addCleanup(held.cleanup)
        root = Path(held.name)
        store = cache.Records(root)
        self.addCleanup(store.close)
        patch = mock.patch.object(_catena, "_RECORDS", store)
        patch.start()
        self.addCleanup(patch.stop)
        self.edition = root / "works/origen/homilies/editions/one"
        (self.edition / "passages").mkdir(parents=True)
        self.ids = [f"passage.origen.homilies.one.{n}" for n in range(40)]
        for n, one in enumerate(self.ids):
            (self.edition / f"passages/{n}.toml").write_text(f'id = "{one}"\ntext = "words {n}"\n')
        self.records = _catena._LazyCatenaRecords(
            root / "works", "passage", {"edition.origen.homilies.one": str(self.edition)})
        self.records._held.RECENT = 5

    def test_it_never_holds_more_than_its_limit_and_loses_nothing(self):
        for _ in range(3):
            for n, one in enumerate(self.ids):
                self.assertIn(one, self.records)
                self.assertEqual(self.records[one]["text"], f"words {n}")
                self.assertLessEqual(len(self.records._held._recent), 5)
        self.assertIsNone(self.records.get("passage.origen.homilies.one.none"))
        self.assertNotIn("passage.origen.homilies.one.none", self.records)
        self.assertEqual(len(self.records), 40)
        self.assertEqual(set(self.records), set(self.ids))
        self.assertEqual([one["id"] for one in self.records.values()], list(self.records))
        self.assertEqual(dict(self.records.items())[self.ids[7]]["text"], "words 7")
        self.assertLessEqual(len(self.records._held._recent), 5)

    def test_every_way_of_listing_the_records_gives_them_all_after_one_lookup(self):
        for listing in ("keys", "values", "items", "__iter__"):
            with self.subTest(listing):
                records = self.catena._LazyCatenaRecords(
                    self.edition.parents[3], "passage", {"edition.origen.homilies.one": str(self.edition)})
                self.assertIsNotNone(records.get(self.ids[3]))
                self.assertEqual(len(list(getattr(records, listing)())), len(self.ids))

    def test_without_a_store_a_record_is_read_again_and_refused_if_its_file_has_changed(self):
        with mock.patch.dict(os.environ, TRIPTYCH_PARSED_CACHE="off"):
            store = cache.Records(self.edition)
        held = cache.Remembered(store)
        held.RECENT = 1
        paths = [str(self.edition / f"passages/{n}.toml") for n in range(3)]
        for one, path in zip(self.ids, paths):
            data, key = store.load(path)
            held.put(one, data, path, key)
        self.assertEqual(held[self.ids[0]]["text"], "words 0")
        Path(paths[1]).write_text(f'id = "{self.ids[1]}"\ntext = "other"\n')
        with self.assertRaisesRegex(ValueError, "changed while it was in use"):
            held[self.ids[1]]
        Path(paths[2]).unlink()
        self.assertEqual(held[self.ids[0]]["text"], "words 0")
        with self.assertRaisesRegex(ValueError, "changed while it was in use"):
            held[self.ids[2]]

    def test_a_record_seen_once_stays_what_it_was_even_if_its_file_changes(self):
        self.assertEqual(self.records[self.ids[0]]["text"], "words 0")
        (self.edition / "passages/0.toml").write_text(f'id = "{self.ids[0]}"\ntext = "other"\n')
        for one in self.ids[1:9]:
            self.records[one]
        self.assertEqual(self.records[self.ids[0]]["text"], "words 0")


class LeanTests(unittest.TestCase):
    """A record without its text must be a dict to everything that can take one."""

    def setUp(self):
        held = tempfile.TemporaryDirectory()
        self.addCleanup(held.cleanup)
        self.root = Path(held.name)
        self.path = self.root / "passage.toml"
        self.path.write_text(
            'id = "passage.x"\ntext = "' + "In principio. " * 20 + '"\nlocus = "1.1"\nwhen = 2026-12-23\n'
            '[[transcription_segments]]\nline = 4\ntext = "' + "In principio. " * 20 + '"\n', encoding="utf-8")
        self.records = cache.Records(self.root)
        self.addCleanup(self.records.close)
        self.whole, self.key = self.records.load(str(self.path))
        self.records.flush()

    def lean(self, forget=True):
        made = cache.Lean.of(dict(self.whole), self.records, self.key, str(self.path))
        self.assertIsInstance(made, cache.Lean)
        if forget:
            self.records._last = (None, {})
        return made

    def test_the_text_is_not_held_until_it_is_asked_for(self):
        lean = self.lean()
        self.assertNotIn("In principio", "".join(str(value) for value in dict.values(lean)))
        with mock.patch.object(self.records, "again", side_effect=AssertionError("read")):
            self.assertEqual((lean["locus"], lean.get("id"), len(lean), "text" in lean, list(lean)),
                             ("1.1", "passage.x", 5, True, list(self.whole)))
            self.assertEqual(self.lean(forget=False)["text"], self.whole["text"])
        self.assertEqual(lean["text"], self.whole["text"])

    def test_every_way_of_reading_it_gives_the_text(self):
        whole = self.whole
        ways = {
            "dict": dict, "unpack": lambda d: {**d}, "copy": lambda d: d.copy(), "copy.copy": copy.copy,
            "deepcopy": copy.deepcopy, "pickle": lambda d: pickle.loads(pickle.dumps(d)),
            "items": lambda d: dict(d.items()), "keys and values": lambda d: dict(zip(d.keys(), d.values())),
            "comprehension": lambda d: {name: d[name] for name in d}, "union": lambda d: d | {}, "right union": lambda d: {} | d,
            "keywords": lambda d: (lambda **given: given)(**d), "get": lambda d: {name: d.get(name) for name in d},
            "itemgetter": lambda d: dict(zip(whole, operator.itemgetter(*whole)(d))),
            "pop": lambda d: {name: d.pop(name) for name in list(d)}, "chain": lambda d: dict(collections.ChainMap(d)),
            "popitem": lambda d: dict(reversed([d.popitem() for _ in range(len(d))])),
            "setdefault": lambda d: {name: d.setdefault(name, "wrong") for name in list(d)},
            "proxy": lambda d: dict(types.MappingProxyType(d)), "eval": lambda d: eval(repr(d), {"datetime": datetime}),
        }
        for name, way in ways.items():
            with self.subTest(name):
                got = way(self.lean())
                self.assertEqual((got, list(got)), (whole, list(whole)))
        update = {"id": "before"}
        update.update(self.lean())
        self.assertEqual(update, whole)
        for write in (json.dumps, lambda d, **more: "".join(json.JSONEncoder(**more).iterencode(d))):
            for more in ({}, {"sort_keys": True}, {"indent": 1}):
                self.assertEqual(write(self.lean(), default=str, **more), write(whole, default=str, **more))
        match self.lean():
            case {"text": text}:
                self.assertEqual(text, whole["text"])
        self.assertEqual("%(text)s" % self.lean(), whole["text"])
        self.assertEqual("{text}".format_map(self.lean()), whole["text"])

    def test_equality_and_change(self):
        lean, whole = self.lean(), self.whole
        self.assertTrue(lean == whole and whole == lean and lean == self.lean() and [lean] == [whole])
        self.assertFalse(lean != whole or whole != lean)
        self.assertNotEqual({**whole, "text": "other"}, lean)
        self.assertIsNotNone(lean.stored())
        lean["text"] = None
        self.assertIsNone(lean["text"])
        self.assertIsNone(lean.stored())
        self.assertNotEqual(lean, whole)
        with self.assertRaises(KeyError):
            lean["no such field"]
        with self.assertRaises(KeyError):
            lean.pop("no such field")
        with self.assertRaises(TypeError):
            hash(lean)

    def test_a_lost_cache_is_replaced_by_the_source_and_never_by_a_changed_one(self):
        lean = self.lean()
        self.records.close()
        for part in (self.root / "build/parsed-cache").glob(cache.Records.FILE + "*"):
            part.unlink()
        self.assertEqual(lean["text"], self.whole["text"])
        self.records._last = (None, {})
        self.records.close()
        for part in (self.root / "build/parsed-cache").glob(cache.Records.FILE + "*"):
            part.unlink()
        self.path.write_text(self.path.read_text(encoding="utf-8").replace("principio", "fine"), encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "changed while its library was in use"):
            lean["text"]

    def test_a_record_that_would_save_nothing_stays_whole(self):
        for data, key in ((dict(self.whole), None), ({"id": "x", "text": "short"}, self.key), ({"id": "x"}, self.key)):
            self.assertIs(cache.Lean.of(data, self.records, key, str(self.path)), data)
        with mock.patch.dict(os.environ, TRIPTYCH_PARSED_CACHE="off"):
            store = cache.Records(self.root)
        data, key = store.load(str(self.path))
        self.assertIs(cache.Lean.of(data, store, key, str(self.path)), data)


if __name__ == "__main__":
    unittest.main()
