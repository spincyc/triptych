'use strict';
// What the older Missal leaves out of the Order of Mass, and when.
// Arguments: a folder with structure/ordinary, then one with structure/calendar
// and structure/rubrics (both may be the same).

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const seating = require('../../src/web/browser/liturgy/ordinary-seating.js');
const adapters = require('../../src/web/browser/liturgy/reader-state-adapters.js');
const model = require('../../src/web/browser/liturgy/assembly-model.js');
const state = require('../../src/web/browser/liturgy/reader-state.js');
const payload = require('../../src/web/browser/liturgy/reader-proper-payload.js');
const edition = 'roman-pre-1955';
const load = (root, name) => {
  let file = path.resolve(root, 'structure', name);
  if (!fs.existsSync(file) && fs.existsSync(file + '.gz')) file += '.gz';
  let raw = fs.readFileSync(file);
  if (raw[0] === 0x1f && raw[1] === 0x8b) raw = zlib.gunzipSync(raw);
  return JSON.parse(raw.toString('utf8'));
};
const [built, days] = process.argv.slice(2);
const ordinary = load(built, 'ordinary/' + edition + '.json');

const PSALM = ['psalmus-xlii-heading', 'judica-me-deus', 'emitte-lucem-tuam', 'confitebor-tibi-in-cithara',
  'gloria-patri', 'introibo-ad-altare-dei-repetitio'].map(key => 'praeparatio/' + key);
const FOOT = ['introibo-ad-altare-dei', 'adjutorium-nostrum', 'confiteor-sacerdotis',
  'confiteor-ministrorum', 'deus-tu-conversus'].map(key => 'praeparatio/' + key);
const GOSPEL = ['oblatio/iube-domine-benedicere', 'oblatio/dominus-sit-in-corde-meo', 'oblatio/per-evangelica-dicta'];
const LAVABO = ['oblatio/gloria-patri'];
const AGNUS = ['communio/rubrica-agnus-dei', 'communio/agnus-dei'];
const AGNUS_DEAD = ['communio/rubrica-agnus-dei-in-missis-defunctorum', 'communio/agnus-dei-defunctorum'];
const PEACE = ['communio/domine-jesu-christe-qui-dixisti'];
const ITE = ['conclusio/dominus-vobiscum-ite-missa-est'];
const REQUIESCANT = ['conclusio/dominus-vobiscum-defunctorum', 'conclusio/rubrica-in-missis-defunctorum',
  'conclusio/requiescant-in-pace'];
const BLESSING = ['conclusio/rubrica-benedictio', 'conclusio/benedicat-vos-omnipotens-deus'];
const JOHN = ['initium-sancti-evangelii', 'in-principio-erat-verbum', 'fuit-homo-missus-a-deo',
  'in-mundo-erat', 'deo-gratias'].map(key => 'conclusio/' + key);
const HYMNS = ['praeparatio/gloria-in-excelsis', 'oblatio/credo-in-unum-deum'];

// The rows a Mass must bring for its own prayer over the people.
const overPeople = (mass, form) => ordinary.proper_rites[0].appointments
  .filter(row => row.mass === mass && row.form_id === form)
  .flatMap(row => Array.from({length: row.occurrence}, () => ({name: row.proper, ...(form === 'main' ? {} : {form_id: form})})));
function resolve(mass, formId, dated) {
  return seating.resolveElements(ordinary, {}, {
    'proper-rite-context': {calendar: edition, mass, formId: formId || 'main', properRows: overPeople(mass, formId || 'main')},
    'appointment-context': dated || {}
  });
}
function check(mass, formId, present, absent, open, dated) {
  const result = resolve(mass, formId, dated);
  const shown = new Set(result.shown.map(row => row.element.key));
  const unresolved = new Set(result.unresolved.map(row => row.element));
  const label = mass + '/' + (formId || 'main') + ' ';
  for (const key of present) assert(shown.has(key), label + 'lacks ' + key);
  for (const key of absent.concat(open || [])) assert(!shown.has(key), label + 'shows ' + key);
  for (const key of absent) assert(!unresolved.has(key), label + 'leaves open ' + key);
  for (const key of open || []) assert(unresolved.has(key), label + 'is silent about ' + key);
}
const dated = (date, easter, office) => ({date, anchors: {easter}, appointments: {},
  office: {settled: true, standing: 'said', commemorated: [], ...office}});

// An ordinary Sunday has every part, and nothing of the Masses of the Dead.
check('pentecost-10', null, [...PSALM, ...FOOT, ...GOSPEL, ...LAVABO, ...AGNUS, ...PEACE, ...ITE, ...BLESSING, ...JOHN],
  [...AGNUS_DEAD, ...REQUIESCANT]);

