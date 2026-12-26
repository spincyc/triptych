'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const adapters = require('../../src/web/browser/liturgy/reader-state-adapters.js');
const model = require('../../src/web/browser/liturgy/assembly-model.js');
const state = require('../../src/web/browser/liturgy/reader-state.js');
const edition = 'roman-pre-1955';
const load = name => {
  let file = path.resolve(process.argv[2], 'structure', name);
  if (!fs.existsSync(file) && file.endsWith('.json') && fs.existsSync(file + '.gz')) file += '.gz';
  let raw = fs.readFileSync(file);
  if (raw.length >= 2 && raw[0] === 0x1f && raw[1] === 0x8b) raw = zlib.gunzipSync(raw);
  return JSON.parse(raw.toString('utf8'));
};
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
    assert.equal(derived.options[0].winner.grade, key === 'vigil-epiphany' ? 'Semidouble vigil' : 'Simple', date);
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
      // Its own prayers of Telesphorus and of Our Lady follow the first, each once.
      for (const role of ['Collect', 'Secret', 'Postcommunion']) {
        const own = result.events.filter(e => e.kind === 'proper' && e.editionSlotLabel.startsWith(role));
        assert.deepEqual(own.map(e => e.editionSlotLabel), [role], date);
        assert.deepEqual(own[0].orationGroups.map(group => group.members[0].editionSlotLabel),
          [role + ' (S. Telesphori)', role + ' (De S. Maria)'], date + ' ' + role);
      }
    }
    seen.add(key);
  }
}
assert.deepEqual([...seen].sort(), [...formularies].sort());
assert.equal(load('ordinary/roman-1962.json').formulary_ordinary, undefined);

// A source that prints both dismissals supplies the appointed turn in both
// languages. Other masses retain the same source witness for consultation.
const seating = require('../../src/web/browser/liturgy/ordinary-seating.js');
const dismissalKey = 'conclusio/dominus-vobiscum-ite-missa-est';
function ordinaryOf(mass) {
  return seating.resolveElements(ordinary, {}, {
    'proper-rite-context': {calendar: edition, mass, formId: 'main', properRows: []},
    'appointment-context': {}
  }).shown.map(row => row.element);
}
for (const [mass, preface] of [
  ['ss-philippi-iacobi-apostolorum', 'praefatio/praefatio-de-apostolis'],
  ['invention-holy-cross', 'praefatio/praefatio-de-sancta-cruce'],
  ['apparition-saint-michael', null],
  ['rogation-mass', 'praefatio/praefatio-paschalis']
]) {
  const elements = ordinaryOf(mass);
  const ids = new Set(elements.map(element => element.key));
  assert.equal(ids.has('oblatio/credo-in-unum-deum'), mass !== 'rogation-mass', mass);
  if (preface) assert(ids.has(preface), mass + ' ' + preface);
  if (mass === 'rogation-mass') assert(!ids.has('praeparatio/gloria-in-excelsis'));
}
for (const [mass, expected] of [
  ['octave-holy-innocents', ['Go, you are dismissed.', 'Ite missa est.', 'Vayan, ha concluido la Misa.']],
  ['vigil-epiphany', ['Go, you are dismissed.', 'Ite missa est.', 'Vayan, ha concluido la Misa.']],
  ['rogation-mass', ['Let us bless the Lord.', 'Benedicamus Domino.', 'Bendigamos al Señor.']]
]) {
  const sides = ordinaryOf(mass).find(element => element.key === dismissalKey).translations;
  assert.deepEqual(sides.map(side => side.turns.find(turn => turn.key === 'priest-2').text), expected);
  for (const side of sides) {
    assert.equal(side.text, side.turns.map(turn => turn.text).join('\n'));
    assert(side.source_id);
  }
}
// The book prints both dismissals; a Sunday of Advent has the second.
const latinOf = element => element.translations.find(side => side.lang === 'la').text;
assert(latinOf(ordinary.sections.flatMap(section => section.elements)
  .find(element => element.key === dismissalKey)).includes('(vel)'));
const advent = latinOf(ordinaryOf('advent-1').find(element => element.key === dismissalKey));
assert(advent.includes('Benedicamus Domino.') && !advent.includes('Ite missa est'));
