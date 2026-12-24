#!/usr/bin/env node

/* Source-honest Study projection and browser element composition. */

import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { resolve } from 'node:path';
import test from 'node:test';
import vm from 'node:vm';

const require = createRequire(import.meta.url);
const ROOT = resolve(import.meta.dirname, '../..');
const Study = require(resolve(ROOT, 'src/web/browser/liturgy/reader-study-view.js'));

class Node {
  constructor(tag, className, value) {
    this.tag = tag;
    this.tagName = tag.toUpperCase();
    this.parentNode = null;
    this.nodeType = tag === 'fragment' ? 11 : 1;
    this.className = className || '';
    this.textContent = value || '';
    this.children = [];
    this.dataset = {};
  }
  appendChild(child) { child.parentNode = this; this.children.push(child); return child; }
  after(node) {
    const parent = this.parentNode;
    node.parentNode = parent;
    parent.children.splice(parent.children.indexOf(this) + 1, 0, node);
  }
  contains(node) { return this === node || this.children.some((child) => child.contains(node)); }
  querySelectorAll(selector) {
    assert.ok(['[data-semantic-event-id]', '.witness-readings'].includes(selector));
    const matches = child => selector === '.witness-readings' ?
      child.className === 'witness-readings' : child.dataset.semanticEventId;
    return this.children.flatMap(child => [
      ...(matches(child) ? [child] : []), ...child.querySelectorAll(selector)
    ]);
  }
  get firstChild() { return this.children[0] || null; }
  insertBefore(child, before) {
    const index = this.children.indexOf(before);
    this.children.splice(index < 0 ? this.children.length : index, 0, child);
    return child;
  }
}

/** The reader's own words for a book and a page, from the shared script. */
const Core = (() => {
  const window = {location: {search: '', href: 'https://example.test/'}};
  vm.runInNewContext(readFileSync(resolve(ROOT, 'src/web/browser/shared/browser-core.js'), 'utf8'),
    {window, console, URL, URLSearchParams});
  return window.Triptych;
})();

globalThis.document = {createDocumentFragment() { return new Node('fragment'); }};
globalThis.Triptych = {el(tag, className, value) {
  return new Node(tag, className, value);
}};

function fixture(name) {
  const data = JSON.parse(readFileSync(resolve(ROOT,
    `tools/tests/fixtures/liturgy-reader-state/v1/${name}.json`), 'utf8'));
  return {
    entrance: data.requested.entrance,
    request: data.requested,
    resolved: data.expected.resolved,
    calendarResult: data.expected.calendarResult,
    events: data.expected.events,
    coverage: data.expected.coverage,
    unresolvedChoices: data.expected.unresolvedChoices
  };
}

function textOf(node) {
  return node.textContent + node.children.map(textOf).join('');
}

function readingOf(result, prefix = '') {
  const fragment = document.createDocumentFragment();
  const contents = result.events.map((event) => {
    const element = Triptych.el('section', 'source-reading', 'HELD SOURCE BODY ' + event.id);
    element.dataset.semanticEventId = event.id;
    element.dataset.semanticLocation = prefix + event.id;
    fragment.appendChild(element);
    return {id: prefix + event.id, label: event.editionSlotLabel || event.id, element};
  });
  return {fragment, contents};
}

test('Day Study attaches calendar context before the unchanged source event sequence', () => {
  const result = fixture('day-roman-1962-2026-08-02');
  const projected = Study.project(result);
  assert.equal(projected.calendar.winner, 'pentecost-10');
  assert.equal(projected.calendar.date, '2026-08-02');
  assert.deepEqual(projected.events.map((one) => one.id), result.events.map((one) => one.id));
  const source = readingOf(result, 'branch/universal/');
  const first = source.contents[0].element;
  const originalText = textOf(first);
  const rendered = Study.attach({result, ...source, locationPrefix: 'branch/universal/'});
  assert.equal(rendered.fragment, source.fragment);
  assert.equal(rendered.contents, source.contents);
  assert.equal(rendered.fragment.children[1], first);
  assert.equal(rendered.semanticIds[0], 'branch/universal/' + result.events[0].id);
  assert.match(textOf(rendered.fragment.children[0]), /On Sunday,? 2 August 2026 this calendar appoints /);
  assert.match(textOf(first), new RegExp(originalText));
  assert.equal(first.dataset.semanticLocation, 'branch/universal/' + result.events[0].id);
  assert.equal(first.children[0].tag, 'aside');
  assert.match(textOf(first.children[0]), /^Study notes for /);
});

