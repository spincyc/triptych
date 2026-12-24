'use strict';
// Every commemoration of the older Missal stands in the Mass of the day.
// Argument: a folder with the structure of the calendar, propers and rubrics.

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const zlib = require('node:zlib');
const root = path.resolve(__dirname, '../..');
const seating = require('../../src/web/browser/liturgy/ordinary-seating.js');
const adapters = require('../../src/web/browser/liturgy/reader-state-adapters.js');
const model = require('../../src/web/browser/liturgy/assembly-model.js');
const state = require('../../src/web/browser/liturgy/reader-state.js');
const edition = 'roman-pre-1955';
const SLOTS = ['Collect', 'Secret', 'Postcommunion'];

// The planner alone, on made-up owners.
const mass = (key, prayers) => ({key, sourcePaths: [], rows: Object.entries(prayers).map(([name, text], index) =>
  ({sourceIndex: index, proper: {name, text}}))});
const plan = (main, others, more = {}) => {
  const keys = others.map(one => one.key);
  return seating.orationPlan(main.rows, {
    active: true, calendar: edition, mainKey: more.mainKey || main.key, date: '2026-08-17', facts: {},
    owners: [main, ...others, ...(more.owners || [])],
    series: [main.key, ...keys].map((key, index) => ({source_key: key, of_name: key, position: index + 1,
      ...(more.private === key ? {private_only: 'private only'} : {})})),
    execution: {scope: 'dated-mass-of-office', occasion: 'commemorations-of-the-day', principal: main.key,
      commemorated: keys, slots: SLOTS, locus: 'a place', lessons: {locus: 'another place', prayer_name: 'Oratio'},
      ...(more.printed ? {printed: more.printed} : {})}
  });
};
const feast = mass('feast', {Collect: 'one', Secret: 'two', Postcommunion: 'three'});
const saint = mass('saint', {Collect: 'four', Secret: 'five', Postcommunion: 'six'});
const octave = mass('octave', {Collect: 'seven', Secret: 'eight', Postcommunion: 'nine'});
{
  const placed = plan(feast, [saint, octave], {private: 'saint'});
  assert.deepEqual(placed.map(one => [one.slot, one.sourceIndex]), SLOTS.map((slot, index) => [slot, index]));
  for (const {groups} of placed) {
    assert.deepEqual(groups.map(one => one.members[0].key), ['saint', 'octave']);
    assert.deepEqual(groups.map(one => one.position), [2, 3]);
    assert.deepEqual(groups.map(one => one.ending), ['not-said', 'said']);
    assert.deepEqual(groups.map(one => one.conclusion_final), [false, true]);
    assert.deepEqual(groups.map(one => one.private_only), ['private only', null]);
  }
}
// One prayer that is not held is named; the others stand.
{
  const placed = plan(feast, [mass('saint', {Collect: 'four', Postcommunion: 'six'}), octave]);
  const [secret] = placed.filter(one => one.slot === 'Secret');
  assert.deepEqual(secret.groups.map(one => one.absent), ['not-held', null]);
  assert.deepEqual(secret.groups[0].members, []);
  assert.equal(secret.groups[0].of_name, 'saint');
  assert(placed.filter(one => one.slot !== 'Secret').every(one => one.groups.every(group => !group.absent)));
}
// A prayer that was said already is not said again.
{
  const [collect] = plan(feast, [mass('saint', {Collect: 'One.', Secret: 'five', Postcommunion: 'six'})]);
  assert.deepEqual(collect.groups.map(one => one.absent), ['said-already']);
}
// A Mass that prints a commemoration's prayer itself has that one, once.
{
  const vigil = mass('vigil', {Collect: 'one', 'Collect (Saint)': 'own', Secret: 'two', Postcommunion: 'three'});
  const [collect, secret] = plan(vigil, [saint, octave], {printed: {saint: 'Saint'}});
  assert.deepEqual(collect.groups.map(one => [one.members[0].key, one.members[0].sourceIndex, one.members[0].saint]),
    [['vigil', 1, 'saint'], ['octave', 0, undefined]]);
  assert.deepEqual(collect.moved, [1]);
  assert.deepEqual([secret.groups[0].members[0].key, secret.moved], ['saint', undefined]);
}
// After several lessons the prayers follow the last one before the Epistle.
{
  const ember = {key: 'ember', sourcePaths: [], rows: ['Collect', 'Lesson', 'Oratio', 'Lesson', 'Oratio', 'Epistle', 'Secret',
    'Postcommunion', 'Oratio'].map((name, index) => ({sourceIndex: index, proper: {name, text: 'text ' + index}}))};
  assert.deepEqual(plan(ember, [saint]).map(one => one.sourceIndex), [4, 6, 7]);
}
// The Mass of a commemorated feria commemorates the feast; another Mass has none.
{
  const context = {mainKey: 'octave'};
  const placed = plan(feast, [saint, octave], context);
  assert.deepEqual(placed[0].groups.map(one => one.members[0].key), ['feast', 'saint']);
  assert.deepEqual(plan(feast, [saint], {mainKey: 'votive'}), []);
}

