'use strict';

// Where the Epiphany is kept on Sunday 8 January 2023, the Baptism of the
// Lord is kept on Monday 9 January, and Christmas Time runs to it inclusive.
// The year file keeps the 6 January reading, under which that Monday is week 1
// of Ordinary Time, and states the transferred option's reading beside it.
// Each branch the reader derives must take its own option's season and week.
const assert = require('node:assert/strict');
const path = require('node:path');
const model = require('../../src/web/browser/liturgy/assembly-model.js');
const { readProductJSON } = require('./_product_data.cjs');
const get = key => readProductJSON(path.resolve(process.argv[2]), path.join('structure', key + '.json'));
const rubrics = get('rubrics/postconciliar');
const year = get('calendar/postconciliar/2023');
const moved = 'epiphany-transferred-to-sunday';
const fixed = 'epiphany-january-6';

const branches = date => {
  const derived = model.derive({date, year, rubrics});
  return {derived, by: Object.fromEntries(derived.options.map(one => [one.option, one]))};
};

const monday = branches('2023-01-09');
assert.deepEqual([monday.derived.season, monday.derived.week], ['ordinary-time', 1]);
assert.deepEqual(Object.keys(monday.by).sort(), [fixed, moved]);
assert.deepEqual([monday.by[moved].season, monday.by[moved].week], ['christmas', null]);
assert.equal(monday.by[moved].winner.key, 'baptism-of-the-lord');
assert.deepEqual([monday.by[fixed].season, monday.by[fixed].week], ['ordinary-time', 1]);

// The Sunday is Christmas Time and the Tuesday Ordinary Time under both
// options, so neither has a second reading.
for (const [date, season, week] of [['2023-01-08', 'christmas', null], ['2023-01-10', 'ordinary-time', 1]]) {
  for (const one of branches(date).derived.options) {
    assert.deepEqual([one.season, one.week], [season, week], date + ' ' + one.option);
  }
}
