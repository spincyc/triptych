"""The composed reading page: a repeated fact is quieter, and never absent.

`composeReading` (browser-core.js) runs over the finished page. These cases
build the markup the renderers write, load the production script and the
production stylesheets in Chromium, and ask two questions of each fact: is it
still in the document and the accessibility tree, and is it out of the
reader's way where it only repeats.
"""

from __future__ import annotations

import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BROWSER = ROOT / "src/web/browser"
CHROME = os.environ.get("TRIPTYCH_CHROME") or shutil.which("chromium") or shutil.which("google-chrome")

FULL_CLAIM = "Set from the Bible · the Missal’s own wording may differ"
NOTICE = "Published on a qualified basis (publication policy priority 6). Not adjudicated."
OWN = "Original English study translation by Triptych contributors."
EDITION = "Clementine Vulgate (Latin) — vulgate numbering · Gallican psalter"
RECASTS = (("Gradual", "Psalm 25:1-3", "Ps 24:1-3 in this edition's Vulgate numbering"),
           ("Offertory", "Psalm 85:8", "Ps 84:8 in this edition's Vulgate numbering"))
GRANT = "Copyright of the publisher. Required acknowledgement."
# One of several readings a page offers: its numbering stands with it, not at the head.
OFFERED = "Ps 127:1-2 in this edition's Vulgate numbering"


def side(lang: str, relation: str, words: str, relationship: str, rights: str = "public-domain") -> str:
    name = {"la": "Latin", "en": "English"}[lang]
    return (
        f'<section class="text-side" data-text-language="{lang}" data-text-availability="held"'
        f' data-text-relationship="{relationship}" data-text-rights="{rights}">'
        f'<p class="text-side-label" lang="en"><span class="text-side-lang">{name}</span>'
        f'<span class="text-side-relation"> · {relation}</span></p>'
        f'<p class="composed" lang="{lang}">{words}</p></section>'
    )


def element(key: str, name: str, body: str, kind: str = "prayer") -> str:
    return (
        f'<section class="proper ordinary-element is-{kind}"'
        f' data-semantic-event-id="ordinary-element/{key}">'
        f'<h3 class="proper-name">{name}<span class="proper-ref">xv</span></h3>{body}</section>'
    )


def page(mode: str) -> str:
    older = ("older translation", "historical-antecedent")
    exact = ("Missal text", "exact-target")
    pair = lambda la, en: ('<div class="text-pair">' + side("la", exact[0], la, exact[1]) +
                           side("en", older[0], en, older[1]) + "</div>")
    reading = "".join([
        element("a/te-igitur", "Te igitur, clementissime Pater",
                pair("TE igitur, clementíssime Pater, bene ✠ dicas.", "WE BESEECH Thee, most clement Father.")),
        element("a/named", "Sanctus, Sanctus, Sanctus Dominus",
                pair("Sanctus, Sanctus, Sanctus Dominus Deus.", "Holy, Holy, Holy.")),
        element("a/absent", "Oremus te rogamus", '<p class="notice">The Latin is not given here yet.</p>'),
        element("canon/forma", "Hoc est enim", pair("HOC EST ENIM CORPUS MEUM.", "For this is My Body"), "form"),
        element("a/study", "The greeting", '<div class="text-pair">' + side("la", exact[0], "Salve.", exact[1]) +
                side("en", "Triptych study translation", "Hail.", "study-translation", "project-created") + "</div>"),
        f'<section class="proper"><h3 class="proper-name">Introit<span class="proper-ref">Psalm 24</span></h3>'
        f'<p class="unit-claim" data-unit-claim="bible-reconstruction" data-unit-bible="Douay-Rheims (Challoner)">'
        f'{FULL_CLAIM}</p><p class="passage" lang="en">To thee, O Lord.</p>'
        f'<p class="composed-note" id="notice" data-publication-basis="qualified-public-domain">{NOTICE}</p>'
        f'<p class="composed-note" id="own" data-publication-basis="project-created">{OWN}</p>'
        f'<p class="composed-note" id="grant" data-publication-basis="licensed">{GRANT}</p></section>',
        *(f'<section class="proper"><h3 class="proper-name">{name}<span class="proper-ref">{ref}'
          f'<span class="citation-numbering">Hebrew numbering</span></span></h3>'
          f'<div class="text-pair scripture-pair"><section class="text-side scripture-side" '
          f'data-text-language="la" data-bible-edition="clementine-vulgate"><p class="text-side-label">Latin</p>'
          f'<p class="text-side-label scripture-edition">{EDITION}</p><div class="citation">'
          f'<p class="citation-ref citation-ref-recast-only">{recast}</p><p class="passage" lang="la">Ad te.</p>'
          f'</div></section></div></section>' for name, ref, recast in RECASTS),
        f'<section class="proper reading-offer"><details class="offer-text" open><summary>Psalm 128:1-2</summary>'
        f'<p class="citation-ref citation-ref-recast-only">{OFFERED}</p></details></section>',
    ])
    reading += "".join(
        f'<section class="proper"><h3 class="proper-name">{part}<span class="{kind}">{name}</span></h3></section>'
        for part, kind, name in (("Collect", "proper-form", "Mass at Dawn"), ("Secret", "proper-form", "Mass at Dawn"),
                                 ("Last Gospel", "proper-form proper-owner", "A Sunday")))
    sheets = "".join(f'<link rel="stylesheet" href="{(BROWSER / name).as_uri()}">' for name in (
        "shared/browser-core.css", "liturgy/reader-instrument.css", "liturgy/reader-share-print.css"))
    return (f'<!doctype html><html lang="en"><meta charset="utf-8">{sheets}<body>'
            f'<div class="reader-shell reader-instrument" data-reader-mode="{mode}">'
            f'<main class="reader-document" id="reader-document" aria-busy="false">{reading}</main></div>'
            f'<script src="{(BROWSER / "shared/browser-core.js").as_uri()}"></script>')


