#!/usr/bin/env node
import { readProductJSON } from './_product_data.cjs';
/* Form-qualified discovery behavior against generated public indexes. */
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { resolve } from 'node:path';

const root = resolve(import.meta.dirname, '../..');
const require = createRequire(import.meta.url);
const search = require(resolve(root, 'src/web/browser/liturgy/proper-search.js'));
const load = async (id) => readProductJSON(root, `src/web/data/structure/propers/search/${id}.json`);
const roman = await load('roman-1962');
const post = await load('postconciliar');
const earlier = await load('roman-pre-1955');
const keys = (rows) => rows.map((item) => [item.row.key, item.row.form_id]);

assert.ok(keys(search.find(roman, 'First Sunday of Advent')).some(([key]) => key === 'advent-1'));
assert.ok(keys(search.find(roman, 'Spiritus Domini')).some(([key]) => key === 'pentecost'));
assert.ok(keys(search.find(roman, 'Wisdom 1:7')).some(([key]) => key === 'pentecost'));
assert.ok(keys(search.find(roman, 'Caswall')).some(([key]) => key === 'pentecost'));
assert.equal(search.normalized('Ætérna Œconomia'), 'aeterna oeconomia');
assert.deepEqual(keys(search.find(roman, '11-02 Requiem')).filter(([key]) =>
  key === 'commemoratione-omnium-fidelium-defunctorum'), [
  ['commemoratione-omnium-fidelium-defunctorum', 'first'],
  ['commemoratione-omnium-fidelium-defunctorum', 'second'],
  ['commemoratione-omnium-fidelium-defunctorum', 'third'],
]);
assert.deepEqual(search.find(roman, '2026-11-02'), []);
assert.equal(search.find(roman, '').length, 0);
assert.ok(keys(search.find(post, 'Transfiguration')).some(([key]) => key === 'transfiguration-lord'));
assert.ok(keys(search.find(earlier, 'First Sunday of Advent')).some(([key]) => key === 'advent-1'));
assert.notEqual(roman.calendar, earlier.calendar);

