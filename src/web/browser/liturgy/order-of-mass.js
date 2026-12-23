/* The Order of Mass by itself, with no date and no Mass chosen.
 *
 * It holds no reader state of its own beyond the address:
 * #missal=<edition>&lang=la|en|es|both|both-es&rubrics=0&source-notes=1&location=<part>.
 * The words are drawn by the shared Ordinary renderer (day.js); this file
 * chooses the edition, says what the edition does not include, and wires the
 * controls.
 *
 * A date decides some parts of an edition with a calendar. Its file's
 * `undated` table says of each when it is said and what stands at each place
 * for a text of the day. This page shows all of them and decides none.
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
  // It names the edition every reader entrance opens first.
  const PROPERS = 'structure/propers/index.json';

  /** The editions this page reads, in the list's own order, each with its rite's name. */
  function ordersIn(list) {
    return (list && list.rites || []).flatMap(function (rite) {
      return rite.editions.filter(function (row) {
        return row.file;
      }).map(function (row) { return Object.assign({}, row, { rite_name: rite.name }); });
    });
  }

  /** The chooser asks first which rite, then which of its books. A part of the Order says so. */
  function editionChoices(orders) {
    return orders.map(function (row) {
      return { value: row.id, label: row.edition + (row.extent ? ' · ' + row.extent : ''), group: row.rite_name };
    });
  }

  /** What the reader may choose: each held language, and Latin with another. */
  function languageChoices(languages) {
    const held = ['la', 'en', 'es'].filter(function (code) { return (languages || []).indexOf(code) >= 0; });
    if (held.indexOf('la') < 0 || held.length < 2) return held;
    return held.concat('both', held.length > 2 ? 'both-es' : []);
  }

  /** The languages one choice shows, in order. */
  function languagesShown(lang, choices) {
    if (lang === 'both-es') return ['la', 'es'];
    return lang === 'both' ? ['la', choices.find(function (code) { return code !== 'la'; })] : [lang];
  }

  /** The saved choice for an Ordinary; without one, English or a Spanish reader's Spanish. */
  function preferredLanguage(saved, choices) {
    const held = saved || {};
    const one = held['ordinary-lang'] || (held.orations === 'es' ? 'es' : 'en');
    const paired = one !== 'la' && held['text-display'] === 'latin-and-selected';
    return [paired && (one === 'es' ? 'both-es' : 'both'), one, 'en'].find(function (code) {
      return choices.indexOf(code) >= 0;
    }) || choices[0] || null;
  }

  /**
   * The address, read against the editions offered. A wrong name is reported.
   * `first` holds the edition to open when none is named, and the saved setup.
   */
  function readState(hash, orders, first) {
    const arriving = new URLSearchParams(String(hash || '').replace(/^#/, ''));
    const asked = arriving.get('missal');
    const wanted = asked || first && first.missal;
    const row = orders.find(function (one) { return one.id === wanted; }) || (asked ? null : orders[0]);
    const choices = languageChoices(row && row.languages);
    const lang = arriving.get('lang');
    return {
      row: row || null, asked: asked, choices: choices,
      lang: choices.indexOf(lang) >= 0 ? lang : preferredLanguage(first && first.saved, choices),
      rubrics: arriving.get('rubrics') !== '0', sources: arriving.get('source-notes') === '1',
      location: arriving.get('location') || null
    };
  }

  function hashOf(state) {
    const params = new URLSearchParams();
    params.set('missal', state.row.id);
    if (state.lang) params.set('lang', state.lang);
    if (!state.rubrics) params.set('rubrics', '0');
    if (state.sources) params.set('source-notes', '1');
    if (state.location) params.set('location', state.location);
    return '#' + params.toString();
  }

  /** The renderer's two language settings for one choice here. */
  function rendererLanguage(lang, choices) {
    const shown = languagesShown(lang, choices);
    return { ordinaryLang: shown[shown.length - 1], textDisplay: shown.length > 1 ? 'latin-and-selected' : null };
  }

  /** Consecutive parts under one statement, and any statement inside it. Outer groups come first. */
  function nest(events, groups) {
    const tree = [];
    const open = [];
    const inside = function () { return open.length ? open[open.length - 1].items : tree; };
    events.forEach(function (event) {
      const key = event.element && event.element.key;
      const path = groups.filter(function (group) { return group.elements.indexOf(key) >= 0; });
      let depth = 0;
      while (depth < open.length && open[depth].group === path[depth]) depth += 1;
      open.length = depth;
      path.slice(depth).forEach(function (group) {
        const node = { kind: 'proper', group: group, items: [] };
        inside().push(node);
        open.push(node);
      });
      inside().push(event);
    });
    return tree;
  }

  /**
   * Every part of the file, with a place for each text of the day, in the
   * book's order. A place is seated beside a part, so parts are left out only
   * after every place has its seat.
   */
  function eventsOf(file, renderer, leftOut) {
    const undated = file.undated || { groups: [], places: [], not_shown: [] };
    const all = file.sections.flatMap(function (section) {
      return section.elements.map(function (element) { return { section: section, element: element }; });
    });
    const places = undated.places.map(function (row) {
      const slot = file.slots.find(function (one) { return one.key === row.slot; });
      return Object.assign({ name: slot.propers[0] }, row);
    });
    const events = renderer.massEvents(all, renderer.seatPropers(places, renderer.seats(file, all)));
    return nest(events.filter(function (event) {
      return !event.element || undated.not_shown.indexOf(event.element.key) < 0 && !leftOut(event.element);
    }), undated.groups);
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
    const Preferences = window.TriptychReaderPreferences;
    const languageNames = function (lang) {
      return languagesShown(lang, state.choices).map(T.languageName).join(' and ');
    };
    // Folded sets the reader has opened; a change of language keeps them open.
    const unfolded = new Set();
    let orders = [];
    let standard = null;
    let state = null;
    let file = null;
    let turn = 0;
    // The place an address opened at, until the reader moves.
    let untouched = null;

    const shell = window.TriptychReaderShell.create({
      root: shellRoot, reading: reading,
      isHidden: isHidden,
      onContentsJump: function (id) { place(id); }
    });

    function isHidden(node) {
      return !node.getClientRects().length || Boolean(node.closest('details:not([open])'));
    }

    function parts() { return Array.from(reading.querySelectorAll('[data-semantic-location]')); }

    /** Open any folded set around a part, so that it can be scrolled to. */
    function reveal(node) {
      for (let fold = node && node.closest('details'); fold; fold = fold.parentElement.closest('details')) fold.open = true;
    }

    /** Return to a part, or to the part before it when it is a rubric now hidden. */
    function restore(location) {
      if (location.kind !== 'event') return shell.restoreSemanticLocation(location);
      const nodes = parts();
      let at = nodes.findIndex(function (node) { return node.dataset.semanticLocation === location.id; });
      if (at < 0) return false;
      reveal(nodes[at]);
      while (at > 0 && isHidden(nodes[at])) at -= 1;
      return shell.restoreSemanticLocation({ kind: 'event', id: nodes[at].dataset.semanticLocation });
    }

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
      const limits = (file.undated && file.undated.limits || []).slice();
      const unheld = file.sections.flatMap(function (section) { return section.elements; }).filter(isUnheld);
      if (unheld.length) {
        const held = new Set(unheld.flatMap(function (element) {
          return element.translations.map(function (row) { return T.languageName(row.lang); });
        }));
        limits.push((unheld.length === 1 ? '1 heading or rubric' : unheld.length + ' headings and rubrics') +
          ', held here only in ' + Array.from(held).join(' and ') + '.');
      }
      if (limits.length) {
        const list = T.el('ul');
        limits.forEach(function (words) { list.appendChild(T.el('li', null, words)); });
        body.appendChild(list);
      }
      byId('order-missing').hidden = !body.firstChild;
    }

    /** Where the texts of the day are, said once. */
    function drawDay() {
      byId('order-day').hidden = !file.undated;
      if (!file.undated) return;
      byId('order-day-link').href = Preferences.linkTo('day', {
        saved: Preferences.read(window), search: window.location.search, setupOnly: true,
        identity: { missal: state.row.id, mode: 'missal' }
      });
    }

    /**
     * A heading or rubric without the one language being read. The box above
     * counts these; a notice at each would outnumber the prayers. A prayer keeps
     * its own notice, and beside a second language nothing is left out.
     */
    function isUnheld(element) {
      const rows = element.translations || [];
      const wanted = state.lang === 'es' ? ['es', 'la'] : [state.lang];
      return Boolean(file.undated) && languagesShown(state.lang, state.choices).length === 1 &&
        ['heading', 'rubric'].indexOf(element.kind) >= 0 && rows.length > 0 &&
        !rows.some(function (row) { return wanted.indexOf(row.lang) >= 0; });
    }

    function drawFrame() {
      const renderer = window.TriptychOrdinaryRenderer;
      const drawn = rendererLanguage(state.lang, state.choices);
      renderer.configure(Object.assign({ variants: {}, why: false }, drawn));
      const items = [];
      const single = file.sections.length === 1 && file.sections[0].name === file.title;
      let division = '';
      function part(node, id, label, section) {
        node.dataset.semanticLocation = id;
        node.dataset.readerLocusMajor = division;
        if (!section) node.dataset.readerLocusUnit = label;
        node.id = 'order-part-' + String(items.length + 1).padStart(3, '0');
        node.tabIndex = -1;
        items.push({ id: id, label: label, element: node, group: division || 'Order of Mass', section: section });
        return node;
      }
      function placeNode(row) {
        const node = T.el('section', 'order-place');
        const name = T.massPartName(row.label, drawn.ordinaryLang);
        const heading = T.el('h3', null, name);
        if (name !== row.label) heading.lang = 'es';
        node.append(heading, T.el('p', 'order-place-kind', 'Changes with the day'));
        if (row.note) node.appendChild(T.el('p', 'order-when-text', row.note));
        return part(node, 'ordinary-place/' + row.slot, name);
      }
      function groupNode(event) {
        const folded = event.group.folded;
        const node = T.el(folded ? 'details' : 'div', folded ? 'order-fold' : 'order-when');
        const words = T.el(folded ? 'summary' : 'p', folded ? null : 'order-when-text', event.group.text);
        node.append(words, drawItems(event.items));
        if (folded) {
          node.open = unfolded.has(event.group.text);
          node.addEventListener('toggle', function () {
            unfolded[node.open ? 'add' : 'delete'](event.group.text);
            shell.refreshLocation();
          });
        } else {
          words.id = 'order-when-' + items.length;
          node.setAttribute('role', 'group');
          node.setAttribute('aria-labelledby', words.id);
        }
        return node;
      }
      function drawItems(events) {
        return renderer.renderSemanticFrame(events, {
          section: function (event) {
            division = T.massPartName(event.section.name, drawn.ordinaryLang);
            const node = T.el('h2', 'mass-subheading ordinary-division', division);
            if (division !== event.section.name) node.lang = 'es';
            return part(node, 'ordinary-section/' + event.section.key, division, true);
          },
          element: function (event) {
            const node = renderer.renderElement(event.element, file);
            continueSpeaker(node);
            return part(node, 'ordinary-element/' + event.element.key,
              T.massPartName(partName(event.element, drawn.ordinaryLang), drawn.ordinaryLang));
          },
          proper: function (event) { return event.group ? groupNode(event) : placeNode(event.proper); }
        });
      }
      const frame = drawItems(eventsOf(file, renderer, isUnheld));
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
      languages.classList.toggle('is-two-rows', state.choices.length > 4);
      T.clear(languages);
      state.choices.forEach(function (code) {
        const label = T.el('label');
        const input = T.el('input');
        input.type = 'radio';
        input.name = 'order-language';
        input.value = code;
        input.checked = code === state.lang;
        input.addEventListener('change', function () { change({ lang: code }); });
        label.append(input, T.el('span', null, languageNames(code)));
        languages.appendChild(label);
      });
      const note = byId('order-language-note');
      note.hidden = state.choices.length > 1;
      note.textContent = 'This edition can be read here only in ' + T.languageName(state.choices[0]) + '.';
      byId('order-layout').hidden = state.choices.indexOf('both') < 0;
      byId('order-sources').checked = state.sources;
      const rubrics = byId('order-rubrics');
      rubrics.checked = state.rubrics;
      // Some books print none in these pages.
      rubrics.closest('.settings-row').hidden = !reading.querySelector('.is-rubric, .is-action');
    }

    function draw() {
      document.body.classList.toggle('hides-rubrics', !state.rubrics);
      byId('order-title').textContent = file.title;
      byId('order-edition').textContent = file.edition;
      byId('order-extent').textContent = [(file.undated || file).extent, languageNames(state.lang)].filter(Boolean).join(' · ');
      document.title = file.title + ' · ' + file.edition;
      drawDay();
      drawMissing();
      drawFrame();
      drawControls();
    }

    /** A setting changes the page in place and keeps the reader where they are. */
    function change(updates) {
      const held = shell.captureSemanticLocation();
      const before = parts().map(function (node) { return node.dataset.semanticLocation; });
      Object.assign(state, updates);
      const focused = document.activeElement;
      const again = focused && focused.name === 'order-language' ? focused.value : null;
      draw();
      if (again) byId('order-languages').querySelector('[value="' + again + '"]').focus();
      if (held.kind === 'event') {
        // A part left out in the new language gives way to the one before it.
        const now = parts().map(function (node) { return node.dataset.semanticLocation; });
        held.id = before.slice(0, before.indexOf(held.id) + 1).reverse().find(function (id) { return now.indexOf(id) >= 0; });
        state.location = held.id;
      }
      window.history.replaceState(window.history.state, '', hashOf(state));
      restore(held);
      shell.refreshLocation();
    }

    function refuse(words, links) {
      byId('order-title').textContent = 'Order of Mass';
      ['order-edition', 'order-extent'].forEach(function (id) { byId(id).textContent = ''; });
      byId('order-missing').hidden = byId('order-day').hidden = true;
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
        if (!orders.length) {
          // Without the readers' own index the page still opens, on its first edition.
          const listed = await Promise.all([T.loadJSON(EDITIONS), T.loadJSON(PROPERS).catch(function () { return {}; })]);
          standard = listed[1].default || null;
          orders = ordersIn(listed[0]);
        }
        const next = readState(window.location.hash, orders, { missal: standard, saved: Preferences.read(window) });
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
        if (wanted && !restore(untouched)) state.location = untouched = null;
        if (!wanted) window.scrollTo({ top: 0, behavior: 'auto' });
        window.history.replaceState(window.history.state, '', hashOf(state));
        T.statusLine(file.title + '. ' + file.edition + '.');
      } catch (error) {
        if (mine === turn) refuse('The Order of Mass could not be loaded. ' + (error.message || error));
      }
    }

    byId('order-select').addEventListener('change', function (event) {
      shell.close({ restoreScroll: false });
      window.location.hash = hashOf(Object.assign({}, state, { row: { id: event.target.value }, location: null }));
    });
    byId('order-rubrics').addEventListener('change', function (event) {
      change({ rubrics: event.target.checked });
    });
    // The shared style sheet hides the notes while this is not checked.
    byId('order-sources').addEventListener('change', function (event) {
      change({ sources: event.target.checked });
    });
    byId('order-print').addEventListener('click', function () { window.print(); });
    // Before the shell scrolls to it.
    shellRoot.querySelector('[data-reader-contents]').addEventListener('click', function (event) {
      const button = event.target.closest('[data-reader-location]');
      if (button) {
        reveal(parts().find(function (node) { return node.dataset.semanticLocation === button.dataset.readerLocation; }));
      }
    }, true);

    ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach(function (kind) {
      window.addEventListener(kind, function () { untouched = null; }, { passive: true });
    });
    // Web fonts can arrive after the place is restored and move every line.
    document.fonts?.addEventListener?.('loadingdone', function () {
      if (untouched) restore(untouched);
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
          restore(held);
          shell.refreshLocation();
        });
      });
    });

    T.setInlineNotice('No data root could be reached, so the Order of Mass has nothing to show.');
    window.addEventListener('hashchange', render);
    render();
  }

  return Object.freeze({ ordersIn: ordersIn, editionChoices: editionChoices, languageChoices: languageChoices, readState: readState,
    preferredLanguage: preferredLanguage, hashOf: hashOf, rendererLanguage: rendererLanguage, nest: nest, eventsOf: eventsOf,
    partName: partName, start: start });
}));
