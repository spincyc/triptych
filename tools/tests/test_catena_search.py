"""The commentary search: what may enter it, what it finds, and what it says when it cannot.

A small library is published in the Catena's own layout, indexed, and searched
by the browser's module under node. The answers are compared with a scan of
every word written here a second time, so that a fault in the index and a fault
in the reader of it cannot hide each other.
"""
from __future__ import annotations

import json
from pathlib import Path
import random
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tools" / "tests"))

import _catena_products as products  # noqa: E402
import _catena_search as search  # noqa: E402
import _gzip_packs  # noqa: E402
from _product_data import browser_data_root  # noqa: E402

MODULE = ROOT / "src/web/browser/catena/catena-search.js"
NODE = shutil.which("node")
BOOKS = [("Gen", "Genesis", "old", "01-gen"), ("Ps", "Psalms", "old", "21-ps"), ("John", "John", "new", "50-john")]
FOLDER = {token: folder for token, _, _, folder in BOOKS}

DRIVER = """
const S = require(process.argv[1]);
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const { tree, calls, words } = JSON.parse(fs.readFileSync(0, 'utf8'));
if (words) {
  process.stdout.write(JSON.stringify(words.map((text) => S.wordsOf(text.normalize('NFC')).map((one) => [one[2], S.key(one[2]), S.isFigure(one[2])]))));
} else (async () => {
  let asked = [], fail = [];
  const load = async (name) => {
    asked.push(name);
    if (fail.some((one) => name.includes(one))) throw new Error('broken');
    const raw = fs.readFileSync(path.join(tree, name));
    return JSON.parse(name.endsWith('.gz') ? zlib.gunzipSync(raw) : raw);
  };
  const out = [];
  for (const call of calls) {
    const engine = S.engine({ load });
    asked = []; fail = call.fail || [];
    const control = new AbortController();
    if (call.abort) control.abort();
    const answer = await engine.search(typeof call.find === 'string' ? { ...call, find: call.find } : call, { signal: control.signal });
    const table = answer.hits.length ? (await engine.open()).table : null;
    const rows = await (answer.hits.length ? engine.rows(answer.hits.slice(0, call.rows || 400)) : []);
    for (const row of rows.slice(0, call.words || 0)) {
      try { Object.assign(row, await engine.words(row, answer.query)); } catch (problem) { row.lost = true; }
    }
    out.push({ ...answer, query: undefined, hits: undefined, rows, scores: answer.hits.map((one) => one.score), asked });
  }
  process.stdout.write(JSON.stringify(out));
})();
"""


def node(payload: dict, script: str = DRIVER) -> list:
    run = subprocess.run(
        [NODE, "-e", script, str(MODULE)], input=json.dumps(payload), capture_output=True, text=True, timeout=300)
    if run.returncode:
        raise AssertionError(run.stderr[-2000:])
    return json.loads(run.stdout)


class Library:
    """A published Catena of a few passages, written as the generator writes it."""

    def __init__(self) -> None:
        self.data = Path(tempfile.mkdtemp(prefix="catena-search-"))
        unittest.addModuleCleanup(shutil.rmtree, self.data, ignore_errors=True)
        self.rows: list[dict] = []
        self.texts: dict[str, str] = {}

    def add(self, one: str, text: str | None, book="John", chapter=1, verse=1, last=None, language="en", kind="machine",
            relation="direct", links=(), excerpts=(), more=(), person="augustine", author="Augustine of Hippo", work="Tractatus", date=400):
        extent = lambda token, first, start, end: {
            "token": token, "first_chapter": first, "first_verse": start, "last_chapter": first, "last_verse": end}
        self.rows.append({
            "id": one, "locator": one, "extent": extent(book, chapter, verse, last or verse), "relation": relation,
            "part": f"{FOLDER[book]}/{chapter:03d}-1", "additional_extents": [extent(*other) for other in more],
            "english_versions": [*({"passage_id": other, "coverage": "whole"} for other in links),
                                 *({"passage_id": other, "coverage": "excerpt"} for other in excerpts)],
            "source": {
                "author": author, "person": person, "work": work, "work_id": f"work.{work}", "date": date, "language": language,
                "voice": "original" if kind == "original" else "translation",
                **({} if kind in ("original", "") else {"translation_kind": kind}), "rights": "public-domain"},
        })
        if text is not None:
            self.texts[one] = text
        return self

    def publish(self, blocked=()) -> "Library":
        base = self.data / "structure/catena"
        shutil.rmtree(base, ignore_errors=True)
        base.mkdir(parents=True)
        canon = [{"token": token, "name": name, "testament": testament} for token, name, testament, _ in BOOKS]
        (base / "index.json").write_text(json.dumps({"canon": canon}), encoding="utf-8")
        shards: dict[tuple[str, int], list[dict]] = {}
        parts: dict[str, dict[str, dict]] = {}
        for row in self.rows:
            for extent in [row["extent"], *row["additional_extents"]]:
                here = shards.setdefault((extent["token"], extent["first_chapter"]), [])
                if row not in here:
                    here.append(row)
            if row["id"] in self.texts:
                parts.setdefault(row["part"], {})[row["id"]] = {"id": row["id"], "text": self.texts[row["id"]]}
        for (token, chapter), rows in shards.items():
            _gzip_packs.write_gzip_json(base / "chapters" / FOLDER[token] / f"{chapter:03d}.json.gz", {
                "token": token, "chapter": chapter, "blocked": list(blocked),
                "sources": {str(n): row["source"] for n, row in enumerate(rows)},
                "fragments": [{**row, "source": str(n)} for n, row in enumerate(rows)]})
        for name, entries in parts.items():
            path = base / "parts" / f"{name}.json.gz"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(products.part_bytes(name, entries.items()))
        return self

    def index(self) -> "Library":
        self.publish()
        search.write(self.data, search.build(self.data))
        return self

    def find(self, *asked) -> list[dict]:
        return node({"tree": str(self.data), "calls": [{"find": one} if isinstance(one, str) else one for one in asked]})

    def ids(self, asked) -> list[str]:
        return [row["id"] for row in self.find(asked)[0]["rows"]]

    def everything(self) -> str:
        """The whole index as a reader could unpack it, for looking for what must not be there."""
        return "\n".join(
            _gzip_packs.gunzip_bytes(path.read_bytes()).decode() for path in sorted((self.data / search.DIRECTORY).rglob("*.json*")))


