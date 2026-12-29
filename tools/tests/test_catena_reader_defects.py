"""Reader defects found by the cold review of 23 December 2026.

Each test names what a reader saw: a skip link that opened Genesis 1, a verse
box that refused its own placeholder, and "By verse" headings that repeated.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CATENA = ROOT / "src/web/browser/catena"
NODE = shutil.which("node")


def model(expression: str):
    script = (
        f"const M = require({json.dumps(str(CATENA / 'catena-model.js'))});"
        f"process.stdout.write(JSON.stringify({expression}));"
    )
    run = subprocess.run([NODE, "-e", script], capture_output=True, text=True, check=True)
    return json.loads(run.stdout)


@unittest.skipUnless(NODE, "node is required")
class VerseEntryTests(unittest.TestCase):
    def test_typed_forms_reach_the_address_form(self) -> None:
        cases = {
            "vv. 3": "3", "v. 3": "3", "v3": "3", "3\u20138": "3-8", "3 - 8": "3-8",
            "verses 3-8": "3-8", "8:28": "28", "8:28-30": "28-30", "03": "3", "10": "10", "": "",
            "7:28": None, "8-3": None, "x": None, "0": None, "3-8-9": None, "vv.": None,
            # Refused by its length: matched, a long run of spaces took seconds.
            "1" + " " * 40_000 + "x": None,
        }
        found = model(f"{json.dumps(list(cases))}.map((t) => (M.readVerseEntry(t, 8) || {{key: null}}).key)")
        self.assertEqual(dict(zip(cases, found)), cases)

    def test_the_address_form_itself_stays_strict(self) -> None:
        self.assertEqual(model("['vv. 3', '3\u20138', '8:28'].map(M.parseVerses)"), [None, None, None])


@unittest.skipUnless(NODE, "node is required")
class InPageLinkTests(unittest.TestCase):
    def test_an_in_page_link_is_not_a_chapter_address(self) -> None:
        hashes = ["#main-content", "#reading", "#book=Gen&chapter=1", "#Jn%203:16", "#", ""]
        self.assertEqual(model(f"{json.dumps(hashes)}.map(M.pageAnchor)"),
                         [True, True, False, False, False, False])

    def test_the_hash_handler_asks_before_reading_an_address(self) -> None:
        source = (CATENA / "catena.js").read_text(encoding="utf-8")
        self.assertIn("addEventListener('hashchange', arrive)", source)
        handler = source[source.index("function arrive() {"):]
        self.assertLess(handler.index("M.pageAnchor("), handler.index("T.readHash()"))


@unittest.skipUnless(NODE, "node is required")
class ByVerseOrderTests(unittest.TestCase):
    def test_carried_over_passages_stand_together_before_verse_one(self) -> None:
        def row(name: str, first: tuple[int, int], last: tuple[int, int]) -> dict:
            return {"id": f"passage.{name}", "extent": {
                "token": "Gen", "first_chapter": first[0], "first_verse": first[1],
                "last_chapter": last[0], "last_verse": last[1]}}
        rows = [row("a", (8, 1), (8, 1)), row("b", (7, 9), (8, 2)), row("c", (8, 1), (8, 4)),
                row("d", (7, 1), (8, 1)), row("e", (8, 2), (8, 2))]
        found = model(f"M.commentaryByVerse({json.dumps(rows)}, 8).map((r) => r.id.slice(8))")
        self.assertEqual(found, ["d", "b", "a", "c", "e"])


@unittest.skipUnless(NODE, "node is required")
class SearchInOrderOffsetTests(unittest.TestCase):
    def test_repeated_stopwords_do_not_skew_clause_positions_or_in_order_boost(self) -> None:
        import sys
        sys.path.insert(0, str(ROOT / "scripts"))
        import _catena_search as cs

        parsed_script = (
            f"const S = require({json.dumps(str(CATENA / 'catena-search.js'))});"
            "process.stdout.write(JSON.stringify(S.parse('the word of the Lord').clauses));"
        )
        run = subprocess.run([NODE, "-e", parsed_script], capture_output=True, text=True, check=True)
        clauses = json.loads(run.stdout)
        self.assertEqual([(c["words"][0], c["at"]) for c in clauses],
                         [("the", 0), ("word", 1), ("of", 2), ("lord", 4)])

        # Doc 0 (len 9, places 0..8): "Here(0) is(1) the(2) word(3) of(4) the(5) Lord(6) spoken(7) clearly(8)" -> word@3, lord@6 (gap 3)
        # Doc 1 (len 8, places 9..16): "Here(9) is(10) the(11) word(12) of(13) Lord(14) spoken(15) clearly(16)" -> word@12, lord@14 (gap 2)
        total_places = 17
        word_bits = cs.pack_places([6, 14], total_places) + cs.pack_places([3, 12], total_places)
        files = {
            "structure/catena/search/index.json": {
                "schema": "triptych-catena-search/v1",
                "documents": 2,
                "places": total_places,
                "document_run": 100,
                "function_words": ["the", "of", "is"],
                "words": ["lord"],
            },
            "structure/catena/search/documents.json.gz": {
                "steps": [8, 9],
                "length": "$!",  # STEP['!']=0 (8), STEP['"'] skipped, STEP['#']=1 (9) -> wait: use exact STEP chars!
                "again": [],
                "elsewhere": {},
                "sources": [["augustine", "Augustine of Hippo", "Tractatus", 400, "en", "human"]],
                "people": {"augustine": "Augustine of Hippo"},
                "books": [["John", "John", "new"]],
                "source": [0, 2],
                "book": ["John", 2],
                "relation": ["direct", 2],
            },
            "structure/catena/search/documents/00.json.gz": {
                "id": ["exact-span", "short-span"],
                "part": ["50-john/001-1", 2],
                "extent": [[1, 1, 1], [1, 2, 2]],
                "more": [[], []],
            },
            "structure/catena/search/words/000.json.gz": {
                "words": "lord word",
                "counts": [2, 2],
                "places": cs.letters(word_bits),
            },
        }
        # STEP maps ASCII 33..126 skipping 34 (") and 92 (\): '!' -> 0 (steps[0]=9), '#' -> 1 (steps[1]=8).
        files["structure/catena/search/documents.json.gz"]["steps"] = [9, 8]
        files["structure/catena/search/documents.json.gz"]["length"] = "!#"
        score_script = r"""
