/* ===========================================================================
 * One track of the reading plan, read as a course
 * ===========================================================================
 *
 * A track is a tier — `landmarks`, `story`, `full-account` — and this page is
 * the whole of it: an orientation, twelve periods, and the readings in order.
 * It is not a lookup tool with a dropdown of tiers. A reader arrives at a
 * track, is told
 * what it is, how long it takes and what it refuses to include, and then walks
 * it, always able to say where they are.
 *
 * THREE VIEWS, ONE PAGE, NO PRE-RENDERING
 *
 *   orientation   the track: what it is, its pace, its omissions, its periods
 *   period        one period: its summary and its readings in sequence
 *   reading       one reading: its note, its text, and its neighbours
 *
 * They are views and not files. 365 readings times three tracks times every
 * translation is a number that grows every time the plan changes; the shared
 * machinery's header says why that was refused, and this page does not
 * reintroduce it. Every view is instead addressable through the hash, so a
 * reading can be bookmarked, linked and shared exactly as a file could:
 *
 *   #tier=story                              the orientation
 *   #tier=story&period=exile                 one period
 *   #tier=story&reading=47&bible=douay-rheims       one reading
 *
 * The tier is the plan's own id and not a description of it. All three lines
 * above named a tier `narrative`, which no plan has ever offered: every link
 * built from this header landed on whatever track the page fell back to, and
 * the page then said so in words about a track the reader had not named.
 *
 * Nothing in this file re-implements the shared machinery: the chapter cache,
 * the numbering-aware loci, the four failure renderings, the render token and
 * the hash mechanics are all ../shared/browser-core.js. What is here is the
 * vocabulary of a course — tracks, periods, position, continuity — and the
 * plan's own arithmetic is in plan-model.js, which the front door shares.
 *
 *   ?data=<root>   where the corpus lives (default ../browse; ?data=fixture
 *                  serves the sample corpus in ../fixture)
 *   ?plan=<id>     which plan to read (default: narrative-spine)
 * ======================================================================== */

'use strict';

