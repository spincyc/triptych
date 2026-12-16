import assert from 'node:assert/strict';
import test from 'node:test';
import M from '../../src/web/browser/catena/catena-model.js';

function chapter(prefix = 'structure/catena/text/') {
  const link = passage_id => ({ passage_id, coverage: 'whole', basis: 'Reviewed' });
  const source = id => ({ id, work_id: 'work.one', language: 'la',
    english_versions: ['english', 'another', 'ambiguous'].map(link) });
  const english = id => ({ id, work_id: 'work.one', language: 'en' });
  return M.chapterFragments({
    text_prefix: prefix,
    fragments: [source('first'), english('english'), source('second'),
      { ...english('another'), work_id: 'work.other' },
      english('ambiguous'), english('ambiguous'), source('repeat'), source('repeat')],
  });
}

test('bidirectional indexing keeps source order, rejects ambiguous targets and isolates results', () => {
  const rows = chapter();
  const [first, english, second, other, ambiguous] = rows;
  assert.deepEqual(M.englishVersions(first, rows).map(v => v.fragment), [english]);
  const versions = M.pairedVersions(english, rows);
  assert.deepEqual(versions.map(v => v.fragment), [first, second]);
  versions[0].fragment = other;
  versions.pop();
  assert.deepEqual(M.pairedVersions(english, rows).map(v => v.fragment), [first, second]);
  assert.deepEqual(M.pairedVersions(other, rows), []);
  assert.deepEqual(M.pairedVersions(ambiguous, rows), []);
});

test('partial or mixed chapter lists cannot read or alter the complete chapter index', () => {
  const rows = chapter();
  const [first, english, second] = rows;
  const other = chapter();
  assert.equal(M.pairedVersions(english, rows).length, 2);
  assert.deepEqual(M.pairedVersions(english, other), []);
  assert.deepEqual(M.englishVersions(first, other), []);
  const partial = [second, english, other[0]];
  assert.deepEqual(M.pairedVersions(english, partial).map(v => v.fragment), [second]);
  partial.push(first);
  assert.deepEqual(M.pairedVersions(english, partial).map(v => v.fragment), [second, first]);
  assert.deepEqual(M.pairedVersions(english, rows).map(v => v.fragment), [first, second]);
});

test('a chapter with a refused text prefix offers neither direction of a pair', () => {
  const refused = chapter('../outside/');
  assert.ok(refused[0].text_refused);
  assert.deepEqual(M.pairedVersions(refused[0], refused), []);
  assert.deepEqual(M.pairedVersions(refused[1], refused), []);
});

test('pack slices hold only the requested entry and preserve missing and refused states', () => {
  const text = M.packSlice({ one: { id: 'one', text: 'Words' }, two: { id: 'two' } }, 'one');
  const apparatus = M.packSlice({ one: { id: 'one', text: 'Ignored', basis: 'Reviewed' } }, 'one');
  assert.deepEqual(Object.keys(text), ['one']);
  const body = M.packedTextPayload('one', text, apparatus);
  assert.equal(body.text, 'Words');
  assert.equal(body.basis, 'Reviewed');
  assert.equal(M.packMissing(M.packSlice({}, 'one'), 'one'), true);
  for (const pack of [{ one: { id: 'other' } }, { get one() { throw new Error('accessor'); } }]) {
    const refused = M.packSlice(pack, 'one');
    assert.equal(M.packMissing(refused, 'one'), false);
    assert.equal(M.packedTextPayload('one', refused, apparatus).unreadable, true);
  }
});
