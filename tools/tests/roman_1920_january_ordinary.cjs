'use strict';

const assert = require('node:assert/strict');
const path = require('node:path');
const adapters = require('../../src/web/browser/liturgy/reader-state-adapters.js');
const model = require('../../src/web/browser/liturgy/assembly-model.js');
const state = require('../../src/web/browser/liturgy/reader-state.js');
const edition = 'roman-pre-1955';
const load = name => require(path.resolve(process.argv[2], 'structure', name));
const structure = load('propers/' + edition + '.json');
const rubrics = load('rubrics/' + edition + '.json');
const ordinary = load('ordinary/' + edition + '.json');
const formularies = ['octave-saint-stephen', 'octave-saint-john', 'octave-holy-innocents', 'vigil-epiphany'];
const seen = new Set();

for (let yearNumber = 2027; yearNumber <= 2036; yearNumber++) {
  const year = load('calendar/' + edition + '/' + yearNumber + '.json');
  for (const [index, key] of formularies.entries()) {
    const date = yearNumber + '-01-0' + (index + 2);
    const derived = model.derive({date, year, rubrics});
    if (derived.options[0].winner.key !== key) continue;
    const request = {
      schema: state.STATE_SCHEMA, entrance: 'day', edition: {id: edition}, calendar: {id: edition},
      civilDate: date, requestedMode: 'missal', selectedReadableFormulary: {id: key},
      bible: {id: 'douay-rheims', numbering: 'vulgate'}, languages: {orations: 'en', ordinary: 'en'},
      options: {ordinary: true, legitimate: {}}, apparatus: {why: false, rubrics: true},
      coverage: [], unresolvedChoices: [], sourceHooks: []
    };
    const result = adapters.adaptDay({request, derived, structure, rubrics, ordinary});
    const ids = new Set(result.events.map(event => event.id));
    const includes = element => ids.has('ordinary-element/' + element);
    assert.equal(includes('oblatio/credo-in-unum-deum'), key === 'vigil-epiphany', date);
    assert.equal(includes('praefatio/praefatio-de-apostolis'), key === 'octave-saint-john', date);
    assert.equal(includes('praefatio/praefatio-de-nativitate'), key !== 'octave-saint-john', date);
    assert(!includes('praefatio/praefatio-diei'), date);
    if (key === 'octave-holy-innocents' || key === 'vigil-epiphany') {
      assert(includes('praeparatio/gloria-in-excelsis'), date);
    }
    if (key === 'octave-holy-innocents') assert(includes('conclusio/dominus-vobiscum-ite-missa-est'), date);
    if (key === 'vigil-epiphany') {
      const properRoles = result.events.filter(e => e.kind === 'proper').map(e => e.editionSlotLabel);
      for (const role of ['Collect', 'Secret', 'Postcommunion']) {
        const start = properRoles.indexOf(role);
        assert(start >= 0, date + ' ' + role);
        assert.deepEqual(properRoles.slice(start, start + 3),
          [role, role + ' (S. Telesphori)', role + ' (De S. Maria)'], date + ' ' + role);
      }
    }
    seen.add(key);
  }
}
assert.deepEqual([...seen].sort(), [...formularies].sort());
assert.equal(load('ordinary/roman-1962.json').january_ordinary, undefined);
