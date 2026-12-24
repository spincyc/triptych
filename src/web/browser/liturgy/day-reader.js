/* Production Day Read/Missal controller over production assembly, state, and renderers. */
'use strict';

(function () {
  const T = window.Triptych;
  const Model = window.MassAssembly;
  const Contract = window.LiturgyReaderState;
  const Adapters = window.LiturgyReaderStateAdapters;
  const Shell = window.TriptychReaderShell;
  let OrdinaryRenderer = window.TriptychOrdinaryRenderer;
  // Arrives with its first use; see reader-optional-runtime.js.
  let DayCompare = window.TriptychDayCompare;
  const DayStudy = window.TriptychDayStudy;
  let DayReadPayload = window.TriptychDayReadPayload;

  // A Mass assembled without one of these would silently lose words.
  const missingModules = ['Triptych', 'MassAssembly', 'LiturgyReaderState', 'LiturgyReaderStateAdapters',
    'TriptychReaderShell', 'TriptychSourceChoiceControls', 'TriptychDayStudy', 'OrdinarySeating',
    'TriptychOrationConclusions', 'TriptychSourceLocalActorSequences'].filter(name => !window[name]);
  if (missingModules.length) {
    moduleFailure();
    throw new Error('Day reader requires production browser, assembly, state, adapter, and shell modules: ' +
      missingModules.join(', '));
  }

  function moduleFailure() {
    document.getElementById('reader-document').textContent =
      'Part of this reader did not load. Check the connection, then reload the page.';
    import('./reader-place.js').then(() => window.TriptychReaderPlace.moduleFailure());
  }

  const PATHS = Object.freeze({
    rubricsIndex: 'structure/rubrics/index.json',
    propersIndex: 'structure/propers/index.json',
    ordinaryIndex: 'structure/ordinary/index.json'
  });
  const MONTHS = [
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December'
  ];
  const WEEKDAY_NAMES = {
    sunday: 'Sunday', monday: 'Monday', tuesday: 'Tuesday', wednesday: 'Wednesday',
    thursday: 'Thursday', friday: 'Friday', saturday: 'Saturday'
  };

  const shellRoot = document.querySelector('[data-reader-shell]');
  const reading = document.getElementById('reader-document');
  const title = document.getElementById('celebration-title');
  const dateLine = document.getElementById('celebration-date');
  const metaLine = document.getElementById('celebration-meta');
  const coverageNotice = document.getElementById('coverage-notice');
  const detailsBody = document.querySelector('[data-reader-details]');
  const dateForm = document.getElementById('date-form');
  const dateInput = document.getElementById('reader-date');
  const missalSelect = document.getElementById('reader-missal');
  const bibleSelect = document.getElementById('reader-bible');
  const orationsSelect = document.getElementById('reader-orations');
  const formularyField = document.getElementById('reader-formulary-field');
  const formularySelect = document.getElementById('reader-formulary');
  const massFormField = document.getElementById('reader-mass-form-field');
  const massFormSelect = document.getElementById('reader-mass-form');
  const ordinaryLangField = document.getElementById('reader-ordinary-lang-field');
  const ordinaryLangSelect = document.getElementById('reader-ordinary-lang');
  const ordinaryOptionField = document.getElementById('reader-ordinary-option-field');
  const ordinaryOptionSelect = document.getElementById('reader-ordinary-option');
  const witnessField = document.getElementById('reader-witness-field');
  const witnessSelect = document.getElementById('reader-witness');
  const contextLine = document.querySelector('.reader-context');
  const instrumentMode = document.querySelector('[data-instrument-mode]');
  const modeAction = document.querySelector('[data-reader-action="mode"]');
  const modeState = modeAction.querySelector('.action-state');
  const modeButtons = Array.from(document.querySelectorAll('[data-mode]'));
  const documentToken = typeof crypto !== 'undefined' && typeof crypto.randomUUID === 'function'
    ? crypto.randomUUID() : String(performance.timeOrigin) + '-' + Math.random().toString(36).slice(2);

  let place = null;
  const cache = new Map();
  const derivations = new Map();
  const runtime = {
    manifests: null,
    normalized: null,
    result: null,
    derived: null,
    structure: null,
    ordinary: null,
    missals: [],
    bibles: [],
    branch: null,
    branches: [],
    rubrics: null,
    detailsLoaded: false,
    deferred: [],
    outcome: 'loading',
    serial: 0,
    mode: null,
    pendingLocation: null,
    pendingModeFocus: false,
    pendingFocus: null,
    modeStartedAt: null,
    compareView: null,
    dedicationAttestation: null
  };

  // Absent on the retained prototype pages alone.
  const Preferences = window.TriptychReaderPreferences || null;

  function rememberedPreferences() { return Preferences ? Preferences.selection(window) : {}; }

  /** The address, with this browser's saved setup where it says nothing. */
  function parseAddress(keys) {
    const parsed = Contract.parseLegacy('day', window.location.hash, { variantKeys: keys });
    return Preferences ? Contract.withRemembered(parsed, Preferences.read(window)) : parsed;
  }

  window.dayReaderDebug = {
    candidate: true,
    shellBehavior: 'persistent',
    ready: false,
    renders: 0,
    detailsBuilds: 0,
    loads: {},
    state: null,
    semantic: null,
    deferred: [],
    legacy: null,
    outcome: 'loading',
    outcomeClass: 'loading',
    mode: null,
    error: null,
    derivations: 0,
    modeSwitches: 0,
    lastModeSwitchMs: null,
    ordinaryPresentations: 0,
    occasions: [],
    pendingNavigation: null,
    documentToken: documentToken,
    committedRender: null
  };

  function load(path) {
    return T.loadReaderJSON(cache, path, window.dayReaderDebug.loads);
  }

  function todayISO() {
    const now = new Date();
    return [
      now.getFullYear(),
      String(now.getMonth() + 1).padStart(2, '0'),
      String(now.getDate()).padStart(2, '0')
    ].join('-');
  }

  function longDate(iso, weekday) {
    const parts = String(iso).split('-');
    return (WEEKDAY_NAMES[weekday] || '') + ' ' + Number(parts[2]) + ' ' +
      MONTHS[Number(parts[1]) - 1] + ' ' + parts[0];
  }

  function humanLanguage(code) {
    return T.languageName(code || 'la');
  }

  function missalRow(id) {
    return runtime.missals.find(function (row) { return row.id === id; }) || null;
  }

  function bibleRow(id) {
    return runtime.bibles.find(function (row) { return row.id === id; }) || null;
  }

  function resultMass(result) {
    const key = result && result.resolved && result.resolved.formulary;
    return key && runtime.structure && (runtime.structure.masses || []).find(function (row) {
      return row.key === key;
    }) || null;
  }

  /** The recension caveat the Propers entrance states for the same structure. */
  function recensionFor(result) {
    return runtime.structure && T.recensionContext(runtime.structure, resultMass(result),
      function (id) { const row = missalRow(id); return T.missalLabel(row); });
  }

  function withRecensionNotice(result, text) {
    const recension = recensionFor(result);
    return [recension && recension.notice, text].filter(Boolean).join(' ');
  }

  function sourceProper(event, structure) {
    const hook = (event.sourceHooks || []).find(function (one) {
      return one.kind === 'proper-structure';
    });
    const match = hook && /^([^/]+)\/([^/]+)\/(\d{3})$/.exec(hook.id);
    const owner = match && match[1] === structure.calendar &&
      (structure.masses || []).find(function (mass) { return mass.key === match[2]; });
    return owner && (owner.propers || [])[Number(match[3]) - 1] || null;
  }

  function semanticProjection(result) {
    return result && Object.assign(window.TriptychSourceChoiceControls.projectSemanticResult(result), {
      formularyGap: result.formularyGap || null
    }, result.precedingService ? { precedingService: result.precedingService } : null);
  }

  function replaceReading(node) {
    reading.replaceChildren(node);
    reading.setAttribute('aria-busy', 'false');
    readerShell.setContents([]);
  }

  function clearSelectionState(outcome) {
    runtime.normalized = null;
    runtime.result = null;
    runtime.derived = null;
    runtime.colour = null;
    runtime.structure = null;
    runtime.ordinary = null;
    runtime.compareView = null;
    runtime.branch = null;
    runtime.branches = [];
    runtime.rubrics = null;
    runtime.deferred = [];
    runtime.outcome = outcome;
    runtime.mode = null;
    runtime.detailsLoaded = false;
    window.dayReaderDebug.state = null;
    window.dayReaderDebug.semantic = null;
    window.dayReaderDebug.deferred = [];
    window.dayReaderDebug.legacy = null;
    window.dayReaderDebug.outcome = outcome;
    window.dayReaderDebug.outcomeClass = outcome;
    window.dayReaderDebug.mode = null;
  }

  function renderFailure(errors, options) {
    const held = options || {};
    const outcome = held.outcome || 'invalid';
    const mode = Object.prototype.hasOwnProperty.call(held, 'mode') ? held.mode : runtime.mode;
    if (!held.preserveSelection) clearSelectionState(outcome);
    else {
      runtime.result = null;
      runtime.outcome = outcome;
      runtime.detailsLoaded = false;
      window.dayReaderDebug.semantic = null;
      window.dayReaderDebug.outcome = outcome;
    }
    commitOutcomePresentation({
      mode: mode,
      outcome: outcome,
      outcomeClass: held.outcomeClass || outcome,
      metadata: held.metadata || outcomeMetadata(mode, held.outcomeClass || outcome)
    });
    if (held.preserveSelection && runtime.normalized) populateDateSurface();
    else resetDateSurface();
    detailsBody.replaceChildren(T.el('p', 'surface-note', 'Details load when this surface is opened.'));
    replaceReading(place.refusal({ errors: errors, load: held.load, heading: held.heading,
      explanation: held.explanation || 'The reader rejected the explicit state and did not ' +
        'substitute another edition, date, Bible, language, locality, or formulary.' }));
    T.showTitle(title, 'Selection unavailable');
    document.title = 'Selection unavailable — Day — Triptych';
    dateLine.textContent = '';
    dayIdentity.update({ canStep: Boolean(place.requestedDate()) });
    coverageNotice.hidden = true;
    window.dayReaderDebug.error = (errors || []).map(function (one) {
      return { code: one.code || null, path: one.path || '', message: one.message || String(one) };
    });
    refreshDetailsAfterOutcome();
  }

  function variantKeys(ordinaryIndex) {
    const keys = [];
    ((ordinaryIndex && ordinaryIndex.calendars) || []).forEach(function (row) {
      (row.variants || []).forEach(function (key) {
        if (keys.indexOf(key) < 0) keys.push(key);
      });
    });
    return keys;
  }

  function requestedModeOf(parsed) {
    const duplicates = (parsed.duplicates || []).some(function (row) {
      return row.key === 'ordinary' || row.key === 'mode';
    });
    if (duplicates) return null;
    if (parsed.present.indexOf('mode') >= 0) {
      const mode = parsed.recognized.mode;
      if (Contract.MODES.indexOf(mode) < 0) return null;
      if (parsed.present.indexOf('ordinary') >= 0) {
        const legacy = parsed.recognized.ordinary === '1' ? 'missal' :
          (parsed.recognized.ordinary === '0' ? 'read' : null);
        if (legacy === null ||
            (['read', 'missal'].indexOf(mode) >= 0 && mode !== legacy)) return null;
      }
      return mode;
    }
    if (parsed.present.indexOf('ordinary') < 0) return 'read';
    if (parsed.recognized.ordinary === '0') return 'read';
    if (parsed.recognized.ordinary === '1') return 'missal';
    return null;
  }

  function modeLabel(mode) {
    if (mode === 'missal') return 'Missal';
    if (mode === 'read') return 'Read';
    if (mode === 'study') return 'Study';
    if (mode === 'compare') return 'Compare';
    return 'Mode unavailable';
  }

  function outcomeMetadata(mode, outcomeClass) {
    const labels = {
      loading: 'selection loading',
      invalid: 'explicit state rejected',
      deferred: 'valid state deferred',
      unresolved: 'valid state unresolved',
      unrenderable: 'valid selection unrenderable'
    };
    return ['Day', modeLabel(mode), labels[outcomeClass] || outcomeClass]
      .filter(Boolean).join(' · ');
  }

  async function loadManifests() {
    if (runtime.manifests) return runtime.manifests;
    const loaded = await Promise.all([
      T.loadBibles(),
      load(PATHS.rubricsIndex),
      load(PATHS.propersIndex),
      load(PATHS.ordinaryIndex)
    ]);
    if (!loaded[0].ok) throw new Error(loaded[0].message);
    runtime.bibles = loaded[0].bibles;
    // Offer only missals with both calendar rules and their own Propers.
    const offered = {};
    ((loaded[2] && loaded[2].missals) || []).forEach(function (row) { offered[row.id] = row; });
    runtime.missals = ((loaded[1] && loaded[1].calendars) || []).filter(function (row) {
      return Object.prototype.hasOwnProperty.call(offered, row.calendar);
    }).map(function (row) {
      return {
        id: row.calendar,
        label: T.missalLabel(row, true),
        edition: row.edition || null,
        qualification: offered[row.calendar].edition_qualification || null,
        code: row.code || null
      };
    });
    runtime.manifests = {
      bibles: { bibles: runtime.bibles },
      rubricsIndex: loaded[1],
      propersIndex: loaded[2],
      ordinaryIndex: loaded[3]
    };
    return runtime.manifests;
  }

  async function validateExplicitVariants(parsed, manifests, selectedMissal) {
    const variantPresent = (parsed.variantKeys || []).filter(function (key) {
      return parsed.present.indexOf(key) >= 0;
    });
    const languagePresent = parsed.present.indexOf('ordinary-lang') >= 0;
    if (!languagePresent && !variantPresent.length) return [];
    const calendar = ((manifests.ordinaryIndex && manifests.ordinaryIndex.calendars) || [])
      .find(function (row) { return row.calendar === selectedMissal; });
    const structures = calendar
      ? [await load('structure/ordinary/' + selectedMissal + '.json')]
      : [];
    const allowed = {};
    structures.forEach(function (structure) {
      (structure.variants || []).forEach(function (group) {
        if (!allowed[group.group]) allowed[group.group] = [];
        (group.options || []).forEach(function (option) {
          if (allowed[group.group].indexOf(option.id) < 0) allowed[group.group].push(option.id);
        });
      });
    });
    const errors = [];
    if (languagePresent && !structures.some(function (structure) {
      return (structure.languages || []).some(function (row) {
        return row.lang === parsed.recognized['ordinary-lang'];
      });
    })) {
      errors.push({
        code: 'invalid-explicit-value', path: 'ordinary-lang',
        message: 'the explicit Ordinary language is not applicable to the selected edition’s production Ordinary'
      });
    }
    variantPresent.forEach(function (key) {
      if (!allowed[key] || allowed[key].indexOf(parsed.recognized[key]) < 0) {
        errors.push({
          code: 'invalid-explicit-variant', path: key,
          message: 'the explicit option is not applicable to the selected edition’s production Ordinary'
        });
      }
    });
    return errors;
  }

  function preflightSelection(parsed, manifests, remembered) {
    const storedMissal = remembered && remembered.missal;
    const fallbackMissal = runtime.missals.some(function (row) { return row.id === storedMissal; })
      ? storedMissal : manifests.propersIndex.default;
    const wantedMissal = Object.prototype.hasOwnProperty.call(parsed.recognized, 'missal')
      ? parsed.recognized.missal : fallbackMissal;
    const wantedDate = Object.prototype.hasOwnProperty.call(parsed.recognized, 'date')
      ? parsed.recognized.date : todayISO();
    const errors = [];
    if (!runtime.missals.some(function (row) { return row.id === wantedMissal; })) {
      errors.push({ code: 'invalid-explicit-value', path: 'missal', message: 'the requested missal is not offered by the production rules index' });
    }
    if (!Contract.strictDate(wantedDate)) {
      errors.push({ code: 'invalid-explicit-value', path: 'date', message: 'the requested date is not a real YYYY-MM-DD civil date' });
    }
    if (parsed.present.indexOf('mode') >= 0 &&
        parsed.present.indexOf('ordinary') >= 0 && requestedModeOf(parsed) === null) {
      errors.push({
        code: 'conflicting-explicit-mode', path: 'mode',
        message: 'explicit mode conflicts with the legacy ordinary state'
      });
    }
    if (requestedModeOf(parsed) === 'compare') errors.push.apply(errors,
      DayCompare ? DayCompare.preflight(parsed, runtime.missals) : [{
        code: 'compare-unavailable', path: 'mode', message: 'Compare modules are unavailable'
      }] );
    return { ok: errors.length === 0, missal: wantedMissal, date: wantedDate, errors: errors };
  }

  function structurePath(id, forLanguages) {
    const row = (runtime.manifests.propersIndex.missals || []).find(function (one) { return one.id === id; });
    const reader = window.LiturgyReaderProperPayload;
    if (forLanguages && row && row.reader_index && reader) return reader.indexPath(id, row);
    if (reader && typeof reader.structurePath === 'function') return reader.structurePath(id, row);
    return (row && row.structure_file) || ('structure/propers/' + id + '.json');
  }

  async function assemble(parsed, manifests, preliminary) {
    const missal = preliminary.missal;
    // Retained shells predate the payload includes. They use the same loader
    // when served a thin index, without changing their protected HTML.
    if (!DayReadPayload && manifests.propersIndex.missals.some(function (row) { return row.reader_index; })) {
      await import('./reader-proper-payload.js');
      await import('./day-read-payload.js');
      DayReadPayload = window.TriptychDayReadPayload;
      if (!DayReadPayload) throw new Error('The Proper payload loader did not initialize');
    }
    const year = preliminary.date.slice(0, 4);
    const requestedMode = requestedModeOf(parsed);
    // Explicit dormant Ordinary state still gets source validation.
    const explicitOrdinary = parsed.present.indexOf('ordinary-lang') >= 0 ||
      (parsed.variantKeys || []).some(function (key) {
        return parsed.present.indexOf(key) >= 0;
      });
    const needsOrdinary = requestedMode === 'missal' ||
      (requestedMode === 'study' && parsed.recognized.ordinary === '1') || explicitOrdinary;
    const loadsOrdinary = needsOrdinary || missal === 'roman-1962';
    const ordRow = loadsOrdinary && !needsOrdinary &&
      (manifests.ordinaryIndex.calendars || []).find(r => r.calendar === missal);
    const paths = ['structure/rubrics/' + missal + '.json', 'structure/calendar/' + missal + '/' + year + '.json'];
    if (loadsOrdinary) paths.push(ordRow?.proper_rites_file || 'structure/ordinary/' + missal + '.json');
    const peer = requestedMode === 'compare' ? parsed.recognized['peer-missal'] : null;
    if (peer) paths.push('structure/rubrics/' + peer + '.json',
      'structure/calendar/' + peer + '/' + year + '.json');
    window.LiturgyReaderProperPayload?.warmDay({
      load, index: manifests.propersIndex, missal, parsed,
      mode: requestedMode, needsOrdinary
    });
    const rows = await Promise.all(paths.map(load));
    const derivationKey = missal + '/' + preliminary.date;
    let derived = derivations.get(derivationKey);
    if (!derived) {
      derived = Model.derive({ date: preliminary.date, rubrics: rows[0], year: rows[1] });
      derivations.set(derivationKey, derived);
      window.dayReaderDebug.derivations += 1;
    }
    const primaryStructure = DayReadPayload ? DayReadPayload.loadStructure({
      load: load, index: manifests.propersIndex, missal: missal,
      parsed: parsed, derived: derived, mode: requestedMode, needsOrdinary: needsOrdinary,
      ordinary: loadsOrdinary ? rows[2] : null
    }) : load(structurePath(missal));
    let peerStructure = null;
    let peerDerived = null;
    if (peer) {
      const offset = loadsOrdinary ? 3 : 2;
      peerDerived = Model.derive({ date: preliminary.date,
        rubrics: rows[offset], year: rows[offset + 1] });
      peerStructure = DayReadPayload ? DayReadPayload.loadStructure({
        load: load, index: manifests.propersIndex, missal: peer,
        parsed: parsed, derived: peerDerived, mode: requestedMode, needsOrdinary: false
      }) : load(structurePath(peer));
    }
    const selectedStructures = await Promise.all([primaryStructure, peerStructure]);
    let structure = selectedStructures[0];
    if (runtime.dedicationAttestation && requestedMode !== 'compare') {
      const attestation = runtime.dedicationAttestation;
      if (attestation.calendar !== missal || attestation.civilDate !== preliminary.date ||
          parsed.recognized.mass && parsed.recognized.mass !== attestation.mass ||
          (parsed.recognized.form || 'main') !== attestation.formId) {
        runtime.dedicationAttestation = null;
      }
    }
    const orationOwner = parsed.present.indexOf('oration-mass') >= 0;
    const dedication = requestedMode !== 'compare' ? runtime.dedicationAttestation : null;
    if (dedication) structure = await load(structurePath(missal));
    if (orationOwner) {
      derived = Model.selectWeekdayOrations({
        derived: derived, rubrics: rows[0], year: rows[1], structure: structure,
        territory: parsed.recognized['oration-territory'] || null,
        mass: parsed.recognized.mass || null, owner: parsed.recognized['oration-mass']
      }).derived;
    }
    if (dedication) {
      derived = Model.selectDedicationAnniversary({
        derived: derived, rubrics: rows[0], structure: structure,
        mass: parsed.recognized.mass || null, formId: parsed.recognized.form || 'main',
        territory: dedication.territory, attestation: dedication
      }).derived;
    }
    // A memorial takes the weekday's readings unless it has proper ones.
    const memorials = window.LiturgyMemorialReadings;
    if (memorials) structure = await memorials.prepare({
      structure: structure, derived: derived, load: load,
      hydrate: window.LiturgyReaderProperPayload && window.LiturgyReaderProperPayload.hydrate,
      choice: runtime.memorialReadings && runtime.memorialReadings[preliminary.date]
    });
    const structures = {};
    structures[missal] = structure;
    if (peer) structures[peer] = selectedStructures[1];
    const ordinaries = {};
    if (loadsOrdinary && rows[2]) ordinaries[missal] = rows[2];
    const context = Adapters.validationContext({
      entrance: 'day',
      bibles: manifests.bibles,
      rubricsIndex: manifests.rubricsIndex,
      properIndex: manifests.propersIndex,
      ordinaryIndex: manifests.ordinaryIndex,
      structures: structures,
      ordinaries: ordinaries,
      derived: derived
    });
    return {
      derived: derived,
      peerDerived: peerDerived,
      rubrics: rows[0],
      structure: structure,
      structures: structures,
      ordinary: loadsOrdinary ? rows[2] : null,
      context: context
    };
  }

  const dateControls = window.TriptychSourceChoiceControls.createDayDateControls({
    T: T, runtime: runtime, resultMass: resultMass, Adapters: Adapters,
    resolvableWitnessState: resolvableTranslationWitnessState,
    ordinaryVariantGroups: ordinaryVariantGroups, ordinarySelectionMap: ordinarySelectionMap,
    selectReading: readDaySelection, load: load,
    structurePath: function (id) { return structurePath(id, true); }
  });
  // Steps count from the date asked for, so quick presses each move one day
  // and a day that failed to open does not hold the reader there.
  function stepDate(delta) {
    const from = place && place.requestedDate() ||
      runtime.normalized && runtime.normalized.state.civilDate;
    if (!from) return;
    readerShell.close({ restoreFocus: false });
    navigate({ date: Model.shift(from, delta), mass: null,
      form: null, 'translation-witness': null, location: null },
      ['mass', 'form', 'translation-witness', 'location']);
  }
  const dayIdentity = window.TriptychSourceChoiceControls.createDayIdentityBar({
    T: T, onStep: stepDate
  });
  if (typeof T.onArrowStep === 'function') {
    T.onArrowStep(function (delta) {
      // Part-way down a Mass an arrow key is a slip, not a wish for another day.
      if (!place || !place.atTop() || readerShell.openSurface() || document.querySelector('dialog[open]')) return;
      stepDate(delta);
    });
  }

  function setDateSurfaceEnabled(enabled) { dateControls.setEnabled(enabled); }
  function resetDateSurface() { dateControls.reset(); }
  function populateDateSurface() { dateControls.populate(); }

  function definitionList(rows) {
    return window.TriptychSourceChoiceControls.definitionList(T, rows);
  }

  function populateDetails() {
    if (runtime.detailsLoaded) return;
    detailsBody.replaceChildren();
    if (runtime.outcome === 'loading') {
      detailsBody.appendChild(T.el('p', 'surface-note',
        'The current selection is still loading. Details will follow the committed result.'));
      return;
    }
    const state = runtime.normalized && runtime.normalized.state;
    if (runtime.compareView) {
      DayCompare.populateDetails({ body: detailsBody, view: runtime.compareView, T: T });
      runtime.detailsLoaded = true;
      window.dayReaderDebug.detailsBuilds += 1;
      return;
    }
    if (!state) {
      detailsBody.appendChild(T.el('p', 'surface-note',
        'No validated selection is available for the current ' + runtime.outcome + ' outcome.'));
      if (window.dayReaderDebug.error && window.dayReaderDebug.error.length) {
        const errors = T.el('ul');
        window.dayReaderDebug.error.forEach(function (error) {
          errors.appendChild(T.el('li', null, error.message));
        });
        detailsBody.appendChild(errors);
      }
      runtime.detailsLoaded = true;
      window.dayReaderDebug.detailsBuilds += 1;
      return;
    }
    const missal = missalRow(state.edition.id);
    const bible = bibleRow(state.bible.id);
    const firstResult = runtime.result || runtime.branches.map(function (row) {
      return row.result;
    }).find(Boolean) || null;
    const recension = recensionFor(firstResult);
    const selection = T.el('section', 'details-section');
    selection.appendChild(T.el('h3', null, 'Selection'));
    selection.appendChild(definitionList([
      ['Date', state.civilDate],
      ['Missal', T.missalLabel(missal)],
      ['Missal qualification', missal && missal.qualification],
      ['Territorial result', runtime.branches.length > 1
        ? runtime.branches.map(function (row) { return row.branch.option; }).join('; ')
        : (runtime.branch && runtime.branch.option || 'Universal')],
      ['Scripture', bible && bible.label || state.bible.id],
      ['Prayers', humanLanguage(state.languages.orations)],
      ['Mode', modeLabel(runtime.mode)],
      ['Ordinary', state.options.ordinary
        ? humanLanguage(state.languages.ordinary || 'en') : null],
      ['Chosen in the Ordinary', state.options.ordinary
        ? selectedOrdinaryOptionLabel(state, runtime.ordinary,
          runtime.branches.map(function (row) { return row.result; })) : null],
      ['Mass', runtime.branches.length > 1
        ? runtime.branches.map(function (row) {
          return row.result && row.result.resolved && row.result.resolved.formulary;
        }).filter(Boolean).join('; ')
        : (runtime.result && runtime.result.resolved && runtime.result.resolved.formulary)],
      ['Mass form', state.form ||
        (runtime.result && runtime.result.resolved && runtime.result.resolved.form)],
      ['Historical boundary — stands before', recension && recension.boundaryLabel],
      ['Recension coverage', recension && recension.coverage],
      ['Proper recension basis', recension && recension.coverageBasis],
      ['Proper text source', recension && recension.textSource],
      ['Inheritance basis', recension && recension.inheritanceBasis],
      ['Text coverage', withRecensionNotice(firstResult, runtime.branches.map(function (row) {
        return row.result && coverageMessage(row.result, true);
      }).filter(Boolean).join(' '))]
    ]));
    detailsBody.appendChild(selection);

    if (runtime.result && runtime.result.resolved && (runtime.outcome === 'ready' ||
        (runtime.outcome === 'unresolved' && runtime.result.resolved.formulary))) {
      const calendar = T.el('section', 'details-section');
      calendar.appendChild(T.el('h3', null, 'Resolved Day result'));
      const winner = runtime.branch && runtime.branch.winner;
      calendar.appendChild(definitionList([
        ['Celebration', winner && window.TriptychReaderPlace.displayName(winner.name)],
        ['Rank', winner && (winner.rank || winner.grade || winner.class)],
        ['Vestments', runtime.colour && window.TriptychReaderPlace.colourText(runtime.colour)],
        ['Rule for the vestments', runtime.colour && runtime.colour.rule],
        ['Season', (function (season) { return season && T.titleCase(season); })(
          runtime.branch && runtime.branch.season !== undefined
            ? runtime.branch.season : runtime.derived && runtime.derived.season)],
        ['Standing', runtime.result.resolved && runtime.result.resolved.standing]
      ]));
      detailsBody.appendChild(calendar);
    }
    if (runtime.outcome !== 'ready') {
      const outcome = T.el('section', 'details-section');
      outcome.appendChild(T.el('h3', null, 'Reader outcome'));
      const ordinaryUnresolved = runtime.branches.some(function (row) {
        return row.result && (row.result.ordinaryUnresolved || []).length;
      });
      const selected = selectedOutcomeMessage(runtime.result);
      const open = ordinaryUnresolved
        ? 'Some Ordinary elements have unresolved applicability, so their text is not shown.'
        : runtime.branches.length > 1 && runtime.branches.some(function (row) {
          return row.result && row.result.resolved && !(row.result.unresolvedChoices || []).length;
        })
        ? 'The current request has rendered territorial results alongside a branch-local formulary choice that remains unresolved.'
        : selected ? null
        : 'The current request is validated, but no formulary outcome has been selected.';
      const messages = {
        deferred: 'An active request is valid and preserved, but is not yet rendered.',
        unresolved: [selected, open].filter(Boolean).join(' '),
        unrenderable: 'The current request is valid, but its semantic document cannot be rendered from the available production resources.'
      };
      outcome.appendChild(T.el('p', 'surface-note', messages[runtime.outcome] || 'This selection is not resolved.'));
      detailsBody.appendChild(outcome);
    }
    const resolvedMass = resultMass(runtime.result);
    const propersLinks = [];
    if (resolvedMass && resolvedMass.kind && state.edition && state.edition.id) {
      const pParams = new URLSearchParams({
        missal: state.edition.id, type: resolvedMass.kind, mass: resolvedMass.key,
        bible: state.bible.id, orations: state.languages.orations
      });
      if (runtime.result.resolved && runtime.result.resolved.form && runtime.result.resolved.form !== 'main') {
        pParams.set('form', runtime.result.resolved.form);
      }
      propersLinks.push({ label: 'Open this formulary in Propers', href: 'index.html#' + pParams.toString() });
    }
    propersLinks.push({ label: 'Browse the Propers', href: 'index.html' });
    const related = window.TriptychSourceChoiceControls.detailsLinkSection(T, 'Related reader', propersLinks);
    detailsBody.appendChild(Preferences ? Preferences.carrySetup(related, window, state) : related);
    detailsBody.appendChild(window.TriptychSourceChoiceControls.detailsElsewhere(T, state.edition.id));
    runtime.detailsLoaded = true;
    window.dayReaderDebug.detailsBuilds += 1;
  }

  /** An honoured explicit formulary or form is selected; only what is open is unresolved. */
  function selectedOutcomeMessage(result) {
    const resolved = result && result.resolved;
    const mass = resolved && resolved.formulary && resultMass(result);
    if (!mass) return null;
    const form = (mass.forms || []).find(function (row) { return row.id === resolved.form; });
    const open = (result.unresolvedChoices || []).map(function (choice) {
      const event = result.events.find(function (row) { return row.id === choice.id; });
      return (event && event.kind === 'proper-choice' ? T.properChoiceLabel(event) : choice.id) +
        ' (' + choice.options.map(function (option) {
          return T.titleCase(String(option.id).replace(/[-_]+/g, ' '));
        }).join(' or ') + ')';
    });
    const selected = result.request && result.request.selectedReadableFormulary;
    return (resolved.standing === 'unresolved' && !selected
      ? 'Readable formulary: ' : 'Selected formulary: ') + T.titleText(mass) +
      (resolved.form ? '; form: ' + (form ? form.name : resolved.form) : '') + '.' +
      (open.length ? ' Still to be chosen: ' + open.join('; ') + '. No option is selected silently.' : '');
  }

  function refreshDetailsAfterOutcome() {
    T.displayMissalWitnessLinks(shellRoot,
      window.TriptychSourceChoiceControls.dayWitnessLinks(T, runtime, sourceProper, resultMass));
    runtime.detailsLoaded = false;
    place.refill(detailsBody, function () {
      detailsBody.replaceChildren(T.el('p', 'surface-note',
        'Details load when this surface is opened.'));
      if (readerShell.openSurface() === 'details') populateDetails();
    });
  }

  const readerShell = Shell.create({
    root: shellRoot,
    reading: reading,
    beforeOpen: function (name) {
      if (name === 'details') populateDetails();
      if (name === 'date') populateDateSurface();
    },
    onContentsJump: writeContentsLocation,
    isHidden: function (node) { return Boolean(node.closest('.order-fold:not([open])')); }
  });
  // The folded parts the reader has opened, for as long as the page stays.
  const openFolds = new Set();

  function ordinaryVariantGroups(ordinary, results) {
    return ordinary ? window.OrdinarySeating.availableVariantGroups(ordinary, results) : [];
  }

  function ordinarySelectionMap(state, ordinary) {
    if (!ordinary) return {};
    const wanted = state && state.options && state.options.legitimate || {};
    return window.OrdinarySeating.selectionMap(ordinary, wanted);
  }

  function selectedOrdinaryOptionLabel(state, ordinary, results) {
    const groups = ordinaryVariantGroups(ordinary, results);
    if (!groups.length) return state && state.edition && state.edition.id === 'roman-1962'
      ? 'Roman Canon' : null;
    const selected = ordinarySelectionMap(state, ordinary);
    return groups.map(function (group) {
      const chosen = (group.options || []).find(function (option) {
        return option.id === selected[group.group];
      });
      if (!chosen) return group.name + ': choice unresolved';
      const keys = new Set();
      (ordinary.sections || []).forEach(function (section) {
        (section.elements || []).forEach(function (element) {
          if ((element.alternatives || []).some(function (alternative) {
            return alternative.group === group.group && alternative.option === chosen.id;
          }) || element.variant === chosen.id) keys.add(element.key);
        });
      });
      const held = results || [];
      const shown = held.some(function (result) {
        return (result && result.events || []).some(function (event) {
          return event.kind === 'ordinary-element' && keys.has(
            event.id.replace(/^ordinary-element\//, ''));
        });
      });
      const unresolved = held.some(function (result) {
        return (result && result.ordinaryUnresolved || []).some(function (row) {
          return keys.has(row.element);
        });
      });
      const status = shown ? '' : unresolved
        ? ' (applicability unresolved)' : ' (not appointed)';
      return group.name + ': ' + chosen.name + status;
    }).join('; ');
  }

  function commitOutcomePresentation(presentation) {
    const held = presentation || {};
    const mode = Contract.MODES.indexOf(held.mode) >= 0 ? held.mode : null;
    runtime.mode = mode;
    runtime.outcome = held.outcome || runtime.outcome;
    window.dayReaderDebug.mode = mode;
    window.dayReaderDebug.outcome = runtime.outcome;
    window.dayReaderDebug.outcomeClass = held.outcomeClass || runtime.outcome;
    const coverageDetails = coverageNotice.closest('.reader-coverage');
    if (coverageDetails && coverageDetails.dataset.coverageMode !== (mode || '')) {
      coverageDetails.open = false;
      coverageDetails.dataset.coverageMode = mode || '';
    }
    shellRoot.dataset.readerMode = mode || 'read';
    contextLine.textContent = 'Day · ' + modeLabel(mode);
    if (instrumentMode) instrumentMode.textContent = modeLabel(mode);
    modeState.textContent = mode ? modeLabel(mode) : 'Unavailable';
    DayStudy?.syncMode(mode);
    modeButtons.forEach(function (button) {
      button.setAttribute('aria-checked', String(Boolean(mode) && button.dataset.mode === mode));
    });
    if (Object.prototype.hasOwnProperty.call(held, 'metadata')) {
      metaLine.textContent = held.metadata || '';
    }
    document.body.classList.toggle('hides-rubrics', Boolean(
      runtime.normalized && runtime.normalized.state.apparatus &&
      runtime.normalized.state.apparatus.rubrics === false
    ));
  }

  function materialCoverageMessage(result) {
    const rows = (result && result.coverage) || [];
    if (result.partialReading) return null;
    if (rows.every(function (row) {
      return row.state === 'supported' && row.completeness === 'complete';
    }) && !(result.unresolvedChoices || []).length) return null;
    if ((result.unresolvedChoices || []).length) {
      return 'This Day result contains an unresolved choice. The reader has not selected one silently.';
    }
    if (rows.some(function (row) { return row.state === 'unavailable'; })) {
      return 'Some appointed text is unavailable in the selected edition or language; each held portion remains identified.';
    }
    if (rows.some(function (row) { return row.state === 'unsupported'; })) {
      return 'Part of this selection is outside the supported ' + modeLabel(runtime.mode) + ' boundary.';
    }
    if (rows.some(function (row) { return row.completeness === 'partial'; })) {
      return 'Some appointed text is not held in this repository; the available portions are shown.';
    }
    return 'This selection has a material coverage limitation.';
  }

  function coverageMessage(result, detail) {
    const report = T.summarizeCoverage(T.selectedCoverageUnits(result, runtime.structure || {}));
    const languages = result && result.request && result.request.languages || {};
    const describe = detail ? T.coverageSummaryText : T.coverageNoticeText;
    const ordinary = result && result.request && result.request.options.ordinary
      ? describe(T.summarizeCoverage(T.selectedOrdinaryCoverageUnits(result, runtime.ordinary)),
        languages.ordinary || 'en', languages.ordinaryWitness, 'Ordinary') : null;
    return [materialCoverageMessage(result),
      describe(report, languages.orations || 'la', languages.translationWitness), ordinary]
      .filter(Boolean).join(' ');
  }

  function reasoningParagraph(text, locus) {
    const paragraph = T.el('p', 'reasoning-note', text || '');
    if (locus) {
      paragraph.appendChild(document.createTextNode(' '));
      paragraph.appendChild(T.el('cite', 'reasoning-locus', locus));
    }
    return paragraph;
  }

  function reasoningLatin(text) {
    const paragraph = T.el('p', 'reasoning-latin', text);
    paragraph.lang = 'la';
    return paragraph;
  }

  const REASONING_SOURCE_WORDS = Object.freeze({
    index: 'in the calendar',
    implied: 'constituted from the season',
    arrived: 'transferred here'
  });

  const REASONING_ORDINALS = Object.freeze({ 2: 'Second', 3: 'Third' });

  function reasoningOrdinal(position) {
    return REASONING_ORDINALS[position] || 'Oration ' + position;
  }

  function appendOrationRuleReasoning(item, oration, branch) {
    if (oration.members) {
      item.appendChild(reasoningParagraph(oration.members.map(function (member) {
        return T.titleOf(member.of_name).text;
      }).join(' and ') + ': two inseparable prayers count as one.', oration.group_locus));
    }
    if (oration.why) item.appendChild(reasoningParagraph(oration.why, oration.locus));
    if (oration.conclusion) {
      item.appendChild(reasoningParagraph('Said under ' + oration.conclusion + '.'));
    }
    if (oration.alternative) {
      item.appendChild(reasoningParagraph(
        'The collect of ' + T.titleOf(oration.alternative.of_name).text +
        ' may be said in its place: ' + oration.alternative.what,
        oration.alternative.locus));
    }
    if (oration.private_only) item.appendChild(reasoningParagraph(oration.private_only));
    const sung = branch.orations && branch.orations.sung_non_conventual;
    if (!oration.private_only && branch.sungDiffers && sung && !sung.some(function (one) { return one.of === oration.of; })) {
      item.appendChild(reasoningParagraph(
        'Not said at a sung Mass that is not the conventual Mass.'));
    }
  }

  function appendProperReasoning(body, branch, rubrics, structure, result) {
    const series = branch.orations && (branch.orations.all || branch.orations.low_mass) || [];
    const subordinate = series.filter(function (row) { return row.position > 1 || row.members; });
    if (!subordinate.length) return;
    const slots = [];
    if (series[0] && series[0].label) {
      slots.push({ slot: series[0].label, what: null, locus: null });
    }
    ((rubrics.orations || {}).tracked_by || []).forEach(function (row) {
      if (row && row.slot) slots.push(row);
    });
    if (!slots.length) return;
    const mass = (structure.masses || []).find(function (row) {
      return result && result.resolved && row.key === result.resolved.formulary;
    });
    const heldNames = new Set(mass && !T.massIsUncompiled(mass)
      ? (mass.propers || []).filter(function (row) { return !T.isPlaceholder(row); })
        .map(function (row) { return row.name; }) : []);
    let applicableSlots = slots.filter(function (slot) { return heldNames.has(slot.slot); });
    const withoutHeldSlot = applicableSlots.length === 0;
    body.appendChild(T.el('h3', null, 'Appointed commemorations'));
    if (withoutHeldSlot) {
      body.appendChild(reasoningParagraph(
        'This corpus carries no oration slot for the day’s own Mass, so the reader ' +
        'cannot say which Proper each follows. They are appointed, not absent.'));
      const list = T.el('ul', 'reasoning-list');
      subordinate.forEach(function (oration) {
        const item = T.el('li');
        item.appendChild(T.el('strong', null,
          reasoningOrdinal(oration.position) + ' oration of ' + T.titleOf(oration.of_name).text));
        if (oration.kind) item.appendChild(document.createTextNode(' — ' + oration.kind + '.'));
        const orationMass = (structure.masses || []).find(function (row) {
          return row.key === (oration.source_key || oration.of);
        });
        const namedSlot = String(oration.label || '').replace(
          /^(?:second|third|oration \d+)\s+/i, '');
        const sourceSlot = namedSlot || series[0] && series[0].label || 'Collect';
        const matching = orationMass && (orationMass.propers || []).find(function (row) {
          return String(row.name).toLowerCase() === String(sourceSlot).toLowerCase() ||
            String(row.name).toLowerCase() === 'collect';
        });
        if (matching && matching.incipit) item.appendChild(reasoningLatin(matching.incipit));
        appendOrationRuleReasoning(item, oration, branch);
        list.appendChild(item);
      });
      body.appendChild(list);
      return;
    }
    applicableSlots.forEach(function (slot) {
      body.appendChild(T.el('h4', null, 'What follows the ' + String(slot.slot).toLowerCase()));
      if (slot.what) body.appendChild(reasoningParagraph(slot.what, slot.locus));
      const list = T.el('ul', 'reasoning-list');
      subordinate.forEach(function (oration) {
        const item = T.el('li');
        item.appendChild(T.el('strong', null,
          reasoningOrdinal(oration.position) + ' ' + String(slot.slot).toLowerCase() +
          ' of ' + T.titleOf(oration.of_name).text));
        if (oration.kind) item.appendChild(document.createTextNode(' — ' + oration.kind + '.'));
        const orationMass = (structure.masses || []).find(function (row) {
          return row.key === (oration.source_key || oration.of);
        });
        const matching = orationMass && (orationMass.propers || []).find(function (row) {
          return row.name === slot.slot;
        });
        if (matching && matching.incipit) {
          item.appendChild(reasoningLatin(matching.incipit));
        } else if (orationMass && !T.massIsUncompiled(orationMass)) {
          item.appendChild(reasoningParagraph(
            'Its ' + String(slot.slot).toLowerCase() + ' is appointed and is not transcribed here.'));
        }
        appendOrationRuleReasoning(item, oration, branch);
        list.appendChild(item);
      });
      body.appendChild(list);
    });
  }

  function appendOrdinaryReasoning(body, result, ordinary) {
    if (!ordinary || !result) return;
    const placements = (result.events || []).filter(function (event) {
      return event.kind === 'proper' && event.seat && event.seat.locus;
    });
    if (placements.length) {
      body.appendChild(T.el('h3', null, 'Placement in the Ordinary'));
      const list = T.el('ul', 'reasoning-list');
      placements.forEach(function (event) {
        const item = T.el('li');
        item.appendChild(T.el('strong', null, event.editionSlotLabel || event.id));
        item.appendChild(reasoningParagraph('Seated here by ' + event.seat.locus + '.'));
        list.appendChild(item);
      });
      body.appendChild(list);
    }
    if (ordinary.derived_from || ordinary.slots_derived_from) {
      const notes = T.el('details', 'edition-transcription-notes');
      notes.appendChild(T.el('summary', null, 'Ordinary resolution — edition & transcription notes'));
      if (ordinary.derived_from) notes.appendChild(reasoningParagraph(ordinary.derived_from));
      if (ordinary.slots_derived_from) {
        notes.appendChild(reasoningParagraph(ordinary.slots_derived_from));
      }
      body.appendChild(notes);
    }
    const shownElements = new Set((result.events || []).filter(function (event) {
      return event.kind === 'ordinary-element' || event.kind === 'ordinary_element';
    }).map(function (event) {
      return event.id.replace(/^ordinary-element\//, '');
    }));
    const notes = [];
    (ordinary.sections || []).forEach(function (section) {
      (section.elements || []).forEach(function (element) {
        if (element.note && shownElements.has(element.key)) notes.push(element);
      });
    });
    if (notes.length) {
      body.appendChild(T.el('h3', null, 'Ordinary source notes'));
      const list = T.el('ul', 'reasoning-list');
      notes.forEach(function (element) {
        const item = T.el('li');
        item.dataset.reasoningOrdinaryElement = element.key;
        item.appendChild(T.el('strong', null, element.name || element.key));
        item.appendChild(reasoningParagraph(element.note));
        list.appendChild(item);
      });
      body.appendChild(list);
    }
  }

  function reasoningApparatus(branch, rubrics, structure, result, ordinary) {
    const apparatus = document.createElement('details');
    apparatus.className = 'day-reasoning';
    apparatus.dataset.reasoningBranch = branch.option || 'universal';
    apparatus.appendChild(T.el('summary', null, 'Why this Mass'));
    const body = T.el('div', 'day-reasoning-body');
    const winner = branch.winner;
    if (winner) {
      const lead = T.el('p', 'reasoning-lead');
      lead.appendChild(T.titleNode('strong', winner.name));
      lead.appendChild(document.createTextNode(winner.row !== null && winner.row !== undefined
        ? (winner.optional ? ' stands highest at ' : ' takes the day at ') +
          Model.placeWord(rubrics) + ' ' + winner.row +
          (winner.class && !winner.grade ? ', class ' + winner.class : '') + '.'
        : ' takes the day.'));
      body.appendChild(lead);
      if (winner.rowLabel) body.appendChild(reasoningParagraph(winner.rowLabel, winner.locus));
      if (winner.why && winner.why !== winner.rowLabel) {
        body.appendChild(reasoningParagraph(winner.why, winner.locus));
      }
      if (winner.source) {
        body.appendChild(reasoningParagraph(
          REASONING_SOURCE_WORDS[winner.source] || winner.source));
      }
      if (winner.optional) {
        body.appendChild(reasoningParagraph(
          'It is optional; the day below it may be kept instead.', winner.locus));
      }
      if (winner.territorial) {
        body.appendChild(reasoningParagraph(
          'This result holds only under the source-defined territorial branch “' +
          winner.territorial + '”.'));
      }
      if (winner.formulary && winner.formulary.kind === 'own') {
        if (winner.formulary.why) {
          body.appendChild(reasoningParagraph(winner.formulary.why, winner.formulary.locus));
        }
        if (winner.formulary.latin) body.appendChild(reasoningLatin(winner.formulary.latin));
        if (winner.formulary.printed) {
          body.appendChild(reasoningParagraph(
            'The Missal prints it under the heading “' + winner.formulary.printed + '”.'));
        }
        if (winner.formulary.note) body.appendChild(reasoningParagraph(winner.formulary.note));
      } else if (winner.formulary && winner.formulary.kind === 'borrowed') {
        body.appendChild(reasoningParagraph(
          'This day takes ' + T.titleText(winner.formulary.name) + '.',
          winner.formulary.rule && winner.formulary.rule.locus));
        if (winner.formulary.rule && winner.formulary.rule.rule) {
          body.appendChild(reasoningParagraph(winner.formulary.rule.rule));
        }
      }
    } else if (branch.choice) {
      body.appendChild(reasoningParagraph(
        branch.choice.what + ': ' + (branch.choice.among || []).map(function (row) {
          return T.titleText(row.name);
        }).join('; '), branch.choice.locus));
    }

    const others = (branch.candidates || []).filter(function (candidate) {
      return !winner || candidate.id !== winner.id;
    });
    if (others.length) {
      body.appendChild(T.el('h3', null, 'Also on this date'));
      const list = T.el('ul', 'reasoning-list');
      others.forEach(function (candidate) {
        const loser = (branch.losers || []).find(function (row) {
          return row.id === candidate.id;
        });
        const item = T.el('li');
        item.appendChild(T.titleNode('strong', candidate.name));
        if (loser && loser.disposition) {
          item.appendChild(document.createTextNode(' — ' + loser.disposition + '.'));
        }
        item.appendChild(reasoningParagraph(
          loser && loser.why || candidate.why,
          loser && loser.locus || candidate.locus
        ));
        if (loser && loser.destination) {
          item.appendChild(reasoningParagraph(
            'Kept on ' + longDate(loser.destination, Model.weekdayOf(loser.destination)) + '.'));
        }
        if (loser && loser.destinationNotComputed) {
          item.appendChild(reasoningParagraph(
            'This reader does not compute where it goes. ' + loser.destinationNotComputed));
        }
        list.appendChild(item);
      });
      body.appendChild(list);
    }
    const ceiling = branch.ceilings && branch.ceilings.low_mass;
    if (ceiling) {
      body.appendChild(reasoningParagraph(ceiling.what ||
        ('This day admits ' + ceiling.max + ' commemoration' +
          (ceiling.max === 1 ? '' : 's') + '.'), ceiling.locus));
    }
    const category = rubrics.mass_category || {};
    if (category.assumed) {
      body.appendChild(reasoningParagraph(
        'This result assumes ' + category.assumed +
        '; it does not test whether a votive, ritual, requiem or festive Mass is admitted.',
        category.locus));
    }
    (branch.extras || []).forEach(function (extra) {
      body.appendChild(reasoningParagraph(extra.slot + ': ' + extra.what, extra.locus));
    });
    (branch.remarks || []).forEach(function (remark) {
      body.appendChild(reasoningParagraph(remark.what, remark.locus));
    });
    (branch.massChoices || []).forEach(function (choice) {
      body.appendChild(T.el('h3', null, choice.label || 'Source-defined Mass choice'));
      body.appendChild(reasoningParagraph(choice.why || choice.what, choice.locus));
      if (choice.latin) body.appendChild(reasoningLatin(choice.latin));
      if (choice.openBecause) body.appendChild(reasoningParagraph(choice.openBecause));
      if ((choice.among || []).length) {
        const options = T.el('ul', 'reasoning-list');
        choice.among.forEach(function (option) {
          const item = T.el('li');
          item.appendChild(T.el('strong', null, option.label || option.name || option.id));
          if (choice.preferred === option.id) {
            item.appendChild(document.createTextNode(' — ordinarily said.'));
          }
          item.appendChild(reasoningParagraph(option.why, option.locus));
          options.appendChild(item);
        });
        body.appendChild(options);
      }
    });
    appendProperReasoning(body, branch, rubrics, structure, result);
    appendOrdinaryReasoning(body, result, ordinary);
    apparatus.appendChild(body);
    return apparatus;
  }

  function locationPrefix(branch, multiple) {
    return multiple ? 'territory/' + branch.option + '/' : '';
  }

  function failedBranchDocument(branch, prefix, error) {
    const fragment = document.createDocumentFragment();
    const section = T.el('section', 'candidate-failure');
    section.appendChild(T.el('h3', null, 'This territorial result cannot be rendered'));
    section.appendChild(T.el('p', null,
      String(error && error.message || error) +
      ' No locality, formulary, or liturgical text was substituted.'));
    fragment.appendChild(section);
    return {
      branch: branch,
      result: null,
      fragment: fragment,
      contents: [],
      bible: bibleRow(runtime.normalized.state.bible.id),
      uncompiled: null,
      notice: 'One held territorial result cannot be rendered from the available production resources.',
      prefix: prefix,
      error: String(error && error.message || error)
    };
  }

  function primaryDayChoice(result, branch) {
    const selected = result.request && result.request.selectedReadableFormulary;
    return (result.unresolvedChoices || []).find(function (one) {
      if (one.id === 'calendar-formulary' || one.id === 'calendar-reading' || /^proper-form:/.test(one.id)) return true;
      const choice = sourceDayChoice(branch, one.id);
      if (!choice) return false;
      // An independent local observance remains open while another listed
      // formulary is being read (St Isidore on Passion Friday, for example).
      return !(selected && result.resolved && result.resolved.formulary === selected.id) ||
        choice.among.some(function (option) { return (option.key || option.id) === selected.id; });
    }) || null;
  }

  function sourceDayChoice(branch, id) {
    if (branch && branch.choice &&
        (branch.choice.id || 'calendar-precedence') === id) return branch.choice;
    return (branch && branch.massChoices || []).find(function (one) {
      return (one.id || 'authorized-formulary-choice') === id;
    }) || null;
  }

  /** Every public witness with some coverage remains selectable. */
  function translationWitnessState(result, structure, language) {
    if (!result || language === T.SOURCE_LANGUAGE) {
      return { requiresChoice: false, held: [], choices: [] };
    }
    const report = T.summarizeCoverage(T.selectedCoverageUnits(result, structure));
    const choices = T.executionWitnesses(result, T.coverageWitnesses(report, language), language);
    return {
      requiresChoice: choices.length > 1,
      held: choices.flatMap(function (row) { return [row.id].concat(row.aliases || []); }),
      choices: choices.length > 1 ? choices : []
    };
  }

  function validateExplicitTranslationWitness(state, derived, structure, rubrics) {
    const wanted = state.languages && state.languages.translationWitness || null;
    if (!wanted) return [];
    const errors = [];
    (derived.options || []).forEach(function (branch) {
      const branchState = Adapters.dayBranchRequest(state, branch, derived.options);
      if (!branchState.languages.translationWitness) return;
      const languages = Object.assign({}, branchState.languages);
      delete languages.translationWitness;
      const witnessless = Object.assign({}, branchState, { languages: languages });
      const probe = Adapters.adaptDayReading({
        request: witnessless,
        derived: derived,
        rubrics: rubrics || runtime.rubrics,
        structure: structure,
        ordinary: null
      });
      const witnessState = translationWitnessState(
        probe, structure, branchState.languages.orations
      );
      if (primaryDayChoice(probe, branch) || witnessState.held.indexOf(wanted) < 0) {
        errors.push({
          code: 'invalid-explicit-value', path: 'translation-witness',
          message: 'the explicit translation witness cannot faithfully supply this resolved Day formulary and language'
        });
      }
    });
    return errors.slice(0, 1);
  }

  function validateExplicitSemanticLocation(state, derived, structure, ordinary, rubrics) {
    const wanted = state.semanticLocation && state.semanticLocation.eventId || null;
    if (!wanted) return [];
    const multiple = (derived.options || []).length > 1;
    const held = new Set();
    let adapted = false;
    (derived.options || []).forEach(function (branch) {
      try {
        const branchState = Adapters.dayBranchRequest(state, branch, derived.options);
        const result = Adapters.adaptDayReading({
          rubrics: rubrics || runtime.rubrics,
          request: branchState,
          derived: derived,
          structure: structure,
          ordinary: state.options.ordinary ? ordinary : null
        });
        adapted = true;
        if (!result.resolved || primaryDayChoice(result, branch)) return;
        const prefix = locationPrefix(branch, multiple);
        (result.events || []).forEach(function (event) {
          if (!state.options.ordinary &&
              ['proper', 'proper-choice'].indexOf(event.kind) < 0) return;
          held.add(prefix + event.id);
        });
      } catch (_error) { /* Rendering owns wholly unadaptable state. */ }
    });
    if (held.has(wanted) || !adapted) return [];
    return [{
      code: 'invalid-semantic-location', path: 'location',
      message: 'the explicit location is absent from the rendered semantic events'
    }];
  }

  function resolvableTranslationWitnessState(result, structure, state) {
    const witnessState = translationWitnessState(result, structure, state.languages.orations);
    if (!witnessState.choices.length || !runtime.derived) return witnessState;
    const choices = witnessState.choices.filter(function (option) {
      const languages = Object.assign({}, state.languages, {
        translationWitness: option.id
      });
      const candidate = Object.assign({}, state, { languages: languages });
      return !validateExplicitTranslationWitness(
        candidate, runtime.derived, structure
      ).length;
    });
    return Object.assign({}, witnessState, { choices: choices });
  }

  function readDaySelection(branch, mass, form) {
    readerShell.close({ restoreFocus: false, restoreScroll: false });
    navigate({ mass: mass, form: form, location: null },
      ['translation-witness', 'location'], {
        location: { kind: 'top', id: null },
        focus: { kind: 'day-choice-result', branch: branch.option }
      });
  }

  /** A valid Day whose source authorizes several identities and no default. */
  function unresolvedChoiceDocument(result, branch, structure, prefix) {
    const choice = primaryDayChoice(result, branch);
    if (!choice || !choice.options || choice.options.length < 2) {
      throw new Error('an unresolved Day needs its complete authorized formulary choice');
    }
    const properForm = /^proper-form:/.test(choice.id);
    const mass = properForm && (structure.masses || []).find(function (row) {
      return result.resolved && row.key === result.resolved.formulary;
    });
    if (properForm && !mass) {
      throw new Error('a Proper-form choice has no resolved source Mass');
    }
    const sourceChoice = !properForm && sourceDayChoice(branch, choice.id);
    const offered = properForm ? (mass.forms || []) : sourceChoice
      ? (sourceChoice.among || []).map(function (option) {
        const id = option.key || option.id;
        const readable = (branch.readable || []).find(function (row) {
          return row.key === id || row.id === id;
        });
        if (!readable || readable.state === 'commemorated') {
          throw new Error('a source choice option has no readable Mass identity');
        }
        return Object.assign({}, readable, { id: id, label: option.label || readable.label });
      }) : (branch.readable || []);
    const readable = new Map(offered.map(function (row) {
      return [properForm ? row.id : row.key || row.id, row];
    }));
    const optionIds = choice.options.map(function (option) { return option.id; });
    if (optionIds.indexOf('main') >= 0) {
      throw new Error('the internal main form may not become a reader choice');
    }
    if (optionIds.some(function (id) { return !readable.has(id); }) ||
        optionIds.length !== readable.size) {
      throw new Error('source choice options do not match the readable identities');
    }

    const readingChoice = choice.kind === 'unresolved-reading-choice';
    const titleText = readingChoice ? 'Choose a formulary to read' :
      properForm ? 'Choose a Mass form' : 'Choose a formulary';
    const section = T.el('section', 'candidate-choice ' +
      (properForm ? 'proper-form-choice' : 'calendar-formulary-choice'));
    section.dataset.unresolvedChoice = choice.id;
    section.tabIndex = -1;
    const heading = T.el('h2', null, titleText);
    const baseId = properForm ? 'proper-form-choice' : 'calendar-formulary-choice';
    heading.id = prefix
      ? baseId + '-' + String(branch.option || 'universal').replace(/[^a-z0-9]+/gi, '-')
      : baseId;
    section.appendChild(heading);
    if (!properForm) section.appendChild(T.el('p', 'candidate-choice-reason', choice.reason));
    const locus = (choice.sourceHooks || []).find(function (one) {
      return one.kind === 'locus';
    });
    if (locus) section.appendChild(T.el('p', 'candidate-choice-locus', locus.id));

    const form = T.el('div', 'candidate-choice-form');
    form.dataset.choice = choice.id;
    const fieldset = T.el('fieldset');
    fieldset.appendChild(T.el('legend', properForm ? 'visually-hidden' : null,
      readingChoice ? 'Readable formularies while calendar precedence is unsettled' :
        properForm ? 'Mass forms' : 'Authorized formularies for this date'));
    fieldset.appendChild(window.TriptychSourceChoiceControls.dayChoiceOptions(T,
      choice.options.map(function (option) { return { id: option.id, row: readable.get(option.id) }; }),
      properForm, function (id) {
        readDaySelection(branch, properForm ? result.resolved.formulary : id, properForm ? id : null);
      }));
    form.appendChild(fieldset);
    section.appendChild(form);
    const otherReadings = (properForm || sourceChoice) && (branch.readable || []).filter(function (row) {
      return properForm ? row.key !== mass.key : !readable.has(row.key);
    });
    if (otherReadings && otherReadings.length) {
      const additional = T.el('details', 'candidate-other-readings');
      additional.appendChild(T.el('summary', null, 'Other formularies to read'));
      otherReadings.forEach(function (row) {
        const button = T.el('button', 'candidate-choice-apply', window.TriptychSourceChoiceControls.readableLabel(row));
        button.type = 'button';
        button.addEventListener('click', function () {
          readDaySelection(branch, row.key, null);
        });
        additional.appendChild(button);
      });
      section.appendChild(additional);
    }
    return { node: section, choice: choice, title: titleText, id: heading.id };
  }

  function unresolvedBranchDocument(result, branch, structure, prefix) {
    const documentChoice = unresolvedChoiceDocument(result, branch, structure, prefix);
    const fragment = document.createDocumentFragment();
    fragment.appendChild(documentChoice.node);
    return {
      branch: branch,
      result: result,
      fragment: fragment,
      contents: [{
        id: documentChoice.id,
        label: documentChoice.title,
        element: documentChoice.node,
        group: 'Day selection'
      }],
      bible: bibleRow(runtime.normalized.state.bible.id),
      uncompiled: null,
      notice: coverageMessage(result),
      prefix: prefix,
      unresolved: true
    };
  }

  /** The vestments of the Mass on the page: the day's, unless another was chosen. */
  function dayColour(row, selected, assembled) {
    const winner = row.branch.winner;
    const key = selected && selected.standing !== 'said' ? selected.formulary : winner && winner.key;
    return window.TriptychReaderPlace.coloursOf(assembled.rubrics, winner, key, assembled.derived.date);
  }

  function commitUnresolvedChoice(result, branch, assembled, state) {
    const documentChoice = unresolvedChoiceDocument(
      result, branch, assembled.structure
    );
    window.TriptychSourceChoiceControls.replaceReading(reading, documentChoice.node, runtime);
    reading.setAttribute('aria-busy', 'false');
    readerShell.setContents([{
      id: documentChoice.id,
      label: documentChoice.title,
      element: documentChoice.node,
      group: 'Day selection'
    }]);

    const missal = missalRow(state.edition.id);
    const resolvedMass = /^proper-form:/.test(documentChoice.choice.id) &&
      result.resolved && (assembled.structure.masses || []).find(function (row) {
        return row.key === result.resolved.formulary;
      });
    const named = T.showTitle(title, resolvedMass || documentChoice.title);
    dateLine.textContent = longDate(assembled.derived.date, assembled.derived.weekday);
    dayIdentity.update({ canStep: true, derived: assembled.derived, branch: branch, result: result, multiple: false });
    commitOutcomePresentation({
      mode: runtime.mode,
      outcome: 'unresolved',
      outcomeClass: 'unresolved',
      metadata: [
        missal && (missal.edition || missal.label),
        documentChoice.choice.options.length + (documentChoice.choice.kind === 'unresolved-reading-choice'
          ? ' readable formularies' : ' authorized options'),
        'No default selected'
      ].filter(Boolean).join(' · ')
    });
    coverageNotice.textContent = withRecensionNotice(result, coverageMessage(result));
    coverageNotice.hidden = false;
    document.title = named + ' — Day — Triptych';
    refreshDetailsAfterOutcome();
  }

  function weekdayOrationControl(result, structure, state, prefix) {
    return window.TriptychSourceChoiceControls.weekdayOrationControl({
      T: T, Model: Model, runtime: runtime, result: result,
      structure: structure, state: state, prefix: prefix, navigate: navigate
    });
  }

  function dedicationLocationControl(result, structure, state, prefix) {
    return window.TriptychSourceChoiceControls.dedicationLocationControl({
      T: T, Model: Model, runtime: runtime, result: result,
      structure: structure, state: state, prefix: prefix, renderCandidate: renderCandidate
    });
  }

  async function buildResultDocument(result, structure, branch, renderContext, isCurrent) {
    const state = renderContext.state;
    const ordinary = renderContext.ordinary;
    const prefix = renderContext.locationPrefix || '';
    const mass = (structure.masses || []).find(function (row) {
      return result.resolved && row.key === result.resolved.formulary;
    });
    if (!mass) throw new Error('the validated resolved formulary is absent from production Proper data');
    const bible = bibleRow(state.bible.id);
    const lastGospel = (result.events || []).filter(function (event) { return /^last-gospel\//.test(event.id); })
      .map(function (event) { return sourceProper(event, structure); });
    const fragments = await T.fetchFragments(bible,
      T.citationsOf({ propers: (mass.propers || []).concat(lastGospel) }), state, runtime.bibles);
    if (!isCurrent()) return false;
    const documentFragment = document.createDocumentFragment();
    const dedicationControl = dedicationLocationControl(result, structure, state, prefix);
    if (dedicationControl) documentFragment.appendChild(dedicationControl);
    const orationChoice = weekdayOrationControl(result, structure, state, prefix);
    if (orationChoice) documentFragment.appendChild(orationChoice);
    const contents = [];
    const branchLocus = prefix && branch && branch.option
      ? T.titleCase(String(branch.option).replace(/-/g, ' ')) : null;

    const uncompiled = T.massIsUncompiled(mass) ? T.uncompiledNote(mass) : null;
    if (state.options.ordinary && !result.partialReading) {
      const hasOrdinaryFrame = (result.events || []).some(function (event) {
        return event.kind === 'ordinary-section' || event.kind === 'ordinary-element';
      });
      if (hasOrdinaryFrame) {
        renderMissalDocument(
          documentFragment, contents, result, mass, structure, bible,
          fragments, state, ordinary, prefix, branchLocus
        );
      } else {
        renderUnframedMissalDocument(
          documentFragment, contents, result, mass, structure, bible,
          fragments, state, prefix, branchLocus
        );
      }
    } else {
      (result.events || []).forEach(function (event, eventOrdinal) {
        if (event.kind === 'january-prayer') {
          documentFragment.appendChild(januaryPrayerNode(event, state, eventOrdinal, prefix, contents, branchLocus, 'h2'));
          return;
        }

        if (event.kind === 'proper-choice') {
          const choice = renderProperChoiceEvent(
            event, mass, structure, bible, fragments, state,
            'h2', 'h4', prefix, result, eventOrdinal, false
          );
          exposeReaderLocus(choice,
            branchLocus ? branchLocus + ' · Source alternatives' : 'Source alternatives',
            T.properChoiceLabel(event));
          documentFragment.appendChild(choice);
          contents.push({
            id: prefix + event.id,
            label: T.properChoiceLabel(event),
            element: choice,
            group: 'Proper choices'
          });
          return;
        }
        if (event.kind !== 'proper') return;
        const proper = sourceProper(event, structure);
        if (!proper || T.isPlaceholder(proper)) return;
        const section = renderProperEvent(event, proper, eventOrdinal, structure, bible,
          fragments, state, 'h2', prefix, result);
        const unplaced = T.typedUnplacedSeat(event);
        const region = unplaced && event.seat.region === 'before-frame'
          ? 'Before Ordinary frame' : (unplaced ? 'After Ordinary frame' : 'Propers');
        const label = T.massPartName(event.editionSlotLabel || proper.name || 'Proper', state.languages.orations);
        exposeReaderLocus(section, branchLocus ? branchLocus + ' · ' + region : region, label);
        documentFragment.appendChild(section);
        contents.push({
          id: prefix + event.id,
          label: label,
          element: section,
          group: unplaced ? 'Exceptional source-order propers' : 'Proper of the Mass'
        });
      });
    }

    if (window.LiturgyMemorialReadings) window.LiturgyMemorialReadings.attach({ T: T, root: documentFragment,
      mass: mass, onChoose: function (choice) {
        runtime.memorialReadings = { [state.civilDate]: choice };
        renderCandidate();
      } });
    window.TriptychSourceChoiceControls.attachMemorialPrayers({T: T, root: documentFragment,
      mass: mass, structure: structure, state: state, branch: branch, rubrics: runtime.rubrics, derived: runtime.derived, season: branch.season,
      bible: bible, fragments: fragments, load: load, bibles: runtime.bibles});
    Shell.attachSourcePathChoices({ T: T, root: documentFragment, result: result,
      state: state, prefix: prefix, navigate: navigate,
      adapt: function (request) {
        return Adapters.adaptDayReading({ request: request, derived: runtime.derived,
          rubrics: runtime.rubrics,
          structure: structure, ordinary: ordinary });
      }
    });

    window.TriptychSourceChoiceControls.attachPartialReading(T, documentFragment, contents, result, mass,
      id => T.missalLabel(missalRow(id)), prefix);
    if (result.precedingService) {
      const service = result.precedingService;
      const link = T.el('a', null, 'Open the preceding ' + service.label);
      link.dataset.precedingService = service.mass;
      link.href = window.TriptychSourceChoiceControls.precedingServiceHref(service, state);
      const line = T.el('p', 'missal-rite-source');
      line.appendChild(link);
      documentFragment.prepend(line);
    }

    const notice = result.partialReading ? null : coverageMessage(result);
    return {
      branch: branch,
      result: result,
      fragment: documentFragment,
      contents: contents,
      bible: bible,
      uncompiled: uncompiled,
      notice: notice
    };
  }

  function branchHeading(branch, ordinal) {
    const heading = T.el('header', 'territorial-branch-heading');
    const identity = T.titleCase(String(branch.option || 'universal').replace(/-/g, ' '));
    heading.appendChild(T.el('p', 'territorial-branch-label', 'Territorial branch · ' + identity));
    const resultTitle = T.el('h2', null,
      T.titleText(branch.winner && branch.winner.name || 'Branch result unavailable'));
    resultTitle.id = 'territorial-branch-' + String(ordinal + 1).padStart(2, '0');
    heading.appendChild(resultTitle);
    return { node: heading, titleId: resultTitle.id, identity: identity };
  }

  function resultHeading(row, structure) {
    const branch = row && row.branch || {};
    const resolved = row && row.result && row.result.resolved;
    const readable = branch.readable || [];
    const unsettled = branch.unsettled || [];
    const course = resolved && (structure.masses || []).find(function (mass) {
      return mass.key === resolved.formulary;
    });
    if (branch.winner === null && branch.settled === false && !branch.choice &&
        !(branch.massChoices || []).length && resolved && resolved.standing === 'unresolved' &&
        readable.length === 1 && readable[0].key === resolved.formulary &&
        readable[0].state === 'unresolved' && unsettled.length === 1 &&
        unsettled[0].scope === 'oration-owner' && course && course.name) {
      return { before: 'Readings for ', name: course.name, titles: course.titles };
    }
    const selected = row && row.result && row.result.request && row.result.request.selectedReadableFormulary;
    if (selected && resolved && selected.id === resolved.formulary &&
        resolved.standing !== 'said' && course && course.name &&
        readable.some(one => one.key === selected.id && one.state === resolved.standing)) {
      return course;
    }
    if (branch.winner && branch.winner.name) return branch.winner;
    return 'No day is settled here';
  }

  function commitResultDocuments(rows, assembled, state, showWhy) {
    const multiple = rows.length > 1;
    const hasUnresolved = rows.some(function (row) {
      return row.unresolved || Boolean(row.result && row.result.formularyGap) || Boolean(
        row.result && ((row.result.unresolvedChoices || []).length ||
          (row.result.ordinaryUnresolved || []).length ||
          row.result.resolved && row.result.resolved.standing === 'unresolved')
      );
    });
    const documentFragment = document.createDocumentFragment();
    const contents = [];
    const study = runtime.mode === 'study';
    // Asked for, the explanation stands open above the Mass; Study keeps it below.
    function why(row) {
      const details = reasoningApparatus(
        row.branch, assembled.rubrics, assembled.structure, row.result, runtime.ordinary);
      if (!study) details.open = true;
      return details;
    }
    rows.forEach(function (row, ordinal) {
      if (multiple) {
        const branch = document.createElement('section');
        branch.className = 'territorial-branch';
        branch.dataset.territorialBranch = row.branch.option;
        const heading = branchHeading(row.branch, ordinal);
        if (row.result && row.result.resolved) {
          T.showTitle(heading.node.querySelector('h2'), resultHeading(row, assembled.structure));
          const resolved = row.result.resolved;
          const bMass = resultMass(row.result);
          const bForm = bMass && (bMass.forms || []).length > 1 &&
            bMass.forms.find(function (one) { return one.id === resolved.form; });
          if (bForm) {
            const formMeta = T.el('p', 'entry-meta reader-form-subtitle');
            formMeta.appendChild(window.TriptychSourceChoiceControls.dayFormTitle(T, bForm));
            heading.node.appendChild(formMeta);
          }
          if (row.result.request.selectedReadableFormulary && resolved.standing && resolved.standing !== 'said') {
            heading.node.appendChild(T.el('p', 'entry-meta', T.titleCase(resolved.standing)));
          }
        }
        branch.setAttribute('aria-labelledby', heading.titleId);
        branch.appendChild(heading.node);
        if (showWhy && !study) branch.appendChild(why(row));
        branch.appendChild(row.fragment);
        if (showWhy && study) branch.appendChild(why(row));
        documentFragment.appendChild(branch);
        row.contents.forEach(function (entry) {
          contents.push(Object.assign({}, entry, { group: heading.identity + ' · ' + entry.group }));
        });
      } else {
        if (showWhy && !study) documentFragment.appendChild(why(row));
        documentFragment.appendChild(row.fragment);
        if (showWhy && study) documentFragment.appendChild(why(row));
        row.contents.forEach(function (entry) { contents.push(entry); });
      }
    });
    window.TriptychSourceChoiceControls.replaceReading(reading, documentFragment, runtime);
    reading.setAttribute('aria-busy', 'false');
    readerShell.setContents(state.options.ordinary ? window.TriptychReaderPlace.withLandmarks(
      contents, reading, state.edition.id, state.languages.ordinary) : contents);

    const missal = missalRow(state.edition.id);
    const bible = rows[0] && rows[0].bible;
    const formattedDate = longDate(assembled.derived.date, assembled.derived.weekday);
    const named = T.showTitle(title, multiple
      ? 'Regional Observances' : resultHeading(rows[0], assembled.structure));
    dateLine.textContent = formattedDate;
    const selected = !multiple && state.selectedReadableFormulary && rows[0].result && rows[0].result.resolved;
    if (selected && selected.standing && selected.standing !== 'said') {
      dateLine.textContent += ' · ' + T.titleCase(selected.standing);
    }
    const colour = !multiple && dayColour(rows[0], selected, assembled);
    runtime.colour = colour || null;
    dayIdentity.update({
      canStep: true, derived: assembled.derived, colour: colour,
      branch: multiple ? null : rows[0].branch,
      result: multiple ? null : rows[0].result,
      multiple: multiple, branchCount: rows.length,
      structure: assembled.structure, state: state
    });
    const metadata = [
      missal && (missal.edition || missal.label),
      multiple ? rows.length + ' source-defined territorial results' : (rows[0].branch.option || 'Universal'),
      bible && bible.label,
      humanLanguage(state.languages.orations) + ' orations'
    ];
    if (state.options.ordinary) {
      metadata.push(humanLanguage(state.languages.ordinary || 'en') + ' Ordinary');
      metadata.push(selectedOrdinaryOptionLabel(
        state, runtime.ordinary, rows.map(function (row) { return row.result; })
      ));
    }
    commitOutcomePresentation({
      mode: runtime.mode,
      outcome: hasUnresolved ? 'unresolved' : 'ready',
      outcomeClass: hasUnresolved ? 'unresolved' : 'ready',
      metadata: metadata.filter(Boolean).join(' · ')
    });
    document.title = named + ' — Day — Triptych';
    refreshDetailsAfterOutcome();

    const notices = rows.flatMap(function (row) {
      const unsettled = row.result && row.result.resolved &&
        row.result.resolved.standing === 'unresolved' ? (row.branch.unsettled || []) : [];
      return [row.notice].concat(unsettled.map(function (one) { return [one.what, one.why].filter(Boolean).join(': '); }));
    }).filter(Boolean);
    const uncompiled = rows.map(function (row) { return row.uncompiled; }).filter(Boolean);
    // Said once for the structure every branch reads, and printed with the notices.
    const firstResult = rows.map(function (row) { return row.result; }).find(Boolean) || null;
    if (uncompiled.length) {
      coverageNotice.textContent = withRecensionNotice(firstResult, multiple
        ? 'One or more held territorial results are not fully compiled; each available portion remains identified.'
        : uncompiled[0].textContent);
      coverageNotice.hidden = false;
    } else {
      const branchNotices = Array.from(new Set(notices)).join(' ');
      const notice = firstResult?.partialReading ? branchNotices : withRecensionNotice(firstResult, branchNotices);
      coverageNotice.textContent = notice;
      coverageNotice.hidden = !notice;
    }
  }

  function semanticNode(node, event, ordinal, prefix) {
    const heldPrefix = prefix || '';
    node.dataset.semanticLocation = heldPrefix + event.id;
    node.dataset.semanticEventId = event.id;
    node.tabIndex = -1;
    node.id = 'reader-event-' + (heldPrefix ? heldPrefix.replace(/[^a-z0-9]+/gi, '-') : '') +
      String(ordinal + 1).padStart(3, '0');
    return node;
  }

  function exposeReaderLocus(node, major, unit) {
    if (!node || !major) return node;
    node.dataset.readerLocusMajor = major;
    if (unit) node.dataset.readerLocusUnit = unit;
    else delete node.dataset.readerLocusUnit;
    return node;
  }

  function composeInstrumentAbsences(node) {
    const notices = Array.from(node.children).filter(function (child) {
      return child.classList.contains('notice');
    });
    if (!notices.length) return node;
    const group = T.el('div', 'ordinary-absence-inline');
    node.insertBefore(group, notices[0]);
    notices.forEach(function (notice) { group.appendChild(notice); });
    return node;
  }

  function semanticProperEvents(result) {
    const held = [];
    (result && result.events || []).forEach(function (event) {
      if (event.kind === 'proper') held.push(event);
      if (event.kind === 'proper-choice') {
        (event.options || []).forEach(function (option) {
          (option.events || []).forEach(function (member) { held.push(member); });
        });
      }
    });
    return held;
  }

  // Each adapted branch has one Mass-wide chooser, including within a Proper choice.
  const witnessPlacements = new WeakMap();

  function witnessPlacement(result, structure, state) {
    if (witnessPlacements.has(result)) return witnessPlacements.get(result);
    const witnesses = resolvableTranslationWitnessState(result, structure, state);
    const first = semanticProperEvents(result).find(function (event) {
      if (!event.selected || (!witnesses.requiresChoice &&
          event.selected.availability !== 'choice-required')) return false;
      return event.selected.kind === 'composed' ||
        T.selectedCoverageUnits({ events: [event] }, structure).some(function (unit) {
          return unit.component !== 'scripture' &&
            (!unit.body_languages || unit.body_languages.includes(state.languages.orations));
        });
    });
    const placement = { event: first, witnesses: witnesses };
    witnessPlacements.set(result, placement);
    return placement;
  }

  function renderTranslationWitnessChoice(event, structure, state, prefix, result, locationEvent) {
    if (state.languages.translationWitness || state.languages.orations === T.SOURCE_LANGUAGE) return null;
    return window.TriptychSourceChoiceControls.renderTranslationWitnessChoice({
      T: T, event: event, structure: structure, state: state, prefix: prefix, result: result,
      locationEvent: locationEvent, placement: witnessPlacement(result, structure, state), navigate: navigate
    });
  }

  function renderProperMaterial(event, proper, structure, bible, fragments, state, heading, prefix, result, locationEvent) {
    const section = T.renderProper(proper, bible, fragments, {
      numbering: structure.numbering || null,
      orations: state.languages.orations,
      textDisplay: state.textDisplay,
      translationWitness: state.languages.translationWitness || null,
      heading: heading,
      cycle: event.selected && event.selected.cycle || null,
      frameNote: event.seat && event.seat.frameNote,
      partName: event.of_name && event.editionSlotLabel, partOf: event.of_name || null,
      lessonPreparation: event.seat && event.seat.lessonPreparation,
      unsaid: event.unsaid || null,
      orationGroups: event.orationGroups || null, executionSource: event.executionSource || null, nameExecution: event.nameExecution || null,
      conclusionExecution: event.conclusionExecution || null, sourceLocalActorOffer: event.sourceLocalActorOffer || null, orationContext: event.orationContext || null, eventId: event.id, structure: structure
    });
    const choice = renderTranslationWitnessChoice(
      event, structure, state, prefix, result,
      locationEvent || event
    );
    if (choice) section.appendChild(choice);
    return section;
  }

  function januaryPrayerNode(event, state, ordinal, prefix, contents, division, heading) {
    const label = T.massPartName(event.editionSlotLabel, state.languages.orations);
    const node = exposeReaderLocus(semanticNode(T.renderJanuaryPrayer(event.prayer, event.januarySource,
      state, heading), event, ordinal, prefix), division || 'Proper of the Mass', label);
    contents.push({id: (prefix || '') + event.id, label: label, element: node, group: 'Appointed propers'});
    return node;
  }

  function renderProperEvent(event, proper, index, structure, bible, fragments, state, heading, prefix, result) {
    const section = renderProperMaterial(
      event, proper, structure, bible, fragments, state, heading, prefix, result, event
    );
    T.decorateUnplacedProper(section, event);
    return semanticNode(section, event, index, prefix);
  }

  function validateProperChoiceEvent(event, requireSeat) {
    if (!event || event.kind !== 'proper-choice' || typeof event.group !== 'string' ||
        !event.group || typeof event.choiceBasis !== 'string' || !event.choiceBasis.trim() ||
        !event.selection || !Array.isArray(event.options) ||
        event.options.length < 2) {
      throw new Error('a Proper choice needs a stable group, selection, and at least two options');
    }
    const selected = event.selection.option;
    if ((event.selection.state === 'required' && selected !== null) ||
        (event.selection.state === 'selected' &&
          (typeof selected !== 'string' || !selected)) ||
        ['required', 'selected'].indexOf(event.selection.state) < 0) {
      throw new Error('a Proper choice has an invalid explicit selection state: ' + event.id);
    }
    const optionIds = event.options.map(function (option) { return option && option.id; });
    if (optionIds.some(function (id) { return typeof id !== 'string' || !id; }) ||
        new Set(optionIds).size !== optionIds.length ||
        (selected !== null && optionIds.indexOf(selected) < 0)) {
      throw new Error('a Proper choice has invalid or duplicate option identities: ' + event.id);
    }
    const memberIds = [];
    event.options.forEach(function (option) {
      if (!Array.isArray(option.events) || (option.events.length === 0) !== (option.omission === true) ||
          option.events.some(function (member) {
            if (!member || member.kind !== 'proper' || typeof member.id !== 'string' || !member.id) {
              return true;
            }
            memberIds.push(member.id);
            return false;
          })) {
        throw new Error('every Proper choice option must retain its source Proper events: ' + event.id);
      }
    });
    if (new Set(memberIds).size !== memberIds.length) {
      throw new Error('a source Proper occurs in more than one choice option: ' + event.id);
    }
    if (requireSeat && (!event.seat || !event.seat.id ||
        event.seat.placement !== 'seated')) {
      throw new Error('a Proper choice has no usable semantic seat: ' + event.id);
    }
    return selected;
  }

  function renderProperChoiceEvent(event, mass, structure, bible, fragments, state,
      heading, memberHeading, prefix, result, ordinal, requireSeat) {
    const selected = validateProperChoiceEvent(event, requireSeat);
    const wrapper = semanticNode(T.el('section', 'proper-choice'), event, ordinal, prefix);
    const location = { kind: 'event', id: (prefix || '') + event.id };
    return Shell.renderProperChoice({ T: T, event: event, selected: selected,
      wrapper: wrapper, titleId: wrapper.id + '-title', heading: heading,
      optionHeading: 'h' + String(Math.min(Number(memberHeading.slice(1)) - 1, 6)),
      label: T.properChoiceLabel(event), state: state, navigate: navigate,
      location: location, focus: { kind: 'proper-choice-result', event: location.id },
      adapt: function (request) {
        return Adapters.adaptDayReading({ request: request, derived: runtime.derived,
          rubrics: runtime.rubrics,
          structure: structure, ordinary: runtime.ordinary });
      },
      renderMember: function (member) {
        const proper = sourceProper(member, structure);
        if (!proper || T.isPlaceholder(proper)) {
          throw new Error('Proper choice member has no production Proper at ' + member.id);
        }
        return renderProperMaterial(member, proper, structure, bible, fragments, state,
          memberHeading, prefix, result, event);
      }
    });
  }

  function nonFullOrdinaryFrameCoverage(result, state) {
    const scope = 'ordinary-frame:' + state.edition.id;
    const row = (result.coverage || []).find(function (coverage) {
      return coverage && coverage.scope === scope;
    });
    const reasons = row && row.reasons || [];
    const reason = reasons.find(function (candidate) {
      return candidate && ['none', 'unavailable'].indexOf(candidate.applicability) >= 0 &&
        typeof candidate.basis === 'string' && candidate.basis.trim();
    });
    if (!row || !reason ||
        (reason.applicability === 'none' && row.state !== 'absent') ||
        (reason.applicability === 'unavailable' && row.state !== 'unavailable')) {
      throw new Error('Missal mode has no Ordinary events and no exact non-full frame coverage');
    }
    return { row: row, reason: reason };
  }

  function renderUnframedMissalDocument(fragment, contents, result, mass, structure,
      bible, fragments, state, prefix, branchLocus) {
    const coverage = nonFullOrdinaryFrameCoverage(result, state);
    if ((result.events || []).some(function (event) {
      return ['proper', 'proper-choice'].indexOf(event.kind) < 0;
    })) {
      throw new Error('a non-full Ordinary frame contains an unsupported semantic event');
    }
    fragment.appendChild(T.riteReadingNote(mass, result.resolved.form, coverage.reason));

    const properIds = [];
    (result.events || []).forEach(function (event, eventOrdinal) {
      if (event.kind === 'proper-choice') {
        const choice = renderProperChoiceEvent(
          event, mass, structure, bible, fragments, state,
          'h2', 'h4', prefix, result, eventOrdinal, false
        );
        exposeReaderLocus(choice,
          branchLocus ? branchLocus + ' · Unframed source rite' : 'Unframed source rite',
          T.properChoiceLabel(event));
        fragment.appendChild(choice);
        contents.push({
          id: prefix + event.id,
          label: T.properChoiceLabel(event),
          element: choice,
          group: 'Proper choices'
        });
        (event.options || []).forEach(function (option) {
          (option.events || []).forEach(function (member) { properIds.push(member.id); });
        });
        return;
      }
      const proper = sourceProper(event, structure);
      if (!proper || T.isPlaceholder(proper)) {
        throw new Error('semantic Proper event has no production Proper at ' + event.id);
      }
      if (event.seat && event.seat.placement === 'unseated' && !T.typedUnplacedSeat(event)) {
        throw new Error('a source Proper has an invalid unseated disposition: ' + event.id);
      }
      const label = T.massPartName(event.editionSlotLabel || proper.name || 'Proper', state.languages.orations);
      const node = exposeReaderLocus(
        renderProperEvent(
          event, proper, eventOrdinal, structure, bible, fragments,
          state, 'h2', prefix, result
        ),
        branchLocus ? branchLocus + ' · Unframed source rite' : 'Unframed source rite',
        label
      );
      fragment.appendChild(node);
      contents.push({
        id: prefix + event.id,
        label: label,
        element: node,
        group: T.typedUnplacedSeat(event)
          ? 'Exceptional source-order propers' : 'Appointed propers'
      });
      properIds.push(event.id);
    });
    if (new Set(properIds).size !== properIds.length) {
      throw new Error('the production semantic stream duplicated an appointed Proper');
    }
  }

  function assertMissalProperPlacements(events) {
    let enteredFrame = false;
    let leftFrame = false;
    (events || []).forEach(function (event) {
      if (event.kind === 'ordinary-section' || event.kind === 'ordinary-element') {
        if (leftFrame) {
          throw new Error('an Ordinary event follows an after-frame Proper');
        }
        enteredFrame = true;
        return;
      }
      if (event.kind === 'proper-choice') {
        if (leftFrame) throw new Error('a seated Proper choice follows the Ordinary frame');
        validateProperChoiceEvent(event, true);
        return;
      }
      if (event.kind !== 'proper') return;
      if (event.seat && event.seat.id && event.seat.placement === 'seated') {
        if (leftFrame) throw new Error('a seated Proper follows the Ordinary frame');
        return;
      }
      if (!T.typedUnplacedSeat(event)) {
        throw new Error('appointed Proper has no usable semantic seat: ' +
          (event.editionSlotLabel || event.id));
      }
      if (event.seat.region === 'before-frame') {
        if (enteredFrame || leftFrame) {
          throw new Error('a before-frame Proper does not precede the Ordinary frame: ' + event.id);
        }
      } else {
        if (!enteredFrame) {
          throw new Error('an after-frame Proper precedes the Ordinary frame: ' + event.id);
        }
        leftFrame = true;
      }
    });
  }

  function renderMissalDocument(fragment, contents, result, mass, structure, bible, fragments, state, ordinary, prefix, branchLocus) {
    if (!ordinary) throw new Error('the selected edition has no production Ordinary to render');
    assertMissalProperPlacements(result.events || []);
    const opening = T.riteOpeningLink(mass, result.resolved.form);
    if (opening) fragment.appendChild(opening);
    window.dayReaderDebug.ordinaryPresentations += 1;

    OrdinaryRenderer.configure({
      ordinaryLang: state.languages.ordinary || null, textDisplay: state.textDisplay || 'selected',
      variants: state.options && state.options.legitimate || {},
      why: false
    });

    const groups = ordinaryVariantGroups(ordinary, [result]);
    const sections = new Map();
    const elements = T.ordinaryElementIndex(ordinary);
    const groupSections = new Map();
    (ordinary.sections || []).forEach(function (section) {
      sections.set(section.key, section);
      (section.elements || []).forEach(function (element) {
        groups.forEach(function (group) {
          const owns = (element.alternatives || []).some(function (alternative) {
            return alternative.group === group.group;
          }) || (group.options || []).some(function (option) {
            return option.id === element.variant;
          });
          if (owns && !groupSections.has(group.group)) {
            groupSections.set(group.group, section.key);
          }
        });
      });
    });
    const selected = ordinarySelectionMap(state, ordinary);
    const selectedOptions = new Map();
    groups.forEach(function (group) {
      const selectedOption = (group.options || []).find(function (option) {
        return option.id === selected[group.group];
      });
      if (!selectedOption) {
        throw new Error('the production Ordinary leaves ' + group.name + ' unresolved');
      }
      selectedOptions.set(group.group, selectedOption);
    });
    const listedGroups = new Set();
    const sectionNodes = new Map();
    const ordinals = new Map((result.events || []).map(function (event, ordinal) {
      return [event.id, ordinal];
    }));
    let currentDivision = null;
    function namedDivision(name) {
      return branchLocus ? branchLocus + ' · ' + name : name;
    }
    const frameEvents = OrdinaryRenderer.nestGroups((result.events || []).map(function (event) {
      if (event.kind === 'january-prayer') return Object.assign({}, event, {kind: 'proper', januaryEvent: event});
      return event.kind === 'proper-choice'
        ? Object.assign({}, event, { kind: 'proper', properChoiceEvent: event }) : event;
    }), window.OrdinarySeating.occasionGroups(ordinary));
    let statements = 0;
    const presenters = {
      section: function (event) {
        const ordinal = ordinals.get(event.id);
        const raw = sections.get(event.id.replace(/^ordinary-section\//, ''));
        if (!raw) throw new Error('production Ordinary section is missing for ' + event.id);
        currentDivision = T.massPartName(raw.name, state.languages.ordinary);
        const node = exposeReaderLocus(
          semanticNode(T.el('h2', 'mass-subheading ordinary-division', currentDivision), event, ordinal, prefix),
          namedDivision(currentDivision), null
        );
        sectionNodes.set(raw.key, node);
        contents.push({ id: prefix + event.id, label: currentDivision, element: node, group: currentDivision });
        return node;
      },
      element: function (event) {
        const ordinal = ordinals.get(event.id);
        const raw = elements.get(event.id.replace(/^ordinary-element\//, ''));
        if (!raw) throw new Error('production Ordinary element is missing for ' + event.id);
        const element = window.OrdinarySeating.appointedFormularyElement(raw, ordinary, {
          calendar: state.edition.id, mass: result.resolved.formulary,
          formId: result.resolved.form || (mass && !mass.forms?.length ? 'main' : null)
        }, {
          date: runtime.derived.date,
          anchors: runtime.derived.liturgicalYear && runtime.derived.liturgicalYear.anchors || null
        });
        const node = exposeReaderLocus(
          semanticNode(
            composeInstrumentAbsences(OrdinaryRenderer.renderElement(element, ordinary, undefined,
              { calendar: state.edition.id, formulary: mass && mass.key })),
            event,
            ordinal,
            prefix
          ),
          namedDivision(currentDivision || ordinary.title || 'Order of Mass'),
          T.massPartName(raw.name || null, state.languages.ordinary)
        );
        const localGroups = groups.filter(function (group) {
          return !listedGroups.has(group.group) && (
            (raw.alternatives || []).some(function (alternative) {
              return alternative.group === group.group;
            }) || (group.options || []).some(function (option) {
              return option.id === raw.variant;
            })
          );
        });
        if (localGroups.length) {
          const block = document.createDocumentFragment();
          localGroups.forEach(function (group) {
            const option = selectedOptions.get(group.group);
            const choice = renderOrdinaryChoice(
              group, option, prefix, ordinary, state, structure,
              groupSections.get(group.group)
            );
            listedGroups.add(group.group);
            block.appendChild(choice);
            contents.push({
              id: prefix + 'ordinary-option/' + group.group,
              label: group.name + ': ' + option.name,
              element: choice,
              group: currentDivision || 'Options'
            });
          });
          block.appendChild(node);
          return block;
        }
        return node;
      },
      proper: function (event) {
        if (event.items) {
          return OrdinaryRenderer.renderStatement(event.group,
            OrdinaryRenderer.renderSemanticFrame(event.items, presenters),
            (prefix || '').replace(/\W+/g, '-') + 'order-when-' + (statements += 1), openFolds,
            function () { readerShell.refreshLocation(); });
        }
        const ordinal = ordinals.get(event.id);
        if (event.januaryEvent) return januaryPrayerNode(event.januaryEvent, state, ordinal, prefix, contents,
          namedDivision(currentDivision || 'Proper of the Mass'), 'h3');
        if (event.properChoiceEvent) {
          const choiceEvent = event.properChoiceEvent;
          const node = exposeReaderLocus(
            renderProperChoiceEvent(
              choiceEvent, mass, structure, bible, fragments, state,
              'h3', 'h5', prefix, result, ordinal, true
            ),
            namedDivision(currentDivision || ordinary.title || 'Order of Mass'),
            T.properChoiceLabel(choiceEvent)
          );
          contents.push({
            id: prefix + choiceEvent.id,
            label: T.properChoiceLabel(choiceEvent),
            element: node,
            group: currentDivision || 'Proper choices'
          });
          return node;
        }
        const proper = sourceProper(event, structure);
        if (!proper || T.isPlaceholder(proper)) {
          throw new Error('semantic Proper event has no production Proper at ' + event.id);
        }
        const anchor = event.seat && event.seat.anchor || '';
        const seatedSection = sections.get(anchor.split('/')[0]);
        const unplaced = T.typedUnplacedSeat(event);
        const unplacedDivision = unplaced && event.seat.region === 'before-frame'
          ? 'Before the Ordinary frame' : (unplaced ? 'After the Ordinary frame' : null);
        const label = T.massPartName(event.editionSlotLabel || proper.name || 'Proper', state.languages.orations);
        const node = exposeReaderLocus(
          renderProperEvent(event, proper, ordinal, structure, bible, fragments, state, 'h3', prefix, result),
          namedDivision(unplacedDivision || seatedSection && T.massPartName(seatedSection.name, state.languages.ordinary) ||
            currentDivision || 'Appointed propers'),
          label
        );
        contents.push({
          id: prefix + event.id,
          label: label,
          element: node,
          group: unplaced ? 'Exceptional source-order propers' : (currentDivision || 'Appointed propers')
        });
        return node;
      }
    };
    const frame = OrdinaryRenderer.renderSemanticFrame(frameEvents, presenters);

    const tails = new Map();
    groups.filter(function (group) {
      return !listedGroups.has(group.group);
    }).forEach(function (group) {
      const sectionKey = groupSections.get(group.group);
      const anchor = tails.get(sectionKey) || sectionNodes.get(sectionKey);
      if (!anchor) throw new Error('Ordinary option has no rendered division: ' + group.group);
      const option = selectedOptions.get(group.group);
      const choice = renderOrdinaryChoice(
        group, option, prefix, ordinary, state, structure, sectionKey
      );
      anchor.after(choice);
      tails.set(sectionKey, choice);
      contents.push({
        id: prefix + 'ordinary-option/' + group.group,
        label: group.name + ': ' + option.name,
        element: choice,
        group: 'Options'
      });
    });

    const properIds = semanticProperEvents(result).map(function (event) { return event.id; });
    if (new Set(properIds).size !== properIds.length) {
      throw new Error('the production semantic stream duplicated an appointed Proper');
    }
    fragment.appendChild(frame);
    fragment.appendChild(OrdinaryRenderer.ordinaryPreamble(ordinary));
  }

  function renderOrdinaryChoice(group, selected, prefix, ordinary, state, structure, sectionKey) {
    const fieldset = T.el('fieldset', 'ordinary-choice');
    fieldset.tabIndex = -1;
    fieldset.dataset.optionGroup = group.group;
    fieldset.dataset.optionBranch = prefix || '';
    fieldset.appendChild(T.el('legend', null, group.name));
    const options = T.el('div', 'ordinary-choice-options');
    let selectedApplicability = null;
    (group.options || []).forEach(function (option) {
      const semanticKeys = [];
      (ordinary.sections || []).forEach(function (section) {
        (section.elements || []).forEach(function (element) {
          const owns = (element.alternatives || []).some(function (alternative) {
            return alternative.group === group.group && alternative.option === option.id;
          });
          if (owns || element.variant === option.id) semanticKeys.push(element.key);
        });
      });
      if (!semanticKeys.length) {
        throw new Error('Ordinary option has no semantic element: ' + option.id);
      }
      let target = null;
      let applicability = null;
      try {
        const legitimate = Object.assign(
          {}, state.options && state.options.legitimate || {}, { [group.group]: option.id }
        );
        const candidateState = Object.assign({}, state, {
          options: Object.assign({}, state.options || {}, { legitimate: legitimate })
        });
        const candidate = Adapters.adaptDay({
          rubrics: runtime.rubrics,
          request: candidateState, derived: runtime.derived,
          structure: structure, ordinary: ordinary
        });
        const events = candidate.events || [];
        target = events.find(function (row) {
          return row.kind === 'ordinary-element' && semanticKeys.indexOf(
            row.id.replace(/^ordinary-element\//, '')) >= 0;
        }) || events.find(function (row) {
          return row.id === 'ordinary-section/' + sectionKey;
        }) || null;
        if ((candidate.ordinaryUnresolved || []).some(function (row) {
          return semanticKeys.indexOf(row.element) >= 0;
        })) applicability = 'unresolved';
        else if (!target || target.kind !== 'ordinary-element') applicability = 'inapplicable';
      } catch (_error) {
        applicability = 'unresolved';
      }
      const label = T.el('label', 'ordinary-choice-option');
      const input = document.createElement('input');
      input.type = 'radio';
      input.name = 'reader-' + (prefix || '').replace(/[^a-z0-9]+/gi, '-') + group.group;
      input.value = option.id;
      input.checked = Boolean(selected && selected.id === option.id);
      input.disabled = applicability === 'inapplicable';
      input.dataset.optionApplicability = applicability || 'applicable';
      if (input.checked) selectedApplicability = applicability;
      input.addEventListener('change', function () {
        if (!input.checked) return;
        navigate({ mode: state.requestedMode, [group.group]: option.id }, [], {
          location: target ? { kind: 'event', id: (prefix || '') + target.id } : null,
          focus: {
            kind: 'ordinary-option', group: group.group, option: option.id,
            branch: prefix || ''
          }
        });
      });
      label.appendChild(input);
      label.appendChild(document.createTextNode(option.name + (
        applicability === 'unresolved' ? ' — applicability unresolved' :
          applicability === 'inapplicable' ? ' — not appointed here' : ''
      )));
      options.appendChild(label);
    });
    fieldset.appendChild(options);
    if (selectedApplicability === 'unresolved') {
      const notice = T.el('p', 'ordinary-choice-note',
        'This selected option has unresolved applicability here, so its text is not shown.');
      notice.dataset.ordinaryApplicability = 'unresolved';
      fieldset.appendChild(notice);
    }
    return fieldset;
  }

  function takePendingNavigation() {
    const pending = {
      location: runtime.pendingLocation,
      modeFocus: runtime.pendingModeFocus,
      focus: runtime.pendingFocus,
      recalled: runtime.pendingRecalled === true
    };
    runtime.pendingRecalled = false;
    runtime.pendingLocation = null;
    runtime.pendingModeFocus = false;
    runtime.pendingFocus = null;
    window.dayReaderDebug.pendingNavigation = null;
    return pending;
  }

  async function renderCandidate() {
    const serial = ++runtime.serial;
    const pendingNavigation = takePendingNavigation();
    const modeStartedAt = runtime.modeStartedAt;
    runtime.modeStartedAt = null;
    const initialParsed = parseAddress([]);
    const requestedMode = requestedModeOf(initialParsed);
    window.dayReaderReady = false;
    window.dayReaderDebug.ready = false;
    window.dayReaderDebug.error = null;
    window.dayReaderDebug.committedRender = null;
    // The Mass on screen stays there until its replacement is ready.
    if (place.begin()) populateDateSurface();
    else {
      if (readerShell.openSurface()) readerShell.close({ restoreFocus: false });
      clearSelectionState('loading');
      reading.setAttribute('aria-busy', 'true');
      reading.replaceChildren(T.el('p', 'placeholder', 'Loading the Mass…'));
      readerShell.setContents([]);
      T.showTitle(title, 'Loading the Mass…');
      document.title = 'Day — Triptych';
      dateLine.textContent = '';
      commitOutcomePresentation({
        mode: requestedMode,
        outcome: 'loading',
        outcomeClass: 'loading',
        metadata: outcomeMetadata(requestedMode, 'loading')
      });
      coverageNotice.textContent = '';
      coverageNotice.hidden = true;
      resetDateSurface();
      detailsBody.replaceChildren(T.el('p', 'surface-note', 'Details load when this surface is opened.'));
    }
    window.dayReaderDebug.state = null;
    window.dayReaderDebug.semantic = null;
    window.dayReaderDebug.deferred = [];
    window.dayReaderDebug.outcome = 'loading';

    try {
      const manifests = await loadManifests();
      if (serial !== runtime.serial) return;
      const keys = variantKeys(manifests.ordinaryIndex);
      const parsed = place.withoutFragments(parseAddress(keys));
      const remembered = rememberedPreferences();
      if (requestedMode === 'compare') {
        await window.TriptychReaderOptionalRuntime?.compare();
        if (serial !== runtime.serial) return;
        DayCompare = window.TriptychDayCompare;
      }
      const preliminary = preflightSelection(parsed, manifests, remembered);
      if (!preliminary.ok) {
        renderFailure(preliminary.errors, { mode: requestedMode });
        return;
      }
      const variantErrors = await validateExplicitVariants(
        parsed, manifests, preliminary.missal
      );
      if (serial !== runtime.serial) return;
      if (variantErrors.length) {
        renderFailure(variantErrors, { mode: requestedMode });
        return;
      }
      const assembled = await assemble(parsed, manifests, preliminary);
      if (serial !== runtime.serial) return;

      const normalized = Contract.normalizeLegacy(parsed, {
        context: assembled.context,
        remembered: remembered,
        defaults: Object.assign({
          date: preliminary.date,
          missal: preliminary.missal,
          bible: Contract.defaultBibleId(runtime.bibles),
          orations: T.SOURCE_LANGUAGE
        }, requestedMode === 'missal' ||
          (requestedMode === 'study' && parsed.recognized.ordinary === '1')
          ? { 'ordinary-lang': 'en' } : {})
      });
      if (!normalized.ok) {
        renderFailure(normalized.errors, { mode: requestedMode });
        return;
      }
      const validation = Contract.validateReaderState(normalized.state);
      if (!validation.ok) {
        renderFailure(validation.errors, { mode: requestedMode });
        return;
      }
      const witnessErrors = validateExplicitTranslationWitness(
        normalized.state, assembled.derived, assembled.structure, assembled.rubrics
      );
      if (witnessErrors.length) {
        renderFailure(witnessErrors, { mode: requestedMode });
        return;
      }
      const locationErrors = normalized.state.requestedMode === 'compare' ? [] :
        validateExplicitSemanticLocation(
          normalized.state, assembled.derived, assembled.structure, assembled.ordinary, assembled.rubrics
        );
      if (locationErrors.length) {
        renderFailure(locationErrors, { mode: requestedMode });
        return;
      }
      await window.TriptychReaderOptionalRuntime?.forState(normalized.state);
      if (serial !== runtime.serial) return;
      OrdinaryRenderer = window.TriptychOrdinaryRenderer;
      window.dayReaderDebug.occasions = (manifests.ordinaryIndex.calendars || [])
        .filter(function (row) { return row.calendar === normalized.state.edition.id; })
        .flatMap(function (row) { return row.occasions || []; });
      runtime.result = null;
      runtime.compareView = null;
      runtime.normalized = normalized;
      runtime.derived = assembled.derived;
      runtime.colour = null;
      runtime.rubrics = assembled.rubrics;
      runtime.structure = assembled.structure;
      T.useTitles(assembled.structure, normalized.state);
      runtime.mode = normalized.state.requestedMode;
      runtime.ordinary = assembled.ordinary;
      runtime.branch = assembled.derived.options.length === 1 ? assembled.derived.options[0] : null;
      runtime.branches = [];
      runtime.deferred = [];
      window.dayReaderDebug.state = normalized.state;
      window.dayReaderDebug.deferred = runtime.deferred.slice();
      window.dayReaderDebug.legacy = normalized.legacy;
      if (!pendingNavigation.location && normalized.state.semanticLocation) {
        pendingNavigation.linked = {
          kind: 'event', id: normalized.state.semanticLocation.eventId
        };
      }
      const canonicalPath = Contract.canonicalRoute('day', window.location.pathname);
      const canonicalHash = Contract.serializeLegacy(normalized);
      if (window.location.pathname !== canonicalPath || window.location.hash !== canonicalHash) {
        history.replaceState(history.state, '',
          canonicalPath + window.location.search + canonicalHash);
      }

      if (runtime.mode === 'compare') {
        pendingNavigation.location = pendingNavigation.location || pendingNavigation.linked;
        place.beforeSwap();
        await DayCompare.present({ state: normalized.state, assembled: assembled,
          runtime: runtime, load: load, readerShell: readerShell,
          isCurrent: function () { return serial === runtime.serial; },
          pendingNavigation: pendingNavigation,
          modeStartedAt: modeStartedAt, longDate: longDate,
          renderFailure: renderFailure,
          populateDateSurface: populateDateSurface,
          restorePendingNavigation: restorePendingNavigation,
          commitOutcomePresentation: commitOutcomePresentation,
          refreshDetailsAfterOutcome: refreshDetailsAfterOutcome });
        return;
      }

      const multiple = assembled.derived.options.length > 1;
      const rendered = [];
      let branchFailures = 0;
      const branchErrors = [];
      try {
        const tasks = [];
        const { rubrics, derived, structure } = assembled;
        for (let branchIndex = 0; branchIndex < assembled.derived.options.length; branchIndex += 1) {
          const branch = derived.options[branchIndex];
          tasks.push((async () => {
            const branchState = Adapters.dayBranchRequest(normalized.state, branch, assembled.derived.options);
            const prefix = locationPrefix(branch, multiple);
            try {
              const result = Adapters.adaptDayReading({ rubrics, request: branchState, derived, structure, ordinary: runtime.ordinary });
              if (result.formularyGap) return { ok: true, row: window.TriptychSourceChoiceControls.formularyGapDocument(
                T, result, branch, prefix, bibleRow(branchState.bible.id), resultMass(result), readDaySelection) };
              if (primaryDayChoice(result, branch)) return { ok: true, row: { branch, result, prefix, state: branchState, unresolved: true } };
              if (!result.resolved) throw new Error('the production result leaves its formulary unresolved');
              const row = await buildResultDocument(result, structure, branch,
                { state: branchState, mode: runtime.mode, ordinary: runtime.ordinary, locationPrefix: prefix },
                () => serial === runtime.serial);
              if (!row || serial !== runtime.serial) return { superseded: true };
              row.prefix = prefix; row.state = branchState;
              return { ok: true, row };
            } catch (error) {
              return { ok: false, error, row: failedBranchDocument(branch, prefix, error) };
            }
          })());
        }
        const rows = await Promise.all(tasks);
        if (serial !== runtime.serial || rows.some(e => e.superseded)) return;
        for (const entry of rows) {
          if (!entry.ok) { branchFailures += 1; branchErrors.push(entry.error); }
          rendered.push(entry.row);
        }
      } catch (error) {
        if (serial !== runtime.serial) return;
        renderFailure([{ code: 'candidate-unrenderable', path: '', message: String(error.message || error) }], {
          mode: runtime.mode,
          outcome: 'unrenderable',
          outcomeClass: 'unrenderable',
          preserveSelection: true,
          heading: 'This Mass cannot be shown',
          explanation: 'The reader stopped rather than inventing a missing resource, semantic seat, option, or liturgical text.'
        });
        return;
      }
      if (!rendered.length || serial !== runtime.serial) return;
      if (branchFailures === rendered.length) {
        throw branchErrors[0];
      }
      place.beforeSwap();
      const unresolved = rendered.filter(function (row) { return row.unresolved; });
      if (unresolved.length) {
        if (rendered.length === 1 && !branchFailures && runtime.mode !== 'study') {
          runtime.branches = [{
            branch: unresolved[0].branch,
            result: unresolved[0].result,
            prefix: unresolved[0].prefix
          }];
          runtime.branch = unresolved[0].branch;
          runtime.result = unresolved[0].result;
          commitUnresolvedChoice(
            unresolved[0].result, unresolved[0].branch, assembled, normalized.state
          );
          populateDateSurface();
          window.dayReaderDebug.semantic = semanticProjection(unresolved[0].result);
          restorePendingNavigation(pendingNavigation);
          if (modeStartedAt !== null) {
            window.dayReaderDebug.lastModeSwitchMs = performance.now() - modeStartedAt;
          }
          return;
        }
        unresolved.forEach(function (row) {
          Object.assign(row, unresolvedBranchDocument(
            row.result, row.branch, assembled.structure, row.prefix
          ));
        });
      }
      if (runtime.mode === 'study') rendered.forEach(function (row) {
        if (row.result && row.fragment) DayStudy.attach(row);
      });
      runtime.branches = rendered.map(function (row) {
        return { branch: row.branch, result: row.result, prefix: row.prefix };
      });
      runtime.branch = multiple ? null : rendered[0].branch;
      runtime.result = multiple ? null : rendered[0].result;
      commitResultDocuments(
        rendered, assembled, normalized.state,
        Boolean(normalized.state.apparatus && normalized.state.apparatus.why) || runtime.mode === 'study'
      );
      populateDateSurface();
      window.dayReaderDebug.semantic = multiple
        ? rendered.map(function (row) {
          return {
            territory: row.branch.option,
            prefix: row.prefix,
            document: semanticProjection(row.result)
          };
        })
        : semanticProjection(rendered[0].result);
      restorePendingNavigation(pendingNavigation);
      if (modeStartedAt !== null) {
        window.dayReaderDebug.lastModeSwitchMs = performance.now() - modeStartedAt;
      }
    } catch (error) {
      if (serial !== runtime.serial) return;
      if (place.keepAfterFailure(error)) return;
      renderFailure([{ code: 'candidate-load', path: '', message: String(error.message || error) }], {
        mode: requestedMode,
        outcome: 'unrenderable',
        outcomeClass: 'unrenderable',
        preserveSelection: Boolean(runtime.normalized),
        load: error,
        explanation: 'The requested mode is valid, but the reader could not obtain a required production resource and did not substitute another one.'
      });
    } finally {
      if (serial === runtime.serial) {
        window.dayReaderDebug.renders += 1;
        window.dayReaderDebug.committedRender = {
          documentToken: documentToken,
          generation: window.dayReaderDebug.renders,
          serial: serial,
          href: window.location.href,
          hash: window.location.hash,
          mode: runtime.mode,
          outcome: runtime.outcome,
          outcomeClass: window.dayReaderDebug.outcomeClass
        };
        window.dayReaderDebug.ready = true;
        window.dayReaderReady = true;
      }
    }
  }

  function hashWith(updates, removals) {
    const params = new URLSearchParams(window.location.hash.replace(/^#/, ''));
    Object.keys(updates || {}).forEach(function (key) {
      const value = updates[key];
      if (value === null || value === undefined || value === '') params.delete(key);
      else params.set(key, value);
    });
    // Removals win over updates so an old formulary cannot survive Apply.
    (removals || []).forEach(function (key) { params.delete(key); });
    const value = params.toString();
    return value ? '#' + value : '';
  }

  function navigate(updates, removals) {
    removals = Shell.properChoiceRemovals(runtime.normalized && runtime.normalized.state, updates, removals);
    const state = runtime.normalized && runtime.normalized.state;
    const scope = state && {date: state.civilDate, missal: state.edition.id,
      territory: state.calendar.territory && state.calendar.territory.id || null,
      mass: state.selectedReadableFormulary && state.selectedReadableFormulary.id || null,
      form: state.form || null};
    const scopeChanged = !scope || Object.keys(scope).some(function (key) {
      const next = (removals || []).indexOf(key) >= 0 ? null :
        (Object.prototype.hasOwnProperty.call(updates, key) ? updates[key] || null : scope[key]);
      if (key === 'mass' && !scope.mass && runtime.result && runtime.result.resolved &&
          next === runtime.result.resolved.formulary) return false;
      if (key === 'form' && !scope.form && next === 'main') return false;
      return next !== scope[key];
    });
    if (scopeChanged) runtime.dedicationAttestation = null;
    if (!Object.prototype.hasOwnProperty.call(updates, 'oration-mass') &&
        scopeChanged) removals = (removals || []).concat(['oration-mass', 'oration-territory']);
    const navigation = arguments.length > 2 && arguments[2] || {};
    if (Preferences) Preferences.rememberChange(window, updates, state);
    const currentLocation = readerShell.captureSemanticLocation();
    // An address whose Mass never appeared is not a place to come back to.
    const unseen = place.unseen() === true;
    if (!unseen) history.replaceState(
      Object.assign({}, history.state || {}, { dayReaderLocation: currentLocation }),
      '', window.location.href
    );
    if (Object.prototype.hasOwnProperty.call(navigation, 'location')) {
      runtime.pendingLocation = navigation.location;
      updates.location = navigation.location && navigation.location.kind === 'event'
        ? navigation.location.id : null;
    }
    runtime.pendingModeFocus = navigation.modeFocus === true;
    runtime.pendingFocus = navigation.focus || null;
    window.dayReaderDebug.pendingNavigation = {
      location: runtime.pendingLocation,
      modeFocus: runtime.pendingModeFocus,
      focus: runtime.pendingFocus
    };
    const hash = hashWith(updates, (removals || []).concat(
      (updates.mode || runtime.mode) === 'study' ? [] : ['ordinary']));
    const route = Contract.canonicalRoute('day', window.location.pathname);
    history[unseen ? 'replaceState' : 'pushState'](Object.assign({}, history.state || {}, {
      dayReaderLocation: runtime.pendingLocation
    }), '',
      route + window.location.search + hash);
    renderCandidate();
  }

  function nearestProperLocation(location, events) {
    if (!location || location.kind !== 'event') return location;
    let prefix = '';
    let eventId = location.id || '';
    const territorial = /^territory\/[^/]+\//.exec(eventId);
    if (territorial) {
      prefix = territorial[0];
      eventId = eventId.slice(prefix.length);
    }
    if (/^(?:proper|proper-choice|january-prayer)\//.test(eventId)) return location;
    let rows = events || [];
    if (prefix) {
      const held = runtime.branches.find(function (row) { return row.prefix === prefix; });
      rows = held && held.result && held.result.events || [];
    }
    const at = rows.findIndex(function (event) { return event.id === eventId; });
    if (at < 0) return { kind: 'top', id: null };
    let best = null;
    rows.forEach(function (event, index) {
      if (event.kind !== 'proper' || /^last-gospel\//.test(event.id)) return;
      const distance = Math.abs(index - at);
      if (!best || distance < best.distance || (distance === best.distance && index < best.index)) {
        best = { id: event.id, distance: distance, index: index };
      }
    });
    return best ? { kind: 'event', id: prefix + best.id } : { kind: 'top', id: null };
  }

  function captureModeLocation(targetMode) {
    const currentEvent = runtime.normalized && runtime.normalized.state &&
      runtime.normalized.state.semanticLocation && runtime.normalized.state.semanticLocation.eventId;
    let location = null;
    if (currentEvent && runtime.mode !== 'compare' && window.scrollY > 8) {
      const anchored = Array.from(reading.querySelectorAll('[data-semantic-location]')).find(function (node) {
        return node.dataset.semanticLocation === currentEvent;
      });
      if (anchored) {
        const top = anchored.getBoundingClientRect().top;
        if (top >= 40 && top <= 120) location = { kind: 'event', id: currentEvent };
      }
    }
    if (!location) location = readerShell.captureSemanticLocation();
    if (runtime.mode === 'compare') {
      return DayCompare.fromCompareLocation(location, runtime.result);
    }
    if (runtime.normalized && runtime.normalized.state.options.ordinary && targetMode === 'read') {
      return nearestProperLocation(location, runtime.result && runtime.result.events);
    }
    return location;
  }

  function restorePendingNavigation(pending) {
    const held = pending || {};
    let optionTarget = null;
    if (held.focus && ['ordinary-option', 'source-path-option'].indexOf(held.focus.kind) >= 0) {
      optionTarget = Array.from(reading.querySelectorAll(
        '[data-option-group] input[type="radio"]'
      )).find(function (input) {
        const group = input.closest('[data-option-group]');
        return group && group.dataset.optionGroup === held.focus.group &&
          group.dataset.optionBranch === (held.focus.branch || '') &&
          input.value === held.focus.option && input.checked;
      }) || null;
    }
    // A part asked for inside a closed fold opens it.
    const asked = (held.location || held.linked || {}).id;
    const folded = asked && Array.from(reading.querySelectorAll('.order-fold [data-semantic-location]'))
      .find(function (node) { return node.dataset.semanticLocation === asked; });
    if (folded) folded.closest('.order-fold').open = true;
    const settled = place.settle({ asked: held.location, back: held.recalled, linked: held.linked });
    if (!held.location) held.location = held.linked;
    if (!settled && held.location) {
      const restored = readerShell.restoreSemanticLocation(held.location);
      if (!restored && optionTarget) {
        const fieldset = optionTarget.closest('[data-option-group]');
        const semantic = fieldset && fieldset.nextElementSibling;
        if (semantic && semantic.dataset.semanticLocation) {
          readerShell.restoreSemanticLocation({ kind: 'event', id: semantic.dataset.semanticLocation });
        } else readerShell.restoreSemanticLocation({ kind: 'top', id: null });
      } else if (!restored) readerShell.restoreSemanticLocation({ kind: 'top', id: null });
    }
    if (optionTarget) {
      optionTarget.focus({ preventScroll: true });
      const optionGroup = optionTarget.closest('[data-option-group]');
      (optionGroup || optionTarget).scrollIntoView({ block: 'start', behavior: 'auto' });
    } else if (held.focus && held.focus.kind === 'day-choice-result') {
      const branch = Array.from(reading.querySelectorAll('[data-territorial-branch]'))
        .find(node => node.dataset.territorialBranch === held.focus.branch);
      const target = (branch || reading).querySelector('[data-unresolved-choice], [data-semantic-event-id]');
      if (target) {
        if (branch) branch.scrollIntoView({ block: 'start' });
        target.focus({ preventScroll: true });
      }
    } else if (held.focus && ['translation-witness-result', 'proper-choice-result'].indexOf(held.focus.kind) >= 0) {
      const target = Array.from(reading.querySelectorAll('[data-semantic-location]')).find(
        function (node) { return node.dataset.semanticLocation === held.focus.event; }
      );
      if (target) target.focus({ preventScroll: true });
    } else if (held.focus && held.focus.kind === 'study-action') {
      shellRoot.querySelector('[data-reader-action="study"]').focus({ preventScroll: true });
    } else if (held.modeFocus) {
      modeAction.focus({ preventScroll: true });
    }
    openExplanation();
  }

  /** “Why this Mass” was just asked for: show it, and take the reader to it. */
  let explained = false;
  function openExplanation() {
    const wanted = Boolean(runtime.normalized && runtime.normalized.state.apparatus.why);
    const details = wanted && !explained && runtime.mode !== 'study' && place.shown() && window.dayReaderDebug.renders > 0 &&
      reading.querySelector('.day-reasoning');
    explained = wanted;
    if (!details) return;
    if (readerShell.openSurface()) readerShell.close({ restoreFocus: false, restoreScroll: false });
    place.goTo(details, details.querySelector('summary'));
  }

  dateForm.addEventListener('submit', function (event) {
    event.preventDefault();
    const previous = runtime.normalized && runtime.normalized.state;
    const hasFormControl = massFormField && !massFormField.hidden;
    const resolved = runtime.result && runtime.result.resolved;
    const previousFormulary = previous && previous.selectedReadableFormulary
      ? previous.selectedReadableFormulary.id : null;
    const nextFormulary = formularyField.hidden || resolved && formularySelect.value === resolved.formulary
      ? previousFormulary : formularySelect.value;
    const changedEdition = !previous || previous.edition.id !== missalSelect.value;
    const changedDay = changedEdition || previous.civilDate !== dateInput.value;
    const changedFormulary = previousFormulary !== nextFormulary;
    const nextForm = hasFormControl ? massFormSelect.value : previous && previous.form;
    const changedForm = Boolean(!changedDay && !changedFormulary && nextForm &&
      hasFormControl && resolved && resolved.form !== nextForm);
    const changedOrations = !previous || previous.languages.orations !== orationsSelect.value;
    const updates = {
      date: dateInput.value,
      missal: missalSelect.value,
      bible: bibleSelect.value,
      orations: orationsSelect.value,
      mass: nextFormulary || (changedForm ? resolved.formulary : null)
    };
    if (!changedDay && !changedFormulary && (changedForm || previous && previous.form)) updates.form = nextForm;
    if (!ordinaryLangField.hidden) updates['ordinary-lang'] = ordinaryLangSelect.value;
    if (!changedEdition && !ordinaryOptionField.hidden && runtime.ordinary) {
      const groups = ordinaryVariantGroups(runtime.ordinary);
      if (groups.length === 1) updates[groups[0].group] = ordinaryOptionSelect.value;
    }
    const removals = changedDay ? ['mass', 'form', 'translation-witness', 'location'] :
      (changedFormulary ? ['form', 'translation-witness', 'location'] :
        (changedForm ? ['translation-witness', 'location'] :
        (changedOrations ? ['translation-witness'] : [])));
    if (!changedDay && !changedFormulary && !changedForm &&
        witnessField && !witnessField.hidden && witnessSelect) {
      if (witnessSelect.value) {
        updates['translation-witness'] = witnessSelect.value;
        const at = removals.indexOf('translation-witness');
        if (at >= 0) removals.splice(at, 1);
      } else if (!changedOrations && previous && previous.languages && previous.languages.translationWitness) {
        removals.push('translation-witness');
      }
    }
    // Discard outgoing edition variants when the missal changes.
    if (changedEdition) removals.push.apply(removals,
      variantKeys(runtime.manifests && runtime.manifests.ordinaryIndex));
    readerShell.close({ restoreFocus: false });
    navigate(updates, removals, changedForm ? {
      location: { kind: 'top', id: null }, focus: { kind: 'day-choice-result' }
    } : {});
  });

  document.getElementById('previous-date').addEventListener('click', function () { stepDate(-1); });
  document.getElementById('today-date').addEventListener('click', function () {
    readerShell.close({ restoreFocus: false });
    navigate({ date: todayISO(), mass: null, form: null, 'translation-witness': null,
      location: null }, ['mass', 'form', 'translation-witness', 'location']);
  });
  document.getElementById('next-date').addEventListener('click', function () { stepDate(1); });

  DayStudy.bindControls({ runtime: runtime, readerShell: readerShell, navigate: navigate,
    captureModeLocation: captureModeLocation, onModeSwitch: function () {
      window.dayReaderDebug.modeSwitches += 1;
      runtime.modeStartedAt = performance.now();
    } });
  window.TriptychReaderOptionalRuntime?.bindCompare({
    runtime: runtime, T: T, Model: Model, load: load,
    readerShell: readerShell, navigate: navigate, variantKeys: variantKeys,
    onModeSwitch: function () {
      window.dayReaderDebug.modeSwitches += 1;
      runtime.modeStartedAt = performance.now();
    }
  });
  /* Contents writes the semantic location without a rerender. */
  function writeContentsLocation(id) {
    const normalized = runtime.normalized;
    if (!normalized || place.isBusy() || ['ready', 'unresolved'].indexOf(runtime.outcome) < 0) return;
    const node = Array.from(reading.querySelectorAll('[data-semantic-event-id]')).find(function (row) {
      return row.dataset.semanticLocation === id;
    });
    const event = node && node.dataset.semanticEventId;
    if (runtime.mode === 'compare' && /^compare\/proper\//.test(id) ||
        event && (normalized.state.options.ordinary || /^proper(?:-choice)?\//.test(event))) {
      normalized.state.semanticLocation = { eventId: id };
    } else delete normalized.state.semanticLocation;
    history.replaceState(Object.assign({}, history.state, {
      dayReaderLocation: normalized.state.semanticLocation ? { kind: 'event', id: id } : null
    }), '', Contract.canonicalRoute('day', window.location.pathname) + window.location.search +
      Contract.serializeLegacy(normalized));
  }

  let historyRenderTimer = null;
  function scheduleHistoryRender() {
    if (historyRenderTimer !== null) return;
    historyRenderTimer = window.setTimeout(function () {
      historyRenderTimer = null;
      renderCandidate();
    }, 0);
  }
  window.addEventListener('popstate', function (event) {
    if (!place || place.ignoresAddress()) return;
    const hasLocation = event.state &&
      Object.prototype.hasOwnProperty.call(event.state, 'dayReaderLocation');
    runtime.pendingLocation = hasLocation
      ? event.state.dayReaderLocation : null;
    runtime.pendingRecalled = Boolean(event.state);
    runtime.pendingModeFocus = false;
    runtime.pendingFocus = null;
    window.dayReaderDebug.pendingNavigation = {
      location: runtime.pendingLocation,
      modeFocus: false,
      focus: null
    };
    scheduleHistoryRender();
  });
  window.addEventListener('hashchange', function () {
    if (!place || !window.dayReaderDebug.ready || place.ignoresAddress()) return;
    scheduleHistoryRender();
  });

  T.setInlineNotice(
    'No data root could be reached at "' + T.dataRoot + '", so the Day reader has nothing to derive from.'
  );
  function start() {
    if (!window.TriptychReaderPlace) { moduleFailure(); return; }
    place = window.TriptychReaderPlace.create({
      T: T, Contract: Contract, entrance: 'day', shell: readerShell, shellRoot: shellRoot,
      reading: reading, runtime: runtime, debug: window.dayReaderDebug, render: renderCandidate,
      homeLabel: 'Open today with my settings',
      variantKeys: function () { return variantKeys(runtime.manifests && runtime.manifests.ordinaryIndex); },
      title: function () { return title.textContent; },
      announcement: function () {
        return [dateLine.textContent, title.textContent, modeLabel(runtime.mode)].filter(Boolean).join('. ') + '.';
      },
      describe: function (hash) {
        const date = new URLSearchParams(hash.replace(/^#/, '')).get('date');
        return Contract.strictDate(date) ? longDate(date, Model.weekdayOf(date)) : '';
      },
      sync: populateDateSurface
    });
    renderCandidate();
  }
  // Retained pages predate this module's script line.
  if (window.TriptychReaderPlace) start();
  else import('./reader-place.js').then(start, start);
}());