// Psalm 42 and the Gloria Patri at the Lavabo: left out in the season's own
// Masses from Passion Sunday to Holy Thursday, said on a feast in those weeks.
for (const mass of ['passion-sunday', 'passion-friday', 'palm-sunday', 'holy-wednesday', 'mass-of-the-lords-supper']) {
  check(mass, null, [...FOOT, ...AGNUS, ...PEACE, ...ITE, ...BLESSING], [...PSALM, ...LAVABO]);
}
for (const mass of ['lent-4', 'comm-septem-dolorum-beatae-mariae-virginis', 'easter-vigil']) {
  check(mass, null, [...PSALM, ...FOOT, ...LAVABO], []);
}

// The prayers at the foot after a blessing or a procession are said.
for (const mass of ['purificatione-beatae-mariae-virginis', 'ash-wednesday', 'palm-sunday', 'rogation-mass',
  'easter-vigil', 'vigil-of-pentecost']) check(mass, null, [...FOOT, ...BLESSING], []);

// Holy Saturday has no Agnus Dei, but keeps the prayer for peace.
check('easter-vigil', null, [...PEACE, ...BLESSING, ...JOHN], [...AGNUS, ...AGNUS_DEAD]);

// Masses of the Dead.
for (const form of ['first', 'second', 'third']) {
  check('commemoratione-omnium-fidelium-defunctorum', form,
    [...FOOT, 'oblatio/munda-cor-meum', ...AGNUS_DEAD, 'communio/rubrica-oratio-omittenda', ...REQUIESCANT, ...JOHN],
    [...PSALM, ...HYMNS, ...GOSPEL, ...LAVABO, ...AGNUS, ...PEACE, ...ITE, ...BLESSING]);
}
const requiem = resolve('commemoratione-omnium-fidelium-defunctorum', 'first').shown.map(row => row.element);
const latin = key => requiem.find(row => row.key === key).translations.find(row => row.lang === 'la').text;
assert.equal(latin('communio/agnus-dei-defunctorum'), ['réquiem.', 'réquiem.', 'réquiem sempitérnam.']
  .map(end => 'Agnus Dei, qui tollis peccáta mundi: dona eis ' + end).join('\n'));
assert.equal(latin('conclusio/dominus-vobiscum-defunctorum'), 'Dominus vobiscum.\nR. Et cum spiritu tuo.');

// The last Gospel. Where another is read the place is open, never silently bare.
check('nativitate-domini-octave', 'night', JOHN, []);
check('nativitate-domini-octave', 'dawn', JOHN, []);
check('nativitate-domini-octave', 'day', [], [], JOHN);
for (const mass of ['trinity', 'christ-the-king', 'palm-sunday']) check(mass, null, BLESSING, [], JOHN);
const feria = dated('2027-03-19', '2027-03-28', {commemorated: [{key: 'passion-friday', nature: 'feria'}]});
check('s-ioseph-sponsi-beatae-mariae-virginis', null, [...PSALM, ...LAVABO], [], JOHN, feria);
for (const nature of ['sunday', 'vigil']) {
  check('assumptione-beatae-mariae-virginis', null, [], [], JOHN,
    dated('2027-08-15', '2027-03-28', {commemorated: [{key: 'x', nature}]}));
}
check('assumptione-beatae-mariae-virginis', null, JOHN, [], [],
  dated('2027-08-16', '2027-03-28', {commemorated: [{key: 'x', nature: 'feast'}]}));
check('commemoratione-omnium-fidelium-defunctorum', 'first', JOHN, [], [],
  dated('2027-11-02', '2027-03-28', {commemorated: [{key: 'x', nature: 'sunday'}]}));
// The vigil of Christmas on the Fourth Sunday of Advent, and the Holy Family.
for (const mass of ['vigil-nativity-lord', 'holy-family']) {
  check(mass, null, JOHN, [], [], dated('2028-12-24', '2028-04-16', {commemorated: [{key: 'advent-4', nature: 'sunday'}]}));
}
// Rogation Monday is a feria with its own Gospel; the Litanies themselves are not.
check('invention-holy-cross', null, [], [], JOHN,
  dated('2027-05-03', '2027-03-28', {commemorated: [{key: 'rogation-mass', nature: 'feria'}]}));
check('s-monicae-viduae', null, JOHN, [], [],
  dated('2027-05-04', '2027-03-28', {commemorated: [{key: 'rogation-mass', nature: 'additional-mass'}]}));
check('rogation-mass', null, JOHN, [], [], dated('2027-05-03', '2027-03-28',
  {standing: 'additional', commemorated: [{key: 'rogation-mass', nature: 'feria'}]}));
// Of the Sunday that a feast of 26-28 December displaces the books disagree.
check('third-day-within-octave-s-ioannis', null, [], [], JOHN, dated('2026-12-27', '2027-03-28'));
check('third-day-within-octave-s-ioannis', null, JOHN, [], [], dated('2027-12-27', '2028-04-16'));
// A day that is not settled decides nothing about it.
check('pentecost-10', null, [], [], JOHN, dated('2027-07-25', '2027-03-28', {settled: false}));