class RightsTests(unittest.TestCase):
    """Only what is published can be found, and nothing half published is passed over."""

    def test_a_passage_the_gate_kept_back_is_nowhere_in_the_index(self):
        library = Library().add("kept", "Ordinary words of comment.").add("shut", None)
        library.rows.pop()
        library.publish(blocked=[{"named": "Zosimus", "why": "zosimian words under copyright", "text": "zosimian"}])
        search.write(library.data, search.build(library.data))
        self.assertNotIn("zosim", library.everything().lower())
        self.assertEqual([one["state"] for one in library.find("zosimian", "ordinary")], ["none", "found"])

    def test_words_no_chapter_shows_stop_the_build(self):
        library = Library().add("kept", "Ordinary words.").publish()
        part = library.data / "structure/catena/parts/50-john/001-1.json.gz"
        entries = _gzip_packs.read_json_or_gz(part)
        _gzip_packs.write_gzip_json(part, {**entries, "unpublished": {"id": "unpublished", "text": "secret words"}})
        with self.assertRaisesRegex(search.SearchError, "unpublished, which no published chapter shows"):
            search.build(library.data)

    def test_a_row_without_its_words_stops_the_build(self):
        library = Library().add("kept", "Ordinary words.").add("empty", None).publish()
        with self.assertRaisesRegex(search.SearchError, "empty: text part .* does not hold its words"):
            search.build(library.data)
        library = Library().add("kept", "Ordinary words.").add("lost", None, book="Gen").publish()
        with self.assertRaisesRegex(search.SearchError, "lost: its text part 01-gen/001-1 is not published"):
            search.build(library.data)

    def test_an_index_older_than_a_withdrawal_fails_the_check(self):
        library = Library().add("kept", "Ordinary words.").add("withdrawn", "Regrettable words.").index()
        self.assertEqual(search.verify(library.data), [])
        library.rows.pop()
        library.texts.pop("withdrawn")
        index = library.data / search.DIRECTORY
        held = {path: path.read_bytes() for path in index.rglob("*") if path.is_file()}
        library.publish()
        for path, body in held.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(body)
        errors = search.verify(library.data)
        self.assertTrue(any("other chapters or text parts" in one for one in errors))
        self.assertIn("withdrawn can be searched for but is not published", errors)
        (index / "words/009.json.gz").write_bytes(b"")
        (index / "documents.json.gz").unlink()
        errors = search.verify(library.data)
        self.assertTrue(any("words/009.json.gz is not part of" in one for one in errors))
        self.assertTrue(any("documents.json.gz is missing" in one for one in errors))


class IndexTests(unittest.TestCase):
    def test_the_same_library_gives_the_same_bytes(self):
        library = random_library(60, 5).publish()
        first = search.build(library.data)
        self.assertEqual(first, search.build(library.data))
        for name, body in first.items():
            if name.endswith(".gz"):
                self.assertEqual((body[4:8], body[9]), (b"\0\0\0\0", 255), name)

    def test_places_are_packed_without_loss(self):
        script = """const S = require(process.argv[1]); const { lists, letters, limit } = JSON.parse(require('fs').readFileSync(0));
          const read = S.unpack({ counts: lists, places: letters }, new Set(lists.keys()), limit);
          process.stdout.write(JSON.stringify(Array.from(read.values(), (one) => Array.from(one))));"""
        chance = random.Random(3)
        for limit in (1, 2, 7, 64, 65, 30_000_000):
            lists = [sorted(chance.sample(range(limit), min(limit, size))) for size in (0, 1, 1, 2, 3, 40, limit if limit < 99 else 500)]
            lists.append(list(range(limit - min(limit, 20), limit)))
            packed = search.letters("".join(search.pack_places(one, limit) for one in lists))
            self.assertEqual(node({"lists": [len(one) for one in lists], "letters": packed, "limit": limit}, script), lists)

    def test_the_budget_is_a_refusal(self):
        with self.assertRaisesRegex(search.SearchError, "the limits are"):
            search.check_budget({str(n): b"" for n in range(search.FILE_LIMIT + 1)})
        with self.assertRaises(search.SearchError):
            search.check_budget({"one": bytes(search.BYTE_LIMIT + 1)})

    def test_a_larger_library_makes_heavier_runs_not_more(self):
        library = random_library(60, 5).publish()
        words = search._Places()
        for number, text in enumerate(library.texts.values()):
            words.add(text, number * 1000)
        for most in (1, 3, 8):
            whole = search.WORD_WEIGHT
            try:
                search.WORD_WEIGHT = 60
                runs = search._word_files(words.words, 100_000, most)
            finally:
                search.WORD_WEIGHT = whole
            self.assertLessEqual(len(runs), most)
            self.assertEqual(sorted(" ".join(run["words"] for _, run in runs).split()), sorted(words.words))