// The prayers of the season follow. Either of two may be said, one is free, and
// the prayer for the dead is taken from its own place in the daily Mass.
{
  const pope = mass('pope', {Collect: 'ten', Secret: 'eleven', Postcommunion: 'twelve'});
  const church = mass('church', {Collect: '13', Secret: '14', Postcommunion: '15'});
  const dead = mass('daily', {Collect: '16', 'Collect (All)': '17', Secret: '18', 'Secret (All)': '19',
    Postcommunion: '20', 'Postcommunion (All)': '21'});
  const units = [{kind: 'seasonal prayer', source_key: 'daily', prayer: 'All', of_name: 'the dead', locus: 'a'},
    {kind: 'seasonal prayer', source_key: 'church', of_name: 'the Church', locus: 'b', or: {source_key: 'pope', of_name: 'the Pope'}},
    {kind: 'seasonal prayer', free: true, of_name: 'a free prayer', locus: 'c'}];
  const placed = seating.orationPlan(feast.rows, {active: true, calendar: edition, mainKey: 'feast', date: '2026-07-06', facts: {},
    owners: [feast, pope, church, dead], series: [{source_key: 'feast', position: 1}, ...units.map((one, index) => ({...one, position: index + 2}))],
    execution: {scope: 'dated-mass-of-office', occasion: 'commemorations-of-the-day', principal: 'feast', commemorated: [],
      slots: SLOTS, locus: 'a place'}});
  for (const {groups} of placed) {
    assert.deepEqual(groups.map(one => [one.position, one.alternative]), [[2, false], [3, false], [3, true], [4, false]]);
    assert.deepEqual(groups.map(one => one.absent), [null, null, null, 'free']);
    assert.deepEqual(groups.map(one => one.kind), Array(4).fill('seasonal'));
    assert(groups[0].members[0].proper.name.endsWith(' (All)'));
  }
}

// The same through the calendar and the day reader.
const load = name => {
  let file = path.resolve(process.argv[2], 'structure', name);
  if (!fs.existsSync(file) && fs.existsSync(file + '.gz')) file += '.gz';
  let raw = fs.readFileSync(file);
  if (raw[0] === 0x1f && raw[1] === 0x8b) raw = zlib.gunzipSync(raw);
  return JSON.parse(raw.toString('utf8'));
};
const structure = load('propers/' + edition + '.json');
const rubrics = load('rubrics/' + edition + '.json');

