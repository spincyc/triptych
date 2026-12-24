'use strict';

// Run against calendar-days, calendar-rubrics and mass-propers from the same source state.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const adapters = require('../../src/web/browser/liturgy/reader-state-adapters.js');
const model = require('../../src/web/browser/liturgy/assembly-model.js');
const state = require('../../src/web/browser/liturgy/reader-state.js');
const calendar = 'roman-pre-1955';
const data = name => {
  let file = path.resolve(process.argv[2], 'structure', name);
  if (!fs.existsSync(file) && file.endsWith('.json') && fs.existsSync(file + '.gz')) file += '.gz';
  let raw = fs.readFileSync(file);
  if (raw.length >= 2 && raw[0] === 0x1f && raw[1] === 0x8b) raw = zlib.gunzipSync(raw);
  return JSON.parse(raw.toString('utf8'));
};
const structure = data('propers/' + calendar + '.json');
const rubrics = data('rubrics/' + calendar + '.json');
const leo = 's-leonis-i-papae-confessoris-ecclesiae';

function check(key, date, expected, gradual) {
  const request = {
    schema: state.STATE_SCHEMA, entrance: date ? 'day' : 'propers', edition: {id: calendar},
    civilDate: date, requestedMode: 'read', bible: {id: 'douay-rheims', numbering: 'vulgate'},
    languages: {orations: 'en'}, options: {ordinary: false, legitimate: {}},
    coverage: [], unresolvedChoices: [], sourceHooks: []
  };
  let result;
  if (date) {
    const year = data('calendar/' + calendar + '/' + date.slice(0, 4) + '.json');
    assert(year.days[date].some(mass => mass.key === key), key + ' on ' + date);
    request.calendar = {id: calendar};
    request.apparatus = {why: false, rubrics: true};
    request.selectedReadableFormulary = {id: key};
    result = adapters.adaptDay({request, derived: model.derive({date, year, rubrics}), structure, rubrics});
  } else {
    request.formulary = {id: key, type: structure.masses.find(mass => mass.key === key).kind};
    result = adapters.adaptPropers({request, structure});
  }
  const choice = result.events.find(event => event.kind === 'proper-choice' && event.group.endsWith('post-epistle'));
  assert(choice, key + ' ' + date);
  assert.equal(choice.selection.state, expected ? 'selected' : 'required');
  if (!expected) assert(result.unresolvedChoices.some(item => item.id === choice.id));
  if (expected) assert.equal(choice.selection.option, expected);
  assert.equal(result.events.some(event => event.editionSlotLabel === 'Gradual'), gradual);
}

check('s-hilarii-episcopi-confessoris-ecclesiae-doctoris', '2027-01-14', 'regular', true);
check(leo, '2028-04-11', 'tract', true);
check(leo, '2027-04-11', 'paschal', false);
check(leo, '2031-04-11', null, false);
check(leo, '2036-04-11', null, false);
check(leo, null, null, false);
// A saint's own rule follows the season of the actual day, not the usual one.
check('s-bonifatii-episcopi-martyris', '2026-06-05', 'outside-paschal', true);
check('s-bonifatii-episcopi-martyris', '2030-06-05', 'paschal', false);
check('s-polycarpi-episcopi-martyris', '2026-01-26', 'regular', true);
check('s-polycarpi-episcopi-martyris', '2035-01-26', 'tract', true);

// The preceding rite is reachable from that Sunday's Mass, without a second Mass candidate.
const palm = structure.masses.find(mass => mass.key === 'palm-sunday');
const blessing = structure.masses.find(mass => mass.key === palm.preceding_service.mass);
assert.equal(blessing.ordinary_frame.applicability, 'none');
assert.deepEqual(blessing.propers.filter(row => row.source === 'scripture').map(row => row.name), ['Lesson', 'Gospel']);
assert.equal(blessing.propers[0].name, 'Antiphon');
assert.equal(blessing.propers.at(-1).name, 'Responsory at the Entry');
for (let year = 2027; year <= 2036; year += 1) {
  const days = Object.values(data('calendar/' + calendar + '/' + year + '.json').days);
  assert.equal(days.filter(rows => rows.some(row => row.key === palm.key)).length, 1);
  assert.equal(days.filter(rows => rows.some(row => row.key === blessing.key)).length, 0);
}