test('Study expands the attributed source readings alongside the affected prayer', () => {
  const result = fixture('propers-roman-1962-advent-1');
  const reading = readingOf(result);
  const comparison = Triptych.el('details', 'witness-readings');
  reading.contents[0].element.appendChild(comparison);
  Study.attach({result, ...reading});
  assert.equal(comparison.open, true);
});

function spokenOf(node) { return node.textContent + node.children.map(spokenOf).join(' '); }

test('each Proper note speaks in sentences and names no record', () => {
  const event = (id, label, selected) => ({
    id: 'proper/roman-1962/advent-2/' + id, kind: 'proper', editionSlotLabel: label,
    semanticSlot: {state: 'mapped', identity: {id: label.toLowerCase()}}, selected,
    sourceHooks: [{kind: 'proper-structure', id: 'roman-1962/advent-2/' + id}]
  });
  const result = {entrance: 'propers', calendarResult: null,
    request: {edition: {id: 'roman-1962'}}, resolved: {formulary: 'advent-2', form: 'main'},
    coverage: [{state: 'unavailable', scope: 'proper-original:la',
      reasons: [{kind: 'text-withheld', count: 2}]}], unresolvedChoices: [],
    events: [
      event('001', 'Introit', {kind: 'scripture', availability: 'held', bible: 'douay-rheims'}),
      event('002', 'Collect', {kind: 'composed', availability: 'held', language: 'la'}),
      event('003', 'Secret', {kind: 'composed', availability: 'unavailable', language: 'en', reason: 'rights-restricted'}),
      event('004', 'Postcommunion', {kind: 'composed', availability: 'held', language: 'en', sourceId: 'hand-missal'})
    ]};
  const unit = (language, availability, relationship, collation) => ({
    languages: [{lang: language, availability, relationship, collation}]});
  const structure = {calendar: 'roman-1962', masses: [{key: 'advent-2', name: 'Second Sunday of Advent',
    missal_witness_links: [{edition_label: 'Missale Romanum (1962), Latin facsimile', language: 'la',
      locus: 'Collect (artifact p. 84)', url: 'https://example.org/missal.pdf#page=84'}],
    propers: [
      {name: 'Introit', citations: [
        {book: 'Isaiah', ref: 'Isaiah 30:30', numbering: null, loci: {}},
        {book: 'Psalms', ref: 'Psalm 79:2', numbering: 'vulgate', loci: {
          vulgate: [{chapter: 79, first: 2, last: 2}], hebrew: [{chapter: 80, first: 1, last: 1}]}}]},
      {name: 'Collect', coverage: unit('la', 'available', 'exact-target', 'collated'),
        latin: {provenance: {verification_locator: 'printed p. 3, no. 9; artifact PDF p. 84',
          source_id: 'passage.latin-collect',
          transformations: ['remove stress accents', 'join printed line wraps', 'correct Dómium to Dóminum (concluding-formula)']}}},
      {name: 'Secret', coverage: unit('en', 'not-publishable', 'unresolved', 'unresolved')},
      {name: 'Postcommunion', coverage: unit('en', 'available', 'historical-antecedent', 'unresolved'),
        translations: [{source_id: 'hand-missal', source_label: 'A Hand Missal (1945 printing)', rights: 'public-domain'}]}
    ]}]};
  const helpers = {titleText: row => row.name || row.label, missalLabel: row => row.edition, languageName: code => ({en: 'English', la: 'Latin'}[code]),
    missalWitnessLinks: mass => mass.missal_witness_links, plainNote: Core.plainNote, bookLabel: Core.bookLabel};
  Object.assign(Triptych, helpers);
  try {
    const rendered = Study.attach({result, ...readingOf(result), structure,
      missal: {id: 'roman-1962', edition: 'Roman Missal, 1962 typical edition'},
      bible: {id: 'douay-rheims', label: 'Douay-Rheims (Challoner)'}});
    const [overview, ...hosts] = rendered.fragment.children;
    const notes = hosts.map(host => host.children[0]);
    const said = notes.map(spokenOf);
    assert.match(said[0], /Taken from Isaiah 30:30 and Psalm 79:2, in the Vulgate numbering\. In the Hebrew numbering this is Psalm 80:1\./);
    assert.match(said[0], /words shown are those of the Douay-Rheims \(Challoner\)/);
    assert.match(said[0], /See this Mass on the printed page: /);
    assert.match(said[1], /text of the Roman Missal, 1962 typical edition, compared with the printed page \(p\. 3, no\. 9; page 84 of the scan\)/);
    assert.match(said[1], /In the Latin here accents are left out\. +The printed “Dómium” is corrected to “Dóminum”\./);
    assert.match(said[1], /See it on the printed page: +Missale Romanum \(1962\), Collect \(page 84 of the scan\)/);
    assert.match(said[1], /More about the source: +its entry in the Source Library/);
    assert.match(said[2], /protected by its publisher’s rights/);
    assert.match(said[3], /taken from A Hand Missal\. It is a historical translation/);
    said.concat(textOf(overview)).forEach((text) => {
      assert.doesNotMatch(text, /proper\/|proper-structure|proper-original|rights-restricted|passage\.|artifact|record|join printed/);
    });
    notes.forEach((note, at) => assert.equal(note.dataset.studyEventId, result.events[at].id));
    assert.match(textOf(overview), /2 texts cannot be printed here in Latin because the wording is protected\./);
  } finally {
    Object.keys(helpers).forEach(name => { delete Triptych[name]; });
  }
});