PROBE = r"""
<script>
addEventListener('load', () => {
  const root = document.getElementById('reader-document');
  const once = root.innerHTML;
  Triptych.composeReading(root);
  const seen = node => { const box = node.getBoundingClientRect(); return box.width > 2 && box.height > 2; };
  const all = (selector, take) => Array.from(root.querySelectorAll(selector), take);
  const out = {
    stable: root.innerHTML === once,
    numbering: all('.scripture-edition, .citation-ref-recast-only', n => [n.textContent, seen(n), getComputedStyle(n).display]),
    editions: all('.scripture-basis-more', n => [n.open, getComputedStyle(n).display, Array.from(n.children, one => one.localName),
      n.querySelector('summary').textContent, Array.from(n.querySelectorAll('li'), one => one.textContent)]),
    labels: all('.text-side:not(.scripture-side) > .text-side-label', n => [n.textContent, seen(n)]),
    relation: all('.text-side-relation', n => seen(n)),
    claim: all('.unit-claim', n => [n.textContent, n.dataset.unitClaim, seen(n), getComputedStyle(n).display]),
    marks: all('[data-claim-mark]', n => n.title),
    basis: all('.scripture-basis', n => [n.textContent, seen(n)]),
    headings: all('.ordinary-element > .proper-name', n => [n.textContent, n.dataset.incipit || null, seen(n)]),
    notice: all('#notice', n => [n.textContent, !!n.closest('details, [data-copy="skip"]'), seen(n)]),
    own: all('#own', n => [n.textContent, n.closest('details').open, n.closest('details').parentNode.className]),
    summary: all('.publication-note > summary', n => n.textContent),
    grant: all('#grant', n => [n.textContent, !!n.closest('details'), seen(n)]),
    capitals: all('.opening-capitals', n => n.textContent),
    crosses: all('.cross-mark', n => n.textContent),
    texts: all('.composed', n => n.textContent),
    forms: all('.proper-form', n => n.parentNode.textContent),
  };
  const pre = document.createElement('pre'); pre.id = 'result';
  pre.textContent = JSON.stringify(out); document.body.appendChild(pre);
});
</script>"""


