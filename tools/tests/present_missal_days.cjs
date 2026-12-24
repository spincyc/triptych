/* The present Missal on its own days: the order of the rites that are not an
 * ordinary Mass, and the memorials that give a weekday only their Collect.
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

/** The page's parts in order: the Order by its last word, a proper by its name. */
function order(result) {
  return result.events.flatMap(function name(event) {
    if (event.kind === 'proper-choice') return event.options.flatMap(one => one.events.flatMap(name));
    return event.kind === 'proper' ? [event.editionSlotLabel] : [event.id.replace(/^ordinary-element\//, '')];
  });
}
function follows(date, wanted, unwanted, mass, form) {
  const held = order(read(date, mass, form).result);
  let at = -1;
  wanted.forEach(one => {
    const next = held.indexOf(one, at + 1);
    assert.ok(next > at, date + ': ' + one + ' does not follow in ' + held.slice(Math.max(0, at)).join(' | '));
    at = next;
  });
  unwanted.forEach(one => assert.ok(!held.includes(one), date + ': ' + one + ' has no place on this day'));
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
  },
  days() {
    follows('2026-03-29', ['palm-sunday/forms', "Gospel of the Lord's Entrance into Jerusalem", 'palm-sunday/simple-entrance',
      'ritus-initiales/kyrie', 'Collect', 'Passion of the Lord', 'symbolum/oratio-universalis', 'ritus-communionis/pater-noster'],
    ['ritus-initiales/gloria-in-excelsis', 'liturgia-verbi/evangelium']);
    follows('2026-04-02', ['ritus-initiales/gloria-in-excelsis', 'Collect', 'Gospel', 'mass-of-the-lords-supper/washing-of-feet',
      'symbolum/oratio-universalis', 'ritus-communionis/pater-noster', 'Prayer after Communion', 'mass-of-the-lords-supper/transfer'],
    ['symbolum/symbolum-nicaenum', 'symbolum/symbolum-apostolicum'], 'mass-of-the-lords-supper');
    follows('2026-04-03', ['good-friday/silent-entrance', 'Passion', 'good-friday/intercessions', 'good-friday/adoration-of-the-cross',
      'ritus-communionis/pater-noster', 'ritus-communionis/beati-ad-cenam', 'Prayer after Communion'],
    ['ritus-initiales/signum-crucis', 'ritus-communionis/pax-domini', 'praeparatio-donorum/orate-fratres']);
    follows('2026-04-04', ['Blessing of the Fire', 'Easter Proclamation (Exsultet)', 'First Reading', 'Prayer after the Seventh Reading',
      'ritus-initiales/gloria-in-excelsis', 'Collect', 'Epistle', 'easter-vigil/alleluia', 'Gospel', 'easter-vigil/address-at-the-font',
      'Litany of the Saints', 'symbolum/oratio-universalis', 'ritus-communionis/pater-noster', 'ritus-conclusionis/dimissio-appointed'],
    ['symbolum/symbolum-nicaenum', 'ritus-initiales/kyrie']);
    follows('2026-05-24', ['pentecost/opening', 'Collect (before the readings)', 'ordinary-section/pentecost/word', 'First Reading', 'Prayer after the Fourth Reading',
      'ritus-initiales/gloria-in-excelsis', 'Collect (after Gloria)', 'Reading from the Apostle', 'pentecost/rest-of-the-mass'],
    [], 'pentecost', 'extended-vigil');
    follows('2026-02-18', ['Gospel', 'ash-wednesday/blessing-of-ashes', 'ash-wednesday/giving-of-ashes', 'symbolum/oratio-universalis'],
      ['ritus-initiales/kyrie', 'ritus-initiales/actus-paenitentialis-i']);
    follows('2026-02-02', ['presentation-lord/blessing-of-candles', 'Collect'], ['ritus-initiales/actus-paenitentialis-i']);
    // Every part of a rite's own order says something: words, a direction, or that the text is missing.
    ordinary.special_mass_frames.forEach(frame => (frame.parts || []).forEach(({ element }) => {
      const absent = Object.values(element.absent || {});
      assert.ok(element.direction || absent.some(one => one !== 'not-a-text') ||
        frame.seats.some(seat => seat.anchor === element.key), element.key + ' is a bare name');
    }));
  }
};
parts[part]();
process.stdout.write('ok');
