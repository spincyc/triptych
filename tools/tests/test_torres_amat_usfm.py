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

import _bible_artifacts  # noqa: E402
import _bible_reader  # noqa: E402
import _loci  # noqa: E402
import _projection  # noqa: E402
import _psalter  # noqa: E402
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
                self.assertEqual(record["rights_status"], "public-domain")
                self.assertEqual(member_record["license"], "CC0-1.0")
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

    def test_isaiah_range_preserves_the_earlier_correspondences(self):
        previous = ARTIFACTS / "verse-aliases-fb680fb9"
        isaiah = ARTIFACTS / "verse-aliases-d8a95b4d" / "verse-aliases.tsv"
        record = manifest(isaiah.parent)
        self.assertIn(manifest(previous)["id"], record["projected_from"])
        self.assertIn(manifest(ARTIFACTS / "scan-collation-f5fb50f1")["id"], record["projected_from"])
        rows = table(isaiah)
        added, = [row for row in rows if row["kind"] == _projection.WHOLE_RANGE]
        self.assertEqual((added["cited_locus"], added["resolves_to"]), ("Is.45.23-23", "Is.45.23-24"))
        rows.remove(added)
        self.assertEqual(rows, table(previous / "verse-aliases.tsv"))

    def test_habakkuk_rows_are_appended_to_the_earlier_table(self):
        earlier = ARTIFACTS / "verse-aliases-d8a95b4d"
        selected = _bible_artifacts.select_verse_aliases(EDITION)
        self.assertIn(manifest(earlier)["id"], manifest(selected.parent)["projected_from"])
        before, after = table(earlier / "verse-aliases.tsv"), table(selected)
        self.assertEqual(after[:len(before)], before)
        self.assertEqual([(row["cited_locus"], row["resolves_to"]) for row in after[len(before):]],
                         [("Hab.3.1", ""), ("Hab.3.2", ""), ("Hab.3.2-2", "Hab.3.1-2")])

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
        for _, targets in _projection.whole_runs(rows).values():
            for target in targets:
                self.assertIn(target, self.text)
        explained = set()
        for row in rows:
            if row.kind == _projection.WHOLE_RANGE:
                continue
            token, chapter, verse = locus(row.cited_locus)
            explained.add((token, chapter))
            if row.resolves_to:
                self.assertIn(locus(row.resolves_to), self.text, row)
            else:
                # The canticle's title stands outside this printing's numbered text.
                self.assertEqual(row.kind, "absent" if row.cited_locus == "Hab.3.1" else "unrecorded", row)
            if row.kind == "merge" and row.resolves_to != row.cited_locus:
                self.assertNotIn((token, chapter, verse), self.text, row)
        # Psalm 15 is divergent from the Clementine only: this printing numbers
        # its eleven verses as the concordance's witness does, so it needs no row.
        self.assertEqual(DIVERGENT_FROM_CLEMENTINE - explained, {("Ps", 15)})


class Collation(unittest.TestCase):
    def test_every_advent_verse_was_collated_on_the_scans(self):
        text = verses(ARTIFACTS)
        # The second reading of Isaiah 40:10 corrected the original record.
        # Each collation has its own corrections and remains separately citable.
        for collation, corrections, isaiah in (
            ("scan-collation-6fcf70b4", "scan-corrections-713b360d", "agrees"),
            ("scan-collation-f5fb50f1", "scan-corrections-26102476", "differs"),
        ):
            with self.subTest(collation=collation):
                rows = table(ARTIFACTS / collation / "scan-collation.tsv")
                changes = table(ARTIFACTS / corrections / "scan-corrections.tsv")
                self.check_collation(text, rows, changes, isaiah)

    def check_collation(self, text, rows, corrections, isaiah):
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
        self.assertEqual(seen["Is", 40, 10]["outcome"], isaiah)
        for token, chapter, first, last in ADVENT_LOCI:
            for verse in range(first, last + 1):
                self.assertIn((token, chapter, verse), seen, (token, chapter, verse))
        differing = {key for key, row in seen.items() if row["outcome"] == "differs"}
        corrected = set()
        for row in corrections:
            key = locus(row["locus"])
            self.assertIn(key, differing, row)
            self.assertEqual((row["ia_item"], row["leaf"]), (seen[key]["ia_item"], seen[key]["leaf"]))
            self.assertIn(row["transcription"], text[key], row)
            self.assertNotEqual(row["transcription"], row["printed"], row)
            corrected.add(key)
        self.assertEqual(corrected, differing)


