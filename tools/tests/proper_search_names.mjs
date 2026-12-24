#!/usr/bin/env node
/* Everyday names, plain result lines and the seasonal index, without product data. */
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { resolve } from 'node:path';

const root = resolve(import.meta.dirname, '../..');
const require = createRequire(import.meta.url);
const search = require(resolve(root, 'src/web/browser/liturgy/proper-search.js'));
const lang = (code, available, occurrences) => ({ lang: code, available, occurrences });
const row = (key, name, more = {}) => ({ key, name, kind: 'sanctoral', season: null, fixed_date: null,
  form_id: 'main', form_name: null, incipits: [], citations: [], witnesses: [],
  coverage: { languages: [] }, listing: null, ...more });
const rows = [
  row('souls', 'In Commemoratione Omnium Fidelium Defunctorum', { fixed_date: '11-02',
    incipits: [{ slot: 'Introit', cycle: null, text: 'Requiem aeternam dona eis' }] }),
  row('departed', 'The Commemoration of All the Faithful Departed', { fixed_date: '11-02' }),
  row('advent-4', 'Fourth Sunday of Advent', { kind: 'seasonal', season: 'advent' }),
  row('body', 'The Most Holy Body and Blood of Christ', { kind: 'seasonal', season: 'solemnities-of-the-lord' }),
  row('ioseph', 'S. Ioseph, Sponsi Beatae Mariae Virginis', { fixed_date: '03-19' }),
  row('lucae', 'S. Lucae Evangelistae', { fixed_date: '10-18' }),
  row('gospel', 'A Mass read from Luke', { kind: 'common', citations: [{ slot: 'Gospel', cycle: null, ref: 'Luke 10:1-9' }] }),
  row('witness', 'S. Hilarii', { fixed_date: '01-14', witnesses: [{ id: 'made-2026-11-14', label: 'Caswall', lang: 'en' }] }),
];
const absent = 'The weddings are not here yet.';
const names = [
  { words: ['requiem', 'All Souls'], masses: ['souls', 'departed'], not_here: null },
  { words: ['Rorate'], masses: ['advent-4'], not_here: null },
  { words: ['Corpus Christi'], masses: ['body'], not_here: null },
  { words: ['St Joseph', 'foster father'], masses: ['ioseph'], not_here: null },
  { words: ['wedding', 'pro sponsis'], masses: [], not_here: absent },
];
const index = { rows, names };
const found = (query) => search.find(index, query).map((hit) => hit.row.key);

for (const name of ['Requiem', 'Requiem Mass', 'All Souls', 'all souls’ day', '2 November', 'November 2'])
  assert.deepEqual(found(name), ['souls', 'departed'], name);
assert.deepEqual(found('a foster father’s Mass'), ['ioseph'], 'a name inside a longer question');
for (const asked of ['wedding', 'Weddings', 'the Wedding Mass', 'wedding readings', 'Missa pro sponsis']) {
  assert.deepEqual(found(asked), [], asked);
  assert.equal(search.notHere(index, asked), absent, asked);
}
assert.equal(search.notHere(index, 'All Souls'), null);
assert.equal(search.notHere(index, 'nonsense'), null);
assert.deepEqual(search.find({ rows }, 'Rorate'), [], 'an index without names still answers');
assert.deepEqual(found('Rorate'), ['advent-4']);
assert.deepEqual(found('Corpus Christi'), ['body']);
assert.deepEqual(found('Saint Joseph'), ['ioseph']);
assert.deepEqual(found('St Luke'), ['lucae'], 'a saint is asked for, not a Gospel');
assert.deepEqual(found('Luke 10'), ['gospel'], 'a passage is asked for, not the saint of 18 October');
assert.ok(found('the').includes('departed'), 'a lone small word is still a query');
assert.deepEqual(found('2026-11-14'), [], 'a machine id never answers a civil date');
assert.deepEqual(found('2026-11-02'), []);
assert.equal(rows[0].name, 'In Commemoratione Omnium Fidelium Defunctorum', 'no Mass is renamed');

assert.equal(search.occasion(rows[0]), '2 November');
assert.equal(search.occasion(rows[2]), 'Advent');
assert.equal(search.occasion(rows[6]), 'Common');
const said = (...languages) => search.coverage({ coverage: { languages } });
assert.equal(said(lang('la', 9, 9), lang('en', 9, 9)), 'Prayers in Latin and English.');
assert.equal(said(lang('la', 9, 9), lang('en', 2, 9)), 'Prayers in Latin; some in English (2 of 9).');
assert.equal(said(lang('la', 1, 4), lang('en', 1, 4)), 'Some prayers in Latin (1 of 4) and English (1 of 4).');
assert.equal(said(lang('la', 0, 4)), 'Its own prayers cannot be shown here yet; its Scripture can.');
assert.equal(said(), 'Scripture only: every text comes from the Bible you choose.');