const pentecost = search.find(roman, 'Spiritus Domini')[0].row;
const extent = search.coverage(pentecost);
// The line speaks only of the Mass's own prayers, by language, and counts
// whatever is short of the whole; it never uses the index's field names.
for (const row of [...roman.rows, ...post.rows, ...earlier.rows]) {
  const said = search.coverage(row);
  assert.match(said, /^(?:Prayers in |Some prayers in |Its own prayers cannot be shown|Scripture only)/);
  assert.doesNotMatch(said, /non-Scripture|exact|target|unit|occurrence/i);
  for (const one of row.coverage.languages) {
    const name = { la: 'Latin', en: 'English', es: 'Spanish' }[one.lang];
    if (!name || !one.occurrences) continue;
    assert.equal(said.includes(name), one.available > 0, `${row.key} ${one.lang}`);
    if (one.available > 0 && one.available < one.occurrences)
      assert.ok(said.includes(`${name} (${one.available} of ${one.occurrences})`), said);
  }
}
assert.match(extent, /^Prayers in Latin/);
for (const [index, asked, key] of [
  [roman, 'Requiem', 'commemoratione-omnium-fidelium-defunctorum'],
  [roman, 'All Souls', 'commemoratione-omnium-fidelium-defunctorum'],
  [roman, 'Wedding', 'votive-spouses'], [earlier, 'marriage', 'votive-spouses'],
  [roman, 'funeral', 'requiem-burial'], [earlier, 'burial', 'requiem-burial'],
  [roman, 'dead', 'requiem-burial'], [roman, 'Holy Orders', 'prayers-ordination'],
  [roman, 'St Joseph', 's-ioseph-sponsi-beatae-mariae-virginis'],
  [post, 'St Joseph', 'saint-joseph-spouse-blessed-virgin-mary'],
  [roman, 'Little Flower', 's-teresiae-a-iesu-infante-virginis'],
  [post, 'Thérèse', 'saint-therese-child-jesus-virgin-doctor'],
  [roman, 'Rorate', 'advent-4'], [roman, 'Gaudete', 'advent-3'],
  [roman, 'Corpus Christi', 'corpus-christi'],
  [post, 'Requiem', 'commemoration-all-faithful-departed-all-souls'],
  [post, 'All Souls', 'commemoration-all-faithful-departed-all-souls'],
  [post, 'Rorate', 'advent-4'], [post, 'Gaudete', 'advent-3']]) {
  assert.ok(search.find(index, asked).slice(0, 3).some((hit) => hit.row.key === key), `${index.calendar}: ${asked}`);
}
assert.match(search.find(post, 'Corpus Christi')[0].row.name, /Body and Blood of Christ/);
// "Day of the Dead" and "dead" are one question; a word may stand in one entry only.
for (const index of [roman, post, earlier]) for (const name of index.names) for (const word of name.words) {
  assert.equal(search.named(index, word), name, `${index.calendar}: ${word}`);
}
// The Mass of another missal that a reader finds when changing the missal there.
const answer = (from, key, to) => {
  const { mass, notHere } = search.counterpart(from.rows.find((row) => row.key === key), from, to, to.rows);
  return mass ? mass.key : notHere;
};
assert.equal(answer(roman, 'nativitate-domini-octave', post), 'nativity');
assert.equal(answer(post, 'nativity', roman), 'nativitate-domini-octave');
assert.equal(answer(post, 'commemoration-all-faithful-departed-all-souls', roman), 'commemoratione-omnium-fidelium-defunctorum');
assert.equal(answer(roman, 'corpus-christi', post), 'corpus-christi');
assert.equal(answer(roman, 's-benedicti-abbatis', post), 'saint-benedict-abbot');
assert.equal(answer(roman, 'easter-3', post), null, 'Sundays after Easter are counted from another day');
assert.equal(answer(roman, 'missa-de-s-maria-in-sabbato-1', post), null);
assert.equal(answer(roman, 'votive-spouses', earlier), 'votive-spouses');
assert.match(answer(roman, 'votive-spouses', post), /^The present Missal’s wedding and funeral Masses are not here yet\.$/);
assert.doesNotMatch(extent, /complete Missal/i);
// Formulary-list presentation arrives with the data (roman-1962-propers.md
// § Reader list presentation): the after-Pentecost run ends at the Last
// Sunday, the resumed Sundays follow in their own group, and the
// Easter-dependent Sundays and the resumed Sundays each share one marked note.
const resumed = ['resumed-epiphany-3', 'resumed-epiphany-4', 'resumed-epiphany-5', 'resumed-epiphany-6'];
for (const index of [roman, earlier]) {
  const seasonal = index.rows.filter((row) => row.kind === 'seasonal');
  const order = seasonal.map((row) => row.key);
  assert.deepEqual(order.slice(order.indexOf('epiphany-2'), order.indexOf('septuagesima')), [
    'epiphany-2', 'epiphany-3', 'epiphany-4', 'epiphany-5', 'epiphany-6',
  ]);
  const last = order.indexOf('last-sunday-after-pentecost');
  assert.deepEqual(order.slice(last + 1, last + 5), resumed);
  const afterPentecost = seasonal.filter((row) => search.listSeason(row) === 'after-pentecost');
  assert.equal(afterPentecost.at(-1).key, 'last-sunday-after-pentecost');
  assert.ok(!afterPentecost.some((row) => row.key.startsWith('resumed-')));
  for (const key of resumed) {
    const row = seasonal.find((one) => one.key === key);
    assert.equal(row.season, 'after-pentecost');
    assert.equal(search.listSeason(row), 'resumed-sundays');
  }
  const notes = search.listNotes(seasonal);
  assert.deepEqual(notes.map((note) => note.mark), ['†', '‡']);
  assert.match(notes[0].text, /^These Sundays move with the date of Easter each year\./);
  assert.match(notes[1].text, /^A resumed Sunday is said only in a year with more than twenty-four Sundays after Pentecost/);
  assert.match(notes[1].text, /Introit, Gradual, Alleluia, Offertory and Communion of the Twenty-third Sunday after Pentecost/);
  assert.deepEqual(seasonal.filter((row) => search.listMark(row, notes) === '†').map((row) => row.key), [
    'epiphany-2', 'epiphany-3', 'epiphany-4', 'epiphany-5', 'epiphany-6',
    'last-sunday-after-pentecost',
  ]);
  assert.deepEqual(seasonal.filter((row) => search.listMark(row, notes) === '‡').map((row) => row.key), resumed);
}
assert.deepEqual(search.listNotes(post.rows), []);
assert.ok(post.rows.every((row) => row.listing === null));
console.log('proper search UI assertions passed');