// The prayer over the people: the weekday Masses of Lent have its invitation just
// before the last greeting, and a feast that commemorates the weekday has not.
const OVER = 'conclusio/oratio-super-populum-cues';
for (const [mass, form] of [['ash-wednesday'], ['lent-1-tuesday'], ['lent-1-ember-saturday', 'longer'], ['passion-friday'],
  ['holy-wednesday']]) {
  const keys = resolve(mass, form).shown.map(row => row.element.key);
  assert.equal(keys[keys.indexOf(OVER) + 1], 'conclusio/dominus-vobiscum-ite-missa-est', mass);
}
check('s-matthiae-apostoli', null, [], [OVER], [], dated('2026-02-24', '2026-04-05',
  {commemorated: [{key: 'lent-1-tuesday', nature: 'feria'}]}));
check('mass-of-the-lords-supper', null, [], [OVER]);

// One of the two endings: without the Gloria "Benedicamus Domino", with it "Ite, missa est".
for (const [mass, form, text] of [['advent-ember-saturday', 'longer', 'Benedicámus'], ['lent-1-ember-saturday', 'longer', 'Benedicámus'],
  ['lent-4-wednesday', 'main', 'Benedicámus'], ['pentecost-ember-wednesday', 'main', 'Ite'], ['pentecost-ember-saturday', 'longer', 'Ite']]) {
  const end = resolve(mass, form).shown.map(row => row.element).find(row => row.key === ITE[0]);
  const plain = one => one.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  const turn = end.translations.find(row => row.lang === 'la').turns.find(row => row.key === 'priest-2').text;
  assert(plain(turn).startsWith(plain(text)) && !/\bvel\b/.test(turn), mass + ': ' + turn);
}
// Where the Order has no such direction, the Gloria of the day decides. A Mass
// opened by its name has no day: it keeps both only where the day decides its Gloria.
const ending = (mass, day, form) => {
  const row = resolve(mass, form, day).shown.map(one => one.element).find(one => one.key === ITE[0]);
  return row.translations.find(side => side.lang === 'en').turns.find(turn => turn.key === 'priest-2').text;
};
const office = (key, basis, nature, weekday, formulary) => ({season: null, office: {settled: true, standing: 'said', weekday,
  commemorated: [], winner: {key, basis, nature, formulary: formulary || null}}});
const on = (date, easter, ...winner) => ({date, anchors: {easter}, appointments: {}, ...office(...winner)});
const borrowed = key => ({kind: 'borrowed', key});
for (const [expected, mass, day] of [
  ['Go, you are dismissed.', 'pentecost-20', on('2026-10-11', '2026-04-05', 'pentecost-20', 'lesser-sunday', 'sunday', 'sunday')],
  ['Let us bless the Lord.', 'pentecost-20', on('2026-10-12', '2026-04-05', 'pentecost-20', 'simple-feria', 'feria', 'monday', borrowed('pentecost-20'))],
  ['Go, you are dismissed.', 'easter-2', on('2026-04-20', '2026-04-05', 'easter-2', 'simple-feria', 'feria', 'monday', borrowed('easter-2'))],
  ['Go, you are dismissed.', 'pentecost-20', {}],
  ['Let us bless the Lord.', 'vigil-saint-andrew', {}],
  ['Go, you are dismissed, (or) let us bless the Lord.', 'commune-virginum-1', {}],
  ['Go, you are dismissed.', 'vigil-of-pentecost', on('2026-05-23', '2026-04-05', 'vigil-of-pentecost', 'vigil-pentecost', 'vigil', 'saturday')],
  ['Go, you are dismissed, alleluia, alleluia.', 'easter-monday', {}]
]) assert.equal(ending(mass, day), expected, mass + ' ' + (day.date || 'by name'));

// A Mass opened by its name says its Gloria and Creed as it decides them itself.
// Where its day does, their place says so: neither is printed or left out unsaid.
const byName = (file, mass) => {
  const shown = seating.resolveElements(file, {}, {'proper-rite-context': {calendar: file.calendar, mass, formId: 'main', properRows: []}})
    .shown.map(row => row.element);
  return [['praeparatio/gloria-in-excelsis-heading', HYMNS[0]], ['oblatio/credo-heading', HYMNS[1]]].map(([head, text]) =>
    shown.some(row => row.key === text) ? 'said' : (shown.find(row => row.key === head)?.said || {}).open ? 'day' : 'none').join(' ');
};
for (const [expected, ...masses] of [
  ['none none', 'requiem-burial', 'requiem-man', 'requiem-daily', 'vigil-saint-andrew', 'vigil-saint-james',
    'vigil-saint-bartholomew', 'vigil-saint-matthew', 'vigil-saints-simon-jude', 'vigil-all-saints', 'vigil-saint-thomas'],
  ['said none', 'vigil-of-pentecost', 'vigil-of-the-ascension', 'easter-vigil'],
  ['said said', 'easter-sunday', 'pentecost-20', 's-barnabae-apostoli'],
  ['said day', 's-antonii-abbatis'], ['none day', 'vigil-nativity-lord'], ['day day', 'commune-virginum-1']
]) for (const mass of masses) assert.equal(byName(ordinary, mass), expected, mass);
const later = load(built, 'ordinary/roman-1962.json');
for (const [expected, ...masses] of [
  ['said said', 'easter-sunday', 'epiphania-domini', 's-barnabae-apostoli', 'pentecost-20'], ['none said', 'advent-1'],
  ['said none', 's-antonii-abbatis', 'vigil-of-pentecost'], ['none none', 'requiem-burial', 'september-ember-friday'],
  ['none day', 'vigil-nativity-lord'], ['day day', 'commune-virginum-1', 'mass-of-the-first-sunday-after-epiphany']
]) for (const mass of masses) assert.equal(byName(later, mass), expected, '1962 ' + mass);
for (const file of [ordinary, later]) assert.deepEqual(file.undated.hymns.map(row => row.hymn), ['gloria', 'creed']);

