"""An identified historical witness keeps its full research in source Study."""
from __future__ import annotations

import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BROWSER_CORE = ROOT / "src/web/browser/shared/browser-core.js"

CONTRACT = r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = process.argv[2], code = process.argv[3], check = process.argv[4];
const { readProductJSON } = require(path.join(root, 'tools/tests/_product_data.cjs'));
const Payload = require(path.join(root, 'src/web/browser/liturgy/reader-proper-payload.js'));
const dom = require(path.join(root, 'scripts/lectern/dom.js'));
Object.assign(globalThis, {document: dom.document, window: globalThis,
  location: {search: '', hash: '', pathname: '/'},
  history: {replaceState() {}, pushState() {}}, addEventListener() {}});
vm.runInThisContext(fs.readFileSync(code, 'utf8'));
const T = globalThis.Triptych;
const witness = 'edition.gaspar-lefebvre.daily-missal-with-vespers.saint-andre-lohmann-1925';
const structure = readProductJSON(root, 'src/web/data/structure/propers/roman-1962.json');
const proper = (key, role) => structure.masses.find(m => m.key === key).propers.find(p => p.name === role);
const flat = node => dom.read(node).map(b => b.runs.map(r => r.text).join('')).join('\n');

if (check === 'read') {
  const owner = proper('easter-sunday', 'Collect');
  const selected = T.orationFor(owner, 'en', witness);
  assert.ok(selected.text && selected.caution.includes('"method_path"'));
  const node = T.renderProper(owner, {}, null, {orations: 'en', translationWitness: witness});
  const text = flat(node);
  assert.ok(text.includes(selected.text), 'the literal prayer remains readable');
  assert.ok(text.includes(selected.publicNote), 'the plain note of the book stands with the prayer');
  assert.equal(text.includes('whole OCR'), false);
  assert.equal(text.includes('whole-OCR'), false);
  assert.equal(text.includes('"method_path"'), false, 'routine research stays closed in Read');
}

if (check === 'study') {
  for (const [key, role] of [['easter-sunday', 'Collect'],
    ['comm-s-sabinae-martyris', 'Collect'], ['comm-s-sabinae-martyris', 'Secret']]) {
    const selected = T.orationFor(proper(key, role), 'en', witness);
    assert.ok(selected.text && selected.caution, key + ' ' + role + ' keeps its full caution in the data');
    const node = T.translationCredits(selected);
    assert.equal(node.querySelector('.translation-credit').textContent, 'Translation: ' + selected.publicLabel);
    assert.equal(node.querySelector('.translation-qualification').textContent, selected.publicNote);
  }
}

if (check === 'source_link') {
  const key = 'comm-s-marci-papae-confessoris';
  const packRel = 'src/web/data/structure/propers/mass-packs/roman-pre-1955/' + Payload.bucketName(key, Payload.DEFAULT_PACK_BUCKETS) + '.json.gz';
  let earlier;
  try { earlier = readProductJSON(root, packRel)[key]; }
  catch (_error) {
    earlier = readProductJSON(root, 'src/web/data/structure/propers/mass/roman-pre-1955/' + key + '.json');
  }
  const owner = earlier.mass.propers.find(row => row.name === 'Collect');
  const published = owner.published_english_source;
  assert.match(published.url, /#page=1729$/);
  for (const [orations, textDisplay] of [['en', 'selected'], ['en', 'latin-and-selected'], ['la', 'selected']]) {
    const node = T.renderProper(owner,
      {}, null, {orations, textDisplay, translationWitness: witness});
    const links = node.querySelectorAll('.published-prayer-link');
    assert.equal(links.length, orations === 'en' ? 1 : 0);
    if (!links.length) continue;
    const link = links[0];
    assert.equal(link.href, published.url);
    assert.equal(link.textContent, published.edition_label);
    assert.equal(link.dataset.publishedProper, owner.name);
    if (textDisplay === 'latin-and-selected') {
      assert.equal(link.parentNode.getAttribute('data-text-language'), 'en');
      assert.ok(flat(link.parentNode).includes(T.orationFor(owner, 'en', witness).text));
      const latin = node.querySelectorAll('.text-side').find(side => side.getAttribute('data-text-language') === 'la');
      assert.equal(latin.querySelector('.published-prayer-link'), null);
    } else {
      assert.equal(link.parentNode, node);
    }
  }
}

if (check === 'boundaries') {
  const selected = T.orationFor(proper('easter-sunday', 'Collect'), 'en', witness);
  const marked = {...selected, notice: 'Required acknowledgement control'};
  const node = T.translationCredits(marked);
  const notice = node.querySelector('.translation-notice');
  assert.equal(notice.textContent, marked.notice);
  assert.equal(notice.closest('details'), null, 'required notice remains outside the closed disclosure');
  assert.ok(flat(node).includes(marked.notice));
  const unknown = {source: 'edition.fixture.unclassified', caution: 'Unclassified caution control'};
  const unclassified = T.translationCredits(unknown);
  assert.equal(unclassified.querySelector('details'), null);
  assert.ok(flat(unclassified).includes(unknown.caution), 'generic fallback is unchanged');
}
"""


@unittest.skipUnless(shutil.which("node"), "node is required for the production DOM contract")
class LefebvreTranslationPresentationTests(unittest.TestCase):
    def check_contract(self, check: str) -> None:
        done = subprocess.run(
            [shutil.which("node"), "-", str(ROOT), str(BROWSER_CORE), check],
            input=CONTRACT, capture_output=True, text=True, cwd=ROOT, timeout=30,
        )
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_read_preserves_literal_prayer_and_closes_full_research(self) -> None:
        self.check_contract("read")

    def test_study_preserves_complete_easter_and_sabina_cautions(self) -> None:
        self.check_contract("study")

    def test_published_source_link_stays_with_its_selected_english_prayer(self) -> None:
        self.check_contract("source_link")

    def test_notices_unclassified_cautions_and_previous_witnesses_stay_visible(self) -> None:
        self.check_contract("boundaries")


if __name__ == "__main__":
    unittest.main()
