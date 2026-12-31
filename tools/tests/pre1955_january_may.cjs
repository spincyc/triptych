'use strict';

const assert = require('node:assert/strict');
const { readProductJSON } = require('./_product_data.cjs');
const model = require('../../src/web/browser/liturgy/assembly-model.js');
const edition = 'roman-pre-1955';
// The years are packed; the shared reader opens either form.
const get = key => readProductJSON(process.argv[2], 'src/web/data/structure/' + key + '.json');
const rubrics = get('rubrics/' + edition);
const holyName = 'most-holy-name-of-jesus';
const apostles = 'ss-philippi-iacobi-apostolorum';
const january = ['octave-saint-stephen', 'octave-saint-john', 'octave-holy-innocents', 'vigil-epiphany'];
const rogation = 'rogation-mass';
const ferialRogations = ['2028-05-22', '2028-05-23', '2033-05-23', '2033-05-24'];
const earlierGaps = {
  '2027-05-03': 'invention-holy-cross', '2032-05-03': 'invention-holy-cross',
  '2029-05-08': 'apparition-saint-michael', '2035-05-01': apostles
};
for (let y = 2027; y <= 2036; y++) {
  const year = get('calendar/' + edition + '/' + y);
  const dates = Object.keys(year.days);
  const branch = date => model.derive({date, year, rubrics}).options[0];
  for (const [index, key] of january.entries()) {
    const date = y + '-01-0' + (2 + index);
    const found = branch(date);
    assert(found.settled && found.winner);
    const hasHolyName = year.days[date].some(row => row.key === holyName);
    assert.equal(found.winner.key, hasHolyName ? holyName : key, date);
    assert(found.readable.some(row => row.key === key));
  }
  for (const [stamp, key] of [['05-01', apostles], ['05-03', 'invention-holy-cross'],
                              ['05-08', 'apparition-saint-michael']]) {
    assert.deepEqual(dates.filter(d => year.days[d].some(row => row.key === key)), [y + '-' + stamp]);
  }
  for (const [date, winner] of Object.entries(earlierGaps).filter(([d]) => d.startsWith(y))) {
    const found = branch(date);
    assert.equal(found.winner.key, winner, date);
    assert(found.readable.some(row => row.key === rogation && row.state === 'additional'));
  }
  for (const date of ferialRogations.filter(d => d.startsWith(y))) {
    const found = branch(date);
    assert.equal(found.winner.formulary.key, rogation);
    assert.deepEqual(found.readable.map(row => [row.key, row.state]), [[rogation, 'said']]);
    assert(year.rules[year.ferial_formulary[date][0].rule].rule.includes('private, conventual and processional'));
  }
}
