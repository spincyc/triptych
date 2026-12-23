/* Production Propers Read controller over production state and renderer paths. */
'use strict';

(function () {
  const T = window.Triptych;
  const Contract = window.LiturgyReaderState;
  const Adapters = window.LiturgyReaderStateAdapters;
  const Shell = window.TriptychReaderShell;
  const SearchController = window.TriptychProperSearchController;
  const ListPresentation = window.TriptychProperSearch || null;
  const Compare = window.TriptychPropersCompare;
  const Study = window.TriptychPropersStudy;
  let ReadPayload = window.TriptychPropersReadPayload;

  // A formulary assembled without one of these would silently lose words.
  const missingModules = ['Triptych', 'LiturgyReaderState', 'LiturgyReaderStateAdapters', 'TriptychReaderShell',
    'TriptychSourceChoiceControls', 'TriptychPropersEvents', 'OrdinarySeating', 'TriptychOrationConclusions',
    'TriptychSourceLocalActorSequences'].filter(name => !window[name]);
  if (missingModules.length) {
    moduleFailure();
    throw new Error('Propers reader requires production browser, state, adapter, and shell modules: ' +
      missingModules.join(', '));
  }

  function moduleFailure() {
    document.getElementById('reader-document').textContent =
      'Part of this reader did not load. Check the connection, then reload the page.';
    import('./reader-place.js').then(() => window.TriptychReaderPlace.moduleFailure());
  }

  const PROPERS_INDEX = 'structure/propers/index.json';
  const ORDINARY_INDEX = 'structure/ordinary/index.json';
  const PREFERENCES_KEY = 'triptych:liturgy:preferences:v1';
  const LEGACY_PROPERS_PREFERENCES_KEY = 'triptych:liturgy:propers';
  const PUBLIC_KEYS = Object.freeze({
    cycle: 'cycle', alternative: 'alternative', translationWitness: 'translation-witness'
  });
  const LEGACY_KEYS = Object.freeze({
    cycle: '_candidate-cycle',
    alternative: '_candidate-alternative',
    translationWitness: '_candidate-translation-witness'
  });
  const KIND_SEQUENCE = ['seasonal', 'christological', 'marian', 'sanctoral'];
  const KIND_LABELS = {
    seasonal: 'Seasonal', christological: 'Christological',
    marian: 'Marian', sanctoral: 'Sanctoral', 'weekday-orations': 'Weekday prayer formularies'
  };
  const MONTHS = [
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December'
  ];

  const shellRoot = document.querySelector('[data-reader-shell]');
  const reading = document.getElementById('reader-document');
  const title = document.getElementById('formulary-title');
  const typeLine = document.getElementById('formulary-type');
  const metaLine = document.getElementById('formulary-meta');
  const sourceLine = document.getElementById('formulary-source');
  const coverageNotice = document.getElementById('coverage-notice');
  const detailsBody = document.querySelector('[data-reader-details]');
  const browseForm = document.getElementById('browse-form');
  const browseSurface = document.getElementById('browse-surface');
  const browseStatus = document.getElementById('browse-status');
  const contentsList = document.querySelector('[data-reader-contents]');
  const missalSelect = document.getElementById('reader-missal');
  const typeSelect = document.getElementById('reader-type');
  const formularySelect = document.getElementById('reader-formulary');
  const formularyNotes = document.getElementById('reader-formulary-notes');
  const massFormField = document.getElementById('reader-mass-form-field');
  const massFormSelect = document.getElementById('reader-mass-form');
  if ((!massFormField || !massFormSelect) && (massFormField || massFormSelect ||
      !window.location.pathname.endsWith('/reader-visual-reset-propers.html'))) {
    throw new Error('Mass form controls missing');
  }
  const bibleSelect = document.getElementById('reader-bible');
  const orationsSelect = document.getElementById('reader-orations');
  const witnessField = document.getElementById('reader-witness-field');
  const witnessSelect = document.getElementById('reader-witness');
  const browseSelects = [missalSelect, typeSelect, formularySelect, massFormSelect,
    bibleSelect, orationsSelect, witnessSelect].filter(Boolean);
  const ordinaryControls = window.TriptychSourceChoiceControls.createPropersOrdinaryControls({ T: T });

  let place = null;
  const cache = new Map();
  let properSearch = null;
  const runtime = {
    manifests: null,
    missals: [],
    bibles: [],
    structure: null,
    ordinary: null,
    compareView: null,
    groups: [],
    normalized: null,
    result: null,
    mass: null,
    detailsLoaded: false,
    outcome: 'loading',
    serial: 0,
    browseSerial: 0,
    pendingLocation: null,
    pendingLocationSet: false,
    pendingFocus: null,
    pendingPreferences: false,
    preferredType: null,
    draftStructure: null,
    draftGroups: []
  };

  const ProperEvents = window.TriptychPropersEvents.create({
    navigate: navigate,
    sourceIndex: sourceIndex,
    publicKeys: PUBLIC_KEYS,
    legacyKeys: LEGACY_KEYS,
    getStructure: function () { return runtime.structure; },
    getOrdinary: function () { return runtime.ordinary; }
  });
  const { renderEvent, renderProperChoiceEvent, typedUnplacedSeat,
    properChoiceLabel } = ProperEvents;

  window.propersReaderDebug = {
    candidate: true,
    shellBehavior: 'persistent',
    ready: false,
    renders: 0,
    detailsBuilds: 0,
    loads: {},
    state: null,
    semantic: null,
    legacy: null,
    outcome: 'loading',
    error: null,
    publicKeys: PUBLIC_KEYS,
    legacyInputAliases: LEGACY_KEYS
  };

  function load(path) {
    return T.loadReaderJSON(cache, path, window.propersReaderDebug.loads);
  }

  function structurePath(id) {
    const row = runtime.manifests?.properIndexRaw.missals.find(one => one.id === id);
    if (row?.reader_index) return window.LiturgyReaderProperPayload.indexPath(id, row);
    if (window.LiturgyReaderProperPayload?.structurePath) {
      return window.LiturgyReaderProperPayload.structurePath(id, row);
    }
    return row?.structure_file || ('structure/propers/' + id + '.json');
  }

  function ordinaryPath(id) { return 'structure/ordinary/' + id + '.json'; }

  function described(entry) {
    if (typeof entry === 'string') {
      return { id: entry, label: T.missalLabel(null), edition: null, qualification: null };
    }
    return {
      id: entry.id,
      label: T.missalLabel(entry, true),
      edition: entry.edition || null,
      qualification: entry.edition_qualification || null
    };
  }

  function allowedMissals(index) {
    const rows = ((index && (index.missals || index.calendars)) || []).map(described);
    const override = T.params.get('missals');
    if (!override) return rows;
    return override.split(',').map(id => id.trim()).filter(Boolean).map(
      id => rows.find(row => row.id === id) || described(id)
    );
  }

  async function loadManifests() {
    if (runtime.manifests) return runtime.manifests;
    const loaded = await Promise.all([T.loadBibles(), load(PROPERS_INDEX), load(ORDINARY_INDEX)]);
    if (!loaded[0].ok) throw new Error(loaded[0].message);
    runtime.bibles = loaded[0].bibles;
    runtime.missals = allowedMissals(loaded[1]);
    if (!runtime.missals.length) throw new Error('the selected data root offers no Propers editions');
    const declared = loaded[1]?.default;
    const landing = runtime.missals.some(row => row.id === declared) ? declared : runtime.missals[0].id;
    runtime.manifests = {
      bibles: { bibles: runtime.bibles },
      properIndexRaw: loaded[1],
      properIndex: { default: landing, missals: runtime.missals.map(
        row => ({ id: row.id, edition: row.edition, edition_short: row.label })
      ) },
      ordinaryIndex: loaded[2]
    };
    return runtime.manifests;
  }

  function massDate(mass) {
    const found = /^(\d{2})-(\d{2})$/.exec(String(mass?.date || ''));
    if (!found) return null;
    const month = Number(found[1]);
    const day = Number(found[2]);
    return month >= 1 && month <= 12 && day >= 1 && day <= 31 ? [month, day] : null;
  }

  // The data's list season groups the Mass (its own season is unchanged).
  function massGroup(mass) {
    const season = ListPresentation ? ListPresentation.listSeason(mass) : mass.season;
    if (season) return T.titleCase(season);
    const date = massDate(mass);
    return date ? MONTHS[date[0] - 1] : null;
  }

  function showFormularyNotes(notes) {
    if (ListPresentation) ListPresentation.showListNotes(formularyNotes, formularySelect, notes);
  }

  function groupByKind(masses) {
    const held = new Map();
    (masses || []).forEach(mass => {
      const kind = mass.kind || 'other';
      if (!held.has(kind)) held.set(kind, []);
      held.get(kind).push(mass);
    });
    const keys = KIND_SEQUENCE.filter(kind => held.has(kind)).concat(
      Array.from(held.keys()).filter(kind => KIND_SEQUENCE.indexOf(kind) < 0)
    );
    return keys.map(kind => ({ kind, label: KIND_LABELS[kind] || T.titleCase(kind), masses: held.get(kind) }));
  }

  function missalRow(id) { return runtime.missals.find(row => row.id === id) || null; }
  function bibleRow(id) { return runtime.bibles.find(row => row.id === id) || null; }
  function groupRow(kind) { return runtime.groups.find(row => row.kind === kind) || null; }

  function editionName(id) {
    const row = missalRow(id);
    return T.missalLabel(row);
  }

  function formRow(mass, id) {
    return mass && id ? (mass.forms || []).find(row => row && row.id === id) || null : null;
  }

  function translationWitnessRow(structure, id) {
    return structure && id ? (structure.translations || []).find(
      row => row && (row.source_id || row.source || 'project-created') === id
    ) || null : null;
  }

  function rightsLabel(value) {
    return value ? T.titleCase(String(value).replace(/-/g, ' ')) : null;
  }

  /** Shared with Day, so both entrances state the same recension caveat. */
  function recensionContext(structure, mass) {
    return T.recensionContext(structure, mass, editionName);
  }

  function setSourceContext(parts) {
    const rows = (parts || []).filter(Boolean);
    sourceLine.textContent = rows.join(' · ');
    sourceLine.hidden = !rows.length;
  }

  function setModePresentation(mode) {
    const label = mode === 'missal' ? 'Missal' : (mode === 'compare' ? 'Compare' :
      (mode === 'study' ? 'Study' : 'Read'));
    const coverageDetails = coverageNotice.closest('.reader-coverage');
    if (coverageDetails && coverageDetails.dataset.coverageMode !== mode) {
      coverageDetails.open = false;
      coverageDetails.dataset.coverageMode = mode;
    }
    shellRoot.dataset.readerMode = mode;
    Study?.syncMode(mode);
    const context = shellRoot.querySelector('.reader-context');
    if (context) context.textContent = 'Propers · ' + label;
    const masthead = shellRoot.querySelector('.reader-place > span:nth-child(3)');
    if (masthead) masthead.textContent = label;
    const action = shellRoot.querySelector('[data-reader-action="mode"] .action-state');
    if (action) action.textContent = label;
    shellRoot.querySelectorAll('[data-mode]').forEach(function (button) {
      button.setAttribute('aria-checked', String(button.dataset.mode === mode));
    });
  }

  function explicitValues(key) {
    const params = new URLSearchParams(window.location.hash.replace(/^#/, ''));
    return params.getAll(key);
  }

  function explicitSemanticValue(name, errors) {
    const publicKey = PUBLIC_KEYS[name];
    const legacyKey = LEGACY_KEYS[name];
    const publicValues = explicitValues(publicKey);
    const legacyValues = explicitValues(legacyKey);
    if (publicValues.length > 1 || legacyValues.length > 1 ||
        (publicValues.length && legacyValues.length)) {
      errors.push({
        code: 'duplicate-explicit-key', path: publicKey,
        message: 'the public state and its retained legacy alias may not occur together or repeat'
      });
      return null;
    }
    const values = publicValues.length ? publicValues : legacyValues;
    if (values.length === 1 && !values[0]) {
      errors.push({
        code: 'invalid-explicit-value', path: publicKey,
        message: 'the explicit selection must be a stable nonempty code'
      });
      return null;
    }
    return values.length ? values[0] : null;
  }

  function safePreferences() {
    try {
      const storage = window.localStorage;
      const raw = storage.getItem(PREFERENCES_KEY) ||
        storage.getItem(LEGACY_PROPERS_PREFERENCES_KEY);
      if (!raw) return {};
      const held = JSON.parse(raw);
      if (!held || typeof held !== 'object' || Array.isArray(held)) return {};
      const remembered = {};
      ['missal', 'bible', 'orations'].forEach(function (key) {
        if (typeof held[key] === 'string' && held[key]) remembered[key] = held[key];
      });
      return remembered;
    } catch (_error) {
      // Storage is optional, including when merely accessing it is denied.
      return {};
    }
  }

  function savePreferences(state) {
    try {
      window.localStorage.setItem(PREFERENCES_KEY, JSON.stringify({
        missal: state.edition.id,
        bible: state.bible.id,
        orations: state.languages.orations
      }));
    } catch (_error) {
      // The canonical URL contains the complete selection without storage.
    }
  }

  function choosePreference(parsed, remembered, defaults, key, valid, errors) {
    if (Object.prototype.hasOwnProperty.call(parsed.recognized, key)) {
      const explicit = parsed.recognized[key];
      if (valid(explicit)) return explicit;
      errors.push({
        code: 'invalid-explicit-value', path: key,
        message: 'the explicit ' + key + ' is not held by the selected production data'
      });
      return null;
    }
    if (remembered[key] && valid(remembered[key])) return remembered[key];
    return defaults[key] && valid(defaults[key]) ? defaults[key] : null;
  }

  async function prepare(parsed, manifests, serial) {
    const errors = [];
    if ((parsed.duplicates || []).length) {
      parsed.duplicates.forEach(function (row) {
        errors.push({
          code: 'duplicate-explicit-key', path: row.key,
          message: 'a semantic URL key may not occur more than once'
        });
      });
    }
    const remembered = safePreferences();
    const defaults = {
      missal: manifests.properIndex.default,
      bible: Contract.defaultBibleId(runtime.bibles),
      orations: T.SOURCE_LANGUAGE
    };
    const missal = choosePreference(
      parsed, remembered, defaults, 'missal',
      function (id) { return runtime.missals.some(function (row) { return row.id === id; }); },
      errors
    );
    const bible = choosePreference(
      parsed, remembered, defaults, 'bible',
      function (id) { return runtime.bibles.some(function (row) { return row.id === id; }); },
      errors
    );
    if (errors.length || !missal || !bible) return { ok: false, errors: errors };

    const requestedMode = Object.hasOwn(parsed.recognized, 'mode') ? parsed.recognized.mode : 'read';
    const wantsOrdinary = requestedMode === 'missal' || parsed.present.includes('ordinary-lang') ||
      (parsed.variantKeys || []).some(k => parsed.present.includes(k));
    const loadsOrdinary = wantsOrdinary || missal === 'roman-1962';
    const ordEntry = loadsOrdinary && (manifests.ordinaryIndex.calendars || []).find(r => r.calendar === missal);
    const ordPath = !wantsOrdinary && ordEntry?.proper_rites_file || ordinaryPath(missal);
    const ordPending = ordEntry ? load(ordPath).then(v => ({ ok: true, value: v }), e => ({ ok: false, error: e })) : null;

    let structure;
    try {
      if (!ReadPayload && manifests.properIndexRaw.missals.some(function (row) { return row.reader_index; })) {
        await import('./reader-proper-payload.js');
        await import('./propers-read-payload.js');
        ReadPayload = window.TriptychPropersReadPayload;
        if (!ReadPayload) throw new Error('The Proper payload loader did not initialize');
      }
      structure = ReadPayload ? await ReadPayload.load({ parsed: parsed, calendar: missal,
        index: manifests.properIndexRaw, load: load, monolith: structurePath(missal) })
        : await load(structurePath(missal));
    } catch (error) {
      return { ok: false, errors: [{ code: 'candidate-load', path: 'missal', message: String(error.message || error) }] };
    }
    if (serial !== runtime.serial) return { superseded: true };
    if (!structure || structure.calendar !== missal || !(structure.masses || []).length) {
      return { ok: false, errors: [{ code: 'unsupported-edition', path: 'missal',
        message: 'the requested edition has no matching production Proper structure' }] };
    }
    let ordinary = null;
    if (loadsOrdinary) {
      if (!ordEntry) {
        return { ok: false, errors: [{ code: 'ordinary-missing', path: 'missal',
          message: 'the selected edition has no production Ordinary' }] };
      }
      const res = await ordPending;
      if (!res.ok) {
        return { ok: false, errors: [{ code: 'candidate-load', path: 'ordinary', message: String(res.error.message || res.error) }] };
      }
      ordinary = res.value;
      if (serial !== runtime.serial) return { superseded: true };
      if (!ordinary || ordinary.calendar !== missal) {
        return { ok: false, errors: [{ code: 'unsupported-edition', path: 'ordinary',
          message: 'the requested edition has no matching production Ordinary structure' }] };
      }
    }
    const languages = T.orationLanguagesOf(structure);
    if (bibleRow(bible).language === 'es' && languages.some(row => row.lang === 'es')) defaults.orations = 'es';
    const orations = choosePreference(
      parsed, remembered, defaults, 'orations',
      function (lang) { return languages.some(function (row) { return row.lang === lang; }); },
      errors
    );
    const groups = groupByKind(structure.masses || []);
    // A Mass key names one Mass in its missal; the type only files it.
    const filed = parsed.present.includes('mass') && !parsed.present.includes('type') &&
      groups.find(group => group.masses.some(row => row.key === parsed.recognized.mass));
    if (filed) {
      parsed.recognized.type = filed.kind;
      parsed.present.push('type');
    }
    const hasType = parsed.present.indexOf('type') >= 0;
    const hasMass = parsed.present.indexOf('mass') >= 0;
    const hasForm = parsed.present.indexOf('form') >= 0;
    const hasLocation = parsed.present.indexOf('location') >= 0;
    let preferredType = null;
    if (hasType) {
      preferredType = parsed.recognized.type;
      if (!groups.some(function (row) { return row.kind === preferredType; })) {
        errors.push({
          code: 'invalid-explicit-value', path: 'type',
          message: 'the explicit formulary type is not held by the selected missal'
        });
      }
    }
    if (hasMass && hasType && !errors.length) {
      const group = groups.find(function (row) { return row.kind === preferredType; });
      if (!group.masses.some(function (row) { return row.key === parsed.recognized.mass; })) {
        errors.push({
          code: 'invalid-explicit-value', path: 'mass',
          message: 'the explicit formulary is not held in the requested missal and type'
        });
      }
    }
    if (hasMass && !hasType) {
      errors.push({
        code: 'incomplete-explicit-identity', path: 'mass',
        message: 'the current Propers identity requires both type and mass'
      });
    }
    if (hasForm && (!hasMass || !hasType)) {
      errors.push({
        code: 'incomplete-explicit-identity', path: 'form',
        message: 'an explicit source-appointed form requires an exact formulary type and mass'
      });
    }
    if (hasLocation && (!hasMass || !hasType)) {
      errors.push({
        code: 'incomplete-explicit-identity', path: 'location',
        message: 'an explicit semantic location requires an exact formulary type and mass'
      });
    }
    if (errors.length || !orations) return { ok: false, errors: errors, structure: structure, groups: groups };
    return {
      ok: true, parsed: parsed, remembered: remembered, defaults: defaults,
      missal: missal, bible: bible, orations: orations, structure: structure,
      ordinary: ordinary,
      groups: groups, preferredType: preferredType,
      browse: !hasMass || !hasType
    };
  }

  function validationContext(prepared, manifests) {
    const structures = {};
    structures[prepared.missal] = prepared.structure;
    const ordinaries = {};
    if (prepared.ordinary) ordinaries[prepared.missal] = prepared.ordinary;
    return Adapters.validationContext({
      entrance: 'propers', bibles: manifests.bibles,
      properIndex: manifests.properIndex, ordinaryIndex: manifests.ordinaryIndex,
      structures: structures, ordinaries: ordinaries
    });
  }

  const browseState = Adapters.browseState;

  function normalizedState(prepared, context, errors) {
    const normalized = Contract.normalizeLegacy(prepared.parsed, {
      context: context,
      remembered: prepared.remembered,
      defaults: Object.assign({}, prepared.defaults,
        prepared.ordinary && prepared.parsed.recognized.mode === 'missal'
          ? { 'ordinary-lang': 'en' } : {})
    });
    if (!normalized.ok) return normalized;
    const cycle = explicitSemanticValue('cycle', errors);
    const alternative = explicitSemanticValue('alternative', errors);
    const witness = explicitSemanticValue('translationWitness', errors);
    if (cycle) normalized.state.cycle = cycle;
    if (alternative) normalized.state.alternative = { id: alternative };
    normalized.legacy.unknown = (normalized.legacy.unknown || []).filter(function (row) {
      return Object.keys(LEGACY_KEYS).every(function (name) {
        return row.key !== LEGACY_KEYS[name];
      });
    });
    const mass = (prepared.structure.masses || []).find(function (row) {
      return row.key === normalized.state.formulary.id;
    });
    const witnessState = formularyWitnessState(
      prepared.structure, mass, normalized.state.languages.orations, normalized.state
    );
    if (witness) {
      const held = witnessState.held.indexOf(witness) >= 0;
      if (!held || normalized.state.languages.orations === T.SOURCE_LANGUAGE) {
        errors.push({
          code: 'invalid-explicit-value', path: PUBLIC_KEYS.translationWitness,
          message: 'the explicit translation witness cannot faithfully supply this formulary and language'
        });
      } else {
        normalized.state.languages.translationWitness = witness;
      }
    } else if (witnessState.deterministic && normalized.state.comparison?.dimension !== 'oration-language') {
      // Language comparisons resolve each side's witnesses independently.
      // A sole English source cannot supply the Spanish side (or vice versa).
      normalized.state.languages.translationWitness = witnessState.deterministic;
    }
    const checked = Contract.validateReaderState(normalized.state);
    errors.push.apply(errors, checked.errors);
    if (errors.length) return { ok: false, errors: errors };
    return normalized;
  }

  function semanticProjection(result) {
    return window.TriptychSourceChoiceControls.projectSemanticResult(result);
  }

  function clearSelectionState(outcome) {
    runtime.normalized = null;
    runtime.result = null;
    runtime.mass = null;
    runtime.structure = null;
    runtime.ordinary = null;
    runtime.compareView = null;
    runtime.groups = [];
    runtime.preferredType = null;
    runtime.draftStructure = null;
    runtime.draftGroups = [];
    runtime.outcome = outcome;
    runtime.detailsLoaded = false;
    setSourceContext([]);
    window.propersReaderDebug.state = null;
    window.propersReaderDebug.semantic = null;
    window.propersReaderDebug.legacy = null;
    window.propersReaderDebug.outcome = outcome;
    setModePresentation('read');
  }

  function replaceReading(node) {
    place.beforeSwap();
    window.TriptychSourceChoiceControls.replaceReading(reading, node, runtime);
    reading.setAttribute('aria-busy', 'false');
    readerShell.setContents([]);
  }

  function renderFailure(errors, heading) {
    const load = (errors || []).find(row => row.code === 'candidate-load');
    // The Mass on screen outlasts a request that could not be loaded.
    if (load && place.keepAfterFailure(load)) return;
    clearSelectionState(load || heading ? 'failed' : 'invalid');
    resetBrowseSurface();
    detailsBody.replaceChildren(T.el('p', 'surface-note', 'Details load when this surface is opened.'));
    replaceReading(place.refusal({ errors, load, heading,
      explanation: 'The reader did not substitute another missal, type, formulary, Bible, language, cycle, alternative, or witness.' }));
    title.textContent = 'Selection unavailable';
    typeLine.textContent = '';
    metaLine.textContent = 'Propers · explicit state rejected';
    coverageNotice.hidden = true;
    document.title = 'Selection unavailable — Propers — Triptych';
    window.propersReaderDebug.error = (errors || []).map(function (row) {
      return { code: row.code || null, path: row.path || '', message: row.message || String(row) };
    });
    refreshDetailsAfterOutcome();
    // Browse stays a way out: it lists what the missal holds.
    if (!load && runtime.manifests && missalSelect.value) draftMissal(missalSelect.value);
  }

  function renderBrowseEntry() {
    const section = T.el('section', 'candidate-entry');
    if (properSearch) section.appendChild(properSearch.landing(runtime.normalized.state.edition.id));
    replaceReading(section);
    title.textContent = 'Choose a Mass';
    typeLine.textContent = 'Read any Mass of this missal by its name or season';
    const state = runtime.normalized.state;
    const missal = missalRow(state.edition.id);
    const bible = bibleRow(state.bible.id);
    metaLine.textContent = [
      missal && (missal.edition || missal.label), bible && bible.label,
      T.languageName(state.languages.orations) + ' orations'
    ].filter(Boolean).join(' · ');
    const recension = recensionContext(runtime.structure, null);
    setSourceContext(recension ? [
      recension.boundaryLabel && 'Historical boundary — stands before: ' + recension.boundaryLabel,
      recension.coverage && 'Recension coverage: ' + recension.coverage
    ] : []);
    coverageNotice.textContent = recension && recension.notice || '';
    coverageNotice.hidden = !(recension && recension.notice);
    document.title = 'Choose a Mass — Propers — Triptych';
  }

  function sourceIndex(event) {
    const hook = (event.sourceHooks || []).find(function (one) { return one.kind === 'proper-structure'; });
    const match = hook && /(\d{3})$/.exec(hook.id);
    return match ? Number(match[1]) - 1 : null;
  }

  function internalHash(updates, removals) {
    const params = new URLSearchParams(window.location.hash.replace(/^#/, ''));
    (removals || []).forEach(function (key) { params.delete(key); });
    Object.keys(updates || {}).forEach(function (key) {
      const value = updates[key];
      if (value === null || value === undefined || value === '') params.delete(key);
      else params.set(key, value);
    });
    const value = params.toString();
    return value ? '#' + value : '';
  }

  function eventLocation(location) {
    return location && location.kind === 'event' && location.id ? location.id : null;
  }

  function canonicalAddress(normalized) {
    return Contract.canonicalRoute('propers', window.location.pathname) +
      window.location.search + Contract.serializeLegacy(normalized);
  }

  function canonicalize(normalized, location, locationOverridesURL) {
    if (locationOverridesURL) {
      if (eventLocation(location)) {
        normalized.state.semanticLocation = { eventId: eventLocation(location) };
      } else {
        delete normalized.state.semanticLocation;
      }
    }
    const current = history.state && typeof history.state === 'object' ? history.state : {};
    const state = Object.assign({}, current, { propersReaderLocation: location || null });
    history.replaceState(state, '', canonicalAddress(normalized));
  }

  function focusCommittedResult(intent, location) {
    if (intent && ['ordinary-option', 'source-path-option'].indexOf(intent.kind) >= 0) {
      const fieldset = Array.from(reading.querySelectorAll('[data-option-group]')).find(
        function (node) { return node.dataset.optionGroup === intent.group; }
      );
      const input = fieldset && Array.from(fieldset.querySelectorAll('input[type="radio"]')).find(
        function (node) { return node.value === intent.option; }
      );
      if (input) {
        input.focus({ preventScroll: true });
        fieldset.scrollIntoView({ block: 'start', behavior: 'auto' });
      }
      return;
    }
    if ((intent === 'event' || intent && intent.kind === 'proper-choice-result') && eventLocation(location)) {
      const target = Array.from(reading.querySelectorAll('[data-semantic-event-id]')).find(
        function (row) { return row.dataset.semanticEventId === eventLocation(location); }
      );
      if (target) target.focus({ preventScroll: true });
      return;
    }
    if (intent === 'form-result') {
      const first = reading.querySelector('[data-semantic-event-id]');
      if (first) first.focus({ preventScroll: true });
      const serial = runtime.serial;
      requestAnimationFrame(function () {
        if (serial === runtime.serial) {
          readerShell.restoreSemanticLocation({ kind: 'top', id: null });
        }
      });
      return;
    }
    if (intent === 'title') title.focus();
    if (['mode', 'study'].includes(intent)) shellRoot.querySelector('[data-reader-action="' + intent + '"]').focus({ preventScroll: true });
  }

  function navigate(updates, removals) {
    removals = Shell.properChoiceRemovals(runtime.normalized && runtime.normalized.state, updates, removals);
    const navigation = arguments.length > 2 && arguments[2] || {};
    runtime.pendingPreferences = navigation.rememberPreferences === true;
    const currentLocation = readerShell.captureSemanticLocation();
    const currentState = history.state && typeof history.state === 'object' ? history.state : {};
    // An address whose Mass never appeared is not a place to come back to.
    const unseen = place.unseen() === true;
    if (!unseen) history.replaceState(
      Object.assign({}, currentState, { propersReaderLocation: currentLocation }),
      '', window.location.href
    );
    runtime.pendingLocation = Object.prototype.hasOwnProperty.call(navigation, 'location')
      ? navigation.location : currentLocation;
    runtime.pendingLocationSet = true;
    runtime.pendingAsked = Object.prototype.hasOwnProperty.call(navigation, 'location');
    runtime.pendingFocus = navigation.focus || null;
    const canonicalUpdates = Object.assign({}, updates || {}, {
      location: eventLocation(runtime.pendingLocation)
    });
    const canonicalHash = internalHash(canonicalUpdates, removals);
    history[unseen ? 'replaceState' : 'pushState']({ propersReaderLocation: runtime.pendingLocation }, '',
      Contract.canonicalRoute('propers', window.location.pathname) +
      window.location.search + canonicalHash);
    renderCandidate();
  }

  function materialCoverageMessage(result) {
    const events = (result && result.events) || [];
    if (events.some(function (event) {
      return event.kind === 'proper-choice' && event.selection &&
        event.selection.state === 'required';
    })) {
      return 'A source-appointed Proper choice is shown inline. Its alternatives remain separate, and no option was selected by order.';
    }
    if (events.some(function (event) { return event.kind === 'proper-choice'; })) {
      return 'A source-appointed Proper choice is shown inline with its explicit selection; the other alternatives are not cumulative.';
    }
    if (events.some(function (event) {
      return event.selected && event.selected.kind === 'cycle-alternatives';
    })) {
      return 'Several cycles remain valid. Each is preserved separately at its Proper until a cycle is chosen.';
    }
    if ((result.unresolvedChoices || []).length) {
      return 'A translation or authorized option remains unresolved. No witness or option was selected by order.';
    }
    const rows = result.coverage || [];
    if (rows.every(function (row) {
      return row.state === 'supported' && row.completeness === 'complete';
    })) return null;
    if (rows.some(function (row) { return row.state === 'unavailable'; })) {
      return 'Some Proper text is unavailable in the selected edition or language; available material remains identified.';
    }
    if (rows.some(function (row) { return row.state === 'unsupported'; })) {
      return 'Part of this formulary is outside the supported Read boundary.';
    }
    if (rows.some(function (row) { return row.completeness === 'partial'; })) {
      if (rows.some(function (row) {
        return (row.reasons || []).some(function (reason) {
          return reason && reason.kind === 'partial-recension';
        });
      })) {
        return 'Some Proper material has not been collated against the selected recension; available portions remain identified.';
      }
      return 'Some Proper text is not held in this repository; the available portions are shown.';
    }
    return rows.length ? 'This formulary has a material coverage limitation.' : null;
  }

  function coverageMessage(result, mass, structure, detail) {
    const recension = recensionContext(structure, mass);
    const report = T.summarizeCoverage(T.selectedCoverageUnits(result, structure));
    const languages = result.request && result.request.languages || {};
    const ordinary = result.request && result.request.requestedMode === 'missal' && runtime.ordinary
      ? (detail ? T.coverageSummaryText : T.coverageNoticeText)(
        T.summarizeCoverage(T.selectedOrdinaryCoverageUnits(result, runtime.ordinary)),
        languages.ordinary || 'en', languages.ordinaryWitness, 'Ordinary') : null;
    return [recension && recension.notice, materialCoverageMessage(result),
      (detail ? T.coverageSummaryText : T.coverageNoticeText)(report,
        languages.orations || 'la', languages.translationWitness), ordinary]
      .filter(Boolean).join(' ') || null;
  }

  function unresolvedFormChoice(result, mass) {
    const section = ProperEvents.renderFormChoice(result, mass);
    if (!section) return false;
    replaceReading(section);
    title.textContent = window.TriptychReaderPlace.displayName(mass.name || mass.key);
    typeLine.textContent = 'Source-appointed form required';
    metaLine.textContent = 'Propers · ' +
      (runtime.normalized.state.requestedMode === 'missal' ? 'Missal' : 'Read') +
      ' · choice unresolved';
    const recension = recensionContext(runtime.structure, mass);
    setSourceContext(recension ? [
      recension.boundaryLabel && 'Historical boundary — stands before: ' + recension.boundaryLabel,
      'Recension coverage: ' + recension.coverage,
      recension.textSource && 'Proper text source: ' + recension.textSource,
      recension.departureAct && 'Act-history station: ' + recension.departureAct
    ] : []);
    coverageNotice.textContent = [
      'No form was selected automatically.',
      recension && recension.notice
    ].filter(Boolean).join(' ');
    coverageNotice.hidden = false;
    document.title = (mass.name || mass.key) + ' — Choose a form — Triptych';
    return true;
  }

  function renderedSemanticInventory(contents, root) {
    const contentIds = (contents || []).map(function (row) { return row.id; });
    const domIds = Array.from(root.querySelectorAll('[data-semantic-event-id]')).map(
      function (node) { return node.dataset.semanticEventId; }
    );
    if (new Set(contentIds).size !== contentIds.length ||
        new Set(domIds).size !== domIds.length) {
      throw new Error('rendered semantic event identities must be globally unique');
    }
    if (contentIds.length !== domIds.length || contentIds.some(function (id, index) {
      return id !== domIds[index];
    })) {
      throw new Error('reader Contents must exactly match rendered semantic event order');
    }
    return domIds;
  }

  async function renderResult(result, mass, bible, serial, location) {
    const held = await T.fetchFragments(bible, T.citationsOf(mass), runtime.normalized.state, runtime.bibles);
    if (serial !== runtime.serial) return false;
    const fragment = document.createDocumentFragment();
    let contents = [];
    const uncompiled = T.massIsUncompiled(mass) ? T.uncompiledNote(mass) : null;
    const state = runtime.normalized.state;
    const missalMode = state.requestedMode === 'missal';
    const ordinaryEvents = (result.events || []).some(function (event) {
      return event.kind === 'ordinary-section' || event.kind === 'ordinary-element';
    });
    if (missalMode && ordinaryEvents) {
      const opening = T.riteOpeningLink(mass, result.resolved.form);
      if (opening) fragment.appendChild(opening);
      ProperEvents.renderMissal({
        fragment: fragment, contents: contents, result: result, mass: mass, bible: bible,
        fragments: held, state: state
      });
    } else {
      if (missalMode && !result.partialReading) {
        const frame = (result.coverage || []).find(function (row) {
          return row.scope === 'ordinary-frame:' + state.edition.id;
        });
        const basis = frame && (frame.reasons || []).find(function (row) {
          return row && row.basis && ['none', 'unavailable'].indexOf(row.applicability) >= 0;
        });
        if (!basis) throw new Error('Missal mode has no Ordinary events or source-defined frame boundary');
        fragment.appendChild(T.riteReadingNote(mass, result.resolved.form, basis));
      }
    (result.events || []).forEach(function (event, eventOrdinal) {
      if (event.kind === 'proper-choice') {
        const choice = renderProperChoiceEvent(
          event, mass, bible, held, runtime.normalized.state
        );
        choice.id = 'reader-event-' + String(eventOrdinal + 1).padStart(3, '0');
        choice.dataset.readerLocusMajor = 'Source alternatives';
        choice.dataset.readerLocusUnit = properChoiceLabel(event);
        fragment.appendChild(choice);
        contents.push({
          id: event.id,
          label: properChoiceLabel(event),
          element: choice
        });
        return;
      }
      if (event.kind !== 'proper') return;
      const index = sourceIndex(event);
      const proper = index === null ? null : (mass.propers || [])[index];
      if (!proper || T.isPlaceholder(proper)) return;
      const section = renderEvent(event, proper, bible, held, runtime.normalized.state);
      section.id = 'reader-event-' + String(index + 1).padStart(3, '0');
      section.dataset.readerLocusMajor = 'Propers';
      if (typedUnplacedSeat(event)) {
        section.dataset.readerLocusMajor = 'Exceptional source-order propers';
      }
      section.dataset.readerLocusUnit = T.massPartName(event.editionSlotLabel || proper.name || 'Proper', state.languages.orations);
      fragment.appendChild(section);
      contents.push({
        id: event.id,
        label: section.dataset.readerLocusUnit,
        element: section
      });
    });
    }
    window.TriptychSourceChoiceControls.attachPartialReading(T, fragment, contents, result, mass, editionName);
    const votiveChooser = window.TriptychSourceChoiceControls.votiveChantChooser({T: T, mass: mass,
      state: state, bible: bible, structure: runtime.structure, load: load, bibles: runtime.bibles});
    if (votiveChooser) fragment.appendChild(votiveChooser);
    const januaryChooser = window.TriptychSourceChoiceControls.januaryPrayerChooser({T: T, mass: mass, state: state});
    if (januaryChooser) fragment.prepend(januaryChooser);
    window.TriptychSourceChoiceControls.attachMemorialPrayers({T: T, root: fragment, mass: mass,
      structure: runtime.structure, state: state, bible: bible, fragments: held, load: load, bibles: runtime.bibles});
    Shell.attachSourcePathChoices({ T: T, root: fragment, result: result,
      state: state, navigate: navigate,
      adapt: function (request) {
        return Adapters.adaptPropers({ request: request, structure: runtime.structure,
          ordinary: runtime.ordinary });
      }
    });
    if (state.requestedMode === 'study') Study.attach({ result: result,
      fragment: fragment, contents: contents });
    const semanticIds = renderedSemanticInventory(contents, fragment);
    if (eventLocation(location) && semanticIds.indexOf(eventLocation(location)) < 0) {
      return { invalidLocation: true, semanticIds: semanticIds };
    }
    if (missalMode) {
      contents = window.TriptychReaderPlace.withLandmarks(contents, fragment, state.edition.id, state.languages.ordinary);
    }
    place.beforeSwap();
    window.TriptychSourceChoiceControls.replaceReading(reading, fragment, runtime);
    reading.setAttribute('aria-busy', 'false');
    readerShell.setContents(contents);

    setResultHeading(result, mass, bible, uncompiled);
    return { semanticIds: semanticIds };
  }

  function setResultHeading(result, mass, bible, uncompiled) {
    const state = runtime.normalized.state;
    const missal = missalRow(state.edition.id);
    const group = groupRow(state.formulary.type);
    const selectedForm = formRow(mass, result.resolved && result.resolved.form);
    const witnessId = state.languages.translationWitness || null;
    const witness = translationWitnessRow(runtime.structure, witnessId);
    const recension = recensionContext(runtime.structure, mass);
    title.textContent = window.TriptychReaderPlace.displayName(mass.name || mass.key);
    typeLine.textContent = group && group.label || T.titleCase(state.formulary.type);
    const cycle = Object.prototype.hasOwnProperty.call(state, 'cycle') ? T.cycleLabel(state.cycle) : null;
    metaLine.textContent = [
      missal && (missal.edition || missal.label),
      bible.label,
      T.languageName(state.languages.orations) + ' orations',
      state.requestedMode === 'missal' && state.languages.ordinary &&
        T.languageName(state.languages.ordinary) + ' Ordinary',
      selectedForm && 'Form: ' + window.TriptychSourceChoiceControls.dayFormLabel(selectedForm),
      cycle
    ].filter(Boolean).join(' · ');
    setSourceContext([
      witnessId && 'Translation witness: ' + (witness && witness.label || witnessId),
      witness && witness.rights && 'Rights: ' + rightsLabel(witness.rights),
      recension && recension.boundaryLabel &&
        'Historical boundary — stands before: ' + recension.boundaryLabel,
      recension && recension.coverage && 'Recension coverage: ' + recension.coverage,
      recension && recension.textSource && 'Proper text source: ' + recension.textSource,
      recension && recension.departure && 'Departure: ' + rightsLabel(recension.departure) +
        (recension.departureAct ? ' · Act-history station: ' + recension.departureAct : ''),
      recension && recension.additional.length && 'Also: ' + recension.additional.map(function (row) {
        return rightsLabel(row.kind) + (row.act ? ' · Act-history station: ' + row.act : '');
      }).join(', ')
    ]);
    const notice = result.partialReading ? null : coverageMessage(result, mass, runtime.structure);
    if (uncompiled) {
      coverageNotice.replaceChildren(...uncompiled.childNodes);
      if (notice) coverageNotice.appendChild(document.createTextNode(' ' + notice));
      coverageNotice.hidden = false;
    } else {
      coverageNotice.textContent = notice || '';
      coverageNotice.hidden = !notice;
    }
    document.title = [
      mass.name || mass.key,
      selectedForm && window.TriptychSourceChoiceControls.dayFormLabel(selectedForm),
      state.requestedMode === 'missal' ? 'Missal' :
        (state.requestedMode === 'study' ? 'Study' : 'Propers'), 'Triptych'
    ].filter(Boolean).join(' — ');
  }

  function placeholder(select, label) {
    const option = document.createElement('option');
    option.value = '';
    option.textContent = label;
    option.selected = true;
    select.insertBefore(option, select.firstChild);
  }

  function fillMissals(value) {
    T.fillSelect(missalSelect, runtime.missals.map(function (row) {
      return { value: row.id, label: row.label, title: T.missalLabel(row) };
    }));
    if (value) missalSelect.value = value;
  }

  function fillBibles(value) {
    T.fillBibleSelect(bibleSelect, runtime.bibles);
    if (value) bibleSelect.value = value;
  }

  function fillTypes(groups, value) {
    T.fillSelect(typeSelect, groups.map(function (row) {
      return { value: row.kind, label: row.label };
    }));
    if (value && groups.some(function (row) { return row.kind === value; })) typeSelect.value = value;
  }

  function fillFormularies(groups, kind, value) {
    const group = groups.find(function (row) { return row.kind === kind; });
    const masses = group ? group.masses : [];
    const language = orationsSelect.value || T.SOURCE_LANGUAGE;
    const notes = ListPresentation ? ListPresentation.listNotes(masses) : [];
    T.fillSelect(formularySelect, masses.map(function (mass) {
      const mark = ListPresentation ? ListPresentation.listMark(mass, notes) : '';
      return { value: mass.key,
        label: window.TriptychSourceChoiceControls.formularyOptionLabel(T, mass, language, mark),
        group: massGroup(mass) };
    }));
    showFormularyNotes(notes);
    placeholder(formularySelect, 'Choose a formulary…');
    if (value && masses.some(function (mass) { return mass.key === value; })) formularySelect.value = value;
  }

  function formularyWitnessState(structure, mass, language, state) {
    if (language === T.SOURCE_LANGUAGE || !mass) {
      return { deterministic: null, choices: [], held: [] };
    }
    let report = mass.coverage;
    const current = state || runtime.normalized && runtime.normalized.state;
    if (current && current.edition.id === structure.calendar && current.formulary && current.formulary.id === mass.key) {
      const languages = Object.assign({}, current.languages, { orations: language });
      delete languages.translationWitness;
      try {
        const request = Object.assign({}, current, { languages: languages });
        delete request.comparison;
        if (request.requestedMode === 'compare') request.requestedMode = 'read';
        const probe = Adapters.adaptPropersReading({ request: request, structure: structure, ordinary: runtime.ordinary });
        report = T.summarizeCoverage(T.selectedCoverageUnits(probe, structure));
      } catch (_error) {
        return { deterministic: null, choices: [], held: [] };
      }
    }
    const choices = T.coverageWitnesses(report, language);
    return {
      deterministic: choices.length === 1 ? choices[0].id : null,
      choices: choices.length > 1 ? choices : [],
      held: choices.flatMap(function (row) { return [row.id].concat(row.aliases || []); })
    };
  }

  function selectedBrowseMass(groups) {
    const group = (groups || []).find(function (row) { return row.kind === typeSelect.value; });
    return group && group.masses.find(function (mass) {
      return mass.key === formularySelect.value;
    }) || null;
  }

  function fillMassForms(mass, selected) {
    if (!massFormSelect) return;
    massFormSelect.replaceChildren();
    massFormField.hidden = true;
    const forms = mass && mass.forms || [];
    const state = runtime.normalized && runtime.normalized.state;
    if (runtime.outcome !== 'ready' || runtime.compareView ||
        state && state.requestedMode === 'compare' || forms.length < 2 ||
        !forms.some(function (row) { return row.id === selected; })) return;
    T.fillSelect(massFormSelect, forms.map(function (row) {
      return { value: row.id, label: window.TriptychSourceChoiceControls.dayFormLabel(row) };
    }));
    massFormSelect.value = selected;
    massFormField.hidden = false;
  }

  function fillOrations(structure, mass, language, witness, state) {
    const languages = T.orationLanguagesOf(structure);
    T.fillSelect(orationsSelect, languages.map(function (row) {
      return { value: row.lang,
        label: T.orationOptionLabel ? T.orationOptionLabel(row) : T.orationLanguageLabel(row),
        title: T.orationLanguageLabel(row) };
    }));
    orationsSelect.value = languages.some(function (row) { return row.lang === language; })
      ? language : T.SOURCE_LANGUAGE;
    witnessSelect.replaceChildren();
    witnessField.hidden = true;
    if (orationsSelect.value === T.SOURCE_LANGUAGE) return;

    const current = runtime.normalized && runtime.normalized.state;
    if (!state && current && massFormField?.hidden === false && current.form !== massFormSelect.value) {
      state = Object.assign({}, current, { form: massFormSelect.value });
      delete state.properChoices;
      delete state.alternative;
      delete state.cycle;
    }
    const witnessState = formularyWitnessState(structure, mass, orationsSelect.value, state);
    if (witnessState.choices.length > 1) {
      T.fillSelect(witnessSelect, witnessState.choices.map(function (row) {
        return { value: row.id, label: window.TriptychSourceChoiceControls.compactWitnessOptionLabel(row.label, row.id), title: row.label };
      }));
      placeholder(witnessSelect, 'Choose a translation witness…');
      const selectedWitness = witness && witnessState.choices.find(function (row) {
        return row.id === witness || (row.aliases || []).indexOf(witness) >= 0;
      });
      if (selectedWitness) witnessSelect.value = selectedWitness.id;
      witnessField.hidden = false;
    }
  }

  function setBrowseEnabled(enabled) {
    browseSelects.forEach(function (control) { control.disabled = !enabled; });
    ordinaryControls.setEnabled(enabled);
    browseForm.querySelector('.surface-apply').disabled = !enabled;
  }

  function resetBrowseSurface() {
    browseSelects.forEach(function (select) { select.replaceChildren(); });
    witnessField.hidden = true;
    if (massFormField) massFormField.hidden = true;
    ordinaryControls.reset();
    browseStatus.textContent = 'Choose an edition to begin a new formulary selection.';
    setBrowseEnabled(false);
    if (runtime.manifests) {
      const asked = new URLSearchParams(window.location.hash.replace(/^#/, '')).get('missal');
      fillMissals(missalRow(asked) ? asked : runtime.manifests.properIndex.default);
      fillBibles(Contract.defaultBibleId(runtime.bibles));
      missalSelect.disabled = false;
      bibleSelect.disabled = false;
    }
  }

  function populateBrowseSurface() {
    const state = runtime.normalized && runtime.normalized.state;
    if (!state || !runtime.structure) { resetBrowseSurface(); return; }
    const currentMass = state.formulary && state.formulary.id || null;
    const currentType = state.formulary && state.formulary.type || runtime.preferredType ||
      (runtime.groups[0] && runtime.groups[0].kind);
    fillMissals(state.edition.id);
    fillBibles(state.bible.id);
    fillTypes(runtime.groups, currentType);
    const mass = currentMass && (runtime.structure.masses || []).find(function (row) {
      return row.key === currentMass;
    });
    fillOrations(runtime.structure, mass, state.languages.orations,
      state.languages.translationWitness || null);
    fillFormularies(runtime.groups, typeSelect.value, currentMass);
    fillMassForms(mass, state.form);
    ordinaryControls.populate(state, runtime.ordinary, runtime);
    browseStatus.textContent = currentMass
      ? 'Changing missal or type revalidates the formulary.'
      : 'Choose a formulary to read; none is selected automatically.';
    setBrowseEnabled(true);
  }

  async function draftMissal(id) {
    if (properSearch) properSearch.clear();
    const serial = ++runtime.browseSerial;
    typeSelect.replaceChildren();
    formularySelect.replaceChildren();
    showFormularyNotes([]);
    fillMassForms(null, null);
    ordinaryControls.reset();
    orationsSelect.replaceChildren();
    witnessSelect.replaceChildren();
    witnessField.hidden = true;
    browseStatus.textContent = 'Loading formulary list…';
    setBrowseEnabled(false);
    missalSelect.disabled = false;
    let structure;
    try {
      structure = await load(structurePath(id));
    } catch (error) {
      if (serial !== runtime.browseSerial) return;
      browseStatus.textContent = 'Edition could not be loaded. Choose another missal.';
      setBrowseEnabled(false);
      missalSelect.disabled = false;
      return;
    }
    if (serial !== runtime.browseSerial) return;
    const groups = groupByKind(structure.masses || []);
    runtime.draftStructure = structure;
    runtime.draftGroups = groups;
    fillTypes(groups, groups[0] && groups[0].kind);
    fillFormularies(groups, typeSelect.value, null);
    fillOrations(structure, null, T.SOURCE_LANGUAGE, null);
    browseStatus.textContent = 'The prior formulary was cleared. Choose one held by this missal.';
    setBrowseEnabled(true);
  }

  function definitionList(rows) {
    return window.TriptychSourceChoiceControls.definitionList(T, rows);
  }

  function actStationLink(actId) {
    if (!actId) return null;
    const stationLink = T.el('a', null, actId);
    stationLink.href = '../history/?view=map&slice=roman-holy-week#station=' + encodeURIComponent(actId);
    return stationLink;
  }

  function editionTimelineHref(editionId) {
    if (editionId === 'roman-1962') return '../history/?view=timeline#tradition=roman-stages-pian&stage=roman-stages-1962-june';
    if (editionId === 'postconciliar') return '../history/?view=timeline#tradition=roman-stages-postconciliar&stage=roman-stages-2008';
    return '../history/?view=timeline';
  }

  function detailsLinkSection(heading, links) {
    const section = T.el('section', 'details-section');
    section.appendChild(T.el('h3', null, heading));
    const list = T.el('ul');
    links.forEach(link => {
      const item = T.el('li');
      const anchor = T.el('a', null, link.label);
      anchor.href = link.href;
      item.appendChild(anchor);
      list.appendChild(item);
    });
    section.appendChild(list);
    return section;
  }

  function cycleSummary(result, state) {
    if (Object.hasOwn(state, 'cycle')) return T.cycleLabel(state.cycle);
    const cycles = [];
    (result.events || []).forEach(event => {
      if (event.selected?.kind === 'cycle-alternatives') {
        event.selected.alternatives.forEach(row => {
          if (!cycles.includes(row.cycle)) cycles.push(row.cycle);
        });
      }
    });
    return cycles.length ? 'Choice unresolved: ' + cycles.map(T.cycleLabel).join(', ') : 'Not applicable';
  }

  function coverageSummary(result, mass, structure) {
    if (!result) return null;
    return coverageMessage(result, mass, structure, true) || 'Complete for the selected production state';
  }

  function populateDetails() {
    if (runtime.detailsLoaded) return;
    if (runtime.compareView) {
      Compare.populateDetails({ body: detailsBody, view: runtime.compareView });
      runtime.detailsLoaded = true;
      window.propersReaderDebug.detailsBuilds += 1;
      return;
    }
    detailsBody.replaceChildren();
    if (runtime.outcome === 'loading') {
      detailsBody.appendChild(T.el('p', 'surface-note',
        'The current selection is still loading. Details will follow the committed result.'));
      return;
    }
    const state = runtime.normalized?.state;
    if (!state) {
      detailsBody.appendChild(T.el('p', 'surface-note',
        'No validated selection is available for the current ' + runtime.outcome + ' outcome.'));
      runtime.detailsLoaded = true;
      window.propersReaderDebug.detailsBuilds += 1;
      return;
    }
    const missal = missalRow(state.edition.id);
    const bible = bibleRow(state.bible.id);
    const selectedForm = formRow(runtime.mass, runtime.result?.resolved?.form);
    const witnessId = state.languages.translationWitness || null;
    const witness = translationWitnessRow(runtime.structure, witnessId);
    const recension = recensionContext(runtime.structure, runtime.mass);
    const additionalDepartures = recension?.additional.map(row =>
      rightsLabel(row.kind) +
        (row.act ? ' · Act-history station: ' + row.act : '') +
        (row.basis ? ' — ' + row.basis : '')
    ).join(' | ');
    const selection = T.el('section', 'details-section');
    selection.appendChild(T.el('h3', null, 'Selection'));
    selection.appendChild(definitionList([
      ['Missal', T.missalLabel(missal)],
      ['Missal qualification', missal?.qualification],
      ['Formulary type', state.formulary && groupRow(state.formulary.type)?.label],
      ['Formulary', runtime.mass?.name || runtime.mass?.key],
      ['Form', selectedForm ? window.TriptychSourceChoiceControls.dayFormLabel(selectedForm) :
        ((runtime.mass?.forms || []).length > 1 ? 'Choice required' : null)],
      ['Bible', bible?.label || state.bible.id],
      ['Orations', T.languageName(state.languages.orations)],
      ['Translation witness', witnessId && (witness?.label || witnessId)],
      ['Translation rights', witness && rightsLabel(witness.rights)],
      ['Translation caution', witness?.caution],
      ['Cycle', runtime.result ? cycleSummary(runtime.result, state) : 'Not selected'],
      ['Historical boundary — stands before', recension?.boundaryLabel],
      ['Recension coverage', recension?.coverage],
      ['Proper recension basis', recension?.coverageBasis],
      ['Proper text source', recension?.textSource],
      ['Inheritance basis', recension?.inheritanceBasis],
      ['Departure', recension?.departure &&
        (rightsLabel(recension.departure) + (recension.departureBasis ? ' — ' + recension.departureBasis : ''))],
      ['Departure act-history station', recension && actStationLink(recension.departureAct)],
      ['Additional departures', additionalDepartures],
      ['Coverage', runtime.result
        ? coverageSummary(runtime.result, runtime.mass, runtime.structure)
        : (recension?.notice || 'No formulary selected')]
    ]));
    detailsBody.appendChild(selection);

    detailsBody.appendChild(detailsLinkSection('Related reader', [
      { label: 'Open the Day reader', href: 'day.html' }
    ]));
    detailsBody.appendChild(detailsLinkSection('Elsewhere in Triptych', [
      { label: 'The Story of Salvation', href: '../scripture/' },
      { label: 'Catena Commentary', href: '../catena/' },
      { label: 'How the Missal Changed', href: '../history/' },
      { label: 'This edition on the Missal Timeline', href: editionTimelineHref(state.edition.id) },
      { label: 'Every Document', href: '../texts/' },
      { label: 'The Source Library', href: '../sources/' },
      { label: 'The Code, Canon by Canon', href: '../law/' }
    ]));
    runtime.detailsLoaded = true;
    window.propersReaderDebug.detailsBuilds += 1;
  }

  function refreshDetailsAfterOutcome() {
    const resolved = runtime.result?.resolved;
    const links = T.missalWitnessLinks(runtime.mass, resolved?.form)
      .concat(T.ordinaryWitnessLinks(runtime.ordinary, runtime.result?.events));
    T.displayMissalWitnessLinks(shellRoot, links);
    window.TriptychSourceChoiceControls.syncPropers?.(T, runtime);
    runtime.detailsLoaded = false;
    place.refill(detailsBody, function () {
      detailsBody.replaceChildren(T.el('p', 'surface-note', 'Details load when this surface is opened.'));
      if (readerShell.openSurface() === 'details') populateDetails();
    });
  }

  const readerShell = Shell.create({
    root: shellRoot,
    reading: reading,
    beforeOpen: function (name) {
      if (name === 'details') populateDetails();
      if (name === 'browse') {
        populateBrowseSurface();
        if (!runtime.normalized && runtime.manifests && missalSelect.value) {
          draftMissal(missalSelect.value);
        }
      }
    },
    onClose: function (name) {
      if (name === 'browse') {
        runtime.browseSerial += 1;
        runtime.draftStructure = null;
        runtime.draftGroups = [];
      }
      if (name === 'mode') {
        const setup = document.getElementById('compare-setup');
        if (setup) setup.hidden = true;
      }
    }
  });

  properSearch = SearchController && SearchController.mount({ runtime: runtime, Contract: Contract,
    legacyKeys: LEGACY_KEYS, missalRow: missalRow, editionName: editionName,
    load: load, internalHash: internalHash, readerShell: readerShell,
    navigate: navigate });

  if (Compare) Compare.bindControls({ runtime: runtime, readerShell: readerShell, T: T,
    navigate: navigate, variantKeys: function () {
      return ((runtime.manifests && runtime.manifests.ordinaryIndex.calendars) || [])
        .flatMap(function (row) { return row.variants || []; });
    } });
  if (Study) Study.bindControls({ runtime: runtime, readerShell: readerShell,
    navigate: navigate, Compare: Compare, ProperEvents: ProperEvents });

  async function renderCandidate() {
    const serial = ++runtime.serial;
    const pendingPreferences = runtime.pendingPreferences;
    runtime.pendingPreferences = false;
    const pendingLocation = runtime.pendingLocation;
    const pendingLocationSet = runtime.pendingLocationSet;
    const pendingFocus = runtime.pendingFocus;
    runtime.pendingLocation = null;
    runtime.pendingLocationSet = false;
    runtime.pendingFocus = null;
    // Only a place chosen on purpose may refuse the reading or move the reader.
    const chosen = runtime.pendingAsked === true;
    const recalled = runtime.pendingRecalled === true;
    runtime.pendingAsked = false;
    runtime.pendingRecalled = false;
    runtime.browseSerial += 1;
    window.propersReaderReady = false;
    window.propersReaderDebug.ready = false;
    window.propersReaderDebug.error = null;
    // The Mass on screen stays there until its replacement is ready.
    if (!place.begin()) {
      if (readerShell.openSurface()) readerShell.close({ restoreFocus: false });
      clearSelectionState('loading');
      reading.setAttribute('aria-busy', 'true');
      reading.replaceChildren(T.el('p', 'placeholder', 'Loading the Mass…'));
      readerShell.setContents([]);
      title.textContent = 'Loading the Mass…';
      typeLine.textContent = '';
      metaLine.textContent = 'Propers · selection loading';
      document.title = 'Propers — Triptych';
      coverageNotice.textContent = '';
      coverageNotice.hidden = true;
      resetBrowseSurface();
      detailsBody.replaceChildren(T.el('p', 'surface-note', 'Details load when this surface is opened.'));
    }
    if (properSearch) properSearch.clear();
    window.propersReaderDebug.state = null;
    window.propersReaderDebug.semantic = null;
    window.propersReaderDebug.outcome = 'loading';
    function settle(location, linked) {
      return place.settle({ asked: chosen || recalled ? location : null, back: recalled,
        linked: linked || !chosen && eventLocation(location) ? location : null });
    }

    try {
      window.LiturgyReaderProperPayload?.warmPropers(load, window.location.hash);
      const manifests = await loadManifests();
      if (serial !== runtime.serial) return;
      const variantKeys = Array.from(new Set(
        ((manifests.ordinaryIndex && manifests.ordinaryIndex.calendars) || [])
          .flatMap(function (row) { return row.variants || []; })
      ));
      const parsed = place.withoutFragments(Contract.parseLegacy('propers', window.location.hash,
        { variantKeys: variantKeys }));
      const prepared = await prepare(parsed, manifests, serial);
      if (prepared.superseded || serial !== runtime.serial) return;
      if (!prepared.ok) {
        if (prepared.structure) {
          runtime.structure = prepared.structure;
          runtime.groups = prepared.groups || [];
        }
        renderFailure(prepared.errors);
        return;
      }
      runtime.structure = prepared.structure;
      runtime.ordinary = prepared.ordinary;
      runtime.groups = prepared.groups;
      runtime.preferredType = prepared.preferredType;
      const context = validationContext(prepared, manifests);
      const internalErrors = [];
      let normalized;
      if (prepared.browse) {
        ['cycle', 'alternative', 'translationWitness'].forEach(function (name) {
          if (explicitSemanticValue(name, internalErrors)) {
            internalErrors.push({
              code: 'invalid-explicit-value', path: PUBLIC_KEYS[name],
              message: 'this selection requires an explicit formulary'
            });
          }
        });
        if (internalErrors.length) {
          renderFailure(internalErrors);
          return;
        }
        normalized = browseState(prepared, context);
      } else {
        normalized = normalizedState(prepared, context, internalErrors);
      }
      if (!normalized.ok) {
        renderFailure(normalized.errors);
        return;
      }
      if (normalized.state.requestedMode === 'compare' && Compare) {
        const errors = Compare.preflight(parsed);
        if (errors.length) { renderFailure(errors); return; }
      }
      let location = pendingLocationSet ? pendingLocation : (normalized.state.semanticLocation && {
        kind: 'event', id: normalized.state.semanticLocation.eventId
      }) || null;
      await window.TriptychReaderOptionalRuntime?.forState(normalized.state);
      if (serial !== runtime.serial) return;
      runtime.result = null;
      runtime.mass = null;
      runtime.compareView = null;
      runtime.normalized = normalized;
      window.propersReaderDebug.state = normalized.state;
      window.propersReaderDebug.legacy = normalized.legacy;
      if ((Compare && Study ? ['read', 'missal', 'compare', 'study'] :
          ['read', 'missal']).indexOf(normalized.state.requestedMode) < 0) {
        if (eventLocation(location)) {
          renderFailure([{
            code: 'invalid-semantic-location', path: 'location',
            message: 'the requested mode has no rendered semantic event inventory for this location'
          }]);
          return;
        }
        canonicalize(normalized, location, pendingLocationSet);
        renderFailure([{
          code: 'unsupported-mode', path: 'mode',
          message: 'this Propers surface does not render the requested mode'
        }]);
        return;
      }
      if (prepared.browse) {
        canonicalize(normalized, location, pendingLocationSet);
        runtime.outcome = 'browse';
        window.propersReaderDebug.outcome = 'browse';
        setModePresentation(normalized.state.requestedMode);
        renderBrowseEntry();
        populateBrowseSurface();
        refreshDetailsAfterOutcome();
        settle(null);
        if (serial !== runtime.serial) return;
        return;
      }

      if (normalized.state.requestedMode === 'compare' && Compare) {
        let compared;
        setModePresentation('compare');
        place.beforeSwap();
        try {
          compared = await Compare.present({
            state: normalized.state, structure: prepared.structure, runtime: runtime,
            isCurrent: function () { return serial === runtime.serial; },
            location: location, reading: reading, readerShell: readerShell,
            title: title, typeLine: typeLine, metaLine: metaLine,
            coverageNotice: coverageNotice
          });
        } catch (error) {
          const msg = String(error.message || error);
          const unresolved = /unresolved/i.test(msg);
          renderFailure([{ code: 'unsupported-comparison', path: 'compare', message: msg }]);
          if (unresolved) {
            const box = reading.querySelector('.candidate-failure');
            if (box) {
              const h2 = box.querySelector('h2');
              if (h2) h2.textContent = 'Resolve choices before comparing';
              const actions = T.el('div', 'compare-recovery-actions');
              const back = T.el('button', 'candidate-choice-apply', 'Return to Read to resolve choices');
              back.type = 'button';
              back.addEventListener('click', function () {
                navigate({ mode: 'read' }, Compare?.URL_KEYS, { location: { kind: 'top', id: null }, focus: 'title' });
              });
              actions.appendChild(back);
              box.appendChild(actions);
            }
          }
          return;
        }
        if (!compared || serial !== runtime.serial) return;
        if (compared.invalidLocation) {
          renderFailure([{ code: 'invalid-semantic-location', path: 'location',
            message: 'the explicit Compare location is absent from these paired units' }]);
          return;
        }
        runtime.outcome = 'ready';
        window.propersReaderDebug.outcome = 'ready';
        window.propersReaderDebug.semantic = compared.semantic;
        canonicalize(normalized, location, pendingLocationSet);
        if (!settle(location) && location && !readerShell.restoreSemanticLocation(location)) {
          renderFailure([{ code: 'semantic-location-render', path: 'location',
            message: 'the Compare location could not be restored' }]);
          return;
        }
        focusCommittedResult(pendingFocus, location);
        refreshDetailsAfterOutcome();
        return;
      }

      let result;
      try {
        result = Adapters.adaptPropersReading({
          request: normalized.state,
          structure: prepared.structure,
          ordinary: prepared.ordinary
        });
      } catch (error) {
        renderFailure([{
          code: 'unsupported-selection', path: '', message: String(error.message || error)
        }]);
        return;
      }
      if (serial !== runtime.serial) return;
      const mass = (prepared.structure.masses || []).find(function (row) {
        return row.key === result.resolved.formulary;
      });
      if (!mass) throw new Error('the validated formulary is absent from production Proper data');
      runtime.result = result;
      runtime.mass = mass;
      const hasUnresolvedForm = (result.unresolvedChoices || []).some(function (row) {
        return row && typeof row.id === 'string' && row.id.indexOf('proper-form:') === 0;
      });
      if (hasUnresolvedForm || result.formularyGap) {
        if (eventLocation(location)) {
          renderFailure([{
            code: 'invalid-semantic-location', path: 'location',
            message: 'the explicit location is absent from this unresolved formulary'
          }]);
          return;
        }
        canonicalize(normalized, location, pendingLocationSet);
        setModePresentation(normalized.state.requestedMode);
        if (result.formularyGap) {
          const section = window.TriptychSourceChoiceControls.formularyGapSection(T, result, mass, 'formulary-gap');
          replaceReading(section);
          setResultHeading(result, mass, bibleRow(normalized.state.bible.id), null);
        } else if (!unresolvedFormChoice(result, mass)) {
          throw new Error('the unresolved form choice could not be presented');
        }
        runtime.outcome = 'unresolved';
        window.propersReaderDebug.outcome = 'unresolved';
        window.propersReaderDebug.semantic = semanticProjection(result);
        populateBrowseSurface();
        refreshDetailsAfterOutcome();
        settle(location);
        if (pendingPreferences) savePreferences(normalized.state);
        return;
      }
      runtime.outcome = 'ready';
      window.propersReaderDebug.outcome = 'ready';
      const rendered = await renderResult(
        result, mass, bibleRow(normalized.state.bible.id), serial,
        pendingLocationSet && !chosen ? null : location
      );
      if (!rendered || serial !== runtime.serial) return;
      setModePresentation(normalized.state.requestedMode);
      window.propersReaderDebug.semantic = semanticProjection(result);
      if (rendered.invalidLocation) {
        renderFailure([{
          code: 'invalid-semantic-location', path: 'location',
          message: 'the explicit location is not present in the rendered semantic event inventory'
        }]);
        return;
      }
      if (eventLocation(location) && rendered.semanticIds.indexOf(eventLocation(location)) < 0) location = null;
      canonicalize(normalized, location, pendingLocationSet);
      refreshDetailsAfterOutcome();
      if (!settle(location) && location && !readerShell.restoreSemanticLocation(location)) {
        renderFailure([{
          code: 'semantic-location-render', path: 'location',
          message: 'the validated semantic location could not be restored in the rendered document'
        }], 'The Propers reader could not restore this semantic location');
        return;
      }
      focusCommittedResult(pendingFocus, location);
      if (pendingPreferences) savePreferences(normalized.state);
    } catch (error) {
      if (serial !== runtime.serial) return;
      renderFailure([{
        code: 'candidate-load', path: '', message: String(error.message || error)
      }], 'The Propers reader could not load this selection');
    } finally {
      if (serial === runtime.serial) {
        window.propersReaderDebug.renders += 1;
        window.propersReaderDebug.ready = true;
        window.propersReaderReady = true;
      }
    }
  }

  missalSelect.addEventListener('change', function () { draftMissal(missalSelect.value); });
  typeSelect.addEventListener('change', function () {
    const available = runtime.draftStructure && runtime.draftStructure.calendar === missalSelect.value
      ? runtime.draftGroups : runtime.groups;
    fillFormularies(available, typeSelect.value, null);
    fillMassForms(null, null);
    const structure = runtime.draftStructure && runtime.draftStructure.calendar === missalSelect.value
      ? runtime.draftStructure : runtime.structure;
    if (structure) fillOrations(structure, null, orationsSelect.value, null);
    browseStatus.textContent = 'Choose a formulary of this type; none was selected automatically.';
  });
  formularySelect.addEventListener('change', () => {
    const draft = runtime.draftStructure?.calendar === missalSelect.value;
    const structure = draft ? runtime.draftStructure : runtime.structure;
    const groups = draft ? runtime.draftGroups : runtime.groups;
    if (structure) {
      const mass = selectedBrowseMass(groups);
      fillMassForms(mass, browseKeepsCurrentFormulary() && runtime.normalized?.state?.form);
      fillOrations(structure, mass, orationsSelect.value, null);
    }
  });
  massFormSelect?.addEventListener('change', () => {
    const current = runtime.normalized?.state;
    if (!current || !browseKeepsCurrentFormulary() || massFormField.hidden) return;
    const draft = { ...current, form: massFormSelect.value };
    delete draft.properChoices;
    delete draft.alternative;
    delete draft.cycle;
    fillOrations(runtime.structure, runtime.mass, orationsSelect.value, null, draft);
  });
  orationsSelect.addEventListener('change', () => {
    const draft = runtime.draftStructure?.calendar === missalSelect.value;
    const structure = draft ? runtime.draftStructure
      : (runtime.structure?.calendar === missalSelect.value ? runtime.structure : null);
    const groups = draft ? runtime.draftGroups : runtime.groups;
    if (structure) {
      fillFormularies(groups, typeSelect.value, formularySelect.value);
      fillOrations(structure, selectedBrowseMass(groups), orationsSelect.value, null);
    }
  });

  function browseKeepsCurrentFormulary() {
    const state = runtime.normalized?.state;
    return Boolean(state?.formulary && state.edition.id === missalSelect.value &&
      state.formulary.type === typeSelect.value && state.formulary.id === formularySelect.value);
  }

  browseForm.addEventListener('submit', event => {
    event.preventDefault();
    if (!formularySelect.value) {
      browseStatus.textContent = 'Choose a formulary before applying this selection.';
      formularySelect.focus();
      return;
    }
    if (!witnessField.hidden && !witnessSelect.value) {
      browseStatus.textContent = 'Choose the translation witness, or choose the missal’s original oration language.';
      witnessSelect.focus();
      return;
    }
    const updates = {
      missal: missalSelect.value, type: typeSelect.value, mass: formularySelect.value,
      bible: bibleSelect.value, orations: orationsSelect.value
    };
    const current = runtime.normalized?.state;
    const formChanged = massFormField?.hidden === false && current && massFormSelect.value !== current.form;
    if (massFormField?.hidden === false) updates.form = massFormSelect.value;
    updates[PUBLIC_KEYS.translationWitness] = witnessField.hidden ? null : witnessSelect.value;
    const sameEdition = Boolean(current && current.edition.id === missalSelect.value);
    ordinaryControls.collectUpdates(updates, runtime.ordinary, sameEdition);
    const removals = ['location', LEGACY_KEYS.cycle, LEGACY_KEYS.alternative, LEGACY_KEYS.translationWitness];
    if (!browseKeepsCurrentFormulary()) removals.push('form', PUBLIC_KEYS.cycle, PUBLIC_KEYS.alternative);
    else if (formChanged) removals.push(PUBLIC_KEYS.cycle, PUBLIC_KEYS.alternative);
    if (!sameEdition) {
      removals.push('ordinary-lang');
      (runtime.manifests?.ordinaryIndex?.calendars || []).forEach(row => {
        (row.variants || []).forEach(key => { removals.push(key); });
      });
    }
    readerShell.close({ restoreFocus: false });
    navigate(updates, removals, {
      location: formChanged ? { kind: 'top', id: null } : null,
      focus: formChanged ? 'form-result' : 'title', rememberPreferences: true
    });
  });

  contentsList.addEventListener('click', event => {
    const button = event.target.closest('[data-reader-location]');
    if (!button || !contentsList.contains(button) || !runtime.normalized || runtime.outcome !== 'ready' || place.isBusy()) return;
    canonicalize(runtime.normalized, { kind: 'event', id: button.dataset.readerLocation }, true);
  });

  document.querySelector('[data-mode="read"]').addEventListener('click', () => {
    const current = runtime.normalized?.state;
    if (!current || current.requestedMode === 'read') { readerShell.close(); return; }
    const captured = readerShell.captureSemanticLocation();
    const location = current.requestedMode === 'compare'
      ? Compare.fromCompareLocation(captured, runtime.result)
      : ProperEvents.nearestProperLocation(captured, runtime.result);
    readerShell.close({ restoreFocus: false });
    navigate({ mode: 'read' }, Compare?.URL_KEYS, { location, focus: 'mode' });
  });

  document.querySelector('[data-mode="missal"]')?.addEventListener('click', () => {
    const current = runtime.normalized?.state;
    if (!current || current.requestedMode === 'missal') { readerShell.close(); return; }
    const captured = readerShell.captureSemanticLocation();
    const location = current.requestedMode === 'compare'
      ? Compare.fromCompareLocation(captured, runtime.result) : captured;
    readerShell.close({ restoreFocus: false });
    navigate({ mode: 'missal' }, Compare?.URL_KEYS, { location, focus: 'mode' });
  });

  let historyQueued = false;
  let poppedURL = null;
  function historyRender(event) {
    if (!place || place.ignoresAddress()) return;
    // One address change fires both events; popstate, which carries the place, has it.
    if (event.type === 'popstate') poppedURL = window.location.href;
    else if (event.newURL === poppedURL) { poppedURL = null; return; }
    const explicitLocation = new URLSearchParams(window.location.hash.replace(/^#/, '')).has('location');
    if (event?.type === 'popstate' && !explicitLocation && event.state && Object.hasOwn(event.state, 'propersReaderLocation')) {
      runtime.pendingLocation = event.state.propersReaderLocation || null;
      runtime.pendingLocationSet = true;
      runtime.pendingRecalled = true;
    } else if (!historyQueued) {
      runtime.pendingLocation = null;
      runtime.pendingLocationSet = false;
    }
    if (historyQueued) return;
    historyQueued = true;
    queueMicrotask(() => { historyQueued = false; renderCandidate(); });
  }
  window.addEventListener('popstate', historyRender);
  window.addEventListener('hashchange', historyRender);

  T.setInlineNotice(
    'No data root could be reached at "' + T.dataRoot + '", so the Propers reader has nothing to render.'
  );
  function start() {
    if (!window.TriptychReaderPlace) { moduleFailure(); return; }
    place = window.TriptychReaderPlace.create({
      T, Contract, entrance: 'propers', shell: readerShell, shellRoot, reading, runtime,
      debug: window.propersReaderDebug, render: renderCandidate, homeLabel: 'Choose a Mass with my settings',
      extraKeys: Object.values(LEGACY_KEYS),
      variantKeys: () => Array.from(new Set((runtime.manifests?.ordinaryIndex?.calendars || [])
        .flatMap(row => row.variants || []))),
      title: () => title.textContent,
      announcement: () => [title.textContent, typeLine.textContent,
        shellRoot.querySelector('.reader-context')?.textContent].filter(Boolean).join('. ') + '.',
      describe: hash => {
        const key = new URLSearchParams(hash.replace(/^#/, '')).get('mass');
        return key && (runtime.structure?.masses || []).find(row => row.key === key)?.name || '';
      },
      sync: populateBrowseSurface
    });
    renderCandidate();
  }
  // Retained pages predate this module's script line.
  if (window.TriptychReaderPlace) start();
  else import('./reader-place.js').then(start, start);
}());
