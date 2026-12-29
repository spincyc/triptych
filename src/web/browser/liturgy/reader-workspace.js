/* The one toolbar of the Day and Propers readers, and its two side panels.
 *
 * From 72rem it is a single row that stays in view: the date (or the Mass),
 * the edition, the four modes, the language, Settings and Contents. Below that
 * the bottom dock keeps its four actions and this bar holds only the date and
 * the language; the edition and formulary chips then sit under the title.
 * Every control forwards to the action that owns it. This module keeps no
 * liturgical state and writes only its own panel record.
 */
'use strict';

(function (root, factory) {
  const api = factory(root);
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else {
    root.TriptychReaderWorkspace = api;
    if (root.document && root.document.readyState === 'loading') {
      root.document.addEventListener('DOMContentLoaded', function () { api.install(); }, { once: true });
    } else if (root.document) {
      api.install();
    }
  }
}(typeof globalThis !== 'undefined' ? globalThis : this, function (root) {
  const STORAGE_KEY = 'triptych:liturgy:workspace:v1';
  const TABS = Object.freeze([
    { id: 'edition', label: 'Edition' },
    { id: 'sources', label: 'Sources' },
    { id: 'xrefs', label: 'Cross-Refs' },
    { id: 'share', label: 'Share' }
  ]);
  const SHORT_DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  const SHORT_MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  const VULGATE_BIBLES = new Set([
    'douay-rheims', 'douay-rheims-american-1899', 'clementine-vulgate',
    'catholic-public-domain-version', 'torres-amat'
  ]);

  const BOOK_ALIASES = Object.freeze({
    'gen': 'Gen', 'genesis': 'Gen',
    'ex': 'Ex', 'exod': 'Ex', 'exodus': 'Ex',
    'lev': 'Lev', 'leviticus': 'Lev',
    'num': 'Num', 'numbers': 'Num',
    'deut': 'Deut', 'deuteronomy': 'Deut',
    'jos': 'Jos', 'josh': 'Jos', 'joshua': 'Jos', 'josue': 'Jos',
    'judg': 'Judg', 'judges': 'Judg',
    'ruth': 'Ruth',
    '1 sam': '1Kings', '1 samuel': '1Kings', '1sam': '1Kings',
    '2 sam': '2Kings', '2 samuel': '2Kings', '2sam': '2Kings',
    '3 kings': '3Kings', '3kings': '3Kings', '3 kgs': '3Kings',
    '4 kings': '4Kings', '4kings': '4Kings', '4 kgs': '4Kings',
    '1 par': '1Par', '1 paralipomenon': '1Par', '1 chron': '1Par', '1 chronicles': '1Par', '1par': '1Par',
    '2 par': '2Par', '2 paralipomenon': '2Par', '2 chron': '2Par', '2 chronicles': '2Par', '2par': '2Par',
    '1 esd': '1Esd', '1 esdras': '1Esd', 'ezra': '1Esd', '1esd': '1Esd',
    '2 esd': '2Esd', '2 esdras': '2Esd', 'neh': '2Esd', 'nehemiah': '2Esd', 'nehemias': '2Esd', '2esd': '2Esd',
    'tob': 'Tob', 'tobit': 'Tob', 'tobias': 'Tob',
    'jdt': 'Jdt', 'judith': 'Jdt',
    'esth': 'Esth', 'esther': 'Esth',
    'job': 'Job',
    'ps': 'Ps', 'psa': 'Ps', 'psalm': 'Ps', 'psalms': 'Ps',
    'prov': 'Prov', 'proverbs': 'Prov',
    'eccles': 'Eccles', 'ecclesiastes': 'Eccles', 'qoheleth': 'Eccles',
    'cant': 'Cant', 'canticles': 'Cant', 'canticle of canticles': 'Cant', 'song of songs': 'Cant', 'song of solomon': 'Cant', 'song': 'Cant',
    'wis': 'Wis', 'wisdom': 'Wis',
    'ecclus': 'Ecclus', 'ecclesiasticus': 'Ecclus', 'sir': 'Ecclus', 'sirach': 'Ecclus',
    'is': 'Is', 'isa': 'Is', 'isaiah': 'Is', 'isaias': 'Is',
    'jer': 'Jer', 'jeremiah': 'Jer', 'jeremias': 'Jer',
    'lam': 'Lam', 'lamentations': 'Lam',
    'bar': 'Bar', 'baruch': 'Bar',
    'ezech': 'Ezech', 'ezek': 'Ezech', 'ezekiel': 'Ezech', 'ezechiel': 'Ezech',
    'dan': 'Dan', 'daniel': 'Dan',
    'os': 'Os', 'osee': 'Os', 'hos': 'Os', 'hosea': 'Os',
    'joel': 'Joel',
    'amos': 'Amos',
    'abd': 'Abd', 'abdias': 'Abd', 'obad': 'Abd', 'obadiah': 'Abd',
    'jon': 'Jon', 'jonah': 'Jon', 'jonas': 'Jon',
    'mich': 'Mich', 'micah': 'Mich', 'micheas': 'Mich', 'mic': 'Mich',
    'nah': 'Nah', 'nahum': 'Nah',
    'hab': 'Hab', 'habakkuk': 'Hab', 'habacuc': 'Hab',
    'soph': 'Soph', 'sophonias': 'Soph', 'zeph': 'Soph', 'zephaniah': 'Soph',
    'agg': 'Agg', 'aggeus': 'Agg', 'hag': 'Agg', 'haggai': 'Agg',
    'zach': 'Zach', 'zacharias': 'Zach', 'zech': 'Zach', 'zechariah': 'Zach',
    'mal': 'Mal', 'malachi': 'Mal', 'malachias': 'Mal',
    '1 mach': '1Mach', '1 machabees': '1Mach', '1 macc': '1Mach', '1 maccabees': '1Mach', '1mach': '1Mach',
    '2 mach': '2Mach', '2 machabees': '2Mach', '2 macc': '2Mach', '2 maccabees': '2Mach', '2mach': '2Mach',
    'matt': 'Matt', 'mt': 'Matt', 'matthew': 'Matt',
    'mark': 'Mark', 'mk': 'Mark',
    'luke': 'Luke', 'lk': 'Luke',
    'john': 'John', 'jn': 'John',
    'acts': 'Acts', 'acts of the apostles': 'Acts',
    'rom': 'Rom', 'romans': 'Rom',
    '1 cor': '1Cor', '1 corinthians': '1Cor', '1cor': '1Cor',
    '2 cor': '2Cor', '2 corinthians': '2Cor', '2cor': '2Cor',
    'gal': 'Gal', 'galatians': 'Gal',
    'eph': 'Eph', 'ephesians': 'Eph',
    'phil': 'Phil', 'philippians': 'Phil',
    'col': 'Col', 'colossians': 'Col',
    '1 thess': '1Thess', '1 thessalonians': '1Thess', '1thess': '1Thess',
    '2 thess': '2Thess', '2 thessalonians': '2Thess', '2thess': '2Thess',
    '1 tim': '1Tim', '1 timothy': '1Tim', '1tim': '1Tim',
    '2 tim': '2Tim', '2 timothy': '2Tim', '2tim': '2Tim',
    'tit': 'Tit', 'titus': 'Tit',
    'philem': 'Philem', 'philemon': 'Philem', 'phlm': 'Philem',
    'heb': 'Heb', 'hebrews': 'Heb',
    'james': 'James', 'jas': 'James',
    '1 pet': '1Pet', '1 peter': '1Pet', '1pet': '1Pet',
    '2 pet': '2Pet', '2 peter': '2Pet', '2pet': '2Pet',
    '1 john': '1John', '1 jn': '1John', '1john': '1John',
    '2 john': '2John', '2 jn': '2John', '2john': '2John',
    '3 john': '3John', '3 jn': '3John', '3john': '3John',
    'jude': 'Jude',
    'apoc': 'Apoc', 'apocalypse': 'Apoc', 'rev': 'Apoc', 'revelation': 'Apoc'
  });

  function normalizeCatenaVerses(raw) {
    const text = String(raw || '').replace(/[–—]/g, '-').trim();
    if (!text) return '';
    // Catena `#verses=` takes only a single verse or single contiguous ascending range.
    // Cross-chapter spans (`13-53:12`) and non-contiguous verse lists (`34, 37-43`) omit `verses`.
    const match = /^(\d+)[a-z]*(?:\s*-\s*(\d+)[a-z]*)?$/i.exec(text);
    if (!match) return '';
    const lo = Number(match[1]);
    const hi = match[2] !== undefined ? Number(match[2]) : lo;
    if (!Number.isInteger(lo) || lo < 1 || !Number.isInteger(hi) || hi < lo) return '';
    return hi > lo ? (lo + '-' + hi) : String(lo);
  }

  function catenaHash(citation) {
    if (!citation || !citation.book || !citation.chapter) return '';
    const parts = [
      'book=' + encodeURIComponent(citation.book),
      'chapter=' + encodeURIComponent(String(citation.chapter))
    ];
    if (citation.bibleId) parts.push('bible=' + encodeURIComponent(citation.bibleId));
    const verses = normalizeCatenaVerses(citation.verses);
    if (verses) parts.push('verses=' + encodeURIComponent(verses));
    return parts.join('&');
  }

  function sourceHash(recordId) {
    const id = String(recordId || '').trim();
    if (/^passage\.[a-z0-9_.-]+$/i.test(id)) return 'passage=' + encodeURIComponent(id);
    if (/^edition\.[a-z0-9_.-]+$/i.test(id)) return 'edition=' + encodeURIComponent(id);
    return '';
  }

  function makeCatenaAnchor(doc, citation, text, className, title) {
    const hash = catenaHash(citation);
    if (!hash) return null;
    const link = doc.createElement('a');
    if (className) link.className = className;
    link.textContent = text;
    if (title) link.title = title;
    link.href = '../catena/#' + hash;
    return link;
  }

  function makeSourceAnchor(doc, recordId, text, className) {
    const hash = sourceHash(recordId);
    if (!hash) return null;
    const link = doc.createElement('a');
    if (className) link.className = className;
    link.textContent = text;
    link.href = '../sources/#' + hash;
    return link;
  }

  function resolveBookToken(rawBook, bibleId) {
    const key = String(rawBook || '').toLowerCase().replace(/\./g, '').replace(/\s+/g, ' ').trim();
    if (!key) return null;
    if (key === '1 kings' || key === '1 kgs' || key === '1kings') {
      return VULGATE_BIBLES.has(bibleId) ? '1Kings' : '3Kings';
    }
    if (key === '2 kings' || key === '2 kgs' || key === '2kings') {
      return VULGATE_BIBLES.has(bibleId) ? '2Kings' : '4Kings';
    }
    return BOOK_ALIASES[key] || null;
  }

  function parseCitationRef(refText, bibleId, options) {
    const raw = String(refText || '');
    const explicitHebrew = /\(\s*(?:hebrew|hebrea)\b/i.test(raw);
    const explicitVulgate = /\(\s*(?:vulgate|vulgata)\b/i.test(raw);
    const clean = raw
      .replace(/Catena\s*↗/g, '')
      .replace(/\(.*?\)/g, '')
      .replace(/·.*$/, '')
      .replace(/[–—]/g, '-')
      .trim();
    const match = /^((?:[1-4]\s+)?[A-Za-z][A-Za-z.\s]+?)\s+(\d+)(?::(.*)|(?:\s*-\s*\d+(?::.*)?))?$/.exec(clean);
    if (!match) return null;
    const token = resolveBookToken(match[1], bibleId);
    if (!token) return null;
    const chapter = Number(match[2]);
    if (!Number.isInteger(chapter) || chapter < 1) return null;
    // DOM fallback has no psalm concordance: refuse Hebrew-numbered or unverified Psalm references.
    if (token === 'Ps') {
      if (explicitHebrew) return null;
      const calendar = options && options.calendar;
      if (!explicitVulgate && (!VULGATE_BIBLES.has(bibleId) || calendar === 'postconciliar')) return null;
    }
    let verses = match[3] ? normalizeCatenaVerses(match[3]) : '';
    if (token === 'Ps' && (chapter === 115 || chapter === 147) &&
        bibleId !== 'clementine-vulgate' && bibleId !== 'torres-amat') {
      verses = '';
    }
    return { book: token, chapter: chapter, verses: verses, bibleId: bibleId || '' };
  }

  function readStorage(win) {
    try {
      const raw = win.localStorage.getItem(STORAGE_KEY);
      if (!raw) return {};
      const parsed = JSON.parse(raw);
      return parsed && typeof parsed === 'object' ? parsed : {};
    } catch (_error) {
      return {};
    }
  }

  function writeStorage(win, prefs) {
    try {
      win.localStorage.setItem(STORAGE_KEY, JSON.stringify(prefs));
    } catch (_error) {
      /* Storage may be unavailable or intentionally blocked. */
    }
  }

  function todayISO() {
    const now = new Date();
    return [
      now.getFullYear(),
      String(now.getMonth() + 1).padStart(2, '0'),
      String(now.getDate()).padStart(2, '0')
    ].join('-');
  }

  function compactDateLabel(iso) {
    const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(iso || ''));
    if (!m) return String(iso || '');
    const d = new Date(Number(m[1]), Number(m[2]) - 1, Number(m[3]));
    return SHORT_DAYS[d.getDay()] + ' ' + Number(m[3]) + ' ' + SHORT_MONTHS[Number(m[2]) - 1] + ' ' + m[1];
  }

  function humanRights(value) {
    if (!value) return '';
    return String(value).replace(/[-_]+/g, ' ').replace(/^\w/, function (c) { return c.toUpperCase(); });
  }

  function install(options) {
    const held = options || {};
    const doc = held.document || root.document;
    const win = held.window || root;
    const shell = doc.querySelector('[data-reader-shell]');
    const masthead = shell && shell.querySelector('.reader-masthead');
    const reading = doc.getElementById('reader-document');
    if (!shell || !masthead || !reading) return null;
    if (shell.querySelector('.reader-workspace-bar')) return null;

    const entrance = shell.dataset.entrance === 'propers' ? 'propers' : 'day';
    const wideDesktopQuery = typeof win.matchMedia === 'function'
      ? win.matchMedia('(min-width: 86rem)') : { matches: false };

    const Preferences = win.TriptychReaderPreferences;
    function settings() {
      return win.TriptychReaderSettings && win.TriptychReaderSettings.current();
    }

    const saved = readStorage(win);
    const ui = {
      contentsOpen: Boolean(wideDesktopQuery.matches && saved.contentsOpen === true),
      inspectorOpen: Boolean(wideDesktopQuery.matches && saved.inspectorOpen === true),
      inspectorTab: TABS.some(function (t) { return t.id === saved.inspectorTab; }) ? saved.inspectorTab : 'edition',
      popoverOpen: false,
      formularyPopoverOpen: false,
      pendingAnchor: null,
      activeOutlineId: null
    };

    function persistPrefs() {
      writeStorage(win, {
        contentsOpen: ui.contentsOpen,
        inspectorOpen: ui.inspectorOpen,
        inspectorTab: ui.inspectorTab
      });
    }

    function currentDebug() {
      return entrance === 'day' ? win.dayReaderDebug : win.propersReaderDebug;
    }

    function currentSnapshot() {
      const snap = root.__triptychWorkspaceSnapshot;
      if (snap && snap.entrance === entrance) return snap;
      const dbg = currentDebug();
      const state = dbg && dbg.state;
      return state ? {
        entrance: entrance,
        mode: shell.dataset.readerMode || state.requestedMode || 'read',
        outcome: dbg.outcome || 'ready',
        state: state,
        date: state.civilDate || null,
        missal: null, bible: null, mass: null, form: null,
        winner: null, season: null, week: null,
        witnesses: null, englishWitnesses: null,
        commemorations: [], citations: null, missalSourceId: null,
        coverageNotice: (doc.getElementById('coverage-notice') || {}).textContent || ''
      } : null;
    }

    /* ------------------------------------------------------------------
     * Scroll Anchor Preservation across orthogonal toggles & witness swaps
     * ------------------------------------------------------------------ */
    function captureReadingAnchor() {
      if (win.scrollY <= 12) return { top: true };
      const nodes = Array.from(reading.querySelectorAll('[data-semantic-event-id]'));
      if (!nodes.length) return null;
      const threshold = 96;
      let best = nodes[0];
      for (const node of nodes) {
        const top = node.getBoundingClientRect().top;
        if (top <= threshold) best = node;
        else break;
      }
      return {
        id: best.dataset.semanticLocation || best.dataset.semanticEventId,
        offset: best.getBoundingClientRect().top
      };
    }

    function restoreReadingAnchor(anchor) {
      if (!anchor) return;
      if (anchor.top) {
        win.scrollTo({ top: 0, behavior: 'instant' });
        return;
      }
      const target = Array.from(reading.querySelectorAll('[data-semantic-event-id]')).find(function (node) {
        return node.dataset.semanticLocation === anchor.id || node.dataset.semanticEventId === anchor.id;
      });
      if (!target) return;
      const delta = target.getBoundingClientRect().top - anchor.offset;
      if (Math.abs(delta) > 1) {
        win.scrollBy({ top: delta, behavior: 'instant' });
      }
    }

    function navigateWithHash(updates, removals) {
      const snap = currentSnapshot();
      if (Preferences) Preferences.rememberChange(win, updates, snap && snap.state);
      ui.pendingAnchor = captureReadingAnchor();
      const url = new URL(win.location.href);
      const params = new URLSearchParams(url.hash.replace(/^#/, ''));
      Object.keys(updates || {}).forEach(function (key) {
        const val = updates[key];
        if (val === null || val === undefined || val === '') params.delete(key);
        else params.set(key, val);
      });
      (removals || []).forEach(function (key) { params.delete(key); });
      if (ui.pendingAnchor && ui.pendingAnchor.id) {
        params.set('location', ui.pendingAnchor.id);
      }
      const nextHash = params.toString();
      url.hash = nextHash ? '#' + nextHash : '';
      win.location.href = url.href;
    }

    function selectWitness(witnessId, orationLang) {
      closePopover();
      // No witness: each text in the version held for it.
      navigateWithHash({ orations: orationLang || 'en', 'translation-witness': witnessId || null },
        ['_candidate-translation-witness']);
    }

    /* ------------------------------------------------------------------
     * Build the toolbar
     * ------------------------------------------------------------------ */
    const bar = doc.createElement('div');
    bar.className = 'reader-workspace-bar';
    bar.setAttribute('role', 'region');
    bar.setAttribute('aria-label', 'Reader toolbar');

    const inner = doc.createElement('div');
    inner.className = 'ws-bar-inner';

    const leftAxis = doc.createElement('div');
    leftAxis.className = 'ws-axis-left';

    // Date and its two steps. Today stands after them, never between: its
    // appearance must not move Next from under the reader's finger.
    const locusCluster = doc.createElement('div');
    locusCluster.className = 'ws-date-cluster';
    let prevDayBtn = null;
    let locusChip = null;
    let todayBtn = null;
    let nextDayBtn = null;
    if (entrance === 'day') {
      prevDayBtn = doc.createElement('button');
      prevDayBtn.type = 'button';
      prevDayBtn.className = 'ws-step-btn';
      prevDayBtn.setAttribute('aria-label', 'Previous day');
      prevDayBtn.title = 'Previous day';
      prevDayBtn.textContent = '‹';
      prevDayBtn.addEventListener('click', function () {
        const btn = doc.getElementById('previous-date');
        if (btn) btn.click();
      });

      locusChip = doc.createElement('button');
      locusChip.type = 'button';
      locusChip.className = 'ws-locus-chip';
      locusChip.title = 'Change date, missal, or texts';
      locusChip.setAttribute('aria-haspopup', 'dialog');
      locusChip.textContent = 'Date';
      locusChip.addEventListener('click', function () {
        forward('date', locusChip);
      });

      todayBtn = doc.createElement('button');
      todayBtn.type = 'button';
      todayBtn.className = 'ws-today-btn';
      todayBtn.textContent = 'Today';
      todayBtn.hidden = true;
      todayBtn.addEventListener('click', function () {
        const btn = doc.getElementById('today-date');
        if (btn) btn.click();
      });

      nextDayBtn = doc.createElement('button');
      nextDayBtn.type = 'button';
      nextDayBtn.className = 'ws-step-btn';
      nextDayBtn.setAttribute('aria-label', 'Next day');
      nextDayBtn.title = 'Next day';
      nextDayBtn.textContent = '›';
      nextDayBtn.addEventListener('click', function () {
        const btn = doc.getElementById('next-date');
        if (btn) btn.click();
      });

      locusCluster.append(prevDayBtn, locusChip, nextDayBtn);
    } else {
      locusChip = doc.createElement('button');
      locusChip.type = 'button';
      locusChip.className = 'ws-locus-chip';
      locusChip.title = 'Choose or search for a Mass';
      locusChip.setAttribute('aria-haspopup', 'dialog');
      locusChip.textContent = 'Choose a Mass';
      locusChip.addEventListener('click', function () {
        forward('browse', locusChip);
      });
      locusCluster.appendChild(locusChip);
    }
    leftAxis.appendChild(locusCluster);
    if (todayBtn) leftAxis.appendChild(todayBtn);

    // Edition and formulary chips: in the bar when it is wide, under the
    // title otherwise. Each popover is anchored to its own chip.
    const chips = doc.createElement('div');
    chips.className = 'ws-chips';

    const formularyWrap = doc.createElement('div');
    formularyWrap.className = 'ws-formulary-wrap';

    const formularyChip = doc.createElement('button');
    formularyChip.type = 'button';
    formularyChip.className = 'ws-formulary-chip';
    formularyChip.setAttribute('aria-expanded', 'false');
    formularyChip.setAttribute('aria-haspopup', 'true');
    formularyChip.setAttribute('aria-controls', 'workspace-formulary-popover');
    formularyChip.hidden = true;

    const formularyPopover = doc.createElement('div');
    formularyPopover.id = 'workspace-formulary-popover';
    formularyPopover.className = 'workspace-popover';
    formularyPopover.setAttribute('role', 'region');
    formularyPopover.setAttribute('aria-label', 'Masses and Mass forms');
    formularyPopover.tabIndex = -1;
    formularyPopover.hidden = true;

    formularyChip.addEventListener('click', function (event) {
      event.stopPropagation();
      toggleFormularyPopover();
    });
    formularyPopover.addEventListener('click', function (event) {
      event.stopPropagation();
    });

    formularyWrap.append(formularyChip, formularyPopover);

    const witnessWrap = doc.createElement('div');
    witnessWrap.className = 'ws-witness-wrap';

    const witnessChip = doc.createElement('button');
    witnessChip.type = 'button';
    witnessChip.className = 'ws-witness-chip';
    witnessChip.setAttribute('aria-expanded', 'false');
    witnessChip.setAttribute('aria-haspopup', 'true');
    witnessChip.setAttribute('aria-controls', 'workspace-witness-popover');
    witnessChip.hidden = true;

    const popover = doc.createElement('div');
    popover.id = 'workspace-witness-popover';
    popover.className = 'workspace-popover';
    popover.setAttribute('role', 'region');
    popover.setAttribute('aria-label', 'Edition and version');
    popover.tabIndex = -1;
    popover.hidden = true;

    witnessChip.addEventListener('click', function (event) {
      event.stopPropagation();
      togglePopover();
    });
    popover.addEventListener('click', function (event) {
      event.stopPropagation();
    });

    witnessWrap.append(witnessChip, popover);
    chips.append(witnessWrap, formularyWrap);

    const rightAxis = doc.createElement('div');
    rightAxis.className = 'ws-axis-right';

    // Quiet inline Mode switcher (plain buttons with aria-pressed — NEVER role=radio!)
    const modeGroup = doc.createElement('div');
    modeGroup.className = 'ws-mode-group';
    modeGroup.setAttribute('role', 'group');
    modeGroup.setAttribute('aria-label', 'Reading mode');
    const modePills = new Map();
    [['read', 'Read'], ['missal', 'Missal'], ['study', 'Study'], ['compare', 'Compare']].forEach(function (pair) {
      const btn = doc.createElement('button');
      btn.type = 'button';
      btn.className = 'ws-mode-pill';
      btn.dataset.workspaceMode = pair[0];
      btn.setAttribute('aria-pressed', pair[0] === 'read' ? 'true' : 'false');
      btn.textContent = pair[1];
      btn.addEventListener('click', function () {
        if (pair[0] === 'compare') {
          forward('mode', btn);
          const cmpBtn = doc.querySelector('#mode-surface [data-mode="compare"]');
          if (cmpBtn) cmpBtn.click();
          return;
        }
        const targetBtn = doc.querySelector('#mode-surface [data-mode="' + pair[0] + '"]');
        if (targetBtn) targetBtn.click();
      });
      modeGroup.appendChild(btn);
      modePills.set(pair[0], btn);
    });
    rightAxis.appendChild(modeGroup);

    // One language control. It writes the keys Settings lists separately.
    const languageGroup = doc.createElement('div');
    languageGroup.className = 'ws-mode-group ws-language-group';
    languageGroup.setAttribute('role', 'group');
    languageGroup.setAttribute('aria-label', 'Language');
    const languageButtons = new Map();
    [['translation', 'English'], ['latin', 'Latin'], ['both', 'Both']].forEach(function (pair) {
      const btn = doc.createElement('button');
      btn.type = 'button';
      btn.className = 'ws-mode-pill';
      btn.dataset.workspaceLanguage = pair[0];
      btn.setAttribute('aria-pressed', 'false');
      btn.textContent = pair[1];
      btn.addEventListener('click', function () {
        if (settings()) settings().chooseLanguage(pair[0]);
      });
      languageGroup.appendChild(btn);
      languageButtons.set(pair[0], btn);
    });

    const settingsBtn = doc.createElement('button');
    settingsBtn.type = 'button';
    settingsBtn.className = 'ws-wing-toggle ws-settings-btn';
    settingsBtn.dataset.readerSettingsOpen = '';
    settingsBtn.setAttribute('aria-haspopup', 'dialog');
    settingsBtn.setAttribute('aria-controls', 'settings-surface');
    settingsBtn.setAttribute('aria-expanded', 'false');
    settingsBtn.setAttribute('aria-label', 'Settings');
    settingsBtn.title = 'Settings: languages, text size, notes';
    settingsBtn.textContent = 'Aa';

    // Independent Wing Toggles
    const wingsGroup = doc.createElement('div');
    wingsGroup.className = 'ws-axis';
    wingsGroup.setAttribute('role', 'group');
    wingsGroup.setAttribute('aria-label', 'Side panels');

    const contentsWingBtn = doc.createElement('button');
    contentsWingBtn.type = 'button';
    contentsWingBtn.className = 'ws-wing-toggle';
    contentsWingBtn.setAttribute('aria-expanded', 'false');
    contentsWingBtn.setAttribute('aria-controls', 'workspace-contents-wing');
    contentsWingBtn.textContent = 'Contents';
    contentsWingBtn.title = 'Show or hide the parts of this Mass';
    contentsWingBtn.addEventListener('click', function () {
      setContentsWing(!ui.contentsOpen);
      if (ui.contentsOpen) contentsWing.focus({ preventScroll: true });
    });

    const inspectorWingBtn = doc.createElement('button');
    inspectorWingBtn.type = 'button';
    inspectorWingBtn.className = 'ws-wing-toggle';
    inspectorWingBtn.setAttribute('aria-expanded', 'false');
    inspectorWingBtn.setAttribute('aria-controls', 'workspace-inspector-wing');
    inspectorWingBtn.textContent = 'Sources';
    inspectorWingBtn.title = 'Show or hide the edition, its sources, and links';
    inspectorWingBtn.addEventListener('click', function () {
      setInspectorWing(!ui.inspectorOpen);
      if (ui.inspectorOpen) inspectorWing.focus({ preventScroll: true });
    });

    wingsGroup.append(contentsWingBtn, inspectorWingBtn);
    rightAxis.append(languageGroup, settingsBtn, wingsGroup);

    inner.append(leftAxis, rightAxis);
    bar.append(inner);
    masthead.after(bar);

    const identity = shell.querySelector('.reader-identity');
    const oneRowQuery = typeof win.matchMedia === 'function'
      ? win.matchMedia('(min-width: 72rem)') : { matches: true };
    function placeChips() {
      const coverage = identity && identity.querySelector('.reader-first, .reader-by-name, .reader-coverage');
      if (oneRowQuery.matches || !identity) leftAxis.appendChild(chips);
      else identity.insertBefore(chips, coverage);
    }
    placeChips();
    if (typeof oneRowQuery.addEventListener === 'function') {
      oneRowQuery.addEventListener('change', function () {
        closePopover();
        closeFormularyPopover();
        // The panels and their two toggles belong to the wide layout alone.
        if (!oneRowQuery.matches) {
          setContentsWing(false, false);
          setInspectorWing(false, ui.inspectorTab, false);
        }
        placeChips();
      });
    }

    /* ------------------------------------------------------------------
     * Build Left Non-Modal Contents Wing & Right Non-Modal Inspector Wing
     * ------------------------------------------------------------------ */
    const contentsWing = doc.createElement('aside');
    contentsWing.id = 'workspace-contents-wing';
    contentsWing.dataset.workspacePanel = 'contents';
    contentsWing.setAttribute('aria-label', 'Mass outline');
    contentsWing.tabIndex = -1;
    contentsWing.hidden = true;

    const contentsHead = doc.createElement('header');
    contentsHead.className = 'ws-panel-head';
    const contentsTitleWrap = doc.createElement('div');
    const contentsHeading = doc.createElement('h2');
    contentsHeading.className = 'ws-panel-title';
    contentsHeading.textContent = 'Contents';
    const contentsCount = doc.createElement('span');
    contentsCount.className = 'ws-panel-count';
    contentsHeading.appendChild(contentsCount);
    contentsTitleWrap.appendChild(contentsHeading);
    const contentsClose = doc.createElement('button');
    contentsClose.type = 'button';
    contentsClose.className = 'ws-panel-close';
    contentsClose.setAttribute('aria-label', 'Close Contents panel');
    contentsClose.textContent = '×';
    contentsClose.addEventListener('click', function () {
      setContentsWing(false);
      contentsWingBtn.focus({ preventScroll: true });
    });
    contentsHead.append(contentsTitleWrap, contentsClose);

    const contentsNav = doc.createElement('nav');
    contentsNav.className = 'ws-panel-body';
    contentsNav.setAttribute('aria-label', 'Reading outline');
    contentsWing.append(contentsHead, contentsNav);

    const inspectorWing = doc.createElement('aside');
    inspectorWing.id = 'workspace-inspector-wing';
    inspectorWing.dataset.workspacePanel = 'inspector';
    inspectorWing.setAttribute('aria-label', 'Sources and links');
    inspectorWing.tabIndex = -1;
    inspectorWing.hidden = true;

    const inspectorHead = doc.createElement('header');
    inspectorHead.className = 'ws-panel-head';
    const inspectorHeading = doc.createElement('h2');
    inspectorHeading.className = 'ws-panel-title';
    inspectorHeading.textContent = 'Sources and links';
    const inspectorClose = doc.createElement('button');
    inspectorClose.type = 'button';
    inspectorClose.className = 'ws-panel-close';
    inspectorClose.setAttribute('aria-label', 'Close Sources panel');
    inspectorClose.textContent = '×';
    inspectorClose.addEventListener('click', function () {
      setInspectorWing(false);
      inspectorWingBtn.focus({ preventScroll: true });
    });
    inspectorHead.append(inspectorHeading, inspectorClose);

    const tabBar = doc.createElement('div');
    tabBar.className = 'ws-tabs';
    tabBar.setAttribute('role', 'tablist');
    tabBar.setAttribute('aria-label', 'Sources sections');
    const tabButtons = new Map();
    TABS.forEach(function (tab, idx) {
      const btn = doc.createElement('button');
      btn.type = 'button';
      btn.id = 'ws-tab-' + tab.id;
      btn.className = 'ws-tab';
      btn.setAttribute('role', 'tab');
      btn.setAttribute('aria-controls', 'workspace-inspector-panel');
      btn.setAttribute('aria-selected', tab.id === ui.inspectorTab ? 'true' : 'false');
      btn.tabIndex = tab.id === ui.inspectorTab ? 0 : -1;
      btn.textContent = tab.label;
      btn.addEventListener('click', function () {
        ui.inspectorTab = tab.id;
        persistPrefs();
        renderInspector();
      });
      btn.addEventListener('keydown', function (event) {
        if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight' && event.key !== 'Home' && event.key !== 'End') return;
        event.preventDefault();
        const nextIdx = event.key === 'Home' ? 0
          : event.key === 'End' ? TABS.length - 1
          : (idx + (event.key === 'ArrowRight' ? 1 : -1) + TABS.length) % TABS.length;
        const nextTab = TABS[nextIdx];
        ui.inspectorTab = nextTab.id;
        persistPrefs();
        renderInspector();
        const nextBtn = tabButtons.get(nextTab.id);
        if (nextBtn) nextBtn.focus({ preventScroll: true });
      });
      tabBar.appendChild(btn);
      tabButtons.set(tab.id, btn);
    });

    const inspectorBody = doc.createElement('div');
    inspectorBody.id = 'workspace-inspector-panel';
    inspectorBody.className = 'ws-panel-body';
    inspectorBody.setAttribute('role', 'tabpanel');
    inspectorBody.setAttribute('aria-labelledby', 'ws-tab-' + ui.inspectorTab);

    inspectorWing.append(inspectorHead, tabBar, inspectorBody);
    // The panels stand over the page's sides, but Tab reaches them from their buttons.
    bar.after(contentsWing, inspectorWing);

    /* ------------------------------------------------------------------
     * Wing & Popover State Controllers
     * ------------------------------------------------------------------ */
    function isWideDesktop() {
      return typeof win.matchMedia === 'function' ? win.matchMedia('(min-width: 86rem)').matches : false;
    }

    function setContentsWing(open, persist) {
      ui.contentsOpen = Boolean(open);
      if (ui.contentsOpen && !isWideDesktop() && ui.inspectorOpen) {
        ui.inspectorOpen = false;
        inspectorWing.hidden = true;
        inspectorWingBtn.setAttribute('aria-expanded', 'false');
        shell.dataset.workspaceInspector = 'closed';
      }
      contentsWing.hidden = !ui.contentsOpen;
      contentsWingBtn.setAttribute('aria-expanded', String(ui.contentsOpen));
      shell.dataset.workspaceContents = ui.contentsOpen ? 'open' : 'closed';
      if (persist !== false && isWideDesktop()) persistPrefs();
      syncContentsWing();
    }

    function setInspectorWing(open, tabId, persist) {
      ui.inspectorOpen = Boolean(open);
      if (ui.inspectorOpen && !isWideDesktop() && ui.contentsOpen) {
        ui.contentsOpen = false;
        contentsWing.hidden = true;
        contentsWingBtn.setAttribute('aria-expanded', 'false');
        shell.dataset.workspaceContents = 'closed';
      }
      if (tabId && TABS.some(function (t) { return t.id === tabId; })) {
        ui.inspectorTab = tabId;
      }
      inspectorWing.hidden = !ui.inspectorOpen;
      inspectorWingBtn.setAttribute('aria-expanded', String(ui.inspectorOpen));
      shell.dataset.workspaceInspector = ui.inspectorOpen ? 'open' : 'closed';
      if (persist !== false && isWideDesktop()) persistPrefs();
      if (ui.inspectorOpen) renderInspector();
    }

    /** Below its own chip, inside the window on either side. */
    function positionPopover(popEl, chipEl) {
      if (typeof chipEl.getBoundingClientRect !== 'function') return;
      const chip = chipEl.getBoundingClientRect();
      const wrap = chipEl.parentElement.getBoundingClientRect();
      const width = popEl.offsetWidth || 360;
      const edge = 12;
      const left = Math.max(edge, Math.min(chip.left, doc.documentElement.clientWidth - width - edge));
      popEl.style.left = (left - wrap.left) + 'px';
      const dock = shell.querySelector('.reader-actions');
      const floor = dock && !oneRowQuery.matches ? dock.getBoundingClientRect().top : win.innerHeight;
      popEl.style.maxHeight = Math.max(160, floor - chip.bottom - 2 * edge) + 'px';
    }

    function closePopover() {
      if (!ui.popoverOpen) return;
      ui.popoverOpen = false;
      popover.hidden = true;
      witnessChip.setAttribute('aria-expanded', 'false');
    }

    function closeFormularyPopover() {
      if (!ui.formularyPopoverOpen) return;
      ui.formularyPopoverOpen = false;
      formularyPopover.hidden = true;
      formularyChip.setAttribute('aria-expanded', 'false');
    }

    function togglePopover() {
      if (ui.popoverOpen) {
        closePopover();
        return;
      }
      closeFormularyPopover();
      renderWitnessPopover();
      ui.popoverOpen = true;
      popover.hidden = false;
      positionPopover(popover, witnessChip);
      witnessChip.setAttribute('aria-expanded', 'true');
      popover.focus({ preventScroll: true });
    }

    function toggleFormularyPopover() {
      if (ui.formularyPopoverOpen) {
        closeFormularyPopover();
        return;
      }
      closePopover();
      renderFormularyPopover();
      ui.formularyPopoverOpen = true;
      formularyPopover.hidden = false;
      positionPopover(formularyPopover, formularyChip);
      formularyChip.setAttribute('aria-expanded', 'true');
      formularyPopover.focus({ preventScroll: true });
    }

    doc.addEventListener('click', function () {
      if (ui.popoverOpen) closePopover();
      if (ui.formularyPopoverOpen) closeFormularyPopover();
    });

    doc.addEventListener('keydown', function (event) {
      if (event.key !== 'Escape') return;
      if (shell.querySelector('dialog[open]')) return;
      if (ui.popoverOpen) {
        event.preventDefault();
        closePopover();
        witnessChip.focus({ preventScroll: true });
      } else if (ui.formularyPopoverOpen) {
        event.preventDefault();
        closeFormularyPopover();
        formularyChip.focus({ preventScroll: true });
      } else {
        // A side panel may stay open while one reads: Escape is for the one in use.
        [[contentsWing, contentsWingBtn, setContentsWing], [inspectorWing, inspectorWingBtn,
          function (open) { setInspectorWing(open); }]].forEach(function (panel) {
          if (panel[0].hidden || !(panel[0].contains(doc.activeElement) || panel[1] === doc.activeElement)) return;
          event.preventDefault();
          panel[2](false);
          panel[1].focus({ preventScroll: true });
        });
      }
    });

    /* ------------------------------------------------------------------
     * Render Formulary & Mass Form Cards (shared by Popover & Inspector)
     * ------------------------------------------------------------------ */
    function buildFormularyGroups(readingOptions, closeOnPick) {
      const wrap = doc.createElement('div');
      wrap.className = 'ws-formulary-groups';
      const branches = (readingOptions && readingOptions.branches) || [];
      branches.forEach(function (branch) {
        const group = doc.createElement('div');
        group.className = 'ws-formulary-group';
        if (branch.territory) group.dataset.territorialBranch = branch.territory;
        if (branch.territoryLabel) {
          const head = doc.createElement('p');
          head.className = 'ws-pop-group-label';
          head.textContent = branch.territoryLabel;
          group.appendChild(head);
        }
        const both = branch.forms.length > 1 && branch.readable.length > 1;
        function activateReading(massKey, formId) {
          if (closeOnPick) closeFormularyPopover();
          if (typeof branch.select === 'function') {
            branch.select(massKey, formId);
          } else if (formId) {
            navigateWithHash({ form: formId }, ['location', 'translation-witness', '_candidate-translation-witness']);
          }
        }
        if (branch.forms.length > 1) {
          if (both || readingOptions.multiple) {
            const sub = doc.createElement('p');
            sub.className = 'ws-pop-sublabel';
            sub.textContent = 'Forms of this Mass';
            group.appendChild(sub);
          }
          const list = doc.createElement('div');
          list.className = 'ws-witness-cards';
          list.setAttribute('role', 'group');
          list.setAttribute('aria-label', branch.territoryLabel ? branch.territoryLabel + ' · Forms of this Mass' : 'Forms of this Mass');
          branch.forms.forEach(function (form) {
            const card = doc.createElement(form.active ? 'div' : 'button');
            card.className = 'ws-witness-card' + (form.active ? ' is-current' : '');
            card.dataset.form = form.id;
            card.dataset.mass = branch.massKey;
            if (branch.territory) card.dataset.territorialBranch = branch.territory;
            if (form.active) {
              card.setAttribute('aria-current', 'true');
            } else {
              card.type = 'button';
              card.addEventListener('click', function () {
                activateReading(branch.massKey, form.id);
              });
            }
            const top = doc.createElement('span');
            top.className = 'ws-wc-top';
            const titleNode = doc.createElement('span');
            titleNode.className = 'ws-wc-title';
            titleNode.textContent = form.label;
            top.appendChild(titleNode);
            if (form.active) {
              const check = doc.createElement('span');
              check.className = 'ws-wc-check';
              check.setAttribute('aria-hidden', 'true');
              check.textContent = '✓';
              top.appendChild(check);
            }
            card.appendChild(top);
            if (form.original || form.active) {
              const meta = doc.createElement('span');
              meta.className = 'ws-wc-meta';
              if (form.original) {
                const orig = doc.createElement('span');
                orig.className = 'ws-wc-original';
                orig.lang = 'la';
                orig.textContent = form.original;
                meta.appendChild(orig);
              }
              if (form.active) {
                const badge = doc.createElement('span');
                badge.textContent = form.original ? '· Reading' : 'Reading';
                meta.appendChild(badge);
              }
              card.appendChild(meta);
            }
            list.appendChild(card);
          });
          group.appendChild(list);
        }
        if (branch.readable.length > 1) {
          if (both || readingOptions.multiple) {
            const sub = doc.createElement('p');
            sub.className = 'ws-pop-sublabel';
            sub.textContent = 'Masses for this date';
            group.appendChild(sub);
          }
          const list = doc.createElement('div');
          list.className = 'ws-witness-cards';
          list.setAttribute('role', 'group');
          list.setAttribute('aria-label', branch.territoryLabel ? branch.territoryLabel + ' · Masses for this date' : 'Masses for this date');
          branch.readable.forEach(function (entry) {
            const card = doc.createElement(entry.active ? 'div' : 'button');
            card.className = 'ws-witness-card' + (entry.active ? ' is-current' : '');
            card.dataset.mass = entry.key;
            if (branch.territory) card.dataset.territorialBranch = branch.territory;
            if (entry.active) {
              card.setAttribute('aria-current', 'true');
            } else {
              card.type = 'button';
              card.addEventListener('click', function () {
                activateReading(entry.key, null);
              });
            }
            const top = doc.createElement('span');
            top.className = 'ws-wc-top';
            const titleNode = doc.createElement('span');
            titleNode.className = 'ws-wc-title';
            titleNode.textContent = entry.label;
            top.appendChild(titleNode);
            if (entry.active) {
              const check = doc.createElement('span');
              check.className = 'ws-wc-check';
              check.setAttribute('aria-hidden', 'true');
              check.textContent = '✓';
              top.appendChild(check);
            }
            card.appendChild(top);
            const bits = [entry.standing, entry.active ? 'Reading' : ''].filter(Boolean);
            if (bits.length) {
              const meta = doc.createElement('span');
              meta.className = 'ws-wc-meta';
              meta.textContent = bits.join(' · ');
              card.appendChild(meta);
            }
            list.appendChild(card);
          });
          group.appendChild(list);
        }
        if (branch.canReturnToDay) {
          const backBtn = doc.createElement('button');
          backBtn.type = 'button';
          backBtn.className = 'ws-pop-action';
          backBtn.style.marginTop = '0.45rem';
          backBtn.textContent = 'Return to the calendar day';
          backBtn.addEventListener('click', function () {
            activateReading(null, null);
          });
          group.appendChild(backBtn);
        }
        wrap.appendChild(group);
      });
      return wrap;
    }

    function renderFormularyPopover() {
      const snap = currentSnapshot();
      formularyPopover.replaceChildren();
      if (!snap || !snap.readingOptions || !snap.readingOptions.hasOptions) return;
      const opts = snap.readingOptions;
      const onlyForms = !opts.multiple && opts.branches.length === 1 &&
        opts.branches[0].forms.length > 1 && opts.branches[0].readable.length < 2;
      const onlyReadable = !opts.multiple && opts.branches.length === 1 &&
        opts.branches[0].readable.length > 1 && opts.branches[0].forms.length < 2;
      const head = doc.createElement('div');
      head.className = 'ws-pop-head';
      const h = doc.createElement('h3');
      h.className = 'ws-pop-title';
      h.textContent = onlyForms ? 'Forms of this Mass'
        : (onlyReadable ? 'Masses for this date' : 'Mass forms');
      const sub = doc.createElement('p');
      sub.className = 'ws-pop-sub';
      sub.textContent = snap.date ? compactDateLabel(snap.date) : (snap.mass && snap.mass.name || '');
      head.append(h, sub);
      formularyPopover.appendChild(head);

      formularyPopover.appendChild(buildFormularyGroups(opts, true));

      const actions = doc.createElement('div');
      actions.className = 'ws-pop-actions';
      const moreBtn = doc.createElement('button');
      moreBtn.type = 'button';
      moreBtn.className = 'ws-pop-action';
      moreBtn.textContent = entrance === 'day' ? 'Date and Mass…' : 'Browse and search…';
      moreBtn.addEventListener('click', function () {
        closeFormularyPopover();
        forward(entrance === 'day' ? 'date' : 'browse', formularyChip);
      });
      actions.appendChild(moreBtn);
      formularyPopover.appendChild(actions);
    }

    /* ------------------------------------------------------------------
     * Render Witness Cards (shared by Popover & Inspector Edition tab)
     * ------------------------------------------------------------------ */
    // `reading` is false while the prayers are in Latin: a version offered then
    // is a way out of Latin, and none of them is the one on the page.
    function buildWitnessCards(witnessInfo, targetLang, reading) {
      const list = doc.createElement('div');
      list.className = 'ws-witness-cards';
      const held = (witnessInfo && witnessInfo.choices) || [];
      const choices = reading && held.length > 1
        ? [{ id: '', shortTitle: 'Whichever has the text', countText: 'Each text from a book that has it',
          active: witnessInfo.unresolved }].concat(held) : held;
      choices.forEach(function (item) {
        const active = Boolean(reading && item.active);
        const card = doc.createElement('button');
        card.type = 'button';
        card.className = 'ws-witness-card';
        card.dataset.translationWitness = item.id;
        card.setAttribute('aria-pressed', String(active));
        card.title = item.title || item.fullLabel || item.id;

        const top = doc.createElement('span');
        top.className = 'ws-wc-top';
        const titleNode = doc.createElement('span');
        titleNode.className = 'ws-wc-title';
        titleNode.textContent = item.shortTitle || item.title;
        top.appendChild(titleNode);
        if (active) {
          const check = doc.createElement('span');
          check.className = 'ws-wc-check';
          check.setAttribute('aria-hidden', 'true');
          check.textContent = '✓';
          top.appendChild(check);
        }
        card.appendChild(top);

        if (Number.isInteger(item.available) && Number.isInteger(item.total) && item.total > 0) {
          const pct = Math.max(4, Math.min(100, Math.round((item.available / item.total) * 100)));
          const track = doc.createElement('span');
          track.className = 'ws-wc-bar';
          track.setAttribute('aria-hidden', 'true');
          const fill = doc.createElement('span');
          fill.className = 'ws-wc-bar-fill';
          fill.style.width = pct + '%';
          track.appendChild(fill);
          card.appendChild(track);
        }

        const meta = doc.createElement('span');
        meta.className = 'ws-wc-meta';
        const bits = [];
        if (item.countText) bits.push(item.countText);
        if (item.detail) bits.push(item.detail);
        else if (item.rights) bits.push(win.Triptych.rightsWords(item.rights));
        meta.textContent = bits.join(' · ');
        if (bits.length) card.appendChild(meta);

        card.addEventListener('click', function () {
          selectWitness(item.id, targetLang || 'en');
        });
        list.appendChild(card);
      });
      return list;
    }

    function openCompareWitnesses() {
      closePopover();
      forward('mode', witnessChip);
      const cmpBtn = doc.querySelector('#mode-surface [data-mode="compare"]');
      if (cmpBtn) cmpBtn.click();
      const optional = win.TriptychReaderOptionalRuntime;
      // The form may still be loading; its own opening click comes first.
      (optional ? optional.compare() : Promise.resolve()).then(function () {
        const dim = doc.getElementById('reader-compare-dimension');
        if (!dim) return;
        dim.value = 'translation-witness';
        dim.dispatchEvent(new Event('change', { bubbles: true }));
      }, function () { /* The form says that it did not load. */ });
    }

    function versionName(lang) {
      return lang === 'en' ? 'English version' : win.Triptych.languageName(lang) + ' version';
    }

    function editionLabel(snap) {
      return snap && snap.missal ? win.Triptych.missalLabel(snap.missal) : '';
    }

    function renderWitnessPopover() {
      const snap = currentSnapshot();
      popover.replaceChildren();
      if (!snap || !snap.state) return;
      const orations = snap.state.languages && snap.state.languages.orations || 'la';

      const missals = entrance === 'day' && doc.getElementById('reader-missal');
      const editionId = snap.state.edition && snap.state.edition.id;
      const heading = doc.createElement('h3');
      heading.className = 'ws-pop-title';
      heading.textContent = 'Missal';
      popover.appendChild(heading);
      if (missals && missals.options.length > 1) {
        const list = doc.createElement('div');
        list.className = 'ws-witness-cards ws-edition-cards';
        Array.from(missals.options).forEach(function (option) {
          const card = doc.createElement('button');
          card.type = 'button';
          card.className = 'ws-witness-card';
          card.dataset.edition = option.value;
          card.setAttribute('aria-pressed', String(option.value === editionId));
          const top = doc.createElement('span');
          top.className = 'ws-wc-top';
          const name = doc.createElement('span');
          name.className = 'ws-wc-title';
          name.textContent = option.textContent;
          top.appendChild(name);
          if (option.value === editionId) {
            const check = doc.createElement('span');
            check.className = 'ws-wc-check';
            check.setAttribute('aria-hidden', 'true');
            check.textContent = '✓';
            top.appendChild(check);
          }
          card.appendChild(top);
          card.addEventListener('click', function () {
            closePopover();
            witnessChip.focus({ preventScroll: true });
            if (settings()) settings().chooseMissal(option.value);
          });
          list.appendChild(card);
        });
        popover.appendChild(list);
      } else {
        const held = doc.createElement('p');
        held.className = 'ws-note';
        held.textContent = editionLabel(snap);
        popover.appendChild(held);
      }

      const activeList = orations !== 'la' ? snap.witnesses : snap.englishWitnesses;
      const versions = doc.createElement('h3');
      versions.className = 'ws-pop-title';
      versions.textContent = orations === 'la' ? 'Read the prayers in English' : versionName(orations);
      popover.appendChild(versions);
      if (activeList && activeList.choices && activeList.choices.length) {
        popover.appendChild(buildWitnessCards(activeList, orations === 'la' ? 'en' : orations, orations !== 'la'));
      } else {
        const empty = doc.createElement('p');
        empty.className = 'ws-note';
        empty.textContent = snap.outcome === 'unresolved' ? 'Choose a Mass first. The versions of its prayers will stand here.'
          : orations === 'es' ? 'No se dispone de una traducción al español para esta selección.'
          : 'No English version of these prayers is held.';
        if (orations === 'es' && snap.outcome !== 'unresolved') empty.lang = 'es';
        popover.appendChild(empty);
      }

      const actions = doc.createElement('div');
      actions.className = 'ws-pop-actions';
      if (entrance === 'propers') {
        const browseBtn = doc.createElement('button');
        browseBtn.type = 'button';
        browseBtn.className = 'ws-pop-action';
        browseBtn.textContent = 'Another missal or Mass…';
        browseBtn.addEventListener('click', function () {
          closePopover();
          forward('browse', witnessChip);
        });
        actions.appendChild(browseBtn);
        if (activeList && activeList.choices && activeList.choices.length >= 2) {
          const cmpBtn = doc.createElement('button');
          cmpBtn.type = 'button';
          cmpBtn.className = 'ws-pop-action';
          cmpBtn.textContent = 'Compare versions';
          cmpBtn.addEventListener('click', openCompareWitnesses);
          actions.appendChild(cmpBtn);
        }
      }
      const moreBtn = doc.createElement('button');
      moreBtn.type = 'button';
      moreBtn.className = 'ws-pop-action';
      moreBtn.textContent = 'Settings…';
      moreBtn.addEventListener('click', function () {
        closePopover();
        if (settings()) settings().open(witnessChip);
      });
      actions.appendChild(moreBtn);
      popover.appendChild(actions);
    }

    /** Open an action's own sheet, with focus to come back to this control. */
    let sheetOpener = null;
    function forward(name, from) {
      sheetOpener = from || null;
      if (from) from.focus({ preventScroll: true });
      const act = shell.querySelector('[data-reader-action="' + name + '"]');
      if (act) act.click();
    }

    // The shell returns focus to the dock, which the wide layout hides. Focus
    // then comes back to the toolbar: the control used, or the mode in force.
    shell.querySelectorAll('[data-reader-surface]').forEach(function (surface) {
      surface.addEventListener('close', function () {
        if (!oneRowQuery.matches || doc.activeElement !== doc.body || shell.querySelector('dialog[open]')) return;
        const target = sheetOpener && sheetOpener.isConnected && sheetOpener.getClientRects().length
          ? sheetOpener : bar.querySelector('[data-workspace-mode][aria-pressed="true"]');
        if (target) target.focus({ preventScroll: true });
      });
    });

    /* ------------------------------------------------------------------
     * Left Contents Wing Sync & Scroll-Spy (NEVER uses data-reader-location)
     * ------------------------------------------------------------------ */
    const outlineButtons = new Map();
    let spyObserver = null;

    // A closed panel is left empty. Building and measuring it cost a whole
    // page layout on every render, for a list nobody could see.
    function syncContentsWing() {
      outlineButtons.clear();
      ui.activeOutlineId = null;
      contentsNav.replaceChildren();
      const sourceNav = ui.contentsOpen && shell.querySelector('[data-reader-contents]');
      if (!sourceNav) {
        if (spyObserver) spyObserver.disconnect();
        spyObserver = null;
        return;
      }
      const frag = doc.createDocumentFragment();
      let count = 0;
      Array.from(sourceNav.children).forEach(function (child) {
        if (child.classList && child.classList.contains('contents-division')) {
          const group = doc.createElement('p');
          group.className = 'ws-outline-group';
          group.textContent = child.textContent;
          frag.appendChild(group);
          return;
        }
        const locId = child.dataset && child.dataset.readerLocation;
        if (!locId) return;
        count += 1;
        const btn = doc.createElement('button');
        btn.type = 'button';
        btn.className = 'ws-outline-btn';
        btn.dataset.workspaceJump = locId;
        const num = doc.createElement('span');
        num.className = 'ws-outline-num';
        num.textContent = child.dataset.ordinal || String(count).padStart(2, '0');
        const label = doc.createElement('span');
        label.textContent = child.textContent;
        btn.append(num, label);
        // The Contents sheet's own entry does the jump, so that the address
        // names the place and the reading takes focus from here too.
        btn.addEventListener('click', function () {
          child.click();
          setActiveOutline(locId);
        });
        frag.appendChild(btn);
        outlineButtons.set(locId, btn);
      });
      contentsCount.textContent = count ? '· ' + count : '';
      if (!count) {
        const empty = doc.createElement('p');
        empty.className = 'ws-note';
        empty.textContent = 'The parts are listed when a Mass is open.';
        frag.appendChild(empty);
      }
      contentsNav.appendChild(frag);
      setupScrollSpy();
      updateScrollSpy();
    }

    function setActiveOutline(locId) {
      if (ui.activeOutlineId === locId) return;
      if (ui.activeOutlineId && outlineButtons.has(ui.activeOutlineId)) {
        outlineButtons.get(ui.activeOutlineId).removeAttribute('aria-current');
      }
      ui.activeOutlineId = locId;
      const next = locId ? outlineButtons.get(locId) : null;
      if (next) {
        next.setAttribute('aria-current', 'location');
        if (ui.contentsOpen && typeof next.scrollIntoView === 'function') {
          const box = next.getBoundingClientRect();
          const port = contentsNav.getBoundingClientRect();
          if (box.top < port.top || box.bottom > port.bottom) {
            next.scrollIntoView({ block: 'nearest', behavior: 'auto' });
          }
        }
      }
    }

    function updateScrollSpy() {
      if (!ui.contentsOpen || !outlineButtons.size) return;
      const line = Math.max(96, Math.min(win.innerHeight * 0.34, 260));
      const nodes = Array.from(reading.querySelectorAll('[data-semantic-location]'));
      let winner = null;
      for (const node of nodes) {
        const id = node.dataset.semanticLocation;
        if (!outlineButtons.has(id)) continue;
        if (node.getBoundingClientRect().top <= line) winner = id;
        else break;
      }
      setActiveOutline(winner || outlineButtons.keys().next().value || null);
    }

    function setupScrollSpy() {
      if (spyObserver) {
        spyObserver.disconnect();
        spyObserver = null;
      }
      if (typeof win.IntersectionObserver !== 'function') return;
      const nodes = Array.from(reading.querySelectorAll('[data-semantic-location]')).filter(function (n) {
        return outlineButtons.has(n.dataset.semanticLocation);
      });
      if (!nodes.length) return;
      spyObserver = new win.IntersectionObserver(function () {
        if (ui.contentsOpen) updateScrollSpy();
      }, { rootMargin: '-12% 0px -65% 0px', threshold: 0 });
      nodes.forEach(function (node) { spyObserver.observe(node); });
    }

    let spyQueued = false;
    win.addEventListener('scroll', function () {
      if (!ui.contentsOpen || spyQueued) return;
      spyQueued = true;
      if (typeof win.requestAnimationFrame === 'function') {
        win.requestAnimationFrame(function () {
          spyQueued = false;
          updateScrollSpy();
        });
      } else {
        spyQueued = false;
        updateScrollSpy();
      }
    }, { passive: true });

    /* ------------------------------------------------------------------
     * Right Inspector Wing Renderers (Edition | Sources | Cross-Refs | Share)
     * ------------------------------------------------------------------ */
    function addKv(dl, key, val) {
      if (val === null || val === undefined || val === '') return;
      const row = doc.createElement('div');
      row.className = 'ws-kv-row';
      const dt = doc.createElement('dt');
      dt.textContent = key;
      const dd = doc.createElement('dd');
      if (val instanceof win.Node) dd.appendChild(val);
      else dd.textContent = String(val);
      row.append(dt, dd);
      dl.appendChild(row);
    }

    function makeSection(titleText) {
      const sec = doc.createElement('section');
      sec.className = 'ws-sec';
      const h = doc.createElement('h3');
      h.className = 'ws-sec-title';
      h.textContent = titleText;
      sec.appendChild(h);
      return sec;
    }

    function renderInspector() {
      tabButtons.forEach(function (btn, id) {
        const active = id === ui.inspectorTab;
        btn.setAttribute('aria-selected', String(active));
        btn.tabIndex = active ? 0 : -1;
      });
      inspectorBody.setAttribute('aria-labelledby', 'ws-tab-' + ui.inspectorTab);
      inspectorBody.replaceChildren();
      const snap = currentSnapshot();
      if (!snap || !snap.state) {
        const p = doc.createElement('p');
        p.className = 'ws-note';
        p.textContent = 'These details appear once a Mass is shown.';
        inspectorBody.appendChild(p);
        return;
      }
      if (ui.inspectorTab === 'edition') renderInspectorEdition(snap);
      else if (ui.inspectorTab === 'sources') renderInspectorSources(snap);
      else if (ui.inspectorTab === 'xrefs') renderInspectorCrossRefs(snap);
      else renderInspectorShare(snap);
    }

    function renderInspectorEdition(snap) {
      const state = snap.state;
      const sec1 = makeSection('Active edition');
      const dl = doc.createElement('dl');
      dl.className = 'ws-kv';
      addKv(dl, 'Missal', win.Triptych.missalLabel(snap.missal));
      addKv(dl, 'Scripture', (snap.bible && snap.bible.label) || (state.bible && state.bible.id));
      const langCode = state.languages && state.languages.orations || 'la';
      addKv(dl, 'Prayers', langCode === 'la' ? 'Latin (original)' : win.Triptych.languageName(langCode));
      if (snap.mass && snap.mass.name) addKv(dl, 'Mass', snap.mass.name);
      if (snap.formLabel) addKv(dl, 'Mass form', snap.formLabel);
      sec1.appendChild(dl);

      const openBtn = doc.createElement('button');
      openBtn.type = 'button';
      openBtn.className = 'ws-btn';
      openBtn.style.marginTop = '0.55rem';
      openBtn.textContent = entrance === 'day' ? 'Change date or edition…' : 'Browse or search Masses…';
      openBtn.addEventListener('click', function () {
        forward(entrance === 'day' ? 'date' : 'browse', openBtn);
      });
      sec1.appendChild(openBtn);
      inspectorBody.appendChild(sec1);

      if (snap.readingOptions && snap.readingOptions.hasOptions) {
        const opts = snap.readingOptions;
        const onlyForms = !opts.multiple && opts.branches.length === 1 &&
          opts.branches[0].forms.length > 1 && opts.branches[0].readable.length < 2;
        const onlyReadable = !opts.multiple && opts.branches.length === 1 &&
          opts.branches[0].readable.length > 1 && opts.branches[0].forms.length < 2;
        const secForms = makeSection(onlyForms ? 'Mass form'
          : (onlyReadable ? 'Masses for this date' : 'Mass forms'));
        secForms.appendChild(buildFormularyGroups(opts, false));
        inspectorBody.appendChild(secForms);
      }

      const witnessSet = langCode !== 'la' ? snap.witnesses : snap.englishWitnesses;
      if (witnessSet && witnessSet.choices && witnessSet.choices.length) {
        const sec2 = makeSection(langCode === 'la' ? 'Read the prayers in English' : versionName(langCode));
        sec2.appendChild(buildWitnessCards(witnessSet, langCode === 'la' ? 'en' : langCode, langCode !== 'la'));
        inspectorBody.appendChild(sec2);
      }

      const more = doc.createElement('button');
      more.type = 'button';
      more.className = 'ws-btn';
      more.textContent = 'Settings…';
      more.addEventListener('click', function () { if (settings()) settings().open(more); });
      inspectorBody.appendChild(more);
    }

    function renderInspectorSources(snap) {
      const state = snap.state;
      const sec1 = makeSection('Missal and version');
      const dl = doc.createElement('dl');
      dl.className = 'ws-kv';
      addKv(dl, 'Missal', win.Triptych.missalLabel(snap.missal));
      if (snap.missal && snap.missal.qualification) addKv(dl, 'About this missal', snap.missal.qualification);
      const active = snap.witnesses && snap.witnesses.active;
      const books = doc.createElement('div');
      const named = new Set();
      (active ? [active] : snap.witnesses && snap.witnesses.choices || []).forEach(function (book) {
        const title = book.title || book.shortTitle;
        if (named.has(title)) return;
        named.add(title);
        const line = doc.createElement('p');
        line.append(title + (active && book.countText ? ' · ' + book.countText : '') + (book.note ? '. ' + book.note : ''));
        const srcLink = book.sourceId && makeSourceAnchor(doc, book.sourceId, 'Source Library ↗', '');
        if (srcLink) line.append(' ', srcLink);
        books.appendChild(line);
      });
      if (named.size) {
        addKv(dl, versionName(state.languages.orations), books);
      } else if (state.languages && state.languages.orations === 'la') {
        addKv(dl, 'Prayer language', 'Latin (source language)');
      }
      sec1.appendChild(dl);
      inspectorBody.appendChild(sec1);

      if (snap.coverageNotice) {
        const secCov = makeSection('Coverage notice');
        const p = doc.createElement('p');
        p.className = 'ws-note';
        p.textContent = snap.coverageNotice;
        secCov.appendChild(p);
        inspectorBody.appendChild(secCov);
      }

      if (entrance === 'day' && (snap.winner || snap.season)) {
        const secWhy = makeSection('Why this Mass');
        const wdl = doc.createElement('dl');
        wdl.className = 'ws-kv';
        if (snap.winner && snap.winner.name) addKv(wdl, 'Appointed', win.Triptych.titleText(snap.winner));
        const rank = root.TriptychSourceChoiceControls.dayRank(snap.winner);
        if (rank) addKv(wdl, 'Rank', rank);
        if (snap.colour) addKv(wdl, 'Vestments', root.TriptychReaderPlace.colourText(snap.colour));
        if (snap.season) addKv(wdl, 'Season', humanRights(snap.season) + (snap.week ? ' · Week ' + snap.week : ''));
        secWhy.appendChild(wdl);
        const shown = Boolean(state.apparatus && state.apparatus.why);
        if (state.requestedMode !== 'compare') {
          const btn = doc.createElement('button');
          btn.type = 'button';
          btn.className = 'ws-btn';
          btn.style.marginTop = '0.5rem';
          btn.textContent = shown ? 'Hide the full account' : 'Show the full account in the text';
          btn.addEventListener('click', function () { navigateWithHash({ why: shown ? '0' : '1' }); });
          secWhy.appendChild(btn);
        }
        inspectorBody.appendChild(secWhy);
      }

      const witnessLinksHost = shell.querySelector('.reader-witness-links');
      const scanAnchors = witnessLinksHost ? Array.from(witnessLinksHost.querySelectorAll('a[href]')) : [];
      if (scanAnchors.length) {
        const secScans = makeSection('Printed witness pages');
        const ul = doc.createElement('ul');
        ul.className = 'ws-link-list';
        scanAnchors.forEach(function (src) {
          const li = doc.createElement('li');
          li.className = 'ws-link-item';
          const a = doc.createElement('a');
          a.href = src.href;
          a.textContent = src.textContent;
          li.appendChild(a);
          ul.appendChild(li);
        });
        secScans.appendChild(ul);
        inspectorBody.appendChild(secScans);
      }
    }

    /** Every link to the other entrance carries the reader's whole setup. */
    function crossing(target, state, identity) {
      return Preferences.linkTo(target, { state: state, identity: identity,
        saved: Preferences.read(win), search: win.location.search || '' });
    }

    function renderInspectorCrossRefs(snap) {
      const state = snap.state;
      const citations = Array.isArray(snap.citations) ? snap.citations : collectDomCitations(state);
      if (citations.length) {
        const secCat = makeSection('Scripture in Catena Omnia');
        const ul = doc.createElement('ul');
        ul.className = 'ws-link-list';
        citations.forEach(function (entry) {
          const anchor = makeCatenaAnchor(doc, entry, (entry.ref || (entry.book + ' ' + entry.chapter)) + ' ↗', '', 'Read patristic commentary in Catena Omnia');
          if (!anchor) return;
          const li = doc.createElement('li');
          li.className = 'ws-link-item';
          if (entry.properName) {
            const kicker = doc.createElement('span');
            kicker.className = 'ws-link-kicker';
            kicker.textContent = entry.properName;
            li.appendChild(kicker);
          }
          li.appendChild(anchor);
          ul.appendChild(li);
        });
        if (ul.childElementCount) {
          secCat.appendChild(ul);
          inspectorBody.appendChild(secCat);
        }
      }

      if (snap.commemorations && snap.commemorations.length) {
        const secComm = makeSection('Commemorations');
        const ul = doc.createElement('ul');
        ul.className = 'ws-link-list';
        snap.commemorations.forEach(function (comm) {
          const li = doc.createElement('li');
          li.className = 'ws-link-item';
          const kicker = doc.createElement('span');
          kicker.className = 'ws-link-kicker';
          kicker.textContent = humanRights(comm.kind || 'Commemoration');
          li.appendChild(kicker);
          if (comm.href) {
            const a = doc.createElement('a');
            a.href = comm.href;
            a.textContent = comm.name + ' (open in Propers)';
            li.appendChild(a);
          } else {
            const s = doc.createElement('span');
            s.textContent = comm.name;
            li.appendChild(s);
          }
          ul.appendChild(li);
        });
        secComm.appendChild(ul);
        inspectorBody.appendChild(secComm);
      }

      const secLib = makeSection('Sources & related instruments');
      const ul = doc.createElement('ul');
      ul.className = 'ws-link-list';

      const active = snap.witnesses && snap.witnesses.active;
      if (active && active.sourceId) {
        const a = makeSourceAnchor(doc, active.sourceId, active.shortTitle + ' in Source Library ↗', '');
        if (a) {
          const li = doc.createElement('li');
          li.className = 'ws-link-item';
          const k = doc.createElement('span');
          k.className = 'ws-link-kicker';
          k.textContent = versionName(state.languages.orations);
          li.append(k, a);
          ul.appendChild(li);
        }
      }
      if (snap.missalSourceId) {
        const a = makeSourceAnchor(doc, snap.missalSourceId, 'Missal edition in Source Library ↗', '');
        if (a) {
          const li = doc.createElement('li');
          li.className = 'ws-link-item';
          const k = doc.createElement('span');
          k.className = 'ws-link-kicker';
          k.textContent = 'Liturgical edition';
          li.append(k, a);
          ul.appendChild(li);
        }
      }
      if (entrance === 'day' && snap.mass && snap.mass.key && state.edition && state.edition.id) {
        const identity = { missal: state.edition.id, type: snap.mass.kind || 'seasonal', mass: snap.mass.key };
        if (snap.form && snap.form !== 'main') identity.form = snap.form;
        if (state.languages && state.languages.translationWitness) {
          identity['translation-witness'] = state.languages.translationWitness;
        }
        const li = doc.createElement('li');
        li.className = 'ws-link-item';
        const k = doc.createElement('span');
        k.className = 'ws-link-kicker';
        k.textContent = 'Counterpart entrance';
        const a = doc.createElement('a');
        a.href = crossing('propers', state, identity);
        a.textContent = 'Open this Mass in Propers ↗';
        li.append(k, a);
        ul.appendChild(li);
      } else if (entrance === 'propers') {
        const li = doc.createElement('li');
        li.className = 'ws-link-item';
        const k = doc.createElement('span');
        k.className = 'ws-link-kicker';
        k.textContent = 'Counterpart entrance';
        const a = doc.createElement('a');
        a.href = crossing('day', state);
        a.textContent = 'Open the Day reader ↗';
        li.append(k, a);
        ul.appendChild(li);
      }

      [
        { kicker: 'Archive', label: 'The Source Library', href: '../sources/' },
        { kicker: 'History', label: 'How the Missal Changed', href: '../history/' },
        { kicker: 'Commentary', label: 'Catena Omnia', href: '../catena/' }
      ].forEach(function (item) {
        const li = doc.createElement('li');
        li.className = 'ws-link-item';
        const k = doc.createElement('span');
        k.className = 'ws-link-kicker';
        k.textContent = item.kicker;
        const a = doc.createElement('a');
        a.setAttribute('href', item.href);
        a.textContent = item.label;
        li.append(k, a);
        ul.appendChild(li);
      });
      secLib.appendChild(ul);
      inspectorBody.appendChild(secLib);
    }

    function renderInspectorShare(snap) {
      const sec = makeSection('Cite, share & print');
      const headingNode = shell.querySelector('.reader-identity .celebration-title');
      const dl = doc.createElement('dl');
      dl.className = 'ws-kv';
      if (headingNode && headingNode.textContent.trim()) {
        addKv(dl, entrance === 'day' ? 'Celebration' : 'Mass', headingNode.textContent.trim());
      }
      if (snap.date) addKv(dl, 'Civil date', snap.date);
      addKv(dl, 'Edition', win.Triptych.missalLabel(snap.missal));
      addKv(dl, 'Mode', humanRights(snap.mode || 'read'));
      sec.appendChild(dl);

      const controls = doc.createElement('div');
      controls.className = 'ws-share-actions';
      const copyBtn = doc.createElement('button');
      copyBtn.type = 'button';
      copyBtn.className = 'ws-btn is-primary';
      copyBtn.textContent = 'Copy link';
      const printBtn = doc.createElement('button');
      printBtn.type = 'button';
      printBtn.className = 'ws-btn';
      printBtn.textContent = 'Print / PDF';
      controls.append(copyBtn, printBtn);
      sec.appendChild(controls);

      const status = doc.createElement('p');
      status.className = 'ws-note';
      status.setAttribute('role', 'status');
      status.setAttribute('aria-live', 'polite');
      sec.appendChild(status);

      copyBtn.addEventListener('click', async function () {
        const shareApi = win.TriptychReaderSharePrint;
        if (shareApi && win.LiturgyReaderState && snap.state) {
          try {
            const url = shareApi.canonicalUrl(entrance, win.location, win.LiturgyReaderState);
            const copied = await shareApi.copyUrl(url, win.navigator, doc, copyBtn);
            status.textContent = copied ? 'Canonical reader link copied.' : 'Could not copy link.';
            return;
          } catch (_error) { /* Fall through to existing button. */ }
        }
        const fallback = shell.querySelector('#mode-share');
        if (fallback) fallback.click();
      });
      printBtn.addEventListener('click', function () {
        try {
          win.print();
          status.textContent = 'Print dialog opened.';
        } catch (_error) {
          status.textContent = 'Could not open the print dialog.';
        }
      });
      inspectorBody.appendChild(sec);
    }

    /* ------------------------------------------------------------------
     * Inline Scripture -> Catena Enrichment & Day Details Witness Parity
     * ------------------------------------------------------------------ */
    function collectDomCitations(state) {
      const bibleId = (state && state.bible && state.bible.id) || 'douay-rheims';
      const calendar = (state && state.edition && state.edition.id) || '';
      const out = [];
      const seen = new Set();
      reading.querySelectorAll('.proper-name > .proper-ref, .citation-ref').forEach(function (node) {
        if (node.classList && node.classList.contains('citation-ref-recast-only')) return;
        const side = node.closest('.scripture-side');
        const sideBible = (side && side.dataset && side.dataset.bibleEdition) || bibleId;
        const parsed = parseCitationRef(node.textContent, sideBible, { calendar: calendar });
        if (!parsed) return;
        const key = [parsed.book, parsed.chapter, parsed.verses, parsed.bibleId].join('|');
        if (seen.has(key)) return;
        seen.add(key);
        const proper = node.closest('.proper');
        const head = proper && proper.querySelector(':scope > .proper-name');
        const properName = head && head.firstChild ? String(head.firstChild.textContent || '').trim() : 'Scripture';
        out.push(Object.assign({ properName: properName, ref: String(node.textContent || '').replace(/Catena\s*↗/g, '').trim() }, parsed));
      });
      return out;
    }

    function enrichDayDetailsWitness(snap) {
      if (entrance !== 'day' || !snap || !snap.witnesses || !snap.witnesses.active) return;
      const details = shell.querySelector('[data-reader-details]');
      const dl = details && details.querySelector('.details-section .details-list');
      if (!dl) return;
      const dts = Array.from(dl.querySelectorAll('dt'));
      if (dts.some(function (dt) { return dt.textContent.trim() === 'Translation'; })) return;
      const orationsDt = dts.find(function (dt) { return dt.textContent.trim() === 'Orations'; });
      const insertAfter = orationsDt && orationsDt.nextElementSibling;
      const active = snap.witnesses.active;
      const rows = [
        ['Translation', active.title || active.shortTitle],
        ['Translation rights', win.Triptych.rightsWords(active.rights)],
        ['About this translation', active.note || null]
      ].filter(function (pair) { return Boolean(pair[1]); });
      let cursor = insertAfter;
      rows.forEach(function (pair) {
        const dt = doc.createElement('dt');
        dt.textContent = pair[0];
        const dd = doc.createElement('dd');
        dd.textContent = pair[1];
        if (cursor && cursor.parentNode === dl) {
          cursor.after(dt, dd);
          cursor = dd;
        } else {
          dl.append(dt, dd);
        }
      });
    }

    /* ------------------------------------------------------------------
     * Full Workspace Sync
     * ------------------------------------------------------------------ */
    function syncLanguage(snap, mode) {
      const state = snap && snap.outcome !== 'loading' ? snap.state : null;
      const held = settings();
      const bibles = held ? held.bibles() : [];
      const usable = Boolean(state && state.languages && bibles.length && mode !== 'compare');
      const choice = usable ? Preferences.languageChoice(state, bibles) : null;
      const translation = Preferences.translationLanguage(state, bibles, Preferences.read(win));
      languageButtons.get('translation').textContent = win.Triptych.languageName(translation);
      // Neither one language nor a full pairing: mark the two that are present.
      languageButtons.forEach(function (btn, key) {
        btn.disabled = !usable;
        btn.setAttribute('aria-pressed', choice === key ? 'true'
          : (choice === 'mixed' && key !== 'both' ? 'mixed' : 'false'));
      });
      languageGroup.title = mode === 'compare' ? 'Compare sets the language of each side'
        : (choice === 'mixed' ? 'Prayers, readings and Ordinary are not all in the same language. Settings lists each.' : '');
    }

    /** The bar's arrows are the Date sheet's own, so they share its state. */
    function syncSteps() {
      if (!prevDayBtn || reading.getAttribute('aria-busy') === 'true') return;
      prevDayBtn.disabled = Boolean((doc.getElementById('previous-date') || {}).disabled);
      nextDayBtn.disabled = Boolean((doc.getElementById('next-date') || {}).disabled);
    }

    function syncWorkspace() {
      const snap = currentSnapshot();
      const mode = shell.dataset.readerMode || (snap && snap.mode) || 'read';
      const busy = reading.getAttribute('aria-busy') === 'true';

      // Sync Mode pills
      modePills.forEach(function (btn, key) {
        btn.setAttribute('aria-pressed', String(key === mode));
      });

      // Sync Locus / Date cluster
      if (entrance === 'day') {
        const iso = (snap && snap.date) || (doc.getElementById('reader-date') || {}).value || '';
        locusChip.replaceChildren();
        if (iso) {
          const label = compactDateLabel(iso);
          const year = doc.createElement('span');
          year.className = iso.slice(0, 4) === todayISO().slice(0, 4) ? 'ws-year is-current' : 'ws-year';
          year.textContent = label.slice(-5);
          locusChip.append(label.slice(0, -5), year);
        } else locusChip.textContent = 'Date';
        todayBtn.hidden = !iso || iso === todayISO();
        syncSteps();
      } else {
        const titleEl = doc.getElementById('formulary-title');
        const name = (snap && snap.mass && snap.mass.name) ||
          (titleEl && titleEl.textContent && titleEl.textContent.trim() !== 'Choose a Mass'
            ? titleEl.textContent.trim() : '');
        locusChip.textContent = name || 'Choose a Mass';
      }

      // Sync the Mass and Mass-form chip
      const ro = snap && snap.readingOptions;
      if (ro && ro.hasOptions && snap.outcome !== 'loading' && snap.outcome !== 'invalid' && snap.outcome !== 'browse') {
        formularyChip.replaceChildren();
        const nameSpan = doc.createElement('span');
        nameSpan.className = 'ws-formulary-name';
        let countText = '';
        if (ro.multiple) {
          nameSpan.textContent = 'Masses & forms';
          const total = ro.branches.reduce(function (sum, b) {
            return sum + (b.forms.length > 1 ? b.forms.length : 0) + (b.readable.length > 1 ? b.readable.length : 0);
          }, 0);
          if (total) countText = String(total);
        } else {
          const only = ro.branches[0];
          if (only.forms.length > 1 && only.formLabel) {
            nameSpan.textContent = only.formLabel;
            countText = only.readable.length > 1
              ? (only.forms.length + '·' + only.readable.length)
              : String(only.forms.length);
          } else {
            nameSpan.textContent = 'Mass';
            countText = String(only.readable.length);
          }
        }
        formularyChip.appendChild(nameSpan);
        if (countText) {
          const badge = doc.createElement('span');
          badge.className = 'ws-witness-ratio';
          badge.textContent = countText;
          formularyChip.appendChild(badge);
        }
        const caret = doc.createElement('span');
        caret.className = 'ws-caret';
        caret.setAttribute('aria-hidden', 'true');
        caret.textContent = '▾';
        formularyChip.appendChild(caret);
        formularyChip.title = 'Choose the Mass or its form';
        formularyChip.hidden = false;
      } else {
        formularyChip.hidden = true;
        closeFormularyPopover();
      }

      // Sync Persistent Active Witness Chip (NEVER disappears after picking a witness!)
      if (snap && snap.state && snap.outcome !== 'loading' && snap.outcome !== 'invalid' && snap.outcome !== 'browse') {
        const shortEd = win.Triptych.missalLabel(snap.missal, true);
        const orations = snap.state.languages && snap.state.languages.orations || 'la';
        const w = snap.witnesses;
        witnessChip.replaceChildren();
        if (shortEd) {
          const edSpan = doc.createElement('span');
          edSpan.className = 'ws-witness-edition';
          edSpan.textContent = shortEd;
          witnessChip.append(edSpan);
          if (orations !== 'la') witnessChip.append(doc.createTextNode('·'));
        }
        const nameSpan = doc.createElement('span');
        nameSpan.className = 'ws-witness-name';
        if (orations === 'la') {
          nameSpan.hidden = true;
        } else if (w && w.active) {
          nameSpan.textContent = w.active.shortTitle;
        } else {
          nameSpan.textContent = win.Triptych.languageName(orations);
        }
        witnessChip.appendChild(nameSpan);

        if (w && w.active && w.active.ratioText && w.active.available < w.active.total) {
          const ratio = doc.createElement('span');
          ratio.className = 'ws-witness-ratio';
          ratio.textContent = w.active.ratioText;
          witnessChip.appendChild(ratio);
        }
        const caret = doc.createElement('span');
        caret.className = 'ws-caret';
        caret.setAttribute('aria-hidden', 'true');
        caret.textContent = '▾';
        witnessChip.appendChild(caret);
        witnessChip.title = editionLabel(snap);
        witnessChip.hidden = false;
      } else {
        witnessChip.hidden = true;
        closePopover();
      }

      syncLanguage(snap, mode);

      if (!busy) {
        syncContentsWing();
        if (ui.inspectorOpen) renderInspector();
        if (ui.popoverOpen) renderWitnessPopover();
        if (ui.formularyPopoverOpen) renderFormularyPopover();
        if (ui.pendingAnchor) {
          const pending = ui.pendingAnchor;
          ui.pendingAnchor = null;
          restoreReadingAnchor(pending);
        }
      }
    }

    // One render announces itself several times. One frame answers them all.
    let syncQueued = false;
    function scheduleSync() {
      if (syncQueued) return;
      if (typeof win.requestAnimationFrame !== 'function') { syncWorkspace(); return; }
      syncQueued = true;
      win.requestAnimationFrame(function () {
        syncQueued = false;
        syncWorkspace();
      });
    }

    // Reactive lifecycle bindings
    win.addEventListener('triptych:workspace-sync', scheduleSync);
    win.addEventListener('triptych:settings-change', scheduleSync);
    win.addEventListener('hashchange', function () {
      closePopover();
      closeFormularyPopover();
      scheduleSync();
    });

    if (typeof win.MutationObserver === 'function') {
      const observe = function (node, attribute) {
        if (node) new win.MutationObserver(scheduleSync).observe(node, {
          attributes: true, attributeFilter: [attribute]
        });
      };
      observe(reading, 'aria-busy');
      observe(shell, 'data-reader-mode');
      observe(doc.getElementById('previous-date'), 'disabled');
      observe(doc.getElementById('next-date'), 'disabled');

      const detailsBody = shell.querySelector('[data-reader-details]');
      if (detailsBody) {
        const detailsObs = new win.MutationObserver(function () {
          enrichDayDetailsWitness(currentSnapshot());
        });
        detailsObs.observe(detailsBody, { childList: true });
      }
    }

    // Restore saved desktop wing openness safely (never auto-open on narrow/mobile viewports)
    const wideBoot = isWideDesktop();
    setContentsWing(wideBoot && ui.contentsOpen, false);
    setInspectorWing(wideBoot && ui.inspectorOpen, ui.inspectorTab, false);
    if (typeof win.matchMedia === 'function') {
      const wideMq = win.matchMedia('(min-width: 86rem)');
      if (wideMq && typeof wideMq.addEventListener === 'function') {
        wideMq.addEventListener('change', function (ev) {
          if (!ev.matches) {
            setContentsWing(false, false);
            setInspectorWing(false, ui.inspectorTab, false);
          }
        });
      }
    }
    syncWorkspace();

    return Object.freeze({
      bar: bar,
      contentsWing: contentsWing,
      inspectorWing: inspectorWing,
      sync: syncWorkspace
    });
  }

  return Object.freeze({
    STORAGE_KEY: STORAGE_KEY,
    catenaHash: catenaHash,
    sourceHash: sourceHash,
    makeCatenaAnchor: makeCatenaAnchor,
    makeSourceAnchor: makeSourceAnchor,
    parseCitationRef: parseCitationRef,
    resolveBookToken: resolveBookToken,
    install: install
  });
}));
