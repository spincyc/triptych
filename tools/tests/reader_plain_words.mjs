// The words a reader meets: "Why this Mass" for a whole year of each missal,
// by the page's own functions, and the names given to the rubrics.
// node reader_plain_words.mjs ROOT DATA
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import { createRequire } from 'node:module';

const [root, data] = process.argv.slice(2);
const read = path => fs.readFileSync(`${root}/src/web/browser/${path}`, 'utf8');
const json = path => JSON.parse(fs.readFileSync(`${data}/structure/${path}`, 'utf8'));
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
// A rubric of 1960 is never given as the rule of an older Missal.
assert.doesNotMatch(whyOn('roman-pre-1955', '2026-02-16').join(' '), /General Rubrics of the Missal 299/);
assert.match(whyOn('roman-1962', '2026-02-16').join(' '), /General Rubrics of the Missal 299/);
console.log(JSON.stringify({ status: 'pass', days }));