test('Propers Study names its date-independent boundary without a calendar result', () => {
  const result = fixture('propers-roman-1962-advent-1');
  const rendered = Study.attach({result, ...readingOf(result)});
  assert.deepEqual(rendered.semanticIds, result.events.map((one) => one.id));
  assert.match(textOf(rendered.fragment.children[0]), /opened by its name, not by a date/);
  assert.doesNotMatch(textOf(rendered.fragment.children[0]), /this calendar appoints/);
  assert.match(textOf(rendered.fragment), /HELD SOURCE BODY/);
});

test('unavailable bodies never enter Study while rights, absence, seat, and source remain', () => {
  const result = fixture('day-roman-1962-2026-08-02');
  result.events[1].selected = {
    kind: 'composed', availability: 'unavailable',
    language: 'en', rights: 'rights-restricted', reason: 'translation-missing',
    text: 'PROTECTED WORDS MUST NOT ESCAPE'
  };
  result.events[1].seat = {
    id: 'unplaced/source', placement: 'unseated',
    region: 'before-frame', basis: 'explicit source placement'
  };
  result.coverage.push({state: 'unavailable', scope: 'selected-translation',
    reasons: [{kind: 'text-withheld', basis: 'specific witness restriction'}]});
  result.unresolvedChoices.push({id: 'choice-1', reason: 'two source options',
    options: [{id: 'one'}, {id: 'two'}], sourceHooks: []});
  const projected = Study.project(result);
  assert.ok(!('text' in projected.events[1].selected));
  assert.equal(projected.events[1].selected.rights, 'rights-restricted');
  assert.equal(projected.events[1].selected.reason, 'translation-missing');
  assert.equal(projected.events[1].seat.basis, 'explicit source placement');
  const rendered = Study.attach({result, ...readingOf(result)});
  const output = textOf(rendered.fragment);
  assert.doesNotMatch(output, /PROTECTED WORDS MUST NOT ESCAPE/);
  assert.match(output, /The en wording is protected by its publisher’s rights, so it cannot be printed here\./);
  assert.match(output, /does not say exactly where in the Mass this belongs/);
  assert.match(output, /Choices left open/);
  assert.doesNotMatch(output, /rights-restricted|translation-missing|explicit source|witness restriction|source options/);
  assert.deepEqual(rendered.semanticIds, result.events.map((one) => one.id));
});

test('invalid identity and date claims fail closed', () => {
  const repeated = fixture('day-roman-1962-2026-08-02');
  repeated.events.push(structuredClone(repeated.events[0]));
  assert.throws(() => Study.project(repeated), /distinct stable identities/);

  const dated = fixture('propers-roman-1962-advent-1');
  dated.calendarResult = {date: '2026-08-02'};
  assert.throws(() => Study.project(dated), /date-independent/);

  const source = readingOf(dated);
  source.contents[0].element.dataset.semanticEventId = 'incorrect';
  assert.throws(() => Study.attach({result: fixture('propers-roman-1962-advent-1'),
    ...source}), /identities disagree/);
});