// Structure rows name the day `date`; every Mass stands in exactly one group.
const masses = [
  { key: 'a', name: 'First Sunday of Advent', kind: 'seasonal', season: 'advent' },
  { key: 'n', name: 'In Nativitate Domini', kind: 'christological', season: null, date: '12-25' },
  { key: 'e', name: 'Easter Sunday', kind: 'seasonal', season: 'paschaltide' },
  { key: 'r', name: 'Resumed', kind: 'seasonal', season: 'after-pentecost', listing: { season: 'resumed-sundays' } },
  { key: 's2', name: 'Second', kind: 'sanctoral', season: null, date: '03-19' },
  { key: 's1', name: 'First', kind: 'sanctoral', season: null, date: '03-07' },
  { key: 'c', name: 'Commune Virginum', kind: 'common', season: null },
  { key: 'v', name: 'A votive Mass', kind: 'votive', season: null },
  { key: 'q', name: 'In die obitus', kind: 'requiem', season: null },
  { key: 'o', name: 'Pro pace', kind: 'occasional-prayers', season: null },
  { key: 'w', name: 'Orations', kind: 'weekday-orations', season: 'ordinary-time' },
];
const groups = search.seasonalIndex(masses);
assert.deepEqual(groups.map((group) => group.id),
  ['advent', 'christmas', 'easter', 'after-pentecost', 'ordinary-time', 'saints', 'commons', 'other']);
const held = (id) => groups.find((group) => group.id === id).sections
  .map((section) => [section.label, section.entries.map((mass) => mass.key)]);
assert.deepEqual(held('saints'), [['March', ['s1', 's2']], ['December', ['n']]]);
assert.deepEqual(held('christmas'), [[null, ['n']]], 'Christmas also points to the dated feast');
assert.equal(groups.find((group) => group.id === 'other').label, 'Wedding, funeral and votive Masses');
assert.deepEqual(held('other'), [
  ['Masses for the dead', ['q']], ['Votive Masses', ['v']], ['Occasional prayers', ['o']],
]);
assert.equal(search.chosenLabel('votive', [{ key: 'votive-spouses', name: 'Missa votiva pro sponsis' }]),
  'Wedding and votive Masses', 'weddings are named only where a wedding Mass is');
for (const mass of masses) {
  assert.ok(groups.some((group) => group.sections.some((section) => section.entries.includes(mass))), mass.key);
}
// Another missal's Mass: by key, by everyday name, or by one title of one rank.
const mass = (key, en) => ({ key, name: en, titles: { en } });
const older = [mass('easter-2', 'Second Sunday after Easter'), mass('lent-1', 'First Sunday of Lent')];
const newer = [mass('easter-2', 'Second Sunday of Easter'), mass('lent-1', 'First Sunday of Lent'),
  mass('burial-new', 'Burial'), mass('mark-new', 'Saint Mark, Evangelist'),
  mass('dominic-new', 'Saint Dominic, Priest'), mass('boniface-new', 'Saint Boniface, Bishop and Martyr')];
const heldNames = [{ words: ['funeral'], masses: ['burial'], not_here: null }, { words: ['wedding'], masses: ['spouses'], not_here: null }];
const answered = [{ words: ['funeral'], masses: ['burial-new'], not_here: null }, { words: ['wedding'], masses: [], not_here: absent }];
const other = (one) => {
  const { mass: found, notHere } = search.counterpart(one, { names: heldNames }, { names: answered }, newer);
  return found ? found.key : notHere;
};
assert.equal(other(older[1]), 'lent-1');
assert.equal(other(older[0]), null, 'the second Sunday after Easter is not the Second Sunday of Easter');
assert.equal(other(mass('burial', 'Mass on the Day of the Burial')), 'burial-new');
assert.equal(other(mass('spouses', 'Mass for Bride and Bridegroom')), absent);
assert.equal(other(mass('dominici', 'Saint Dominic, Confessor')), 'dominic-new');
assert.equal(other(mass('marci', 'Saint Mark, Pope, Confessor')), null, 'a namesake of another rank');
assert.equal(other(mass('bonifatii', 'Saint Boniface, Martyr')), null, 'the martyr of 14 May is not the bishop');
assert.equal(other(mass('bonifatii-ep', 'Saint Boniface, Bishop and Martyr')), 'boniface-new');
console.log('proper search name assertions passed');