class WordTests(unittest.TestCase):
    TRICKY = [
        "God’s grace; the prophets' words, o'clock and O’Brien’s", "Æneas œconomia Cæsar naïve Παῦλος λόγος ΛΟΓΟΣ", "first-born co-equal well–being",
        "e\u0301lite cafe\u0301 Ezéchiel ﬁnd ½ 2nd xiv mix civil vi", "justify justifies justified justifying justifieth",
        "loves loved loving loveth love lovely", "hope hopes hoped hoping hop hopping", "Saviour savior honoured honor baptise baptizes baptised",
        "Jesus Iesus vita uita Judas Moses Isaias churches horses seas ideas", "died dies being beings things nothing evening bring brought",
        "indeed proceeds proceeded seeing sees tree teeth beneath king kings", "שלום בְּרֵאשִׁית", "", "'' ’ - 1:3 …",
    ]

    def test_the_browser_and_the_generator_read_words_alike(self):
        texts = list(self.TRICKY)
        try:
            base = browser_data_root() / "structure/catena/parts"
            texts += [entry["text"] for entry in _gzip_packs.read_json_or_gz(next(iter(sorted(base.glob("*/*.json.gz"))))).values()]
        except (RuntimeError, StopIteration):
            pass
        for text, read in zip(texts, node({"words": texts})):
            folded = [search.fold(word) for word in search.words_of(text)]
            figures = lambda word: not search.is_indexed(word) and (len(word) < 2 or word not in search.FUNCTION_WORDS)
            self.assertEqual(read, [[word, search.key(word), figures(word)] for word in folded], text[:80])

    def test_the_forms_of_a_word_are_filed_together_and_other_words_are_not(self):
        together = [
            "justify justifies justified justifying justifieth", "love loves loved loving loveth", "hope hoped hoping", "hop hopping hopped",
            "saviour savior saviours", "baptize baptise baptised baptizing", "serpent serpents", "body bodies", "church churches",
            "grace graces graced", "sin sins sinned sinning", "honour honor honoured honours", "vita uita", "iesus jesus",
        ]
        for group in together:
            self.assertEqual(len({search.key(word) for word in group.split()}), 1, group)
        for apart in ("hope hop", "wine win", "judas juda", "sin since", "man mane", "star stare", "king kin", "scar scare"):
            self.assertEqual(len({search.key(word) for word in apart.split()}), 2, apart)

    def test_spelling_marks_and_hyphens_do_not_hide_a_word(self):
        library = (Library().add("a", "God’s Æon: the FIRST–born, and naïve.").add("b", "A firstborn son.").add("c", "Iesu dulcis memoria, uita.", language="la", kind="original")).index()
        for asked in ("aeon", "ÆON", "naive", '"first born"', "first-born", "“God’s aeon”", '"god aeon"'):
            self.assertEqual(library.ids(asked), ["a"], asked)
        self.assertEqual(library.ids("vita"), ["c"])
        self.assertEqual(library.ids('"Jesu dulcis"'), ["c"])


VOCABULARY = (
    "bread life born again serpent bronze image likeness grace faith justified justify king kings shepherd water light word flesh "
    "the and of in by not is to that 3 xiv").split()


def random_library(documents: int, seed: int) -> Library:
    chance = random.Random(seed)
    library = Library()
    for number in range(documents):
        token, *_ = chance.choice(BOOKS)
        text = " ".join(chance.choice(VOCABULARY) for _ in range(chance.choice((3, 9, 30, 120))))
        library.add(f"p{number}", text.replace(" born again", " born-again") + chance.choice((".", " …", "")), book=token,
                    chapter=chance.randint(1, 3), verse=chance.randint(1, 9), kind=chance.choice(("human", "machine")),
                    relation=chance.choice(("direct", "passing", "bookwide")))
    return library