// The evangelist is named, and his first words are a beginning.
const title = (book, chapter, first, lang = 'en') => seating.appointedFormularyElement(
  [].concat(...ordinary.sections.map(section => section.elements)).find(row => row.key === 'oblatio/dominus-vobiscum-ante-evangelium'),
  ordinary, {calendar: edition, mass: 'pentecost-10', formId: 'main', properRows: [
    {name: 'Gospel', citations: [{book, loci: {vulgate: [{chapter, first, last: first + 3}]}}]}]}, {})
  .translations.find(side => side.lang === lang).turns.find(turn => turn.key === 'priest-2').text;
assert.match(title('Matthew', 22, 1), /The following .*St\. Matthew\.$/);
assert.match(title('John', 1, 1), /The beginning .*St\. John\.$/);
assert.match(title('Luke', 1, 5, 'la'), /Initium .* Lucam\.$/);
assert.match(title('Luke', 1, 26, 'la'), /Sequentia .* Lucam\.$/);

// A section keeps no name for a part that this Mass has not.
const headings = (mass, form) => seating.massEvents(resolve(mass, form).shown, {before: [], buckets: new Map(), after: []})
  .filter(event => event.kind === 'begin_section').map(event => event.section.name);
assert(headings('pentecost-10').includes('The Ablutions and the Last Gospel'));
assert(headings('trinity').includes('The Ablutions and the End of Mass'));

// Whose Gospel stands in St John's place, and where the book leaves it open.
const source = (mass, office, form = 'main') => {
  const row = seating.lastGospelSource(ordinary, {calendar: edition, mass, formId: form}, office &&
    {settled: true, standing: 'said', winner: {nature: 'feast'}, commemorated: [], sundays: [], ...office});
  return row && row.mass;
};
const sunday = {key: 'pentecost-10', nature: 'sunday'};
const vigil = {key: 'vigil-saint-matthias', nature: 'vigil'};
const lent = {key: 'lent-1-monday', nature: 'feria'};
assert.equal(source('nativitate-domini-octave', null, 'day'), 'epiphania-domini');
assert.equal(source('nativitate-domini-octave', null, 'night'), null);
assert.equal(source('trinity', null), 'mass-of-the-first-sunday-after-pentecost');
assert.equal(source('palm-sunday', null), 'blessing-of-palms');
assert.equal(source('christ-the-king', {sundays: ['pentecost-22']}), 'pentecost-22');
assert.equal(source('christ-the-king', {}), null);
assert.equal(source('s-iacobi-apostoli', {commemorated: [sunday]}), 'pentecost-10');
// Two such days: the one commemorated first, whichever it is.
assert.equal(source('s-petri-damiani', {commemorated: [lent, vigil]}), 'lent-1-monday');
assert.equal(source('s-petri-damiani', {commemorated: [vigil, lent]}), 'vigil-saint-matthias');
// St Matthias's own page reads his Vigil's Gospel in the Lenten ferial Mass.
assert.equal(source('lent-2-tuesday', {winner: {nature: 'feria'}, commemorated: [vigil]}), 'vigil-saint-matthias');
assert.equal(source('invention-holy-cross', {commemorated: [{key: 'rogation-mass', nature: 'feria'}]}), 'rogation-mass');
assert.equal(source('invention-holy-cross', {commemorated: [{key: null, nature: 'feria'}]}), null);
assert.equal(source('s-iacobi-apostoli', {commemorated: [{key: 'x', nature: 'feast'}]}), null);
assert.equal(source('s-iacobi-apostoli', {commemorated: null}), null);
for (const office of [null, {settled: false, commemorated: [sunday]}, {standing: 'additional', commemorated: [sunday]}]) {
  assert.equal(source('s-iacobi-apostoli', office), null);
}
for (const mass of ['vigil-nativity-lord', 'holy-family', 'commemoratione-omnium-fidelium-defunctorum']) {
  assert.equal(source(mass, {commemorated: [sunday]}), null);
}

