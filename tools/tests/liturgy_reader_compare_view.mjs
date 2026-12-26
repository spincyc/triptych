#!/usr/bin/env node

/* Focused Compare presentation checks, including unavailable-text isolation. */

import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { resolve } from 'node:path';
import test from 'node:test';

const require = createRequire(import.meta.url);
const View = require(resolve(import.meta.dirname,
  '../../src/web/browser/liturgy/reader-compare-view.js'));

class Node {
  constructor(tag, className, value) {
    this.tag = tag;
    this.className = className || '';
    this.textContent = value || '';
    this.children = [];
    this.dataset = {};
  }
  appendChild(child) { this.children.push(child); return child; }
}

const rendered = [];
globalThis.document = { createDocumentFragment() { return new Node('fragment'); } };
globalThis.Triptych = {
  el(tag, className, value) { return new Node(tag, className, value); },
  titleText(row) { return row.name; },
  rightsWords(value) { return value; },
  titleNode(tag, row, className) { return new Node(tag, className, row.name); },
  renderProper(proper, _bible, _fragments, options) {
    rendered.push({proper, options});
    return new Node('section', 'proper', proper.text);
  }
};

function event(id, slot, availability, reason = null) {
  return {
    id: `proper/${id}/mass/001`, kind: 'proper',
    semanticSlot: {state: 'mapped', identity: {id: slot}},
    editionSlotLabel: 'Collect',
    selected: {availability, language: 'la', reason},
    sourceHooks: [{kind: 'proper-structure', id: `${id}/mass/001`}]
  };
}

function input(entrance = 'day') {
  const latin = event('roman-1962', 'collect', 'held');
  const absent = event('postconciliar', 'collect', 'unavailable', 'latin-withheld');
  const left = {id: 'roman-1962', result: {request: {languages: {orations: 'la'}}}};
  const right = {id: 'postconciliar', result: {request: {languages: {orations: 'la'}}}};
  const units = [
    {semanticSlot: 'collect', relation: 'functional-slot-only', sides: [
      {id: left.id, status: 'text-held', event: latin},
      {id: right.id, status: 'text-unavailable', event: absent}
    ]},
    {semanticSlot: 'gradual', relation: 'functional-slot-only', sides: [
      {id: left.id, status: 'text-held', event: event('roman-1962', 'gradual', 'held')},
      {id: right.id, status: 'no-event-in-selected-formulary', event: null}
    ]}
  ];
  const view = {
    schema: 'triptych-liturgy-reader-comparison/v1', entrance,
    dimension: entrance === 'day' ? 'recension' : 'oration-language',
    anchor: entrance === 'day'
      ? {civilDate: '2026-11-22', territorialContext: 'universal'}
      : {correspondingFormulary: 'mass'},
    sides: [left, right],
    calendarResults: entrance === 'day' ? [
      {id: left.id,
        calendarResult: {calendar: left.id, winner: 'last-sunday-after-pentecost'},
        resolved: {formulary: 'mass'}},
      {id: right.id,
        calendarResult: {calendar: right.id, winner: 'christ-the-king'},
        resolved: {formulary: 'mass'}}
    ] : null,
    units
  };
  const sides = [left, right].map((side) => ({
    id: side.id, label: side.id === left.id ? 'Roman 1962' : 'Postconciliar',
    structure: {calendar: side.id, numbering: 'vulgate'},
    mass: {key: 'mass', name: 'Named Mass', propers: [{name: 'Collect', text: 'held'}]},
    bible: {id: 'douay-rheims'}, fragments: new Map()
  }));
  return {view, sides};
}

function textOf(node) {
  return node.textContent + node.children.map(textOf).join('');
}

test('Day presents calendar differences before slot pairs and separates absent events from unavailable text', () => {
  rendered.length = 0;
  const result = View.render(input());
  assert.deepEqual(result.semanticIds, [
    'compare/calendar-result', 'compare/proper/collect', 'compare/proper/gradual'
  ]);
  assert.deepEqual(result.contents.map((one) => one.element.dataset.semanticLocation),
    result.semanticIds);
  assert.equal(result.fragment.children[1].className, 'compare-calendar-results');
  // One name on both sides says by itself that the celebration is the same.
  assert.doesNotMatch(textOf(result.fragment.children[1]), /calendars keep/);
  assert.match(textOf(result.fragment), /The Latin wording of this collect has not been confirmed yet, so none is shown\./);
  assert.match(textOf(result.fragment), /Nothing from the Postconciliar is set beside this here\./);
  assert.equal(rendered.length, 2, 'only held cells reach the production text renderer');
  assert.ok(rendered.every((one) => one.options.orations === 'la'));
});

test('an empty side says no more than its record shows', () => {
  const said = (change) => {
    const one = input();
    change(one, one.view.units[1], one.sides[1]);
    return textOf(View.render(one).fragment.children.filter((node) => node.className === 'compare-unit')[1].children[1].children[1]);
  };
  assert.match(said((one, unit) => { unit.sides[1].known = true; }), /The Mass of this day in the Postconciliar has no gradual\./);
  assert.match(said((one, unit, side) => {
    Object.assign(unit, {key: 'part', label: 'First Blessing Prayer', semanticSlot: null, relation: 'printed-name-only'});
    side.before = 'Blessing and Imposition of Ashes';
  }), /In the Postconciliar a separate service stands before the Mass: Blessing and Imposition of Ashes\./);
  const weekday = (slot) => said((one, unit, side) => { unit.semanticSlot = slot; side.prayersToChoose = true; });
  assert.match(weekday('prayer-after-communion'), /prints no prayers for this weekday\. They are taken from another Mass/);
  assert.match(weekday('offertory-chant'), /Nothing from the Postconciliar is set beside this here\./);
});