def scan(texts: dict[str, str], asked: str, checked: bool) -> set[str]:
    """Every passage with every word and phrase asked for, by reading them all.

    Without `checked`, a word that is not filed may be any word: that is all the
    index knows of it, and what `exact: false` says.
    """
    def plain(word: str) -> str:
        return search.fold(word).replace("v", "u").replace("j", "i")

    found = set()
    clauses = [(bool(quoted), search.words_of(quoted or bare)) for quoted, bare in re.findall(r'"([^"]+)"|(\S+)', asked)]
    clauses = [(phrase, words) for phrase, words in clauses if any(search.is_indexed(search.fold(word)) for word in words)]
    for one, text in texts.items():
        words = [plain(word) for word in search.words_of(text)]
        keys = {search.key(search.fold(word)) for word in search.words_of(text)}
        for phrase, wanted in clauses:
            if phrase:
                same = lambda at: all(
                    words[at + n:at + n + 1] == [plain(word)] or (not checked and not search.is_indexed(search.fold(word)))
                    for n, word in enumerate(wanted))
                if not any(same(at) for at in range(len(words))):
                    break
            elif search.key(search.fold(wanted[0])) not in keys:
                break
        else:
            found.add(one)
    return found


@unittest.skipUnless(NODE, "node runs the browser's own module")
class AnswerTests(unittest.TestCase):
    def compare(self, library: Library, texts: dict[str, str], queries: list[str]) -> None:
        for asked, answer in zip(queries, library.find(*[{"find": one, "words": 10 ** 6, "rows": 10 ** 6} for one in queries])):
            self.assertIn(answer["state"], ("found", "none"), asked)
            self.assertEqual({row["id"] for row in answer["rows"]}, scan(texts, asked, False), asked)
            # What the reader is shown has been checked against the passage.
            shown = {row["id"] for row in answer["rows"] if row["matched"]}
            self.assertEqual(shown, scan(texts, asked, True), asked)
            if answer["exact"]:
                self.assertEqual(len(shown), answer["total"], asked)

    def test_words_and_phrases_agree_with_a_scan_of_every_word(self):
        library = random_library(150, 11).index()
        chance = random.Random(12)
        filed = [word for word in VOCABULARY if search.is_indexed(word)]
        queries = ['"born again"', '"image and likeness"', '"the word"', '"justified by faith"', "justify king"]
        for _ in range(40):
            phrase = [chance.choice(VOCABULARY) for _ in range(chance.randint(1, 2))]
            phrase.insert(chance.randint(0, len(phrase)), chance.choice(filed))
            queries.append(f'"{" ".join(phrase)}"' + (" " + chance.choice(filed) if chance.random() < 0.4 else ""))
            queries.append(" ".join(chance.choice(filed) for _ in range(chance.randint(1, 3))))
        self.compare(library, library.texts, queries)

    def test_one_published_book_agrees_with_a_scan_of_every_word(self):
        """Titus as it is published, indexed alone."""
        data = browser_data_root() / "structure/catena"
        folder = "63-tit"
        with tempfile.TemporaryDirectory() as home:
            base, held = Path(home) / "structure/catena", set()
            base.mkdir(parents=True)
            shutil.copy(data / "index.json", base)
            for path in sorted((data / "chapters" / folder).glob("*.json.gz")):
                shard = _gzip_packs.read_json_or_gz(path)
                shard["fragments"] = [row for row in shard["fragments"] if row["part"].startswith(folder)]
                held |= {row["id"] for row in shard["fragments"]}
                _gzip_packs.write_gzip_json(base / "chapters" / folder / path.name, shard)
            for path in sorted((data / "parts" / folder).glob("*.json.gz")):
                entries = {one: entry for one, entry in _gzip_packs.read_json_or_gz(path).items() if one in held}
                (base / "parts" / folder).mkdir(parents=True, exist_ok=True)
                (base / "parts" / folder / path.name).write_bytes(products.part_bytes(path.stem, entries.items()))
            files = search.build(Path(home))
            search.write(Path(home), files)
            self.assertLess(sum(map(len, files.values())), sum(path.stat().st_size for path in base.glob("parts/*/*")))
            _, rows, _ = search.published(Path(home))
            texts = {}
            for path in sorted((base / "parts" / folder).glob("*.json.gz")):
                texts.update({one: entry["text"] for one, entry in _gzip_packs.read_json_or_gz(path).items()})
            library = Library.__new__(Library)
            library.data = Path(home)
            queries = ['"grace of God"', '"born again"', "regeneration", '"blessed hope"', "bishop blameless", '"good works"', '"laver of regeneration"', "Cretans", "wine"]
            chosen = [row for part in search.documents(rows, sorted({row["part"] for row in rows.values()})).values() for row in part]
            passage = {row["id"]: row["passage"] for row in chosen}
            answers = library.find(*[{"find": one, "words": 10 ** 6, "rows": 10 ** 6} for one in queries])
            for asked, answer in zip(queries, answers):
                want = {passage[one] for one in scan({one: texts[one] for one in passage}, asked, False)}
                self.assertEqual({passage[row["id"]] for row in answer["rows"]}, want, asked)
                self.assertGreater(len(want), 0, asked)

    def test_a_passage_is_counted_once_and_shown_in_its_best_version(self):
        library = (
            Library().add("la", "panis noster cotidianus", language="la", kind="original", links=["en-h", "en-m"])
            .add("en-h", "our daily bread", kind="human").add("en-m", "our daily bread", kind="machine")
            .add("alone", "panis noster cotidianus", verse=2, language="la", kind="original")).index()
        both, latin, machine = library.find("bread", "panis", {"find": "bread", "made": "machine"})
        self.assertEqual((both["total"], [row["id"] for row in both["rows"]]), (1, ["en-h"]))
        self.assertEqual({one["made"]: one["count"] for one in both["made"]}, {"human": 1, "machine": 1})
        # The Latin behind an English version is not searched; Latin that stands alone is.
        self.assertEqual([row["id"] for row in latin["rows"]], ["alone"])
        self.assertEqual([row["id"] for row in machine["rows"]], ["en-m"])

    def test_an_excerpt_never_hides_another_part_and_is_no_second_result_beside_the_whole(self):
        library = (
            Library().add("la-3", "latine", language="la", kind="original", links=["whole"], excerpts=["part"], verse=9)
            .add("whole", "manna and quails", verse=9)
            .add("la-1", "latine", language="la", kind="original", excerpts=["first", "shared"], verse=1)
            .add("first", "manna in the desert", verse=1).add("shared", "manna and dew", verse=2)
            .add("la-2", "latine", language="la", kind="original", excerpts=["shared", "last"], verse=3)
            .add("last", "manna in a jar", verse=3).add("part", "manna", kind="human", verse=9)).index()
        found = library.find("manna")[0]
        # The first original has two English parts and the second has two, of which they share one.
        self.assertEqual({row["id"] for row in found["rows"]}, {"first", "shared", "last", "part"})
        self.assertEqual(found["total"], 4)
        self.assertEqual(library.ids("quails"), ["whole"])
        index = json.loads((library.data / "structure/catena/search/index.json").read_text())
        self.assertEqual((index["documents"], index["passages"]), (5, {"en": 3}))

    def test_a_persons_translation_is_shown_unless_only_the_machines_keeps_the_words_together(self):
        filler = " ".join(["other matter entirely"] * 12)
        library = Library()
        for verse, (name, human, machine) in enumerate([
            ("phrase", f"{filler} born again, and {filler} born again", "born again"),
            ("scattered", f"bronze {filler} serpent", "bronze serpent"),
            ("near", "a serpent wrought of bronze", "bronze serpent"),
        ], 1):
            library.add(name, "latine", language="la", kind="original", links=[f"{name}-human", f"{name}-machine"], verse=verse)
            library.add(f"{name}-human", human, kind="human", verse=verse).add(f"{name}-machine", machine, verse=verse)
        library.index()
        self.assertEqual(library.ids('"born again"'), ["phrase-human"])
        self.assertEqual(library.ids("born again"), ["phrase-human"])
        self.assertEqual(set(library.ids("bronze serpent")), {"scattered-machine", "near-human"})
        self.assertEqual(library.ids({"find": "born", "made": "machine"}), ["phrase-machine"])

    def test_filters_and_their_counts(self):
        library = (
            Library().add("a", "manna in the desert", book="Gen", chapter=2, verse=3, last=5)
            .add("b", "manna from heaven", book="John", chapter=3, person="origen", author="Origen of Alexandria", more=[("Ps", 2, 7, 8)])
            .add("c", "manna again", book="John", kind="human")).index()
        every, psalms, old, only, neither = library.find(
            "manna", {"find": "manna", "in": "Ps"}, {"find": "manna", "in": "old"}, {"find": "manna", "only": "origen"}, {"find": "manna", "in": "Gen", "only": "origen"})
        self.assertEqual({one["token"]: one["count"] for one in every["books"]}, {"Gen": 1, "Ps": 1, "John": 2})
        self.assertEqual({one["testament"]: one["count"] for one in every["testaments"]}, {"old": 2, "new": 2})
        self.assertEqual({one["person"]: one["name"] for one in every["people"]}, {"augustine": "Augustine of Hippo", "origen": "Origen of Alexandria"})
        # A passage on two books is found under either, and leads to the place in the one chosen.
        self.assertEqual([row["address"] for row in psalms["rows"]], [{"book": "Ps", "chapter": 2, "verses": "7-8", "at": "b"}])
        self.assertEqual({row["id"] for row in old["rows"]}, {"a", "b"})
        self.assertEqual([(row["id"], row["place"]) for row in only["rows"]], [("b", "3:1")])
        self.assertEqual((neither["state"], neither["total"], neither["elsewhere"]), ("none", 0, 3))
        self.assertEqual({one["token"]: one["count"] for one in neither["books"]}, {"Gen": 0, "Ps": 1, "John": 1})

    def test_ranking(self):
        filler = " ".join(["other matter entirely"] * 12)
        library = (
            Library().add("apart", f"bronze {filler} serpent").add("beside", f"serpent, bronze {filler}").add("phrase", f"bronze serpent {filler}")
            .add("long", "manna " + filler * 6).add("short", "manna and little else")
            .add("passing", "quails in flight", relation="passing").add("comment", "quails in flight", verse=2)
            .add("machine", "myrrh and aloes", kind="machine").add("human", "myrrh and aloes", kind="human", verse=2)
            .add("inflected", "turtledoves in the temple").add("typed", "turtledove in the temple", verse=2)).index()
        self.assertEqual(library.ids("bronze serpent"), ["phrase", "beside", "apart"])
        self.assertEqual(library.ids("manna"), ["short", "long"])
        self.assertEqual(library.ids("quails"), ["comment", "passing"])
        self.assertEqual(library.ids("myrrh"), ["human", "machine"])
        self.assertEqual(library.ids("turtledove"), ["typed", "inflected"])
        self.assertEqual(library.ids('"turtledove"'), ["typed"])

    def test_what_is_said_when_there_is_no_answer(self):
        library = Library().add("a", "Nestorius Nestorius Nestorius divided the bronze serpent.").add("b", "Living water.").index()
        empty, common, figure, wrong, apart, stopped, half, neither = library.find(
            "  ", '"of the" and', "14 xiv", "nestorious", "water serpent", {"find": "water", "abort": True}, "nestorious serpent", '"living serpent" water')
        self.assertEqual([one["state"] for one in (empty, common, figure, wrong, apart, stopped, half, neither)],
                         ["empty", "common", "common", "none", "none", "cancelled", "none", "none"])
        self.assertEqual(half["suggestions"], [{"word": "nestorious", "said": "nestorius", "find": "nestorius serpent"}])
        self.assertEqual(common["common"], ["of the", "and"])
        self.assertEqual((wrong["absent"], [one["find"] for one in wrong["suggestions"]]), (["nestorious"], ["nestorius"]))
        self.assertEqual(apart["absent"], [])

    def test_a_file_that_does_not_come_is_said_and_never_hidden(self):
        library = Library().add("a", "bronze serpent").add("b", "bronze and zeal", verse=2)
        serpent = apart(library, "serpent")
        part, gone, table, places, words = library.find(
            {"find": "bronze serpent", "fail": [serpent]}, {"find": "serpent", "fail": [serpent]}, {"find": "bronze", "fail": ["documents.json"]},
            {"find": "bronze", "fail": ["documents/"]}, {"find": "bronze", "fail": ["parts/"], "words": 1})
        self.assertEqual((part["state"], part["missing"], part["total"]), ("found", ["serpent"], 2))
        self.assertEqual((gone["state"], gone["missing"]), ("failed", ["serpent"]))
        self.assertEqual(table["state"], "failed")
        self.assertFalse([one for one in (part, gone, table, places, words) if "problem" in one])
        self.assertEqual([(row["address"], row["author"]) for row in places["rows"]], [(None, "Augustine of Hippo")] * 2)
        self.assertTrue(words["rows"][0]["lost"] and words["rows"][0]["address"])

    def test_a_search_fetches_only_what_it_needs(self):
        answer, = random_library(60, 5).index().find({"find": '"bread" serpent', "rows": 3, "words": 3})
        self.assertLessEqual(len(answer["asked"]), 2 + 2 + 3 + 3)
        self.assertLessEqual(sum("/parts/" in one for one in answer["asked"]), 3)