// The page loads the Mass each named Gospel belongs to.
const roots = (mass, candidates = []) => JSON.stringify(payload.dayRoots({options: [
  {winner: null, orations: {}, readable: [{key: mass, state: 'said'}], candidates}]}, null, null, ordinary));
assert(roots('trinity').includes('mass-of-the-first-sunday-after-pentecost'));
assert(roots('christ-the-king', [{key: 'pentecost-22', nature: 'sunday'}]).includes('pentecost-22'));
assert(!roots('pentecost-10', [{key: 'pentecost-10', nature: 'sunday'}]).includes('epiphania-domini'));

// The Creed and the Preface follow the rite of the day and what it commemorates.
const appointed = (date, easter, mass, basis, commemorated = [], more = {}) => {
  const weekday = new Date(date + 'T00:00:00Z').getUTCDay() ? 'monday' : 'sunday';
  const {shown} = resolve(mass, null, {date, anchors: {easter}, season: more.season || null, appointments: more.own ? {preface: more.own} : {},
    office: {settled: true, standing: more.standing || 'said', weekday, commemorated,
      winner: {key: mass, basis, nature: more.nature || 'feast', formulary: more.formulary || null}}});
  const keys = shown.map(row => row.element.key);
  return [keys.includes('oblatio/credo-in-unum-deum') ? 'Creed' : 'no Creed',
    ...keys.filter(key => /^praefatio\/praefatio-/.test(key) && !/heading|initium/.test(key))
      .map(key => key.replace(/^praefatio\/praefatio-(de-)?(ss-)?/, ''))].join(', ');
};
const octave = (key, basis) => ({key, basis, nature: 'day-within-an-octave'});
const sundayFormulary = mass => ({nature: 'feria', formulary: {kind: 'borrowed', key: mass}});
for (const [expected, ...input] of [
  ['no Creed, communis', '1951-07-31', '1951-03-25', 's-ignatii-confessoris', 'duplex-majus-other'],
  ['Creed, communis', '1951-07-14', '1951-03-25', 's-bonaventurae-episcopi-confessoris-ecclesiae-doctoris', 'duplex'],
  // A commemorated octave brings both, unless the octave has neither.
  ['Creed, beata-maria-virgine', '1951-08-17', '1951-03-25', 's-hyacinthi-confessoris', 'duplex', [octave('within-octave-assumption', 'within-octave-common')]],
  ['no Creed, communis', '1951-06-25', '1951-03-25', 's-gulielmi-abbatis', 'duplex', [octave('within-octave-saint-john-baptist', 'within-octave-common')]],
  // A Pope keeps the Preface of his Common; the octave still brings the Creed.
  ['Creed, apostolis', '1951-12-11', '1951-03-25', 's-damasi-i-papae-confessoris', 'semiduplex',
    [octave('within-octave-immaculate-conception', 'within-octave-common')]],
  // A Mass of simple rite has no Creed, whatever it commemorates.
  ['no Creed, quadragesima', '1951-02-24', '1951-03-25', 'lent-2-saturday', 'greater-feria',
    [{key: 's-matthiae-apostoli', basis: 'duplex-ii-apostles', nature: 'feast'}], {own: 'quadragesima', nature: 'feria'}],
  // A feria takes neither the Creed nor the Preface of its Sunday.
  ['no Creed, communis', '1951-07-09', '1951-03-25', 'pentecost-8', 'simple-feria', [], sundayFormulary('pentecost-8')],
  ['no Creed, communis', '1951-01-30', '1951-03-25', 'septuagesima', 'simple-feria', [], sundayFormulary('septuagesima')],
  ['no Creed, paschalis', '1951-04-10', '1951-03-25', 'easter-2', 'simple-feria', [], sundayFormulary('easter-2')],
  // Lent needs a commemoration; Eastertide does not.
  ['no Creed, quadragesima', '1951-03-08', '1951-03-25', 's-ioannis-a-deo-confessoris', 'duplex',
    [{key: 'lent-4-thursday', basis: 'greater-feria', nature: 'feria'}]],
  ['no Creed, paschalis', '1951-04-05', '1951-03-25', 's-vincentii-ferrerii-confessoris', 'duplex'],
  // The octave of the Nativity takes the place of any Preface not of the Lord.
  ['Creed, nativitate', '1951-12-27', '1951-03-25', 'third-day-within-octave-s-ioannis', 'duplex-ii-apostles',
    [octave('within-octave-nativity', 'within-octave-third-order')], {own: 'apostolis'}],
  // Sundays in the octaves of Corpus Christi and the Sacred Heart.
  ['Creed, nativitate', '1951-05-27', '1951-03-25', 'pentecost-2', 'lesser-sunday', [octave('within-octave-corpus-christi', 'within-octave-second-order')], {nature: 'sunday'}],
  ['Creed, trinitate', '1951-05-27', '1951-03-25', 'pentecost-2', 'lesser-sunday', [], {nature: 'sunday'}],
  // A Dedication takes only a Preface of the Lord; an Advent Mass never that of Our Lady.
  ['Creed, trinitate', '1951-11-18', '1951-03-25', 'dedicatione-basilicarum-ss-petri-pauli-apostolorum', 'duplex-majus-lord',
    [{key: 'pentecost-23', basis: 'lesser-sunday', nature: 'sunday'}]],
  ['no Creed, communis', '1950-12-13', '1951-03-25', 'advent-ember-wednesday', 'greater-feria',
    [octave('within-octave-immaculate-conception', 'within-octave-common')], {nature: 'feria', season: 'advent'}]
]) assert.equal(appointed(...input), expected, input.slice(0, 3).join(' '));
// A Mass that is neither the day's nor one it commemorates keeps its own Preface alone.
assert.equal(appointed('1951-07-31', '1951-03-25', 'votive-joseph', 'duplex-majus-other', [], {standing: 'option', own: 'sancto-ioseph'}), 'Creed, sancto-ioseph');

