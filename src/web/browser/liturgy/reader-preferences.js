/* Saved reading setup for the Day and Propers readers. No DOM, no rendering.
 *
 * One record in this browser holds the choices a reader has made: missal,
 * Bible, prayer language, Read or Missal, Ordinary language, Latin beside the
 * translation, rubrics, "Why this Mass", source notes, the sprinkling, the
 * prayers after Low Mass, the day this reader's place keeps three feasts, and
 * what opens on an optional memorial. The contract in
 * reader-state.js decides how a saved value yields to an explicit address.
 *
 * A change is saved when the reader makes it, one key at a time, and only the
 * keys that differ from what is on the page. Opening a link therefore saves
 * nothing, and changing one thing on someone's link saves that one thing.
 */
'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else root.TriptychReaderPreferences = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  const KEY = 'triptych:liturgy:preferences:v1';
  const LEGACY_KEY = 'triptych:liturgy:propers';
  const SOURCE_LANGUAGE = 'la';
  const LATIN_BIBLE = 'clementine-vulgate';
  const DEFAULT_TRANSLATION = 'en';
  const DEFAULT_BIBLES = Object.freeze({ en: 'douay-rheims', es: 'torres-amat' });

  function code(value) { return typeof value === 'string' && /^[a-z0-9][a-z0-9._-]{0,127}$/i.test(value); }
  function oneOf(values) { return function (value) { return values.indexOf(value) >= 0; }; }
  const binary = oneOf(['0', '1']);
  // The calendar's own value stands first.
  const OBSERVANCES = Object.freeze({
    epiphany: ['january-6', 'sunday'], ascension: ['thursday', 'sunday'],
    'corpus-christi': ['thursday', 'sunday'], memorials: ['weekday', 'memorial', 'ask']
  });
  // All but the last two are URL keys. Those are the translation to return to
  // from an all-Latin page; no address carries them.
  const FIELDS = Object.freeze({
    missal: code, bible: code, orations: code,
    mode: oneOf(['read', 'missal']), 'ordinary-lang': code,
    'text-display': oneOf(['selected', 'latin-and-selected']), 'scripture-companion': code,
    rubrics: binary, why: binary, 'source-notes': binary,
    sprinkling: binary, 'low-mass-prayers': binary,
    epiphany: oneOf(OBSERVANCES.epiphany), ascension: oneOf(OBSERVANCES.ascension),
    'corpus-christi': oneOf(OBSERVANCES['corpus-christi']), memorials: oneOf(OBSERVANCES.memorials),
    'translation-language': code, 'translation-bible': code
  });
  const URL_FIELDS = Object.freeze(Object.keys(FIELDS).slice(0, -2));

  function clean(value) {
    const held = {};
    if (!value || typeof value !== 'object' || Array.isArray(value)) return held;
    Object.keys(FIELDS).forEach(function (key) {
      if (FIELDS[key](value[key])) held[key] = value[key];
    });
    return held;
  }

  function read(window) {
    try {
      const storage = window.localStorage;
      const raw = storage.getItem(KEY) || storage.getItem(LEGACY_KEY);
      return raw ? clean(JSON.parse(raw)) : {};
    } catch (_error) {
      // Storage is optional, including when merely accessing it is denied.
      return {};
    }
  }

  /** Merge named choices. A null forgets one; an invalid value is ignored. */
  function remember(window, patch) {
    const held = read(window);
    let changed = false;
    Object.keys(patch || {}).forEach(function (key) {
      if (!FIELDS[key]) return;
      const value = patch[key];
      if (value === null) {
        changed = changed || Object.prototype.hasOwnProperty.call(held, key);
        delete held[key];
      } else if (FIELDS[key](value) && held[key] !== value) {
        held[key] = value;
        changed = true;
      }
    });
    try {
      // A choice made over the former record moves it here.
      if (!changed && (window.localStorage.getItem(KEY) || !Object.keys(held).length)) return true;
      window.localStorage.setItem(KEY, JSON.stringify(held));
      return true;
    } catch (_error) {
      // The address still carries the complete selection without storage.
      return false;
    }
  }

  // Read before a controller completes the address: did the reader come with a missal?
  const cameWithMissal = typeof window === 'object' && Boolean(window.location) &&
    new URLSearchParams(window.location.hash.replace(/^#/, '')).has('missal');

  /**
   * What a reader on a first visit has not been asked: nothing in this browser
   * says which missal or which languages, and the address named no missal.
   */
  function unasked(window) {
    const held = read(window);
    if (cameWithMissal) return { missal: false, languages: false };
    return { missal: !held.missal, languages: !held.orations && !held.bible };
  }

  function forget(window) {
    try {
      window.localStorage.removeItem(KEY);
      window.localStorage.removeItem(LEGACY_KEY);
      return true;
    } catch (_error) { return false; }
  }

  /** The three choices the controllers resolve before any structure loads. */
  function selection(window) {
    const held = read(window);
    const chosen = {};
    ['missal', 'bible', 'orations'].forEach(function (key) {
      if (held[key]) chosen[key] = held[key];
    });
    return chosen;
  }

  /** Every presentation value of a committed state, in address vocabulary. */
  function presentation(state) {
    if (!state) return {};
    const apparatus = state.apparatus || {};
    return {
      missal: state.edition && state.edition.id || null,
      bible: state.bible && state.bible.id || null,
      orations: state.languages && state.languages.orations || null,
      mode: state.requestedMode || 'read',
      'ordinary-lang': state.languages && state.languages.ordinary || null,
      'text-display': state.textDisplay || 'selected',
      'scripture-companion': state.scriptureCompanion && state.scriptureCompanion.id || null,
      rubrics: apparatus.rubrics === false ? '0' : '1',
      why: apparatus.why ? '1' : '0',
      'source-notes': apparatus.sourceNotes ? '1' : '0',
      sprinkling: apparatus.sprinkling ? '1' : '0',
      'low-mass-prayers': apparatus.lowMassPrayers ? '1' : '0'
    };
  }

  /**
   * Save what one navigation asks for and the page does not already show. With
   * no committed state, the page shows whatever its address says.
   */
  function rememberChange(window, updates, state) {
    let shown = presentation(state);
    if (!state) {
      const params = new URLSearchParams(String(window.location.hash || '').replace(/^#/, ''));
      URL_FIELDS.forEach(function (key) { if (params.has(key)) shown[key] = params.get(key); });
    }
    const patch = {};
    URL_FIELDS.forEach(function (key) {
      if (!Object.prototype.hasOwnProperty.call(updates || {}, key)) return;
      const value = updates[key];
      const absent = value === null || value === undefined || value === '';
      if (absent) {
        // Only these two are switched off by leaving the address.
        if (key === 'scripture-companion' && shown[key]) patch[key] = null;
        if (key === 'text-display' && shown[key] === 'latin-and-selected') patch[key] = 'selected';
      } else if (String(value) !== shown[key]) patch[key] = String(value);
    });
    return Object.keys(patch).length ? remember(window, patch) : true;
  }

  // --- One language control over the separate address keys ------------------

  function bibleLanguage(bibles, id) {
    const row = (bibles || []).find(function (one) { return one.id === id; });
    return row ? row.language : (id === LATIN_BIBLE ? SOURCE_LANGUAGE : null);
  }

  /** The translation this reader reads: the page's own, or the one last left. */
  function translationLanguage(state, bibles, saved) {
    const shown = presentation(state);
    if (shown.orations && shown.orations !== SOURCE_LANGUAGE) return shown.orations;
    const bible = bibleLanguage(bibles, shown.bible);
    if (bible && bible !== SOURCE_LANGUAGE) return bible;
    return saved && saved['translation-language'] || DEFAULT_TRANSLATION;
  }

  /** 'translation', 'latin', 'both', or 'mixed' when the parts disagree. */
  function languageChoice(state, bibles) {
    if (!state) return 'mixed';
    const shown = presentation(state);
    const bible = bibleLanguage(bibles, shown.bible);
    const ordinary = state.options && state.options.ordinary ? shown['ordinary-lang'] : null;
    if (shown.orations === SOURCE_LANGUAGE) {
      return bible === SOURCE_LANGUAGE && (!ordinary || ordinary === SOURCE_LANGUAGE) ? 'latin' : 'mixed';
    }
    if (bible !== shown.orations || (ordinary && ordinary !== shown.orations)) return 'mixed';
    const prayers = shown['text-display'] === 'latin-and-selected';
    const scripture = Boolean(shown['scripture-companion']);
    return prayers && scripture ? 'both' : (!prayers && !scripture ? 'translation' : 'mixed');
  }

  /**
   * The address updates and saved values for one choice. `languages` lists the
   * prayer languages the edition holds, when known: a translation it lacks
   * falls back to English rather than to an address the reader must reject.
   */
  function languageUpdates(choice, input) {
    const state = input.state;
    const saved = input.saved || {};
    const bibles = input.bibles || [];
    const shown = presentation(state);
    let language = input.language || translationLanguage(state, bibles, saved);
    if (input.languages && input.languages.length && input.languages.indexOf(language) < 0) {
      language = DEFAULT_TRANSLATION;
    }
    const held = function (id) { return bibles.some(function (row) { return row.id === id; }); };
    const inLanguage = function (id) { return bibleLanguage(bibles, id) === language; };
    const current = shown.bible && inLanguage(shown.bible) ? shown.bible : null;
    const first = bibles.find(function (row) { return row.language === language; });
    const translated = current ||
      [saved['translation-bible'], DEFAULT_BIBLES[language]].find(function (id) {
        return id && held(id) && inLanguage(id);
      }) || first && first.id || shown.bible;
    const latin = choice === 'latin';
    const both = choice === 'both';
    const spoken = latin ? SOURCE_LANGUAGE : language;
    const updates = {
      orations: spoken,
      bible: latin && held(LATIN_BIBLE) ? LATIN_BIBLE : translated,
      'text-display': both ? 'latin-and-selected' : null,
      'scripture-companion': both && held(LATIN_BIBLE) ? LATIN_BIBLE : null
    };
    // Read holds no Ordinary. Its address changes only if it already names one.
    if (shown['ordinary-lang'] || (state && state.options && state.options.ordinary)) {
      updates['ordinary-lang'] = spoken;
    }
    const removals = updates.orations !== shown.orations ? ['translation-witness'] : [];
    return {
      updates: updates, removals: removals,
      saved: {
        orations: updates.orations, bible: updates.bible, 'ordinary-lang': spoken,
        'text-display': both ? 'latin-and-selected' : 'selected',
        'scripture-companion': updates['scripture-companion'],
        'translation-language': language, 'translation-bible': translated
      }
    };
  }

  /**
   * This page's address with some keys changed. `place` is a semantic location
   * to name; null leaves whatever the address already says.
   */
  function addressWith(location, updates, removals, place) {
    const url = new URL(location.href);
    const params = new URLSearchParams(url.hash.slice(1));
    (removals || []).forEach(function (key) { params.delete(key); });
    Object.keys(updates || {}).forEach(function (key) {
      const value = updates[key];
      if (value === null || value === undefined || value === '') params.delete(key);
      else params.set(key, value);
    });
    if (place && place.kind === 'event') params.set('location', place.id);
    else if (place) params.delete('location');
    url.hash = params.toString();
    return url.href;
  }

  // --- One builder for every link between the two entrances ----------------

  const TARGETS = Object.freeze({ day: 'day.html', propers: 'index.html' });

  /**
   * A link to the other entrance, or to today, with the reader's whole setup.
   * `identity` names what to open there and is never overridden. Compare is a
   * pairing of one entrance's own, so it crosses as the last reading mode.
   */
  function linkTo(target, input) {
    if (!TARGETS[target]) throw new Error('unknown reader entrance');
    const held = input || {};
    const saved = held.saved || {};
    const state = held.state;
    const identity = held.identity || {};
    const shown = state ? presentation(state) : saved;
    const params = new URLSearchParams();
    const put = function (key, value) {
      if (value !== null && value !== undefined && value !== '' && !params.has(key)) params.set(key, value);
    };
    Object.keys(identity).forEach(function (key) { put(key, identity[key]); });
    put('missal', shown.missal);
    put('bible', shown.bible);
    put('orations', shown.orations);
    const exact = target === 'day' ? !held.setupOnly : Boolean(identity.mass);
    let mode = shown.mode || 'read';
    if (mode === 'compare' || (mode === 'study' && !exact)) mode = saved.mode || 'read';
    put('mode', mode);
    if (mode === 'missal') put('ordinary-lang', shown['ordinary-lang'] || saved['ordinary-lang']);
    if (shown['text-display'] === 'latin-and-selected') put('text-display', shown['text-display']);
    put('scripture-companion', shown['scripture-companion']);
    if (shown.rubrics === '0') put('rubrics', '0');
    // Propers has no calendar account to open and no date for the parts that only
    // some Masses have; the saved choices return on Day.
    if (target === 'day') ['why', 'sprinkling', 'low-mass-prayers'].forEach(function (key) {
      if (shown[key] === '1') put(key, '1');
    });
    if (shown['source-notes'] === '1') put('source-notes', '1');
    // The date is not yet known, so each is named; a day drops what it does not turn on.
    (held.observances || []).forEach(function (key) {
      put(key, saved[key] || OBSERVANCES[key][0]);
    });
    // Ordinary options belong to one edition and, in Propers, to one formulary.
    const options = state && state.options && state.options.legitimate || {};
    if (exact && mode === 'missal' && params.get('missal') === shown.missal) {
      Object.keys(options).sort().forEach(function (key) { put(key, options[key]); });
    }
    return TARGETS[target] + (held.search || '') + '#' + params.toString();
  }

  /**
   * Today, with this setup. It names no date, Mass, form, or place.
   * `observances` are those the missal on the page leaves open, where known.
   */
  function todayLink(window, state, observances) {
    const relative = linkTo('day', { state: state, saved: read(window), search: window.location.search || '',
      setupOnly: true, observances: observances || Object.keys(OBSERVANCES) });
    return new URL(relative, window.location.href).href;
  }

  /**
   * Give existing links to the other entrance the current setup. The caller's
   * href keeps its own identity; its setup is completed, never contradicted.
   */
  function carrySetup(container, window, state) {
    Array.from(container.querySelectorAll('a[href]')).forEach(function (anchor) {
      const found = /^(day|index)\.html(?:#(.*))?$/.exec(anchor.getAttribute('href') || '');
      if (!found) return;
      const identity = {};
      new URLSearchParams(found[2] || '').forEach(function (value, key) { identity[key] = value; });
      anchor.setAttribute('href', linkTo(found[1] === 'day' ? 'day' : 'propers', {
        state: state, saved: read(window), search: window.location.search || '', identity: identity
      }));
    });
    return container;
  }

  return Object.freeze({ KEY: KEY, LEGACY_KEY: LEGACY_KEY, FIELDS: Object.freeze(Object.keys(FIELDS)),
    LATIN_BIBLE: LATIN_BIBLE, read: read, unasked: unasked, remember: remember, forget: forget, selection: selection,
    presentation: presentation, rememberChange: rememberChange, bibleLanguage: bibleLanguage,
    translationLanguage: translationLanguage, languageChoice: languageChoice,
    languageUpdates: languageUpdates, addressWith: addressWith, linkTo: linkTo, todayLink: todayLink, carrySetup: carrySetup });
}));