class StudyBible(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bible = _bible_reader.Bible(ARTIFACTS)
        cls.reader = next(reader for reader in _loci.edition_readers() if reader.id == "torres-amat")

    def test_public_offer_identifies_the_transcription_and_its_study_use(self):
        offer, = _bible_reader.manifest_document({"torres-amat"})["bibles"]
        self.assertEqual(offer["source_id"], EDITION_ID)
        self.assertEqual(offer["language"], "es")
        self.assertEqual(offer["rights"], "public-domain")
        self.assertIn("Torres Amat", offer["label"])
        for word in ("Emendatio", "estudio", "Leccionario"):
            self.assertIn(word, offer["edition"])
        self.assertEqual(offer["loci"], "vulgate")
        self.assertEqual(offer["psalter"], "gallican")
        self.assertEqual(offer["psalm_titles"], "numbered")

    def test_book_titles_in_both_languages_address_the_same_spanish_chapters(self):
        for row in table(sole("book-index-*/book-index.tsv")):
            for title in (row["edition_title"], row["modern_name"]):
                self.assertEqual(self.bible.token(title), row["token"], title)
        self.assertEqual(len(self.bible.chapters), 1334)
        self.assertEqual(len(self.bible.verses), 35807)

    def test_browser_and_index_find_the_same_printed_verses(self):
        # These readings distinguish a shifted selection from another real verse.
        for book, chapter, first, last, count, opening in (
            ("Ps", 115, 10, 19, 10, "Aleluya. Creí á Dios"),
            ("Ps", 147, 12, 20, 9, "Aleluya. Alaba al Señor, oh Jerusalem"),
            ("Ps", 125, 6, 7, 1, "Cuando iban, esparcian llorando"),
            ("Ecclus", 29, 16, 18, 1, "Peleará contra tu enemigo"),
            ("Is", 45, 23, 23, 2, "Jurado he por mí mismo"),
            ("1Thess", 4, 13, 18, 6, "En órden á los difuntos"),
            ("2Thess", 2, 14, 14, 1, "A la cual os llamó"),
        ):
            with self.subTest(book=book, chapter=chapter):
                native, problem = _loci.placed(self.reader, book, [
                    {"chapter": chapter, "first": first, "last": last},
                ])
                self.assertEqual(problem, "")
                selection, = native
                self.assertEqual(selection["chapter"], chapter)
                printed = [
                    self.bible.verses[book, chapter, v]
                    for v in range(selection["first"], selection["last"] + 1)
                ]
                self.assertTrue(printed[0].startswith(opening), printed[0])
                self.assertEqual(len(printed), count)
                texts, problem, _, _ = self.bible.span(book, {
                    "begin": {"chapter": chapter, "verse": first},
                    "end": {"chapter": chapter, "verse": last},
                })
                self.assertEqual(problem, "")
                self.assertEqual(texts, printed)

    def test_advent_wednesday_includes_both_halves_of_the_oath_and_the_chapter_end(self):
        # Is 45:23 cannot be answered by one native verse. In the third
        # selection of Advent III Wednesday the oath must be read in full.
        self.assertIsNone(self.bible.verse("Is", 45, 23))
        self.assertEqual(_loci.placed(self.reader, "Is", [
            {"chapter": 45, "first": 21, "last": 25},
        ]), ([{"chapter": 45, "first": 21, "last": 26}], ""))
        texts, problem, _, _ = self.bible.span("Is", {
            "begin": {"chapter": 45, "verse": 21, "part": "b"},
            "end": {"chapter": 45, "verse": 25},
        })
        self.assertEqual(problem, "")
        self.assertEqual(texts, [self.bible.verses["Is", 45, v] for v in range(21, 27)])
        self.assertIn("Ante mí se doblará toda rodilla", texts[3])
        self.assertIn("toda la posteridad de Israél", texts[-1])

    def test_the_open_end_of_isaiah_45_reaches_the_last_printed_verse_once(self):
        self.assertEqual(_loci.placed(self.reader, "Is", [{"chapter": 45}]), (
            [{"chapter": 45, "first": 1, "last": 26}], "",
        ))
        texts, problem, _, _ = self.bible.span("Is", {"begin": {"chapter": 45}})
        self.assertEqual(problem, "")
        self.assertEqual(texts, [self.bible.verses["Is", 45, v] for v in range(1, 27)])

    def test_whole_verse_split_requires_a_refusal_and_an_explained_printed_range(self):
        refused = _projection.Row("Is.45.23", "", "unrecorded", "No single carrier")
        split = _projection.Row("Is.45.23-23", "Is.45.23-24", "whole-range", "Two printed verses")
        for rows in (
            [split],
            [refused, split, split],
            [refused, split._replace(note="")],
            [refused, split._replace(cited_locus="Is.45.23-22")],
            [refused, split._replace(resolves_to="Is.45.23-23")],
        ):
            with self.subTest(rows=rows), self.assertRaises(_projection.ProjectionError):
                _projection.whole_runs(rows)

    def test_displaced_or_inseparable_verse_refuses_even_if_the_number_exists(self):
        for key in (("Ps", 42, 5), ("1Thess", 4, 11), ("1Thess", 4, 12), ("2Thess", 2, 11)):
            with self.subTest(locus=key):
                self.assertIn(key, self.bible.verses)
                self.assertIsNone(self.bible.verse(*key))
                book, chapter, verse = key
                native, problem = _loci.placed(self.reader, book, [
                    {"chapter": chapter, "first": verse, "last": verse},
                ])
                self.assertEqual(native, [])
                self.assertIn(_loci.NOT_CARRIED, problem)

    def test_a_reading_ending_before_the_joined_verse_is_complete_refuses_in_full(self):
        # 1 Thess 4:9–11 ends before the second half of printed verse 11.
        text, problem = self.bible.passage("1Thess", [{
            "begin": {"chapter": 4, "verse": 9},
            "end": {"chapter": 4, "verse": 11},
        }])
        self.assertEqual(text, "")
        self.assertIn(_loci.NOT_CARRIED, problem)
        positions, problem = _loci.placed(self.reader, "1Thess", [
            {"chapter": 4, "first": 9, "last": 11},
        ])
        self.assertEqual(positions, [])
        self.assertIn(_loci.NOT_CARRIED, problem)
        self.assertIsNone(self.bible.token("4 Esdras"))

    def test_an_absorbed_verse_note_requires_more_than_one_cited_verse(self):
        row = next(r for r in _psalter.departures("torres-amat", "vulgate") if r.absorbed_note)
        with self.assertRaises(_psalter.PsalterError):
            _psalter._check_shape("test", row._replace(cited=row.printed))


def sole_in(root: Path, pattern: str) -> Path:
    found = sorted(root.glob(pattern))
    if len(found) != 1:
        raise AssertionError(f"expected one {pattern}, found {len(found)}")
    return found[0]


if __name__ == "__main__":
    unittest.main()