// The prayers of the season, day by day, as the Scottish Directory of 1951 has them.
const seasonal = date => {
  const {orations} = model.derive({date, year: load('calendar/' + edition + '/' + date.slice(0, 4) + '.json'), rubrics}).options[0];
  const names = form => (orations[form] || []).filter(one => one.kind === 'seasonal prayer').map(one => one.of_name);
  assert.deepEqual(names('sung_non_conventual'), names('low_mass'));
  return names('low_mass').map(name => name.split(',')[0].replace(/^(?:The|A|For the) /, '')).join('; ');
};
for (const [date, expected] of [
  ['1951-01-03', 'Our Lady; Church'], ['1951-01-05', 'Our Lady'], ['1951-01-08', ''], ['1951-01-11', 'Our Lady'],
  ['1951-02-03', 'Holy Spirit'], ['1951-02-07', ''], ['1951-02-14', 'prayers of the Saints'],
  ['1951-02-13', 'prayers of the Saints; living and the dead'], ['1951-03-13', 'Church'], ['1951-03-18', ''],
  ['1951-03-28', ''], ['1951-04-01', ''], ['1951-04-06', 'Our Lady; Church'], ['1951-04-07', 'Holy Spirit; Church'],
  ['1951-05-06', ''], ['1951-05-12', ''], ['1951-05-21', 'prayers of the Saints; prayer of the priest\'s choice'],
  ['1951-05-22', 'prayers of the Saints; faithful departed; prayer of the priest\'s choice'], ['1951-06-03', ''],
  ['1951-08-18', 'Holy Spirit'], ['1951-08-22', ''], ['1951-10-30', 'prayers of the Saints; prayer of the priest\'s choice'],
  ['1951-10-31', 'Holy Spirit; Church'], ['1951-12-17', 'Our Lady; faithful departed; Church'], ['1951-12-24', '']
]) assert.equal(seasonal(date), expected, date);
const read = (date, key, form) => {
  const derived = model.derive({date, year: load('calendar/' + edition + '/' + date.slice(0, 4) + '.json'), rubrics});
  return adapters.adaptDay({derived, structure, rubrics, request: {
    schema: state.STATE_SCHEMA, entrance: 'day', edition: {id: edition}, calendar: {id: edition},
    civilDate: date, requestedMode: 'read', selectedReadableFormulary: {id: key}, ...(form ? {form} : {}),
    bible: {id: 'douay-rheims', numbering: 'vulgate'}, languages: {orations: 'en'},
    options: {ordinary: false, legitimate: {}}, apparatus: {why: false, rubrics: true},
    coverage: [], unresolvedChoices: [], sourceHooks: []
  }});
};
const placed = (date, key, form) => {
  const events = read(date, key, form).events.filter(event => event.orationGroups);
  if (!events.length) return null;
  assert.deepEqual(events.map(event => event.orationGroups[0].slot), SLOTS);
  const owners = events.map(event => event.orationGroups.map(group => {
    assert.equal(group.members.length, 1, date + ' ' + group.of_name);
    return group.members[0].id.split('/')[2] + (group.private_only ? ' (private)' : '');
  }).join());
  assert.equal(new Set(owners).size, 1);
  return owners[0];
};
for (const [date, key, expected, form] of [
  // Sunday; a double; a day within a common octave.
  ['2026-06-28', 'pentecost-5', 's-irenaei-episcopi-martyris,within-octave-saint-john-baptist'],
  ['1951-08-17', 's-hyacinthi-confessoris', 'within-octave-assumption,octave-day-saint-lawrence'],
  // Feria before vigil; feria before a simple feast.
  ['2026-12-07', 's-ambrosii-episcopi-confessoris-ecclesiae-doctoris', 'advent-2,vigil-immaculate-conception'],
  ['2026-03-04', 's-casimiri-confessoris', 'lent-2-wednesday,comm-s-lucii-i-papae-martyris'],
  // The priest takes the Mass of the feria.
  ['2026-03-04', 'lent-2-wednesday', 's-casimiri-confessoris,comm-s-lucii-i-papae-martyris'],
  ['2026-09-19', 'september-ember-saturday', 'ss-ianuarii-episcopi-sociorum-martyrum,vigil-saint-matthew', 'longer'],
  // Second-class double: a simple feast at private Masses only, and no octave.
  ['1951-08-22', 'immaculati-cordis-beatae-mariae-virginis', 'comm-ss-timothei-sociorum-martyrum (private)'],
  ['2026-10-07', 'beatae-mariae-virginis-a-rosario',
    'comm-s-marci-papae-confessoris (private),comm-ss-sergii-bacchi-marcelli-apuleii (private)'],
  // This Vigil prints the prayers of Telesphorus and of Our Lady itself.
  ['2026-01-05', 'vigil-epiphany', 'vigil-epiphany,vigil-epiphany'],
  ['1951-11-02', 'commemoratione-omnium-fidelium-defunctorum', null],
  ['2027-03-26', 'good-friday', null]
]) assert.equal(placed(date, key, form), expected, date + ' ' + key);
assert(!read('2026-01-05', 'vigil-epiphany').events.some(event => /\((?:S\. Telesphori|De S\. Maria)\)$/.test(event.editionSlotLabel)));

