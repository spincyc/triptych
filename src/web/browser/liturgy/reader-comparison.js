/* Semantic Proper comparison over two independently adapted reader results.
 * Calendar resolution, text selection, and source claims belong to the
 * existing adapters. This module pairs only their mapped functional slots.
 */

'use strict';

(function (root, factory) {
  const api = factory(
    typeof module === 'object' && module && module.exports
      ? require('./reader-state.js') : root.LiturgyReaderState
  );
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else root.LiturgyReaderComparison = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function (Contract) {
  if (!Contract) throw new Error('reader comparison requires the reader-state contract');

  // This is a display order for known functional slots, not an assertion that
  // different editions appoint the same text or celebrate the same feast.
  const SLOT_ORDER = Object.freeze([
    'entrance-antiphon', 'collect', 'reading-1', 'gradual',
    'responsorial-psalm', 'reading-2', 'gospel-acclamation', 'gospel',
    'offertory-chant', 'prayer-over-offerings', 'communion-antiphon',
    'prayer-after-communion'
  ]);
  const SLOT_SET = new Set(SLOT_ORDER);

  // Two books set out for one day are read as wholes, so every part has a row.
  // These are printed names of parts that stand where a known slot stands. They
  // place a part beside another; they do not say that the two are one text.
  const DAY_ORDER = Object.freeze(SLOT_ORDER.concat('prayer-over-people'));
  const DAY_PLACES = Object.freeze([
    [/^(?:First )?Lesson$/, 'reading-1'], [/^Second Lesson$/, 'reading-2'],
    [/^(?:Verse Before the Gospel|Greater Alleluia)$/, 'gospel-acclamation'],
    [/^Passion(?: according to \w+| of the Lord)?$/, 'gospel'],
    [/^(?:Oratio super populum|Prayer over the People)$/, 'prayer-over-people'],
    [/^Collect$/, 'collect'], [/^Prayer over the Offerings$/, 'prayer-over-offerings'],
    [/^Prayer after Communion$/, 'prayer-after-communion']
  ]);
  // What a Mass may be without. A record that lacks another part is only not whole.
  const MAY_LACK = Object.freeze(['gradual', 'responsorial-psalm', 'reading-2', 'offertory-chant', 'prayer-over-people']);
  // One part that two books print under two names, and the name it has here.
  const SAME_PARTS = Object.freeze({
    'Easter Proclamation (Exsultet)': 'Exsultet', 'Exsultet (Praeconium paschale)': 'Exsultet',
    'Blessing of the Fire': 'Blessing of the Fire', 'Blessing of the New Fire': 'Blessing of the Fire',
    'Blessing of Baptismal Water': 'Blessing of Baptismal Water',
    'Blessing of the Baptismal Water': 'Blessing of Baptismal Water',
    'Showing of the Holy Cross': 'Showing of the Cross', 'Showing of the Cross': 'Showing of the Cross'
  });

  function fail(message) { throw new Error('reader comparison: ' + message); }

  function ordered(value) {
    if (Array.isArray(value)) return value.map(ordered);
    if (value && typeof value === 'object') {
      const out = {};
      Object.keys(value).sort().forEach(function (key) { out[key] = ordered(value[key]); });
      return out;
    }
    return value;
  }

  function same(left, right) { return JSON.stringify(ordered(left)) === JSON.stringify(ordered(right)); }

  const SOURCE_COORDINATE_DIMENSIONS = Object.freeze(['translation-witness', 'bible-edition']);

  function withoutWitness(languages) {
    const rest = Object.assign({}, languages); delete rest.translationWitness; return rest;
  }

  function withoutOrations(languages) {
    const rest = Object.assign({}, languages);
    delete rest.orations;
    return rest;
  }

  // A reading comparison aligns functional slots. A separate source group whose
  // members are all edition-local stays in the side's original adapter evidence.
  function localProperChoice(event) {
    return event && event.kind === 'proper-choice' && event.options.length > 1 &&
      event.options.every(function (option) {
        if (option.omission) return option.events.length === 0;
        return option.events.length > 0 && option.events.every(function (member) {
          return member.kind === 'proper' && member.semanticSlot.state === 'edition-local-unmapped';
        });
      });
  }

  function selectedPropers(result, localChoices) {
    return result.events.reduce(function (events, event) {
      if (event && event.kind === 'proper') return events.concat([event]);
      if (localChoices && localChoices.has(event.id)) return events;
      const selected = event && event.kind === 'proper-choice' && event.selection &&
        event.selection.state === 'selected' && event.options.find(function (option) {
          return option.id === event.selection.option;
        });
      if (!selected) fail('only resolved Proper events can be aligned in this slice');
      return events.concat(selected.events);
    }, []);
  }

  /** One part of a day's Mass as Compare places it: a known slot, or its printed name. */
  function dayPart(event, choice) {
    const slot = event.semanticSlot;
    const name = String(event.heading || event.editionSlotLabel || '');
    const known = slot && slot.state === 'mapped' && slot.identity && slot.identity.id;
    const named = DAY_PLACES.find(function (row) { return row[0].test(name); });
    return { event: choice || event, name: name, same: SAME_PARTS[name] || name,
      place: DAY_ORDER.indexOf(known) >= 0 ? known : named ? named[1] : null };
  }

  /**
   * The parts of one side in the order they are said. Texts the book leaves
   * equal stay together as one part with its choice; nothing is taken for the
   * reader.
   */
  function dayParts(side) {
    const seen = new Set();
    const parts = [];
    side.result.events.forEach(function (event) {
      if (!event || seen.has(event.id)) fail('duplicate Proper slot on side ' + side.id);
      seen.add(event.id);
      if (event.kind === 'proper' || event.kind === 'january-prayer') { parts.push(dayPart(event)); return; }
      if (event.kind !== 'proper-choice' || !Array.isArray(event.options)) {
        fail('only resolved Proper events can be aligned in this slice');
      }
      const chosen = event.selection && event.selection.state === 'selected' &&
        event.options.find(function (option) { return option.id === event.selection.option; });
      if (chosen) {
        chosen.events.forEach(function (member, index) {
          parts.push(Object.assign(dayPart(member), index || event.decided ? null : { others: event }));
        });
        return;
      }
      const first = event.options.flatMap(function (option) { return option.events || []; })[0];
      if (!first) fail('a choice on side ' + side.id + ' has no text');
      parts.push(dayPart(first, event));
    });
    return parts;
  }

  /**
   * Set two days beside each other. A part keeps the row of the same slot on the
   * other side, or of the same part by its printed name where no slot is known; one
   * that has no such neighbour has a row of its own, at its place in its own Mass.
   */
  function pairDayParts(left, right) {
    function meets(one, other) {
      return one.place || other.place ? one.place === other.place : Boolean(one.same) && one.same === other.same;
    }
    function rank(part) { return DAY_ORDER.indexOf(part.place); }
    const plain = [left, right].every(function (parts) {
      const places = parts.map(function (part) { return part.place; });
      return places.every(Boolean) && new Set(places).size === places.length;
    });
    if (plain) {
      return DAY_ORDER.map(function (place) {
        return [left, right].map(function (parts) {
          return parts.find(function (part) { return part.place === place; }) || null;
        });
      }).filter(function (row) { return row[0] || row[1]; });
    }
    // The longest run of neighbours that keeps both Masses in their own order.
    const longest = Array.from({ length: left.length + 1 }, function () { return new Array(right.length + 1).fill(0); });
    for (let i = left.length - 1; i >= 0; i -= 1) {
      for (let j = right.length - 1; j >= 0; j -= 1) {
        longest[i][j] = Math.max(longest[i + 1][j], longest[i][j + 1],
          meets(left[i], right[j]) ? longest[i + 1][j + 1] + 1 : 0);
      }
    }
    const rows = [];
    let i = 0;
    let j = 0;
    while (i < left.length || j < right.length) {
      if (i < left.length && j < right.length && meets(left[i], right[j]) &&
          longest[i][j] === longest[i + 1][j + 1] + 1) {
        rows.push([left[i], right[j]]);
        i += 1;
        j += 1;
        continue;
      }
      const canLeft = i < left.length && longest[i + 1][j] === longest[i][j];
      const canRight = j < right.length && longest[i][j + 1] === longest[i][j];
      const before = canLeft && canRight && left[i].place && right[j].place && rank(right[j]) < rank(left[i]);
      if (canLeft && !before) { rows.push([left[i], null]); i += 1; }
      else { rows.push([null, right[j]]); j += 1; }
    }
    return rows;
  }

  /**
   * Whether the record of a Mass can show that it lacks a part: it is whole, with
   * its readings, and no part of it has a name whose place is not known.
   */
  function recordsEveryPart(side, parts) {
    const record = side.result.coverage.find(function (row) { return /^formulary:/.test(row.scope); });
    return Boolean(record) && parts.every(function (part) { return part.place; }) &&
      ['reading-1', 'gospel'].every(function (place) {
        return parts.some(function (part) { return part.place === place; });
      }) &&
      (record.completeness === 'complete' || (record.reasons || []).length > 0 &&
        record.reasons.every(function (reason) {
          // A part that is named, though its text is not held or not chosen, is recorded.
          return reason.kind === 'unresolved-choice' || reason.kind === 'text-not-held' && Boolean(reason.claims);
        }));
  }

  /** Whether an open choice stands inside the Mass, where its own part shows it, or was left by a Mass the reader chose. */
  function openWithinMass(result, choice) {
    return /^translation-witness:/.test(choice.id) || !/^proper/.test(choice.id) && result.events.length > 0 &&
      Boolean(result.request.selectedReadableFormulary) || result.events.some(function (event) {
      return event && event.kind === 'proper-choice' && event.id === choice.id && event.selection &&
        event.selection.state === 'required';
    });
  }

  function compare(input) {
    if (!input || !input.comparison || !Array.isArray(input.sides)) {
      fail('comparison and independently adapted sides are required');
    }
    const first = input.sides[0] && input.sides[0].result;
    const entrance = first && first.entrance;
    const errors = Contract.validateComparison(input.comparison, entrance);
    if (errors.length) fail(errors.map(function (one) { return one.message; }).join('; '));
    if (input.sides.length !== 2 || input.comparison.sides.length !== 2) {
      fail('this comparison supports exactly two sides');
    }
    const dimension = input.comparison.dimension;
    if (entrance === 'day' && dimension !== 'recension') {
      fail('Only two missals can be compared for a day');
    }
    if (entrance === 'propers' &&
        ['oration-language', 'lectionary-cycle', 'reading-alternative', 'translation-witness', 'bible-edition'].indexOf(dimension) < 0) {
      fail('Compare sets side by side two translations, two Bibles, two languages, two years or two readings');
    }

    const bibleComparison = dimension === 'bible-edition';
    const localChoicesBySide = [];
    const sides = input.comparison.sides.map(function (descriptor, index) {
      const supplied = input.sides[index];
      const result = supplied && supplied.result;
      if (!supplied || supplied.id !== descriptor.id || !result ||
          result.entrance !== entrance || !result.request || !result.resolved) {
        fail('side ' + descriptor.id + ' needs its matching resolved adapter result');
      }
      if (result.request.edition.id !== descriptor.edition.id ||
          result.resolved.edition !== descriptor.edition.id) {
        fail('side ' + descriptor.id + ' edition does not match its result');
      }
      if (!Array.isArray(result.events) || !Array.isArray(result.coverage) ||
          !Array.isArray(result.unresolvedChoices)) {
        fail('side ' + descriptor.id + ' is missing adapter evidence');
      }
      const localChoices = new Map((dimension === 'reading-alternative'
        ? result.events.filter(localProperChoice) : []).map(function (event) {
        return [event.id, event.selection];
      }));
      localChoicesBySide.push(localChoices);
      if (result.unresolvedChoices.some(function (choice) {
        if (entrance === 'day' && openWithinMass(result, choice)) return false;
        const selection = localChoices.get(choice.id);
        return choice.kind !== 'unresolved-authorized-choice' || !selection || selection.state !== 'required';
      }) ||
          (result.ordinaryUnresolved || []).length) {
        fail('side ' + descriptor.id + ' has choices that remain unresolved');
      }
      if (entrance === 'day') {
        const anchor = input.comparison.anchor;
        const requestedTerritory = result.request.calendar &&
          result.request.calendar.territory && result.request.calendar.territory.id || 'universal';
        if (result.request.civilDate !== anchor.civilDate ||
            !result.calendarResult || result.calendarResult.date !== anchor.civilDate ||
            result.request.calendar.id !== descriptor.calendar.id ||
            result.calendarResult.calendar !== descriptor.calendar.id ||
            // A calendar that keeps the day alike everywhere names no place of its own.
            requestedTerritory !== anchor.territorialContext && requestedTerritory !== 'universal' ||
            !result.resolved.formulary) {
          fail('side ' + descriptor.id + ' must independently resolve the anchored calendar');
        }
      } else {
        const anchor = input.comparison.anchor;
        if (bibleComparison) {
          const bible = descriptor.bible;
          const held = (input.bibles || []).filter(function (row) { return bible && row.id === bible.id; });
          if (!bible || descriptor.id !== bible.id || held.length !== 1 ||
              !same(result.request.bible, bible) || (held[0].numbering || null) !== bible.numbering) {
            fail('Bible comparison side must match one published Bible and its declared numbering');
          }
        }
        if (!result.request.languages || (dimension === 'oration-language' &&
            (!descriptor.languages || !descriptor.languages.orations))) {
          fail('side ' + descriptor.id + ' needs an explicit oration language');
        }
        if (result.request.civilDate !== null || result.calendarResult !== null ||
            result.request.formulary.id !== descriptor.formulary.id ||
            result.resolved.formulary !== descriptor.formulary.id ||
            result.resolved.formulary !== anchor.correspondingFormulary ||
            (dimension === 'oration-language' &&
              result.request.languages.orations !== descriptor.languages.orations) ||
            (dimension === 'lectionary-cycle' &&
              (!descriptor.cycle || result.request.cycle !== descriptor.cycle)) ||
            (dimension === 'translation-witness' && (!descriptor.languages ||
              result.request.languages.orations !== descriptor.languages.orations ||
              result.request.languages.translationWitness !== descriptor.languages.translationWitness)) ||
            (dimension === 'reading-alternative' && (!descriptor.alternative ||
              !same(result.request.alternative, descriptor.alternative) ||
              result.resolved.alternative !== descriptor.alternative.id))) {
          fail('side ' + descriptor.id + ' must use the anchored date-independent formulary and language');
        }
      }
      return { id: descriptor.id, result: result };
    });

    if (entrance === 'propers') {
      const left = sides[0].result;
      const right = sides[1].result;
      const cycleComparison = dimension === 'lectionary-cycle';
      const alternativeComparison = dimension === 'reading-alternative';
      const languageComparison = dimension === 'oration-language';
      const witnessComparison = dimension === 'translation-witness';
      if (!same(left.request.scriptureCompanion, right.request.scriptureCompanion) ||
          (left.request.textDisplay || 'selected') !== (right.request.textDisplay || 'selected') ||
          left.resolved.edition !== right.resolved.edition ||
          left.resolved.formulary !== right.resolved.formulary ||
          left.resolved.form !== right.resolved.form ||
          (bibleComparison ? left.request.bible.id === right.request.bible.id :
            !same(left.request.bible, right.request.bible)) ||
          !(languageComparison ?
            same(withoutOrations(left.request.languages), withoutOrations(right.request.languages)) :
            witnessComparison ? same(withoutWitness(left.request.languages), withoutWitness(right.request.languages)) :
            same(left.request.languages, right.request.languages)) ||
          !same(left.request.options, right.request.options) ||
          (cycleComparison ? left.request.cycle === right.request.cycle :
            left.request.cycle !== right.request.cycle) ||
          left.request.form !== right.request.form ||
          (alternativeComparison ? same(left.request.alternative, right.request.alternative) :
            !same(left.request.alternative, right.request.alternative)) ||
          (languageComparison && left.request.languages.orations === right.request.languages.orations) ||
          (witnessComparison && left.request.languages.translationWitness === right.request.languages.translationWitness)) {
        fail(dimension + ' requires the same edition, form, formulary, Bible, and other selections on distinct peers');
      }
    } else if (!same(sides[0].result.request.scriptureCompanion, sides[1].result.request.scriptureCompanion) ||
               (sides[0].result.request.textDisplay || 'selected') !==
               (sides[1].result.request.textDisplay || 'selected') ||
               !same(sides[0].result.request.bible, sides[1].result.request.bible) ||
               !same(sides[0].result.request.languages, sides[1].result.request.languages)) {
      fail('recension comparison requires the same Bible and language selections');
    } else if (sides[0].result.resolved.edition === sides[1].result.resolved.edition) {
      fail('recension comparison requires distinct editions');
    }

    if (dimension === 'lectionary-cycle') {
      sides.forEach(function (side, index) {
        const cycle = input.comparison.sides[index].cycle;
        if (!selectedPropers(side.result).some(function (event) {
          return event.selected && event.selected.cycle === cycle;
        })) fail('side ' + side.id + ' has no resolved material for its requested held cycle');
      });
    }

    if (dimension === 'reading-alternative') {
      const groups = sides.map(function (side, index) {
        const identity = input.comparison.sides[index].alternative.id;
        const group = side.result.events.find(function (event) {
          return event.kind === 'proper-choice' && event.selection.state === 'selected' &&
            event.id + '/' + event.selection.option === identity;
        });
        const selected = group && group.options.find(function (option) { return option.id === group.selection.option; });
        if (!selected || selected.events.length !== 1 || !selected.events.every(function (event) {
          return event.semanticSlot && event.semanticSlot.state === 'mapped' &&
            ['reading-1', 'reading-2', 'gospel'].includes(event.semanticSlot.identity.id);
        })) fail('reading-alternative requires one exact source reading option per side');
        return group.id;
      });
      if (groups[0] !== groups[1]) fail('reading alternatives must belong to the same held source group');
      if (!same(Object.fromEntries(localChoicesBySide[0]), Object.fromEntries(localChoicesBySide[1]))) {
        fail('independent local Proper choices must agree on both reading peers');
      }
    }

    const coordinateAxis = SOURCE_COORDINATE_DIMENSIONS.includes(dimension);
    let coordinateOwners;
    if (coordinateAxis) {
      const structure = input.sides[0].structure;
      if (!structure || structure.schema !== 'triptych-propers-structure/v1' || !input.sides.every(function (side) { return side.structure === structure; }) ||
          structure.calendar !== sides[0].result.resolved.edition) {
        fail('same-source comparison requires one identical source structure revision on both sides');
      }
      const mass = (structure.masses || []).find(function (one) {
        return one.key === input.comparison.anchor.correspondingFormulary;
      });
      if (!mass) fail('same-source comparison has no exact source formulary');
      coordinateOwners = new Map();
      sides.forEach(function (side) {
        selectedPropers(side.result).forEach(function (event) {
          const prefix = 'proper/' + structure.calendar + '/' + mass.key + '/';
          const ordinal = event && event.id && event.id.startsWith(prefix) ? event.id.slice(prefix.length) : '';
          const hooks = event && (event.sourceHooks || []).filter(function (hook) { return hook.kind === 'proper-structure'; });
          const sourceId = structure.calendar + '/' + mass.key + '/' + ordinal;
          const owner = /^\d{3}$/.test(ordinal) && (mass.propers || [])[Number(ordinal) - 1];
          const form = side.result.resolved.form || 'main';
          if (!owner || !hooks || hooks.length !== 1 || hooks[0].id !== sourceId ||
              (owner.form_id || 'main') !== form || (event.form || null) !== (owner.form || null) ||
              event.sourceKind !== (owner.source || null) || event.editionSlotLabel !== (owner.name || null)) {
            fail('Proper event has no exact edition/formulary/form/source coordinate');
          }
          coordinateOwners.set(event.id, { label: owner.name, semanticSlot: event.semanticSlot &&
            event.semanticSlot.state === 'mapped' ? event.semanticSlot.identity.id : null,
            sourceCoordinate: { edition: structure.calendar, formulary: mass.key, form: form,
              eventId: event.id, properStructureId: sourceId, ordinal: Number(ordinal) } });
        });
      });
    }

    const indexed = entrance === 'day' ? [] : sides.map(function (side, index) {
      const bySlot = new Map();
      selectedPropers(side.result, localChoicesBySide[index]).forEach(function (event) {
        if (!event || event.kind !== 'proper') {
          fail('only resolved Proper events can be aligned in this slice');
        }
        const slot = event.semanticSlot;
        const slotId = coordinateAxis ? event.id : slot && slot.state === 'mapped' && slot.identity && slot.identity.id;
        if (!coordinateAxis && !SLOT_SET.has(slotId)) {
          fail('unmapped or unsupported Proper slot on side ' + side.id);
        }
        if (bySlot.has(slotId)) {
          fail('duplicate Proper slot ' + slotId + ' on side ' + side.id);
        }
        bySlot.set(slotId, event);
      });
      return bySlot;
    });

    function cell(side, event) {
      if (!event) return {
        id: side.id, status: 'no-event-in-selected-formulary', event: null
      };
      if (event.kind === 'proper-choice') return { id: side.id, status: 'choice-open', event: event };
      if (event.kind === 'january-prayer') return { id: side.id, status: 'text-held', event: event };
      if (!event.selected || typeof event.selected.availability !== 'string') {
        fail('Proper slot ' + event.id + ' lacks a selected-material state');
      }
      const availability = event.selected.availability;
      const statuses = {
        held: 'text-held', unavailable: 'text-unavailable',
        'choice-required': 'choice-required', absent: 'selected-material-absent'
      };
      if (!statuses[availability]) fail('unsupported selected-material state ' + availability);
      return { id: side.id, status: statuses[availability], event: event };
    }

    if (coordinateAxis && !same(Array.from(indexed[0].keys()).sort(), Array.from(indexed[1].keys()).sort())) {
      fail('same-source comparison sides require identical source coordinates');
    }
    const orderedUnits = coordinateAxis ? Array.from(coordinateOwners.keys()).sort(function (left, right) {
      return coordinateOwners.get(left).sourceCoordinate.ordinal - coordinateOwners.get(right).sourceCoordinate.ordinal;
    }) : SLOT_ORDER;
    function dayUnits() {
      const parts = sides.map(dayParts);
      const whole = sides.map(function (side, index) { return recordsEveryPart(side, parts[index]); });
      const times = new Map();
      return pairDayParts(parts[0], parts[1]).map(function (row) {
        const held = row.filter(Boolean);
        const place = held[0].place;
        const nth = place ? (times.get(place) || 0) + 1 : 0;
        if (place) times.set(place, nth);
        const names = Array.from(new Set(held.map(function (part) { return part.name; })));
        return {
          semanticSlot: place, relation: place ? 'functional-slot-only' : 'printed-name-only',
          // An anchor on the page, not an identity of the text.
          key: place ? place + (nth > 1 ? '/' + nth : '') : held[0].event.id,
          label: names.length === 1 && names[0] || !place && held[0].same || null,
          sides: sides.map(function (side, index) {
            const other = row[1 - index];
            const one = cell(side, row[index] && row[index].event);
            if (row[index] && row[index].others) one.others = row[index].others;
            // A repeated part, or one said at another moment, is not missing here.
            const moved = !row[index] && parts[index].find(function (part) {
              return other.place ? part.place === other.place : part.same === other.same && !part.place;
            });
            if (moved) { one.elsewhere = true; one.name = moved.name; }
            else if (!row[index] && whole[index] && MAY_LACK.indexOf(place) >= 0) one.known = true;
            return one;
          })
        };
      });
    }
    const units = entrance === 'day' ? dayUnits() : orderedUnits.filter(function (slot) {
      return indexed.some(function (bySlot) { return bySlot.has(slot); });
    }).map(function (slot) {
      return Object.assign(coordinateAxis ? {
        semanticSlot: coordinateOwners.get(slot).semanticSlot, relation: 'same-source-event',
        sourceCoordinate: coordinateOwners.get(slot).sourceCoordinate, label: coordinateOwners.get(slot).label
      } : { semanticSlot: slot, relation: 'functional-slot-only' }, {
        sides: sides.map(function (side, index) {
          return cell(side, indexed[index].get(slot));
        })
      });
    });
    const calendarResults = entrance === 'day' ? sides.map(function (side) {
      return {
        id: side.id,
        calendarResult: side.result.calendarResult,
        resolved: side.result.resolved
      };
    }) : null;

    return {
      schema: 'triptych-liturgy-reader-comparison/v1',
      entrance: entrance,
      dimension: dimension,
      anchor: input.comparison.anchor,
      calendarResults: calendarResults,
      sides: sides,
      units: units
    };
  }

  return Object.freeze({ SLOT_ORDER: SLOT_ORDER, SOURCE_COORDINATE_DIMENSIONS: SOURCE_COORDINATE_DIMENSIONS, compare: compare });
}));