test('unrendered source placeholders and unresolved choice context do not invent bodies', () => {
  const result = fixture('day-roman-1962-2026-08-02');
  result.unresolvedChoices.push({id: 'held-choice', reason: 'source alternatives remain',
    options: [{id: 'first'}, {id: 'second'}], sourceHooks: []});
  const fragment = document.createDocumentFragment();
  const contents = [];
  const rendered = Study.attach({result, fragment, contents});
  assert.deepEqual(rendered.semanticIds, []);
  assert.deepEqual(rendered.contents, []);
  assert.match(textOf(fragment), /Choices left open/);
  assert.doesNotMatch(textOf(fragment), /HELD SOURCE BODY/);
});


test('Ordinary division Study apparatus follows its heading without nesting headings or duplicating IDs', () => {
  const result = fixture('day-roman-1962-2026-08-02');
  result.events[0].kind = 'ordinary-section';
  const source = readingOf(result);
  const heading = source.contents[0].element;
  heading.tag = 'h2';
  heading.tagName = 'H2';
  const original = textOf(heading);
  const ids = result.events.map(one => one.id);
  const rendered = Study.attach({result, ...source});
  assert.equal(textOf(heading), original);
  assert.deepEqual(heading.children, []);
  assert.equal(rendered.fragment.children[1], heading);
  const apparatus = rendered.fragment.children[2];
  assert.equal(apparatus.tag, 'aside');
  assert.equal(apparatus.dataset.studyEventId, ids[0]);
  assert.equal(apparatus.dataset.semanticEventId, undefined);
  assert.deepEqual(rendered.semanticIds, ids);
  assert.deepEqual(rendered.contents.map(one => one.element.dataset.semanticEventId), ids);
});


test('Ordinary source events receive Study notes without adding Contents destinations', () => {
  const result = fixture('day-roman-1962-2026-08-02');
  const source = readingOf(result);
  result.events[1].kind = 'ordinary-element';
  const ordinary = source.contents[1].element;
  source.contents.splice(1, 1);
  const ids = source.contents.map(one => one.id);
  const rendered = Study.attach({result, ...source});
  assert.deepEqual(rendered.contents.map(one => one.id), ids);
  assert.equal(ordinary.children[0].tag, 'aside');
  assert.equal(ordinary.children[0].dataset.studyEventId, result.events[1].id);
  assert.doesNotMatch(textOf(ordinary.children[0]), /ordinary-element/);
});

test('a part of the Order of Mass says when it is left out, and a part with nothing to say stays unseen', () => {
  const result = fixture('day-roman-1962-2026-08-02');
  const source = readingOf(result);
  result.events[0].kind = 'ordinary-section';
  result.events[1].kind = 'ordinary-element';
  Object.assign(Triptych, {ordinaryElementIndex: () => new Map([[result.events[1].id, {kind: 'text', name: 'Psalm 42',
    conditions: [{kind: 'include-when-any', predicates: ['1962-psalm-42'], basis: 'as transcribed in ordinary.toml:12'}]}]])});
  try { Study.attach({result, ordinary: {}, ...source}); } finally { delete Triptych.ordinaryElementIndex; }
  const said = textOf(source.contents[1].element.children[0]);
  assert.match(said, /Left out in Masses for the dead, in the Masses of the season from Passion Sunday to Holy Thursday/);
  assert.doesNotMatch(said, /toml|1962-psalm-42/);
  const silent = source.contents[0].element.children[0];
  assert.equal(silent.hidden, true);
  assert.equal(textOf(silent), '');
});

test('a part the book leaves unnamed is named by what it is, never by its identifier', () => {
  for (const [kind, words] of [['heading', 'this heading'], ['rubric', 'this rubric'], [null, 'this part of the Mass']]) {
    const result = fixture('day-roman-1962-2026-08-02');
    const source = readingOf(result);
    const event = result.events[1];
    event.kind = 'ordinary-element';
    delete event.editionSlotLabel;
    delete event.name;
    const host = source.contents[1].element;
    source.contents.splice(1, 1);
    Object.assign(Triptych, {ordinaryElementIndex: () => new Map(kind ? [[event.id, {kind, name: null}]] : [])});
    try {
      Study.attach({result, ordinary: {}, ...source});
    } finally { delete Triptych.ordinaryElementIndex; }
    const heading = textOf(host.children[0]);
    assert.ok(heading.startsWith('Study notes for ' + words), heading.slice(0, 80));
    assert.ok(!heading.includes(event.id), 'the identifier is not on the page');
  }
});