// The page says the saint's name where the book prints N., and what is missing.
const dom = require(root + '/scripts/lectern/dom.js');
Object.assign(globalThis, {document: dom.document, window: globalThis, location: {search: '', hash: '', pathname: '/'},
  history: {replaceState() {}, pushState() {}}, addEventListener() {}});
vm.runInThisContext(fs.readFileSync(root + '/src/web/browser/shared/browser-core.js', 'utf8'));
const prayer = text => ({name: 'Collect', kind: 'composed', translations: [{lang: 'en', text}]});
const draw = (titles, text, group = {}) => {
  const held = {key: 'owner', titles, propers: [prayer(text)]};
  const first = {key: 'main', propers: [prayer('First prayer.')]};
  return globalThis.Triptych.renderProper(first.propers[0], {}, null, {orations: 'en',
    eventId: 'proper/' + edition + '/main/001', structure: {calendar: edition, masses: [first, held]},
    orationGroups: [{kind: 'commemoration', count: 1, position: 2, conclusion_group: 2, conclusion_final: true, ending: 'said',
      slot: 'Collect', of_name: 'owner', private_only: null, absent: null,
      execution: {state: 'source-wording', unresolved: [], basis: 'a place'},
      members: [{id: 'proper/' + edition + '/owner/001', of_name: 'owner',
        sourceHooks: [{kind: 'proper-structure', id: edition + '/owner/001'}],
        selected: {language: 'en', availability: 'held'}}], ...group}]});
};
for (const [title, text, words, left] of [
  ['Saint Giles, Abbot', 'blessed N., pray', 'blessed Giles, pray', false],
  ['Saint Peter of Alexandria, Bishop, Martyr', 'blessed N. Thy Martyr', 'blessed Peter Thy Martyr', false],
  ['The Vigil of Saint Bartholomew, Apostle', 'blessed N. Thine', 'blessed Bartholomew Thine', false],
  ['Saints Soter and Caius, Popes, Martyrs', 'blessed N. and N. (Thy', 'blessed Soter and Caius (Thy', false],
  ['Saints Sixtus, Felicissimus, and Agapitus, Martyrs', 'holy N. and N., save', 'holy Sixtus, Felicissimus and Agapitus, save', false],
  ['Saint Eustace and Companions, Martyrs', 'holy N. and N., save', 'holy N. and N., save', true],
  ['Saint Urban I, Pope, Martyr', 'holy N. and N., save', 'holy N. and N., save', true]
]) {
  const drawn = draw({en: title}, text);
  assert(drawn.textContent.includes(words), title);
  assert.equal(drawn.textContent.includes('In place of N. the name of the saint is said.'), left, title);
}
assert.match(draw({en: 'Saint Giles, Abbot'}, 'x', {members: [], absent: 'not-held'}).textContent,
  /This edition does not hold this prayer yet/);
assert.match(draw({en: 'Saint Giles, Abbot'}, 'x', {private_only: 'At a private Mass only.'}).textContent, /At a private Mass only/);
