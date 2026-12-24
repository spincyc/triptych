/* Shared two-side Proper Compare presentation over independently resolved results.
 * Calendar resolution and semantic pairing belong to the adapters and
 * reader-comparison.js. This module only presents their typed result, in plain
 * sentences: a side with no text says why, and the identifiers that support a
 * unit stay in its "Record details".
 */
'use strict';

(function (root, factory) {
  const api = factory(root);
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else root.LiturgyReaderCompareView = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function (root) {
  const SLOT_LABELS = Object.freeze({
    'entrance-antiphon': 'Entrance antiphon',
    collect: 'Collect',
    'reading-1': 'First reading',
    gradual: 'Gradual',
    'responsorial-psalm': 'Responsorial psalm',
    'reading-2': 'Second reading',
    'gospel-acclamation': 'Gospel acclamation',
    gospel: 'Gospel',
    'offertory-chant': 'Offertory chant',
    'prayer-over-offerings': 'Prayer over the offerings',
    'communion-antiphon': 'Communion antiphon',
    'prayer-after-communion': 'Prayer after Communion',
    'prayer-over-people': 'Prayer over the people'
  });
  const REASONS = Object.freeze({
    'not-publishable': function (what) {
      return what + ' is protected by its publisher’s rights, so it cannot be printed here.';
    },
    'not-sourced': function (what) { return what + ' has not been found in a source yet.'; },
    'absent-in-witness': function (what) { return what + ' is missing from the source chosen here.'; },
    'inapplicable': function () { return 'This rite does not use a text here.'; },
    'unresolved': function (what) { return what + ' has not been confirmed yet, so none is shown.'; }
  });

  /** Why this side shows no text for this part of the Mass, in one sentence. */
  function silence(T, cell, side, unit, day) {
    // A printed name keeps its capitals; the reader's own word for a slot is common.
    const part = unit.printed ? unit.label : unit.label.charAt(0).toLowerCase() + unit.label.slice(1);
    const book = side.shortLabel || side.label || side.id;
    if (cell.status === 'no-event-in-selected-formulary') {
      if (cell.elsewhere) return 'Nothing stands here in the ' + book + '. Its ' + part + ' has another place in this Mass.';
      return day ? 'The Mass of this day in the ' + book + ' has no ' + part + '.'
        : 'This Mass has no ' + part + ' on this side (' + book + ').';
    }
    if (cell.status === 'choice-required') {
      return 'The Missal offers a choice of ' + part + ' here, and none has been made. ' +
        'Open this Mass on its own to choose one.';
    }
    const selected = cell.event.selected || {};
    if (cell.status === 'selected-material-absent') {
      return selected.reason === 'cycle-not-applicable'
        ? 'This text is not read in this year of the reading cycle.'
        : 'The source gives no text for the ' + part + ' here.';
    }
    if (selected.reason === 'conflicting-witness') {
      return 'The sources held here disagree about this text, so none is shown.';
    }
    if (selected.kind === 'scripture') {
      return 'The ' + part + ' could not be shown from the chosen Bible.';
    }
    const code = selected.language || 'la';
    const name = typeof T.languageName === 'function' ? T.languageName(code) : code === 'la' ? 'Latin' : code;
    const proper = heldProper(side, cell.event);
    const cycle = proper && selected.cycle && ((proper.cycles || {})[selected.cycle] ||
      (proper.weekday_cycles || {})[selected.cycle]);
    const coverage = cycle && cycle.coverage || proper && proper.coverage;
    const row = coverage && (coverage.languages || []).find(function (one) { return one.lang === code; });
    const recorded = row && row.availability;
    const known = Object.prototype.hasOwnProperty.call(REASONS, recorded) ? recorded :
      [selected.reason, selected.rights].indexOf('rights-restricted') >= 0 ? 'not-publishable' :
        ['translation-missing', 'ledgered-untranslated'].indexOf(selected.reason) >= 0 ? 'not-sourced' : 'unresolved';
    return REASONS[known]('The ' + name + ' wording of this ' + part);
  }

  function fail(message) { throw new Error('reader Compare view: ' + message); }

  function project(view) {
    if (!view || view.schema !== 'triptych-liturgy-reader-comparison/v1' ||
        ['day', 'propers'].indexOf(view.entrance) < 0 ||
        !Array.isArray(view.sides) || view.sides.length !== 2 ||
        !Array.isArray(view.units)) fail('a resolved two-side comparison is required');
    if (view.entrance === 'day' &&
        (!Array.isArray(view.calendarResults) || view.calendarResults.length !== 2)) {
      fail('Day needs both independently resolved calendar results');
    }
    if (view.entrance === 'propers' && view.calendarResults !== null) {
      fail('Propers has no civil-date calendar result');
    }
    const ids = view.sides.map(function (side) { return side.id; });
    if (!ids[0] || !ids[1] || ids[0] === ids[1]) fail('side identities must be distinct');
    const calendars = view.entrance === 'day' ? view.calendarResults.map(function (row, index) {
      if (!row || row.id !== ids[index] || !row.calendarResult || !row.resolved) {
        fail('calendar result does not match its comparison side');
      }
      return {
        id: row.id,
        winner: row.calendarResult.winner || null,
        formulary: row.resolved.formulary || null,
        calendar: row.calendarResult.calendar,
        territory: row.calendarResult.territory || 'universal'
      };
    }) : null;
    const seen = new Set();
    const units = view.units.map(function (unit) {
      const slot = unit && unit.semanticSlot;
      const coordinate = unit && unit.sourceCoordinate;
      const sameSource = view.entrance === 'propers' && ['translation-witness', 'bible-edition'].includes(view.dimension) && unit.relation === 'same-source-event';
      const identity = sameSource && coordinate ? coordinate.eventId : slot;
      const ofDay = view.entrance === 'day' && unit && unit.key;
      const place = ofDay ? unit.key : slot;
      if ((sameSource ? !coordinate || !coordinate.eventId || !unit.label ||
          coordinate.edition !== view.sides[0].result.resolved.edition ||
          coordinate.formulary !== view.anchor.correspondingFormulary ||
          coordinate.form !== (view.sides[0].result.resolved.form || 'main') :
          ofDay && !slot ? !unit.label || unit.relation !== 'printed-name-only' :
            !SLOT_LABELS[slot] || unit.relation !== 'functional-slot-only') || seen.has(sameSource ? identity : place) ||
          !Array.isArray(unit.sides) || unit.sides.length !== 2) {
        fail('units must be distinct mapped functional Proper slots');
      }
      seen.add(sameSource ? identity : place);
      const cells = unit.sides.map(function (cell, index) {
        if (!cell || cell.id !== ids[index] ||
            ['text-held', 'no-event-in-selected-formulary', 'text-unavailable',
              'selected-material-absent', 'choice-required'].concat(ofDay ? ['choice-open'] : []).indexOf(cell.status) < 0 ||
            (cell.status === 'no-event-in-selected-formulary') !== (cell.event === null)) {
          fail('a unit cell has an inconsistent side, event, or status');
        }
        if (sameSource && cell.event && (cell.event.id !== coordinate.eventId ||
            !(cell.event.sourceHooks || []).some(function (hook) {
              return hook.kind === 'proper-structure' && hook.id === coordinate.properStructureId;
            }))) fail('same-source unit cell disagrees with its source coordinate');
        if (view.dimension === 'bible-edition' && (!Array.isArray(cell.bibleCitations) ||
            cell.bibleCitations.some(function (citation) {
              return !citation || citation.reference !== null && typeof citation.reference !== 'string' ||
                !['resolved', 'refused'].includes(citation.state) ||
                (citation.state === 'resolved' ? citation.reason !== null :
                  typeof citation.reason !== 'string' || !citation.reason);
            }))) fail('Bible comparison needs precise per-citation resolution evidence');
        return Object.assign(cell.bibleCitations ? { bibleCitations: cell.bibleCitations } : {},
          cell.elsewhere ? { elsewhere: true } : {}, cell.others ? { others: cell.others } : {},
          { id: cell.id, status: cell.status, event: cell.event });
      });
      return {
        slot: slot, printed: Boolean(ofDay && unit.label),
        label: sameSource || ofDay && unit.label ? unit.label : SLOT_LABELS[slot],
        location: sameSource ? 'compare/source/' + coordinate.eventId
          : ofDay && !slot ? 'compare/part/' + place : 'compare/proper/' + place, sides: cells
      };
    });
    return {
      entrance: view.entrance, dimension: view.dimension,
      anchor: view.anchor, sideIds: ids, calendars: calendars, units: units
    };
  }

  function heldProper(side, event) {
    const prefix = side.structure.calendar + '/' + side.mass.key + '/';
    const hook = (event.sourceHooks || []).find(function (one) {
      return one && one.kind === 'proper-structure' && String(one.id).startsWith(prefix);
    });
    return hook && (side.mass.propers || [])[Number(hook.id.slice(prefix.length)) - 1] || null;
  }

  function longDate(value) {
    const date = new Date(value + 'T00:00:00Z');
    return Number.isNaN(date.getTime()) ? value : date.toLocaleDateString('en-GB', {
      weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }).replace(',', '');
  }

  function properFor(side, event) {
    const hook = (event.sourceHooks || []).find(function (one) {
      return one && one.kind === 'proper-structure';
    });
    // A weekday may take a prayer from another Mass of the same book.
    const at = /^([^/]+)\/([^/]+)\/(.+)$/.exec(hook && typeof hook.id === 'string' ? hook.id : '');
    const mass = at && at[1] === side.structure.calendar && (at[2] === side.mass.key ? side.mass
      : (side.structure.masses || []).find(function (one) { return one.key === at[2]; }));
    if (!mass) fail('held Proper event has no matching source structure hook');
    if (!/^\d{3}$/.test(at[3])) fail('Proper source hook has no stable ordinal');
    const proper = (mass.propers || [])[Number(at[3]) - 1];
    if (!proper) fail('held Proper source hook does not resolve');
    return proper;
  }

  // The masthead wraps to a second row at some widths, so its height is read
  // rather than assumed. The observer ends with the comparison it serves.
  function keepBelowMasthead(heads) {
    const masthead = typeof root.document.querySelector === 'function' &&
      root.document.querySelector('.reader-masthead');
    if (!masthead || typeof root.ResizeObserver !== 'function' || !heads.style) return;
    let seen = false;
    const observer = new root.ResizeObserver(function () {
      if (!heads.isConnected) {
        if (seen) observer.disconnect();
        return;
      }
      seen = true;
      heads.style.top = Math.round(masthead.getBoundingClientRect().height) + 'px';
    });
    observer.observe(masthead);
    observer.observe(heads);
  }

  function render(input) {
    const T = root.Triptych;
    if (!T || typeof T.el !== 'function' || typeof T.renderProper !== 'function' ||
        !root.document || typeof root.document.createDocumentFragment !== 'function') {
      fail('production Proper renderer and DOM are required');
    }
    const projected = project(input && input.view);
    const sides = input && input.sides;
    if (!Array.isArray(sides) || sides.length !== 2 || sides.some(function (side, index) {
      return !side || side.id !== projected.sideIds[index] || !side.structure ||
        !side.mass || !side.bible || !(side.fragments instanceof Map) ||
        projected.dimension === 'bible-edition' && (side.bible.id !== input.view.sides[index].result.request.bible.id ||
          (side.bible.numbering || null) !== input.view.sides[index].result.request.bible.numbering);
    })) fail('each side needs its matching structure, Mass, Bible, and fragments');

    function humanSlug(value) {
      if (!value) return '';
      const cleaned = String(value).replace(/[-_]+/g, ' ').trim();
      if (!cleaned) return '';
      return typeof T.titleCase === 'function'
        ? T.titleCase(cleaned)
        : cleaned.charAt(0).toUpperCase() + cleaned.slice(1);
    }
    // Printing opens every `study-event-disclosure`, so paper keeps the record.
    function record(parent, rows) {
      if (!rows.length) return;
      const details = T.el('details', 'compare-record study-event-disclosure');
      details.appendChild(T.el('summary', 'compare-record-summary', 'Record details'));
      rows.forEach(function (fact) {
        const p = T.el('p', 'compare-evidence');
        const witnessMatch = /^(Witness: )((?:edition|passage)\.[a-z0-9_.-]+)$/i.exec(fact);
        if (witnessMatch) {
          p.appendChild(T.el('span', null, witnessMatch[1]));
          const link = T.el('a', 'study-source-link', witnessMatch[2]);
          const sourceKey = /^passage\./i.test(witnessMatch[2]) ? 'passage=' : 'edition=';
          link.href = '../sources/#' + sourceKey + encodeURIComponent(witnessMatch[2]);
          p.appendChild(link);
        } else {
          p.textContent = fact;
        }
        details.appendChild(p);
      });
      parent.appendChild(details);
    }

    const spoken = input.view.sides[0].result.request && input.view.sides[0].result.request.languages;
    function partName(label) {
      return typeof T.massPartName === 'function' ? T.massPartName(label, spoken && spoken.orations) : label;
    }

    /** One text as Read sets it, under a heading the row does not repeat. */
    function text(event, side, index, unit) {
      const request = input.view.sides[index].result.request;
      const node = T.renderProper(properFor(side, event), side.bible, { fragments: side.fragments, companion: side.companion }, {
        numbering: side.structure.numbering || null,
        orations: request.languages.orations,
        textDisplay: request.textDisplay,
        translationWitness: request.languages.translationWitness || null,
        heading: 'h4', cycle: event.selected && event.selected.cycle || null, unsaid: event.unsaid || null,
        orationGroups: event.orationGroups || null, orationContext: event.orationContext || null,
        eventId: event.id, structure: side.structure
      });
      if (node && typeof node.querySelector === 'function' && node.classList) {
        const head = node.querySelector(':scope > .proper-name');
        const name = head && head.firstChild && String(head.firstChild.textContent || '').trim();
        if (name && name.toLowerCase() === String(unit.label || '').trim().toLowerCase()) {
          node.classList.add('compare-proper-redundant-head');
        }
      }
      return node;
    }

    function optionName(event, option, side) {
      const Controls = root.TriptychSourceChoiceControls;
      return Controls && Controls.choiceOptionName
        ? Controls.choiceOptionName(T, event, option, function (one) { return properFor(side, one); })
        : humanSlug(option.id);
    }

    function closedText(column, name, event, option, side, index, unit) {
      const details = T.el('details', 'other-text');
      details.appendChild(T.el('summary', null, name));
      (option.events || []).forEach(function (one) { details.appendChild(text(one, side, index, unit)); });
      column.appendChild(details);
    }

    // Texts the book leaves equal are all set out; Compare takes none of them.
    function openTexts(column, event, side, index, unit) {
      const options = event.options || [];
      column.appendChild(T.el('p', 'rite-direction', 'One of these is ' +
        (/reading|gospel|lesson|epistle/i.test(unit.label) ? 'read.' : 'used.')));
      options.forEach(function (option) {
        if (option.omission) { column.appendChild(T.el('p', 'rite-direction', 'Or this is left out.')); return; }
        const name = optionName(event, option, side);
        if (options.length > 3) { closedText(column, name, event, option, side, index, unit); return; }
        const node = T.el('section', 'proper-choice-option');
        node.appendChild(T.el('p', 'proper-choice-option-title', name));
        (option.events || []).forEach(function (one) { node.appendChild(text(one, side, index, unit)); });
        column.appendChild(node);
      });
    }

    // The text on the page stands first; what may be read instead follows it, closed.
    function otherTexts(column, cell, side, index, unit) {
      const choice = cell.others;
      if (!choice) return;
      choice.options.forEach(function (option) {
        if (option.id === choice.selection.option) return;
        if (option.omission) { column.appendChild(T.el('p', 'composed-note', 'This may be left out.')); return; }
        closedText(column, 'Or: ' + optionName(choice, option, side), choice, option, side, index, unit);
      });
    }

    const fragment = root.document.createDocumentFragment();
    const contents = [];
    const intro = T.el('section', 'compare-intro');
    intro.appendChild(T.el('h2', null, 'Compare corresponding Propers'));
    intro.appendChild(T.el('p', null,
      projected.dimension === 'bible-edition'
        ? 'The same passages of this Mass in two Bibles. Each keeps its own verse numbering. Neither is claimed as the wording printed in the Missal or Lectionary.'
        : projected.dimension === 'translation-witness'
        ? 'The same prayers of this Mass in two translations. Where the translations differ, the Latin behind them may still be the same.'
        : 'Each row sets the same part of the Mass side by side. Sharing a place in the Mass does not mean that the words are the same, or that one text came from the other.'));
    if (projected.entrance === 'day') {
      intro.appendChild(T.el('p', 'compare-anchor',
        'Both books are opened at ' + longDate(projected.anchor.civilDate) +
        (projected.anchor.territorialContext === 'universal' ? ', in the calendar kept throughout the Church.'
          : ', as kept in ' + humanSlug(projected.anchor.territorialContext) + '.')));
      record(intro, ['Date: ' + projected.anchor.civilDate,
        'Territory: ' + projected.anchor.territorialContext]);
    } else {
      const formularyTitle = sides[0] && sides[0].mass && sides[0].mass.name && T.titleText(sides[0].mass);
      intro.appendChild(T.el('p', 'compare-anchor',
        (formularyTitle || humanSlug(projected.anchor.correspondingFormulary)) +
        ', opened by its name, not by a date.'));
      record(intro, ['Formulary: ' + projected.anchor.correspondingFormulary]);
    }
    if (projected.dimension === 'bible-edition') sides.forEach(function (side) {
      intro.appendChild(T.el('p', 'compare-evidence',
        'Bible: ' + (side.bible.label || side.bible.id) + ' · ' + side.bible.edition + ' · ' +
        T.numberingLabel(side.bible) + ' · Rights: ' + side.bible.rights));
    });
    if (['translation-witness', 'bible-edition'].includes(projected.dimension)) {
      const formId = input.view.sides[0].result.resolved.form || 'main';
      const form = (sides[0].mass.forms || []).find(function (one) { return one.id === formId; });
      const orationLang = input.view.sides[0].result.request.languages.orations;
      intro.appendChild(T.el('p', 'compare-anchor', 'Edition: ' + T.missalLabel(sides[0].structure) +
        ' · Form: ' + (form && form.name || humanSlug(formId)) + ' · Bible: ' +
        (sides[0].bible.name || sides[0].bible.label || sides[0].bible.id) +
        ' · Orations: ' + (typeof T.languageName === 'function' ? T.languageName(orationLang) : orationLang)));
    }
    fragment.appendChild(intro);

    if (projected.calendars) {
      const calendar = T.el('section', 'compare-calendar-results');
      calendar.dataset.semanticLocation = 'compare/calendar-result';
      calendar.dataset.semanticEventId = 'compare/calendar-result';
      calendar.tabIndex = -1;
      calendar.appendChild(T.el('h2', null, 'Calendar results on this date'));
      const named = sides.map(function (side) { return String(side.mass.name || '').trim().toLowerCase(); });
      const same = projected.calendars[0].winner === projected.calendars[1].winner &&
        projected.calendars[0].formulary === projected.calendars[1].formulary ||
        Boolean(named[0]) && named[0] === named[1];
      calendar.appendChild(T.el('p', 'compare-calendar-relation', same
        ? 'Both calendars keep the same celebration on this date.'
        : 'The two calendars keep different celebrations on this date.'));
      const list = T.el('div', 'compare-calendar-pair');
      projected.calendars.forEach(function (row, index) {
        const side = sides[index];
        const item = T.el('div', 'compare-calendar-side');
        item.appendChild(T.el('h3', null, side.label || side.id));
        if (side.mass.name) item.appendChild(T.titleNode('p', side.mass, 'compare-calendar-name'));
        if (!row.winner) {
          item.appendChild(T.el('p', 'compare-calendar-meta', 'The calendar leaves this day open.'));
        } else if (row.formulary && row.formulary !== row.winner) {
          item.appendChild(T.el('p', 'compare-calendar-meta',
            'The day itself is ' + humanSlug(row.winner) + ', which takes its texts from this Mass.'));
        }
        record(item, ['Calendar: ' + row.calendar, 'Appointed: ' + (row.winner || 'unresolved'),
          'Formulary: ' + (row.formulary || 'none')]);
        list.appendChild(item);
      });
      calendar.appendChild(list);
      fragment.appendChild(calendar);
      contents.push({
        id: 'compare/calendar-result', label: 'Calendar results', element: calendar
      });
    }

    // One pair of names stays in view above the columns. Each unit keeps its
    // own side heading for the stacked layout, print and screen readers.
    if (projected.units.length) {
      const heads = T.el('div', 'compare-heads');
      if (typeof heads.setAttribute === 'function') heads.setAttribute('aria-hidden', 'true');
      sides.forEach(function (side) {
        heads.appendChild(T.el('p', 'compare-head', side.label || side.id));
      });
      fragment.appendChild(heads);
      keepBelowMasthead(heads);
    }

    projected.units.forEach(function (unit) {
      const section = T.el('section', 'compare-unit');
      section.dataset.semanticLocation = unit.location;
      section.dataset.semanticEventId = unit.location;
      section.dataset.readerLocusMajor = 'Compare';
      section.dataset.readerLocusUnit = partName(unit.label);
      section.tabIndex = -1;
      section.appendChild(T.el('h2', 'compare-unit-title', partName(unit.label)));
      const pair = T.el('div', 'compare-pair');
      unit.sides.forEach(function (cell, index) {
        const side = sides[index];
        const column = T.el('div', 'compare-side');
        column.dataset.compareSide = cell.id;
        column.dataset.compareStatus = cell.status;
        column.appendChild(T.el('h3', 'compare-side-title', side.shortLabel || side.label || side.id));
        if (projected.dimension === 'bible-edition') {
          column.dataset.bibleEdition = side.bible.id;
          column.appendChild(T.el('p', 'compare-evidence',
            ((cell.bibleCitations || []).length ? 'Bible rendering · ' : 'Bible context (no citation in this unit) · ') + T.numberingLabel(side.bible) +
            (side.bible.psalter ? ' · ' + side.bible.psalter + ' psalter' : '') +
            ' · ' + T.languageName(side.bible.language) + ' · Rights: ' + side.bible.rights));
          const refused = (cell.bibleCitations || []).filter(function (citation) { return citation.state === 'refused'; });
          column.dataset.bibleCitations = !(cell.bibleCitations || []).length ? 'not-scriptural' : refused.length ? 'refused' : 'resolved';
          if (refused.length) column.appendChild(T.el('p', 'compare-status',
            'Some cited Bible text cannot be rendered in this edition; the precise reason is stated with the passage.'));
        }
        if (cell.status === 'choice-open') {
          openTexts(column, cell.event, side, index, unit);
        } else if (cell.event && cell.event.kind === 'january-prayer') {
          column.appendChild(T.renderJanuaryPrayer(cell.event.prayer, cell.event.januarySource,
            input.view.sides[index].result.request, 'h4'));
        } else if (cell.status === 'text-held' || cell.status === 'text-unavailable' &&
            (input.view.sides[index].result.request.textDisplay === 'latin-and-selected' ||
              (input.view.sides[index].result.request.languages.orations === 'es' &&
                cell.event.selected.kind === 'composed') ||
              input.view.sides[index].result.request.scriptureCompanion ||
              (cell.event.orationGroups || []).length || cell.event.orationContext)) {
          const renderedProper = text(cell.event, side, index, unit);
          column.appendChild(renderedProper);
        } else {
          column.appendChild(T.el('p', 'compare-status',
            silence(T, cell, side, unit, projected.entrance === 'day')));
        }
        if (cell.event) {
          const selected = cell.event.selected;
          const facts = [
            cell.event.editionSlotLabel && 'Edition slot: ' + cell.event.editionSlotLabel,
            selected && selected.language && 'Language: ' + selected.language,
            side.witness && 'Witness: ' + side.witness.id,
            side.witness && 'Target relationship: ' + (side.witness.relationships || []).join(', '),
            side.witness && 'Target collation: ' + (side.witness.collations || []).join(', '),
            side.witness && 'Publication basis: ' + (side.witness.publication_bases || []).join(', '),
            selected && selected.reason && 'Availability reason: ' + selected.reason,
            selected && typeof selected.rights === 'string' && 'Rights: ' + selected.rights,
            (cell.event.sourceHooks || []).length && 'Source records: ' +
              cell.event.sourceHooks.map(function (one) { return one.id; }).filter(Boolean).join('; ')
          ].filter(Boolean);
          record(column, facts);
        }
        otherTexts(column, cell, side, index, unit);
        pair.appendChild(column);
      });
      section.appendChild(pair);
      fragment.appendChild(section);
      contents.push({ id: unit.location, label: partName(unit.label), element: section });
    });
    if (!projected.units.length) {
      fragment.appendChild(T.el('p', 'compare-status',
        'These two books have no part of the Mass in common that can be set side by side here.'));
    }
    return {
      fragment: fragment, contents: contents,
      semanticIds: contents.map(function (one) { return one.id; })
    };
  }

  return Object.freeze({ project: project, render: render });
}));
