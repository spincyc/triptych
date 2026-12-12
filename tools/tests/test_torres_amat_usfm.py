"""The Torres Amat verse text is a replayable reading of its retained USFM."""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import _projection  # noqa: E402
import _torres_amat_usfm as usfm  # noqa: E402

EDITION = ROOT / "src/sources/works/felix-torres-amat/sagrada-biblia/editions/1883-barcelona-montaner-y-simon"
ARTIFACTS = EDITION / "artifacts"
EDITION_ID = "edition.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon"
PREFIX = "artifact.felix-torres-amat.sagrada-biblia.1883-barcelona-montaner-y-simon."
DOUAY = ROOT / "src/sources/works/english-college-of-douay/douay-rheims-bible/editions/challoner-gutenberg-1581/artifacts"
CLEMENTINE = ROOT / "src/sources/works/catholic-church/vulgata-clementina/editions/ebible-latvuc/artifacts"
BOOK_INDEX_SCHEMA = ROOT / "src/common/document-schemas/bible-book-index.schema.json"

# The chapters whose printed verse numbers differ from the tracked Clementine's,
# measured on 2026-12-12. A change in either text moves this set and must be read.
DIVERGENT_FROM_CLEMENTINE = {("Ps", 15), ("Ecclus", 29), ("Is", 45), ("1Thess", 4), ("2Thess", 2)}

# Every verse the Claude First and Second Sundays of Advent, Year B, bind in the
# Douay-Rheims (research/source-bindings.toml of pc-s01 and pc-s02), in the
# Vulgate numbering this printing shares. Each must be collated on the scans.
ADVENT_LOCI = (
    ("Is", 63, 15, 19), ("Is", 64, 1, 12), ("Ps", 24, 1, 4), ("Ps", 79, 1, 20), ("Ps", 84, 1, 14),
    ("1Cor", 1, 1, 10), ("Mark", 13, 1, 4), ("Mark", 13, 28, 37), ("Is", 30, 15, 33), ("Is", 40, 1, 12),
    ("2Pet", 3, 1, 18), ("Mark", 1, 1, 15), ("Luke", 3, 1, 9), ("Bar", 4, 30, 37), ("Bar", 5, 1, 9),
    ("Mal", 3, 1, 1),
)


def sole(pattern: str) -> Path:
    found = sorted(ARTIFACTS.glob(pattern))
    if len(found) != 1:
        raise AssertionError(f"expected one {pattern}, found {len(found)}")
    return found[0]


def table(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))


def manifest(directory: Path) -> dict:
    with (directory / "artifact.toml").open("rb") as handle:
        return tomllib.load(handle)


def verses(root: Path) -> dict[tuple[str, int, int], str]:
    out = {}
    for path in root.glob("verse-text-*/*.tsv"):
        for row in table(path):
            out[(row["book"], int(row["chapter"]), int(row["verse"]))] = row["text"]
    return out


def locus(value: str) -> tuple[str, int, int]:
    token, chapter, verse = value.rsplit(".", 2)
    return token, int(chapter), int(verse)


class Parser(unittest.TestCase):
    GOOD = b"\\id ISA La Sagrada Biblia\n\\h La Profec\xc3\xada de Isa\xc3\xadas\n\\c 1\n\\v 1 Vision  de Isa\xc3\xadas.\n\\v 3 Oid.\n\\c 2\n\\v 1 Palabra.\n"

    def test_reads_the_four_markers(self):
        code, title, rows = usfm.parse(self.GOOD)
        self.assertEqual((code, title), ("ISA", "La Profecía de Isaías"))
        self.assertEqual(rows, [(1, 1, "Vision de Isaías."), (1, 3, "Oid."), (2, 1, "Palabra.")])
        self.assertEqual(usfm.verse_tsv(self.GOOD, "Is").decode(),
                         "book\tchapter\tverse\ttext\nIs\t1\t1\tVision de Isaías.\nIs\t1\t3\tOid.\nIs\t2\t1\tPalabra.\n")

    def test_refuses_what_it_does_not_understand(self):
        bad = {
            "unknown marker": self.GOOD.replace(b"\\v 3 Oid.", b"\\p\n\\v 3 Oid."),
            "inline marker": self.GOOD.replace(b"Oid.", b"Oid \\add y\\add*."),
            "unordered": self.GOOD.replace(b"\\v 3", b"\\v 1"),
            "chapter gap": self.GOOD.replace(b"\\c 2", b"\\c 3"),
            "verse before chapter": self.GOOD.replace(b"\\c 1\n", b""),
            "range label": self.GOOD.replace(b"\\v 3", b"\\v 2-3"),
            "empty verse": self.GOOD.replace(b"\\v 3 Oid.", b"\\v 3 "),
            "tab": self.GOOD.replace(b"Oid.", b"Oid\t."),
            "no final newline": self.GOOD[:-1],
            "byte-order mark": b"\xef\xbb\xbf" + self.GOOD,
            "stray text": self.GOOD + b"texto suelto\n",
        }
        for name, payload in bad.items():
            with self.subTest(name), self.assertRaises(usfm.UsfmError):
                usfm.parse(payload)
        with self.assertRaises(usfm.UsfmError):
            usfm.verse_tsv(self.GOOD, "Is a")


