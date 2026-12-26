/* Keeps the reader's Mass and place on screen: the reading that stays until its
 * replacement is ready, the scroll position, the notices, and the refusals.
 *
 * Both liturgy controllers use it. It knows addresses, positions and plain
 * words; it never resolves a day, a formulary or a text. */
'use strict';

(function (root, factory) {
  const api = factory(root);
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else root.TriptychReaderPlace = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function (root) {
  const STORE = 'triptych:liturgy:place:v1';
  const STORE_LIMIT = 40;
  /** What makes two addresses the same Mass; every other key only presents it. */
  const SELECTION_KEYS = ['date', 'missal', 'type', 'mass', 'form', 'oration-mass'];
  const RUNTIME_KEYS = ['normalized', 'result', 'mass', 'derived', 'structure', 'ordinary',
    'compareView', 'branch', 'branches', 'rubrics', 'deferred', 'groups', 'preferredType',
    'outcome', 'mode', 'detailsLoaded'];
  const DEBUG_KEYS = ['state', 'semantic', 'deferred', 'legacy', 'outcome', 'outcomeClass', 'mode',
    'occasions'];

  function params(hash) { return new URLSearchParams(String(hash || '').replace(/^#/, '')); }

  function selectionKey(entrance, hash) {
    const held = params(hash);
    return [entrance].concat(SELECTION_KEYS.map(function (key) { return held.get(key) || ''; })).join('|');
  }

  /** Whether two addresses ask for the same Mass, whatever their display settings. */
  function sameSelection(entrance, left, right) {
    return selectionKey(entrance, left) === selectionKey(entrance, right);
  }

  /** A Mass's title in the reader's language; other names only start with a capital. */
  function displayName(name) {
    const text = name && root.Triptych?.titleText ? root.Triptych.titleText(name) : String(name || '');
    return text ? text.charAt(0).toLocaleUpperCase() + text.slice(1) : text;
  }

  /* ---------------------------------------------------------------- places */

  function createStore(storage) {
    function read() {
      try {
        const rows = JSON.parse(storage.getItem(STORE) || '[]');
        return Array.isArray(rows) ? rows.filter(function (row) {
          return Array.isArray(row) && typeof row[0] === 'string' && row[1] && typeof row[1] === 'object';
        }) : [];
      } catch (_error) { return []; }
    }
    return {
      get: function (key) {
        const row = read().find(function (one) { return one[0] === key; });
        return row ? row[1] : null;
      },
      set: function (key, place) {
        const rows = read().filter(function (one) { return one[0] !== key; });
        rows.push([key, place]);
        try { storage.setItem(STORE, JSON.stringify(rows.slice(-STORE_LIMIT))); }
        catch (_error) { /* The place in this page still holds without storage. */ }
      }
    };
  }

  function samePlace(left, right) {
    return Boolean(left && right && left.kind === right.kind && (left.id || null) === (right.id || null));
  }

  /* ------------------------------------------------------------- landmarks */

  /*
   * The parts of the Mass people look for, by the stable element keys of each
   * edition's Ordinary. The first key present in the reading is used, so a Mass
   * without a Creed has no Creed entry. `unless` names a chooser that already
   * carries the same entry.
   */
  const ROMAN = 'roman';
  const LANDMARKS = Object.freeze([
    { en: 'Confiteor', la: 'Confiteor', es: 'Yo confieso',
      roman: ['praeparatio/confiteor-sacerdotis'] },
    { en: 'Penitential Act', la: 'Actus paenitentialis', es: 'Acto penitencial',
      unless: 'ordinary-option/penitential-act',
      postconciliar: ['ritus-initiales/actus-paenitentialis-i', 'ritus-initiales/actus-paenitentialis-ii',
        'ritus-initiales/actus-paenitentialis-iii'] },
    { en: 'Kyrie', la: 'Kyrie', es: 'Kyrie',
      roman: ['praeparatio/kyrie-eleison'], postconciliar: ['ritus-initiales/kyrie'] },
    { en: 'Gloria', la: 'Gloria', es: 'Gloria',
      roman: ['praeparatio/gloria-in-excelsis-heading', 'praeparatio/gloria-in-excelsis'],
      postconciliar: ['ritus-initiales/gloria-in-excelsis'] },
    { en: 'Creed', la: 'Credo', es: 'Credo', unless: 'ordinary-option/creed',
      roman: ['oblatio/credo-heading', 'oblatio/credo-in-unum-deum'],
      postconciliar: ['symbolum/symbolum-nicaenum', 'symbolum/symbolum-apostolicum'] },
    { en: 'Orate, fratres', la: 'Orate, fratres', es: 'Orad, hermanos',
      roman: ['oblatio/orate-fratres'], postconciliar: ['praeparatio-donorum/orate-fratres'] },
    { en: 'Sanctus', la: 'Sanctus', es: 'Santo',
      roman: ['praefatio/sanctus', 'praefatio/sanctus-post-praefationem'],
      postconciliar: ['prex-eucharistica/sanctus'] },
    { en: 'Consecration', la: 'Consecratio', es: 'Consagración',
      roman: ['canon/qui-pridie', 'canon/forma-corporis'],
      postconciliar: ['prex-eucharistica/qui-pridie'] },
    { en: 'Mystery of Faith', la: 'Mysterium fidei', es: 'Misterio de la fe',
      postconciliar: ['prex-eucharistica/mysterium-fidei'] },
    { en: 'Our Father (Pater noster)', la: 'Pater noster', es: 'Padre nuestro',
      roman: ['communio/pater-noster'], postconciliar: ['ritus-communionis/pater-noster'] },
    { en: 'Agnus Dei', la: 'Agnus Dei', es: 'Cordero de Dios',
      roman: ['communio/agnus-dei', 'communio/agnus-dei-defunctorum'],
      postconciliar: ['ritus-communionis/agnus-dei'] },
    { en: 'Communion · Lord, I am not worthy', la: 'Communio · Domine, non sum dignus',
      es: 'Comunión · Señor, no soy digno',
      roman: ['communio/domine-non-sum-dignus'],
      postconciliar: ['ritus-communionis/domine-non-sum-dignus', 'ritus-communionis/ecce-agnus-dei',
        'ritus-communionis/ecce-agnus'] },
    { en: 'Blessing', la: 'Benedictio', es: 'Bendición',
      roman: ['conclusio/benedicat-vos-omnipotens-deus'], postconciliar: ['ritus-conclusionis/benedictio'] },
    { en: 'Last Gospel', la: 'Ultimum Evangelium', es: 'Último Evangelio',
      roman: ['conclusio/initium-sancti-evangelii'] }
  ].map(Object.freeze));

  const ELEMENT = 'ordinary-element/';
  const SECTION = 'ordinary-section/';

  /**
   * Contents for a continuous Mass: the propers and divisions the renderer
   * listed, with the named landmarks between them, in reading order. Entries
   * for every other Ordinary element are dropped, so both entrances list the
   * same places.
   */
  function withLandmarks(contents, reading, edition, language) {
    const family = edition === 'postconciliar' ? 'postconciliar' : ROMAN;
    const rows = contents || [];
    const elements = new Map();
    Array.from(reading.querySelectorAll('[data-semantic-event-id]')).forEach(function (node) {
      if (node.dataset.semanticEventId.indexOf(ELEMENT) !== 0) return;
      const where = node.dataset.semanticLocation || node.dataset.semanticEventId;
      const prefix = where.slice(0, where.length - node.dataset.semanticEventId.length);
      if (!elements.has(prefix)) elements.set(prefix, new Map());
      // The Proper that stands here is listed in its place.
      if (node.hasAttribute('data-seated-proper')) return;
      elements.get(prefix).set(node.dataset.semanticEventId.slice(ELEMENT.length), { id: where, element: node });
    });
    if (!elements.size) return rows;
    const listed = new Set(rows.map(function (row) { return row.id; }));
    const kept = rows.filter(function (row) { return row.id.indexOf(ELEMENT) < 0; });
    const inventedGroups = kept.some(function (row) {
      return row.id.indexOf(SECTION) >= 0 && row.group !== row.label && row.group === 'Rites and divisions';
    });
    elements.forEach(function (held, prefix) {
      LANDMARKS.forEach(function (mark) {
        if (mark.unless && listed.has(prefix + mark.unless)) return;
        const key = (mark[family] || []).find(function (one) { return held.has(one); });
        if (!key) return;
        kept.push({ id: held.get(key).id, element: held.get(key).element,
          label: mark[language] || mark.en, landmark: true });
      });
    });
    kept.sort(function (left, right) {
      if (left.element === right.element) return 0;
      return left.element.compareDocumentPosition(right.element) & 4 ? -1 : 1;
    });
    let division = null;
    return kept.map(function (row) {
      if (row.id.indexOf(SECTION) >= 0) division = inventedGroups ? row.label : row.group;
      if (!inventedGroups && !row.landmark) return row;
      return Object.assign({}, row, { group: division || row.group });
    });
  }

  /* ----------------------------------------------------------- plain words */

  const WORDS = {
    date: 'date', missal: 'missal', bible: 'Bible', orations: 'language of the prayers', mode: 'view',
    ordinary: 'Order of Mass setting', 'ordinary-lang': 'language of the Order of Mass',
    type: 'kind of Mass', mass: 'Mass', form: 'form of the Mass', location: 'place in the Mass',
    'translation-witness': 'translation', 'oration-mass': 'weekday prayer', cycle: 'cycle of readings',
    alternative: 'choice of text', rubrics: 'rubrics setting', why: 'explanation setting',
    sprinkling: 'sprinkling setting', 'low-mass-prayers': 'prayers after Low Mass setting',
    'text-display': 'Latin setting', 'scripture-companion': 'Latin Bible setting',
    compare: 'comparison', 'peer-missal': 'second missal', 'peer-bible': 'second Bible',
    'peer-mass': 'Mass of the second missal', 'peer-form': 'form of the second Mass',
    territory: 'region', 'oration-territory': 'region',
    epiphany: 'day of the Epiphany', ascension: 'day of the Ascension',
    'corpus-christi': 'day of Corpus Christi', memorials: 'setting for optional memorials'
  };
  const STATE_PATHS = { civilDate: 'date', edition: 'missal', formulary: 'mass', semanticLocation: 'location',
    selectedReadableFormulary: 'mass', requestedMode: 'mode', textDisplay: 'text-display',
    scriptureCompanion: 'scripture-companion', 'languages.orations': 'orations',
    'languages.ordinary': 'ordinary-lang', 'languages.translationWitness': 'translation-witness' };
  /** Settings that mean nothing without the one removed. */
  const DEPENDENTS = {
    date: ['mass', 'form', 'location', 'translation-witness', 'oration-mass', 'oration-territory'],
    missal: ['type', 'mass', 'form', 'location', 'translation-witness', 'ordinary-lang', 'oration-mass',
      'oration-territory', 'cycle', 'alternative'],
    type: [],
    mass: ['form', 'location', 'translation-witness', 'oration-mass', 'oration-territory', 'cycle', 'alternative'],
    form: ['location'], orations: ['translation-witness'],
    mode: ['ordinary', 'location', 'compare', 'peer-missal', 'peer-bible', 'territory', 'peer-mass', 'peer-form'],
    ordinary: ['mode'], compare: ['peer-missal', 'peer-bible', 'territory', 'mode', 'location', 'peer-mass', 'peer-form'],
    'peer-missal': ['compare', 'territory', 'mode', 'location', 'peer-mass', 'peer-form'],
    'peer-mass': ['peer-form', 'location'], 'peer-form': ['location'],
    territory: ['compare', 'peer-missal', 'mode', 'location', 'peer-mass', 'peer-form']
  };

  /** The address keys a list of validation errors is about, most telling first. */
  function refusedKeys(errors, hash) {
    const held = params(hash);
    const found = [];
    (errors || []).forEach(function (error) {
      const path = String(error && error.path || '');
      const key = held.has(path) ? path
        : STATE_PATHS[path] || STATE_PATHS[path.split('.')[0]] || path.split(/[.[]/)[0];
      if (key && held.has(key) && found.indexOf(key) < 0) found.push(key);
    });
    return found;
  }

  /** The same address without the refused settings and whatever hung on them. */
  function hashWithout(hash, keys) {
    const held = params(hash);
    (keys || []).forEach(function (key) {
      held.delete(key);
      (DEPENDENTS[key] || []).forEach(function (one) { held.delete(one); });
    });
    const text = held.toString();
    return text ? '#' + text : '';
  }

  function refusalSentence(key, value) {
    const shown = '“' + value + '”';
    if (key === 'date') return shown + ' is not a date in the calendar.';
    if (key === 'location') return 'This link points to a place that is not in this Mass.';
    if (key === 'mass') return 'This link names a Mass (' + shown + ') that is not offered here.';
    return 'This link asks for ' + shown + ' as the ' + (WORDS[key] || key) +
      ', and that is not available here.';
  }

  /** Why a request failed, in words for a reader. The file address never shows. */
  function loadProblem(error, offline) {
    const message = String(error && error.message || error || '');
    const year = /structure\/calendar\/([^/\s]+)\/(\d{4})\.json/.exec(message);
    if (/not found \(404\)/.test(message)) {
      return year
        ? { kind: 'uncovered', calendar: year[1], year: year[2],
          text: 'The calendar of this missal has not been published here for ' + year[2] + '.' }
        : { kind: 'missing', text: 'A file this Mass needs is missing from the site.' };
    }
    if (offline || /could not be reached|failed to fetch|networkerror|load failed/i.test(message)) {
      return { kind: 'offline', text: offline ? 'You are offline.' : 'The connection failed.' };
    }
    if (/HTTP \d{3}|not valid JSON|could not (?:be )?(?:decoded?|loaded)|did not initialize|decompression/i.test(message)) {
      return { kind: 'server', text: 'The site did not send a usable answer.' };
    }
    // The files came; the reader could not set them out.
    return { kind: 'page', text: 'The reader could not put this page together.' };
  }

  /** `civil_years` in the rubrics index, when the data publishes it. */
  function publishedYears(rubricsIndex, missal) {
    const row = ((rubricsIndex && rubricsIndex.calendars) || []).find(function (one) {
      return one.calendar === missal;
    });
    const years = row && row.civil_years;
    return years && Number.isInteger(years.first) && Number.isInteger(years.last) ? years : null;
  }

  /**
   * The vestments the calendar gives a day: its Mass's own, or the day's where
   * it has none. `key` is a Mass; `winner` is the celebration that has the day.
   */
  function coloursOf(rubrics, winner, key, date) {
    const keyed = key && (rubrics.keys || {})[key];
    if (key) return keyed && keyed.colour || null;
    if (!winner) return null;
    const days = rubrics.colours && rubrics.colours.days || {};
    const row = days[winner.office ? 'saturday_office' : String(winner.id || '').replace(/^implied:/, '')];
    return row && row.before && date.slice(5) < row.before.date ? row.before : row || null;
  }

  /** The colour of a day whose Mass is still to be chosen: `Violet or white`. None if one is not known. */
  function eitherColour(offered) {
    const texts = offered.map(colourText);
    if (!offered.length || texts.some(function (one) { return !one; })) return null;
    const apart = offered.filter(function (one, index) { return texts.indexOf(texts[index]) === index; });
    if (apart.length === 1) return apart[0];
    if (apart.some(function (one) { return one.uses.length !== 1 || one.uses[0].part || one.uses[0].when; })) return null;
    return { uses: apart.map(function (one, index) { return { colour: one.uses[0].colour, optional: index > 0 }; }) };
  }

  /** `Red (Blessing and procession of palms), violet (Mass)`, `Violet or rose`. */
  function colourWords(colour) {
    return (colour && colour.uses || []).map(function (use, index) {
      const aside = [use.part, use.when].filter(Boolean).join('; ');
      const word = index ? use.colour : use.colour.charAt(0).toUpperCase() + use.colour.slice(1);
      return { colour: use.colour, join: !index ? '' : use.optional ? ' or ' : ', ',
        text: word + (aside ? ' (' + aside + ')' : '') };
    });
  }

  function colourText(colour) {
    return colourWords(colour).map(function (one) { return one.join + one.text; }).join('');
  }

  /** The same words, each beside a patch of its colour. */
  function colourNode(T, colour) {
    const line = T.el('span');
    colourWords(colour).forEach(function (one) {
      line.append(one.join);
      const patch = T.el('span', 'vestment-swatch');
      patch.dataset.color = one.colour;
      patch.setAttribute('aria-hidden', 'true');
      line.append(patch, one.text);
    });
    return line;
  }

  /* -------------------------------------------------------------- the page */

  function create(input) {
    const T = input.T;
    const doc = root.document;
    const shell = input.shell;
    const shellRoot = input.shellRoot;
    const reading = input.reading;
    const entrance = input.entrance;
    let storage = null;
    try { storage = root.sessionStorage; } catch (_error) { /* Storage may be denied. */ }
    const store = createStore(storage);

    let shown = null;       // the committed reading: { key, hash, href, state, title, runtime, debug }
    let place = null;       // where the reader last was in it
    let swapped = null;     // that place, taken just before the reading was replaced
    let hadFocus = false;
    let failed = null;      // the request that did not open: { hash, moved }
    let busy = false;
    let untouched = null;   // the place just restored, until the reader moves
    let linkedHere = false; // the requested address names the passage under the reader's eyes
    let layoutWidth = doc.documentElement.clientWidth;
    let idleTimer = null;
    let resizeTimer = null;
    let slowTimer = null;

    if ('scrollRestoration' in root.history) root.history.scrollRestoration = 'manual';

    /* One region speaks for the reader: the date, the celebration, a notice. */
    const status = T.el('p', 'visually-hidden reader-status');
    status.setAttribute('role', 'status');
    status.setAttribute('aria-live', 'polite');
    shellRoot.querySelectorAll('.action-state[aria-live]').forEach(function (node) {
      node.removeAttribute('aria-live');
    });
    const notice = T.el('div', 'reader-notice');
    notice.hidden = true;
    shellRoot.append(status, notice);

    function announce(text) { if (text && status.textContent !== text) status.textContent = text; }

    function button(label, action, primary) {
      const node = T.el('button', primary ? 'reader-recovery is-primary' : 'reader-recovery', label);
      node.type = 'button';
      node.addEventListener('click', action);
      return node;
    }

    function showNotice(text, actions) {
      const hadNoticeFocus = notice.contains(doc.activeElement);
      const row = T.el('div', 'reader-recovery-actions');
      (actions || []).forEach(function (one, index) { row.appendChild(button(one[0], one[1], index === 0)); });
      notice.replaceChildren(T.el('p', null, text));
      if (row.childNodes.length) notice.appendChild(row);
      notice.hidden = false;
      if (hadNoticeFocus) (notice.querySelector('button') || reading).focus({ preventScroll: true });
      announce(text);
    }

    function clearNotice() {
      if (notice.contains(doc.activeElement)) reading.focus({ preventScroll: true });
      notice.hidden = true;
      notice.replaceChildren();
    }

    /* ---- where the reader is ---- */

    function nodeAt(id) {
      return Array.from(reading.querySelectorAll('[data-semantic-location]')).find(function (node) {
        return node.dataset.semanticLocation === id;
      }) || null;
    }

    /** The passage under the reading line, and how far down it the line falls. */
    function capture() {
      const at = shell.captureSemanticLocation();
      const node = at.kind === 'event' && nodeAt(at.id);
      if (!node) return { kind: at.kind === 'event' ? 'top' : at.kind, id: null };
      const box = node.getBoundingClientRect();
      return { kind: 'event', id: at.id,
        part: Number(((shell.readingLine() - box.top) / Math.max(1, box.height)).toFixed(4)) };
    }

    function apply(target) {
      if (!target) return false;
      if (target.kind !== 'event') return jump(target.kind === 'end' ? doc.documentElement.scrollHeight : 0);
      const node = nodeAt(target.id);
      if (!node) return false;
      if (!Number.isFinite(target.part)) return shell.restoreSemanticLocation(target);
      const box = node.getBoundingClientRect();
      return jump(root.scrollY + box.top + target.part * box.height - shell.readingLine());
    }

    /** At once: the page's smooth scrolling is for moves the reader asks for. */
    function jump(top) {
      root.scrollTo({ top: Math.max(0, top), behavior: 'instant' });
      shell.refreshLocation();
      return true;
    }

    /** Take the reader to a part they just asked for, once the page has settled. */
    function goTo(node, focus) {
      untouched = null;
      root.requestAnimationFrame(function () {
        if (!node.isConnected) return;
        node.scrollIntoView({ block: 'start', behavior: 'instant' });
        if (focus) focus.focus({ preventScroll: true });
      });
    }

    /**
     * True between a turn of the screen and its resize event. A scrollbar that
     * comes with a longer page narrows the text too, but sends no such event.
     */
    function turned() {
      const width = doc.documentElement.clientWidth;
      if (Math.abs(width - layoutWidth) > 24) return true;
      layoutWidth = width;
      return false;
    }

    /** Store the place, unless the page is only settling after a rotation. */
    function keepPlace() {
      root.clearTimeout(idleTimer);
      idleTimer = null;
      if (!shown || resizeTimer || turned()) return;
      place = capture();
      store.set(shown.key, place);
    }

    root.addEventListener('scroll', function () {
      if (!shown || resizeTimer) return;
      root.clearTimeout(idleTimer);
      idleTimer = root.setTimeout(function () {
        keepPlace();
        if (failed && failed.at !== null && Math.abs(root.scrollY - failed.at) > 40) stay(true);
      }, 140);
    }, { passive: true });
    root.addEventListener('pagehide', keepPlace);
    doc.addEventListener('visibilitychange', function () {
      if (doc.visibilityState === 'hidden') keepPlace();
    });
    ['wheel', 'touchmove', 'keydown', 'pointerdown'].forEach(function (type) {
      root.addEventListener(type, function () { untouched = null; }, { passive: true, capture: true });
    });

    // Turning the phone lays every line out again, so the pixel offset no longer
    // means the same words: go back to the passage instead.
    root.addEventListener('resize', function () {
      const width = doc.documentElement.clientWidth;
      if (!resizeTimer && width === layoutWidth) return;
      layoutWidth = width;
      if (!shown || !place) return;
      root.clearTimeout(idleTimer);
      root.clearTimeout(resizeTimer);
      apply(place);
      resizeTimer = root.setTimeout(function () {
        resizeTimer = null;
        layoutWidth = doc.documentElement.clientWidth;
        apply(place);
      }, 220);
    });
    // Web fonts can arrive after the place is restored and move every line.
    if (doc.fonts && doc.fonts.addEventListener) {
      doc.fonts.addEventListener('loadingdone', function () { if (untouched) apply(untouched); });
    }

    /* ---- the address ---- */

    function known(hash) {
      const parsed = input.Contract.parseLegacy(entrance, hash, { variantKeys: input.variantKeys() });
      return parsed.present.length > 0 || (input.extraKeys || []).some(function (key) {
        return params(hash).has(key);
      });
    }

    /**
     * A page fragment, such as a skip link's `#main-content`, is not a reading.
     * While a Mass is on screen its address is put back and nothing re-renders.
     */
    function ignoresAddress() {
      if (!shown || known(root.location.hash)) return false;
      root.history.replaceState(shown.state, '', shown.href);
      return true;
    }

    /** Drop page fragments from a parsed address so they never reach a later one. */
    function withoutFragments(parsed) {
      const raw = String(root.location.hash);
      parsed.unknown = (parsed.unknown || []).filter(function (row) {
        return row.value !== '' || (raw.indexOf('=') >= 0 && row.key !== 'main-content' &&
          !doc.getElementById(row.key));
      });
      return parsed;
    }

    function requestedDate() {
      const date = params(root.location.hash).get('date');
      return date && input.Contract.strictDate(date) ? date : null;
    }

    function go(hash) {
      root.history.pushState(null, '', root.location.pathname + root.location.search + hash);
      input.render();
    }

    /* ---- one render ---- */

    /**
     * Start a render. True means a reading is on screen and stays there, dimmed,
     * until its replacement is ready; false means the page has nothing to keep.
     */
    function begin() {
      failed = null;
      clearNotice();
      root.clearTimeout(slowTimer);
      busy = true;
      if (!shown) return false;
      if (shell.openSurface() && !sameSelection(entrance, shown.hash, root.location.hash)) {
        shell.close({ restoreFocus: false });
      }
      Object.assign(input.runtime, shown.runtime);
      reading.setAttribute('aria-busy', 'true');
      reading.dataset.readerHeld = 'true';
      const linked = nodeAt(params(root.location.hash).get('location'));
      const box = linked && linked.getBoundingClientRect();
      linkedHere = Boolean(box && box.top <= shell.readingLine() + 1 && box.bottom >= shell.readingLine());
      const wanted = input.describe(root.location.hash);
      slowTimer = root.setTimeout(function () {
        if (busy) showNotice('Opening ' + (wanted || 'the selection') + '…');
      }, 600);
      return true;
    }

    function finish() {
      busy = false;
      root.clearTimeout(slowTimer);
      delete reading.dataset.readerHeld;
    }

    /** Take the place just before the reading is replaced. */
    function beforeSwap() {
      hadFocus = reading.contains(doc.activeElement);
      if (!shown) return;
      if (!resizeTimer) place = capture();
      swapped = place;
      store.set(shown.key, place);
    }

    /**
     * Record the committed reading and put the reader back where they were.
     * `asked` is a place this navigation chose, or with `back` the one the
     * browser's history kept; `linked` is the address's own.
     * Returns true when the place is settled here, false when the caller's
     * ordinary jump to that place should run.
     */
    function settle(options) {
      const held = options || {};
      const hash = root.location.hash;
      const key = selectionKey(entrance, hash);
      const same = Boolean(shown && shown.key === key);
      const first = !shown;
      const resumed = Boolean(root.history.state && root.history.state.readerPlace);
      const mine = same ? swapped : store.get(key);
      const linked = held.linked || null;
      const wasLinked = shown && shown.linked;
      if (hadFocus && !reading.contains(doc.activeElement) && !shell.openSurface()) {
        reading.focus({ preventScroll: true });
      }
      hadFocus = false;
      // The page is folded and labelled before a place on it is measured.
      if (T.composeReading) T.composeReading(reading);
      finish();
      clearNotice();
      if (shell.openSurface() && !same) shell.close({ restoreFocus: false, restoreScroll: false });
      const mode = input.runtime.normalized && input.runtime.normalized.state.requestedMode || null;
      const changed = !same || shown.mode !== mode;
      root.history.replaceState(Object.assign({}, root.history.state, { readerPlace: true }), '', root.location.href);
      shown = { key: key, hash: hash, href: root.location.href, state: root.history.state,
        title: input.title(), mode: mode, linked: linked && linked.id,
        runtime: pick(input.runtime, RUNTIME_KEYS), debug: pick(input.debug, DEBUG_KEYS) };
      let handled = false;
      if (held.back && (held.asked || linked)) {
        handled = (!same || samePlace(mine, held.asked || linked)) && apply(mine);
      } else if (held.asked) {
        handled = samePlace(mine, held.asked) && apply(mine);
      } else if (linked && !(same && (linked.id === wasLinked || linkedHere)) &&
          !(first && resumed && mine)) {
        handled = false;
      } else {
        handled = apply(mine) || (!linked && jump(0));
      }
      if (changed) announce(input.announcement());
      root.clearTimeout(idleTimer);
      idleTimer = root.setTimeout(keepPlace, 140);
      if (handled && mine) { place = mine; untouched = mine; }
      return handled;
    }

    function pick(source, keys) {
      const held = {};
      keys.forEach(function (key) {
        if (Object.prototype.hasOwnProperty.call(source, key)) held[key] = source[key];
      });
      return held;
    }

    /* ---- when a request does not open ---- */

    /** Put the shown Mass's own address back; the request can still be retried. */
    function stay(quietly) {
      if (!shown || !failed) return;
      failed.at = null;
      root.history.replaceState(shown.state, '', shown.href);
      input.sync();
      if (!quietly) { failed = null; clearNotice(); announce('Still reading ' + shown.title + '.'); }
    }

    function retry() {
      const hash = failed ? failed.hash : root.location.hash;
      if (hash !== root.location.hash) { go(hash); return; }
      input.render();
    }

    function problemText(error, missal) {
      const problem = loadProblem(error, root.navigator && root.navigator.onLine === false);
      const years = problem.kind === 'uncovered' && publishedYears(input.runtime.manifests &&
        input.runtime.manifests.rubricsIndex, missal || problem.calendar);
      if (years) problem.text += ' It covers ' + years.first + ' to ' + years.last + '.';
      return problem;
    }

    /**
     * A request that could not load. With a Mass on screen, that Mass stays and a
     * notice says so; true means the caller has nothing to render.
     */
    function keepAfterFailure(error) {
      if (!shown) return false;
      const problem = problemText(error);
      finish();
      Object.assign(input.runtime, shown.runtime);
      Object.assign(input.debug, shown.debug);
      failed = { hash: root.location.hash, at: root.scrollY, kind: problem.kind };
      const wanted = input.describe(failed.hash);
      // Two books beside each other are not what stands here, so the address
      // says at once what does. Another day's stays, to be tried again.
      const compared = params(failed.hash).get('mode') === 'compare';
      if (shell.openSurface()) shell.close();
      reading.setAttribute('aria-busy', 'false');
      if (compared) stay(true);
      else input.sync();
      const again = problem.kind === 'uncovered' ? [] : [['Try again', retry]];
      showNotice((wanted ? displayName(wanted) : 'That selection') + ' could not be opened. ' + problem.text +
        ' You are still reading ' + shown.title + '.', again.concat([['Keep reading this Mass', function () { stay(false); }]]));
      return true;
    }

    root.addEventListener('online', function () {
      if (!failed) return;
      if (shown && failed.at === null) {
        showNotice('The connection is back.', [['Open ' + (input.describe(failed.hash) || 'the other selection'), retry],
          ['Keep reading this Mass', function () { failed = null; clearNotice(); }]]);
      } else retry();
    });

    /**
     * The page shown when there is no reading to keep: what is wrong, in plain
     * words, and the ways on. The technical account stays, folded.
     */
    function refusal(options) {
      const held = options || {};
      const hash = root.location.hash;
      const section = T.el('section', 'candidate-failure');
      const actions = T.el('div', 'reader-recovery-actions');
      const previous = shown;
      finish();
      clearNotice();
      shown = null;
      place = null;
      if (held.load) {
        const problem = problemText(held.load);
        failed = { hash: hash, at: 0, kind: problem.kind };
        section.append(T.el('h2', null, 'This Mass could not be opened'), T.el('p', null, problem.text));
        if (problem.kind !== 'uncovered') actions.appendChild(button('Try again', retry, true));
      } else {
        const keys = refusedKeys(held.errors, hash);
        section.appendChild(T.el('h2', null, held.heading || 'This link cannot be opened as it stands'));
        keys.forEach(function (key) {
          section.appendChild(T.el('p', null, refusalSentence(key, params(hash).get(key))));
        });
        if (!keys.length) section.appendChild(T.el('p', null, held.explanation ||
          'Part of this selection does not fit the rest of it.'));
        if (keys.length) {
          const wanted = keys.indexOf('date') < 0 && keys.indexOf('missal') < 0 && input.describe(hash);
          actions.appendChild(button(wanted
            ? 'Open ' + wanted + ' without that setting' : 'Remove the part we don’t recognise',
          function () { go(hashWithout(hash, keys)); }, true));
        }
      }
      if (previous) {
        actions.appendChild(button('Return to ' + previous.title, function () { go(previous.hash); }));
      }
      actions.appendChild(button(input.homeLabel, function () { go(''); }, !actions.childNodes.length));
      section.appendChild(actions);
      if ((held.errors || []).length) {
        const technical = T.el('details', 'reader-refusal-detail');
        technical.append(T.el('summary', null, 'Technical details'), T.el('p', null, held.explanation ||
          'Nothing was substituted for the part that was refused.'));
        const list = T.el('ul');
        held.errors.forEach(function (error) {
          list.appendChild(T.el('li', null, (error.path ? error.path + ': ' : '') + (error.message || String(error))));
        });
        technical.appendChild(list);
        section.appendChild(technical);
      }
      announce(section.querySelector('h2').textContent + '. ' +
        Array.from(section.querySelectorAll(':scope > p')).map(function (row) { return row.textContent; }).join(' '));
      return section;
    }

    /** Refill a sheet without losing the control the reader was using. */
    function refill(container, fill) {
      const active = container.contains(doc.activeElement) ? doc.activeElement : null;
      const mark = active && { id: active.id, tag: active.tagName, text: active.textContent, name: active.name };
      fill();
      if (!active || active.isConnected && container.contains(active)) return;
      const next = mark.id && doc.getElementById(mark.id) ||
        Array.from(container.querySelectorAll(mark.tag)).find(function (node) {
          return node.textContent === mark.text && node.name === mark.name;
        }) || container.querySelector('button, a[href], input, select, summary');
      if (next) next.focus({ preventScroll: true });
    }

    return Object.freeze({
      announce: announce, begin: begin, goTo: goTo, beforeSwap: beforeSwap, settle: settle, refusal: refusal,
      keepAfterFailure: keepAfterFailure, ignoresAddress: ignoresAddress, withoutFragments: withoutFragments,
      requestedDate: requestedDate, refill: refill,
      isBusy: function () { return busy; },
      /** Whether the address names a Mass that never came on screen. */
      unseen: function () { return busy || Boolean(failed && failed.at !== null); },
      atTop: function () { return root.scrollY <= 8; },
      shown: function () { return shown; }
    });
  }

  /** A required module is absent: say so, and never show a Mass with words missing. */
  function moduleFailure() {
    const doc = root.document;
    const reading = doc.getElementById('reader-document');
    const heading = doc.querySelector('.reader-identity h1');
    const note = doc.createElement('p');
    note.setAttribute('role', 'alert');
    note.textContent = 'Part of this reader did not load, so the Mass is not shown rather than shown ' +
      'incomplete. Check the connection, then reload the page.';
    const again = doc.createElement('button');
    again.type = 'button';
    again.className = 'reader-recovery is-primary';
    again.textContent = 'Reload the page';
    again.addEventListener('click', function () { root.location.reload(); });
    reading.replaceChildren(note, again);
    reading.setAttribute('aria-busy', 'false');
    if (heading) heading.textContent = 'The reader did not load';
  }

  return Object.freeze({
    colourNode: colourNode, colourText: colourText, coloursOf: coloursOf, eitherColour: eitherColour,
    create: create, createStore: createStore, displayName: displayName, hashWithout: hashWithout,
    LANDMARKS: LANDMARKS, loadProblem: loadProblem, moduleFailure: moduleFailure, publishedYears: publishedYears,
    refusedKeys: refusedKeys, sameSelection: sameSelection, selectionKey: selectionKey,
    withLandmarks: withLandmarks
  });
}));
