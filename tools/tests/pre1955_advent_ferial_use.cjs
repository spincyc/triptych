'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const adapters = require('../../src/web/browser/liturgy/reader-state-adapters.js');
const model = require('../../src/web/browser/liturgy/assembly-model.js');
const state = require('../../src/web/browser/liturgy/reader-state.js');
const edition = 'roman-pre-1955';
const data = name => {
  let file = path.join(process.argv[2], 'structure', name);
  if (!fs.existsSync(file) && file.endsWith('.json') && fs.existsSync(file + '.gz')) file += '.gz';
  let raw = fs.readFileSync(file);
  if (raw.length >= 2 && raw[0] === 0x1f && raw[1] === 0x8b) raw = zlib.gunzipSync(raw);
  return JSON.parse(raw.toString('utf8'));
};
const structure = data('propers/' + edition + '.json');
const rubrics = data('rubrics/' + edition + '.json');

function request(key, date) {
  const request = {
    schema: state.STATE_SCHEMA, entrance: date ? 'day' : 'propers', edition: {id: edition},
    civilDate: date, requestedMode: 'read', bible: {id: 'douay-rheims', numbering: 'vulgate'},
    languages: {orations: 'en'}, options: {ordinary: false, legitimate: {}},
    coverage: [], unresolvedChoices: [], sourceHooks: []
  };
  if (date) {
    request.calendar = {id: edition};
    request.apparatus = {why: false, rubrics: true};
    request.selectedReadableFormulary = {id: key};
  } else {
    request.formulary = {id: key, type: structure.masses.find(mass => mass.key === key).kind};
  }
  return request;
}

function day(date, key) {
  const year = data('calendar/' + edition + '/' + date.slice(0, 4) + '.json');
  const derived = model.derive({date, year, rubrics});
  return adapters.adaptDay({request: request(key, date), derived, structure, rubrics});
}

function check(key, result, status) {
  assert(result.events.some(event => event.editionSlotLabel === 'Gradual'));
  assert.equal(result.events.filter(event => event.editionSlotLabel === 'Alleluia').length,
    status === 'present' ? 1 : 0);
  const condition = 'proper-condition/' + edition + '/' + key + '/main/' + key + '-alleluia-use';
  assert.equal(result.unresolvedChoices.filter(choice => choice.id === condition).length,
    status === 'unknown' ? 1 : 0);
}

// Weekdays that no vigil, feast or octave day takes.
for (const [key, sunday, feria] of [
  ['advent-1', '2027-11-28', '2027-12-01'],
  ['advent-2', '2027-12-05', '2033-12-05'],
  ['advent-3', '2027-12-12', '2030-12-17'],
  ['advent-4', '2027-12-19', '2027-12-22']
]) {
  check(key, day(sunday, key), 'present');
  check(key, day(feria, key), 'omitted');
  check(key, adapters.adaptPropers({request: request(key, null), structure}), 'unknown');
}
check('advent-2', day('2030-12-08', 'advent-2'), 'unknown');
check('advent-4', day('2028-12-24', 'advent-4'), 'unknown');
for (const [date, key] of [
  ['2027-12-15', 'advent-3'], ['2027-12-17', 'advent-3'], ['2027-12-18', 'advent-3'],
  ['2027-12-24', 'advent-4']
]) {
  assert.throws(() => day(date, key), /not held on this Day branch/);
}

