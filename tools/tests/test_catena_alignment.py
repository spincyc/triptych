"""Every printed verse opens the commentary on the verse it carries, or none.

The Catena linked verse N of the chosen edition to Vulgate verse N whenever the
chapter had no recorded problem. English psalms do not number the title, so King
James Psalm 3 opened the commentary on the verse before each of its own. It also
withheld a whole chapter for one unmapped verse, John 6 among them, and refused
sixteen psalms in every edition for a fact about English ones.

The files checked here are the generator's own output for the whole canon, and
the named cases are read back through the model the page runs.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NODE = shutil.which("node")
sys.path.insert(0, str(ROOT / "scripts"))

import _catena  # noqa: E402
import _catena_alignment as alignment  # noqa: E402

DOUAY, KJV = "douay-rheims", "king-james-version"
RV, WEB = "revised-version-1895", "world-english-bible-catholic"
CPDV, CLEMENTINE, TORRES = "catholic-public-domain-version", "clementine-vulgate", "torres-amat"
SOME = "This edition divides some verses here differently; those verses are not linked to the commentary."


@lru_cache(maxsize=1)
def corpus():
    """Every scripture file the site publishes, and the editions behind them."""
    editions = _catena._scripture_editions(ROOT)
    files = {
        book["token"]: _catena.scripture_for_book(ROOT, book, editions) for book in _catena.canon(ROOT)
    }
    return editions, files


def printed(bible, token: str, chapter: int, first=None, last=None) -> list[int]:
    low, high = bible.chapters[(token, chapter)]
    low, high = low if first is None else first, high if last is None else last
    return [verse for verse in range(low, high + 1) if (token, chapter, verse) in bible.verses]


def carried(citation: dict, reader, bible) -> dict[tuple[str, int, int], list[int]] | None:
    """Printed verse to canonical verses, read out of one emitted citation."""
    if {reader.id, reader.addressing} & set(citation.get("refused", {})):
        return None
    token = citation["token"]
    loci = citation.get("edition_loci", {}).get(reader.id, citation["loci"].get(reader.addressing))
    found = {
        (locus.get("book") or token, locus["chapter"], verse): []
        for locus in loci
        for verse in printed(bible, locus.get("book") or token, locus["chapter"],
                             locus.get("first"), locus.get("last"))
    }
    links = citation["links"].get(reader.id, citation["links"]["*"])
    if links == alignment.IDENTITY:
        return {place: [place[2]] for place in found}
    for run in links:
        begin, end = run["canonical"]
        step = run["last"] - run["first"] == end - begin
        for offset, verse in enumerate(range(run["first"], run["last"] + 1)):
            place = (run.get("book") or token, run["chapter"], verse)
            if place in found:
                found[place] = [begin + offset] if step else list(range(begin, end + 1))
    return found


class WholeCorpusTests(unittest.TestCase):
    def test_no_edition_links_a_verse_outside_the_canonical_chapter(self) -> None:
        editions, files = corpus()
        canon = dict(editions_by_id())[CLEMENTINE]
        wrong = []
        for token, file in files.items():
            for chapter, citation in file["chapters"].items():
                held = set(printed(canon, token, int(chapter)))
                for reader, bible in editions:
                    for place, verses in (carried(citation, reader, bible) or {}).items():
                        if not set(verses) <= held:
                            wrong.append((reader.id, token, chapter, place, verses))
        self.assertEqual(wrong, [])

    def test_a_printed_verse_is_linked_in_one_canonical_chapter_only(self) -> None:
        editions, files = corpus()
        for reader, bible in editions:
            owner = {}
            for token, file in files.items():
                for chapter, citation in file["chapters"].items():
                    for place, verses in (carried(citation, reader, bible) or {}).items():
                        if verses:
                            self.assertEqual(owner.setdefault(place, (token, chapter)), (token, chapter),
                                             f"{reader.id} {place}")

    def test_identity_is_claimed_only_for_the_canonical_set_of_numbers(self) -> None:
        editions, files = corpus()
        canon = dict(editions_by_id())[CLEMENTINE]
        for token, file in files.items():
            for chapter, citation in file["chapters"].items():
                for reader, bible in editions:
                    links = citation.get("links", {})
                    shown = carried(citation, reader, bible)
                    if shown is None or links.get(reader.id, links["*"]) != alignment.IDENTITY:
                        continue
                    self.assertEqual(list(shown), [(token, int(chapter), v) for v in printed(
                        canon, token, int(chapter))], f"{reader.id} {token} {chapter}")

    def test_what_each_edition_refuses_or_leaves_unlinked_is_known(self) -> None:
        editions, files = corpus()
        refused, unlinked, some = Counter(), Counter(), Counter()
        for file in files.values():
            for citation in file["chapters"].values():
                for reader, bible in editions:
                    verses = carried(citation, reader, bible)
                    if verses is None:
                        refused[reader.id] += 1
                    elif not any(verses.values()):
                        unlinked[reader.id] += 1
                    elif not all(verses.values()):
                        some[reader.id] += 1
        self.assertEqual(refused, {CPDV: 16, WEB: 4})
        self.assertEqual(unlinked, {KJV: 81, RV: 81, WEB: 81})
        self.assertEqual(some, {CPDV: 1, KJV: 6, RV: 5, WEB: 10})

    def test_the_canonical_edition_links_every_verse_to_itself(self) -> None:
        editions, files = corpus()
        reader, bible = next(pair for pair in editions if pair[0].id == CLEMENTINE)
        for token, file in files.items():
            for chapter, citation in file["chapters"].items():
                self.assertEqual(
                    carried(citation, reader, bible),
                    {(token, int(chapter), v): [v] for v in printed(bible, token, int(chapter))})


def editions_by_id():
    return [(reader.id, bible) for reader, bible in corpus()[0]]


class NamedChapterTests(unittest.TestCase):
    def verses(self, edition: str, token: str, chapter: int) -> dict[tuple[int, int], list[int]]:
        editions, files = corpus()
        reader, bible = next(pair for pair in editions if pair[0].id == edition)
        found = carried(files[token]["chapters"][str(chapter)], reader, bible)
        self.assertIsNotNone(found, f"{edition} {token} {chapter} is refused")
        return {place[1:]: verses for place, verses in found.items()}

    def test_an_unnumbered_psalm_title_shifts_every_verse(self) -> None:
        for edition in (KJV, RV, WEB):
            for psalm in (3, 5, 6, 7, 8):
                with self.subTest(edition=edition, psalm=psalm):
                    for (chapter, verse), canonical in self.verses(edition, "Ps", psalm).items():
                        self.assertEqual(chapter, psalm)
                        self.assertIn(verse + 1, canonical)
                        self.assertNotIn(verse, canonical[1:])

    def test_douay_psalms_147_and_115_carry_their_offsets(self) -> None:
        self.assertEqual(self.verses(DOUAY, "Ps", 147), {(147, n): [n - 11] for n in range(12, 21)})
        self.assertEqual(self.verses(DOUAY, "Ps", 115), {(115, n): [n - 9] for n in range(10, 20)})

    def test_a_joined_verse_carries_both_and_what_follows_moves(self) -> None:
        thess = self.verses(DOUAY, "1Thess", 4)
        self.assertEqual([thess[4, n] for n in (10, 11, 12, 17)], [[10], [11, 12], [13], [18]])
        isaias = self.verses(DOUAY, "Is", 45)
        self.assertEqual([isaias[45, n] for n in (22, 23, 24, 25, 26)], [[22], [23], [23], [24], [25]])

    def test_english_chapters_that_were_withheld(self) -> None:
        john = self.verses(KJV, "John", 6)
        self.assertEqual([john[6, n] for n in (50, 51, 52, 71)], [[50], [51, 52], [53], [72]])
        mark = self.verses(KJV, "Mark", 9)
        self.assertEqual((mark[9, 2], mark[9, 50]), ([1], [49]))
        self.assertNotIn((9, 1), mark)
        self.assertEqual(self.verses(KJV, "Mark", 8)[9, 1], [39])

    def test_equal_counts_do_not_hide_a_moved_verse(self) -> None:
        # The Revised Version divides 1 John 5:6 and leaves out the heavenly
        # witnesses, so its count agrees and its verse 7 is not the Vulgate's.
        self.assertEqual([self.verses(RV, "1John", 5)[5, n] for n in (6, 7, 8)], [[6], [6], [8]])
        self.assertEqual([self.verses(WEB, "Acts", 9)[9, n] for n in (5, 6, 7)], [[5], [7], [7]])
        self.assertEqual(self.verses(KJV, "Acts", 9)[9, 6], [6, 7])

    def test_a_clause_that_moved_is_linked_with_both_verses(self) -> None:
        john = self.verses(KJV, "John", 12)
        self.assertEqual([john[12, n] for n in (23, 24, 25)], [[23], [24, 25], [25]])
        self.assertEqual(self.verses(KJV, "Ps", 3)[3, 7], [7, 8])

    def test_displaced_psalms_link_where_the_psalter_is_vulgate_numbered(self) -> None:
        for edition in (DOUAY, CLEMENTINE):
            with self.subTest(edition=edition):
                self.assertEqual(self.verses(edition, "Ps", 2), {(2, n): [n] for n in range(1, 14)})
        self.assertEqual(self.verses(KJV, "Ps", 2)[2, 12], [12, 13])

    def test_no_offered_edition_refuses_a_psalm_as_displaced(self) -> None:
        self.assertEqual(_catena.refusals_for_book(ROOT, "Ps"), {})
        # The record itself stands, for an edition nobody has placed.
        found = _catena.refusals_for_book(
            ROOT, "Ps", offered=[{"id": "an-edition-not-collated", "numbering": "hebrew"}])
        self.assertEqual([row["chapter"] for row in found["an-edition-not-collated"]],
                         [2, 4, 12, 19, 28, 42, 43, 52, 55, 71, 99, 108, 125, 135, 145, 150])

    def test_chapters_that_correspond_without_their_verses_link_nothing(self) -> None:
        for token in ("Tob", "Jdt", "Ecclus"):
            self.assertFalse(any(self.verses(KJV, token, 3).values()))

    def test_an_arrangement_nobody_has_established_is_still_refused(self) -> None:
        chapters = corpus()[1]["Esth"]["chapters"]
        self.assertIn(CPDV, chapters["1"]["refused"])
        self.assertIn(WEB, chapters["16"]["refused"])

    def test_torres_amat_habakkuk_3_collation(self) -> None:
        hab = self.verses(TORRES, "Hab", 3)
        self.assertEqual(hab[3, 1], [2])
        self.assertEqual(hab[3, 2], [2])
        self.assertEqual([hab[3, n] for n in (3, 4, 5, 6, 7, 19)],
                         [[3], [4], [5], [5, 6], [7], [19]])
        self.assertNotIn(1, {verse for carried in hab.values() for verse in carried})


class CollationTests(unittest.TestCase):
    def test_a_row_that_leaves_a_verse_out_stops_the_build(self) -> None:
        def numbers(token, chapter):
            return tuple(range(1, 6))
        for text, says in (("1-4", "accounts for"), ("1-6", "not printed")):
            with self.subTest(text=text), self.assertRaisesRegex(alignment.AlignmentError, says):
                alignment._check("an-edition", "Gen", 1, (1, 2, 3, 4, 5),
                                 alignment._runs("Gen", 1, text), numbers)
        with self.assertRaisesRegex(alignment.AlignmentError, "collated twice"):
            alignment._runs("Gen", 1, "1-3 3-5")

    def test_the_notation_reads_as_documented(self) -> None:
        pairs, unprinted, adds = alignment._runs("Mark", 9, "+ 7-8 9-10=8-9 11-12=10 13=11-12 14=? ?=13 Bel.1:1=14")
        self.assertEqual({(p.book, p.chapter, p.verse): c for p, c in pairs.items()}, {
            ("Mark", 9, 7): (7,), ("Mark", 9, 8): (8,), ("Mark", 9, 9): (8,), ("Mark", 9, 10): (9,),
            ("Mark", 9, 11): (10,), ("Mark", 9, 12): (10,), ("Mark", 9, 13): (11, 12),
            ("Mark", 9, 14): (), ("Bel", 1, 1): (14,)})
        self.assertEqual((unprinted, adds), ({13}, True))


@unittest.skipUnless(NODE, "node is required to run the Catena model")
class ReaderTests(unittest.TestCase):
    """The same chapters, as the page reads them."""

    PROBE = r"""
