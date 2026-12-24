#!/usr/bin/env node
import { readProductJSON } from './_product_data.cjs';

/* Real production-data checks for the pure two-side Proper comparison. */

import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { createRequire } from 'node:module';
import test from 'node:test';

const ROOT = resolve(import.meta.dirname, '../..');
const require = createRequire(import.meta.url);
const Assembly = require(resolve(ROOT, 'src/web/browser/liturgy/assembly-model.js'));
const Adapters = require(resolve(ROOT, 'src/web/browser/liturgy/reader-state-adapters.js'));
const Comparison = require(resolve(ROOT, 'src/web/browser/liturgy/reader-comparison.js'));
const DATA = 'src/web/data/structure/';
const FIXTURES = 'tools/tests/fixtures/liturgy-reader-comparison/v1/';

function json(path) { return readProductJSON(ROOT, path); }
function fixture(id) { return json(FIXTURES + id + '.json'); }
function clone(value) { return structuredClone(value); }

function dayInput(spec) {
  const template = json('tools/tests/fixtures/liturgy-reader-state/v1/day-roman-1962-2026-08-02.json').requested;
  const comparison = spec.comparison;
  const date = comparison.anchor.civilDate;
  return {
    comparison,
    sides: comparison.sides.map((side) => {
      const id = side.edition.id;
      const request = clone(template);
      request.civilDate = date;
      request.edition = { id };
      request.calendar = { id: side.calendar.id };
      request.requestedMode = 'read';
      delete request.selectedReadableFormulary;
      const derived = Assembly.derive({
        date,
        year: json(DATA + 'calendar/' + side.calendar.id + '/2026.json'),
        rubrics: json(DATA + 'rubrics/' + side.calendar.id + '.json')
      });
      return {
        id: side.id,
        result: Adapters.adaptDay({
          request, derived, structure: json(DATA + 'propers/' + id + '.json')
        })
      };
    })
  };
}

function propersInput(spec) {
  const template = json('tools/tests/fixtures/liturgy-reader-state/v1/propers-roman-1962-advent-1.json').requested;
  const comparison = spec.comparison;
  return {
    comparison,
    sides: comparison.sides.map((side) => {
      const id = side.edition.id;
      const request = clone(template);
      request.edition = { id };
      request.formulary = { id: side.formulary.id, type: 'seasonal' };
      request.languages = { orations: side.languages.orations };
      request.requestedMode = 'read';
      return {
        id: side.id,
        result: Adapters.adaptPropers({
          request, structure: json(DATA + 'propers/' + id + '.json')
        })
      };
    })
  };
}

function checkFixture(spec, input, view) {
  assert.equal(spec.schema, 'triptych-liturgy-reader-comparison-fixture/v1');
  for (const path of spec.basis.paths) assert.ok(json(path));
  assert.equal(view.schema, 'triptych-liturgy-reader-comparison/v1');
  assert.deepEqual(view.anchor, spec.comparison.anchor);
  assert.equal(view.dimension, spec.comparison.dimension);
  assert.equal(view.units.length, spec.expected.unitCount);
  assert.deepEqual(view.calendarResults && view.calendarResults.map((row) => ({
    id: row.id, winner: row.calendarResult.winner, formulary: row.resolved.formulary
  })), spec.expected.calendar);
  assert.deepEqual(view.sides.map((side) => side.id), spec.comparison.sides.map((side) => side.id));
  for (const side of input.sides) {
    assert.strictEqual(view.sides.find((row) => row.id === side.id).result, side.result);
    const missing = view.units.filter((unit) => unit.sides.find((row) => row.id === side.id)
      .status === 'no-event-in-selected-formulary').map((unit) => unit.semanticSlot);
    const unavailable = view.units.filter((unit) => unit.sides.find((row) => row.id === side.id)
      .status === 'text-unavailable').map((unit) => unit.semanticSlot);
    assert.deepEqual(missing, spec.expected.oneSided[side.id]);
    assert.deepEqual(unavailable, spec.expected.textUnavailable[side.id]);
  }
  for (const unit of view.units) assert.equal(unit.relation, 'functional-slot-only');
}

