/* The present Missal on its own days: the memorials that give a weekday only their Collect.
 * It reads the built data through the adapter that the page uses. */
'use strict';
const assert = require('node:assert/strict');
const path = require('node:path');
const { readProductJSON } = require('./_product_data.cjs');

const [root, part] = process.argv.slice(2);
const module_ = name => require(path.join(root, 'src/web/browser/liturgy', name));
const M = module_('assembly-model.js'), A = module_('reader-state-adapters.js'), S = module_('ordinary-seating.js');
const load = file => readProductJSON(root, 'src/web/data/structure/' + file + '.json');
const structure = load('propers/postconciliar'), rubrics = load('rubrics/postconciliar');
const ordinary = load('ordinary/postconciliar');
const fixture = readProductJSON(root, 'tools/tests/fixtures/liturgy-reader-state/v1/day-postconciliar-2026-11-29.json');

function read(date, mass, form) {
  const request = JSON.parse(JSON.stringify(fixture.requested));
  delete request.selectedReadableFormulary;
  Object.assign(request, { civilDate: date, requestedMode: 'missal' }, mass ? { selectedReadableFormulary: { id: mass } } : {},
    form ? { form } : {});
  request.options = { ordinary: true, legitimate: {} };
  const derived = M.derive({ date, year: load('calendar/postconciliar/' + date.slice(0, 4)), rubrics });
  return { branch: derived.options[0], result: A.adaptDay({ request, derived, structure, ordinary }) };
}

const parts = {
  collects() {
    [['2026-03-17', 'saint-patrick-bishop'], ['2026-02-23', 'saint-polycarp-bishop-martyr'],
      ['2026-12-21', 'saint-peter-canisius-priest-doctor-church'],
      ['2026-12-29', 'saint-thomas-becket-bishop-martyr']].forEach(([date, saint]) => {
      const { branch, result } = read(date);
      const day = branch.winner.key;
      assert.equal(result.resolved.formulary, day);
      const row = branch.readable.find(one => one.key === saint);
      assert.ok(row, date + ' ' + branch.readable.map(one => one.key));
      assert.equal(row.collect_only, true, date);
      assert.deepEqual(branch.orations.all.length, 1);
      const attached = result.events.filter(one => one.orationGroups);
      assert.equal(attached.length, 1, date);
      assert.equal(attached[0].editionSlotLabel, 'Collect');
      const group = attached[0].orationGroups[0];
      assert.equal(group.alternative, true);
      assert.equal(group.members[0].sourceHooks.find(one => one.kind === 'proper-structure').id.split('/')[1], saint);
      // Its own address stays good, and does not put the prayer under itself.
      const own = read(date, saint).result;
      assert.equal(own.resolved.formulary, saint);
      assert.equal(own.resolved.standing, 'displaced');
      assert.ok(!own.events.some(one => one.orationGroups));
    });
    // Ash Wednesday and Holy Week admit no memorial, and an ordinary weekday leaves the whole Mass free.
    ['2026-02-18', '2027-03-23', '2026-04-04'].forEach(date => {
      const { branch, result } = read(date);
      assert.ok(!branch.readable.some(one => one.collect_only), date);
      assert.ok(!result.events.some(one => one.orationGroups), date);
    });
  }
};
parts[part]();
process.stdout.write('ok');