(function () {
  const T = window.Triptych;
  const P = window.ScripturePlan;
  const es = T.spanish;
  const of = es ? ' de ' : ' of ';
  const inTrack = es ? ' en ' : ' in ';
  const readingLabel = es ? 'Lectura ' : 'Reading ';
  const periodLabel = es ? 'Período ' : 'Period ';
  const beginLabel = es ? 'Empezar por la lectura 1 — ' : 'Begin at reading 1 — ';

  const state = {
    bibles: [],
    bibleId: null,
    plan: null,
    tier: null,
    view: 'orient',
    readingKey: null,
    periodKey: null,
    // A one-off explanation owed to the reader when a track substitution or
    // narrowing occurred. Consumed by the next render.
    notice: null,
    noticeActions: null,
    // A fail-closed refusal for an invalid or out-of-tier deep link.
    refusal: null
  };

  const trackSelect = document.getElementById('track-select');
  const readingSelect = document.getElementById('reading-select');
  const bibleSelect = document.getElementById('bible-select');
  const prevButton = document.getElementById('prev-button');
  const nextButton = document.getElementById('next-button');
  const content = document.getElementById('reading');
  const controls = document.getElementById('controls');
  const trackChrome = document.getElementById('track-chrome');
  const mobileBar = document.getElementById('mobile-bar');
  const mobilePrev = document.getElementById('mobile-prev');
  const mobileNext = document.getElementById('mobile-next');
  const mobilePosition = document.getElementById('mobile-position');
  const mobileOptionsToggle = document.getElementById('mobile-options-toggle');
  const rail = document.getElementById('rail');
  const railList = document.getElementById('rail-list');
  const trackName = document.getElementById('track-name');
  const trackLede = document.getElementById('track-lede');
  const planLink = document.getElementById('plan-link') ||
    document.querySelector('.breadcrumb a:last-of-type');
  let printReady = false;
  let lastRenderedTarget = null;
  let paragraphsIndexPromise = null;
  const paragraphCache = new Map();
  const paragraphPacks = T.createPackLoader(8);

  const printing = T.bindPrint({
    root: content,
    host: document.querySelector('.page-header'),
    label: es ? 'Imprimir la vista actual' : 'Print selected view',
    ready: () => printReady,
    identity: () => document.title + (state.view === 'reading' && currentBible()
      ? ' — ' + currentBible().label : '')
  });

  function isNarrowViewport() {
    return typeof window.matchMedia === 'function' &&
      window.matchMedia('(max-width: 47.5rem)').matches;
  }

  function reducedMotion() {
    return typeof window.matchMedia === 'function' &&
      window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }

  /* ------------------------------------------------------------------------
   * Paragraph breaks — loaded lazily from structure/paragraphs/, never fatal
   * --------------------------------------------------------------------- */

  function loadParagraphsIndex() {
    if (!paragraphsIndexPromise) {
      paragraphsIndexPromise = T.loadJSON('structure/paragraphs/index.json').then(
        (file) => (file && typeof file === 'object' ? file : null),
        () => null
      );
    }
    return paragraphsIndexPromise;
  }

  function loadChapterParagraphs(index, bibleId, book, chapter) {
    const target = P.paragraphTarget(index, bibleId, book, chapter);
    if (!target) return Promise.resolve(null);
    if (target.packed) {
      return paragraphPacks.load(target.path).then(
        (pack) => {
          if (!pack || typeof pack !== 'object' || !Object.prototype.hasOwnProperty.call(pack, target.key)) {
            return null;
          }
          const entry = pack[target.key];
          return entry && entry.breaks && typeof entry.breaks === 'object' ? entry.breaks : null;
        },
        () => null
      );
    }
    const path = target.path;
    if (paragraphCache.has(path)) return paragraphCache.get(path);
    const pending = T.loadJSON(path).then(
      (file) => (file && file.breaks && typeof file.breaks === 'object' ? file.breaks : null),
      (error) => {
        if (error instanceof T.NotFound) return null;
        if (paragraphCache.get(path) === pending) paragraphCache.delete(path);
        return null;
      }
    );
    paragraphCache.set(path, pending);
    return pending;
  }

  async function fetchParagraphsFor(bible, chapters) {
    const index = await loadParagraphsIndex();
    const map = new Map();
    if (!index || !chapters || !chapters.length) return map;
    const loaded = await Promise.all(
      chapters.map((needed) => loadChapterParagraphs(index, bible.id, needed.book, needed.chapter))
    );
    chapters.forEach((needed, i) => {
      if (loaded[i]) map.set(needed.book + '|' + needed.chapter, loaded[i]);
    });
    return map;
  }

  /* ------------------------------------------------------------------------
   * Where we are
   * --------------------------------------------------------------------- */

  function currentTrack() {
    return P.track(state.plan, state.tier);
  }

  function currentEntry() {
    if (!state.readingKey) return null;
    return P.entryAt(currentTrack(), state.readingKey);
  }

  function currentPeriod() {
    if (state.view === 'reading') {
      const entry = currentEntry();
      return entry ? entry.period : null;
    }
    if (state.view === 'period' && state.periodKey) {
      return P.periodAt(currentTrack(), state.periodKey);
    }
    return null;
  }

  function currentBible() {
    return state.bibles.find((bible) => bible.id === state.bibleId) || null;
  }

  function editionForPage(bible) {
    if (!es) return bible;
    const labels = {
      'douay-rheims-american-1899': 'Douay-Rheims (edición estadounidense de 1899)',
      'clementine-vulgate': 'Vulgata clementina',
      'world-english-bible-catholic': 'World English Bible, edición católica',
      'king-james-version': 'King James, con apócrifos',
      'revised-version-1895': 'Revised Version, con apócrifos'
    };
    return { ...bible, label: labels[bible.id] || bible.label };
  }

  function nearestEarlierIn(view, order) {
    const wanted = Number(order);
    if (!Number.isFinite(wanted)) return null;
    let nearest = null;
    for (const entry of view.readings) {
      if (entry.order <= wanted) nearest = entry;
    }
    return nearest;
  }

  /* ------------------------------------------------------------------------
   * Addresses
   *
   * Every internal link is an ordinary href built here, and every link the page
   * writes into the hash is built from the same pairs, so that a link a reader
   * copies out of the address bar and a link they copy off the page are the
   * same link.
   * --------------------------------------------------------------------- */

  function hashPairs(over) {
    const at = {
      tier: state.tier,
      view: state.view,
      reading: state.readingKey,
      period: state.periodKey,
      bible: state.bibleId
    };
    if (over) for (const key of Object.keys(over)) at[key] = over[key];

    const pairs = [['tier', at.tier]];
    if (at.view === 'reading') pairs.push(['reading', at.reading]);
    else if (at.view === 'period') pairs.push(['period', at.period]);
    pairs.push(['bible', at.bible]);
    return pairs;
  }

  function href(over) {
    const parts = [];
    for (const [key, value] of hashPairs(over)) {
      if (value === null || value === undefined || value === '') continue;
      parts.push(key + '=' + encodeURIComponent(value));
    }
    return '#' + parts.join('&');
  }

  function link(text, over, className) {
    const anchor = T.el('a', className || null, text);
    anchor.href = href(over);
    return anchor;
  }

  // Share the precise place, including an invalid citation. Only a language's
  // default edition follows the switch. An explicitly different one travels.
  function syncLanguageLinks() {
    for (const anchor of document.querySelectorAll('.language-switch a[hreflang]')) {
      const target = new URL(anchor.href, window.location.href);
      const params = T.readHash();
      const language = anchor.getAttribute('hreflang');
      if (params.get('bible') === P.defaultBible) {
        params.set('bible', language === 'es-US' ? 'torres-amat' : 'douay-rheims');
      }
      target.search = window.location.search;
      target.hash = params.toString();
      anchor.href = target.href;
    }
  }

  /* ------------------------------------------------------------------------
   * Controls & mobile bar
   * --------------------------------------------------------------------- */

  function setSelectUnavailable(select, text) {
    T.clear(select);
    const opt = T.el('option', null, text);
    opt.value = '';
    select.appendChild(opt);
    select.disabled = true;
  }

  function failBoot(message) {
    trackName.textContent = es ? 'Plan de lectura no disponible' : 'Reading plan unavailable';
    trackLede.textContent = es ? 'No se pudo cargar el plan de lectura.' : 'The reading plan could not be loaded.';
    for (const control of [trackSelect, readingSelect, bibleSelect]) {
      setSelectUnavailable(control, es ? 'No disponible' : 'Unavailable');
    }
    prevButton.disabled = true;
    nextButton.disabled = true;
    if (rail) rail.hidden = true;
    if (mobileBar) mobileBar.hidden = true;
    T.fail(message);
  }

  function fillTrackSelect() {
    // The name alone. The reading count is a fact about the track a reader
    // wants once they are in it, and the page states it below; repeating it in
    // the control makes three long options out of three short ones.
    T.fillSelect(trackSelect, P.tiers(state.plan).map((tier) => ({
      value: tier,
      label: P.track(state.plan, tier).label
    })));
    if (state.tier) trackSelect.value = state.tier;
  }

  function fillReadingSelect() {
    // The plan's own order, grouped by period. Never sorted by title: the plan
    // is a sequence, and its sequence is the point of it. Each option carries
    // its biblical reference directly so mobile and keyboard readers see it.
    T.fillSelect(readingSelect, currentTrack().readings.map((entry) => ({
      value: entry.key,
      label: entry.index + '. ' + entry.title +
        (entry.reference ? ' — ' + entry.reference : ''),
      group: entry.period.label,
      title: entry.reference
    })));
    const placeholder = T.el('option', null,
      es ? '— Introducción / elegir una lectura —' : '— Orientation / choose a reading —');
    placeholder.value = '';
    readingSelect.insertBefore(placeholder, readingSelect.firstChild);
    readingSelect.value = state.view === 'reading' && state.readingKey
      ? state.readingKey
      : '';
  }

  function syncMobileChrome() {
    if (!mobileBar) return;
    if (trackChrome && mobileOptionsToggle) {
      mobileOptionsToggle.setAttribute('aria-expanded', String(Boolean(trackChrome.open)));
    }
    const view = state.plan && state.tier ? currentTrack() : null;
    if (!view || state.view === 'refusal') {
      mobileBar.hidden = true;
      return;
    }
    if (state.view === 'reading') {
      const entry = currentEntry();
      mobileBar.hidden = false;
      mobilePosition.textContent = entry
        ? readingLabel + entry.index + ' / ' + view.count
        : view.label;
      mobilePrev.disabled = prevButton.disabled;
      mobileNext.disabled = nextButton.disabled;
    } else if (state.view === 'period') {
      const period = currentPeriod();
      mobileBar.hidden = false;
      mobilePosition.textContent = period
        ? periodLabel + period.index + ' / ' + period.total
        : view.label;
      mobilePrev.disabled = prevButton.disabled;
      mobileNext.disabled = nextButton.disabled;
    } else {
      mobileBar.hidden = true;
      return;
    }
    mobilePrev.setAttribute('aria-label', prevButton.getAttribute('aria-label'));
    mobileNext.setAttribute('aria-label', nextButton.getAttribute('aria-label'));
  }

  function syncControls() {
    const view = currentTrack();
    if (state.tier) trackSelect.value = state.tier;
    readingSelect.value = state.view === 'reading' && state.readingKey
      ? state.readingKey
      : '';
    if (state.bibleId) bibleSelect.value = state.bibleId;

    // The step buttons step through whatever the reader is looking at: readings
    // inside a reading, periods inside a period. On the orientation or refusal
    // there is no sequence to step through, and saying so beats a button that does nothing.
    let at = -1;
    let total = 0;
    let unit = '';
    if (state.view === 'reading') {
      const entry = currentEntry();
      at = entry ? entry.index - 1 : -1;
      total = view.count;
      unit = 'reading';
    } else if (state.view === 'period') {
      const period = currentPeriod();
      at = period ? period.index - 1 : -1;
      total = view.periods.length;
      unit = 'period';
    }

    prevButton.disabled = at <= 0;
    nextButton.disabled = at < 0 || at >= total - 1;
    const noun = unit === 'reading' ? 'Lectura' : 'Período';
    prevButton.setAttribute('aria-label', es ? (unit ? noun + ' anterior' : 'Anterior')
      : unit ? 'Previous ' + unit : 'Previous');
    nextButton.setAttribute('aria-label', es ? (unit ? noun + ' siguiente' : 'Siguiente')
      : unit ? 'Next ' + unit : 'Next');
    syncMobileChrome();
  }

  /* ------------------------------------------------------------------------
   * The period rail — the map, on screen whatever the reader is looking at
   * --------------------------------------------------------------------- */

  function renderRail(view) {
    T.clear(railList);
    const here = currentPeriod();

    for (const period of view.periods) {
      const item = T.el('li', 'rail-item');
      const anchor = link('', { view: 'period', period: period.key }, 'rail-link');

      // Keep the period number in the accessible name (WCAG 2.5.3 Label in Name).
      anchor.appendChild(T.el('span', 'rail-num', String(period.index)));
      anchor.appendChild(T.el('span', 'visually-hidden', '. '));
      anchor.appendChild(T.el('span', 'rail-label', period.label));

      const done = P.periodReadCount(period);
      const count = done + (es ? (done === 1 ? ' leída' : ' leídas') : ' read');
      anchor.appendChild(T.el('span', 'visually-hidden',
        ', ' + P.plural(period.readings.length, 'reading') +
        (done > 0 ? ', ' + count : '')));
      anchor.setAttribute('title',
        period.index + '. ' + period.label + ' — ' +
        P.plural(period.readings.length, 'reading') +
        (done > 0 ? ' (' + count + ')' : ''));

      if (here && here.key === period.key) {
        item.classList.add('is-here');
        anchor.setAttribute('aria-current', 'true');
      } else if (here && period.index < here.index) {
        item.classList.add('is-earlier');
      }
      if (done > 0 && done >= period.readings.length) {
        item.classList.add('is-complete');
      } else if (done > 0) {
        item.classList.add('is-partial');
      }

      item.appendChild(anchor);
      railList.appendChild(item);
    }
    rail.hidden = false;
  }

  /* ------------------------------------------------------------------------
   * Shared furniture
   * --------------------------------------------------------------------- */

  function crumbs(view, here) {
    const nav = T.el('nav', 'crumbs');
    nav.setAttribute('aria-label', es ? 'Ruta de navegación' : 'Breadcrumb');
    nav.appendChild(link(P.trackPhrase(view, { capitalize: true }), { view: 'orient' }, 'crumb'));
    if (here) {
      const sep = T.el('span', 'crumb-sep', '›');
      sep.setAttribute('aria-hidden', 'true');
      nav.appendChild(sep);
      nav.appendChild(link(here.label, { view: 'period', period: here.key }, 'crumb'));
    }
    return nav;
  }

  function heading(level, text, className) {
    return T.el(level, className || 'view-title', text);
  }

  function section(title) {
    const node = T.el('section', 'orient-block');
    node.appendChild(T.el('h3', 'orient-title', title));
    return node;
  }

  function renderNotice(container) {
    if (!state.notice) return;
    container.appendChild(T.el('p', 'diverted', state.notice));
    if (state.noticeActions && state.noticeActions.length) {
      const actions = T.el('p', 'diverted-actions');
      state.noticeActions.forEach((act, index) => {
        if (index > 0) actions.appendChild(document.createTextNode(' · '));
        actions.appendChild(link(act.label, act.over));
      });
      container.appendChild(actions);
    }
    state.notice = null;
    state.noticeActions = null;
  }

  function renderRefusal(view, refusal) {
    content.appendChild(crumbs(view, null));
    const block = T.el('section', 'refusal-block');
    block.appendChild(heading('h2', refusal.heading ||
      (es ? 'Pasaje no disponible' : 'Cited passage not available'), 'entry-title'));
    block.appendChild(T.notice(refusal.message));
    if (refusal.actions && refusal.actions.length) {
      const list = T.el('ul', 'refusal-actions');
      for (const act of refusal.actions) {
        const li = T.el('li');
        li.appendChild(link(act.label, act.over, 'refusal-link'));
        list.appendChild(li);
      }
      block.appendChild(list);
    }
    content.appendChild(block);

    document.title = (refusal.heading || (es ? 'No se encontró' : 'Not found')) + ' — ' +
      P.trackPhrase(view, { capitalize: true }) + ' · Triptych';
    T.statusLine(refusal.message);
  }

  /* ------------------------------------------------------------------------
   * The orientation
   * --------------------------------------------------------------------- */

  function figuresLine(view) {
    const parts = [
      P.plural(view.count, 'reading'),
      P.plural(view.chapters, 'chapter'),
      P.plural(view.books, 'book')
    ];
    const done = P.readCount(view);
    if (done > 0) parts.push(P.progress(done, view.count));
    return parts.join(' · ');
  }

  function nestingLine(view) {
    const all = P.tiers(state.plan).map((tier) => P.track(state.plan, tier));
    const at = all.findIndex((held) => held.tier === view.tier);
    const wider = all.slice(at + 1);
    if (es) {
      const total = all[all.length - 1].count;
      const description = wider.length
        ? 'Este nivel incluye ' + view.count + ' de las ' + total + ' lecturas del plan. ' +
          wider.map((held) => '«' + held.label + '» incluye ' + held.count +
            ' (' + (held.count - view.count) + ' más).').join(' ')
        : 'Este nivel incluye las ' + total + ' lecturas del plan.';
      return description + ' El plan es una selección de la Biblia. Aquí se explica qué queda fuera de los tres niveles.';
    }
    if (!wider.length) {
      return 'This is the fullest of the plan\'s tracks: nothing the plan holds ' +
        'is kept back from it. The plan itself is still an abridgement, and ' +
        'what follows is its own account of what it does not read at any depth.';
    }
    const said = wider.map((held) => {
      return P.trackPhrase(held) + ' reads ' + held.count +
        ', ' + (held.count - view.count) + ' more than this one';
    });
    return 'This track holds ' + view.count + ' of the plan\'s ' +
      all[all.length - 1].count + ' readings: ' + said.join(', and ') +
      '. Beyond that, the plan itself is an abridgement, and what follows is ' +
      'its own account of what it does not read at any depth.';
  }

  function pacingTable(view) {
    const table = T.el('table', 'pacing');
    const caption = T.el('caption', 'visually-hidden',
      es ? 'Duración del nivel «' + view.label + '» según el ritmo de lectura' :
      'How long ' + P.trackPhrase(view) + ' takes at three paces');
    table.appendChild(caption);

    const head = T.el('thead');
    const headRow = T.el('tr');
    const pace = T.el('th', null, es ? 'Ritmo' : 'Pace');
    pace.setAttribute('scope', 'col');
    const takes = T.el('th', null, es ? 'Duración' : 'Finishes in');
    takes.setAttribute('scope', 'col');
    headRow.appendChild(pace);
    headRow.appendChild(takes);
    head.appendChild(headRow);
    table.appendChild(head);

    const body = T.el('tbody');
    for (const row of P.pacing(view.count)) {
      const line = T.el('tr');
      const label = T.el('th', null, row.pace);
      label.setAttribute('scope', 'row');
      line.appendChild(label);
      line.appendChild(T.el('td', null, row.takes));
      body.appendChild(line);
    }
    table.appendChild(body);
    return table;
  }

  function contentsList(view) {
    const list = T.el('ol', 'contents');
    for (const period of view.periods) {
      const item = T.el('li', 'contents-item');

      const head = T.el('p', 'contents-head');
      head.appendChild(
        link(period.label, { view: 'period', period: period.key }, 'contents-link')
      );
      item.appendChild(head);

      const metaBits = [
        periodLabel + period.index + of + period.total,
        P.plural(period.readings.length, 'reading') +
          ' (' + period.first + '–' + period.last + of + view.count + ')',
        P.plural(period.chapters, 'chapter')
      ];
      const done = P.periodReadCount(period);
      if (done > 0) metaBits.push(es ? P.progress(done, period.readings.length)
        : done + ' of ' + period.readings.length + ' read');
      item.appendChild(T.el('p', 'contents-meta', metaBits.join(' · ')));

      if (period.summary) {
        item.appendChild(
          T.el('p', 'contents-line', P.firstSentence(period.summary))
        );
      }
      list.appendChild(item);
    }
    return list;
  }

  function renderOrientation(view) {
    renderNotice(content);
    content.appendChild(heading('h2', es ? 'Antes de empezar' : 'Before you begin'));

    const what = section(es ? 'Qué incluye este nivel' : 'What this track is');
    what.appendChild(T.el('p', 'figures', figuresLine(view)));
    if (view.description) what.appendChild(P.prose(view.description));
    content.appendChild(what);

    const first = view.readings.length ? view.readings[0] : null;
    if (first) {
      const start = T.el('div', 'begin');
      start.appendChild(link(
        beginLabel + first.title,
        { view: 'reading', reading: first.key },
        'begin-link'
      ));

      // Resume from in-session position or browser-local saved place.
      let resumeEntry = currentEntry();
      if (!resumeEntry || resumeEntry.index <= 1) {
        const saved = P.lastPlace();
        if (saved && saved.tier === view.tier) {
          const match = P.entryAt(view, saved.readingKey);
          if (match && match.index > 1) resumeEntry = match;
        }
      }
      if (resumeEntry && resumeEntry.index > 1) {
        const again = T.el('p', 'begin-again');
        again.appendChild(document.createTextNode(es ? 'O continuar con la lectura ' : 'Or continue at reading '));
        again.appendChild(link(
          resumeEntry.index + ' — ' + resumeEntry.title,
          { view: 'reading', reading: resumeEntry.key }
        ));
        again.appendChild(document.createTextNode('.'));
        start.appendChild(again);
      }
      content.appendChild(start);
    }

    const pace = section(es ? 'Cuánto tiempo lleva' : 'How long it takes');
    pace.appendChild(T.el('p', 'orient-lead',
      es ? 'El cálculo supone una lectura por sesión.' : 'At one reading a sitting, and counting nothing else.'));
    pace.appendChild(pacingTable(view));
    content.appendChild(pace);

    const periods = section(es ? 'Los doce períodos' : 'The twelve periods');
    periods.appendChild(T.el('p', 'orient-lead',
      es ? 'Cada período comienza con una introducción y presenta sus lecturas en orden.' :
      'The periods are the spine of the story. Each holds its own readings in ' +
      'sequence, and each opens with an account of the arc it covers.'));
    periods.appendChild(contentsList(view));
    content.appendChild(periods);

    const editions = section(es ? 'Edición para imprimir y calendario' : 'Print & calendar editions');
    const edLinks = T.el('p', 'orient-lead');
    edLinks.appendChild(document.createTextNode(es ? 'Leer este nivel en la Biblia de ' :
      'Read this track as a static print volume: '));
    const volumes = es ? [['torres-amat', 'Torres Amat']] :
      [['douay-rheims', 'Douay-Rheims'], ['king-james-version', 'King James']];
    for (const [id, name] of volumes) {
      const volume = T.el('a', null, name);
      volume.href = P.printVolumeHref(view.tier, id);
      volume.setAttribute('aria-label', view.label +
        (es ? ' en la Biblia de ' + name : ' track — ' + name + ' HTML volume'));
      edLinks.appendChild(volume);
      edLinks.appendChild(document.createTextNode(' · '));
    }
    const calLink = T.el('a', null, es ? 'Suscribirse al calendario (.ics)' : 'Subscribe in Calendar (.ics)');
    calLink.href = 'calendars/index.html';
    edLinks.appendChild(calLink);
    editions.appendChild(edLinks);
    content.appendChild(editions);

    const cost = section(es ? 'Qué se omite' : 'What it leaves out');
    cost.appendChild(T.el('p', 'orient-lead', nestingLine(view)));
    if (state.plan.omissions) {
      const fold = T.el('details', 'omissions-fold');
      fold.appendChild(T.el('summary', 'fold-summary',
        es ? 'Ver todas las omisiones del plan' : 'Read the full account of what this plan omits'));
      const foldBody = T.el('div', 'fold-body');
      foldBody.appendChild(P.prose(state.plan.omissions));
      fold.appendChild(foldBody);
      cost.appendChild(fold);
    }
    content.appendChild(cost);

    document.title = P.trackPhrase(view, { capitalize: true }) +
      (es ? ' — La historia de la salvación · Triptych' : ' — The Story of Salvation · Triptych');
    T.statusLine(
      P.trackPhrase(view, { capitalize: true }) + (es ? ' · ' : ': ') + figuresLine(view) +
      (es ? ' en ' : ', in ') + view.periods.length + (es ? ' períodos.' : ' periods.')
    );
  }

  /* ------------------------------------------------------------------------
   * A period
   * --------------------------------------------------------------------- */

  function tierBadge(view, entry) {
    if (P.tierRank(entry.tier) >= P.tierRank(view.tier)) return null;
    const label = P.tierLabel(state.plan, entry.tier);
    const badge = T.el('span', 'tier-badge', label);
    badge.setAttribute('title',
      (es ? 'Aparece por primera vez en ' : 'First appears in ') + P.trackPhrase(label));
    return badge;
  }

  function entryItem(view, entry) {
    const item = T.el('li', 'entry-item');
    item.value = entry.index;

    const head = T.el('p', 'entry-item-head');
    head.appendChild(link(entry.title, { view: 'reading', reading: entry.key },
      'entry-item-link'));
    const badge = tierBadge(view, entry);
    if (badge) head.appendChild(badge);
    if (P.isRead(entry.key)) {
      head.appendChild(T.el('span', 'read-badge', es ? 'Leída' : 'Read'));
    }
    item.appendChild(head);

    item.appendChild(T.el('p', 'entry-item-ref', entry.reference));
    if (entry.note) item.appendChild(T.el('p', 'entry-item-note', entry.note));
    return item;
  }

  function periodSteps(view, period) {
    const nav = T.el('nav', 'period-steps');
    nav.setAttribute('aria-label', es ? 'Período anterior y siguiente' : 'The periods either side');

    const before = view.periods[period.index - 2];
    const after = view.periods[period.index];

    const back = T.el('p', 'period-step');
    back.appendChild(T.el('span', 'period-step-label', es ? 'Anterior' : 'Before'));
    if (before) {
      back.appendChild(link(before.label, { view: 'period', period: before.key }));
    } else {
      back.appendChild(T.el('span', 'period-step-none', es ? 'Aquí comienza la historia.' : 'The story starts here.'));
    }
    nav.appendChild(back);

    const on = T.el('p', 'period-step period-step-on');
    on.appendChild(T.el('span', 'period-step-label', es ? 'Siguiente' : 'After'));
    if (after) {
      on.appendChild(link(after.label, { view: 'period', period: after.key }));
    } else {
      on.appendChild(T.el('span', 'period-step-none', es ? 'Aquí termina la historia.' : 'The story ends here.'));
    }
    nav.appendChild(on);

    return nav;
  }

  function renderPeriod(view, period) {
    content.appendChild(crumbs(view, null));
    renderNotice(content);
    content.appendChild(heading('h2', period.label, 'entry-title'));

    const metaBits = [
      periodLabel + period.index + of + period.total,
      P.plural(period.readings.length, 'reading') +
        ' — ' + period.first + '–' + period.last + of + view.count +
        inTrack + P.trackPhrase(view),
      P.plural(period.chapters, 'chapter')
    ];
    const done = P.periodReadCount(period);
    if (done > 0) metaBits.push(es ? P.progress(done, period.readings.length)
      : done + ' of ' + period.readings.length + ' read');
    content.appendChild(T.el('p', 'entry-meta', metaBits.join(' · ')));

    if (period.summary) content.appendChild(P.prose(period.summary, 'period-summary'));

    const badged = period.readings.some((entry) => tierBadge(view, entry));
    if (badged) {
      content.appendChild(T.el('p', 'legend',
        es ? 'La etiqueta junto al título indica el nivel más breve que incluye esa lectura.' :
        'A badge marks a reading that also belongs to a smaller track: those ' +
        'are the hinges the shorter readings of the plan are built from.'));
    }

    const list = T.el('ol', 'entry-list');
    list.start = period.first;
    for (const entry of period.readings) list.appendChild(entryItem(view, entry));
    content.appendChild(list);

    content.appendChild(periodSteps(view, period));

    document.title = period.label + ' — ' + P.trackPhrase(view, { capitalize: true }) + ' · Triptych';
    T.statusLine(
      period.label + (es ? ', período ' : ', period ') + period.index + of + period.total +
      ', ' + P.plural(period.readings.length, 'reading') + inTrack +
      P.trackPhrase(view) + '.'
    );
  }

  /* ------------------------------------------------------------------------
   * A reading
   *
   * Position, then the teaching, then the text, then patristic commentary links
   * and the thread. The note is not a footnote: it is the only place the plan
   * says why a passage is here and what to watch for.
   * --------------------------------------------------------------------- */

  function progressBar(view, entry) {
    const bar = T.el('div', 'progress');
    bar.setAttribute('aria-hidden', 'true');
    const fill = T.el('span', 'progress-fill');
    fill.style.width = (entry.index / view.count * 100).toFixed(2) + '%';
    bar.appendChild(fill);
    return bar;
  }

  function formatScriptureBibleMeta(bible) {
    return T.bibleMeta(bible).map((item) =>
      item
        .replace(/\bhebrew\b/g, 'Hebrew')
        .replace(/\bvulgate\b/g, 'Vulgate')
    );
  }

  function readingActions(view, entry) {
    const row = T.el('div', 'reading-actions');

    const readBtn = T.el('button', 'page-action reading-action-read');
    readBtn.type = 'button';
    function syncReadButton(done) {
      readBtn.setAttribute('aria-pressed', String(done));
      readBtn.textContent = es ? (done ? 'Leída ✓' : 'Marcar como leída')
        : done ? 'Marked read ✓' : 'Mark as read';
    }
    syncReadButton(P.isRead(entry.key));
    readBtn.addEventListener('click', () => {
      const done = P.toggleRead(entry.key);
      syncReadButton(done);
      renderRail(view);
      T.statusLine(
        es ? 'Lectura ' + entry.index + ' («' + entry.title + '»)' +
          (done ? ' marcada como leída.' : ' sin marcar.') :
        done
          ? 'Marked reading ' + entry.index + ' (' + entry.title + ') as read.'
          : 'Cleared read mark on reading ' + entry.index + ' (' + entry.title + ').'
      );
    });
    row.appendChild(readBtn);

    const copyBtn = T.el('button', 'page-action page-action--copy',
      es ? 'Copiar enlace a la lectura' : 'Copy reading link');
    copyBtn.type = 'button';
    const copyStatus = T.el('span', 'reading-action-status');
    copyStatus.setAttribute('role', 'status');
    copyBtn.addEventListener('click', async () => {
      const targetUrl = window.location.origin + window.location.pathname +
        window.location.search + href({ view: 'reading', reading: entry.key });
      try {
        if (navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
          await navigator.clipboard.writeText(targetUrl);
          copyStatus.textContent = es ? 'Enlace copiado' : 'Link copied';
        } else {
          copyStatus.textContent = targetUrl;
        }
      } catch (_error) {
        copyStatus.textContent = targetUrl;
      }
    });
    row.appendChild(copyBtn);
    row.appendChild(copyStatus);

    return row;
  }

  function catenaLinksSection(entry, bible) {
    const citation = P.readingCitation(entry.reading);
    const canonical = T.lociFor(citation, state.plan.numbering || 'vulgate');
    if (!canonical.loci || !canonical.loci.length) return null;

    const seen = new Set();
    const chapters = [];
    for (const locus of canonical.loci) {
      if (P.CANON_TOKENS.indexOf(locus.book) < 0) continue;
      const key = locus.book + '|' + locus.chapter;
      if (seen.has(key)) continue;
      seen.add(key);
      chapters.push({ token: locus.book, chapter: locus.chapter });
    }
    if (!chapters.length) return null;

    const box = T.el('section', 'catena-links');
    const title = es ? 'Comentarios patrísticos en Catena Omnia' : 'Patristic commentary in Catena Omnia';
    box.setAttribute('aria-label', es ? title + ' (aún no disponible en español)' : title);
    const line = T.el('p', 'catena-links-body');
    const label = T.el('span', 'catena-links-label');
    if (es) {
      label.appendChild(document.createTextNode(title + ' '));
      const pill = T.el('span', 'planned-tag', 'Previsto');
      pill.appendChild(T.el('span', 'planned-tag__note', ' (aún no disponible en español)'));
      label.appendChild(pill);
      label.appendChild(document.createTextNode(' · '));
    } else {
      label.textContent = title + ': ';
    }
    line.appendChild(label);
    chapters.forEach((item, index) => {
      if (index > 0) line.appendChild(document.createTextNode(' · '));
      const anchor = T.el('a', 'catena-link', (entry.book || item.token) + ' ' + item.chapter);
      anchor.href = P.catenaChapterHref(item.token, item.chapter, bible ? bible.id : null);
      if (es) anchor.setAttribute('hreflang', 'en-US');
      line.appendChild(anchor);
    });
    box.appendChild(line);
    return box;
  }

  function neighbourSide(before, neighbour, entry) {
    const box = T.el('div', 'continuity-side');
    const label = before ? (es ? 'Anterior' : 'Before') : (es ? 'Siguiente' : 'After');
    box.appendChild(T.el('p', 'continuity-label', label));
    if (!neighbour) {
      box.appendChild(T.el('p', 'continuity-none',
        before ? (es ? 'Aquí comienza este nivel.' : 'This is where the track begins.')
          : (es ? 'Aquí termina este nivel.' : 'This is where the track ends.')));
      return box;
    }
    const title = T.el('p', 'continuity-title');
    title.appendChild(link(neighbour.title, { view: 'reading', reading: neighbour.key }));
    box.appendChild(title);
    box.appendChild(T.el('p', 'continuity-ref', neighbour.reference));
    if (neighbour.period.key !== entry.period.key) {
      box.appendChild(T.el('p', 'continuity-cross',
        (before ? (es ? 'Última lectura de ' : 'Last of ') : (es ? 'Primera lectura de ' : 'First of ')) +
        (es ? '«' + neighbour.period.label + '»' : neighbour.period.label)));
    }
    return box;
  }

  function continuity(view, entry) {
    const nav = T.el('nav', 'continuity');
    nav.setAttribute('aria-label', es ? 'Lectura anterior y siguiente' : 'What comes before and after this reading');
    nav.appendChild(neighbourSide(true, view.readings[entry.index - 2], entry));
    nav.appendChild(neighbourSide(false, view.readings[entry.index], entry));
    return nav;
  }

  function renderReading(view, entry, bible, held) {
    content.appendChild(crumbs(view, entry.period));
    renderNotice(content);

    content.appendChild(heading('h2', entry.title, 'entry-title'));
    content.appendChild(T.el('p', 'entry-ref', entry.reference));

    const position = [
      readingLabel + entry.indexInPeriod + of + entry.period.readings.length +
        inTrack + (es ? '«' + entry.period.label + '»' : entry.period.label),
      entry.index + of + view.count + inTrack + P.trackPhrase(view)
    ];
    content.appendChild(T.el('p', 'entry-meta',
      position.concat(formatScriptureBibleMeta(bible)).join(' · ')));

    content.appendChild(progressBar(view, entry));
    content.appendChild(readingActions(view, entry));

    if (entry.note) {
      const note = T.el('div', 'reading-note');
      note.appendChild(T.el('p', 'reading-note-label',
        es ? 'Nota de lectura' : 'Why this reading is here'));
      note.appendChild(T.el('p', 'reading-note-body', entry.note));
      content.appendChild(note);
    }

    const passage = T.el('section', 'proper');
    passage.setAttribute('aria-label', (es ? 'Texto de ' : 'The text of ') + entry.reference);
    passage.appendChild(T.renderCitation(
      P.readingCitation(entry.reading),
      bible,
      held.fragments,
      state.plan.numbering || null,
      {
        book: entry.book,
        ownerToken: entry.reading.token || null,
        showRef: false,
        paragraphs: held.paragraphs
      }
    ));

    let hasTransient = false;
    for (const frag of held.fragments.values()) {
      if (frag && frag.transient) { hasTransient = true; break; }
    }
    if (hasTransient) {
      const retryWrap = T.el('p', 'retry-wrap');
      const retryBtn = T.el('button', 'page-action', es ? 'Volver a cargar el capítulo' : 'Retry loading chapter');
      retryBtn.type = 'button';
      retryBtn.addEventListener('click', () => {
        render({ moveFocus: false, preserveScroll: true });
      });
      retryWrap.appendChild(retryBtn);
      passage.appendChild(retryWrap);
    }

    content.appendChild(passage);

    const catena = catenaLinksSection(entry, bible);
    if (catena) content.appendChild(catena);

    content.appendChild(continuity(view, entry));

    const foot = T.el('p', 'reading-foot');
    foot.appendChild(link(es ? 'Qué omite este nivel' : 'What this track leaves out', { view: 'orient' }));
    foot.appendChild(document.createTextNode(' · '));
    foot.appendChild(link(es ? 'Todas las lecturas de «' + entry.period.label + '»' : 'All of ' + entry.period.label,
      { view: 'period', period: entry.period.key }));
    content.appendChild(foot);

    P.saveLastPlace({
      tier: view.tier,
      readingKey: entry.key,
      index: entry.index,
      total: view.count,
      title: entry.title,
      reference: entry.reference,
      periodLabel: entry.period.label
    });

    document.title = entry.title + ' — ' + entry.period.label + ' — ' +
      P.trackPhrase(view, { capitalize: true }) + ' · Triptych';
    T.statusLine(
      entry.title + ', ' + entry.reference + ', ' + bible.label + '. ' + position.join(', ') + '.'
    );
  }

  /* ------------------------------------------------------------------------
   * Rendering
   * --------------------------------------------------------------------- */

  function updateChrome(view) {
    trackName.textContent = P.trackPhrase(view, { capitalize: true });
    trackLede.textContent = view.description
      ? P.firstSentence(view.description)
      : P.plural(view.count, 'reading') + inTrack + view.periods.length + (es ? ' períodos.' : ' periods.');
    if (planLink) planLink.href = './' + window.location.search;
  }

  /** A view that names something the track does not hold falls back, quietly
   *  unless an explicit refusal is standing. */
  function normalise() {
    if (state.view === 'refusal' && state.refusal) return;
    if (state.view === 'refusal') state.view = 'orient';
    const view = currentTrack();
    if (state.view === 'reading' && !currentEntry()) state.view = 'orient';
    if (state.view === 'period' && !P.periodAt(view, state.periodKey)) {
      state.view = 'orient';
    }
  }

  function maybeScrollToReading(targetKey, options) {
    const previous = lastRenderedTarget;
    lastRenderedTarget = targetKey;
    if (!previous || previous === targetKey) return;
    if (options && options.preserveScroll) return;
    const anchor = isNarrowViewport() && mobileBar && !mobileBar.hidden
      ? mobileBar
      : content;
    if (!anchor || typeof anchor.getBoundingClientRect !== 'function' ||
        typeof window.scrollTo !== 'function') {
      return;
    }
    const rect = anchor.getBoundingClientRect();
    if (rect.top < 0 || rect.top > window.innerHeight * 0.4) {
      const top = Math.max(0, window.scrollY + rect.top - 12);
      window.scrollTo({ top: top, behavior: reducedMotion() ? 'auto' : 'smooth' });
    }
  }

  async function render(options) {
    printReady = false;
    printing.invalidate();
    const view = currentTrack();
    const bible = currentBible();
    const token = T.beginRender();

    updateChrome(view);
    renderRail(view);

    const targetKey = state.view + '|' + state.tier + '|' +
      (state.view === 'reading' ? state.readingKey : (state.periodKey || ''));

    if (state.view === 'refusal' && state.refusal) {
      T.clear(content);
      renderRefusal(view, state.refusal);
    } else if (state.view === 'reading' && bible) {
      const entry = currentEntry();
      const citation = P.readingCitation(entry.reading);
      content.setAttribute('aria-busy', 'true');
      const [held, paragraphs] = await Promise.all([
        T.fetchFragments(bible, [citation]),
        fetchParagraphsFor(bible, T.chaptersNeeded([citation], T.lociKey(bible), bible.id))
      ]);

      // A later selection may have overtaken this one while fragments were in
      // flight; the newest render wins.
      if (!T.isCurrentRender(token)) return;

      held.paragraphs = paragraphs;
      T.clear(content);
      renderReading(view, entry, bible, held);
    } else if (state.view === 'period') {
      T.clear(content);
      renderPeriod(view, currentPeriod());
    } else {
      T.clear(content);
      renderOrientation(view);
    }

    content.setAttribute('aria-busy', 'false');
    printReady = state.view !== 'refusal' &&
      !content.querySelector('.notice, .error, .placeholder');
    maybeScrollToReading(targetKey, options);
    if (options && options.moveFocus) content.focus();
  }

  /* ------------------------------------------------------------------------
   * Navigation
   * --------------------------------------------------------------------- */

  function commit(options) {
    normalise();
    syncControls();
    if (options && options.skipHash) {
      // Fail-closed refusal views keep the cited URL hash intact.
    } else if (options && options.replace) {
      T.replaceHash(hashPairs());
    } else {
      T.writeHash(hashPairs());
    }
    syncLanguageLinks();
    render(options);
  }

  function showOrientation(options) {
    state.refusal = null;
    state.view = 'orient';
    commit(options);
  }

  function showReading(key, options) {
    const entry = P.entryAt(currentTrack(), key);
    if (!entry) return;
    state.refusal = null;
    state.view = 'reading';
    state.readingKey = entry.key;
    state.periodKey = entry.period.key;
    commit(options);
  }

  function showPeriod(key, options) {
    state.refusal = null;
    state.view = 'period';
    state.periodKey = String(key);
    commit(options);
  }

  function step(delta, options) {
    if (!state.plan) return;
    const view = currentTrack();
    if (state.view === 'reading') {
      const entry = currentEntry();
      if (!entry) return;
      const next = view.readings[entry.index - 1 + delta];
      if (next) showReading(next.key, options);
      return;
    }
    if (state.view === 'period') {
      const period = currentPeriod();
      if (!period) return;
      const next = view.periods[period.index - 1 + delta];
      if (next) showPeriod(next.key, options);
    }
  }

  function orientationAction(view) {
    return es ? 'Ver la introducción al nivel «' + view.label + '»'
      : 'View ' + P.trackPhrase(view) + ' orientation';
  }

  /**
   * Build a fail-closed refusal when a hash names a reading, period, or
   * translation this plan or track does not carry.
   */
  function refuseInvalidReading(view, wantedReading, options) {
    const found = P.findReadingAcrossTiers(state.plan, wantedReading);
    const first = view.readings.length ? view.readings[0] : null;
    const actions = [];

    if (found) {
      actions.push({
        label: (es ? 'Abrir la lectura ' + found.entry.order + ' («' + found.entry.title + '») en '
          : 'Open reading ' + found.entry.order + ' (“' + found.entry.title + '”) in ') +
          P.trackPhrase(found.track),
        over: { tier: found.track.tier, view: 'reading', reading: found.entry.key }
      });
      const nearest = nearestEarlierIn(view, found.entry.order);
      if (nearest) {
        actions.push({
          label: (es ? 'Abrir la lectura anterior más cercana en ' : 'Open nearest earlier reading in ') + P.trackPhrase(view) +
            ' (' + nearest.index + '. ' + nearest.title + ')',
          over: { tier: view.tier, view: 'reading', reading: nearest.key }
        });
      }
      actions.push({
        label: orientationAction(view),
        over: { tier: view.tier, view: 'orient' }
      });
      state.view = 'refusal';
      state.refusal = {
        kind: 'reading',
        heading: (es ? 'Lectura no incluida en ' : 'Reading not in ') + P.trackPhrase(view),
        message: es ? 'La lectura ' + found.entry.order + ' («' + found.entry.title + '», ' +
          found.entry.reference + ') no figura en ' + P.trackPhrase(view) +
          '. Aparece en ' + P.trackPhrase(found.track) + '.' :
          'Reading ' + found.entry.order + ' (“' + found.entry.title + '”, ' +
          found.entry.reference + ') is not in ' + P.trackPhrase(view) +
          '. It appears in ' + P.trackPhrase(found.track) + '.',
        actions: actions
      };
    } else {
      if (first) {
        actions.push({
          label: beginLabel + first.title,
          over: { tier: view.tier, view: 'reading', reading: first.key }
        });
      }
      actions.push({
        label: orientationAction(view),
        over: { tier: view.tier, view: 'orient' }
      });
      state.view = 'refusal';
      state.refusal = {
        kind: 'reading',
        heading: es ? 'No se encontró la lectura' : 'Reading not found',
        message: es ? 'Este plan no contiene la lectura «' + wantedReading + '».'
          : 'This plan has no reading “' + wantedReading + '”.',
        actions: actions
      };
    }

    commit(Object.assign({}, options, { skipHash: true }));
  }

  function refuseInvalidPeriod(view, wantedPeriod, options) {
    state.view = 'refusal';
    state.refusal = {
      kind: 'period',
      heading: es ? 'No se encontró el período' : 'Period not found',
      message: (es ? 'No hay un período «' + wantedPeriod + '» en '
        : 'This plan has no period “' + wantedPeriod + '” in ') + P.trackPhrase(view) + '.',
      actions: [
        {
          label: orientationAction(view) + (es ? ' y los doce períodos' : ' and all twelve periods'),
          over: { tier: view.tier, view: 'orient' }
        }
      ]
    };
    commit(Object.assign({}, options, { skipHash: true }));
  }

  function refuseInvalidBible(view, wantedBible, entry, options) {
    const fallback = currentBible() || state.bibles[0];
    const actions = [];
    if (entry && fallback) {
      actions.push({
        label: (es ? 'Leer «' + entry.title + '» en ' : 'Read ' + entry.title + ' in ') + fallback.label,
        over: { tier: view.tier, view: 'reading', reading: entry.key, bible: fallback.id }
      });
    }
    actions.push({
      label: orientationAction(view),
      over: { tier: view.tier, view: 'orient', bible: fallback ? fallback.id : null }
    });
    state.view = 'refusal';
    state.refusal = {
      kind: 'bible',
      heading: es ? 'Traducción no disponible' : 'Translation not available',
      message: es ? 'Este sitio no ofrece la traducción «' + wantedBible +
        '». Elijan una de las ' + state.bibles.length + ' traducciones disponibles o continúen con ' +
        (fallback ? fallback.label : 'la traducción predeterminada') + '.' :
        'This site does not carry a “' + wantedBible + '” translation. Choose one of the ' +
        state.bibles.length + ' translations offered above, or continue in ' +
        (fallback ? fallback.label : 'the default translation') + '.',
      actions: actions
    };
    commit(Object.assign({}, options, { skipHash: true }));
  }

  /**
   * Change track without losing the reader's place.
   *
   * The tracks nest, so narrowing usually drops the reading in view: reading 5
   * of the fullest track exists at no smaller track at all. Landing on the
   * nearest earlier reading keeps the reader where they were in the story, and
   * saying so keeps them from believing the plan renumbered itself.
   */
  function setTrack(tier, prefer, options) {
    if (P.tiers(state.plan).indexOf(tier) < 0) return;

    const previous = currentEntry();
    state.tier = tier;
    state.refusal = null;
    const view = currentTrack();
    fillTrackSelect();
    fillReadingSelect();

    let key = null;
    if (prefer && P.entryAt(view, prefer)) key = String(prefer);
    if (!key && !prefer && state.readingKey && P.entryAt(view, state.readingKey)) {
      key = state.readingKey;
    }

    if (!key) {
      const hasPrefer = prefer !== null && prefer !== undefined && prefer !== '';
      const instead = options && options.insteadOf;

      if (hasPrefer && state.view === 'reading') {
        const existsInPlan = P.findReadingAcrossTiers(state.plan, prefer);
        if (!existsInPlan) {
          // Non-existent / out-of-range reading= always fails closed.
          refuseInvalidReading(view, prefer, options);
          return;
        }
        if (!instead) {
          // Explicit valid tier + out-of-tier reading fails closed with recovery.
          refuseInvalidReading(view, prefer, options);
          return;
        }
      }

      const wanted = hasPrefer
        ? Number(prefer)
        : (previous ? previous.order : NaN);
      if (Number.isFinite(wanted)) {
        const nearest = nearestEarlierIn(view, wanted);
        if (nearest) {
          key = nearest.key;
          if (state.view === 'reading') {
            state.notice = es
              ? (instead ? unknownTierNotice(instead, view) + ' ' : '') +
                'Esa lectura no está en ' + P.trackPhrase(view) + '. Se muestra la lectura anterior más cercana.'
              : instead
              ? 'This plan has no “' + instead + '” track, so ' +
                P.trackPhrase(view) + ' is shown, and that reading is not in it. ' +
                'This is the nearest reading before it.'
              : 'That reading is not in ' + P.trackPhrase(view) +
                (previous ? ', which is the smaller selection.' : '.') +
                ' This is the nearest reading before it.';
            const found = hasPrefer ? P.findReadingAcrossTiers(state.plan, prefer) : null;
            if (found) {
              state.noticeActions = [{
                label: (es ? 'Abrir la lectura ' : 'Open reading ') + found.entry.order + inTrack + P.trackPhrase(found.track),
                over: { tier: found.track.tier, view: 'reading', reading: found.entry.key }
              }];
            }
          }
        }
      }
    }

    if (!key && view.readings.length) key = view.readings[0].key;
    if (!key) {
      T.fail(es ? 'El nivel «' + tier + '» no contiene lecturas.' : 'The "' + tier + '" track holds no readings.');
      return;
    }

    state.readingKey = key;
    if (state.periodKey && !P.periodAt(view, state.periodKey)) state.periodKey = null;
    if (state.view === 'reading') {
      const entry = P.entryAt(view, key);
      if (entry) state.periodKey = entry.period.key;
    }
    commit(options);
  }

  /* ------------------------------------------------------------------------
   * Applying a hash (shared by initial start-up and hashchange)
   * --------------------------------------------------------------------- */

  function unknownTierNotice(insteadOf, view) {
    return es ? 'Este plan no incluye el nivel «' + insteadOf + '». Se muestra ' + P.trackPhrase(view) + '.'
      : 'This plan has no “' + insteadOf + '” track, so ' + P.trackPhrase(view) + ' is shown.';
  }

  function unavailableBibleNotice(id, over) {
    const label = currentBible().label;
    state.notice = (state.notice ? state.notice + ' ' : '') +
      (es ? 'Este sitio no ofrece la traducción «' + id + '». Se seleccionó ' + label + '.'
        : 'This site does not carry a “' + id + '” translation, so ' + label + ' is selected instead.');
    state.noticeActions = [{
      label: es ? 'Usar ' + label + ' en este enlace' : 'Use ' + label + ' in this address',
      over: { ...over, bible: state.bibleId }
    }];
  }

  function applyHash(hash, options) {
    const offered = P.tiers(state.plan);
    const wantedBible = hash.get('bible');
    let unknownBible = null;
    if (wantedBible) {
      if (state.bibles.some((bible) => bible.id === wantedBible)) {
        state.bibleId = wantedBible;
      } else {
        unknownBible = wantedBible;
      }
    }
    if (!state.bibleId) {
      // Explicit #bible= always wins; when omitted (e.g., .ics links), restore
      // the reader's preferred translation if saved.
      const saved = P.savedBible();
      state.bibleId = [saved, P.defaultBible].find((id) =>
        state.bibles.some((bible) => bible.id === id)) || state.bibles[0].id;
      if (es && !wantedBible && state.bibleId !== saved && state.bibleId !== P.defaultBible) {
        unknownBible = P.defaultBible;
      }
    }
    bibleSelect.value = state.bibleId;

    const wantedTier = hash.get('tier');
    const wantedReading = hash.get('reading');
    const wantedPeriod = hash.get('period');

    // Determine target tier:
    // - If tier= is known, honour it.
    // - If tier= is unknown (e.g., legacy #tier=narrative), substitute offered[0]
    //   with `insteadOf` so the legacy-tier contract stays truthful.
    // - If tier= is omitted and reading= is given, pick the narrowest tier that
    //   carries that reading (or offered[0] if unknown so refusal still works).
    let tier;
    let insteadOf = null;
    if (wantedTier) {
      if (offered.indexOf(wantedTier) >= 0) {
        tier = wantedTier;
      } else {
        tier = offered[0];
        insteadOf = wantedTier;
      }
    } else if (wantedReading) {
      const carried = P.findReadingAcrossTiers(state.plan, wantedReading);
      tier = carried ? carried.track.tier : (state.tier || offered[0]);
    } else {
      tier = state.tier || offered[0];
    }

    const view = P.track(state.plan, tier);
    state.tier = tier;
    state.refusal = null;
    fillTrackSelect();
    fillReadingSelect();

    if (wantedReading) {
      state.view = 'reading';
      const direct = P.entryAt(view, wantedReading);
      if (unknownBible) {
        if (direct) {
          state.readingKey = direct.key;
          state.periodKey = direct.period.key;
        }
        refuseInvalidBible(view, unknownBible, direct, options);
        return;
      }
      if (direct) {
        state.readingKey = direct.key;
        state.periodKey = direct.period.key;
        if (insteadOf) {
          state.notice = unknownTierNotice(insteadOf, view);
        }
        commit(Object.assign({}, options, { replace: true }));
        return;
      }
      if (insteadOf) {
        // Legacy unknown tier with valid reading in another tier: preserve
        // nearest-earlier substitution + explicit notice contract.
        setTrack(tier, wantedReading,
          Object.assign({}, options, { replace: true, insteadOf: insteadOf }));
        return;
      }
      // Valid tier + invalid or out-of-tier reading: fail closed.
      refuseInvalidReading(view, wantedReading, options);
      return;
    }

    if (wantedPeriod) {
      const period = P.periodAt(view, wantedPeriod);
      if (!period) {
        refuseInvalidPeriod(view, wantedPeriod, options);
        return;
      }
      state.view = 'period';
      state.periodKey = period.key;
      if (insteadOf) {
        state.notice = unknownTierNotice(insteadOf, view);
      }
      if (unknownBible) {
        unavailableBibleNotice(unknownBible, { view: 'period', period: period.key });
        commit(Object.assign({}, options, { skipHash: true }));
        return;
      }
      commit(Object.assign({}, options, { replace: true }));
      return;
    }

    state.view = 'orient';
    state.periodKey = null;
    if (insteadOf) {
      state.notice = unknownTierNotice(insteadOf, view);
    }
    if (unknownBible) {
      unavailableBibleNotice(unknownBible, { view: 'orient' });
      commit(Object.assign({}, options, { skipHash: true }));
      return;
    }
    commit(Object.assign({}, options, { replace: true }));
  }

  /* ------------------------------------------------------------------------
   * Start-up
   * --------------------------------------------------------------------- */

  async function start() {
    syncLanguageLinks();
    trackName.textContent = es ? 'Cargando…' : 'Loading…';
    for (const control of [trackSelect, readingSelect, bibleSelect]) {
      setSelectUnavailable(control, trackName.textContent);
    }

    const arrivalHash = T.readHash();
    // On narrow phones arriving directly at a reading (e.g., from an .ics link),
    // collapse the secondary controls before first render so Scripture fills
    // the first viewport.
    if (trackChrome && isNarrowViewport() && arrivalHash.get('reading')) {
      trackChrome.open = false;
    }

    // Kick off optional paragraph index load alongside bibles + plan.
    loadParagraphsIndex();

    const [loaded, plan] = await Promise.all([T.loadBibles(), P.load()]);
    if (!loaded.ok) {
      failBoot(loaded.message);
      return;
    }
    state.bibles = loaded.bibles.map(editionForPage);
    T.fillBibleSelect(bibleSelect, state.bibles);

    if (!plan.ok) {
      failBoot(plan.message);
      return;
    }
    state.plan = plan.plan;

    const problems = P.warnings(state.plan);
    if (problems.length) {
      T.showBanner(
        (es ? 'Hay discrepancias en el plan de lectura «' + P.id + '». ' :
          'The reading plan "' + P.id + '" does not agree with itself: ') +
        problems.join('; ') + '.'
      );
    }

    applyHash(arrivalHash, { moveFocus: false, replace: true });
  }

  /* ------------------------------------------------------------------------
   * Events
   * --------------------------------------------------------------------- */

  trackSelect.addEventListener('change', () => {
    if (!state.plan) return;
    setTrack(trackSelect.value, null, { moveFocus: false });
  });

  readingSelect.addEventListener('change', () => {
    if (!state.plan) return;
    if (!readingSelect.value) {
      showOrientation({ moveFocus: false });
      return;
    }
    showReading(readingSelect.value, { moveFocus: false });
  });

  bibleSelect.addEventListener('change', () => {
    if (!state.plan) return;
    state.bibleId = bibleSelect.value;
    P.saveBible(state.bibleId);
    if (state.view === 'refusal' && state.refusal && state.refusal.kind === 'bible') {
      state.refusal = null;
      state.view = state.readingKey ? 'reading' : (state.periodKey ? 'period' : 'orient');
    }
    commit({ moveFocus: false, replace: true, preserveScroll: true });
  });

  prevButton.addEventListener('click', () => step(-1, { moveFocus: false }));
  nextButton.addEventListener('click', () => step(1, { moveFocus: false }));

  if (mobilePrev) mobilePrev.addEventListener('click', () => step(-1, { moveFocus: false }));
  if (mobileNext) mobileNext.addEventListener('click', () => step(1, { moveFocus: false }));
  if (mobileOptionsToggle && trackChrome) {
    mobileOptionsToggle.addEventListener('click', () => {
      trackChrome.open = !trackChrome.open;
      mobileOptionsToggle.setAttribute('aria-expanded', String(Boolean(trackChrome.open)));
    });
    trackChrome.addEventListener('toggle', () => {
      mobileOptionsToggle.setAttribute('aria-expanded', String(Boolean(trackChrome.open)));
    });
  }

  controls.addEventListener('submit', (event) => event.preventDefault());

  T.onArrowStep((delta) => step(delta, { moveFocus: false }));

  // A link inside the content is destroyed by the render it causes, so focus
  // moves to the content that replaced it rather than being dropped on the body.
  T.onHashChange((hash) => {
    if (!state.plan) return;

    // A hash that names none of this page's keys is not a place in the track:
    // it is the skip link jumping to #reading, or an anchor of some other kind.
    // Treating it as a navigation would throw the reader out of their reading
    // and back to the orientation, which is the opposite of skipping to it.
    if (!hash.get('tier') && !hash.get('reading') && !hash.get('period') &&
        !hash.get('bible')) {
      return;
    }

    applyHash(hash, { moveFocus: true, replace: true });
  });

  start();
}());