PAGE = """
const S = require(process.argv[1]);
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const { tree, asked, fail } = JSON.parse(fs.readFileSync(0, 'utf8'));
class Text { constructor(said) { this.textContent = String(said); } }
class Element {
  constructor(tag) { Object.assign(this, { tag, childNodes: [], attributes: {}, on: {}, className: '' }); }
  get classList() { const of = () => this.className.split(' ').filter(Boolean); return {
    add: (one) => { this.className = of().concat(one).join(' '); }, remove: (one) => { this.className = of().filter((n) => n !== one).join(' '); } }; }
  get firstChild() { return this.childNodes[0] || null; }
  get children() { return this.childNodes.filter((one) => one instanceof Element); }
  get textContent() { return this.childNodes.map((one) => one.textContent).join(''); }
  set textContent(said) { this.childNodes = [new Text(said)]; }
  appendChild(node) { return this.insertBefore(node, null); }
  insertBefore(node, next) { const at = next ? this.childNodes.indexOf(next) : this.childNodes.length; if (at < 0) throw new Error('not a child'); this.childNodes.splice(at, 0, node); return node; }
  removeChild(node) { const at = this.childNodes.indexOf(node); if (at < 0) throw new Error('not a child'); this.childNodes.splice(at, 1); return node; }
  contains(node) { return node === this || this.childNodes.some((one) => one instanceof Element && one.contains(node)); }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  removeAttribute(name) { delete this.attributes[name]; delete this[name]; }
  addEventListener(name, act) { this.on[name] = act; }
  focus() {}
  all(test) { return this.children.flatMap((one) => (test(one) ? [one] : []).concat(one.all(test))); }
}
global.document = { createElement: (tag) => new Element(tag), createTextNode: (said) => new Text(said) };
const root = new Element('main'), went = [];
const load = async (name) => { if (fail && name.includes(fail)) throw new Error('broken'); const raw = fs.readFileSync(path.join(tree, name)); return JSON.parse(name.endsWith('.gz') ? zlib.gunzipSync(raw) : raw); };
const page = S.view({ root, load, go: (next) => went.push(S.address(next)) });
const classed = (name) => root.all((one) => one.className.split(' ').includes(name));
const said = () => ({
  heading: classed('commentary-title').map((one) => one.textContent + '|' + (classed('commentary-tally')[0] || { textContent: '' }).textContent)[0],
  counts: classed('tier-count').map((one) => one.textContent), choices: root.all((one) => one.tag === 'option').map((one) => one.textContent) });
(async () => {
  await page.show(asked);
  const first = said(), more = classed('search-more');
  for (let n = 0; n < 9 && classed('search-more').length; n += 1) { classed('search-more')[0].children.at(-1).on.click(); await new Promise((done) => setTimeout(done, 60)); }
  await new Promise((done) => setTimeout(done, 100));
  for (const one of root.all((node) => node.tag === 'select' && !node.disabled)) { one.value = one.all((node) => node.tag === 'option')[1].value; one.on.change(); }
  process.stdout.write(JSON.stringify([{
    ...said(), first, facts: classed('search-facts').map((one) => one.textContent), more: more.map((one) => one.textContent),
    groups: classed('search-group').map((one) => [one.children[0].textContent, one.children[1].children.length]),
    links: classed('search-link').map((one) => one.href), marks: root.all((one) => one.tag === 'mark').map((one) => one.textContent),
    words: classed('search-words').map((one) => one.textContent), notes: root.all((one) => one.attributes['data-state']).map((one) => [one.attributes['data-state'], one.textContent]),
    offered: more.length, went }]));
})();
"""