const S = require(process.argv[1]);
const files = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const load = async (name) => {
  if (!(name in files)) throw new Error('missing ' + name);
  return files[name];
};
(async () => {
  const eng = S.engine({ load });
  const ans = await eng.search({ find: 'the word of the Lord' });
  const rows = await eng.rows(ans.hits);
  process.stdout.write(JSON.stringify(rows.map((r, i) => ({ id: r.id, score: ans.hits[i].score }))));
})().catch((e) => { process.stderr.write(e.stack); process.exit(1); });
"""
        scored = subprocess.run([NODE, "-e", score_script, str(CATENA / "catena-search.js")],
                                input=json.dumps(files), capture_output=True, text=True, check=True)
        ranked = json.loads(scored.stdout)
        self.assertEqual([r["id"] for r in ranked], ["exact-span", "short-span"])
        self.assertGreater(ranked[0]["score"], ranked[1]["score"])


@unittest.skipUnless(NODE, "node is required")
class PassageBothAndBibtexTests(unittest.TestCase):
    def test_both_cites_primary_english_and_hides_bibtex_on_other_actions(self) -> None:
        script = r"""
const fs = require('fs'), path = require('path');
const { openPage } = require(process.argv[1]);
const root = process.argv[2];
const { document } = openPage(path.join(root, 'src/web/browser/catena/index.html'));
const copied = [];
const window = { document, location: { href: 'https://example.test/catena/#book=Gen&chapter=1', hash: '#book=Gen&chapter=1', search: '' },
  history: { replaceState() {}, pushState() {} }, addEventListener() {}, matchMedia: () => ({ matches: true, addEventListener() {} }) };
