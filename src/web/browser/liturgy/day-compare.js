/* Day Compare assembly. Each side is resolved against its own calendar. */
'use strict';

(function (root) {
  // The offered editions, held when a comparison is shown so Details can name them.
  let offered = [];

  function requireCompare() {
    const Comparison = root.LiturgyReaderComparison;
    const View = root.LiturgyReaderCompareView;
    if (!Comparison || !View) throw new Error('Day Compare requires its semantic and view modules');
    return { Comparison: Comparison, View: View };
  }

  /** What one book is asked for: its own Mass of the day, or the one the address names. */
  function sideRequest(state, descriptor, territory) {
    const own = descriptor.edition.id === state.edition.id;
    const request = Object.assign({}, state, {
      edition: { id: descriptor.edition.id },
      calendar: { id: descriptor.calendar.id },
      requestedMode: 'read',
      options: { ordinary: false, legitimate: {} },
      unresolvedChoices: [],
      sourceHooks: []
    });
    if (territory !== 'universal') request.calendar.territory = { id: territory };
    delete request.comparison;
    delete request.semanticLocation;
    if (own) return request;
    // Nothing chosen inside the first book is a choice in the second.
    ['selectedReadableFormulary', 'form', 'properChoices', 'orationMass', 'orationTerritory']
      .forEach(function (key) { delete request[key]; });
    if (descriptor.selectedReadableFormulary) request.selectedReadableFormulary = descriptor.selectedReadableFormulary;
    if (descriptor.form) request.form = descriptor.form;
    return request;
  }

  /** An address Compare cannot honour, told apart from a page that did not load. */
  function refusal(path, message) {
    const error = new Error(message);
    error.refusal = [{ code: 'invalid-explicit-value', path: path, message: message }];
    return error;
  }

  /** A place in the words a reader is asked with, never its code. */
  function placeWords(T, id) {
    const Controls = root.TriptychSourceChoiceControls;
    return Controls && Controls.regionWords ? Controls.regionWords(T, id)
      : id === 'universal' ? 'The whole Church' : T.titleCase(id.replace(/-/g, ' '));
  }

  /** The day as one calendar keeps it in the place both sides share. */
  function branchOf(derived, territory) {
    const options = derived.options || [];
    return options.length === 1 ? options[0] : options.find(function (one) {
      return (one.option || 'universal') === territory;
    }) || null;
  }

  /**
   * One place for both calendars. A place of the address that divides neither
   * calendar on this date, or `universal` where one of them divides, was right
   * for the day it came from: this day takes the reader's setting, or the
   * calendar's own. A name neither calendar knows stays, to be refused.
   */
  function settlePlace(parsed, input) {
    const asked = parsed.recognized.territory;
    const both = [input.derived, input.peerDerived];
    const codes = territoryCodes(both[0], both[1]);
    const known = asked === 'universal' || both.some(function (derived) {
      return Object.values(derived.territorial || {}).some(function (family) {
        return (family && family.options || []).indexOf(asked) >= 0;
      });
    });
    const bare = Object.assign({}, parsed, { recognized: Object.assign({}, parsed.recognized) });
    if (!asked || codes.indexOf(asked) >= 0 || !known || !codes.length) return input.settle(parsed);
    delete bare.recognized.territory;
    const settled = input.settle(bare);
    const divided = both.find(function (derived) { return derived.options.length > 1; });
    const branch = divided && input.Adapters.regionalBranch({ observance: settled.recognized }, divided.options);
    settled.recognized.territory = branch && codes.indexOf(branch.option) >= 0 ? branch.option : codes[0];
    return settled;
  }

  function preflight(parsed, missals) {
    const errors = [];
    const peer = parsed.recognized['peer-missal'];
    if (!peer || !missals.some(function (row) { return row.id === peer; })) {
      errors.push({ code: 'invalid-explicit-value', path: 'peer-missal',
        message: 'Compare requires another explicitly selected held edition' });
    }
    const unsupported = ['oration-mass', 'oration-territory', 'translation-witness', 'ordinary-lang'];
    if (parsed.recognized.ordinary === '1') unsupported.push('ordinary');
    (parsed.variantKeys || []).forEach(function (key) { unsupported.push(key); });
    unsupported.forEach(function (key) {
      if (parsed.present.indexOf(key) >= 0) errors.push({
        code: 'unsupported-compare-selection', path: key,
        message: 'this selection needs its own source-backed comparison dimension'
      });
    });
    return errors;
  }

  function hasLocation(rendered, id) {
    const ids = rendered && rendered.semanticIds;
    return Boolean(ids && (typeof ids.has === 'function' ? ids.has(id) :
      Array.isArray(ids) && ids.indexOf(id) >= 0));
  }

  function territoryCodes(primary, peer) {
    function supports(derived, code) {
      const options = derived && derived.options || [];
      if (code === 'universal') return options.some(function (row) {
        return row.option === null;
      });
      return options.length === 1 && options[0].option === null ||
        options.some(function (row) { return row.option === code; });
    }
    const codes = new Set(['universal']);
    [primary, peer].forEach(function (derived) {
      (derived && derived.options || []).forEach(function (row) {
        if (row.option !== null) codes.add(row.option);
      });
    });
    return Array.from(codes).filter(function (code) {
      return supports(primary, code) && supports(peer, code);
    }).sort(function (left, right) {
      if (left === 'universal') return -1;
      if (right === 'universal') return 1;
      return left.localeCompare(right);
    });
  }

  async function derivePeer(input) {
    const peer = input.peer;
    const year = input.date.slice(0, 4);
    const rows = await Promise.all([
      input.load('structure/rubrics/' + peer + '.json'),
      input.load('structure/calendar/' + peer + '/' + year + '.json.gz')
    ]);
    return input.Model.derive({ date: input.date, rubrics: rows[0], year: rows[1] });
  }

  /** The Mass, or its form, that a book leaves open on a day; null when one is read. */
  function massChoice(result) {
    return (result.events || []).length ? null : (result.unresolvedChoices || [])[0] || null;
  }

  /** Whether the book has a weekday take its prayers from another Mass, as Read asks for them. */
  async function prayersToChoose(input, side, mass) {
    const own = (mass.propers || []).some(function (row) { return row.name === 'Collect'; });
    if (mass.kind !== 'seasonal' || own) return false;
    const rubrics = await input.load('structure/rubrics/' + side.derived.calendar + '.json');
    return Boolean(input.Model.weekdayOrationChoices({ derived: side.derived, rubrics: rubrics,
      structure: side.structure, territory: side.branch.option, mass: mass.key }));
  }

  async function build(input) {
    const { Comparison, View } = requireCompare();
    const comparison = input.state.comparison;
    if (!comparison || comparison.dimension !== 'recension' ||
        comparison.sides.length !== 2 || comparison.anchor.territorialContext === undefined) {
      throw new Error('Day Compare needs an explicit two-edition recension and territory');
    }
    const primary = comparison.sides[0];
    const peer = comparison.sides[1];
    if (primary.edition.id !== input.state.edition.id ||
        primary.calendar.id !== input.state.calendar.id ||
        primary.edition.id === peer.edition.id) {
      throw new Error('Day Compare side identities disagree with the selected state');
    }
    const peerDerived = input.peerDerived || await derivePeer({
      peer: peer.calendar.id, date: comparison.anchor.civilDate,
      load: input.load, Model: input.Model
    });
    if (!input.isCurrent()) return null;
    const territory = comparison.anchor.territorialContext;
    const heldTerritories = territoryCodes(input.derived, peerDerived);
    if (heldTerritories.indexOf(territory) < 0) {
      throw refusal('territory', 'the explicit territory has no comparable calendar branch on both sides');
    }
    const results = comparison.sides.map(function (descriptor, index) {
      const derived = index === 0 ? input.derived : peerDerived;
      const branch = branchOf(derived, territory);
      const structure = input.structures[descriptor.edition.id];
      if (!structure) throw new Error('the comparison side has no held Proper structure');
      const wanted = sideRequest(input.state, descriptor, derived.options.length > 1 ? territory : 'universal');
      const key = wanted.selectedReadableFormulary && wanted.selectedReadableFormulary.id;
      if (index && key && !(branch.readable || []).some(function (row) { return row.key === key; })) {
        throw refusal('peer-mass', 'the second book does not offer this Mass on this date');
      }
      const mass = index && wanted.form && (structure.masses || []).find(function (row) { return row.key === key; });
      if (mass && !(mass.forms || []).some(function (row) { return row.id === wanted.form; })) {
        throw refusal('peer-form', 'the Mass of the second book has no such form');
      }
      // The same page of the day that Read shows, with the longer or principal
      // text where the book ranks one first.
      const result = input.Adapters.adaptDayPage({
        request: input.Adapters.dayPageRequest(wanted, branch, derived.options),
        derived: derived, rubrics: index ? null : input.rubrics || null, structure: structure,
        ordinary: input.ordinaries && input.ordinaries[descriptor.edition.id] || null
      });
      return { id: descriptor.id, result: result, structure: structure, derived: derived, branch: branch };
    });
    // A book with several Masses on the day is asked about first; none is taken.
    const open = results.filter(function (side) { return massChoice(side.result); });
    if (open.length && input.offerChoices) {
      return { open: open.map(function (side) { return side.id; }), sides: results,
        derived: results.map(function (side) { return side.derived; }) };
    }
    if (open.length) throw new Error('one of these missals has several Masses on this day; choose one first');
    results.forEach(function (side) {
      if (!side.result.resolved) throw new Error('one of these missals has no Mass for this day here');
    });
    const view = Comparison.compare({ comparison: comparison, sides: results.map(function (one) {
      return { id: one.id, result: one.result };
    }) });
    const renderedSides = await Promise.all(results.map(async function (side) {
      const mass = (side.structure.masses || []).find(function (one) {
        return one.key === side.result.resolved.formulary;
      });
      if (!mass) throw new Error('the selected comparison formulary is not held');
      const bible = input.bibles.find(function (one) {
        return one.id === side.result.request.bible.id;
      });
      if (!bible) throw new Error('the selected comparison Bible is not held');
      const loaded = await input.T.fetchFragments(bible, input.T.citationsOf(mass), side.result.request, input.bibles);
      const missal = input.missals.find(function (one) {
        return one.id === side.result.resolved.edition;
      });
      return {
        id: side.id,
        label: root.Triptych.missalLabel(missal),
        shortLabel: root.Triptych.missalLabel(missal, true),
        structure: side.structure,
        mass: mass,
        bible: bible,
        fragments: loaded.fragments, companion: loaded.companion,
        // The service that this book prints apart, before the Mass.
        before: side.result.precedingService && side.result.precedingService.label || null,
        prayersToChoose: await prayersToChoose(input, side, mass)
      };
    }));
    if (!input.isCurrent()) return null;
    const rendered = View.render({ view: view, sides: renderedSides,
      place: territory === 'universal' ? null : placeWords(input.T, territory) });
    return { view: view, rendered: rendered, derived: results.map(function (row) {
      return row.derived;
    }) };
  }

  function compareLocation(location, result) {
    if (!location || location.kind !== 'event') return location;
    const event = result && (result.events || []).find(function (one) {
      return one.id === location.id;
    });
    const slot = event && event.semanticSlot;
    const Comparison = root.LiturgyReaderComparison;
    return slot && slot.state === 'mapped' && (!Comparison || Comparison.SLOT_ORDER.indexOf(slot.identity.id) >= 0)
      ? { kind: 'event', id: 'compare/proper/' + slot.identity.id }
      : { kind: 'top', id: null };
  }

  function fromCompareLocation(location, result) {
    if (!location || location.kind !== 'event') return location;
    const match = /^compare\/proper\/(.+?)(?:\/\d)?$/.exec(location.id || '');
    if (!match) return { kind: 'top', id: null };
    const event = result && (result.events || []).find(function (one) {
      return one.id === match[1] || one.semanticSlot && one.semanticSlot.state === 'mapped' &&
        one.semanticSlot.identity.id === match[1];
    });
    return event ? { kind: 'event', id: event.id } : { kind: 'top', id: null };
  }

  function summary(view) {
    return {
      dimension: view.dimension,
      anchor: view.anchor,
      calendarResults: view.calendarResults,
      sides: view.sides.map(function (side) {
        return { id: side.id, resolved: side.result.resolved,
          coverage: side.result.coverage, unresolvedChoices: side.result.unresolvedChoices };
      }),
      units: view.units.map(function (unit) {
        return { semanticSlot: unit.semanticSlot, relation: unit.relation,
          sides: unit.sides.map(function (cell) {
            return { id: cell.id, status: cell.status,
              eventId: cell.event && cell.event.id || null };
          }) };
      })
    };
  }

  function commit(input) {
    const view = input.built.view;
    const state = input.state;
    input.runtime.compareView = view;
    offered = input.missals || [];
    input.runtime.result = view.sides[0].result;
    input.runtime.branch = input.built.derived[0].options.find(function (one) {
      return (one.option || 'universal') === view.anchor.territorialContext;
    }) || null;
    root.TriptychSourceChoiceControls.replaceReading(input.reading, input.built.rendered.fragment, input.runtime);
    input.reading.setAttribute('aria-busy', 'false');
    input.readerShell.setContents(input.built.rendered.contents);
    root.Triptych.showTitle(input.title, 'Two missals, side by side');
    input.dateLine.textContent = input.longDate(
      input.built.derived[0].date, input.built.derived[0].weekday
    );
    const editions = view.sides.map(function (side) {
      const row = input.missals.find(function (one) {
        return one.id === side.result.resolved.edition;
      });
      return root.Triptych.missalLabel(row);
    });
    input.commitOutcomePresentation({
      mode: 'compare', outcome: 'ready', outcomeClass: 'ready',
      metadata: editions.join(' · ') + ' · ' + placeWords(root.Triptych, view.anchor.territorialContext) +
        ' · ' + input.humanLanguage(state.languages.orations) + ' orations'
    });
    const unavailable = view.units.some(function (unit) {
      return unit.sides.some(function (cell) { return cell.status === 'text-unavailable'; });
    });
    input.coverageNotice.textContent = unavailable
      ? 'Some texts are not here in one of the two missals. Each is named below.' : '';
    input.coverageNotice.hidden = !unavailable;
    document.title = 'Calendar comparison — Day — Triptych';
    input.refreshDetailsAfterOutcome();
  }

  /**
   * A day on which a book has several Masses, or a Mass several forms: the two
   * books stand beside each other as ever, and the open side asks its question.
   */
  function presentChoices(input, built) {
    const T = root.Triptych;
    const runtime = input.runtime;
    const missalOf = function (side) {
      return runtime.missals.find(function (one) { return one.id === side.result.request.edition.id; });
    };
    const page = T.el('section', 'compare-calendar-results compare-choices');
    page.tabIndex = -1;
    page.dataset.semanticLocation = 'compare/calendar-result';
    page.dataset.semanticEventId = 'compare/calendar-result';
    const lead = T.el('p', 'compare-calendar-relation', built.open.length > 1
      ? 'Both missals have more than one Mass here. Choose one in each to compare them.'
      : 'One of these missals has more than one Mass here. Choose the one to compare.');
    const pair = T.el('div', 'compare-calendar-pair');
    built.sides.forEach(function (side, index) {
      // Each book names its Masses from its own titles.
      T.useTitles(side.structure, input.state);
      const column = T.el('div', 'compare-calendar-side');
      column.dataset.compareSide = side.id;
      column.appendChild(T.el('h3', null, T.missalLabel(missalOf(side))));
      const mass = side.result.resolved && (side.structure.masses || []).find(function (one) {
        return one.key === side.result.resolved.formulary;
      });
      if (mass) column.appendChild(T.titleNode('p', mass, 'compare-calendar-name'));
      if (massChoice(side.result)) {
        const keys = index ? ['peer-mass', 'peer-form'] : ['mass', 'form'];
        column.appendChild(input.choiceDocument(side.result, side.branch, side.structure, null, {
          suffix: '-' + side.id,
          read: function (key, form) {
            input.navigate({ [keys[0]]: key, [keys[1]]: form }, ['location'],
              { location: { kind: 'top', id: null }, modeFocus: false });
          }
        }).node);
      } else if (!mass) {
        column.appendChild(T.el('p', 'compare-calendar-meta', 'This missal has no Mass for this day here.'));
      }
      pair.appendChild(column);
    });
    T.useTitles(built.sides[0].structure, input.state);
    page.append(lead, pair);
    root.TriptychSourceChoiceControls.replaceReading(document.getElementById('reader-document'), page, runtime);
    document.getElementById('reader-document').setAttribute('aria-busy', 'false');
    input.readerShell.setContents([{ id: 'compare/calendar-result', label: 'Masses to choose from', element: page }]);
    T.showTitle(document.getElementById('celebration-title'), 'Two missals, side by side');
    document.getElementById('celebration-date').textContent =
      input.longDate(built.derived[0].date, built.derived[0].weekday);
    input.commitOutcomePresentation({ mode: 'compare', outcome: 'unresolved', outcomeClass: 'unresolved',
      metadata: built.sides.map(function (side) { return T.missalLabel(missalOf(side)); })
        .concat('A Mass is still to be chosen').join(' · ') });
    const notice = document.getElementById('coverage-notice');
    notice.textContent = '';
    notice.hidden = true;
    document.title = 'Calendar comparison — Day — Triptych';
    input.refreshDetailsAfterOutcome();
  }

  /** The way back to a side's other Masses, where the address has named one. */
  function offerOthers(input, built) {
    const T = root.Triptych;
    const sides = built.rendered.fragment.querySelectorAll('.compare-calendar-side');
    [input.state, input.state.comparison.sides[1]].forEach(function (asked, index) {
      if (!asked.selectedReadableFormulary || !sides[index]) return;
      const button = T.el('button', 'other-text-action', 'Choose another Mass');
      button.type = 'button';
      button.addEventListener('click', function () {
        input.navigate({}, (index ? ['peer-mass', 'peer-form'] : ['mass', 'form', 'proper-choices']).concat('location'),
          { location: { kind: 'top', id: null } });
      });
      const name = sides[index].querySelector('.compare-calendar-name');
      if (name) name.after(button);
      else sides[index].appendChild(button);
    });
  }

  async function present(input) {
    const runtime = input.runtime;
    const T = root.Triptych;
    const built = await build({
      state: input.state, derived: input.assembled.derived,
      peerDerived: input.assembled.peerDerived,
      structures: input.assembled.structures, load: input.load,
      Model: root.MassAssembly, Adapters: root.LiturgyReaderStateAdapters,
      rubrics: input.assembled.rubrics, ordinaries: input.assembled.ordinaries,
      T: T, bibles: runtime.bibles, missals: runtime.missals,
      offerChoices: true, isCurrent: input.isCurrent
    });
    if (!built || !input.isCurrent()) return;
    if (built.open) {
      presentChoices(input, built);
      input.populateDateSurface();
      root.dayReaderDebug.semantic = { dimension: 'recension', open: built.open };
      input.restorePendingNavigation(input.pendingNavigation);
      return;
    }
    offerOthers(input, built);
    const location = input.state.semanticLocation;
    if (location && !hasLocation(built.rendered, location.eventId)) {
      input.renderFailure([{ code: 'invalid-semantic-location', path: 'location',
        message: 'the explicit Compare location is not in these paired units' }],
      { mode: 'compare' });
      return;
    }
    commit({ built: built, state: input.state, runtime: runtime,
      reading: document.getElementById('reader-document'),
      title: document.getElementById('celebration-title'),
      dateLine: document.getElementById('celebration-date'),
      coverageNotice: document.getElementById('coverage-notice'),
      readerShell: input.readerShell, missals: runtime.missals,
      longDate: input.longDate, humanLanguage: T.languageName,
      commitOutcomePresentation: input.commitOutcomePresentation,
      refreshDetailsAfterOutcome: input.refreshDetailsAfterOutcome });
    input.populateDateSurface();
    root.dayReaderDebug.semantic = summary(built.view);
    input.restorePendingNavigation(input.pendingNavigation);
    if (input.modeStartedAt !== null) {
      root.dayReaderDebug.lastModeSwitchMs = performance.now() - input.modeStartedAt;
    }
  }

  function populateDetails(input) {
    const body = input.body;
    const view = input.view;
    body.replaceChildren();
    const selection = input.T.el('section', 'details-section');
    selection.appendChild(input.T.el('h3', null, 'Compare selection'));
    selection.appendChild(input.T.el('p', null,
      'Both books are opened at the same date and place, and each follows its own calendar. Sharing a place in the Mass does not mean that the words are the same, or that one text came from the other.'));
    // The page names the Mass of each book; the view has only its key.
    const shown = document.querySelectorAll('.compare-calendar-side');
    const list = input.T.el('dl');
    [['Date', input.longDate(view.anchor.civilDate)], ['Place', placeWords(input.T, view.anchor.territorialContext)]].forEach(function (row) {
      list.appendChild(input.T.el('dt', null, row[0]));
      list.appendChild(input.T.el('dd', null, row[1]));
    });
    view.calendarResults.forEach(function (row, index) {
      const missal = offered.find(function (one) { return one.id === row.id; });
      list.appendChild(input.T.el('dt', null, missal ? input.T.missalLabel(missal) : row.id));
      const name = shown[index] && shown[index].querySelector('.compare-calendar-name');
      list.appendChild(input.T.el('dd', null, name ? name.textContent : 'No Mass is settled here'));
    });
    selection.appendChild(list);
    body.appendChild(selection);
  }

  function bindControls(input) {
    const setup = document.getElementById('compare-setup');
    const button = document.querySelector('[data-mode="compare"]');
    if (!setup || !button) return; // The protected visual prototype has no Compare controls.
    const peerSelect = document.getElementById('reader-compare-peer');
    const territorySelect = document.getElementById('reader-compare-territory');
    const note = document.getElementById('compare-setup-note');
    let serial = 0;

    function fill(select, rows, placeholder) {
      select.replaceChildren(new Option(placeholder, ''));
      rows.forEach(function (row) { select.appendChild(new Option(row.label, row.id)); });
    }

    async function selectPeer(wantedTerritory) {
      const sequence = ++serial;
      fill(territorySelect, [], 'Choose a place');
      territorySelect.disabled = true;
      if (!peerSelect.value || !input.runtime.normalized) return;
      note.textContent = 'Loading the other book’s calendar…';
      try {
        const derived = await derivePeer({
          peer: peerSelect.value,
          date: input.runtime.normalized.state.civilDate,
          load: input.load,
          Model: input.Model
        });
        if (sequence !== serial) return;
        const codes = territoryCodes(input.runtime.derived, derived);
        fill(territorySelect, codes.map(function (id) {
          return { id: id, label: placeWords(input.T, id) };
        }), 'Choose a place');
        territorySelect.disabled = !codes.length;
        // Most days are kept alike everywhere, and there is nothing to ask.
        territorySelect.value = codes.indexOf(wantedTerritory) >= 0 ? wantedTerritory
          : codes.length === 1 ? codes[0] : '';
        territorySelect.closest('.surface-field, div').hidden = codes.length === 1;
        note.textContent = codes.length === 1 ? 'Each book follows its own calendar for this day.'
          : codes.length ? 'This feast is kept on different days in different places. Choose one.'
            : 'These two calendars have no place in common for this date.';
      } catch (error) {
        if (sequence !== serial) return;
        note.textContent = 'The other calendar could not be loaded: ' + error.message;
      }
    }

    button.addEventListener('click', function () {
      setup.hidden = false;
      const state = input.runtime.normalized && input.runtime.normalized.state;
      if (!state) {
        note.textContent = 'Choose a date before comparing two books.';
        fill(peerSelect, [], 'Choose an edition');
        fill(territorySelect, [], 'Choose a place');
        return;
      }
      fill(peerSelect, input.runtime.missals.filter(function (row) {
        return row.id !== state.edition.id;
      }).map(function (row) {
        return { id: row.id, label: root.Triptych.missalLabel(row) };
      }), 'Choose an edition');
      const existing = state.comparison;
      peerSelect.value = existing && existing.sides[1].edition.id || '';
      selectPeer(existing && existing.anchor.territorialContext || '');
      peerSelect.focus({ preventScroll: true });
    });
    peerSelect.addEventListener('change', function () { selectPeer(''); });
    setup.addEventListener('submit', function (event) {
      event.preventDefault();
      if (!input.runtime.normalized || !peerSelect.value || !territorySelect.value) return;
      const location = compareLocation(
        input.readerShell.captureSemanticLocation(), input.runtime.result
      );
      input.readerShell.close({ restoreFocus: false, restoreScroll: false });
      setup.hidden = true;
      input.onModeSwitch();
      input.navigate({
        mode: 'compare', compare: 'recension',
        'peer-missal': peerSelect.value, territory: territorySelect.value
      }, ['translation-witness', 'ordinary-lang'].concat(
        input.variantKeys(input.runtime.manifests.ordinaryIndex)
      ), { location: location, modeFocus: true });
    });
  }

  root.TriptychDayCompare = Object.freeze({
    build: build,
    derivePeer: derivePeer,
    territoryCodes: territoryCodes,
    placeWords: placeWords,
    sideRequest: sideRequest,
    preflight: preflight,
    settlePlace: settlePlace,
    massChoice: massChoice,
    hasLocation: hasLocation,
    compareLocation: compareLocation,
    fromCompareLocation: fromCompareLocation,
    summary: summary,
    commit: commit,
    present: present,
    populateDetails: populateDetails,
    bindControls: bindControls
  });
}(typeof globalThis !== 'undefined' ? globalThis : this));