test('a place is named in the words the reader is asked with', () => {
  const one = input();
  one.view.anchor.territorialContext = 'epiphany-january-6';
  one.place = 'Where the Epiphany is kept on 6 January';
  assert.match(textOf(View.render(one).fragment), /opened at this day, where the Epiphany is kept on 6 January\./);
});

test('one celebration under two names is said to be one', () => {
  const named = input();
  named.sides[1].mass.name = 'Another Mass';
  assert.doesNotMatch(textOf(View.render(named).fragment.children[1]), /calendars keep/);
  const [first, second] = named.view.calendarResults;
  second.calendarResult.winner = first.calendarResult.winner;
  assert.match(textOf(View.render(named).fragment.children[1]), /Both calendars keep the same celebration/);
});

test('each book is named once above the columns and no record is shown', () => {
  const named = input();
  named.sides[0].label = 'Roman Missal, 1962 typical edition';
  named.sides[0].shortLabel = '1962 typical edition';
  const result = View.render(named);
  const heads = result.fragment.children.filter((one) => one.className === 'compare-heads');
  assert.equal(heads.length, 1);
  assert.deepEqual(heads[0].children.map(textOf), ['Roman Missal, 1962 typical edition', 'Postconciliar']);
  const units = result.fragment.children.filter((one) => one.className === 'compare-unit');
  for (const unit of units) {
    assert.doesNotMatch(textOf(unit), /Roman Missal, 1962 typical edition/);
    assert.doesNotMatch(textOf(unit), /Record details|Edition slot|Source records|latin-withheld|mass\/001|modeled|mapped/);
  }
});

test('an unavailable side gives its recorded reason in words', () => {
  const reasons = {'not-publishable': /protected by its publisher’s rights/, 'not-sourced': /not been found in a source yet/,
    'absent-in-witness': /missing from the source chosen here/, unresolved: /not been confirmed yet/};
  for (const [availability, expected] of Object.entries(reasons)) {
    const one = input();
    one.sides[1].mass.propers[0].coverage = {languages: [{lang: 'la', availability}]};
    const cell = View.render(one).fragment.children.find((node) => node.className === 'compare-unit').children[1].children[1];
    assert.match(textOf(cell), expected);
  }
});

test('Propers comparison remains date-independent and its Contents contain only Proper pairs', () => {
  const props = input('propers');
  const projection = View.project(props.view);
  assert.equal(projection.calendars, null);
  const result = View.render(props);
  assert.deepEqual(result.semanticIds, ['compare/proper/collect', 'compare/proper/gradual']);
  assert.doesNotMatch(textOf(result.fragment), /The day in each calendar/);
});

test('view refuses mismatched side evidence, duplicate slots, and a held text without a source hook', () => {
  const wrong = input();
  wrong.view.units[0].sides[1].status = 'no-event-in-selected-formulary';
  assert.throws(() => View.project(wrong.view), /inconsistent side, event, or status/);

  const duplicate = input();
  duplicate.view.units.push(structuredClone(duplicate.view.units[0]));
  assert.throws(() => View.project(duplicate.view), /distinct mapped functional/);

  const missingSource = input();
  missingSource.view.units[0].sides[0].event.sourceHooks = [];
  assert.throws(() => View.render(missingSource), /source structure hook/);
});

test('Day sets out an open choice whole, and says where a part has another place', () => {
  const open = input();
  const [collect, gradual] = open.view.units;
  const held = collect.sides[0].event;
  open.sides[0].mass.propers.push({name: 'Collect', text: 'other'});
  const other = Object.assign(structuredClone(held), {id: 'proper/roman-1962/mass/002',
    sourceHooks: [{kind: 'proper-structure', id: 'roman-1962/mass/002'}]});
  Object.assign(collect, {key: 'collect', label: 'Collect'});
  collect.sides[0] = {id: 'roman-1962', status: 'choice-open', event: {id: 'proper-choice/collect',
    kind: 'proper-choice', options: [{id: 'first', events: [held]}, {id: 'second', events: [other]}]}};
  Object.assign(gradual, {key: 'proper/roman-1962/mass/001', label: 'Sequence', semanticSlot: null,
    relation: 'printed-name-only'});
  gradual.sides[1].elsewhere = true;
  rendered.length = 0;
  const result = View.render(open);
  assert.deepEqual(result.contents.slice(1).map((one) => [one.id, one.label]),
    [['compare/proper/collect', 'Collect'], ['compare/part/proper/roman-1962/mass/001', 'Sequence']]);
  assert.match(textOf(result.fragment), /One of these is used\./);
  assert.deepEqual(rendered.slice(0, 2).map((one) => one.proper.text), ['held', 'other']);
  assert.match(textOf(result.fragment), /Its Sequence has another place in this Mass\./);
});
