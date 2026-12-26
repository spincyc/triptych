/* One Settings sheet for the Day and Propers readers.
 *
 * It gathers every standing choice about how the Mass is shown. A choice that
 * belongs to the text (missal, languages, Read or Missal, notes) is written to
 * the address and saved by reader-preferences.js. A choice that belongs to the
 * page (typeface, spacing, width, two-language layout, keeping the screen on)
 * is held in a record of its own, as text size is: it never enters an address
 * or the reader state. Each change applies at once and keeps the sheet open,
 * the control focused, and the reading at the same place.
 */
'use strict';

(function (root, factory) {
  const node = typeof module === 'object' && module && module.exports;
  const api = factory(root, node ? require('./reader-preferences.js') : root.TriptychReaderPreferences);
  if (node) module.exports = api;
  else {
    root.TriptychReaderSettings = api;
    if (root.document.readyState === 'loading') {
      root.document.addEventListener('DOMContentLoaded', function () { api.install(); }, { once: true });
    } else api.install();
  }
}(typeof globalThis !== 'undefined' ? globalThis : this, function (root, Preferences) {
  const DISPLAY_KEY = 'triptych:liturgy:display:v1';
  // The first value of each is the default and leaves no mark on the page.
  const DISPLAY = Object.freeze({
    typeface: Object.freeze(['serif', 'sans']),
    spacing: Object.freeze(['normal', 'compact', 'open']),
    width: Object.freeze(['normal', 'narrow', 'wide']),
    languages: Object.freeze(['auto', 'side', 'stacked']),
    awake: Object.freeze(['off', 'on'])
  });
  const ATTRIBUTES = Object.freeze({
    typeface: 'data-reader-typeface', spacing: 'data-reader-spacing',
    width: 'data-reader-width', languages: 'data-reader-languages'
  });

  function cleanDisplay(value) {
    const held = {};
    Object.keys(DISPLAY).forEach(function (key) {
      const chosen = value && typeof value === 'object' ? value[key] : null;
      held[key] = DISPLAY[key].indexOf(chosen) >= 0 ? chosen : DISPLAY[key][0];
    });
    return held;
  }

  function readDisplay(window) {
    try { return cleanDisplay(JSON.parse(window.localStorage.getItem(DISPLAY_KEY))); }
    catch (_error) { return cleanDisplay(null); }
  }

  function writeDisplay(window, display) {
    try {
      window.localStorage.setItem(DISPLAY_KEY, JSON.stringify(cleanDisplay(display)));
      return true;
    } catch (_error) { return false; }
  }

  function applyDisplay(document, display) {
    Object.keys(ATTRIBUTES).forEach(function (key) {
      if (display[key] === DISPLAY[key][0]) document.documentElement.removeAttribute(ATTRIBUTES[key]);
      else document.documentElement.setAttribute(ATTRIBUTES[key], display[key]);
    });
  }

  /**
   * Hold the screen on while the page is visible. The system drops the lock
   * whenever the page is hidden, so it is asked for again on return.
   */
  function wakeKeeper(window, onChange) {
    const document = window.document;
    const api = window.navigator && window.navigator.wakeLock;
    const supported = Boolean(api && typeof api.request === 'function');
    let wanted = false;
    let lock = null;
    let asking = false;
    async function acquire() {
      if (!supported || !wanted || lock || asking || document.visibilityState !== 'visible') return;
      asking = true;
      try {
        const held = await api.request('screen');
        if (!wanted) await held.release();
        else {
          lock = held;
          held.addEventListener('release', function () { if (lock === held) lock = null; });
          onChange('held');
        }
      } catch (_error) {
        if (wanted) onChange('refused');
      } finally { asking = false; }
    }
    async function set(on) {
      wanted = Boolean(on);
      if (wanted) return acquire();
      const held = lock;
      lock = null;
      if (held) try { await held.release(); } catch (_error) { /* Already gone. */ }
    }
    if (supported) document.addEventListener('visibilitychange', acquire);
    return Object.freeze({ supported: supported, set: set, held: function () { return Boolean(lock); } });
  }

  function install(options) {
    const given = options || {};
    const doc = given.document || root.document;
    const win = given.window || root;
    const shell = doc.querySelector('[data-reader-shell]');
    const sheet = shell && shell.querySelector('[data-reader-settings]');
    const body = sheet && sheet.querySelector('[data-settings-body]');
    const reading = doc.getElementById('reader-document');
    if (!body || !reading || body.firstElementChild) return null;
    const entrance = shell.dataset.entrance === 'propers' ? 'propers' : 'day';

    let display = readDisplay(win);
    applyDisplay(doc, display);

    // --- Small builders ---------------------------------------------------
    function el(tag, className, text) {
      const node = doc.createElement(tag);
      if (className) node.className = className;
      if (text) node.textContent = text;
      return node;
    }
    function section(name) {
      const node = el('section', 'settings-section');
      const heading = el('h3', null, name);
      heading.id = 'settings-head-' + name.toLowerCase().replace(/ /g, '-');
      node.setAttribute('aria-labelledby', heading.id);
      node.appendChild(heading);
      body.appendChild(node);
      return node;
    }
    function selectRow(parent, id, name, onChange) {
      const row = el('div', 'settings-row');
      const label = el('label', null, name);
      label.htmlFor = id;
      const select = el('select');
      select.id = id;
      select.addEventListener('change', function () { onChange(select.value); });
      row.append(label, select);
      parent.appendChild(row);
      return { row: row, select: select };
    }
    function choiceRow(parent, id, name, values, onChange) {
      const row = el('fieldset', 'settings-row settings-choice');
      const legend = el('legend', null, name);
      const group = el('div', 'settings-segments');
      const inputs = new Map();
      const texts = new Map();
      values.forEach(function (pair) {
        const label = el('label');
        const input = el('input');
        input.type = 'radio';
        input.name = id;
        input.value = pair[0];
        input.id = id + '-' + pair[0];
        input.addEventListener('change', function () { if (input.checked) onChange(pair[0]); });
        const text = el('span', null, pair[1]);
        label.append(input, text);
        group.appendChild(label);
        inputs.set(pair[0], input);
        texts.set(pair[0], text);
      });
      row.append(legend, group);
      parent.appendChild(row);
      return { row: row, texts: texts, set: function (value) {
        inputs.forEach(function (input, key) { input.checked = key === value; });
      } };
    }
    function checkRow(parent, id, name, onChange, note) {
      const row = el('div', 'settings-row settings-check');
      const label = el('label');
      const input = el('input');
      input.type = 'checkbox';
      input.id = id;
      input.addEventListener('change', function () { onChange(input.checked); });
      label.append(input, el('span', null, name));
      row.appendChild(label);
      if (note) {
        const text = el('p', 'surface-note', note);
        text.id = id + '-note';
        input.setAttribute('aria-describedby', text.id);
        row.appendChild(text);
      }
      parent.appendChild(row);
      return { row: row, input: input };
    }
    function action(parent, id, name, onClick) {
      const button = el('button', 'settings-action', name);
      button.type = 'button';
      button.id = id;
      button.addEventListener('click', onClick);
      parent.appendChild(button);
      return button;
    }

    // --- What the page shows ----------------------------------------------
    function debug() { return entrance === 'day' ? win.dayReaderDebug : win.propersReaderDebug; }
    function currentState() {
      const held = debug();
      return held && held.state && reading.getAttribute('aria-busy') === 'false' ? held.state : null;
    }
    function snapshot() {
      const held = win.__triptychWorkspaceSnapshot;
      return held && held.entrance === entrance ? held : null;
    }
    let bibles = [];
    let sayStatus = function () {};

    // --- Reading place ------------------------------------------------------
    const Place = win.TriptychReaderTextSize || {};
    let turn = 0;
    // The semantic place goes into the address. The line of text under the
    // reader's eye is held too, because notes and rubrics that come or go
    // inside a long part would otherwise move it.
    const LINES = '.passage, .composed, .proper-name, .ordinary-division';
    function capture() {
      const place = Place.captureLocation ? Place.captureLocation(win, reading) : null;
      if (!place || place.kind !== 'event') return place;
      const eye = Math.max(80, Math.min(win.innerHeight * 0.38, 280));
      const lines = Array.from(reading.querySelectorAll(LINES)).filter(function (one) {
        return one.getClientRects().length && !one.closest('.is-rubric');
      });
      const at = lines.findIndex(function (one) { return one.getBoundingClientRect().bottom > eye; });
      // In another language only the heading above the line keeps its words.
      const heading = lines.slice(0, at + 1).reverse().find(function (one) {
        return one.matches('.proper-name, .ordinary-division');
      });
      return Object.assign({}, place, { lines: [lines[at], heading].filter(Boolean).map(function (node) {
        return { node: node, text: node.textContent, top: node.getBoundingClientRect().top };
      }) });
    }
    function restore(held) {
      if (!held || !Place.restoreLocation) return;
      Place.restoreLocation(win, reading, held);
      (held.lines || []).some(function (line) {
        const off = function (node) { return node.getBoundingClientRect().top - line.top; };
        // The same words may recur. Restoring the part has put the right one nearest.
        const node = line.node.isConnected ? line.node
          : Array.from(reading.querySelectorAll(LINES)).filter(function (one) {
            return one.textContent === line.text;
          }).sort(function (a, b) { return Math.abs(off(a)) - Math.abs(off(b)); })[0];
        if (!node || !node.getClientRects().length) return false;
        win.scrollBy({ top: off(node), behavior: 'instant' });
        return true;
      });
    }
    function whenReady(callback) {
      const started = debug() && debug().renders;
      let waited = 0;
      (function poll() {
        const held = debug();
        if (held && held.ready && (held.renders !== started || waited > 1800)) { callback(); return; }
        waited += 1;
        win.requestAnimationFrame(poll);
      }());
    }

    /**
     * Change the address and save the choice. `saved` replaces the computed
     * difference when one control stands for several keys.
     */
    function navigate(updates, options) {
      const held = options || {};
      const state = currentState();
      if (held.saved) Preferences.remember(win, held.saved);
      else Preferences.rememberChange(win, updates, state);
      let wanted = held.place === false ? null : capture();
      // Back returns to the place left, not only to the setting left.
      if (state && wanted) win.history.replaceState(win.history.state, '',
        Preferences.addressWith(win.location, {}, [], wanted));
      // A part that is taken away cannot keep the reader's place.
      if (held.without && wanted && wanted.kind === 'event' &&
          wanted.id.split('/').indexOf(held.without.section) >= 0) wanted = { kind: held.without.to, id: null };
      const next = Preferences.addressWith(win.location, updates, held.removals, wanted);
      if (next === win.location.href) { sync(); return; }
      const mine = ++turn;
      whenReady(function () {
        // A later change holds the place now.
        if (mine === turn) restore(wanted);
        sync();
      });
      win.location.href = next;
    }

    /** A disclosure already in the document changes without a new render. */
    function disclose(key, field, on) {
      const value = on ? '1' : '0';
      Preferences.remember(win, { [key]: value });
      const state = currentState();
      if (state) {
        state.apparatus = state.apparatus || {};
        state.apparatus[field] = on;
        win.history.replaceState(win.history.state, '',
          Preferences.addressWith(win.location, { [key]: value }));
      }
      const held = capture();
      applyDisclosures(state);
      restore(held);
      win.dispatchEvent(new win.Event('triptych:settings-change'));
    }

    const inlineSources = shell.querySelector('.reader-inline-sources input');
    function applyDisclosures(state) {
      const apparatus = state && state.apparatus;
      if (!state) return;
      doc.body.classList.toggle('hides-rubrics', Boolean(apparatus && apparatus.rubrics === false));
      if (inlineSources) inlineSources.checked = Boolean(apparatus && apparatus.sourceNotes);
    }
    if (inlineSources) inlineSources.addEventListener('change', function () {
      disclose('source-notes', 'sourceNotes', inlineSources.checked);
      sync();
    });

    // --- Missal -------------------------------------------------------------
    const missal = section('Missal');
    let edition = null;
    const editionText = el('p', 'settings-value');
    if (entrance === 'day') {
      edition = selectRow(missal, 'settings-missal', 'Missal', chooseMissal);
    } else {
      const row = el('div', 'settings-row');
      row.append(el('span', 'settings-name', 'Missal'), editionText);
      missal.appendChild(row);
      action(missal, 'settings-browse', 'Choose another missal or Mass…', function () {
        openFromSheet('browse');
      });
    }
    function chooseMissal(id) {
      const state = currentState();
      if (!id || state && state.edition.id === id) return;
      const params = new URLSearchParams(win.location.hash.slice(1));
      // A formulary, an option and a place all belong to the missal being left.
      const kept = ['date', 'missal', 'bible', 'orations', 'mode', 'ordinary', 'ordinary-lang',
        'text-display', 'scripture-companion', 'rubrics', 'why', 'source-notes', 'sprinkling', 'low-mass-prayers'];
      const removals = Array.from(params.keys()).filter(function (key) { return kept.indexOf(key) < 0; });
      const updates = { missal: id };
      if (state && state.requestedMode === 'compare') updates.mode = 'read';
      navigate(updates, { removals: removals, place: false });
    }
    const view = choiceRow(missal, 'settings-view', 'Show', [['read', 'Read'], ['missal', 'Missal']],
      function (mode) {
        const button = shell.querySelector('#mode-surface [data-mode="' + mode + '"]');
        if (button) button.click();
        whenReady(sync);
      });
    missal.appendChild(el('p', 'surface-note',
      'Read gives the texts proper to the Mass. Missal sets them in the Ordinary.'));
    // Two parts that only some Masses have. A book without them does not offer them.
    const occasions = entrance === 'day' ? [
      occasionRow('sprinkling', 'Sprinkling with holy water', 'On Sundays, before the Mass. Shown in Missal.',
        'sprinkling', 'sunday-sprinkling', { section: 'aspersio', to: 'top' }),
      occasionRow('low-mass-prayers', 'Prayers after Low Mass', 'At the end of the Mass. Shown in Missal.',
        'lowMassPrayers', 'prayers-after-low-mass', { section: 'preces-post-missam', to: 'end' })
    ] : [];
    function occasionRow(key, name, note, field, occasion, without) {
      const held = checkRow(missal, 'settings-' + key, name, function (on) {
        navigate({ [key]: on ? '1' : '0' }, on ? {} : { without: without });
      }, note);
      return Object.assign(held, { field: field, occasion: occasion });
    }

    // --- Calendar -------------------------------------------------------------
    // What the calendar leaves to the place or to the celebrant. The first value
    // is its own; a missal without such days has no such rows.
    const calendar = entrance === 'day' ? section('Calendar') : null;
    const observances = !calendar ? [] : [
      ['epiphany', 'Epiphany', [['january-6', '6 January'], ['sunday', 'Sunday']]],
      ['ascension', 'Ascension', [['thursday', 'Thursday'], ['sunday', 'Sunday']]],
      ['corpus-christi', 'Corpus Christi', [['thursday', 'Thursday'], ['sunday', 'Sunday']]],
      ['memorials', 'Optional memorials', [['weekday', 'Weekday'], ['memorial', 'Memorial'], ['ask', 'Ask']]]
    ].map(function (one) {
      const held = choiceRow(calendar, 'settings-' + one[0], one[1], one[2], function (value) { observe(one[0], value); });
      const here = el('p', 'surface-note');
      here.id = 'settings-' + one[0] + '-here';
      held.row.appendChild(here);
      return Object.assign(held, { key: one[0], first: one[2][0][0], here: here });
    });
    if (calendar) calendar.appendChild(el('p', 'surface-note',
      'What opens on the days your place or your parish may keep differently. The other Mass stays one link away.'));
    function observe(key, value) {
      // Only a day that turns on the choice opens anew; another keeps its address.
      const turns = ((debug().observances || {}).today || []).indexOf(key) >= 0;
      navigate(turns ? { [key]: value } : {}, { saved: { [key]: value }, place: turns ? false : undefined,
        removals: turns ? ['mass', 'form', 'territory', 'location', 'proper-choices', 'translation-witness',
          'oration-mass', 'oration-territory'] : [] });
    }

    // --- Languages ----------------------------------------------------------
    const languages = section('Languages');
    const language = choiceRow(languages, 'settings-language', 'Language',
      [['translation', 'English'], ['latin', 'Latin'], ['both', 'Both']], chooseLanguage);
    const reads = el('p', 'surface-note settings-reads');
    languages.appendChild(reads);
    const customize = el('details', 'settings-customize');
    customize.appendChild(el('summary', null, 'Customize'));
    languages.appendChild(customize);
    const orations = selectRow(customize, 'settings-orations', 'Prayers', function (value) {
      navigate({ orations: value }, { removals: ['translation-witness'] });
    });
    const bible = selectRow(customize, 'settings-bible', 'Scripture', function (value) {
      navigate({ bible: value });
    });
    const ordinary = selectRow(customize, 'settings-ordinary-lang', 'Ordinary', function (value) {
      navigate({ 'ordinary-lang': value });
    });
    const version = selectRow(customize, 'settings-version', 'English version', function (value) {
      navigate({ 'translation-witness': value || null }, { removals: ['_candidate-translation-witness'] });
    });
    const pairedPrayers = checkRow(customize, 'settings-text-display',
      'Latin beside translated prayers', function (on) {
        navigate({ 'text-display': on ? 'latin-and-selected' : 'selected' });
      });
    pairedPrayers.input.dataset.readerTextDisplay = '';
    const pairedScripture = checkRow(customize, 'settings-scripture-companion',
      'Latin Vulgate beside Scripture', function (on) {
        navigate({ 'scripture-companion': on ? Preferences.LATIN_BIBLE : null });
      }, 'The Clementine Vulgate, in its own numbering. It is a Bible text, not the Missal’s wording.');
    pairedScripture.input.dataset.readerScriptureCompanion = '';

    function chooseLanguage(choice) {
      const state = currentState();
      if (!state || state.requestedMode === 'compare') { sync(); return; }
      const next = Preferences.languageUpdates(choice, {
        state: state, bibles: bibles, saved: Preferences.read(win),
        languages: Array.from(orations.select.options, function (one) { return one.value; })
      });
      navigate(next.updates, { removals: next.removals, saved: next.saved });
    }

    // --- Page -----------------------------------------------------------------
    const page = section('Page');
    const size = el('div');
    size.dataset.settingsSlot = 'text-size';
    page.appendChild(size);
    const pageRows = {
      typeface: choiceRow(page, 'settings-typeface', 'Typeface',
        [['serif', 'Serif'], ['sans', 'Sans']], setDisplay('typeface')),
      spacing: choiceRow(page, 'settings-spacing', 'Line spacing',
        [['compact', 'Compact'], ['normal', 'Normal'], ['open', 'Open']], setDisplay('spacing')),
      width: choiceRow(page, 'settings-width', 'Text width',
        [['narrow', 'Narrow'], ['normal', 'Normal'], ['wide', 'Wide']], setDisplay('width')),
      languages: choiceRow(page, 'settings-layout', 'Two languages',
        [['auto', 'Automatic'], ['side', 'Side by side'], ['stacked', 'Stacked']], setDisplay('languages'))
    };
    pageRows.width.row.dataset.settingsRow = 'width';
    function setDisplay(key) {
      return function (value) {
        const held = capture();
        display = Object.assign({}, display, { [key]: value });
        applyDisplay(doc, display);
        if (!writeDisplay(win, display)) sayStatus('This setting lasts for this visit.');
        win.requestAnimationFrame(function () { restore(held); });
      };
    }

    // --- Notes ------------------------------------------------------------------
    const notes = section('Notes');
    const rubrics = checkRow(notes, 'settings-rubrics', 'Rubrics of the Ordinary', function (on) {
      disclose('rubrics', 'rubrics', on);
    }, 'Shown in Missal.');
    const sources = checkRow(notes, 'settings-source-notes', 'Source notes beside the prayers', function (on) {
      disclose('source-notes', 'sourceNotes', on);
    });
    const why = entrance === 'day'
      ? checkRow(notes, 'settings-why', 'Why this Mass', function (on) { navigate({ why: on ? '1' : '0' }); })
      : null;

    // --- This device --------------------------------------------------------------
    const device = section('This device');
    let awake = null;
    const keeper = wakeKeeper(win, function (outcome) {
      sayStatus(outcome === 'held' ? 'The screen will stay on while this page is open.'
        : 'This device did not allow the screen to stay on. It will be asked again when you return.');
    });
    if (keeper.supported) {
      awake = checkRow(device, 'settings-awake', 'Keep the screen on', function (on) {
        display = Object.assign({}, display, { awake: on ? 'on' : 'off' });
        writeDisplay(win, display);
        if (!on) sayStatus('The screen will turn off as usual.');
        keeper.set(on);
      });
      awake.input.checked = display.awake === 'on';
      if (awake.input.checked) keeper.set(true);
    }
    const actions = el('div', 'settings-actions');
    device.appendChild(actions);
    const Share = win.TriptychReaderSharePrint;
    action(actions, 'settings-copy-today', 'Copy a link to today with my settings', async function (event) {
      const share = Share || win.TriptychReaderSharePrint;
      const calendars = (debug().observances || {}).offered;
      const url = Preferences.todayLink(win, currentState(), calendars);
      const copied = share && await share.copyUrl(url, win.navigator, doc, event.currentTarget || doc.activeElement);
      sayStatus(copied ? 'Link copied. It opens the current day in this missal, with these languages and notes' +
        (!calendars || calendars.length ? ' and these calendar settings' : '') + '. ' +
        'Text size, typeface, spacing, width and screen stay with each device.'
        : 'The link could not be copied: ' + url);
    });
    action(actions, 'settings-details', 'Sources and details…', function () { openFromSheet('details'); });
    action(actions, 'settings-reset', 'Reset settings', reset);
    const undo = action(actions, 'settings-undo', 'Undo reset', function () { undoReset(); });
    undo.hidden = true;
    const status = el('p', 'settings-status');
    status.setAttribute('role', 'status');
    status.setAttribute('aria-live', 'polite');
    sayStatus = function (text) { status.textContent = text; };
    device.append(status, el('p', 'surface-note', 'Settings are kept in this browser and sent nowhere.'));

    let undone = null;
    function setTextSize(value) {
      const select = doc.getElementById('reader-text-size');
      if (!select || select.value === value) return;
      select.value = value;
      select.dispatchEvent(new win.Event('change', { bubbles: true }));
    }
    function reset() {
      const select = doc.getElementById('reader-text-size');
      const before = { saved: Preferences.read(win), display: display,
        size: select ? select.value : '100', href: win.location.href };
      Preferences.forget(win);
      display = cleanDisplay(null);
      applyDisplay(doc, display);
      try { win.localStorage.removeItem(DISPLAY_KEY); } catch (_error) { /* Nothing was kept. */ }
      keeper.set(false);
      if (awake) awake.input.checked = false;
      setTextSize('100');
      try { win.localStorage.removeItem(Place.PREFERENCE_KEY); } catch (_error) { /* Nothing was kept. */ }
      undone = before;
      undo.hidden = false;
      // What is open stays open: the date, or the Mass within its own missal.
      const params = new URLSearchParams(win.location.hash.slice(1));
      const kept = entrance === 'day' ? ['date'] : ['missal', 'type', 'mass', 'form', 'cycle', 'alternative'];
      Array.from(params.keys()).forEach(function (key) { if (kept.indexOf(key) < 0) params.delete(key); });
      go('#' + params.toString());
      sayStatus('Settings are back to the defaults.');
    }
    function undoReset() {
      if (!undone) return;
      const before = undone;
      undone = null;
      Preferences.remember(win, before.saved);
      display = before.display;
      writeDisplay(win, display);
      applyDisplay(doc, display);
      if (awake) awake.input.checked = display.awake === 'on';
      keeper.set(display.awake === 'on');
      setTextSize(before.size);
      go(new URL(before.href).hash);
      const button = doc.getElementById('settings-reset');
      button.focus({ preventScroll: true });
      undo.hidden = true;
      sayStatus('Your settings are back.');
    }
    function go(hash) {
      if (win.location.hash === hash) { sync(); return; }
      whenReady(sync);
      win.location.hash = hash;
    }

    // --- Sync ---------------------------------------------------------------------
    function mirror(select, sourceId, value) {
      const source = doc.getElementById(sourceId);
      if (source && source.options.length) {
        select.replaceChildren.apply(select, Array.from(source.cloneNode(true).childNodes));
      }
      const blank = Array.from(select.options).find(function (one) { return one.value === ''; });
      if (blank) blank.remove();
      if (value) select.value = value;
    }

    function languageName(id) {
      return win.Triptych && win.Triptych.languageName ? win.Triptych.languageName(id) : id;
    }

    let synced = false;
    function sync() {
      const state = currentState();
      // Switching a row off while the next page loads would drop its focus.
      if (!state && synced && reading.getAttribute('aria-busy') === 'true') return;
      synced = synced || Boolean(state);
      applyDisclosures(state);
      const snap = snapshot();
      const comparing = Boolean(state && state.requestedMode === 'compare');
      if (edition) {
        mirror(edition.select, 'reader-missal', state && state.edition.id);
        edition.select.disabled = !edition.select.options.length;
      } else {
        editionText.textContent = snap && snap.missal && snap.missal.label ||
          (doc.getElementById('reader-missal').selectedOptions[0] || {}).textContent || '';
      }
      view.set(state && state.requestedMode);
      view.row.disabled = !state;
      language.row.disabled = !state || comparing;
      const translation = Preferences.translationLanguage(state, bibles, Preferences.read(win));
      language.texts.get('translation').textContent = languageName(translation);
      language.set(state && !comparing ? Preferences.languageChoice(state, bibles) : null);
      reads.textContent = !state ? 'Available once a Mass is open.' : comparing
        ? 'Compare sets the language of each side.' : (bibles.length ? describe(state) : '');
      customize.hidden = !state || comparing;
      if (state) {
        mirror(orations.select, 'reader-orations', state.languages.orations);
        mirror(bible.select, 'reader-bible', state.bible && state.bible.id);
        const shown = Boolean(state.options && state.options.ordinary);
        ordinary.row.hidden = !shown;
        if (shown) mirror(ordinary.select, 'reader-ordinary-lang', state.languages.ordinary);
        ordinary.row.hidden = !shown || ordinary.select.options.length < 2;
        const translated = state.languages.orations !== 'la';
        const held = translated && snap && snap.witnesses && snap.witnesses.choices || [];
        version.row.hidden = held.length < 2;
        version.row.querySelector('label').textContent = languageName(state.languages.orations) + ' version';
        version.select.replaceChildren();
        const active = held.find(function (one) { return one.active; });
        version.select.appendChild(new win.Option('Whichever has the text', ''));
        held.forEach(function (one) {
          version.select.appendChild(new win.Option(one.shortTitle || one.title || one.id, one.id));
        });
        version.select.value = active ? active.id : '';
        pairedPrayers.input.checked = state.textDisplay === 'latin-and-selected';
        pairedPrayers.row.hidden = !translated && !shown;
        pairedScripture.input.checked = Boolean(state.scriptureCompanion);
        pairedScripture.row.hidden = !state.scriptureCompanion &&
          Preferences.bibleLanguage(bibles, state.bible && state.bible.id) === 'la';
      }
      const apparatus = state && state.apparatus || {};
      rubrics.input.checked = apparatus.rubrics !== false;
      rubrics.input.disabled = !state;
      sources.input.checked = apparatus.sourceNotes === true;
      sources.input.disabled = !state;
      occasions.forEach(function (one) {
        one.input.checked = apparatus[one.field] === true;
        one.input.disabled = !state || comparing;
        one.row.hidden = !state || (debug().occasions || []).indexOf(one.occasion) < 0;
      });
      const offered = state && !comparing && (debug().observances || {}).offered || [];
      if (calendar) calendar.hidden = !offered.length;
      observances.forEach(function (one) {
        one.row.hidden = offered.indexOf(one.key) < 0;
        // The control is the saved choice. A page may have come with another.
        // A Mass named in the address outranks its word on memorials.
        const saved = Preferences.read(win)[one.key] || one.first;
        const named = one.key === 'memorials' && state && state.selectedReadableFormulary;
        const here = !named && (state && state.observance || {})[one.key] || saved;
        one.set(saved);
        one.here.hidden = here === saved;
        one.here.textContent = here === saved ? ''
          : 'On this page: ' + one.texts.get(here).textContent + ', because its address says so.';
        if (here === saved) one.row.removeAttribute('aria-describedby');
        else one.row.setAttribute('aria-describedby', one.here.id);
      });
      if (why) {
        why.input.checked = apparatus.why === true;
        why.input.disabled = !state;
      }
      Object.keys(pageRows).forEach(function (key) { pageRows[key].set(display[key]); });
      first.sync(bibles.length ? state : null);
      win.dispatchEvent(new win.Event('triptych:settings-change'));
    }

    /** The languages of the prayers and of Scripture on this page, in words. */
    function spoken(state) {
      const name = function (id) { return languageName(id || 'la'); };
      return {
        prayers: name(state.languages.orations) +
          (state.textDisplay === 'latin-and-selected' && state.languages.orations !== 'la' ? ' and Latin' : ''),
        scripture: name(Preferences.bibleLanguage(bibles, state.bible.id)) +
          (state.scriptureCompanion ? ' and Latin' : '')
      };
    }

    function describe(state) {
      const name = function (id) { return languageName(id || 'la'); };
      const paired = state.textDisplay === 'latin-and-selected';
      const said = spoken(state);
      const parts = ['Prayers in ' + said.prayers, 'Scripture in ' + said.scripture];
      if (state.options && state.options.ordinary) {
        parts.push('Ordinary in ' + name(state.languages.ordinary) +
          (paired && state.languages.ordinary !== 'la' ? ' and Latin' : ''));
      }
      return 'Now: ' + parts.join('; ') + '.';
    }

    // --- A first visit ------------------------------------------------------------
    // One line under the title, until this browser holds a choice: what is shown,
    // and the other missals and languages. Each part goes when it is answered.
    const first = entrance === 'day' && Preferences.unasked ? firstLine() : { sync: function () {} };
    function firstLine() {
      const PLAIN = { postconciliar: 'Present Missal (2008)', 'roman-1962': 'Missal of 1962', 'roman-pre-1955': 'Missal of 1920' };
      const open = Preferences.unasked(win);
      if (!(open.missal && open.languages)) return { sync: function () {} };
      const box = el('div', 'reader-first');
      box.setAttribute('role', 'group');
      box.setAttribute('aria-label', 'Missal and languages');
      box.hidden = true;
      const now = el('p', 'reader-first-now');
      const missals = el('span', 'reader-first-part');
      const languages = el('span', 'reader-first-part');
      const choice = function (text, onClick) {
        const button = el('button', null, text);
        button.type = 'button';
        button.addEventListener('click', onClick);
        return button;
      };
      const answered = function (key) {
        open[key] = false;
        const next = Array.from(box.querySelectorAll('button')).find(function (one) {
          return !one.closest('.reader-first-part') || open[one.parentNode === missals ? 'missal' : 'languages'];
        });
        if (open.missal || open.languages) next.focus({ preventScroll: true });
        else leave();
      };
      const leave = function () {
        open.missal = open.languages = false;
        box.hidden = true;
        reading.focus({ preventScroll: true });
      };
      const buttons = new Map([['translation', 'English'], ['latin', 'Latin'], ['both', 'Both']].map(function (one) {
        const button = choice(one[1], function () { answered('languages'); chooseLanguage(one[0]); });
        languages.appendChild(button);
        return [one[0], button];
      }));
      const keep = choice('Keep this', function () {
        const shown = Preferences.presentation(currentState());
        const saved = {};
        ['missal', 'bible', 'orations', 'text-display', 'scripture-companion'].forEach(function (key) {
          if (shown[key]) saved[key] = shown[key];
        });
        Preferences.remember(win, saved);
        leave();
      });
      keep.className = 'reader-first-keep';
      box.append(now, missals, languages, keep);
      shell.querySelector('.reader-by-name, .reader-coverage').before(box);
      return { sync: function (state) {
        const held = Preferences.unasked(win);
        open.missal = open.missal && held.missal;
        open.languages = open.languages && held.languages;
        box.hidden = !state || state.requestedMode === 'compare' || !(open.missal || open.languages);
        if (box.hidden) return;
        const offered = Array.from(doc.getElementById('reader-missal').options);
        missals.hidden = !open.missal || offered.length < 2;
        languages.hidden = !open.languages;
        missals.replaceChildren.apply(missals, offered.map(function (option) {
          const button = choice(PLAIN[option.value] || option.textContent, function () {
            Preferences.remember(win, { missal: option.value });
            answered('missal');
            chooseMissal(option.value);
          });
          button.setAttribute('aria-pressed', String(option.value === state.edition.id));
          return button;
        }));
        buttons.get('translation').textContent = languageName(Preferences.translationLanguage(state, bibles, Preferences.read(win)));
        const chosen = Preferences.languageChoice(state, bibles);
        buttons.forEach(function (button, key) { button.setAttribute('aria-pressed', String(key === chosen)); });
        const missal = (offered.find(function (option) { return option.value === state.edition.id; }) || {}).textContent || '';
        const said = spoken(state);
        now.textContent = 'You are reading the ' + missal + (said.prayers === said.scripture ? ' in ' + said.prayers
          : ', with the prayers in ' + said.prayers + ' and Scripture in ' + said.scripture) + '.';
      } };
    }

    // --- Opening and closing --------------------------------------------------------
    function visible(node) { return Boolean(node && node.isConnected && node.getClientRects().length); }
    let invoker = null;
    function open(from) {
      if (sheet.open) return;
      const returnTo = from || doc.activeElement;
      // A command inside another sheet returns to whatever opened that sheet.
      const outer = returnTo && returnTo.closest && returnTo.closest('dialog');
      if (outer && outer.open) {
        const close = outer.querySelector('[data-reader-close]');
        if (close) close.click();
        invoker = doc.activeElement;
      } else {
        invoker = returnTo;
        if (visible(returnTo)) returnTo.focus({ preventScroll: true });
      }
      sayStatus('');
      undo.hidden = !undone;
      sync();
      sheet.showModal();
      sheet.scrollTop = 0;
      doc.querySelectorAll('[data-reader-settings-open]').forEach(function (button) {
        button.setAttribute('aria-expanded', 'true');
      });
    }
    sheet.addEventListener('close', function () {
      doc.querySelectorAll('[data-reader-settings-open]').forEach(function (button) {
        button.setAttribute('aria-expanded', 'false');
      });
      if (doc.activeElement === doc.body && visible(invoker)) invoker.focus({ preventScroll: true });
      invoker = null;
    });
    function openFromSheet(name) {
      const back = invoker;
      sheet.close();
      if (visible(back)) back.focus({ preventScroll: true });
      const button = shell.querySelector('[data-reader-action="' + name + '"]');
      if (button) button.click();
    }
    sheet.querySelectorAll('[data-settings-close]').forEach(function (button) {
      button.addEventListener('click', function () { sheet.close(); });
    });
    // The other sheets keep Tab inside; this one does the same.
    sheet.addEventListener('keydown', function (event) {
      if (event.key !== 'Tab') return;
      const stops = Array.from(sheet.querySelectorAll('button, input, select, summary')).filter(function (node) {
        if (node.disabled || !visible(node) || node.closest('fieldset:disabled')) return false;
        if (node.type !== 'radio' || node.checked) return true;
        // One stop per group: the chosen radio, or the first when none is.
        const group = Array.from(sheet.querySelectorAll('input[name="' + node.name + '"]'));
        return !group.some(function (one) { return one.checked; }) && group[0] === node;
      });
      if (!stops.length) return;
      const edge = event.shiftKey ? stops[0] : stops[stops.length - 1];
      if (doc.activeElement !== edge) return;
      event.preventDefault();
      (event.shiftKey ? stops[stops.length - 1] : stops[0]).focus();
    });
    shell.addEventListener('click', function (event) {
      const button = event.target.closest && event.target.closest('[data-reader-settings-open]');
      if (button) open(button);
    });

    const observer = new win.MutationObserver(sync);
    observer.observe(reading, { attributes: true, attributeFilter: ['aria-busy'] });
    win.addEventListener('triptych:workspace-sync', sync);
    if (win.Triptych && win.Triptych.loadBibles) {
      win.Triptych.loadBibles().then(function (loaded) {
        if (loaded && loaded.ok) { bibles = loaded.bibles; sync(); }
      }, function () { /* The controller reports an unreachable data root. */ });
    }
    sync();
    return Object.freeze({ open: open, sync: sync, navigate: navigate, chooseMissal: chooseMissal,
      chooseLanguage: chooseLanguage, bibles: function () { return bibles; } });
  }

  let installed = null;
  return Object.freeze({
    DISPLAY_KEY: DISPLAY_KEY, DISPLAY: DISPLAY, readDisplay: readDisplay, writeDisplay: writeDisplay,
    applyDisplay: applyDisplay, wakeKeeper: wakeKeeper,
    install: function (options) { return installed = install(options) || installed; },
    current: function () { return installed; }
  });
}));