class Registration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = table(sole("book-index-*/book-index.tsv"))
        cls.douay = table(sole_in(DOUAY, "book-index-a7271aac/book-index.tsv"))
        cls.text = verses(ARTIFACTS)

    def test_every_verse_file_replays_from_its_usfm_member(self):
        self.assertEqual(len(self.index), 73)
        zip_id = manifest(sole("emendatio-usfm-zip-*"))["id"]
        for row, code in zip(self.index, usfm.USFM_CODES):
            with self.subTest(row["token"]):
                number = f"{int(row['ordinal']):02d}"
                member_dir = sole(f"usfm-{number}-{code.lower()}-*")
                member = (member_dir / f"{code}.usfm").read_bytes()
                member_record = manifest(member_dir)
                self.assertEqual(member_record["derived_from"], zip_id)
                self.assertEqual(member_record["sha256"], hashlib.sha256(member).hexdigest())
                verse_dir = sole(f"verse-text-{number}-*")
                payload = (verse_dir / row["file"]).read_bytes()
                record = manifest(verse_dir)
                self.assertEqual(record["derived_from"], member_record["id"])
                self.assertEqual(record["sha256"], hashlib.sha256(payload).hexdigest())
                self.assertEqual(record["id"], PREFIX + verse_dir.name)
                self.assertTrue(verse_dir.name.endswith(record["sha256"][:8]))
                self.assertEqual(usfm.verse_tsv(member, row["token"]), payload)
                parsed_code, title, rows = usfm.parse(member)
                self.assertEqual(parsed_code, code)
                self.assertEqual(row["note"], f"printed title: {title}")
                self.assertEqual(int(row["chapters"]), len({c for c, _, _ in rows}))
                self.assertEqual(int(row["verses"]), len(rows))

    def test_book_index_shares_douay_identity_and_its_row_schema(self):
        schema = json.loads(BOOK_INDEX_SCHEMA.read_text(encoding="utf-8"))
        for row, douay in zip(self.index, self.douay):
            self.assertLessEqual(set(schema["required"]), set(row))
            for field, value in row.items():
                rule = schema["properties"][field]
                self.assertGreaterEqual(len(value), rule.get("minLength", 0), field)
                if "pattern" in rule:
                    self.assertRegex(value, "^(?:" + rule["pattern"].strip("^$") + ")$", field)
                if "enum" in rule:
                    self.assertIn(value, rule["enum"], field)
            for field in ("ordinal", "token", "testament", "douay_title", "modern_name", "missal_latin_abbreviation"):
                self.assertEqual(row[field], douay[field], (row["token"], field))
            self.assertRegex(row["file"], rf"^{int(row['ordinal']):02d}-[a-z0-9-]+\.tsv$")

    def test_no_name_reaches_two_books(self):
        owner: dict[str, str] = {}
        for row in self.index:
            names = [row["token"], row["modern_name"], row["douay_title"], row["edition_title"],
                     *row["alternate_names"].split(";")]
            for name in names:
                key = " ".join(name.replace(".", " ").split()).casefold()
                if key:
                    self.assertEqual(owner.setdefault(key, row["token"]), row["token"], name)

    def test_divergent_chapters_and_their_alias_rows(self):
        clementine = verses(CLEMENTINE)
        def chapters(text):
            out: dict[tuple[str, int], set[int]] = {}
            for book, chapter, verse in text:
                out.setdefault((book, chapter), set()).add(verse)
            return out

        mine, theirs = chapters(self.text), chapters(clementine)
        self.assertEqual(set(mine), set(theirs))
        self.assertEqual({key for key in mine if mine[key] != theirs[key]}, DIVERGENT_FROM_CLEMENTINE)
        rows = _projection.alias_rows(EDITION)
        self.assertTrue(rows)
        explained = set()
        for row in rows:
            token, chapter, verse = locus(row.cited_locus)
            explained.add((token, chapter))
            if row.resolves_to:
                self.assertIn(locus(row.resolves_to), self.text, row)
            else:
                self.assertEqual(row.kind, "unrecorded", row)
            if row.kind == "merge" and row.resolves_to != row.cited_locus:
                self.assertNotIn((token, chapter, verse), self.text, row)
        # Psalm 15 is divergent from the Clementine only: this printing numbers
        # its eleven verses as the concordance's witness does, so it needs no row.
        self.assertEqual(DIVERGENT_FROM_CLEMENTINE - explained, {("Ps", 15)})


class Collation(unittest.TestCase):
    def test_every_advent_verse_was_collated_on_the_scans(self):
        text = verses(ARTIFACTS)
        rows = table(sole("scan-collation-*/scan-collation.tsv"))
        corrections = table(sole("scan-corrections-*/scan-corrections.tsv"))
        seen = {}
        for row in rows:
            key = locus(row["locus"])
            self.assertIn(key, text, row)
            self.assertNotIn(key, seen, row)
            self.assertIn(row["outcome"], {"agrees", "differs"}, row)
            self.assertRegex(row["ia_item"], r"^AI15[6-9]$")
            self.assertRegex(row["leaf"], r"^[0-9]{4}$")
            self.assertRegex(row["leaf_sha256"], r"^[0-9a-f]{64}$")
            self.assertRegex(row["checked_on"], r"^\d{4}-\d{2}-\d{2}$")
            seen[key] = row
        for token, chapter, first, last in ADVENT_LOCI:
            for verse in range(first, last + 1):
                self.assertIn((token, chapter, verse), seen, (token, chapter, verse))
        differing = {key for key, row in seen.items() if row["outcome"] == "differs"}
        corrected = set()
        for row in corrections:
            key = locus(row["locus"])
            self.assertIn(key, differing, row)
            self.assertIn(row["transcription"], text[key], row)
            self.assertNotEqual(row["transcription"], row["printed"], row)
            corrected.add(key)
        self.assertEqual(corrected, differing)


def sole_in(root: Path, pattern: str) -> Path:
    found = sorted(root.glob(pattern))
    if len(found) != 1:
        raise AssertionError(f"expected one {pattern}, found {len(found)}")
    return found[0]


if __name__ == "__main__":
    unittest.main()