// These rules never act on another edition's file or Mass.
assert.throws(() => seating.resolveElements(ordinary, {}, {'proper-rite-context':
  {calendar: 'roman-1962', mass: 'pentecost-10', formId: 'main', properRows: []}}), /exact calendar/);
assert(!JSON.stringify(load(built, 'ordinary/roman-1962.json')).includes('pre-1955-'));

// The same through the day reader: a feria commemorated on St Joseph's feast,
// Rogation Monday, Passion Sunday and All Souls.
if (days) {
  const structure = load(days, 'propers/' + edition + '.json');
  const rubrics = load(days, 'rubrics/' + edition + '.json');
  const read = (date, key, form) => {
    const derived = model.derive({date, year: load(days, 'calendar/' + edition + '/' + date.slice(0, 4) + '.json'), rubrics});
    const request = {
      schema: state.STATE_SCHEMA, entrance: 'day', edition: {id: edition}, calendar: {id: edition},
      civilDate: date, requestedMode: 'missal', selectedReadableFormulary: {id: key}, ...(form ? {form} : {}),
      bible: {id: 'douay-rheims', numbering: 'vulgate'}, languages: {orations: 'en', ordinary: 'en'},
      options: {ordinary: true, legitimate: {}}, apparatus: {why: false, rubrics: true},
      coverage: [], unresolvedChoices: [], sourceHooks: []
    };
    return adapters.adaptDay({request, derived, structure, rubrics, ordinary});
  };
  const day = (date, key) => {
    const ids = new Set(read(date, key).events.map(event => event.id));
    return element => ids.has('ordinary-element/' + element);
  };
  const john = 'conclusio/in-principio-erat-verbum';
  const passion = day('2027-03-14', 'passion-sunday');
  assert(!passion('praeparatio/judica-me-deus') && !passion('oblatio/gloria-patri') && passion(john));
  const joseph = day('2027-03-19', 's-ioseph-sponsi-beatae-mariae-virginis');
  assert(joseph('praeparatio/judica-me-deus') && joseph('oblatio/gloria-patri') && !joseph(john));
  assert(!day('2027-05-03', 'invention-holy-cross')(john));
  // It follows the Postcommunion with every commemoration, and is said once.
  for (const [date, key] of [['2026-02-19', 'thursday-after-ash-wednesday'], ['2026-03-31', 'holy-tuesday']]) {
    const {events} = read(date, key);
    const at = events.findIndex(event => event.id === 'ordinary-element/' + OVER);
    assert.equal(events[at + 1].editionSlotLabel, 'Oratio super populum');
    assert.equal(events[at + 2].id, 'ordinary-element/conclusio/dominus-vobiscum-ite-missa-est');
    const post = events.findIndex(event => event.editionSlotLabel === 'Postcommunion');
    assert(post > 0 && post < at && events[post].orationGroups.length > 0, date);
    assert(!events[at + 1].properRiteExecution, 'the older book prints the ending itself');
  }
  assert(!day('2026-02-24', 's-matthiae-apostoli')(OVER));
  assert(day('2027-05-03', 'rogation-mass')(john));

  // Masses with several lessons: which prayers have "Flectamus genua", and what
  // stands between the Kyrie and the lesson before the Gospel.
  const lessons = (date, key, form) => {
    const events = read(date, key, form).events;
    const at = id => events.findIndex(event => event.id === 'ordinary-element/' + id);
    const part = event => {
      if (event.kind === 'ordinary-element') {
        return {'praeparatio/gloria-in-excelsis': 'Gloria', 'praeparatio/dominus-vobiscum-post-gloriam': 'greeting'}[
          event.id.replace('ordinary-element/', '')];
      }
      const cue = event.seat && event.seat.lessonPreparation;
      const more = event.orationGroups && event.orationGroups.length ? '+' : '';
      return event.kind === 'proper' ? event.editionSlotLabel + (cue ? cue.kneel ? ' (kneel)' : ' (Oremus)' : '') + more : null;
    };
    return events.slice(at('praeparatio/kyrie-eleison-repetitio') + 1, at('oblatio/rubrica-munda-cor-meum')).map(part).filter(Boolean);
  };
  assert.deepEqual(lessons('2026-02-25', 'lent-1-ember-wednesday'), ['Collect (kneel)', 'First Lesson', 'First Gradual',
    'greeting', 'Oratio (Oremus)+', 'Second Lesson', 'Tract']);
  const saturday = lessons('2026-02-28', 'lent-1-ember-saturday', 'longer');
  assert.equal(saturday.filter(one => one.endsWith('(kneel)')).length, 5);
  assert.deepEqual(saturday.slice(-6), ['Fifth Lesson', 'Hymn (Benedictus es)', 'greeting', 'Oratio (Oremus)+', 'Epistle', 'Tract']);
  assert.deepEqual(lessons('2026-05-30', 'pentecost-ember-saturday', 'longer').slice(-8), ['Fifth Lesson', 'Fifth Alleluia',
    'Gloria', 'greeting', 'Oratio (Oremus)+', 'Epistle', 'Tract', 'Sequence']);

  // A day opens the one form the book prints. The later book's shorter form stays reachable.
  for (const [date, key] of [['2026-02-28', 'lent-1-ember-saturday'], ['2026-05-30', 'pentecost-ember-saturday'],
    ['2026-12-19', 'advent-ember-saturday']]) {
    assert.equal(read(date, key).resolved.form, 'longer');
    assert(!read(date, key, 'shorter').events.some(event => event.id.startsWith('ordinary-element/')));
  }

  // The Passion begins at once. The prayers before the Gospel stand before its last part.
  for (const [date, key, name] of [['2026-03-29', 'palm-sunday', 'Matthew'], ['2026-03-31', 'holy-tuesday', 'Mark'],
    ['2026-04-01', 'holy-wednesday', 'Luke']]) {
    const {events} = read(date, key);
    const at = name => events.findIndex(event => event.editionSlotLabel === name || event.id === 'ordinary-element/oblatio/' + name);
    const first = at('Passion according to ' + name), last = at('Passion according to ' + name + ' (last part)');
    assert(first > at('Tract') && first < at('rubrica-munda-cor-meum'), key);
    assert.equal(last, at('dominus-sit-in-corde-meo') + 1, key);
    assert.equal(at('laus-tibi-christe') > last, true, key);
    assert.equal(at('dominus-vobiscum-ante-evangelium'), -1, key);
    for (const place of [first, last]) assert(events[place].seat.frameNote.text, key);
  }
  assert.equal(lessons('2026-04-01', 'holy-wednesday').join('; '), 'Collect (kneel); First Lesson; Gradual; greeting; ' +
    'Oratio (Oremus)+; Second Lesson; Tract; Passion according to Luke');

  // Another Gospel stands after the blessing with its own identity, and the
  // place is no longer open. St John is never beside it.
  const last = (date, key, form) => {
    const {events, ordinaryUnresolved} = read(date, key, form);
    const at = events.findIndex(event => event.id.startsWith('last-gospel/'));
    const open = ordinaryUnresolved.some(row => row.element === john);
    if (at < 0) return open ? 'open' : null;
    assert(!open && !events.some(event => event.id === 'ordinary-element/' + john));
    assert.equal(events[at - 1].id, 'ordinary-element/conclusio/benedicat-vos-omnipotens-deus');
    assert.equal(events[at].editionSlotLabel, 'Last Gospel');
    assert.equal(new Set(events.map(event => event.id)).size, events.length);
    return [events[at].id.split('/')[2], events[at].selected.references.join()].join(' ');
  };
  assert.equal(last('2027-03-19', 's-ioseph-sponsi-beatae-mariae-virginis'), 'passion-friday John 11:47-54');
  assert.equal(last('2026-10-18', 's-lucae-evangelistae'), 'pentecost-21 Matthew 18:23-35');
  assert.equal(last('2026-02-23', 's-petri-damiani-episcopi-confessoris-ecclesiae'), 'lent-1-monday Matthew 25:31-46');
  assert.equal(last('2026-05-31', 'trinity'), 'mass-of-the-first-sunday-after-pentecost Luke 6:36-42');
  assert.equal(last('2026-10-25', 'christ-the-king'), 'pentecost-22 Matthew 22:15-21');
  assert.equal(last('2026-12-25', 'nativitate-domini-octave', 'day'), 'epiphania-domini Matthew 2:1-12');
  assert.equal(last('2026-12-25', 'nativitate-domini-octave', 'dawn'), null);
  assert.equal(last('2026-12-27', 'third-day-within-octave-s-ioannis'), 'open');
  // The prayers of a commemorated day and of the Rogations stand in the Mass,
  // in order after the day's own.
  const placed = (date, key) => read(date, key).events.filter(event => event.orationGroups).map(event =>
    [event.editionSlotLabel, ...event.orationGroups.flatMap(group => group.members.map(one => one.id.split('/')[2]))].join(' '));
  const slots = owners => ['Collect', 'Secret', 'Postcommunion'].map(slot => slot + ' ' + owners);
  assert.deepEqual(placed('2026-10-25', 'christ-the-king'), slots('pentecost-22'));
  assert.deepEqual(placed('2027-04-25', 'litania-maior'), slots('easter-4 rogation-mass'));
  assert.deepEqual(placed('2028-05-24', 'vigil-of-the-ascension'), slots('rogation-mass commune-festorum-bmv'));
  assert.deepEqual(placed('2028-12-24', 'vigil-nativity-lord'), slots('advent-4'));
  assert.deepEqual(placed('2027-11-30', 's-andreae-apostoli'), slots('advent-1'));
  // The same days as the Scottish Directory of 1951 gives them.
  const variable = (date, key) => {
    const shown = day(date, key);
    return [shown('oblatio/credo-in-unum-deum') ? 'Creed' : 'no Creed', ordinary.appointments.find(one => one.variable === 'preface').options
      .map(one => one.id || one).filter(id => shown('praefatio/praefatio-' + id) || shown('praefatio/praefatio-de-' + id) ||
        shown('praefatio/praefatio-de-ss-' + id)).join()].join(', ');
  };
  for (const [date, key, expected] of [
    ['1951-01-18', 'cathedrae-s-petri-apostoli-romae', 'Creed, apostolis'], ['1951-05-08', 'apparition-saint-michael', 'Creed, ascensione'],
    ['1951-05-11', 'friday-after-octave-ascension', 'no Creed, ascensione'], ['1951-06-03', 'pentecost-3', 'Creed, sacro-corde'],
    ['1951-06-13', 's-antonii-padua-confessoris-ecclesiae-doctoris', 'Creed, communis'], ['1951-07-04', 'within-octave-saints-peter-paul', 'Creed, apostolis'],
    ['1951-07-09', 'pentecost-8', 'no Creed, communis'], ['1951-08-10', 's-laurentii-martyris', 'no Creed, communis'],
    ['1951-11-05', 'within-octave-all-saints', 'Creed, communis'], ['1951-12-13', 's-luciae-virginis-martyris', 'Creed, beata-maria-virgine']
  ]) assert.equal(variable(date, key), expected, date);
  // Palm Sunday: the note tells the private Mass from the one after the procession.
  const palms = read('2027-03-21', 'palm-sunday');
  const palmGospel = palms.events.find(event => event.id.startsWith('last-gospel/'));
  assert.equal(palmGospel.id.split('/')[2], 'blessing-of-palms');
  assert.match(palmGospel.seat.frameNote.text, /private Masses.*follows the procession ends with St John/);
  assert(palms.ordinaryUnresolved.some(row => row.element === john));
  assert.equal(last('2027-05-03', 'invention-holy-cross'), 'rogation-mass Luke 11:5-13');
  const owners = (date) => model.derive({date, rubrics,
    year: load(days, 'calendar/' + edition + '/' + date.slice(0, 4) + '.json')}).options[0].orations.low_mass.map(row => row.source_key);
  // The Vigil of St Thomas on an Ember Day gives way to no feast, and a double of
  // the second class admits no private Mass of a vigil.
  const choices = date => model.derive({date, rubrics,
    year: load(days, 'calendar/' + edition + '/' + date.slice(0, 4) + '.json')}).options[0].massChoices;
  const [ember] = choices('2026-12-19');
  assert.deepEqual(ember.among.map(row => row.id), ['principal', 'vigil']);
  assert(!ember.among.some(row => /feast/.test(row.why)));
  assert.deepEqual(choices('2026-08-22'), []);
  assert.equal(choices('2027-08-23').length, 1);
  // An Advent feria is commemorated with its Sunday's prayers and no last Gospel.
  assert.equal(last('2027-11-30', 's-andreae-apostoli'), null);
  assert.deepEqual(owners('2027-11-30'), ['s-andreae-apostoli', 'advent-1']);
  // 25 April and Rogation Tuesday commemorate the Litanies without their Gospel;
  // Christmas Eve on a Sunday commemorates the Sunday without its Gospel.
  for (const [date, key, kept] of [['2026-04-25', 'litania-maior', 'rogation-mass'],
    ['2027-05-04', 's-monicae-viduae', 'rogation-mass'], ['2028-12-24', 'vigil-nativity-lord', 'advent-4']]) {
    assert.equal(last(date, key), null);
    assert.deepEqual(owners(date), [key, kept]);
  }
}