const fs = require('fs'), path = require('path'), vm = require('vm');
const [root, folder] = process.argv.slice(1);
globalThis.window = globalThis;
globalThis.document = require(path.join(root, 'scripts/lectern/dom.js')).document;
globalThis.location = {search: '', hash: ''};
globalThis.addEventListener = () => {};
vm.runInThisContext(fs.readFileSync(path.join(root, 'src/web/browser/shared/browser-core.js'), 'utf8'));
const T = globalThis.Triptych, M = require(path.join(root, 'src/web/browser/catena/catena-model.js'));
const {asked, editions, canon} = JSON.parse(fs.readFileSync(0, 'utf8'));
const index = {scripture: 'structure/catena/scripture/', canon};
const json = (file) => JSON.parse(fs.readFileSync(file, 'utf8'));
(async () => {
  const out = {};
  for (const [edition, token, chapter, drop] of asked) {
    const bible = M.bibleRecord(editions.find((one) => one.id === edition));
    const read = await M.readScripture(index, token, chapter, bible, {
      file: async () => {
        const file = json(path.join(folder, token + '.json'));
        if (drop) delete file.chapters[chapter].links;
        return file;
      },
      chapter: async (book, number) => ({ok: true, verses: json(path.join(root,
        'src/sources/bibles', edition, 'chapters', book, number + '.json')).verses}),
      paragraphs: async () => ({}),
      pick: (one) => T.editionLoci(one, bible),
      recast: (one, picked) => T.recastLoci(one, bible, 'vulgate', picked),
      format: T.formatLoci
    });
    out[[edition, token, chapter].concat(drop ? 'bare' : []).join(' ')] = read.ok
      ? {...read, carried: read.parts.map((part) => part.canonical),
        printed: read.parts.map((part) => Object.keys(part.verses).length)}
      : {ok: false, problem: read.problem, said: M.humanRefusal(read.problem, bible.label)};
  }
  out.failed = M.humanRefusal('The Scripture chapter correspondence could not be loaded: HTTP 503.', 'Douay');
  const map = {byVerse: {11: {fragmentIds: ['a', 'b']}, 12: {fragmentIds: ['b', 'c']}}};
  out.links = [[11], [11, 12], [13], []].map((verses) => M.verseLink(map, verses));
  process.stdout.write(JSON.stringify(out));
})().catch((error) => { process.stderr.write(error.stack); process.exitCode = 1; });
"""
    ASKED = [
        (KJV, "Ps", 3), (DOUAY, "Ps", 147), (DOUAY, "Ps", 115), (DOUAY, "Ps", 2), (DOUAY, "1Thess", 4),
        (DOUAY, "Is", 45), (KJV, "John", 6), (KJV, "Mark", 9), (RV, "Mark", 9), (KJV, "Ex", 38),
        (KJV, "Ecclus", 3), (CPDV, "Esth", 1), (DOUAY, "John", 3), (KJV, "Ps", 9),
        (DOUAY, "John", 3, "without links"),
    ]

    @classmethod
    def setUpClass(cls) -> None:
        editions, files = corpus()
        offered = [{"id": reader.id, "label": reader.id, "loci": reader.addressing} for reader, _ in editions]
        with tempfile.TemporaryDirectory() as folder:
            for token in {row[1] for row in cls.ASKED}:
                (Path(folder) / f"{token}.json").write_text(json.dumps(files[token]), encoding="utf-8")
            canon = [{"token": book["token"], "name": book["name"], "chapters": book["last_chapter"],
                      "path": book["token"].lower(), "testament": "old"} for book in _catena.canon(ROOT)]
            done = subprocess.run(
                [NODE, "-e", cls.PROBE, str(ROOT), folder], capture_output=True, text=True, timeout=120,
                input=json.dumps({"asked": cls.ASKED, "editions": offered, "canon": canon}))
        if done.returncode:
            raise RuntimeError(done.stderr)
        cls.read = json.loads(done.stdout)

    @staticmethod
    def printed(read: dict, *canonical: int) -> list[str]:
        """The numbers under which this edition prints these canonical verses."""
        return [own for part in read["carried"] for own, verses in part.items() if set(verses) & set(canonical)]

    def chapter(self, edition: str, token: str, chapter: int, *more: str) -> dict:
        found = self.read[" ".join([edition, token, str(chapter), *more])]
        self.assertTrue(found["ok"], found)
        return found

    def test_the_page_keys_a_shifted_psalm_by_the_canonical_verse(self) -> None:
        psalm = self.chapter(KJV, "Ps", 3)
        self.assertEqual(psalm["carried"], [{**{str(n): [n + 1] for n in range(1, 9)}, "7": [7, 8]}])
        self.assertEqual((psalm["direct"], psalm["linked"], psalm["linkNote"]), (False, True, ""))
        # Commentary on Vulgate verse 3 stands beside the verse printed 2.
        self.assertEqual(self.printed(psalm, 3), ["2"])
        self.assertEqual(self.printed(self.chapter(DOUAY, "Ps", 147), 3), ["14"])
        self.assertEqual(self.chapter(DOUAY, "Ps", 115)["carried"], [{str(n): [n - 9] for n in range(10, 20)}])

    def test_a_joined_verse_is_named_once(self) -> None:
        thess = self.chapter(DOUAY, "1Thess", 4)
        self.assertEqual(self.printed(thess, 11, 12, 13), ["11", "12"])
        self.assertEqual((thess["linkNote"], thess["lastVerse"]), ("", 18))
        self.assertEqual(self.chapter(DOUAY, "Is", 45)["carried"][0]["24"], [23])

    def test_a_vulgate_numbered_displaced_psalm_is_direct(self) -> None:
        self.assertTrue(self.chapter(DOUAY, "Ps", 2)["direct"])
        self.assertTrue(self.chapter(DOUAY, "John", 3)["direct"])

    def test_a_chapter_shown_with_an_unlinked_verse_says_so_once(self) -> None:
        exodus = self.chapter(KJV, "Ex", 38)
        self.assertEqual(exodus["linkNote"], SOME)
        self.assertNotIn("25", exodus["carried"][0])
        self.assertEqual(exodus["carried"][0]["26"], [25])
        self.assertEqual(exodus["printed"], [31])

    def test_a_number_the_edition_leaves_out_does_not_break_the_chapter(self) -> None:
        mark = self.chapter(RV, "Mark", 9)
        self.assertEqual(len(mark["parts"]), 1)
        self.assertNotIn("44", mark["parts"][0]["verses"])
        self.assertEqual(mark["carried"][0]["45"], [44])

    def test_a_psalm_in_two_chapters_names_the_chapter_it_sends_to(self) -> None:
        self.assertEqual(self.printed(self.chapter(KJV, "Ps", 9), 3), ["2"])

    def test_verses_that_do_not_correspond_are_shown_without_links(self) -> None:
        sirach = self.chapter(KJV, "Ecclus", 3)
        self.assertEqual((sirach["linked"], sirach["carried"]), (False, [{}]))
        self.assertIn("not linked to the commentary", sirach["linkNote"])

    def test_a_file_without_the_record_links_nothing(self) -> None:
        self.assertFalse(self.chapter(DOUAY, "John", 3, "bare")["linked"])

    def test_a_refusal_is_written_for_a_reader(self) -> None:
        refused = self.read[f"{CPDV} Esth 1"]
        self.assertFalse(refused["ok"])
        self.assertIn("Choose another edition", refused["said"])
        for word in ("canonical", "alias", "spans"):
            self.assertNotIn(word, refused["said"])

    def test_a_failed_load_does_not_print_its_cause(self) -> None:
        self.assertIn("Reloading may recover it", self.read["failed"])
        self.assertNotIn("503", self.read["failed"])

    def test_a_joined_verse_counts_each_fragment_once(self) -> None:
        self.assertEqual(self.read["links"], [
            {"key": "11", "first": 11, "last": 11, "count": 2},
            {"key": "11-12", "first": 11, "last": 12, "count": 3},
            {"key": "13", "first": 13, "last": 13, "count": 0}, None])


if __name__ == "__main__":
    unittest.main()