test('Day resolves each calendar and shows one-sided Proper events separately from missing text', () => {
  const spec = fixture('day-2026-11-22');
  const input = dayInput(spec);
  const before = JSON.stringify(input);
  const view = Comparison.compare(input);
  checkFixture(spec, input, view);
  assert.equal(view.entrance, 'day');
  assert.notEqual(view.calendarResults[0].resolved.formulary,
    view.calendarResults[1].resolved.formulary);
  assert.equal(view.units.find((unit) => unit.semanticSlot === 'gradual').sides[1].event, null);
  assert.equal(view.units.find((unit) => unit.semanticSlot === 'collect').sides[1]
    .event.selected.availability, 'unavailable');
  for (const unit of view.units) {
    for (const cell of unit.sides) {
      if (cell.event) {
        assert.equal(cell.event.semanticSlot.identity.id, unit.semanticSlot);
        assert.ok(cell.event.sourceHooks.length > 0);
      }
    }
  }
  assert.equal(JSON.stringify(input), before, 'comparison does not mutate independently derived sides');
});

test('source order does not decide functional-slot pairing', () => {
  const input = dayInput(fixture('day-2026-11-22'));
  const expected = Comparison.compare(input).units.map((unit) => ({
    slot: unit.semanticSlot,
    ids: unit.sides.map((side) => side.event && side.event.id)
  }));
  input.sides[1].result.events.reverse();
  const actual = Comparison.compare(input).units.map((unit) => ({
    slot: unit.semanticSlot,
    ids: unit.sides.map((side) => side.event && side.event.id)
  }));
  assert.deepEqual(actual, expected);
});

test('Propers keeps its date-independent formulary and distinguishes untranslated orations', () => {
  const spec = fixture('propers-roman-1962-advent-1-orations');
  const input = propersInput(spec);
  const view = Comparison.compare(input);
  checkFixture(spec, input, view);
  assert.equal(view.entrance, 'propers');
  assert.equal(view.calendarResults, null);
  for (const slot of spec.expected.textUnavailable.en) {
    const unit = view.units.find((row) => row.semanticSlot === slot);
    assert.equal(unit.sides[0].status, 'text-held');
    assert.equal(unit.sides[1].event.selected.reason, spec.expected.unavailableReason);
  }
  assert.ok(view.units.every((unit) => unit.sides.every((side) => side.event)));
  assert.deepEqual(view.sides.map((side) => side.result.request.civilDate), [null, null]);
});

test('mismatched anchors and unsupported correspondence fail closed', () => {
  const day = dayInput(fixture('day-2026-11-22'));
  day.comparison.anchor.civilDate = '2026-11-29';
  assert.throws(() => Comparison.compare(day), /independently resolve the anchored calendar/);

  const propers = propersInput(fixture('propers-roman-1962-advent-1-orations'));
  propers.sides[1].result.resolved.edition = 'postconciliar';
  assert.throws(() => Comparison.compare(propers), /edition does not match/);

  const mixed = propersInput(fixture('propers-roman-1962-advent-1-orations'));
  mixed.sides[1].result.request.bible = { id: 'king-james-version' };
  assert.throws(() => Comparison.compare(mixed), /same edition, form, formulary, Bible/);
});

test('the same part twice, or a choice without texts, cannot be paired by position', () => {
  const spec = fixture('day-2026-11-22');
  const duplicate = dayInput(spec);
  duplicate.sides[0].result.events.push(clone(duplicate.sides[0].result.events[0]));
  assert.throws(() => Comparison.compare(duplicate), /duplicate Proper slot/);

  const choice = dayInput(spec);
  choice.sides[0].result.events[0].kind = 'proper-choice';
  assert.throws(() => Comparison.compare(choice), /only resolved Proper events/);

  const open = dayInput(spec);
  open.sides[0].result.unresolvedChoices.push({ id: 'unresolved' });
  assert.throws(() => Comparison.compare(open), /choices that remain unresolved/);
});

test('a part with no known slot has a row of its own, beside its namesake where there is one', () => {
  const spec = fixture('day-2026-11-22');
  const input = dayInput(spec);
  const [left, right] = input.sides.map((side) => side.result.events);
  const sequence = (event, id) => Object.assign(clone(event), { id, editionSlotLabel: 'Sequence',
    heading: null, semanticSlot: { state: 'edition-local-unmapped' } });
  const at = (events) => events.findIndex((event) => event.semanticSlot.identity?.id === 'gospel');
  left.splice(at(left), 0, sequence(left[0], 'proper/left/sequence'));
  const alone = Comparison.compare(input);
  const row = alone.units.find((unit) => unit.label === 'Sequence');
  assert.equal(row.relation, 'printed-name-only');
  assert.equal(row.semanticSlot, null);
  assert.equal(row.sides[1].status, 'no-event-in-selected-formulary');
  assert.equal(alone.units.findIndex((unit) => unit === row) + 1,
    alone.units.findIndex((unit) => unit.semanticSlot === 'gospel'));
  assert.equal(alone.units.length, spec.expected.unitCount + 1);

  right.splice(at(right), 0, sequence(right[0], 'proper/right/sequence'));
  const both = Comparison.compare(input).units.filter((unit) => unit.label === 'Sequence');
  assert.equal(both.length, 1);
  assert.ok(both[0].sides.every((cell) => cell.event));
});

