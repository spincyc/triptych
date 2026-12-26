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

function read(date, mass, form, territory) {
  const request = JSON.parse(JSON.stringify(fixture.requested));
  delete request.selectedReadableFormulary;
  Object.assign(request, { civilDate: date, requestedMode: 'missal' }, mass ? { selectedReadableFormulary: { id: mass } } : {},
    form ? { form } : {}, territory ? { calendar: { id: 'postconciliar', territory: { id: territory } } } : {});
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
  },
  canon() {
    const elements = new Map(ordinary.sections.flatMap(one => one.elements)
      .concat(ordinary.special_mass_frames.flatMap(one => (one.parts || []).map(part => part.element))).map(one => [one.key, one]));
    const said = result => result.events.map(one => one.id.replace(/^ordinary-element\//, ''))
      .filter(one => /\/(?:communicantes|hanc-igitur)/.test(one)).map(one => one.replace(/^prex-eucharistica\//, ''));
    const words = (key, lang) => {
      const element = elements.get(key) || elements.get('prex-eucharistica/' + key);
      return element.translations.find(one => one.lang === lang).text;
    };
    const COMMON = ['communicantes', 'hanc-igitur'];
    const own = name => ['communicantes-' + name, 'hanc-igitur'];
    const EASTER = ['communicantes-pascha', 'hanc-igitur-pascha'];
    [['2026-12-25', own('nativitate-nocte'), 'nativity', 'vigil'], ['2026-12-25', own('nativitate-nocte'), 'nativity', 'night'],
      ['2026-12-25', own('nativitate'), 'nativity', 'dawn'], ['2026-12-25', own('nativitate'), 'nativity', 'day'],
      ['2026-12-26', own('nativitate')], ['2026-12-27', own('nativitate')], ['2026-12-28', own('nativitate')],
      ['2026-12-29', own('nativitate')], ['2026-12-29', own('nativitate'), 'saint-thomas-becket-bishop-martyr'],
      ['2027-01-01', own('nativitate')], ['2027-01-02', COMMON], ['2026-12-23', COMMON],
      ['2027-01-03', own('epiphania'), 'epiphany', 'day', 'epiphany-transferred-to-sunday'],
      ['2027-01-06', own('epiphania'), 'epiphany', 'vigil', 'epiphany-january-6'], ['2027-01-06', own('epiphania'), 'epiphany', 'day', 'epiphany-january-6'],
      ['2027-01-07', COMMON, 'christmas-january-7', null, 'epiphany-january-6'],
      ['2026-04-05', EASTER], ['2026-04-10', EASTER], ['2026-04-12', EASTER], ['2026-04-13', COMMON, 'easter-2-monday'],
      ['2026-05-14', own('ascensione'), 'ascension', 'day', 'ascension-thursday'], ['2026-05-14', own('ascensione'), 'ascension', 'vigil', 'ascension-thursday'],
      ['2026-05-17', own('ascensione'), 'ascension', 'day', 'ascension-transferred-to-sunday'],
      ['2026-05-24', own('pentecoste'), 'pentecost', 'vigil'], ['2026-05-24', own('pentecoste'), 'pentecost', 'extended-vigil'],
      ['2026-05-24', own('pentecoste'), 'pentecost', 'day'],
      ['2026-05-25', COMMON], ['2026-07-05', COMMON],
      ['2026-04-02', ['mass-of-the-lords-supper/communicantes', 'mass-of-the-lords-supper/hanc-igitur'], 'mass-of-the-lords-supper'],
      ['2026-04-04', ['easter-vigil/communicantes', 'easter-vigil/hanc-igitur'], 'easter-vigil']
    ].forEach(([date, wanted, mass, form, territory]) =>
      assert.deepEqual(said(read(date, mass, form, territory).result), wanted, [date, mass, form].join(' ')));

    // A Mass opened by its name has no date: it has its own form, and any other the common one.
    const named = appointments => {
      const held = S.resolveElements(ordinary, {}, { 'appointment-context': { appointments } });
      assert.ok(!held.unresolved.some(one => /communicantes|hanc-igitur/.test(one.element)));
      return held.shown.map(one => one.element.key.replace(/^prex-eucharistica\//, '')).filter(one => /^(?:communicantes|hanc-igitur)/.test(one));
    };
    assert.deepEqual(named({}), COMMON);
    assert.deepEqual(named({ communicantes: 'epiphania' }), own('epiphania'));

    // Each form is one whole prayer, with the word for the night or for the day and never both.
    const tail = text => text.slice(text.indexOf('sed et beati Ioseph'));
    [...elements.keys()].filter(one => /communicantes/.test(one)).forEach(key => {
      const text = words(key, 'la');
      assert.ok(text.startsWith('Communicantes, et '), key);
      assert.equal(tail(text), tail(words('communicantes', 'la')), key);
      assert.equal(text.split('memoriam venerantes').length, 2, key);
      const night = /nocte$|^easter-vigil/.test(key);
      assert.equal(/noctem sacratissimam/.test(text), night, key);
      assert.equal(/most holy night/.test(words(key, 'en')), night, key);
      if (night) assert.ok(!/diem sacratissimum/.test(text), key);
    });
    // The tongues of this Missal are of fire; the older books count them.
    assert.match(words('communicantes-pentecoste', 'la'), /in igneis linguis apparuit/);
    assert.ok(!/innumeris/.test(words('communicantes-pentecoste', 'la')));
    assert.match(words('hanc-igitur-pascha', 'la'), /quos regenerare dignatus es ex aqua et Spiritu Sancto/);
  }
};
parts[part]();
process.stdout.write('ok');