const navigator = { clipboard: { writeText: async (text) => { copied.push(text); } } };
global.window = window; global.document = document; global.location = window.location; global.navigator = navigator;
for (const file of ['../shared/browser-core.js', 'catena-model.js', 'catena-passages.js', 'catena-passage.js']) {
  const source = fs.readFileSync(path.join(root, 'src/web/browser/catena', file), 'utf8');
  new Function('window', 'self', 'document', 'location', 'navigator', 'module', 'exports', source)(
    window, window, document, window.location, navigator, undefined, undefined);
}
const passage = {
  id: 'p.greek', author: 'Basil, Saint', work: 'Homilies', person: 'basil', spans: [{ start: 1, end: 2 }],
  extents: [{ token: 'Gen', first_chapter: 1, first_verse: 1, last_chapter: 1, last_verse: 2 }],
  versions: [
    { partial: false, row: { id: 'p.human', voice: 'translation', language: 'en', translation_kind: 'human', translators: ['Blomfield Jackson'],
      edition: 'Ed. Human', rights: 'public-domain', english_versions: [], extent: { token: 'Gen', first_chapter: 1, first_verse: 1, last_chapter: 1, last_verse: 2 } } },
    { partial: false, row: { id: 'p.machine', voice: 'translation', language: 'en', translation_kind: 'machine', translators: ['Claude'],
      edition: 'Ed. Machine', rights: 'public-domain', english_versions: [], extent: { token: 'Gen', first_chapter: 1, first_verse: 1, last_chapter: 1, last_verse: 2 } } },
    { partial: false, row: { id: 'p.greek', voice: 'original', language: 'grc', translators: [],
      edition: 'Ed. Greek', rights: 'public-domain', english_versions: [], extent: { token: 'Gen', first_chapter: 1, first_verse: 1, last_chapter: 1, last_verse: 2 } } },
  ],
};
const page = {
  state: { book: 'Gen', chapter: 1, verses: '', voice: '', only: '' }, prefer: '',
  store: {
    book: () => ({ token: 'Gen', name: 'Genesis', chapters: 50 }),
    canon: { books: [{ token: 'Gen', name: 'Genesis', chapters: 50 }] },
    text: async (row) => {
      const done = { content: { id: row.id, text: 'Words of ' + row.id } };
      window.CatenaModel.bodyAsked = () => true;
      window.CatenaModel.bodyApplied = () => {};
      return done;
    },
  },
  scripture: { linked: true },
  link: ({ at }) => 'https://example.test/catena/#book=Gen&chapter=1&at=' + at,
  wantedVersion: () => '',
  lead: () => {},
  seeVerses: () => {},
  onlyAuthor: () => {},
  passageSource: () => {},
};
(async () => {
  const view = window.CatenaPassage(page, passage, { next: null, close: () => {} });
  document.body.appendChild(view.node);
  await view.ready;
  const buttons = () => view.node.descendants().filter((n) => n.localName === 'button');
  const btn = (label) => buttons().find((n) => n.textContent === label);
  const bibtex = btn('Copy as BibTeX');
  btn('Both').click();
  await new Promise((r) => setTimeout(r, 10));
  btn('Link').click();
  await new Promise((r) => setTimeout(r, 10));
  const linkCopied = copied[copied.length - 1];
  const bibtexAfterLink = bibtex.hidden;
  btn('Cite').click();
  await new Promise((r) => setTimeout(r, 10));
  const citeCopied = copied[copied.length - 1];
  const bibtexAfterCite = bibtex.hidden;
  btn('Link').click();
  await new Promise((r) => setTimeout(r, 10));
  const bibtexHiddenByLink = bibtex.hidden;
  btn('Cite').click();
  await new Promise((r) => setTimeout(r, 10));
  btn('Copy text').click();
  await new Promise((r) => setTimeout(r, 10));
  const bibtexHiddenByCopyText = bibtex.hidden;
  btn('Cite').click();
  await new Promise((r) => setTimeout(r, 10));
  btn('Greek').click();
  await new Promise((r) => setTimeout(r, 10));
  const bibtexHiddenByTab = bibtex.hidden;
  process.stdout.write(JSON.stringify({
    linkCopied, citeCopied, bibtexAfterLink, bibtexAfterCite,
    bibtexHiddenByLink, bibtexHiddenByCopyText, bibtexHiddenByTab
  }));
})().catch((e) => { process.stderr.write(e.stack); process.exit(1); });
"""
        run = subprocess.run([NODE, "-e", script, str(ROOT / "tools/tests/_catena_dom.cjs"), str(ROOT)],
                             capture_output=True, text=True, check=True)
        out = json.loads(run.stdout)
        self.assertTrue(out["linkCopied"].endswith("&at=p.human"), out)
        self.assertIn("Blomfield Jackson", out["citeCopied"])
        self.assertIn("&at=p.human", out["citeCopied"])
        self.assertTrue(out["bibtexAfterLink"])
        self.assertFalse(out["bibtexAfterCite"])
        self.assertTrue(out["bibtexHiddenByLink"])
        self.assertTrue(out["bibtexHiddenByCopyText"])
        self.assertTrue(out["bibtexHiddenByTab"])


@unittest.skipUnless(NODE, "node is required")
class AuthorChooserNullGuardTests(unittest.TestCase):
    def test_late_elsewhere_callback_survives_unselected_author_option(self) -> None:
        script = r"""
