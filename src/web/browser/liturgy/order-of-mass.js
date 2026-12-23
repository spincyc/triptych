/* The Order of Mass by itself: an edition with an Ordinary and no calendar.
 *
 * It names no date and no Mass, so it holds no reader state of its own beyond
 * the address: #missal=<edition>&lang=la|en|es|both&rubrics=0&location=<part>.
 * The words are drawn by the shared Ordinary renderer (day.js); this file
 * chooses the edition, says what the edition does not include, and wires the
 * controls.
 */
'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else {
    root.TriptychOrderOfMass = api;
    api.start(root);
  }
}(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  const EDITIONS = 'structure/ordinary/editions.json';

  /** The editions this page reads, in the list's own order, each with its rite's name. */
  function ordersIn(list) {
    return (list && list.rites || []).flatMap(function (rite) {
      return rite.editions.filter(function (row) {
        return row.capability === 'ordinary-only' && row.file;
      }).map(function (row) { return Object.assign({}, row, { rite_name: rite.name }); });
    });
  }

  /** The chooser asks first which rite, then which of its books. */
  function editionChoices(orders) {
    return orders.map(function (row) { return { value: row.id, label: row.edition, group: row.rite_name }; });
  }

  /** What the reader may choose: each held language, and Latin with another. */
  function languageChoices(languages) {
    const held = ['la', 'en', 'es'].filter(function (code) { return (languages || []).indexOf(code) >= 0; });
    return held.indexOf('la') >= 0 && held.length > 1 ? held.concat('both') : held;
  }

  /** The address, read against the editions offered. A wrong name is reported. */
  function readState(hash, orders) {
    const arriving = new URLSearchParams(String(hash || '').replace(/^#/, ''));
    const asked = arriving.get('missal');
    const row = asked ? orders.find(function (one) { return one.id === asked; }) : orders[0];
    const choices = languageChoices(row && row.languages);
    const lang = arriving.get('lang');
    return {
      row: row || null, asked: asked, choices: choices,
      lang: choices.indexOf(lang) >= 0 ? lang : choices[0] || null,
      rubrics: arriving.get('rubrics') !== '0',
      location: arriving.get('location') || null
    };
  }

  function hashOf(state) {
    const params = new URLSearchParams();
    params.set('missal', state.row.id);
    if (state.lang) params.set('lang', state.lang);
    if (!state.rubrics) params.set('rubrics', '0');
    if (state.location) params.set('location', state.location);
    return '#' + params.toString();
  }

  /** The renderer's two language settings for one choice here. */
  function rendererLanguage(lang, choices) {
    if (lang !== 'both') return { ordinaryLang: lang, textDisplay: null };
    return {
      ordinaryLang: choices.find(function (code) { return code !== 'la' && code !== 'both'; }),
      textDisplay: 'latin-and-selected'
    };
  }

  /** A part's name, or the heading the book prints. A bare rubric has neither. */
  function partName(element, lang) {
    if (element.name || element.kind !== 'heading') return element.name || '';
    const rows = element.translations || [];
    const row = rows.find(function (one) { return one.lang === lang; }) || rows[0];
    return row ? row.text.split('\n')[0].replace(/[.:]$/, '') : '';
  }

  /** One speaker going on after a rubric is cued once, where the words begin. */
  function continueSpeaker(node) {
    node.querySelectorAll('.ordinary-dialogue').forEach(function (body) {
      let last = null;
      body.querySelectorAll(':scope > .ordinary-turn:not([data-action])').forEach(function (row) {
        const speaker = row.dataset.speaker || null;
        if (speaker && speaker === last) row.dataset.continues = '';
        last = speaker;
      });
    });
  }

  const MISSING_HEADINGS = Object.freeze([
    ['changes-by-day', 'Changes from day to day, so this page cannot show it:'],
    ['not-prepared', 'Printed in the book, but not prepared here:']
  ]);

  function start(window) {
    const document = window.document;
    const T = window.Triptych;
    const shellRoot = document.querySelector('[data-reader-shell]');
    const reading = document.getElementById('reader-document');
    if (!T || !shellRoot || !reading) return;
    const byId = function (id) { return document.getElementById(id); };
    const Settings = window.TriptychReaderSettings;
    let orders = [];
    let state = null;
    let file = null;
    let turn = 0;
    // The place an address opened at, until the reader moves.
    let untouched = null;

    const shell = window.TriptychReaderShell.create({
      root: shellRoot, reading: reading,
      onContentsJump: function (id) { place(id); }
    });

    function place(id) {
      if (!state || !state.row) return;
      state.location = id;
      window.history.replaceState(window.history.state, '', hashOf(state));
    }

    function drawMissing() {
      const body = byId('order-missing-body');
      T.clear(body);
      for (const [kind, words] of MISSING_HEADINGS) {
        const rows = (file.not_included || []).filter(function (row) { return row.kind === kind; });
        if (!rows.length) continue;
        body.appendChild(T.el('p', 'order-missing-kind', words));
        const list = T.el('ul');
        rows.forEach(function (row) { list.appendChild(T.el('li', null, row.label + '.')); });
        body.appendChild(list);
      }
      byId('order-missing').hidden = !body.firstChild;
    }

    function drawFrame() {
      const renderer = window.TriptychOrdinaryRenderer;
      renderer.configure(Object.assign({ variants: {}, why: false },
        rendererLanguage(state.lang, state.choices)));
      const items = [];
      const single = file.sections.length === 1 && file.sections[0].name === file.title;
      let division = '';
      const frame = renderer.renderFrame(file, [], null, function (event, node) {
        const section = event.kind === 'begin_section';
        if (section) division = event.section.name;
        const label = section ? division : partName(event.element, state.lang);
        const id = section ? 'ordinary-section/' + event.section.key : 'ordinary-element/' + event.element.key;
        node.dataset.semanticLocation = id;
        node.dataset.readerLocusMajor = division;
        if (!section) { node.dataset.readerLocusUnit = label; continueSpeaker(node); }
        node.id = 'order-part-' + String(items.length + 1).padStart(3, '0');
        node.tabIndex = -1;
        items.push({ id: id, label: label, element: node, group: division || 'Order of Mass', section: section });
      });
      // The title already says it.
      if (single) items[0].element.remove();
      T.clear(reading);
      reading.appendChild(frame);
      reading.appendChild(renderer.ordinaryPreamble(file));
      shell.setContents(items.filter(function (item) { return !item.section && item.label; }));
    }

    function drawControls() {
      const select = byId('order-select');
      T.fillSelect(select, editionChoices(orders));
      select.value = state.row.id;
      const languages = byId('order-languages');
      T.clear(languages);
      state.choices.forEach(function (code) {
        const label = T.el('label');
        const input = T.el('input');
        input.type = 'radio';
        input.name = 'order-language';
        input.value = code;
        input.checked = code === state.lang;
        input.addEventListener('change', function () { change({ lang: code }); });
        label.append(input, T.el('span', null, code === 'both' ? 'Both' : T.languageName(code)));
        languages.appendChild(label);
      });
      const note = byId('order-language-note');
      note.hidden = state.choices.length > 1;
      note.textContent = 'This edition can be read here only in ' + T.languageName(state.choices[0]) + '.';
      byId('order-layout').hidden = state.choices.indexOf('both') < 0;
      const rubrics = byId('order-rubrics');
      rubrics.checked = state.rubrics;
      // Some books print none in these pages.
      rubrics.closest('.settings-row').hidden = !reading.querySelector('.is-rubric, .is-action');
    }

    function draw() {
      document.body.classList.toggle('hides-rubrics', !state.rubrics);
      byId('order-title').textContent = file.title;
      byId('order-edition').textContent = file.edition;
      byId('order-extent').textContent = [file.extent, state.lang === 'both'
        ? state.choices.filter(function (code) { return code !== 'both'; }).slice(0, 2).map(T.languageName).join(' and ')
        : T.languageName(state.lang)].filter(Boolean).join(' · ');
      document.title = file.title + ' · ' + file.edition;
      drawMissing();
      drawFrame();
      drawControls();
    }

    /** A setting changes the page in place and keeps the reader where they are. */
    function change(updates) {
      const held = shell.captureSemanticLocation();
      Object.assign(state, updates);
      if (held.kind === 'event') state.location = held.id;
      window.history.replaceState(window.history.state, '', hashOf(state));
      const focused = document.activeElement;
      const again = focused && focused.name === 'order-language' ? focused.value : null;
      draw();
      if (again) byId('order-languages').querySelector('[value="' + again + '"]').focus();
      shell.restoreSemanticLocation(held);
      shell.refreshLocation();
    }

    function refuse(words, links) {
      byId('order-title').textContent = 'Order of Mass';
      ['order-edition', 'order-extent'].forEach(function (id) { byId(id).textContent = ''; });
      byId('order-missing').hidden = true;
      shell.setContents([]);
      T.fail(words, reading);
      (links || []).forEach(function (one) {
        const line = T.el('p');
        const link = T.el('a', null, one[0]);
        link.href = one[1];
        line.appendChild(link);
        reading.appendChild(line);
      });
    }

    async function render() {
      const mine = ++turn;
      reading.setAttribute('aria-busy', 'true');
      try {
        if (!orders.length) orders = ordersIn(await T.loadJSON(EDITIONS));
        const next = readState(window.location.hash, orders);
        if (!next.row) {
          if (mine !== turn) return;
          state = null;
          refuse(next.asked ? 'That edition has no separate Order of Mass here.'
            : 'No edition has a separate Order of Mass here yet.',
          [['Rites and editions', 'editions.html'], ['Mass by date', 'day.html']]);
          return;
        }
        const loaded = await Promise.all([
          T.loadJSON(next.row.file), window.TriptychReaderOptionalRuntime.loadOrdinary()]);
        if (mine !== turn) return;
        state = next;
        file = loaded[0];
        draw();
        reading.setAttribute('aria-busy', 'false');
        const wanted = state.location;
        untouched = wanted ? { kind: 'event', id: wanted } : null;
        if (wanted && !shell.restoreSemanticLocation(untouched)) state.location = untouched = null;
        if (!wanted) window.scrollTo({ top: 0, behavior: 'auto' });
        window.history.replaceState(window.history.state, '', hashOf(state));
        T.statusLine(file.title + '. ' + file.edition + '.');
      } catch (error) {
        if (mine === turn) refuse('The Order of Mass could not be loaded. ' + (error.message || error));
      }
    }

    byId('order-select').addEventListener('change', function (event) {
      shell.close({ restoreScroll: false });
      window.location.hash = 'missal=' + encodeURIComponent(event.target.value);
    });
    byId('order-rubrics').addEventListener('change', function (event) {
      change({ rubrics: event.target.checked });
    });
    byId('order-print').addEventListener('click', function () { window.print(); });

    ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach(function (kind) {
      window.addEventListener(kind, function () { untouched = null; }, { passive: true });
    });
    // Web fonts can arrive after the place is restored and move every line.
    document.fonts?.addEventListener?.('loadingdone', function () {
      if (untouched) shell.restoreSemanticLocation(untouched);
    });

    const display = Settings.readDisplay(window);
    Settings.applyDisplay(document, display);
    ['typeface', 'spacing', 'width', 'languages'].forEach(function (key) {
      shellRoot.querySelectorAll('input[name="' + key + '"]').forEach(function (input) {
        input.checked = input.value === display[key];
        input.addEventListener('change', function () {
          const held = shell.captureSemanticLocation();
          display[key] = input.value;
          Settings.applyDisplay(document, display);
          Settings.writeDisplay(window, display);
          shell.restoreSemanticLocation(held);
          shell.refreshLocation();
        });
      });
    });

    T.setInlineNotice('No data root could be reached, so the Order of Mass has nothing to show.');
    window.addEventListener('hashchange', render);
    render();
  }

  return Object.freeze({ ordersIn: ordersIn, editionChoices: editionChoices, languageChoices: languageChoices, readState: readState,
    hashOf: hashOf, rendererLanguage: rendererLanguage, partName: partName, start: start });
}));