test('one part under two names has one row', () => {
  const input = dayInput(fixture('day-2026-11-22'));
  ['Easter Proclamation (Exsultet)', 'Exsultet (Praeconium paschale)'].forEach((name, index) => {
    const events = input.sides[index].result.events;
    events.unshift(Object.assign(clone(events[0]), { id: 'proper/' + index + '/exsultet', editionSlotLabel: name,
      heading: null, semanticSlot: { state: 'edition-local-unmapped' } }));
  });
  const row = Comparison.compare(input).units[0];
  assert.equal(row.label, 'Exsultet');
  assert.deepEqual(row.sides.map((cell) => cell.event.editionSlotLabel),
    ['Easter Proclamation (Exsultet)', 'Exsultet (Praeconium paschale)']);
});

test('only a whole record with no part of unknown place shows that a Mass lacks a part', () => {
  const input = dayInput(fixture('day-2026-11-22'));
  const result = input.sides[1].result;
  const gradual = () => Comparison.compare(input).units.find((unit) => unit.semanticSlot === 'gradual').sides[1];
  result.coverage = [{ scope: 'formulary:mass', completeness: 'complete', reasons: [] }];
  assert.equal(gradual().known, true);
  result.events.push(Object.assign(clone(result.events[0]), { id: 'proper/unknown', editionSlotLabel: 'Unknown part',
    heading: null, semanticSlot: { state: 'edition-local-unmapped' } }));
  assert.equal(gradual().known, undefined);
  result.events.pop();
  result.coverage = [{ scope: 'formulary:mass', completeness: 'partial', reasons: [{ kind: 'partial-recension' }] }];
  assert.equal(gradual().known, undefined);
  // Every Mass has a Collect, so its absence says only that the record is not whole.
  result.coverage = [{ scope: 'formulary:mass', completeness: 'complete', reasons: [] }];
  result.events = result.events.filter((event) => event.semanticSlot.identity.id !== 'collect');
  assert.equal(Comparison.compare(input).units.find((unit) => unit.semanticSlot === 'collect').sides[1].known, undefined);
});

test('a part said twice in one Mass is not called missing beside its second place', () => {
  const input = dayInput(fixture('day-2026-11-22'));
  const events = input.sides[0].result.events;
  const collect = events.find((event) => event.semanticSlot.identity.id === 'collect');
  events.push(Object.assign(clone(collect), { id: collect.id + '-again' }));
  const rows = Comparison.compare(input).units.filter((unit) => unit.semanticSlot === 'collect');
  assert.deepEqual(rows.map((row) => row.key), ['collect', 'collect/2']);
  assert.equal(rows[1].sides[1].elsewhere, true);
});

test('a choice left open inside a Mass is set out, and a choice made is followed', () => {
  const input = dayInput(fixture('day-2026-11-22'));
  const result = input.sides[0].result;
  const at = result.events.findIndex((event) => event.semanticSlot.identity.id === 'collect');
  const member = result.events[at];
  const choice = { id: 'proper-choice/collect', kind: 'proper-choice', group: 'collect',
    selection: { state: 'required' }, options: [{ id: 'first', events: [member] },
      { id: 'second', events: [Object.assign(clone(member), { id: 'proper/other' })] }] };
  result.events[at] = choice;
  result.unresolvedChoices.push({ id: choice.id, kind: 'unresolved-authorized-choice' });
  const cell = () => Comparison.compare(input).units.find((unit) => unit.semanticSlot === 'collect').sides[0];
  assert.equal(cell().status, 'choice-open');
  assert.equal(cell().event, choice);
  choice.selection = { state: 'selected', option: 'second' };
  result.unresolvedChoices.pop();
  assert.equal(cell().event.id, 'proper/other');
  assert.equal(cell().others, choice);
});

test('a calendar that keeps the day alike everywhere stands beside one that divides it', () => {
  const input = dayInput(fixture('day-2026-11-22'));
  input.comparison = clone(input.comparison);
  input.comparison.anchor.territorialContext = 'epiphany-january-6';
  input.sides[0].result.request.calendar.territory = { id: 'epiphany-january-6' };
  assert.ok(Comparison.compare(input).units.length);
  input.sides[1].result.request.calendar.territory = { id: 'epiphany-transferred-to-sunday' };
  assert.throws(() => Comparison.compare(input), /independently resolve the anchored calendar/);
});
