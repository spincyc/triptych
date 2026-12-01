'use strict';

const assert = require('node:assert/strict');
const path = require('node:path');
const adapters = require('../../src/web/browser/liturgy/reader-state-adapters.js');
const model = require('../../src/web/browser/liturgy/assembly-model.js');
const state = require('../../src/web/browser/liturgy/reader-state.js');
const edition = 'roman-pre-1955';
const data = name => require(path.join(process.argv[2], 'structure', name));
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
    request.formulary = {id: key, type: 'seasonal'};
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

for (const [key, sunday, feria] of [
  ['advent-1', '2027-11-28', '2027-11-29'],
  ['advent-2', '2027-12-05', '2027-12-09'],
  ['advent-3', '2027-12-12', '2027-12-14'],
  ['advent-4', '2027-12-19', '2027-12-20']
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
