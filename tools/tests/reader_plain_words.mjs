// The words a reader meets: "Why this Mass" for a whole year of each missal,
// by the page's own functions, and the names given to the rubrics.
// node reader_plain_words.mjs ROOT DATA
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import zlib from 'node:zlib';
import { createRequire } from 'node:module';

const [root, data] = process.argv.slice(2);
const read = path => fs.readFileSync(`${root}/src/web/browser/${path}`, 'utf8');
const json = path => {
  const file = `${data}/structure/${path}`;
  return JSON.parse(fs.existsSync(file) ? fs.readFileSync(file, 'utf8') : zlib.gunzipSync(fs.readFileSync(file + '.gz')).toString('utf8'));
};
const Model = createRequire(import.meta.url)(`${root}/src/web/browser/liturgy/assembly-model.js`);
const TECHNICAL = /_|`|\b(?:rows?|records?|recensions?|formular(?:y|ies)|source-\w+|witness\w*|unresolved|unverified|seated|artifact|projection|repository|PDF|OCR|schema|keys?|undefined|null|NaN)\b|\d{4}-\d\d-\d\d/;

const node = (tagName, own = '') => ({
  tagName, own, dataset: {}, children: [], className: '', setAttribute() {},
  appendChild(child) { this.children.push(child); return child; },
  get textContent() { return this.own + this.children.map(child => child.textContent).join(''); },
  set textContent(value) { this.own = String(value); this.children = []; }
});
const context = { console, URL, URLSearchParams, Intl, location: { search: '', href: 'https://example.test/' },
  document: { createElement: tag => node(tag), createTextNode: text => node('#text', text) } };
context.window = context;
vm.createContext(context);
vm.runInContext(read('shared/browser-core.js'), context);
vm.runInContext(read('liturgy/source-choice-controls.js'), context);
const page = read('liturgy/day-reader.js');
const between = (from, to) => {
  const start = page.indexOf(from), end = page.indexOf(to, start);
  assert.ok(start >= 0 && end > start, from);
  return page.slice(start, end);
};
context.Model = Model;
vm.runInContext(`(function () { const T = window.Triptych, Model = window.Model;
  ${(page.match(/const (?:WEEKDAY_NAMES|MONTHS)[^;]*;/g) || []).join('\n')}
  ${between('  function longDate(', '\n  }\n')}\n}
  ${between('  function reasoningParagraph(', '  function locationPrefix(')}
  window.why = reasoningApparatus; }());`, context);

const place = context.Triptych.rulePlace;
assert.equal(place('RG 12; RG 91 row 15'), 'General Rubrics 12, 91 (no. 15)');
assert.equal(place('RG 91 (the table has no row for a commemoration); RG 107-108'), 'General Rubrics 91, 107-108');
assert.equal(place('Bonn PDF 652–653 (printed pp. 548–549)'), 'Roman Missal, pp. 548–549');
assert.equal(place('Bonn PDF 161; Catholic Directory for Scotland 1951, 8 January'),
  'Catholic Directory for Scotland 1951, 8 January');
assert.equal(place('the Missal prints both formularies at this day'), '');
assert.equal(place(null), '');

const whyOn = (calendar, date) => {
  const rubrics = json(`rubrics/${calendar}.json`);
  const day = Model.derive({ date, rubrics, year: json(`calendar/${calendar}/${date.slice(0, 4)}.json`) });
  return day.options.map(branch => context.why(branch, rubrics).textContent);
};
let days = 0;
for (const calendar of ['roman-1962', 'roman-pre-1955', 'postconciliar']) {
  const rubrics = json(`rubrics/${calendar}.json`), year = json(`calendar/${calendar}/2026.json`);
  for (let date = '2026-01-01'; date < '2027-01-01'; date = Model.shift(date, 1)) {
    for (const branch of Model.derive({ date, rubrics, year }).options) {
      const said = context.why(branch, rubrics).textContent;
      assert.doesNotMatch(said, TECHNICAL, `${calendar} ${date}: ${said}`);
      assert.ok(said.length < 3000, `${calendar} ${date} is long: ${said.length}`);
      days += 1;
    }
  }
}
const [maternity] = whyOn('roman-1962', '2026-10-11');
assert.match(maternity, /Twentieth Sunday after Pentecost has this day\. Its rank: second-class Sunday\./);
assert.match(maternity, /Maternitatis .*falls on the same day, but ranks lower, and is commemorated\. Its prayers follow those of the Mass\./);
// A table of ranks that names several kinds of day does not leave the reader to guess.
assert.match(whyOn('postconciliar', '2026-05-14').join(' '), /The Ascension of the Lord has this day\. Its rank: solemnity\./);
assert.match(whyOn('postconciliar', '2026-02-18').join(' '), /Its rank: day that ranks above every feast\./);
assert.match(whyOn('roman-1962', '2026-04-06').join(' '), /Its rank: first-class day within an octave\./);
// A rubric of 1960 is never given as the rule of an older Missal.
assert.doesNotMatch(whyOn('roman-pre-1955', '2026-02-16').join(' '), /General Rubrics of the Missal 299/);
assert.match(whyOn('roman-1962', '2026-02-16').join(' '), /General Rubrics of the Missal 299/);
// A note of the records gives a reader its plain sentences, or nothing.
const T = context.Triptych;
assert.equal(T.plainNote('Held 1962 facsimile, printed p. 499. Read by this lane on 2026-08-02.'), 'Roman Missal 1962, p. 499.');
assert.equal(T.plainNote('Source row seq 11 of the verified artifact.'), '');
assert.equal(T.plainNote(null), '');
assert.equal(T.bookLabel('Missale Romanum (1922), Latin facsimile'), 'Missale Romanum (1922)');
const report = (targets, here) => ({ counts: { occurrences: targets }, languages: [{ lang: 'la', targets, occurrences: targets,
  available_targets: here, available: here, exact_target: here, relationships: {}, witnesses: [] }] });
assert.equal(T.coverageNoticeText(report(8, 8), 'la'), 'All 8 texts proper to this Mass are here in Latin.');
assert.match(T.coverageNoticeText(report(8, 5), 'la'), /^5 of 8 texts proper to this Mass are here in Latin\./);
assert.equal(T.coverageNoticeText(report(8, 0), 'la'), 'None of the 8 texts proper to this Mass is here in Latin.');

const rank = context.TriptychSourceChoiceControls.dayRank;
assert.equal(rank({ class: 'I', nature: 'vigil-or-octave-day', name: 'Vigil of the Nativity of the Lord' }), 'First-class vigil');
assert.equal(rank({ class: 'I', nature: 'vigil-or-octave-day', name: 'Octave Day of the Nativity' }), 'First-class octave day');
assert.equal(rank({ nature: 'solemnity-or-sunday', name: 'The Ascension of the Lord' }), 'Solemnity');
assert.equal(rank({ nature: 'solemnity-or-sunday', name: 'First Sunday of Advent' }), 'Sunday');
assert.equal(rank({ grade: 'Duplex majus', nature: 'feast' }), 'Duplex majus');

// What the page prints of the Order of Mass and its books, and of a Mass with no Order.
let notes = 0;
const plain = (text, where) => { assert.doesNotMatch(String(text), TECHNICAL, `${where}: ${text}`); notes += 1; };
const walk = (value, see) => {
  if (Array.isArray(value)) value.forEach(one => walk(one, see));
  else if (value && typeof value === 'object') { see(value); Object.values(value).forEach(one => walk(one, see)); }
};
for (const calendar of ['roman-1962', 'roman-pre-1955', 'postconciliar']) {
  const file = json(`ordinary/${calendar}.json`);
  assert.ok(file.public_note, calendar);
  plain(file.public_note, calendar);
  for (const witness of file.translations) {
    plain(witness.public_label || witness.label, calendar);
    plain(witness.public_note || witness.caution, calendar);
  }
  file.absences.forEach(row => plain(row.label, row.key));
  file.variants.forEach(row => plain(row.public_note, row.group));
  walk(file, one => { if (one.reading_note) plain(one.reading_note, one.key || calendar); });
  const packs = `${data}/structure/propers/mass-packs/${calendar}`;
  for (const name of fs.readdirSync(packs)) {
    walk(JSON.parse(zlib.gunzipSync(fs.readFileSync(`${packs}/${name}`))), one => {
      const frame = one.ordinary_frame;
      if (frame?.basis) plain(frame.public_note || T.plainNote(frame.basis), one.key);
    });
  }
}
// The older books without a calendar keep every caution that their files give.
for (const { calendar } of json('ordinary/index.json').calendars) {
  const file = json(`ordinary/${calendar}.json`);
  if (!file.public_note) assert.equal(T.plainNote(file.advisory), file.advisory.trim(), calendar);
  for (const witness of file.translations) {
    if (!witness.caution || witness.public_note) continue;
    assert.ok(!witness.public_label, `${calendar}: ${witness.label}`);
    assert.equal(T.plainNote(witness.caution), witness.caution.trim(), calendar);
  }
}
const editions = json('ordinary/editions.json');
editions.not_listed.forEach(row => plain(row.reason, row.subject));
json('propers/index.json').missals.forEach(row => plain(row.edition_qualification, row.id));
console.log(JSON.stringify({ status: 'pass', days, notes }));
