"""Hold source identities and edition-specific boundaries at the lookup entry point."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import _septuagint as septuagint
from _septuagint import Catalogue


class SeptuagintTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = Catalogue(ROOT)

    def lookup(self, side, term, ch=None, v=None, ordinal=None):
        return self.cat.lookup(side, term, ch, v, ordinal)

    def test_genesis_in_all_three_directions(self):
        greek = self.cat.native_key("Genesis")
        for side, term in [("canonical", "Genesis"), ("native", greek), ("brenton", "Gen")]:
            result = self.lookup(side, term, "1", "1")
            (link,) = result["verse_links"]
            self.assertEqual(link["points"]["native"]["key"], greek)
            self.assertIn("principio", link["points"]["canonical"]["rows"][0]["text"])
            self.assertIn("heaven", link["points"]["brenton"]["rows"][0]["text"])
            self.assertTrue(result["canonical_commentary"]["Gen"]["passage_ids"])

    def test_chapterless_letter_uses_three_different_addresses(self):
        for side, key, ch, v in [
            ("native", "Letter of Jeremiah", "", "1"),
            ("brenton", "EpJer", "1", "2"),
            ("canonical", "Bar", "6", "1"),
        ]:
            result = self.lookup(side, key, ch, v)
            (link,) = result["verse_links"]
            self.assertEqual(link["points"]["native"]["chapter"], "")
            self.assertEqual(link["points"]["brenton"]["verse"], "2")

    def test_separate_english_nehemiah_is_only_the_second_constituent(self):
        self.assertEqual(set(self.lookup("brenton", "2Esd")["canonical_commentary"]), {"2Esd"})
        self.assertEqual(set(self.lookup("brenton", "1Esd")["canonical_commentary"]), {"1Esd", "2Esd"})

    def test_chapter_correspondence_does_not_assert_a_verse_link(self):
        result = self.lookup("canonical", "Nehemiah", "1")
        self.assertIn("11", [x["chapter"] for x in result["chapter_links"]])
        self.assertEqual(result["verse_links"], [])

    def test_appendix_separation_and_blank_labels(self):
        self.assertEqual(self.lookup("native", "Esdras A")["canonical_commentary"], {})
        ode = self.lookup("native", "Odes", "8")
        self.assertEqual([p["brenton_tokens"] for p in ode["parts"]], [["PrMan"]])
        letter = self.lookup("native", "Letter of Jeremiah", "", "")
        self.assertGreater(len(letter["rows"]), 1)
        row = letter["rows"][-1]
        selected = self.lookup("native", "Letter of Jeremiah", ordinal=int(row["ordinal"]))
        self.assertEqual(selected["rows"], [row])
        self.assertEqual(selected["verse_links"], [])
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            self.lookup("native", "Daniel")

    def test_indexed_rows_include_empty_marker_and_lettered_verse(self):
        marker = self.lookup("native", "First Kingdoms", "13", "1")
        self.assertEqual([r["text"] for r in marker["rows"]], [""])
        self.assertEqual(marker["verse_links"], [])
        self.assertTrue(self.lookup("native", "Joshua", "15", "59a")["rows"][0]["text"])
        with self.assertRaises(KeyError):
            self.lookup("native", "Joshua", "15", "900")

    def test_enoch_pages_are_independent_of_scripture_verse_numbers(self):
        result = self.cat.notes("Fragments of Enoch", "791")
        self.assertTrue(result["page_notes"])
        self.assertTrue(all(r["preceding_tei_page_marker"] == "791" for r in result["page_notes"]))
        self.assertNotIn("verse", result["page_notes"][0])
        with self.assertRaises(KeyError):
            self.cat.notes("Genesis", "791")

    def test_every_canonical_book_appears_in_fragment_counts(self):
        result = self.cat.coverage()
        self.assertEqual(len(result["fragment_coverage"]), 73)
        self.assertEqual(sum(r["testament"] == "old" for r in result["fragment_coverage"]), 46)
        self.assertEqual(sum(r["testament"] == "new" for r in result["fragment_coverage"]), 27)
        self.assertEqual(
            result["books_with_fragments"],
            sum(bool(r["held_fragments"]) for r in result["fragment_coverage"]),
        )
        self.assertGreaterEqual(
            sum(r["held_fragments"] for r in result["fragment_coverage"]), result["distinct_fragments"]
        )
        with patch.dict(self.cat.fragments, clear=True):
            empty = self.cat.coverage()
            self.assertEqual(len(empty["fragment_coverage"]), 73)
            self.assertEqual(empty["books_with_fragments"], 0)
            self.assertTrue(all(r["held_fragments"] == 0 for r in empty["fragment_coverage"]))


class SeptuagintNativeFragmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cat = septuagint.Catalogue(ROOT)

    def test_verified_native_passages_resolve_by_label_and_ordinal(self):
        cases = [
            ("001", "46", "28", 1406, "1.192", "running-text"),
            ("005", "6", "12", 207, "5.19", "apparatus"),
            ("005", "32", "43", 899, "5.78", "running-text-and-apparatus"),
            ("006", "21", "42d", 572, "6.22", "running-text"),
            ("008", "4", "8", 99, "7.15", "running-text"),
        ]
        for number, chapter, verse, ordinal, locus, layer in cases:
            with self.subTest(locus=locus):
                key = f"tlg0527.tlg{number}.1st1K-grc1"
                named = self.cat.lookup("native", key, chapter, verse, None)
                addressed = self.cat.lookup("native", key, None, None, ordinal)
                self.assertEqual(named["native_fragments"], addressed["native_fragments"])
                fragment, = [f for f in addressed["native_fragments"] if f["locus"] == locus]
                self.assertEqual((fragment["chapter"], fragment["verse"], fragment["ordinal"]),
                                 (chapter, verse, ordinal))
                self.assertEqual(fragment["evidence"], layer)
                self.assertEqual(fragment["source_reader"], "sources/#passage=" + fragment["passage_id"])
                self.assertTrue(fragment["print_url"].startswith("https://"))

    def test_origen_on_infant_baptism_links_both_texts_to_swetes_one_day_clause(self):
        key = "tlg0527.tlg032.1st1K-grc1"
        stem = "passage.origen.homiliae-in-lucam.2026-sophia-scriptura-"
        expected = {stem + suffix for suffix in ("pl26-latin.14", "claude.14")}
        for query in (("14", "5", None), (None, None, 320)):
            entries = self.cat.lookup("native", key, *query)["native_fragments"]
            found = {e["passage_id"]: e for e in entries if e["passage_id"] in expected}
            self.assertEqual(set(found), expected)
            for entry in found.values():
                self.assertEqual((entry["evidence"], entry["print_page"]), ("running-text", 544))
        earlier = self.cat.lookup("native", key, "14", "4", None)["native_fragments"]
        self.assertTrue(expected.isdisjoint(e["passage_id"] for e in earlier))

    def test_augustine_on_john_24_links_the_two_greek_readings_in_isaiah(self):
        key = "tlg0527.tlg048.1st1K-grc1"
        stem = "passage.augustine.in-iohannis-evangelium-tractatus."
        texts = {
            stem + "2026-sophia-scriptura-pl35-latin.tractate-024",
            stem + "2026-sophia-scriptura-claude.tractate-024",
            stem + "1888-gibb-npnf-tractates-1-37.24.7",
        }
        for chapter, verse, ordinal, page in (("9", "6", 181, 116), ("63", "9", 1215, 215)):
            for query in ((chapter, verse, None), (None, None, ordinal)):
                with self.subTest(query=query):
                    entries = self.cat.lookup("native", key, *query)["native_fragments"]
                    links = {e["passage_id"]: e["print_page"] for e in entries if e["passage_id"] in texts}
                    self.assertEqual(links, dict.fromkeys(texts, page))
        # The TEI groups the promise printed at 35:4 with 35:3. The promise is
        # shared with the Vulgate and supplies no Greek-only clause here.
        entries = self.cat.lookup("native", key, None, None, 672)["native_fragments"]
        self.assertTrue(texts.isdisjoint(e["passage_id"] for e in entries))

    def test_chapter_and_book_show_only_their_own_native_fragments(self):
        key = "tlg0527.tlg005.1st1K-grc1"
        results = self.cat.lookup("native", key, None, None, None)["native_fragments"]
        self.assertTrue({"5.19", "5.78"} <= {r["locus"] for r in results})
        chapter = self.cat.lookup("native", key, "6", None, None)
        self.assertIn("5.19", [r["locus"] for r in chapter["native_fragments"]])
        self.assertTrue(all(r["chapter"] == "6" for r in chapter["native_fragments"]))

    def test_no_inferred_canonical_or_english_fragment_or_neighbouring_verse(self):
        queries = [
            ("canonical", "Jos", "21", "42", None),
            ("brenton", "Jos", "21", "42", None),
            ("native", "Joshua", "21", "42", None),
            ("native", "Joshua", None, None, 571),
            ("native", "Genesis", "46", "29", None),
        ]
        for query in queries:
            with self.subTest(query=query):
                self.assertEqual(self.cat.lookup(*query)["native_fragments"], [])

    def test_stale_numbering_and_stale_source_manifest_are_rejected(self):
        cat = septuagint.Catalogue(ROOT)
        register = yaml.safe_load(septuagint.read_file(ROOT, str(septuagint.NATIVE_FRAGMENTS)))
        fragment = register["fragments"][0]
        with self.assertRaisesRegex(ValueError, "stale native passage review"):
            cat.native_source_passage(fragment["passage_path"], fragment["passage_id"], "0" * 64)
        fragment["ordinal"] += 1
        original = septuagint.read_file
        def wrong_address(root, path):
            if path == str(septuagint.NATIVE_FRAGMENTS):
                return yaml.safe_dump(register).encode()
            return original(root, path)
        with patch.object(septuagint, "read_file", wrong_address):
            with self.assertRaisesRegex(ValueError, "stale native fragment address"):
                cat.native_fragments(fragment["member"])

    def test_sources_product_matches_selected_corpus_reads_and_print_evidence(self):
        class SelectedReads:
            def read(self, path):
                return septuagint.read_file(ROOT, path)

            def paths(self, prefix, suffix):
                return sorted(str(p.relative_to(ROOT)) for p in (ROOT / prefix).glob("*/artifact.toml")
                              if str(p).endswith(suffix))

        baked = self.cat.browser_product()
        self.assertEqual(septuagint.native_browser_product(ROOT, index=SelectedReads()), baked)
        atlas = baked["rows"]
        for member, ordinal, locus in [("001", 1406, "1.192"), ("005", 207, "5.19"),
                                       ("005", 899, "5.78"), ("006", 572, "6.22"), ("008", 99, "7.15")]:
            key = f"tlg0527.tlg{member}.1st1K-grc1"
            native = self.cat.lookup("native", key, None, None, ordinal)
            fragment, = [f for f in native["native_fragments"] if f["locus"] == locus]
            row = atlas[f"{key}/{ordinal}"]
            self.assertEqual(row["text"], native["rows"][0]["text"])
            self.assertIn("CC BY-SA", row["rights_basis"])
            self.assertIn(f"{key}%2F{ordinal}", fragment["native_reader"])
            self.assertTrue(any(item["passage_id"] == fragment["passage_id"] and
                                item["evidence"] == fragment["evidence"] and item["print_url"] == fragment["print_url"]
                                for item in row["commentary"]))
