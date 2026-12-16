/* Orthogonal non-blocking reader workbench for Day and Propers entrances.
 * Adds a calm 4-axis bar, persistent active-witness chip/popover, live
 * orthogonal reading layers, independent Left Contents Wing with scroll-spy,
 * Right Inspector Wing (Edition, Sources, Cross-Refs, Share), and canonical
 * Scripture -> Catena & Source Library cross-references without modal blackout,
 * URL hash drift, or altering the four-action shell contract.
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
  const EDITION_SHORT = Object.freeze({
    'roman-1962': '1962',
    'postconciliar': 'Postconciliar',
    'roman-pre-1955': 'Pre-1955'
  });
  const EDITION_FULL = Object.freeze({
    'roman-1962': 'Roman Missal (1962)',
    'postconciliar': 'Postconciliar Roman Missal',
    'roman-pre-1955': 'Pre-1955 Roman Missal'
  });
  const SHORT_DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  const SHORT_MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  const VULGATE_BIBLES = new Set(['douay-rheims', 'douay-rheims-american-1899', 'clementine-vulgate', 'torres-amat']);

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
    if (/^\d+(?:-\d+)?$/.test(text)) {
      const parts = text.split('-').map(Number);
      if (parts.length === 1 && parts[0] >= 1) return String(parts[0]);
      if (parts.length === 2 && parts[0] >= 1 && parts[1] >= parts[0]) {
        return parts[1] === parts[0] ? String(parts[0]) : (parts[0] + '-' + parts[1]);
      }
      return '';
    }
    const nums = (text.match(/\d+/g) || []).map(Number).filter(function (n) { return Number.isInteger(n) && n >= 1; });
    if (!nums.length) return '';
    const lo = Math.min.apply(null, nums);
    const hi = Math.max.apply(null, nums);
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

  function parseCitationRef(refText, bibleId) {
    const clean = String(refText || '')
      .replace(/Catena\s*↗/g, '')
      .replace(/\(.*?\)/g, '')
      .replace(/·.*$/, '')
      .replace(/[–—]/g, '-')
      .trim();
    const match = /^((?:[1-4]\s+)?[A-Za-z][A-Za-z.\s]+?)\s+(\d+)(?::(\d+(?:\s*[-,]\s*\d+)*))?/.exec(clean);
    if (!match) return null;
    const token = resolveBookToken(match[1], bibleId);
    if (!token) return null;
    const chapter = Number(match[2]);
    if (!Number.isInteger(chapter) || chapter < 1) return null;
    const verses = match[3] ? normalizeCatenaVerses(match[3]) : '';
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
    const reducedMotionQuery = typeof win.matchMedia === 'function'
      ? win.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };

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
        commemorations: [], citations: [], missalSourceId: null,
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
      const lang = orationLang || 'en';
      if (lang === 'la') {
        navigateWithHash({ orations: 'la' }, ['translation-witness', '_candidate-translation-witness']);
        return;
      }
      const updates = { orations: lang };
      const removals = ['_candidate-translation-witness'];
      if (witnessId) updates['translation-witness'] = witnessId;
      else removals.push('translation-witness');
      navigateWithHash(updates, removals);
    }

    /* ------------------------------------------------------------------
     * Build 4-Axis Workspace Bar DOM
     * ------------------------------------------------------------------ */
    const bar = doc.createElement('div');
    bar.className = 'reader-workspace-bar';
    bar.setAttribute('role', 'region');
    bar.setAttribute('aria-label', 'Reader workbench');

    const inner = doc.createElement('div');
    inner.className = 'ws-bar-inner';

    const leftAxis = doc.createElement('div');
    leftAxis.className = 'ws-axis-left';

    // Axis 1: Compact Locus / Date Cluster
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
      locusChip.textContent = 'Date';
      locusChip.addEventListener('click', function () {
        const act = shell.querySelector('[data-reader-action="date"]');
        if (act) act.click();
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

      locusCluster.append(prevDayBtn, locusChip, todayBtn, nextDayBtn);
    } else {
      locusChip = doc.createElement('button');
      locusChip.type = 'button';
      locusChip.className = 'ws-locus-chip';
      locusChip.title = 'Browse or search formularies';
      locusChip.textContent = 'Browse formularies';
      locusChip.addEventListener('click', function () {
        const act = shell.querySelector('[data-reader-action="browse"]');
        if (act) act.click();
      });
      locusCluster.appendChild(locusChip);
    }
    leftAxis.appendChild(locusCluster);

    // Axis 1b: Formularies & Mass Forms Config Chip + Non-Blocking Popover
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
    formularyPopover.setAttribute('aria-label', 'Formularies and Mass forms');
    formularyPopover.tabIndex = -1;
    formularyPopover.hidden = true;

    formularyChip.addEventListener('click', function (event) {
      event.stopPropagation();
      toggleFormularyPopover();
    });
    formularyPopover.addEventListener('click', function (event) {
      event.stopPropagation();
    });

    formularyWrap.appendChild(formularyChip);
    leftAxis.appendChild(formularyWrap);

    // Axis 2: Persistent Active Edition & Witness Chip + Non-Blocking Popover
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
    popover.setAttribute('aria-label', 'Translation witness selector');
    popover.tabIndex = -1;
    popover.hidden = true;

    witnessChip.addEventListener('click', function (event) {
      event.stopPropagation();
      togglePopover();
    });
    popover.addEventListener('click', function (event) {
      event.stopPropagation();
    });

    witnessWrap.appendChild(witnessChip);
    leftAxis.appendChild(witnessWrap);

    // Axis 3 & 4: Right side — Mode pills, Orthogonal Layers, Text Size, Wings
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
          const modeAction = shell.querySelector('[data-reader-action="mode"]');
          if (modeAction) modeAction.click();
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

    const sepLayers = doc.createElement('span');
    sepLayers.className = 'ws-sep';
    sepLayers.setAttribute('aria-hidden', 'true');
    rightAxis.appendChild(sepLayers);

    // Orthogonal Layer Chips
    const layersGroup = doc.createElement('div');
    layersGroup.className = 'ws-axis';
    layersGroup.setAttribute('role', 'group');
    layersGroup.setAttribute('aria-label', 'Reading layers');

    function toggleModeCheckbox(id, preserveSync) {
      const box = doc.getElementById(id);
      if (!box || box.disabled) return;
      const anchor = captureReadingAnchor();
      if (preserveSync) {
        box.checked = !box.checked;
        box.dispatchEvent(new Event('change', { bubbles: true }));
        if (typeof win.requestAnimationFrame === 'function') {
          win.requestAnimationFrame(function () { restoreReadingAnchor(anchor); syncWorkspace(); });
        } else {
          restoreReadingAnchor(anchor);
          syncWorkspace();
        }
      } else {
        ui.pendingAnchor = anchor;
        box.checked = !box.checked;
        box.dispatchEvent(new Event('change', { bubbles: true }));
      }
    }

    function makeLayerChip(key, label, title, onToggle) {
      const btn = doc.createElement('button');
      btn.type = 'button';
      btn.className = 'ws-layer-chip';
      btn.dataset.workspaceLayer = key;
      btn.setAttribute('aria-pressed', 'false');
      btn.textContent = label;
      btn.title = title;
      btn.hidden = true;
      btn.addEventListener('click', onToggle);
      layersGroup.appendChild(btn);
      return btn;
    }

    const chipLatin = makeLayerChip('latin', 'Latin', 'Show Latin alongside translated prayers', function () {
      toggleModeCheckbox('mode-text-display', false);
    });
    const chipVulgate = makeLayerChip('vulgate', 'Vulgate', 'Show Clementine Vulgate alongside Scripture', function () {
      toggleModeCheckbox('mode-scripture-companion', false);
    });
    const chipRubrics = makeLayerChip('rubrics', 'Rubrics', 'Show or hide Ordinary rubrics', function () {
      toggleModeCheckbox('mode-rubrics', true);
    });
    const chipSources = makeLayerChip('sources', 'Sources', 'Show inline source notes beside prayers', function () {
      toggleModeCheckbox('mode-inline-sources', true);
    });
    const chipWhy = entrance === 'day'
      ? makeLayerChip('why', 'Why this Mass', 'Show calendar precedence and rubric reasoning', function () {
        toggleModeCheckbox('mode-why', false);
      }) : null;
    rightAxis.appendChild(layersGroup);

    // Compact Text Size stepper (A- / A+)
    const sizeGroup = doc.createElement('div');
    sizeGroup.className = 'ws-size-group';
    sizeGroup.setAttribute('role', 'group');
    sizeGroup.setAttribute('aria-label', 'Text size');
    const sizeDown = doc.createElement('button');
    sizeDown.type = 'button';
    sizeDown.className = 'ws-size-btn';
    sizeDown.setAttribute('aria-label', 'Decrease text size');
    sizeDown.title = 'Decrease text size';
    sizeDown.textContent = 'A−';
    const sizeUp = doc.createElement('button');
    sizeUp.type = 'button';
    sizeUp.className = 'ws-size-btn';
    sizeUp.setAttribute('aria-label', 'Increase text size');
    sizeUp.title = 'Increase text size';
    sizeUp.textContent = 'A+';

    function stepTextSize(delta) {
      const sel = doc.getElementById('reader-text-size');
      if (!sel) return;
      const idx = sel.selectedIndex + delta;
      if (idx < 0 || idx >= sel.options.length) return;
      const anchor = captureReadingAnchor();
      sel.selectedIndex = idx;
      sel.dispatchEvent(new Event('change', { bubbles: true }));
      if (typeof win.requestAnimationFrame === 'function') {
        win.requestAnimationFrame(function () { restoreReadingAnchor(anchor); syncSizeButtons(); });
      }
    }
    sizeDown.addEventListener('click', function () { stepTextSize(-1); });
    sizeUp.addEventListener('click', function () { stepTextSize(1); });
    sizeGroup.append(sizeDown, sizeUp);
    rightAxis.appendChild(sizeGroup);

    const sepWings = doc.createElement('span');
    sepWings.className = 'ws-sep';
    sepWings.setAttribute('aria-hidden', 'true');
    rightAxis.appendChild(sepWings);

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
    contentsWingBtn.textContent = 'Outline';
    contentsWingBtn.title = 'Toggle persistent Contents outline panel';
    contentsWingBtn.addEventListener('click', function () {
      setContentsWing(!ui.contentsOpen);
    });

    const inspectorWingBtn = doc.createElement('button');
    inspectorWingBtn.type = 'button';
    inspectorWingBtn.className = 'ws-wing-toggle';
    inspectorWingBtn.setAttribute('aria-expanded', 'false');
    inspectorWingBtn.setAttribute('aria-controls', 'workspace-inspector-wing');
    inspectorWingBtn.textContent = 'Inspector';
    inspectorWingBtn.title = 'Toggle persistent Edition, Sources, Cross-Refs, and Share panel';
    inspectorWingBtn.addEventListener('click', function () {
      setInspectorWing(!ui.inspectorOpen);
    });

    wingsGroup.append(contentsWingBtn, inspectorWingBtn);
    rightAxis.appendChild(wingsGroup);

    inner.append(leftAxis, rightAxis);
    bar.append(inner, formularyPopover, popover);
    masthead.after(bar);

    /* ------------------------------------------------------------------
     * Build Left Non-Modal Contents Wing & Right Non-Modal Inspector Wing
     * ------------------------------------------------------------------ */
    const contentsWing = doc.createElement('aside');
    contentsWing.id = 'workspace-contents-wing';
    contentsWing.dataset.workspacePanel = 'contents';
    contentsWing.setAttribute('aria-label', 'Mass outline');
    contentsWing.hidden = true;

    const contentsHead = doc.createElement('header');
    contentsHead.className = 'ws-panel-head';
    const contentsTitleWrap = doc.createElement('div');
    const contentsHeading = doc.createElement('h2');
    contentsHeading.className = 'ws-panel-title';
    contentsHeading.textContent = 'Outline';
    const contentsCount = doc.createElement('span');
    contentsCount.className = 'ws-panel-count';
    contentsHeading.appendChild(contentsCount);
    contentsTitleWrap.appendChild(contentsHeading);
    const contentsClose = doc.createElement('button');
    contentsClose.type = 'button';
    contentsClose.className = 'ws-panel-close';
    contentsClose.setAttribute('aria-label', 'Close Outline panel');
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
    inspectorWing.setAttribute('aria-label', 'Reader inspector');
    inspectorWing.hidden = true;

    const inspectorHead = doc.createElement('header');
    inspectorHead.className = 'ws-panel-head';
    const inspectorHeading = doc.createElement('h2');
    inspectorHeading.className = 'ws-panel-title';
    inspectorHeading.textContent = 'Inspector';
    const inspectorClose = doc.createElement('button');
    inspectorClose.type = 'button';
    inspectorClose.className = 'ws-panel-close';
    inspectorClose.setAttribute('aria-label', 'Close Inspector panel');
    inspectorClose.textContent = '×';
    inspectorClose.addEventListener('click', function () {
      setInspectorWing(false);
      inspectorWingBtn.focus({ preventScroll: true });
    });
    inspectorHead.append(inspectorHeading, inspectorClose);

    const tabBar = doc.createElement('div');
    tabBar.className = 'ws-tabs';
    tabBar.setAttribute('role', 'tablist');
    tabBar.setAttribute('aria-label', 'Inspector sections');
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
    shell.append(contentsWing, inspectorWing);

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
      if (ui.contentsOpen) {
        syncContentsWing();
        updateScrollSpy();
      }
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

    function positionPopover(popEl, chipEl) {
      if (typeof win.matchMedia === 'function' && win.matchMedia('(min-width: 56rem)').matches &&
          typeof chipEl.getBoundingClientRect === 'function' && typeof bar.getBoundingClientRect === 'function') {
        const chipRect = chipEl.getBoundingClientRect();
        const barRect = bar.getBoundingClientRect();
        const popW = popEl.offsetWidth || 360;
        const rawLeft = chipRect.left - barRect.left;
        const maxLeft = Math.max(12, barRect.width - popW - 12);
        popEl.style.left = Math.max(12, Math.min(rawLeft, maxLeft)) + 'px';
      } else {
        popEl.style.left = '';
      }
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
            sub.textContent = 'Formularies for this date';
            group.appendChild(sub);
          }
          const list = doc.createElement('div');
          list.className = 'ws-witness-cards';
          list.setAttribute('role', 'group');
          list.setAttribute('aria-label', branch.territoryLabel ? branch.territoryLabel + ' · Formularies for this date' : 'Formularies for this date');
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
        : (onlyReadable ? 'Formularies for this date' : 'Formularies & Mass forms');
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
      moreBtn.textContent = entrance === 'day' ? 'All date & edition settings…' : 'Browse & edition settings…';
      moreBtn.addEventListener('click', function () {
        closeFormularyPopover();
        const trigger = shell.querySelector('[data-reader-action="' + (entrance === 'day' ? 'date' : 'browse') + '"]');
        if (trigger) trigger.click();
      });
      actions.appendChild(moreBtn);
      formularyPopover.appendChild(actions);
    }

    /* ------------------------------------------------------------------
     * Render Witness Cards (shared by Popover & Inspector Edition tab)
     * ------------------------------------------------------------------ */
    function buildWitnessCards(witnessInfo, targetLang) {
      const list = doc.createElement('div');
      list.className = 'ws-witness-cards';
      const choices = (witnessInfo && witnessInfo.choices) || [];
      choices.forEach(function (item) {
        const card = doc.createElement('button');
        card.type = 'button';
        card.className = 'ws-witness-card';
        card.dataset.translationWitness = item.id;
        card.setAttribute('aria-pressed', String(Boolean(item.active)));
        card.title = item.title || item.fullLabel || item.id;

        const top = doc.createElement('span');
        top.className = 'ws-wc-top';
        const titleNode = doc.createElement('span');
        titleNode.className = 'ws-wc-title';
        titleNode.textContent = item.shortTitle || item.title;
        top.appendChild(titleNode);
        if (item.active) {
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
        else if (item.rights) bits.push(humanRights(item.rights));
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
      const modeAction = shell.querySelector('[data-reader-action="mode"]');
      if (modeAction) modeAction.click();
      const cmpBtn = doc.querySelector('#mode-surface [data-mode="compare"]');
      if (cmpBtn) cmpBtn.click();
      const dim = doc.getElementById('reader-compare-dimension');
      if (dim) {
        dim.value = 'translation-witness';
        dim.dispatchEvent(new Event('change', { bubbles: true }));
      }
    }

    function renderWitnessPopover() {
      const snap = currentSnapshot();
      popover.replaceChildren();
      if (!snap || !snap.state) return;
      const editionId = snap.state.edition && snap.state.edition.id;
      const orations = snap.state.languages && snap.state.languages.orations || 'la';
      const head = doc.createElement('div');
      head.className = 'ws-pop-head';
      const h = doc.createElement('h3');
      h.className = 'ws-pop-title';
      h.textContent = orations === 'la' ? 'Oration language & witnesses' : 'Translation witness';
      const sub = doc.createElement('p');
      sub.className = 'ws-pop-sub';
      sub.textContent = EDITION_FULL[editionId] || editionId || '';
      head.append(h, sub);
      popover.appendChild(head);

      const activeList = orations !== 'la' ? snap.witnesses : snap.englishWitnesses;
      if (activeList && activeList.choices && activeList.choices.length) {
        if (orations === 'la') {
          const intro = doc.createElement('p');
          intro.className = 'ws-note';
          intro.textContent = 'Currently reading original Latin. Switch directly to an English witness:';
          popover.appendChild(intro);
        }
        popover.appendChild(buildWitnessCards(activeList, orations === 'la' ? 'en' : orations));
      } else {
        const empty = doc.createElement('p');
        empty.className = 'ws-note';
        empty.textContent = orations === 'la'
          ? 'Reading original Latin. No held English prayer witnesses are available for this selection.'
          : orations === 'es' ? 'No se dispone de una traducción al español para esta selección.'
            : 'No public English translation witness is held for this selection.';
        if (orations === 'es') empty.lang = 'es';
        popover.appendChild(empty);
      }

      const actions = doc.createElement('div');
      actions.className = 'ws-pop-actions';
      if (orations !== 'la') {
        const latinBtn = doc.createElement('button');
        latinBtn.type = 'button';
        latinBtn.className = 'ws-pop-action';
        latinBtn.textContent = 'Switch to Latin';
        latinBtn.addEventListener('click', function () { selectWitness(null, 'la'); });
        actions.appendChild(latinBtn);
      }
      if (entrance === 'propers' && activeList && activeList.choices && activeList.choices.length >= 2) {
        const cmpBtn = doc.createElement('button');
        cmpBtn.type = 'button';
        cmpBtn.className = 'ws-pop-action';
        cmpBtn.textContent = 'Compare witnesses';
        cmpBtn.addEventListener('click', openCompareWitnesses);
        actions.appendChild(cmpBtn);
      }
      const moreBtn = doc.createElement('button');
      moreBtn.type = 'button';
      moreBtn.className = 'ws-pop-action';
      moreBtn.textContent = 'All edition settings…';
      moreBtn.addEventListener('click', function () {
        closePopover();
        const trigger = shell.querySelector('[data-reader-action="' + (entrance === 'day' ? 'date' : 'browse') + '"]');
        if (trigger) trigger.click();
      });
      actions.appendChild(moreBtn);
      popover.appendChild(actions);
    }

    /* ------------------------------------------------------------------
     * Left Contents Wing Sync & Scroll-Spy (NEVER uses data-reader-location)
     * ------------------------------------------------------------------ */
    const outlineButtons = new Map();
    let spyObserver = null;

    function syncContentsWing() {
      const sourceNav = shell.querySelector('[data-reader-contents]');
      outlineButtons.clear();
      contentsNav.replaceChildren();
      if (!sourceNav) return;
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
        btn.addEventListener('click', function () {
          const target = Array.from(reading.querySelectorAll('[data-semantic-location]')).find(function (node) {
            return node.dataset.semanticLocation === locId;
          });
          if (!target) return;
          target.scrollIntoView({
            block: 'start',
            behavior: reducedMotionQuery.matches ? 'auto' : 'smooth'
          });
          setActiveOutline(locId);
        });
        frag.appendChild(btn);
        outlineButtons.set(locId, btn);
      });
      contentsCount.textContent = count ? '· ' + count : '';
      if (!count) {
        const empty = doc.createElement('p');
        empty.className = 'ws-note';
        empty.textContent = 'Sections appear once a formulary is loaded.';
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
      if (!outlineButtons.size) return;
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
        p.textContent = 'Inspector details appear once a selection finishes loading.';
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
      const edId = state.edition && state.edition.id;
      addKv(dl, 'Missal', (snap.missal && snap.missal.label) || EDITION_FULL[edId] || edId);
      addKv(dl, 'Scripture', (snap.bible && snap.bible.label) || (state.bible && state.bible.id));
      const langCode = state.languages && state.languages.orations || 'la';
      addKv(dl, 'Orations', langCode === 'la' ? 'Latin (original)' : win.Triptych.languageName(langCode));
      if (snap.mass && snap.mass.name) addKv(dl, 'Formulary', snap.mass.name);
      if (snap.formLabel) addKv(dl, 'Mass form', snap.formLabel);
      sec1.appendChild(dl);

      const openBtn = doc.createElement('button');
      openBtn.type = 'button';
      openBtn.className = 'ws-btn';
      openBtn.style.marginTop = '0.55rem';
      openBtn.textContent = entrance === 'day' ? 'Change date or edition…' : 'Browse or search formularies…';
      openBtn.addEventListener('click', function () {
        const trigger = shell.querySelector('[data-reader-action="' + (entrance === 'day' ? 'date' : 'browse') + '"]');
        if (trigger) trigger.click();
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
          : (onlyReadable ? 'Formularies for this date' : 'Formularies & Mass forms'));
        secForms.appendChild(buildFormularyGroups(opts, false));
        inspectorBody.appendChild(secForms);
      }

      const witnessSet = langCode !== 'la' ? snap.witnesses : snap.englishWitnesses;
      if (witnessSet && witnessSet.choices && witnessSet.choices.length) {
        const sec2 = makeSection(langCode === 'la' ? 'Available English witnesses' : 'Translation witness');
        sec2.appendChild(buildWitnessCards(witnessSet, langCode === 'la' ? 'en' : langCode));
        inspectorBody.appendChild(sec2);
      }

      const sec3 = makeSection('Reading layers');
      const layerList = doc.createElement('div');
      layerList.className = 'ws-layer-list';
      [
        { id: 'mode-text-display', label: 'Latin alongside prayers', sync: false },
        { id: 'mode-scripture-companion', label: 'Latin Vulgate alongside Scripture', sync: false },
        { id: 'mode-rubrics', label: 'Show Ordinary rubrics', sync: true },
        { id: 'mode-inline-sources', label: 'Show source notes beside prayers', sync: true },
        { id: 'mode-why', label: 'Show “Why this Mass”', sync: false }
      ].forEach(function (spec) {
        const box = doc.getElementById(spec.id);
        if (!box) return;
        const parentLabel = box.closest('label');
        if (parentLabel && parentLabel.hidden) return;
        const row = doc.createElement('label');
        row.className = 'ws-layer-row';
        const span = doc.createElement('span');
        span.textContent = spec.label;
        const input = doc.createElement('input');
        input.type = 'checkbox';
        input.checked = box.checked;
        input.disabled = box.disabled;
        input.addEventListener('change', function () {
          toggleModeCheckbox(spec.id, spec.sync);
        });
        row.append(span, input);
        layerList.appendChild(row);
      });
      sec3.appendChild(layerList);
      inspectorBody.appendChild(sec3);
    }

    function renderInspectorSources(snap) {
      const state = snap.state;
      const sec1 = makeSection('Missal & translation witness');
      const dl = doc.createElement('dl');
      dl.className = 'ws-kv';
      const edId = state.edition && state.edition.id;
      addKv(dl, 'Missal', (snap.missal && (snap.missal.edition || snap.missal.label)) || EDITION_FULL[edId] || edId);
      if (snap.missal && snap.missal.qualification) addKv(dl, 'Qualification', snap.missal.qualification);
      const active = snap.witnesses && snap.witnesses.active;
      if (active) {
        addKv(dl, 'Translation witness', active.title || active.shortTitle);
        if (active.countText) addKv(dl, 'Witness coverage', active.countText);
        if (active.rights) addKv(dl, 'Translation rights', humanRights(active.rights));
        if (active.caution) addKv(dl, 'Caution', active.caution);
        if (active.sourceId) {
          const srcLink = makeSourceAnchor(doc, active.sourceId, 'Inspect witness in Source Library ↗', '');
          if (srcLink) addKv(dl, 'Source record', srcLink);
        }
      } else if (snap.witnesses && snap.witnesses.unresolved) {
        addKv(dl, 'Translation witness', 'Unresolved (' + snap.witnesses.choices.length + ' witnesses available)');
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
        if (snap.winner && snap.winner.name) addKv(wdl, 'Appointed', snap.winner.name);
        if (snap.winner && (snap.winner.rank || snap.winner.grade || snap.winner.class)) {
          addKv(wdl, 'Rank', snap.winner.rank || snap.winner.grade || ('Class ' + snap.winner.class));
        }
        if (snap.winner && snap.winner.color) addKv(wdl, 'Vestments', humanRights(snap.winner.color));
        if (snap.season) addKv(wdl, 'Season', humanRights(snap.season) + (snap.week ? ' · Week ' + snap.week : ''));
        secWhy.appendChild(wdl);
        const whyBox = doc.getElementById('mode-why');
        if (whyBox && !(whyBox.closest('label') && whyBox.closest('label').hidden)) {
          const btn = doc.createElement('button');
          btn.type = 'button';
          btn.className = 'ws-btn';
          btn.style.marginTop = '0.5rem';
          btn.textContent = whyBox.checked ? 'Hide inline rubric reasoning' : 'Show full rubric reasoning';
          btn.addEventListener('click', function () { toggleModeCheckbox('mode-why', false); });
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

    function renderInspectorCrossRefs(snap) {
      const state = snap.state;
      const citations = (snap.citations && snap.citations.length) ? snap.citations : collectDomCitations(state);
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
          k.textContent = 'Translation witness';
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
        const params = new URLSearchParams({
          missal: state.edition.id,
          type: snap.mass.kind || 'seasonal',
          mass: snap.mass.key,
          bible: (state.bible && state.bible.id) || 'douay-rheims',
          orations: (state.languages && state.languages.orations) || 'la',
          mode: 'read'
        });
        if (snap.form && snap.form !== 'main') params.set('form', snap.form);
        if (state.languages && state.languages.translationWitness) {
          params.set('translation-witness', state.languages.translationWitness);
        }
        const li = doc.createElement('li');
        li.className = 'ws-link-item';
        const k = doc.createElement('span');
        k.className = 'ws-link-kicker';
        k.textContent = 'Counterpart entrance';
        const a = doc.createElement('a');
        a.href = 'index.html' + (win.location.search || '') + '#' + params.toString();
        a.textContent = 'Open this formulary in Propers ↗';
        li.append(k, a);
        ul.appendChild(li);
      } else if (entrance === 'propers') {
        const li = doc.createElement('li');
        li.className = 'ws-link-item';
        const k = doc.createElement('span');
        k.className = 'ws-link-kicker';
        k.textContent = 'Counterpart entrance';
        const a = doc.createElement('a');
        a.href = 'day.html' + (win.location.search || '');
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
        addKv(dl, entrance === 'day' ? 'Celebration' : 'Formulary', headingNode.textContent.trim());
      }
      if (snap.date) addKv(dl, 'Civil date', snap.date);
      const edId = snap.state && snap.state.edition && snap.state.edition.id;
      addKv(dl, 'Edition', EDITION_FULL[edId] || edId || '');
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
      const out = [];
      const seen = new Set();
      reading.querySelectorAll('.proper-name > .proper-ref, .citation-ref').forEach(function (node) {
        const side = node.closest('.scripture-side');
        const sideBible = (side && side.dataset && side.dataset.bibleEdition) || bibleId;
        const parsed = parseCitationRef(node.textContent, sideBible);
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

    function enrichScriptureCitations() {
      // Scripture -> Catena cross-references are surfaced cleanly in the Inspector Cross-Refs
      // tab (keeping the reading folio tranquil and preserving direct Tab order to .reader-actions).
    }

    function enrichDayDetailsWitness(snap) {
      if (entrance !== 'day' || !snap || !snap.witnesses || !snap.witnesses.active) return;
      const details = shell.querySelector('[data-reader-details]');
      const dl = details && details.querySelector('.details-section .details-list');
      if (!dl) return;
      const dts = Array.from(dl.querySelectorAll('dt'));
      if (dts.some(function (dt) { return dt.textContent.trim() === 'Translation witness'; })) return;
      const orationsDt = dts.find(function (dt) { return dt.textContent.trim() === 'Orations'; });
      const insertAfter = orationsDt && orationsDt.nextElementSibling;
      const active = snap.witnesses.active;
      const rows = [
        ['Translation witness', active.title || active.shortTitle],
        ['Translation rights', active.rights ? humanRights(active.rights) : null],
        ['Translation caution', active.caution || null]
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
    function syncSizeButtons() {
      const sel = doc.getElementById('reader-text-size');
      if (!sel) return;
      sizeDown.disabled = sel.selectedIndex <= 0;
      sizeUp.disabled = sel.selectedIndex >= sel.options.length - 1;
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
        locusChip.textContent = iso ? compactDateLabel(iso) : 'Date';
        if (todayBtn) todayBtn.hidden = !iso || iso === todayISO();
      } else {
        const titleEl = doc.getElementById('formulary-title');
        const edId = snap && snap.state && snap.state.edition && snap.state.edition.id;
        const shortEd = EDITION_SHORT[edId] || '';
        const name = (snap && snap.mass && snap.mass.name) ||
          (titleEl && titleEl.textContent && titleEl.textContent.trim() !== 'Choose a formulary'
            ? titleEl.textContent.trim() : '');
        locusChip.textContent = name
          ? (shortEd ? shortEd + ' · ' + name : name)
          : 'Browse formularies';
      }

      // Sync Formularies & Mass Forms Config Chip
      const ro = snap && snap.readingOptions;
      if (ro && ro.hasOptions && snap.outcome !== 'loading' && snap.outcome !== 'invalid' && snap.outcome !== 'browse') {
        formularyChip.replaceChildren();
        const nameSpan = doc.createElement('span');
        nameSpan.className = 'ws-formulary-name';
        let countText = '';
        if (ro.multiple) {
          nameSpan.textContent = 'Formularies & forms';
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
            nameSpan.textContent = 'Formulary';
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
        formularyChip.title = 'Choose formulary or Mass form';
        formularyChip.hidden = false;
      } else {
        formularyChip.hidden = true;
        closeFormularyPopover();
      }

      // Sync Persistent Active Witness Chip (NEVER disappears after picking a witness!)
      if (snap && snap.state && snap.outcome !== 'loading' && snap.outcome !== 'invalid' && snap.outcome !== 'browse') {
        const edId = snap.state.edition && snap.state.edition.id;
        const shortEd = EDITION_SHORT[edId] || edId || '';
        const orations = snap.state.languages && snap.state.languages.orations || 'la';
        const w = snap.witnesses;
        witnessChip.replaceChildren();
        witnessChip.classList.toggle('is-unresolved', Boolean(w && w.unresolved));

        if (w && w.unresolved) {
          const dot = doc.createElement('span');
          dot.className = 'ws-dot-attention';
          dot.setAttribute('aria-hidden', 'true');
          witnessChip.appendChild(dot);
        }
        if (shortEd) {
          const edSpan = doc.createElement('span');
          edSpan.className = 'ws-witness-edition';
          edSpan.textContent = shortEd;
          witnessChip.append(edSpan, doc.createTextNode('·'));
        }
        const nameSpan = doc.createElement('span');
        nameSpan.className = 'ws-witness-name';
        if (orations === 'la') {
          nameSpan.textContent = 'Latin (original)';
        } else if (w && w.active) {
          nameSpan.textContent = w.active.shortTitle;
        } else if (w && w.unresolved) {
          nameSpan.textContent = 'Translation';
        } else {
          nameSpan.textContent = win.Triptych.languageName(orations);
        }
        witnessChip.appendChild(nameSpan);

        if (w && w.active && w.active.ratioText) {
          const ratio = doc.createElement('span');
          ratio.className = 'ws-witness-ratio';
          ratio.textContent = w.active.ratioText;
          witnessChip.appendChild(ratio);
        } else if (w && w.unresolved) {
          const ratio = doc.createElement('span');
          ratio.className = 'ws-witness-ratio';
          ratio.textContent = String(w.choices.length);
          witnessChip.appendChild(ratio);
        }
        const caret = doc.createElement('span');
        caret.className = 'ws-caret';
        caret.setAttribute('aria-hidden', 'true');
        caret.textContent = '▾';
        witnessChip.appendChild(caret);
        witnessChip.hidden = false;
      } else {
        witnessChip.hidden = true;
        closePopover();
      }

      // Sync Orthogonal Layer Chips
      const orationLang = snap && snap.state && snap.state.languages && snap.state.languages.orations || 'la';
      const bibleId = snap && snap.state && snap.state.bible && snap.state.bible.id || '';
      const modePaired = doc.getElementById('mode-text-display');
      const modeVulgate = doc.getElementById('mode-scripture-companion');
      const modeRubrics = doc.getElementById('mode-rubrics');
      const modeSources = doc.getElementById('mode-inline-sources');
      const modeWhy = doc.getElementById('mode-why');

      chipLatin.hidden = !modePaired || mode === 'compare' || (orationLang === 'la' && !modePaired.checked);
      if (modePaired) chipLatin.setAttribute('aria-pressed', String(modePaired.checked));

      chipVulgate.hidden = !modeVulgate || mode === 'compare' || (bibleId === 'clementine-vulgate' && !modeVulgate.checked);
      if (modeVulgate) chipVulgate.setAttribute('aria-pressed', String(modeVulgate.checked));

      chipRubrics.hidden = !modeRubrics || Boolean(modeRubrics.closest('label') && modeRubrics.closest('label').hidden);
      if (modeRubrics) chipRubrics.setAttribute('aria-pressed', String(modeRubrics.checked));

      chipSources.hidden = !modeSources || Boolean(modeSources.closest('label') && modeSources.closest('label').hidden);
      if (modeSources) chipSources.setAttribute('aria-pressed', String(modeSources.checked));

      if (chipWhy) {
        chipWhy.hidden = !modeWhy || Boolean(modeWhy.closest('label') && modeWhy.closest('label').hidden);
        if (modeWhy) chipWhy.setAttribute('aria-pressed', String(modeWhy.checked));
      }

      syncSizeButtons();

      if (!busy) {
        enrichScriptureCitations(snap);
        syncContentsWing();
        if (ui.inspectorOpen) renderInspector();
        if (ui.popoverOpen) renderWitnessPopover();
        if (ui.formularyPopoverOpen) renderFormularyPopover();
        if (typeof win.requestAnimationFrame === 'function') {
          win.requestAnimationFrame(function () {
            if (ui.inspectorOpen) renderInspector();
            if (ui.pendingAnchor) {
              const pending = ui.pendingAnchor;
              ui.pendingAnchor = null;
              restoreReadingAnchor(pending);
            }
          });
        } else if (ui.pendingAnchor) {
          const pending = ui.pendingAnchor;
          ui.pendingAnchor = null;
          restoreReadingAnchor(pending);
        }
      }
    }

    // Reactive lifecycle bindings
    win.addEventListener('triptych:workspace-sync', syncWorkspace);
    win.addEventListener('hashchange', function () {
      closePopover();
      closeFormularyPopover();
      if (typeof win.requestAnimationFrame === 'function') win.requestAnimationFrame(syncWorkspace);
      else syncWorkspace();
    });

    if (typeof win.MutationObserver === 'function') {
      const readObs = new win.MutationObserver(function () {
        syncWorkspace();
      });
      readObs.observe(reading, { attributes: true, attributeFilter: ['aria-busy'] });

      const modeObs = new win.MutationObserver(syncWorkspace);
      modeObs.observe(shell, { attributes: true, attributeFilter: ['data-reader-mode'] });

      const detailsBody = shell.querySelector('[data-reader-details]');
      if (detailsBody) {
        const detailsObs = new win.MutationObserver(function () {
          enrichDayDetailsWitness(currentSnapshot());
        });
        detailsObs.observe(detailsBody, { childList: true });
      }
    }

    const modeSurface = shell.querySelector('[data-reader-surface="mode"]');
    if (modeSurface) {
      modeSurface.addEventListener('change', function () {
        if (typeof win.requestAnimationFrame === 'function') win.requestAnimationFrame(syncWorkspace);
        else syncWorkspace();
      });
    }
    const inlineSources = shell.querySelector('.reader-inline-sources input');
    if (inlineSources) {
      inlineSources.addEventListener('change', syncWorkspace);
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