@unittest.skipUnless(CHROME, "no Chromium binary was found")
class ReaderComposition(unittest.TestCase):
    @classmethod
    def compose(cls, mode: str) -> dict:
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "page.html"
            path.write_text(page(mode) + PROBE, encoding="utf-8")
            run = subprocess.run(
                [CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--window-size=1200,900",
                 f"--user-data-dir={scratch}/profile", "--virtual-time-budget=4000", "--dump-dom", path.as_uri()],
                capture_output=True, text=True, timeout=90, check=False)
        found = re.search(r'<pre id="result">(.*?)</pre>', run.stdout, re.DOTALL)
        if not found:
            raise AssertionError(run.stdout[-1500:] + run.stderr[-1500:])
        return json.loads(html.unescape(found.group(1)))

    @classmethod
    def setUpClass(cls) -> None:
        cls.missal = cls.compose("missal")
        cls.study = cls.compose("study")

    def test_running_twice_changes_nothing(self) -> None:
        self.assertTrue(self.missal["stable"])
        self.assertTrue(self.study["stable"])

    def test_a_borrowed_part_keeps_the_name_of_its_owner(self) -> None:
        self.assertEqual(self.missal["forms"], ["Last GospelA Sunday"])

    def test_each_label_stays_and_shows_only_where_the_witness_changes(self) -> None:
        labels = self.missal["labels"]
        self.assertEqual(len(labels), 8)
        for text, _seen in labels:
            self.assertRegex(text, r"Missal text|older translation|study translation")
        # First pair, then the pair whose English is a study translation; the
        # facing column is named with it so that both begin on one line.
        self.assertEqual([seen for _text, seen in labels], [True, True] + [False] * 4 + [True, True])
        self.assertIn("Latin · Missal text", labels[0][0])
        self.assertIn("English · older translation", labels[1][0])
        self.assertIn("English · Triptych study translation", labels[7][0])

    def test_study_keeps_every_exact_label_in_view(self) -> None:
        self.assertTrue(all(seen for _text, seen in self.study["labels"]))
        self.assertTrue(all(self.study["relation"]))
        self.assertEqual(self.study["basis"], [])
        self.assertTrue(self.study["claim"][0][2])
        self.assertTrue(self.study["notice"][0][2])
        self.assertTrue(self.study["own"][0][1])
        self.assertTrue(all(seen for _name, _mark, seen in self.study["headings"]))

    def test_scripture_claim_is_said_once_and_kept_at_the_unit(self) -> None:
        self.assertEqual(self.missal["basis"], [[
            "† Scripture is set from the Douay-Rheims; the Missal’s own wording may differ.", True]])
        text, kind, seen, display = self.missal["claim"][0]
        self.assertEqual((text, kind, seen), (FULL_CLAIM, "bible-reconstruction", False))
        self.assertNotEqual(display, "none")  # clipped, so still in the accessibility tree
        self.assertEqual(self.missal["marks"], [FULL_CLAIM])

    def test_numbering_is_said_once_and_every_fact_stays_reachable(self) -> None:
        self.assertEqual(self.missal["editions"], [[
            False, "block", ["summary", "ul"], "About these texts",
            [EDITION, "Psalm 25:1-3 (Hebrew numbering): Ps 24:1-3 in this edition's Vulgate numbering",
             "Psalm 85:8 (Hebrew numbering): Ps 84:8 in this edition's Vulgate numbering"]]])
        lines = [line for _name, _ref, recast in RECASTS for line in (EDITION, recast)]
        self.assertEqual([[text, seen] for text, seen, _display in self.missal["numbering"]],
                         [[line, False] for line in lines] + [[OFFERED, True]])
        self.assertNotIn("none", [display for *_rest, display in self.missal["numbering"]])  # still spoken
        # Study repeats them at each passage and needs no summary.
        self.assertEqual(self.study["editions"], [])
        self.assertTrue(all(seen for _text, seen, _display in self.study["numbering"]))

    def test_only_our_own_not_approved_line_is_folded(self) -> None:
        self.assertEqual(self.missal["own"], [[OWN, False, "proper"]])
        self.assertEqual(self.missal["summary"], ["Our own wording, not approved for Mass"])
        # holy-see-twenty-year-term-rights-v1.toml asks for this one open at the point of use.
        self.assertEqual(self.missal["notice"], [[NOTICE, False, True]])
        # A notice a rightsholder requires is never folded.
        self.assertEqual(self.missal["grant"], [[GRANT, False, True]])

    def test_incipit_headings_hide_only_above_their_own_words(self) -> None:
        self.assertEqual(self.missal["headings"], [
            ["Te igitur, clementissime Paterxv", "repeats-text", False],
            ["Sanctus, Sanctus, Sanctus Dominusxv", "title", True],
            ["Oremus te rogamusxv", None, True],
            ["Hoc est enimxv", "repeats-text", False],
            ["The greetingxv", None, True],
        ])

    def test_typography_leaves_the_words_unchanged(self) -> None:
        self.assertEqual(self.missal["capitals"], ["E", "E BESEECH"])
        self.assertEqual(self.missal["crosses"], ["✠"])
        self.assertIn("TE igitur, clementíssime Pater, bene ✠ dicas.", self.missal["texts"])
        self.assertIn("WE BESEECH Thee, most clement Father.", self.missal["texts"])
        self.assertIn("HOC EST ENIM CORPUS MEUM.", self.missal["texts"])




class OrdinaryPlainWords(unittest.TestCase):
    def test_no_storage_word_reaches_a_reader(self) -> None:
        source = (BROWSER / "liturgy/day.js").read_text(encoding="utf-8")
        table = re.search(r"ABSENCE_KIND_PROSE = Object\.freeze\(\{(.*?)\}\)", source, re.DOTALL)
        self.assertIsNotNone(table)
        prose = dict(re.findall(r"'([\w-]+)': '([^']*)'", table.group(1)))
        for kind in ("outside-layer", "not-applicable", "no-exemplar", "model-gap", "rights-withheld",
                     "rights-unresolved", "witness-gap"):
            self.assertIn(kind, prose)
        for words in prose.values():
            self.assertNotRegex(words, r"layer|applicable|exemplar|model")
        # The raw kind is never printed, not even for one this table lacks.
        self.assertNotIn("kind.replace(/-/g, ' ')", source)

    def test_every_kind_the_ordinaries_record_has_reader_words(self) -> None:
        source = (BROWSER / "liturgy/day.js").read_text(encoding="utf-8")
        table = re.search(r"ABSENCE_KIND_PROSE = Object\.freeze\(\{(.*?)\}\)", source, re.DOTALL).group(1)
        held = ROOT / "src/web/data/structure/ordinary"
        books = sorted(held.glob("*.json"))
        if not books:
            self.skipTest("generated Ordinary data is not present")
        for book in books:
            for absence in json.loads(book.read_text(encoding="utf-8")).get("absences") or []:
                self.assertIn(f"'{absence['kind']}'", table, (book.name, absence["key"]))


if __name__ == "__main__":
    unittest.main()