const fs = require('fs'), path = require('path');
const { openPage } = require(process.argv[1]);
const root = process.argv[2];
const { document } = openPage(path.join(root, 'src/web/browser/catena/index.html'));
const window = { document, location: { href: 'https://example.test/catena/#book=Gen&chapter=1', hash: '', search: '' },
  history: { replaceState() {}, pushState() {} }, addEventListener() {}, matchMedia: () => ({ matches: true, addEventListener() {} }) };
global.window = window; global.document = document; global.location = window.location;
for (const file of ['../shared/browser-core.js', 'catena-model.js', 'catena-passages.js', 'catena-list.js']) {
  const source = fs.readFileSync(path.join(root, 'src/web/browser/catena', file), 'utf8');
  new Function('window', 'self', 'document', 'location', 'module', 'exports', source)(
    window, window, document, window.location, undefined, undefined);
}
let resolveElsewhere;
const page = {
  state: { book: 'Gen', chapter: 1, verses: '', voice: '', only: 'missing-author', order: 'work' },
  store: { book: () => ({ token: 'Gen', name: 'Genesis', chapters: 50 }), index: {} },
  scripture: { last: 31 },
  remember: () => {},
  nameOf: () => 'this author',
  lead: () => {},
  go: () => {},
  elsewhere: () => new Promise((r) => { resolveElsewhere = r; }),
};
const file = {
  book: 'Gen', chapter: 1, leads: [], blocked: [], refusals: {},
  sources: { '0': { author: 'Bede', person: 'bede', work: 'Notes', work_id: 'w.bede', date: 720, language: 'la', voice: 'original', rights: 'public-domain', edition: 'Ed', translators: [] } },
  fragments: [{ id: 'f1', source: '0', locator: '1', text_words: 10, opening: 'Hello.', extent: { token: 'Gen', first_chapter: 1, first_verse: 1, last_chapter: 1, last_verse: 1 } }],
};
(async () => {
  const target = document.createElement('div');
  document.body.appendChild(target);
  const list = window.CatenaList(page);
  list.render(target, file);
  const select = document.getElementById('author-select');
  select.selectedIndex = -1;
  resolveElsewhere({ name: 'Augustine', places: [] });
  await new Promise((r) => setTimeout(r, 10));
  const msg = target.descendants().find((n) => n.className === 'nothing').children[0].textContent;
  process.stdout.write(JSON.stringify({ ok: true, msg }));
})().catch((e) => { process.stderr.write(e.stack); process.exit(1); });
"""
        run = subprocess.run([NODE, "-e", script, str(ROOT / "tools/tests/_catena_dom.cjs"), str(ROOT)],
                             capture_output=True, text=True, check=True)
        out = json.loads(run.stdout)
        self.assertTrue(out["ok"])
        self.assertIn("Nothing here by Augustine", out["msg"])


if __name__ == "__main__":
    unittest.main()