const ordinary = data('ordinary/' + edition + '.json');
const vigil = 'vigil-nativity-lord';
const creedElements = ['credo-heading', 'credo-in-unum-deum', 'et-in-unum-dominum', 'et-in-spiritum-sanctum'];
function includesOrdinary(result, key) {
  return result.events.some(event => event.id === 'ordinary-element/' + key);
}
for (let yearNumber = 2027; yearNumber <= 2036; yearNumber++) {
  const date = yearNumber + '-12-24';
  const year = data('calendar/' + edition + '/' + yearNumber + '.json');
  const derived = model.derive({date, year, rubrics});
  const branch = derived.options[0];
  const sunday = yearNumber === 2028 || yearNumber === 2034;
  assert.equal(branch.winner.key, vigil);
  assert.equal(branch.readable.find(one => one.key === 'advent-4')?.state, sunday ? 'commemorated' : undefined);
  for (const form of ['low_mass', 'sung_non_conventual']) {
    assert.deepEqual(branch.orations[form].map(one => one.source_key), sunday ? [vigil, 'advent-4'] : [vigil]);
  }
  const wanted = request(vigil, date);
  wanted.requestedMode = 'missal';
  wanted.options.ordinary = true;
  wanted.languages.ordinary = 'en';
  const result = adapters.adaptDay({request: wanted, derived, structure, rubrics, ordinary});
  const events = result.events;
  for (const element of creedElements) assert.equal(includesOrdinary(result, 'oblatio/' + element), sunday);
  assert.equal(includesOrdinary(result, 'praefatio/praefatio-de-ss-trinitate'), sunday);
  assert.equal(includesOrdinary(result, 'praefatio/praefatio-communis'), !sunday);
  assert.equal(includesOrdinary(result, 'praefatio/praefatio-diei'), false);
  assert.equal(events.some(e => e.editionSlotLabel === 'Alleluia'), sunday);
  assert(events.some(e => e.editionSlotLabel === 'Gradual'));
  assert.equal(events.filter(e => e.editionSlotLabel === 'Gospel').length, 1);
  assert(events.some(e => e.id === 'proper/' + edition + '/' + vigil + '/006'));
  assert(events.some(e => e.id === 'ordinary-element/conclusio/in-principio-erat-verbum'));
  assert(!result.unresolvedChoices.some(choice => choice.id.includes('nativity-vigil-alleluia-use')));
  const groups = events.filter(e => e.orationGroups);
  assert.deepEqual(groups.map(e => e.editionSlotLabel), sunday ? ['Collect', 'Secret', 'Postcommunion'] : []);
  for (const [index, event] of groups.entries()) {
    const [group] = event.orationGroups;
    assert.equal(group.kind, 'commemoration');
    assert.equal(group.members.length, 1);
    const prayer = group.members[0];
    assert.equal(prayer.id, 'proper/' + edition + '/advent-4/' + ['002', '008', '010'][index]);
    assert.equal(prayer.selected.availability, 'held');
    assert(prayer.selected.text.length > 20);
  }
}
const standaloneVigil = adapters.adaptPropers({request: request(vigil, null), structure});
assert(standaloneVigil.unresolvedChoices.some(choice => choice.id.endsWith('/nativity-vigil-alleluia-use')));
assert(!standaloneVigil.events.some(event => event.editionSlotLabel === 'Alleluia'));

const undatedRequest = request(vigil, null);
undatedRequest.requestedMode = 'missal';
undatedRequest.options.ordinary = true;
undatedRequest.languages.ordinary = 'en';
const undated = adapters.adaptPropers({request: undatedRequest, structure, ordinary});
const date = '2028-12-24';
const year = data('calendar/' + edition + '/2028.json');
const otherOffice = model.derive({date, year, rubrics});
otherOffice.options[0].winner.nature = 'feast';
const wrongRequest = request(vigil, date);
wrongRequest.requestedMode = 'missal';
wrongRequest.options.ordinary = true;
wrongRequest.languages.ordinary = 'en';
const wrong = adapters.adaptDay({request: wrongRequest, derived: otherOffice, structure, rubrics, ordinary});
for (const unresolved of [undated, wrong]) {
  assert.equal(unresolved.properAppointmentUsage, null);
  assert(includesOrdinary(unresolved, 'praefatio/praefatio-diei'));
  assert(!includesOrdinary(unresolved, 'praefatio/praefatio-communis'));
  assert(!includesOrdinary(unresolved, 'praefatio/praefatio-de-ss-trinitate'));
  // Without a date only the heading stands, with the note that the day decides.
  for (const element of creedElements) {
    assert.equal(includesOrdinary(unresolved, 'oblatio/' + element),
      unresolved === undated && element === 'credo-heading', element);
  }
}

// The private Mass of the Rosary commemorates Mark and the four martyrs,
// following the Sunday when one occurs. Each prayer belongs to its own source.
const rosary = 'beatae-mariae-virginis-a-rosario';
const mark = 'comm-s-marci-papae-confessoris', martyrs = 'comm-ss-sergii-bacchi-marcelli-apuleii';
for (let year = 2027; year <= 2036; year++) {
  const date = year + '-10-07';
  const expected = year === 2029 ? ['pentecost-20', mark, martyrs] :
    year === 2035 ? ['pentecost-21', mark, martyrs] : [mark, martyrs];
  const events = day(date, rosary).events.filter(event => event.orationGroups);
  assert.deepEqual(events.map(event => event.editionSlotLabel), ['Collect', 'Secret', 'Postcommunion']);
  for (const event of events) {
    assert.deepEqual(event.orationGroups.map(group => group.members[0].id.split('/')[2]), expected);
    const appointedMark = event.orationGroups.find(group => group.members[0].id.split('/')[2] === mark).members[0];
    assert.equal(appointedMark.selected.availability, 'held');
    // The Common of Popes, which the decree of 1942 gave every holy Pope.
    assert.match(appointedMark.selected.text, /O eternal Shepherd|In Thy loving kindness|Since Thy Church has been nourished/);
  }
}
const changedRosary = model.derive({date: '2028-10-07', year, rubrics});
changedRosary.options[0].orations.low_mass.reverse();
assert.throws(() => adapters.adaptDay({request: request(rosary, '2028-10-07'), derived: changedRosary,
  structure, rubrics}), /ordered main-form series/);
