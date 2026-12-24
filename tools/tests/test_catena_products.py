"""How the Catena is cut up for a reader, and what each row says before it is opened.

The arithmetic here decides which file holds a passage's words. Two producers
ask for it and never compare notes, so the first tests are that the answer
depends on the records alone. The rest hold the four statements a row makes:
who made the translation, how the passage stands to the chapter, what it begins
with, and in what order it comes.
"""
from __future__ import annotations

from collections import Counter
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tools" / "tests"))

import _catena  # noqa: E402
import _catena_notes  # noqa: E402
import _catena_products as products  # noqa: E402
import _catena_search  # noqa: E402
import _gzip_packs  # noqa: E402
from _product_data import browser_data_root  # noqa: E402
from test_catena import CatenaFixture  # noqa: E402

PASSAGE = "passage.augustine.de-civitate-dei.dods-1871.11.7"


def extent(token, first, verse, last=None, end=None):
    return {"token": token, "first_chapter": first, "first_verse": verse,
            "last_chapter": first if last is None else last, "last_verse": verse if end is None else end}


class PartTests(unittest.TestCase):
    def plan(self, rows, sizes=None, homes=None):
        sizes = sizes or {}
        return products.part_plan(rows, lambda one: sizes.get(one, 10), homes)

    def row(self, identifier, home=("Gen", 1), links=()):
        return {"id": identifier, "home": home, "links": list(links)}

    def test_versions_stay_together_at_the_home_of_the_first(self):
        rows = [self.row("latin", ("Gen", 1), ["english"]), self.row("other"),
                self.row("english", ("Gen", 3)), self.row("spanish", ("Gen", 1), ["english"])]
        plan = self.plan(rows)
        self.assertEqual({plan[one] for one in ("latin", "english", "spanish")}, {("Gen", 1, 1)})
        self.assertEqual(list(plan), ["latin", "english", "spanish", "other"])

    def test_a_full_part_closes_and_a_passage_is_never_divided(self):
        weight = products.PART_WEIGHT
        rows = [self.row("a"), self.row("b", links=["b-en"]), self.row("b-en"), self.row("c")]
        plan = self.plan(rows, {"a": weight - 5, "b": 4, "b-en": 4, "c": 1})
        self.assertEqual([plan[one][2] for one in ("a", "b", "b-en", "c")], [1, 2, 2, 2])
        # One passage larger than a part still gets one, alone.
        self.assertEqual(self.plan([self.row("huge")], {"huge": weight * 2})["huge"], ("Gen", 1, 1))

    def test_a_limited_build_agrees_with_the_whole_one(self):
        rows = [self.row(f"{token}-{n}", (token, n % 3), [f"{token}-{n + 3}"])
                for token in ("Gen", "Ps") for n in range(9)]
        asked = []
        whole = self.plan(rows)
        some = products.part_plan(rows, lambda one: asked.append(one) or 10, {("Ps", 2)})
        self.assertEqual(some, {one: place for one, place in whole.items() if place[:2] == ("Ps", 2)})
        self.assertEqual(set(asked), set(some))

    def test_one_book_asked_alone_gives_what_the_whole_library_gives(self):
        """The build asks book by book, the Source Library asks once; one of them must not be wrong."""
        def fragment(identifier, token, chapter, *english):
            return {"passage_id": identifier, "work_id": "work.a.b", "extent": {
                        "token": token, "first_chapter": chapter, "first_verse": 1,
                        "last_chapter": chapter, "last_verse": 2},
                    "english_versions": [{"passage_id": one} for one in english]}

        # The English of `ps-1` opens in Genesis, so the two books share a group.
        edges = {"fragments": [
            *(fragment(f"gen-{n}", "Gen", 1 + n % 2) for n in range(6)), fragment("ps-1-en", "Gen", 2),
            fragment("ps-1", "Ps", 1, "ps-1-en"), *(fragment(f"ps-{n}", "Ps", 1 + n % 2) for n in range(2, 6))]}
        works = {"work.a.b": {"responsible": "Ambrose", "title": "Hexameron", "composed": "ca. 386"}}
        passages = {one["passage_id"]: {"locus": one["passage_id"], "text": "word " * (products.PART_WEIGHT // 12)}
                    for one in edges["fragments"]}
        planned = _catena.TextParts(works, passages, edges, _catena_notes.ReaderNotes())
        whole = planned.places()
        self.assertEqual(set(whole), set(passages))
        self.assertGreater(max(part for *_, part in whole.values()), 1)
        apart = {}
        for token in ("Gen", "Ps"):
            here = planned.places({(token, chapter) for chapter in range(1, 9)})
            self.assertFalse(set(here) & set(apart))
            apart.update(here)
        self.assertEqual(apart, whole)
        self.assertEqual(whole["ps-1"], whole["ps-1-en"])
        self.assertEqual(planned.homes_of(["ps-1-en"]), {("Gen", 2), ("Ps", 1)})

    def test_a_part_without_words_or_over_its_limit_is_refused(self):
        with self.assertRaisesRegex(products.ProductsError, "no text"):
            products.part_bytes("01-gen/001-1", [("a", {"id": "a", "text": " "})])
        noise = os.urandom(products.PART_LIMIT).hex()
        with self.assertRaisesRegex(products.ProductsError, "limit"):
            products.part_bytes("01-gen/001-1", [("a", {"id": "a", "text": noise})])


class OrderTests(unittest.TestCase):
    def test_locators_compare_as_numbers(self):
        found = sorted(["1.10", "1.2", "10", "2", "1.2a", "Homily 3", ""], key=products.locator_key)
        self.assertEqual(found, ["", "1.2", "1.2a", "1.10", "2", "10", "Homily 3"])

    def test_a_lead_is_dated_by_a_number_or_not_at_all(self):
        self.assertEqual([products.lead_year(one) for one in ("391", 1620, "c. 400", None, "", True)],
                         [391, 1620, None, None, None, None])

    def test_a_date_before_an_undated_work_and_scripture_before_locator(self):
        def row(identifier, date, chapter, locator):
            return {"id": identifier, "date": date, "author": "A", "work": "W", "locator": locator,
                    "extent": extent("Gen", chapter, 1)}
        rows = [row("undated", None, 1, "1"), row("late", 400, 1, "1.10"),
                row("early", 400, 1, "1.2"), row("next", 400, 2, "1.1")]
        self.assertEqual([one["id"] for one in sorted(rows, key=products.reading_key)],
                         ["early", "late", "next", "undated"])


class OpeningTests(unittest.TestCase):
    CASES = {
        "34. Accept again: The knowledge": "Accept again: The knowledge",
        "[Homily 22.] “What have I to do": "“What have I to do",
        "(Vers. 15.) Butyrum et mel": "Butyrum et mel",
        "17. [vers. 13.] Quoniam tu": "Quoniam tu",
        "Verse 12 12. Thus says the Lord": "Thus says the Lord",
        "Verses 9 and 10: Stripping Yourselves of the Old Man 9 and 10. Stripping yourselves": "Stripping yourselves",
        "Verse 2: After He Had Grown Warm with Wine 2. AFTER HE HAD": "AFTER HE HAD",
        "Synopsis of the Chapter Tola is chosen": "Tola is chosen",
        "κʹ. « Προφητείας μὴ": "« Προφητείας μὴ",
        "Chapter XV. That the rational soul": "That the rational soul",
        # Not markers: the words of the text.
        "2 Timothy iii. 16, 17 All Scripture": "2 Timothy iii. 16, 17 All Scripture",
        "By the return of the\n  commemoration": "By the return of the commemoration",
        "In principio [creavit] Deus": "In principio [creavit] Deus",
    }

    def test_markers_go_and_words_stay(self):
        for text, expected in self.CASES.items():
            with self.subTest(text=text):
                self.assertEqual(products.opening_words(text), expected)

    def test_it_is_cut_at_a_word_and_adds_nothing(self):
        text = "word " * 100
        found = products.opening_words(text)
        self.assertLessEqual(len(found), products.OPENING_LIMIT)
        self.assertTrue(found.endswith("word"))
        self.assertTrue(" ".join(text.split()).startswith(found))

    def test_a_passage_that_is_all_marker_keeps_its_words(self):
        self.assertEqual(products.opening_words("[Homily 22.]"), "[Homily 22.]")

    def test_a_chapter_over_its_limit_shortens_every_opening_alike(self):
        words = {f"p{n}": " ".join(os.urandom(4).hex() for _ in range(40)) for n in range(1400)}
        body = products.chapter_bytes({"token": "Gen", "chapter": 1, "fragments": [
            {"id": one, "language": "en"} for one in words]}, words)
        self.assertLessEqual(len(body), products.CHAPTER_LIMIT)
        rows = json.loads(_gzip_packs.gunzip_bytes(body))["fragments"]
        lengths = {len(row["opening"]) for row in rows}
        self.assertLess(max(lengths), products.OPENING_LIMIT)
        self.assertLessEqual(max(lengths) - min(lengths), 9)

    def test_only_what_has_no_english_opens_in_its_own_language(self):
        self.assertTrue(products.carries_opening({"language": "en", "english_versions": []}))
        self.assertTrue(products.carries_opening({"language": "la"}))
        self.assertFalse(products.carries_opening({"language": "la", "english_versions": [{"passage_id": "x"}]}))


class RelationTests(unittest.TestCase):
    ORDER = ["Gen", "Ex", "Lev", "Num", "Deut", "Jos", "Judg", "Ruth", "Ps", "Matt", "Mark", "Luke", "John", "1Cor"]

    def subject(self, title, homes=None, recorded=()):
        named = lambda text: {"Gen"} if "Genesi" in text else set()
        return products.subject_books([title], Counter(homes or {}), recorded, self.ORDER, named)

    def test_a_subject_is_recorded_named_or_where_most_of_the_work_stands(self):
        self.assertEqual(self.subject("De Genesi ad litteram"), {"Gen"})
        self.assertEqual(self.subject("Quaestiones in Heptateuchum"), set(self.ORDER[:7]))
        self.assertEqual(self.subject("De Noe", {"Gen": 238, "Rom": 8}), {"Gen"})
        self.assertEqual(self.subject("Contra Faustum", {"Ex": 1}, ["Ex"]), {"Ex"})

    def test_a_work_on_something_else_has_no_subject_here(self):
        self.assertEqual(self.subject("De civitate Dei", {"Gen": 25, "Ps": 10, "Mal": 9, "Jon": 8}), set())
        # Two passages of a treatise are no evidence of what it is about.
        self.assertEqual(self.subject("De officiis", {"1Cor": 10, "Gen": 4}), set())
        self.assertEqual(self.subject("Sermo CLXXI", {"1Cor": 5}), {"1Cor"})

    def test_relation_is_answered_for_the_chapter_asked_about(self):
        def ask(extents, token, chapter, subjects=frozenset({"Gen"})):
            return products.relation(extents, token, chapter, subjects, 50, 25)
        self.assertEqual(ask([extent("Gen", 1, 3)], "Gen", 1), "direct")
        self.assertEqual(ask([extent("Gen", 1, 3), extent("1Cor", 13, 1)], "1Cor", 13), "passing")
        self.assertEqual(ask([extent("Gen", 1, 1, 50, 25)], "Gen", 7), "bookwide")
        self.assertEqual(ask([extent("Gen", 2, 1, 5, 3)], "Gen", 4), "bookwide")
        self.assertEqual(ask([extent("Gen", 2, 1, 4, 3)], "Gen", 4), "direct")
        # A close comment on this chapter outweighs a wide one on the same row.
        self.assertEqual(ask([extent("Gen", 1, 1, 50, 25), extent("Gen", 7, 2)], "Gen", 7), "direct")

    def test_all_of_a_one_chapter_book_is_the_book(self):
        whole = products.relation([extent("Philem", 1, 1, 1, 25)], "Philem", 1, frozenset(), 1, 25)
        self.assertEqual(whole, "bookwide")
        self.assertEqual(
            products.relation([extent("Philem", 1, 1, 1, 3)], "Philem", 1, frozenset({"Philem"}), 1, 25), "direct")


class TranslationKindTests(unittest.TestCase):
    def kind(self, *names, language="en", **record):
        return products.translation_kind({"language": language, "translators": list(names), **record})

    def test_a_named_model_is_a_machine(self):
        for name in ("Claude Opus 4.6 (Anthropic), published by Lapide.org", "Claude (Sophia Scriptura)",
                     "ChatGPT (OpenAI AI model, version unspecified)", "Migne Reading Room, using Claude (Anthropic)",
                     "Sophia Scriptura (Claude Opus 5.5, Anthropic)"):
            with self.subTest(name=name):
                self.assertEqual(self.kind(name), "machine")
        self.assertEqual(self.kind("Lapide.org", title="Commentary (AI translation)"), "machine")

    def test_a_named_person_is_a_human_even_one_called_claude(self):
        for name in ("Marcus Dods", "José Cayetano Díaz de Beyral", "Claude Chavasse", "Jerome",
                     "John Patrick Crichton-Stuart, third Marquess of Bute"):
            with self.subTest(name=name):
                self.assertEqual(self.kind(name), "human")

    def test_help_is_said_to_be_help(self):
        self.assertEqual(self.kind("SermonIndex (AI-assisted translation)"), "machine-assisted")
        self.assertEqual(self.kind("Marcus Dods", "Claude (Anthropic)"), "machine-assisted")

    def test_an_earlier_step_does_not_answer_for_this_one(self):
        self.assertEqual(self.kind("Jerome (Greek to Latin)", "Claude (Anthropic) (Latin to English)"), "machine")
        self.assertEqual(self.kind("Mischa Hooker (Latin to English)", "Jerome (Greek to Latin)"), "human")
        # Nor does it where this step has no credit at all.
        self.assertIsNone(self.kind("Rufinus of Aquileia (Greek to Latin)"))
        self.assertIsNone(self.kind("Anonymous ancient translator (Greek to Latin)"))

    def test_an_ancient_translator_is_a_human_without_a_name(self):
        for name in ("Anonymous ancient translator", "Anonymous translator, fourth or fifth century",
                     "Anonymous translator working for Cassiodorus, sixth century"):
            with self.subTest(name=name):
                self.assertEqual(self.kind(name, language="la", date="2026-11-06", notes="Read by OCR."), "human")
                self.assertEqual(self.kind(name + " (Greek to Latin)", "Claude (Anthropic) (Latin to English)"), "machine")
        self.assertIsNone(self.kind("Anonymous translator", language="la", date="2026-11-06"))

    def test_a_body_that_names_no_one_is_not_a_person(self):
        self.assertIsNone(self.kind("Sabbatismus (Inversiones San Juan Diego)", language="es", date="2026"))
        self.assertIsNone(self.kind("Historical Christian Faith (individual translator uncredited)", date="2026",
                                    notes="An original translation of the 1845 Migne Latin."))
        self.assertIsNone(self.kind())
        self.assertEqual(self.kind("Anonymous Oxford translator", date="1889"), "human")
        self.assertEqual(self.kind("Members of the English Church", date="1857"), "human")

    def test_a_record_that_doubts_its_own_credit_decides_nothing(self):
        self.assertIsNone(self.kind("Phil Thompson", date="2026", notes=(
            "The Institute describes a mixture of published, unpublished and AI translations.")))
        # The transcription is not the translation.
        self.assertEqual(self.kind("Marcus Dods", notes="Machine-readable labels are separated. No automatic pairing."),
                         "human")

    def test_every_edition_that_names_a_model_is_marked_as_made_by_one(self):
        """Every work the Catena holds, not the shapes somebody remembered."""
        found = Counter()
        works = set()
        for path in (ROOT / _catena.EDGES_RELATIVE).parent.rglob("fragment-loci*"):
            for shard in [path] if path.is_file() else path.glob("*.yaml"):
                works.update(re.findall(r"work_id: work\.([a-z0-9-]+)\.([a-z0-9.-]+)", shard.read_text(encoding="utf-8")))
        for path in sorted(path for author, work in works for path in (
                ROOT / "src/sources/works" / author / work / "editions").glob("*/edition.toml")):
            body = path.read_text(encoding="utf-8")
            if "\ntranslators" not in body:
                continue
            edition = tomllib.loads(body)
            names = " ".join(str(one) for one in edition.get("translators") or ())
            kind = products.translation_kind(edition)
            found[kind] += 1
            with self.subTest(edition=edition["id"]):
                self.assertIn(kind, (None, *products.TRANSLATION_KINDS))
                if any(word in names for word in ("Anthropic", "OpenAI", "ChatGPT", "Claude Opus", "Claude (")):
                    self.assertIn(kind, ("machine", "machine-assisted"))
                if any(word in names for word in ("Sabbatismus", "unidentified", "uncredited")):
                    self.assertIsNone(kind)
        self.assertGreater(found["machine"], 0)
        self.assertGreater(found["human"], 0)


class AuthorIndexTests(unittest.TestCase):
    def test_versions_count_once_and_each_kind_of_english_is_told(self):
        def row(identifier, language, voice, links=(), **more):
            return {"id": identifier, "work_id": "work.a.b", "author": "Ambrose", "work": "Hexameron", "date": 387,
                    "language": language, "voice": voice,
                    "english_versions": [{"passage_id": one, "coverage": "whole"} for one in links], **more}
        rows = [row("la-1", "la", "original", ["en-1", "en-2"]), row("la-2", "la", "original"),
                row("en-1", "en", "translation", translation_kind="human"),
                row("en-2", "en", "translation", translation_kind="machine"),
                row("en-3", "en", "translation")]
        index = products.AuthorIndex()
        index.add("Gen", rows, {1: ["la-1", "en-1", "en-2"], 2: ["la-1", "la-2", "en-3"]})
        made = index.record(
            {"work.a.b": {"work_type": "homilies"}},
            lambda name: {"id": "ambrose", "name": "Ambrose of Milan", "names": ["Ambrose", "St Ambrose"],
                          "died": "4 April 397", "standing": "father"} if name == "Ambrose" else None)
        author, = made["authors"]
        self.assertEqual((author["person_id"], author["names"]), ("ambrose", ["Ambrose", "St Ambrose"]))
        self.assertEqual(author["works"], [{
            "work_id": "work.a.b", "title": "Hexameron", "date": 387, "kind": "homilies", "languages": ["en", "la"],
            "passages": 3, "english": {"human": 1, "machine": 1, "unrecorded": 1},
            "books": [{"token": "Gen", "chapters": [[1, 1], [2, 3]]}]}])

    def test_its_counts_are_those_of_the_chapters_where_an_excerpt_serves_several_originals(self):
        def row(identifier, language, whole=(), excerpt=()):
            return {"id": identifier, "work_id": "work.a.b", "author": "A", "work": "W", "date": None, "language": language,
                    "voice": "translation" if language == "en" else "original", "translation_kind": "machine",
                    "english_versions": [*({"passage_id": one, "coverage": "whole"} for one in whole),
                                         *({"passage_id": one, "coverage": "excerpt"} for one in excerpt)]}
        rows = [row("la-1", "la", excerpt=["en-12"]), row("la-2", "la", excerpt=["en-12", "en-23"]),
                row("la-3", "la", whole=["en-3"], excerpt=["en-23"]), row("en-12", "en"), row("en-23", "en"), row("en-3", "en")]
        standing = {1: ["la-1", "en-12"], 2: ["la-2", "en-12", "en-23"], 3: ["la-3", "en-3", "en-23"], 4: ["en-12", "en-23"]}
        index = products.AuthorIndex()
        index.add("Gen", rows, standing)
        author, = index.record({}, lambda name: {"id": "a", "name": "A"})["authors"]
        work, = author["works"]
        self.assertEqual((work["passages"], work["english"]), (3, {"machine": 3}))
        of = {one["id"]: one for one in rows}
        counted = [[chapter, products.passages_among(of[one] for one in ids)] for chapter, ids in standing.items()]
        self.assertEqual(work["books"], [{"token": "Gen", "chapters": counted}])
        self.assertEqual(counted, [[1, 1], [2, 1], [3, 1], [4, 2]])


class PassageRuleTests(unittest.TestCase):
    def test_only_a_whole_link_joins_and_an_excerpt_stands_with_every_original_it_serves(self):
        W, E = True, False
        rows = [("la-1", [("en-1", E), ("en-12", E)]), ("en-1", []), ("la-2", [("en-12", E), ("en-2", W)]), ("en-12", []),
                ("en-2", []), ("es-2", [("en-2", W)]), ("la-3", [("en-gone", E)]), ("en-4", []),
                ("la-5", [("en-2", E)])]
        self.assertEqual(products.passages_of(rows), {
            "la-1": ("la-1",), "en-1": ("la-1",), "la-2": ("la-2",), "en-12": ("la-1", "la-2"),
            "en-2": ("la-2", "la-5"), "es-2": ("la-2",), "la-3": ("la-3",), "en-4": ("en-4",), "la-5": ("la-5",)})
        self.assertEqual(products.count_passages(rows), 5)
        # Where no original of an excerpt stands in the chapter, it is a passage of the chapter itself.
        self.assertEqual(products.count_passages([row for row in rows if row[0] in ("en-1", "en-12")]), 2)


def public_alpha():
    loader = importlib.machinery.SourceFileLoader("test_catena_products_public_alpha", str(ROOT / "tools/public-alpha"))
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    sys.modules[loader.name] = module
    loader.exec_module(module)
    return module


class BuildTests(CatenaFixture):
    """The build stops where it used to pass over a record and say nothing."""

    def setUp(self):
        super().setUp()
        model = self.root / _catena.MODEL_RELATIVE
        model.parent.mkdir(parents=True, exist_ok=True)
        model.write_bytes((ROOT / _catena.MODEL_RELATIVE).read_bytes())

    def build(self, **options):
        _catena._SOURCES_CACHE.pop(self.root, None)
        _catena.structure(self.root, self.root / "out", **options)
        return self.root / "out/structure/catena"

    def rewrite(self, name, old, new):
        path = next(self.root.glob(f"src/sources/works/augustine/**/{name}"))
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def release_check(self):
        return public_alpha()._verify_catena_search(self.root / "out")

    def drift(self):
        return {path.name for path in _catena.structure_drift(self.root, self.root / "out")[1]}

    def test_a_build_makes_the_word_index_from_its_own_files(self):
        self.build()
        self.assertEqual(_catena_search.verify(self.root / "out"), [])
        self.assertEqual(self.drift(), set())

    def test_a_build_without_the_index_leaves_no_old_one_and_is_refused_for_release(self):
        for options in ({"search": False}, {"only": {"Gen"}}):
            with self.subTest(**options):
                self.assertTrue((self.build() / "search/index.json").is_file())
                self.assertFalse((self.build(**options) / "search").exists())
                self.assertEqual(self.drift(), {"index.json", "documents.json.gz", "000.json.gz", "00.json.gz"})
                self.assertRegex(" ".join(self.release_check()), "is missing")

    def test_a_stale_index_is_drift(self):
        search = self.build() / "search"
        whole = (search / "documents.json.gz").read_bytes()
        (search / "documents.json.gz").write_bytes(whole + b" ")
        self.assertEqual(self.drift(), {"documents.json.gz"})
        (search / "documents.json.gz").write_bytes(whole)
        (search / "words/999.json.gz").write_bytes(b"left over")
        self.assertEqual(self.drift(), {"999.json.gz"})
        (search / "words/999.json.gz").unlink()
        (search.parent / "chapters/01-gen/1.json.gz").write_bytes(b"other")
        self.assertEqual(self.drift(), {"1.json.gz", "index.json"})

    def test_a_release_is_refused_an_index_of_other_passages(self):
        search = self.build() / "search"
        part = next((search.parent / "parts").rglob("*.json.gz"))
        part.write_bytes(_gzip_packs.gzip_bytes(_gzip_packs.canonical_json_bytes(
            {name: {**entry, "text": "Other words."} for name, entry in _gzip_packs.read_json_or_gz(part).items()})))
        self.assertRegex(" ".join(self.release_check()), "made from other chapters or text parts")
        (search.parent / "chapters/01-gen/1.json.gz").write_bytes(b"not a chapter")
        self.assertRegex(" ".join(self.release_check()), "cannot be read")

    def test_a_link_between_the_wrong_languages_stops_the_build(self):
        own = "passage.augustine.de-civitate-dei.dods-1871.11.7"
        self.write_edges(english_versions=[{"passage_id": own, "basis": "The same section.", "coverage": "whole"}])
        with self.assertRaisesRegex(_catena.CatenaError, "only a known non-English passage"):
            self.build()

    def test_a_row_says_who_translated_it_and_where_its_words_are(self):
        directory = self.build()
        chapter = _gzip_packs.read_json_or_gz(directory / "chapters/01-gen/1.json.gz")
        row, = chapter["fragments"]
        source = chapter["sources"][row["source"]]
        self.assertEqual((source["person"], source["translation_kind"]), ("augustine", "human"))
        self.assertEqual((row["part"], row["relation"], chapter["passages"]), ("01-gen/1-1", "passing", 1))
        self.assertEqual(row["opening"], "And first of all, indeed, light was made by the word of God.")
        self.assertEqual({type(lead["date"]) for lead in chapter["leads"]} - {int, type(None)}, set())
        part = _gzip_packs.read_json_or_gz(directory / f"parts/{row['part']}.json.gz")
        self.assertEqual(part[PASSAGE]["text"], row["opening"])
        author, = _gzip_packs.read_json_or_gz(directory / "authors.json.gz")["authors"]
        self.assertEqual(author["works"][0]["books"], [{"token": "Gen", "chapters": [[1, 1]]}])

    def test_an_author_out_of_scope_stops_the_build(self):
        self.rewrite("work.toml", "Augustine of Hippo", "Somebody Unreviewed")
        with self.assertRaisesRegex(_catena.CatenaError, "may not be published here"):
            self.build()

    def test_a_text_that_may_not_be_published_stops_the_build(self):
        self.rewrite("artifact.toml", 'rights_status = "public-domain"', 'rights_status = "restricted"')
        with self.assertRaisesRegex(_catena.CatenaError, "Rule 9"):
            self.build()

    def test_an_unreadable_standing_registry_stops_the_build(self):
        import _standing
        (self.root / _standing.REGISTRY_RELATIVE).write_text("schema = 1\n", encoding="utf-8")
        with self.assertRaises(_catena.CatenaError):
            self.build()

    def test_one_book_builds_alone_into_a_named_directory(self):
        whole = {path.name: path.read_bytes() for path in self.build(search=False).rglob("*.gz")}
        alone = {path.name: path.read_bytes() for path in self.build(only={"Gen"}).rglob("*.gz")}
        self.assertEqual(whole, alone)
        with self.assertRaisesRegex(_catena.CatenaError, "--out"):
            _catena.structure(self.root, only={"Gen"})
        with self.assertRaisesRegex(_catena.CatenaError, "no such book"):
            self.build(only={"Genesis"})

    def test_the_library_is_told_the_part_the_catena_writes(self):
        directory = self.build()
        sources = _catena.load_sources(self.root)
        held = sources.passages[PASSAGE]
        path = _catena.text_part_paths(self.root, [(PASSAGE, held["locus"], held["text"])])[PASSAGE]
        self.assertTrue((directory.parents[1] / path).is_file())
        with self.assertRaisesRegex(_catena.CatenaError, "not readable in the library"):
            _catena.text_part_paths(self.root, [])

    def source(self):
        chapter = _gzip_packs.read_json_or_gz(self.build() / "chapters/01-gen/1.json.gz")
        return next(iter(chapter["sources"].values()))

    def test_a_date_is_shown_in_the_words_of_its_record(self):
        work = {"composed": "ca. 366–384"}
        self.assertEqual(_catena._date_text({}, work), {"date_text": "ca. 366–384"})
        self.assertEqual(_catena._date_text({"text_date": 450}, {"composed": "saec. V"}), {"date_text": "saec. V"})
        # A text that departs from its work's year has no wording but that year.
        self.assertEqual(_catena._date_text({"text_date": 510}, work), {})
        for nothing in ({}, {"composed": "unknown"}, None):
            self.assertEqual(_catena._date_text({}, nothing), {})

    def inventory(self, name, body):
        path = getattr(_catena_notes, f"{name}_RELATIVE")
        self.write(str(path), f'schema = "{getattr(_catena_notes, f"{name}_SCHEMA")}"\n{body}')

    def notes(self, body):
        self.inventory("NOTES", body)

    def date(self, kind, display, year="", work="work.augustine.de-civitate-dei"):
        self.inventory("DATES", f'[[works]]\nwork_id = "{work}"\nkind = "{kind}"\ndisplay = "{display}"\n'
                                f'{year and f"sort_year = {year}"}\nbasis = "He says so."\nsource = "Retractationes 2.43"\n')

    def undated(self):
        self.write_edges(text_date=None, text_date_basis=None, composition_date_unestablished="Nothing dates it.")

    def test_a_reviewed_date_of_composition_answers_an_unestablished_one(self):
        self.undated()
        source = self.source()
        self.assertEqual((source["date"], source["composition_date_status"]), (None, "unestablished"))
        self.date("composition", "c. 413–426", 413)
        source = self.source()
        self.assertEqual((source["date"], source["date_text"]), (413, "c. 413–426"))
        self.assertFalse({"composition_date_status", "first_published"} & set(source))
        part = next((self.root / "out/structure/catena/parts").rglob("*.gz"))
        self.assertEqual(_gzip_packs.read_json_or_gz(part)[PASSAGE]["date_basis"], "He says so. Retractationes 2.43")
        # In words alone it is said, and still cannot be ordered by.
        self.date("composition", "third century")
        source = self.source()
        self.assertEqual((source["date"], source["date_text"]), (None, "third century"))

    def test_a_first_printing_is_never_the_date_of_the_work(self):
        self.undated()
        self.date("first-publication", "1467", 1467)
        source = self.source()
        self.assertEqual((source["date"], source["first_published"]), (None, "1467"))
        self.assertEqual(source["composition_date_status"], "unestablished")
        self.assertNotIn("date_text", source)
        author, = _gzip_packs.read_json_or_gz(self.root / "out/structure/catena/authors.json.gz")["authors"]
        self.assertEqual((author["works"][0]["date"], author["works"][0]["first_published"]), (None, "1467"))

    def test_a_reviewed_date_never_overrides_the_record_or_the_text(self):
        self.date("composition", "c. 413–426", 413)
        source = self.source()
        self.assertEqual((source["date"], source.get("date_text")), (417, None))
        reviewed = {"kind": "composition", "display": "c. 500", "sort_year": 500, "basis": "x"}
        self.assertEqual(_catena._date_fields({"passage_id": "p"}, {"composed": "ca. 366–384"}, reviewed)["date"], 366)

    def test_a_date_for_a_work_not_held_stops_the_build(self):
        for given in (("composition", "c. 413", 413, "work.none"), ("printed", "1467", 1467), ("composition", "", 413),
                      ("composition", "c. 413", '"413"')):
            with self.subTest(given=given):
                self.date(*given)
                with self.assertRaisesRegex(_catena.CatenaError, "work-dates"):
                    self.build()
                self.assertRegex(" ".join(_catena.validate(self.root)), "work-dates")

    def test_a_translation_says_that_its_original_is_withdrawn(self):
        gone = "passage.augustine.de-civitate-dei.latin.11.7"
        self.inventory("MARKS", f'[unpaired]\nnote = "The Latin is not shown."\n[unpaired.passages]\n"{PASSAGE}" = "{gone}"\n')
        self.assertEqual(self.source()["quality_note"], "The Latin is not shown.")
        # Beside the Latin itself the sentence would be untrue.
        self.inventory("MARKS", f'[unpaired]\nnote = "The Latin is not shown."\n[unpaired.passages]\n"{PASSAGE}" = "{PASSAGE}"\n')
        self.assertNotIn("quality_note", self.source())
        self.inventory("MARKS", f'[unpaired]\nnote = "x"\n[unpaired.passages]\n"passage.none" = "{gone}"\n')
        with self.assertRaisesRegex(_catena.CatenaError, "passage.none is not published"):
            self.build()

    def test_misprints_of_the_original_are_told_above_the_translation(self):
        rows = [f'[[misprints]]\npassage_id = "{PASSAGE}"\nnote = "{note}"\nbasis = "The verse."\n' for note in ("One.", "Two.")]
        self.inventory("MARKS", "".join(rows))
        self.assertEqual(self.source()["quality_note"], "One. Two.")
        self.inventory("MARKS", rows[0].replace("One.", " "))
        with self.assertRaisesRegex(_catena.CatenaError, "a misprint without"):
            self.build()
        self.inventory("MARKS", rows[0].replace(PASSAGE, "passage.none"))
        with self.assertRaisesRegex(_catena.CatenaError, "passage.none is not published"):
            self.build()

    def test_a_wrong_translation_is_withdrawn_only_for_a_published_one(self):
        def withdraw(gone="passage.wrong", instead=PASSAGE, reason="Withdrawn because it reverses the meaning."):
            self.inventory("MARKS", f'[[withdrawn]]\npassage_id = "{gone}"\nreplaced_by = "{instead}"\nreason = "{reason}"\n')
        withdraw()
        self.assertNotIn("quality_note", self.source())
        for given, said in (({"gone": PASSAGE}, "still published"), ({"instead": "passage.none"}, "replacement is not published"),
                            ({"reason": ""}, "without a reason"), ({"reason": "It is wrong."}, "without a reason")):
            with self.subTest(given=given):
                withdraw(**given)
                with self.assertRaisesRegex(_catena.CatenaError, said):
                    self.build()

    def test_a_chapter_says_which_withdrawn_translations_its_passages_replace(self):
        def tables():
            chapters = [_gzip_packs.read_json_or_gz(path) for path in sorted((self.build() / "chapters").rglob("*.json.gz"))]
            return [(PASSAGE in {row["id"] for row in one["fragments"]}, one.get("withdrawn")) for one in chapters]
        self.assertEqual({table for _, table in tables()}, {None})
        row = {"passage_id": "passage.wrong", "replaced_by": PASSAGE, "reason": "Withdrawn because it reverses the meaning."}
        self.inventory("MARKS", "[[withdrawn]]\n" + "".join(f'{name} = "{value}"\n' for name, value in row.items()))
        told = tables()
        self.assertTrue(any(here for here, _ in told))
        for here, table in told:
            self.assertEqual(table, [row] if here else None)

    def test_a_publishers_heading_is_left_out_of_the_published_words_only(self):
        record = next(self.root.glob("src/sources/works/augustine/**/11.7.toml"))
        held = record.read_text(encoding="utf-8")
        words = "And first of all, indeed, light was made by the word of God."
        record.write_text(held.replace('text = "', 'text = "Versus 3: LET THERE BE LIGHT '), encoding="utf-8")
        before = record.read_bytes()
        self.inventory("MARKS", f'[headings]\n"{PASSAGE}" = "Versus 3: LET THERE BE LIGHT"\n')
        directory = self.build()
        row, = _gzip_packs.read_json_or_gz(directory / "chapters/01-gen/1.json.gz")["fragments"]
        self.assertEqual((row["opening"], row["text_words"]), (words, len(words.split())))
        self.assertEqual(_gzip_packs.read_json_or_gz(directory / f"parts/{row['part']}.json.gz")[PASSAGE]["text"], words)
        self.assertEqual(record.read_bytes(), before)
        planned = _catena.TextParts(_catena.load_sources(self.root).works, {PASSAGE: tomllib.loads(before.decode())},
                                    _catena.load_edges(self.root), _catena_notes.load(self.root))
        planned.places()
        self.assertEqual(planned.known[PASSAGE][1], products.part_weight(words))
        record.write_text(held, encoding="utf-8")
        with self.assertRaisesRegex(_catena.CatenaError, "does not begin with the heading"):
            self.build()

    def test_a_heading_is_its_own_line_of_the_source(self):
        notes = _catena_notes.ReaderNotes(headings={"p": "Versus 3: LIGHT"})
        lines = [{"line": 1, "text": "Versus 3: LIGHT"}, {"line": 2, "text": "FIAT LUX."}]
        passage = {"text": "Versus 3: LIGHT FIAT LUX.", "transcription_segments": lines}
        self.assertEqual(notes.published("p", passage), {"text": "FIAT LUX.", "transcription_segments": lines[1:]})
        self.assertEqual(len(passage["transcription_segments"]), 2)
        self.assertIs(notes.published("other", passage), passage)
        for wrong in ({**passage, "transcription_segments": lines[1:]}, {**passage, "text": "Versus 3: LIGHT"}):
            with self.assertRaises(_catena_notes.NotesError):
                notes.published("p", wrong)

    def test_a_note_reaches_its_author_and_its_edition(self):
        self.assertFalse({"standing_note", "quality_note"} & set(self.source()))
        edition = "edition.augustine.de-civitate-dei.dods-1871"
        self.notes('[[authors]]\nperson_id = "augustine"\nworks = []\nnote = "Bishop of Hippo."\n'
                   '[[authors]]\nperson_id = "augustine"\nworks = ["work.augustine.de-civitate-dei"]\nnote = "Two."\n'
                   f'[[editions]]\nedition_id = "{edition}"\nnote = "Machine-read."\n')
        source = self.source()
        self.assertEqual((source["standing_note"], source["quality_note"]), ("Bishop of Hippo. Two.", "Machine-read."))

    def test_a_note_on_nothing_held_stops_the_build(self):
        for body in ('[[authors]]\nperson_id = "nobody"\nnote = "x"\n',
                     '[[authors]]\nperson_id = "augustine"\nworks = ["work.none"]\nnote = "x"\n',
                     '[[editions]]\nedition_id = "edition.none"\nnote = "x"\n',
                     '[[authors]]\nperson_id = "augustine"\nnote = " "\n'):
            with self.subTest(body=body):
                self.notes(body)
                with self.assertRaisesRegex(_catena.CatenaError, "reader-notes"):
                    self.build()

    def test_an_edition_without_a_known_translator_is_listed(self):
        self.assertEqual(_catena.undecided_translations(self.root), {})
        self.rewrite("edition.toml", "Marcus Dods", "Sabbatismus")
        self.rewrite("edition.toml", "Edinburgh, 1871", "2026")
        _catena._SOURCES_CACHE.pop(self.root, None)
        self.assertEqual(list(_catena.undecided_translations(self.root).values()), [1])


class PageTests(unittest.TestCase):
    """The two pages follow the paths the generator writes."""

    def run_node(self, script):
        done = subprocess.run(["node", "-e", script], cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout)

    def test_the_source_library_follows_only_a_catena_part(self):
        told = self.run_node("""
            const M = require('./src/web/browser/sources/reader-model.js');
            const good = 'structure/catena/parts/53-cor-1/013-2.json.gz';
            console.log(JSON.stringify([{ text: 'x' }, { part: good }, { part: '../../secret.json' },
              { part: good + '?x' }, { part: 'https://example.org/' + good }, { part: null }, null
            ].map(M.textPartPath)));
        """)
        self.assertEqual(told, ["", "structure/catena/parts/53-cor-1/013-2.json.gz", None, None, None, None, ""])

    def test_the_ground_of_an_english_version_arrives_with_the_words(self):
        told = self.run_node("""
            const M = require('./src/web/browser/catena/catena-model.js');
            const body = M.packedTextPayload('la', { la: { id: 'la', text: 'Verba', basis: 'Why here',
              english_versions: [{ passage_id: 'en', basis: 'Section 7 in both.' }] } });
            console.log(JSON.stringify([body.text, body.basis, M.versionBasis(body, 'en'), M.versionBasis(body, 'x')]));
        """)
        self.assertEqual(told, ["Verba", "Why here", "Section 7 in both.", ""])


class PublishedTests(unittest.TestCase):
    """The built data, where a build is present: every row reaches its words, once."""

    @classmethod
    def setUpClass(cls):
        cls.data = browser_data_root(ROOT)

    def test_the_page_shows_as_many_passages_as_every_file_counts(self):
        """The rule is written twice, here and in the page; one of them must not drift."""
        counted, authors = {}, {}
        paths = sorted((self.data / "structure/catena/chapters").rglob("*.json.gz"))
        for number, path in enumerate(paths):
            body = _gzip_packs.gunzip_bytes(path.read_bytes())
            if number % 40 and b'"excerpt"' not in body:
                continue
            chapter = json.loads(body)
            self.assertEqual(products.passages_among(chapter["fragments"]), chapter["passages"], path)
            counted[str(path)] = chapter["passages"]
            of_work = {}
            for row in chapter["fragments"]:
                of_work.setdefault(chapter["sources"][str(row["source"])]["work_id"], []).append(row)
            for work, rows in of_work.items():
                authors[work, chapter["token"], chapter["chapter"]] = products.passages_among(rows)
        self.assertTrue(counted)
        page = subprocess.run(["node", "-e", """
            const fs = require('fs'), zlib = require('zlib');
            const P = require('./src/web/browser/catena/catena-passages.js');
            const out = {};
            for (const path of JSON.parse(fs.readFileSync(0, 'utf8'))) {
              const file = JSON.parse(zlib.gunzipSync(fs.readFileSync(path)));
              out[path] = P.passagesOf(file, file.chapter, file.chapters).length;
            }
            console.log(JSON.stringify(out));
        """], cwd=ROOT, input=json.dumps(list(counted)), capture_output=True, text=True, check=False)
        self.assertEqual(page.returncode, 0, page.stderr[-2000:])
        self.assertEqual(json.loads(page.stdout), counted)
        index = json.loads(_gzip_packs.gunzip_bytes((self.data / "structure/catena/authors.json.gz").read_bytes()))
        said = {(work["work_id"], book["token"], chapter): count for author in index["authors"] for work in author["works"]
                for book in work["books"] for chapter, count in book["chapters"]}
        self.assertEqual({place: said.get(place) for place in authors}, authors)

    def test_every_edge_is_published_and_opens(self):
        rows = {}
        for path in (self.data / "structure/catena/chapters").rglob("*.json.gz"):
            self.assertLessEqual(path.stat().st_size, products.CHAPTER_LIMIT, path)
            chapter = _gzip_packs.read_json_or_gz(path)
            for row in chapter["fragments"]:
                rows[row["id"]] = row["part"]
                self.assertIn(row["relation"], (products.DIRECT, products.PASSING, products.BOOKWIDE))
                source = chapter["sources"][row["source"]]
                self.assertTrue(source["person"])
                if source["voice"] == "original":
                    self.assertNotIn("translation_kind", source)
        held = {}
        for path in (self.data / "structure/catena/parts").rglob("*.json.gz"):
            self.assertLessEqual(path.stat().st_size, products.PART_LIMIT, path)
            name = path.relative_to(self.data / "structure/catena/parts").as_posix().removesuffix(".json.gz")
            for identifier, entry in _gzip_packs.read_json_or_gz(path).items():
                self.assertNotIn(identifier, held)
                self.assertTrue(entry["text"].strip(), identifier)
                held[identifier] = name
        self.assertEqual(rows, held)
        edges = {str(row["passage_id"]) for row in _catena.load_edges(ROOT)["fragments"]}
        self.assertEqual(set(held), edges)


if __name__ == "__main__":
    unittest.main()