def apart(library: Library, word: str) -> str:
    """Index the library with each word in a file of its own, and name the file of `word`."""
    library.publish()
    with mock.patch.object(search, "WORD_WEIGHT", 1):
        search.write(library.data, search.build(library.data))
    firsts = json.loads((library.data / search.DIRECTORY / "index.json").read_text())["words"]
    return f"words/{firsts.index(word):03d}"


@unittest.skipUnless(NODE, "node runs the browser's own module")
class PageTests(unittest.TestCase):
    def draw(self, library: Library, fail: str = "", **asked) -> dict:
        return node({"tree": str(library.data), "asked": asked, "fail": fail}, PAGE)[0]

    def test_results_are_set_under_their_books_and_lead_to_the_passage(self):
        library = Library()
        for number in range(5):
            library.add(f"j{number}", f"Unless a man be born <b>again</b> {'x ' * number}", chapter=3, verse=number + 1, last=number + 2)
        page = self.draw(library.add("g", "born of dust, and again of water", book="Gen").index(), find='"born b again"')
        self.assertEqual(page["groups"], [["John5 passages", 5]])
        page = self.draw(library, find="born again")
        self.assertEqual(page["heading"], "6 passages|with “born” and “again” · on 2 books")
        self.assertEqual(page["groups"], [["John5 passagesAll in John", 3], ["Genesis1 passage", 1]])
        self.assertIn("#book=John&chapter=3&verses=1-2&at=j0", page["links"])
        # The passage's own characters are text, whatever they spell.
        self.assertTrue(any("<b>again</b>" in one for one in page["words"]))
        self.assertEqual(set(page["marks"]), {"born", "again"})
        self.assertEqual(page["went"][0], "#find=born%20again&in=old")

    def test_a_phrase_with_unfiled_words_is_checked_before_it_is_shown(self):
        library = Library()
        for number in range(30):
            library.add(f"p{number:02d}", "justified by faith" if number % 3 == 0 else "justified through faith", verse=number + 1)
        page = self.draw(library.index(), find='"justified by faith"')
        self.assertEqual(page["groups"][0][1], 10)
        self.assertEqual(set(page["marks"]), {"justified by faith"})
        # All thirty have now been read, so the number is no longer "up to".
        self.assertEqual(page["heading"], "10 passages|with “justified by faith”")

    def test_a_number_that_is_only_a_bound_is_never_given_as_the_count(self):
        # The index does not file "by", so it can say only which passages may
        # have the phrase. Sixty may; every third one does.
        library = Library()
        for number in range(60):
            library.add(f"p{number:02d}", "justified by faith" if number % 3 == 0 else "justified through faith",
                        chapter=1 + number // 30, verse=number % 30 + 1)
        page = self.draw(library.index(), find='"justified by faith"')
        # Thirty have been read and twenty of them struck off; thirty are left.
        self.assertEqual(page["first"]["heading"], "Up to 40 passages|with “justified by faith”")
        self.assertEqual(page["first"]["counts"], ["up to 40 passages"])
        self.assertEqual(page["more"], ["Look for more"], "whether there is more is not known")
        self.assertFalse([one for one in page["first"]["choices"] if re.search(r"\(\d", one)],
                         "a choice gives no number, which would be read as a count")
        self.assertEqual(page["heading"], "20 passages|with “justified by faith”")
        self.assertEqual(page["counts"], ["20 passages"])
        # Words that are all filed are counted exactly from the start.
        page = self.draw(library, find="justified faith")
        self.assertEqual(page["first"]["heading"], "60 passages|with “justified” and “faith”")
        self.assertIn("John (60)", page["first"]["choices"])

    def test_a_passage_that_could_not_be_checked_keeps_the_number_a_bound(self):
        library = Library().add("a", "justified by faith").add("b", "justified by faith", book="Gen").index()
        page = self.draw(library, find='"justified by faith"', fail="parts/01-gen")
        self.assertEqual(page["heading"], "Up to 2 passages|with “justified by faith”")
        self.assertIn("The words of this passage did not load.", page["words"])
        self.assertEqual(sorted(page["counts"]), ["1 passage", "up to 1 passage"])

    def test_every_version_is_tried_before_a_passage_is_said_not_to_have_a_phrase(self):
        library = (Library().add("la", "iustificati ex fide", language="la", kind="original", links=["human", "machine"])
                   .add("human", "justified through faith", kind="human").add("machine", "justified by faith")).index()
        page = self.draw(library, find='"justified by faith"')
        self.assertEqual((page["heading"], page["facts"]), ("1 passage|with “justified by faith”", ["English (machine)"]))

    def test_a_row_says_that_other_translations_match_too(self):
        library = (Library().add("la", "panis", language="la", kind="original", links=["h", "m", "n"])
                   .add("h", "our daily bread", kind="human").add("m", "our daily bread").add("n", "our bread")
                   .add("alone", "bread alone", verse=2)).index()
        self.assertEqual(sorted(self.draw(library, find="bread")["facts"]),
                         ["English (human) · also in 2 other translations", "English (machine)"])

    def test_faults_are_stated_in_the_page(self):
        library = Library().add("a", "bronze serpent").index()
        lost = self.draw(library, find="bronze", fail="words/")
        self.assertEqual((lost["heading"], [one[0] for one in lost["notes"]]), ("The search did not load|", ["failed"]))
        self.assertEqual(self.draw(library, find="bronze", fail="parts/")["words"], ["The words of this passage did not load."])
        self.assertEqual(self.draw(library, find="the")["notes"][0][0], "common")
        self.assertEqual(self.draw(library, find="serpant")["notes"][0], ["none", "No passage here has the word “serpant”."])

    def test_the_heading_names_only_what_was_searched(self):
        library = Library().add("a", "bronze serpent")
        half = self.draw(library, fail=apart(library, "serpent"), find="bronze serpent")
        self.assertEqual(half["heading"], "1 passage|with “bronze”")
        self.assertEqual([one[0] for one in half["notes"]], ["partial"])
        self.assertIn("“serpent” was left out of this search", half["notes"][0][1])
        page = self.draw(library, find="the bronze 14")
        self.assertEqual(page["heading"], "1 passage|with “bronze”")
        self.assertEqual(page["notes"], [["common", "“the” is in nearly every passage, so the search passes over it. "
                                          "Numbers and single letters are not in the index: “14” was passed over."]])

    def test_two_stretches_of_one_passage_are_joined_by_one_ellipsis(self):
        library = Library().add("a", "bronze " + "clay " * 60 + "serpent " + "dust " * 40).index()
        words, = self.draw(library, find="bronze serpent")["words"]
        self.assertEqual(words.count("…"), 2)
        self.assertNotRegex(words, r"…\s*…")
        self.assertRegex(words, r"^bronze .*serpent")

    def test_no_markup_is_ever_built_from_words(self):
        self.assertNotRegex(MODULE.read_text(encoding="utf-8"), r"innerHTML|outerHTML|insertAdjacent|document\.write|\beval\b")


class PublishedTests(unittest.TestCase):
    """The index of the whole library, where it has been built."""

    def test_the_published_index_keeps_its_budgets(self):
        data = browser_data_root()
        home = data / search.DIRECTORY
        if not home.is_dir():
            self.skipTest(f"no search index in {data}")
        sizes = {str(path.relative_to(home)): path.stat().st_size for path in home.rglob("*") if path.is_file()}
        self.assertLessEqual(len(sizes), search.FILE_LIMIT)
        self.assertLessEqual(sum(sizes.values()), search.BYTE_LIMIT)
        opening = sizes["index.json"] + sizes["documents.json.gz"]
        heavy, ordinary = {}, []
        for name in (one for one in sizes if one.startswith("words/")):
            held = _gzip_packs.read_json_or_gz(home / name)["words"].split() if sizes[name] > 100_000 else ()
            if len({search.key(word) for word in held}) == 1:
                heavy[held[0]] = sizes[name]
            else:
                ordinary.append(sizes[name])
        self.assertLessEqual(max(ordinary), 100_000)
        self.assertLessEqual(opening + 2 * max(ordinary), 300 * 1024)
        # A very common word stands alone in its file. Its places are all needed, so
        # no division makes it lighter, and only the commonest few may pass the limit.
        self.assertLessEqual(len(heavy), 8, heavy)
        beyond = {word for word, size in heavy.items() if opening + max(ordinary) + size > 400 * 1024}
        self.assertLessEqual(beyond, {"god"}, heavy)


if __name__ == "__main__":
    unittest.main()
