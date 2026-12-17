/* ===========================================================================
 * The reading plan, as a model — shared by the plan's front door and its tracks
 * ===========================================================================
 *
 * There are two pages in this directory and this file is neither of them:
 *
 *   index.html   the plan: what it is, its three tracks, and what it leaves out
 *   track.html   one track, read as a course: orientation, period, reading
 *
 * Both need the same answers — which tracks exist, which readings belong to
 * one, where a reading sits in its period and in its track, how a citation is
 * written out, how the plan's own prose is set. Those answers live here once.
 * Nothing below touches the DOM except the prose renderer, and nothing below
 * fetches scripture: the chapter cache, the loci and the four failure
 * renderings are the shared machinery's and are used, never re-implemented.
 *
 * TIERS ARE CUMULATIVE, AND THE DIRECTION MATTERS. `landmarks` is the smallest
 * set and `full-account` is everything; each reading is marked with the tier at which
 * it FIRST appears, and appears in no other. So a track means every reading
 * marked at its tier AND at every tier above it — landmarks at the story
 * track, landmarks and story at the full-account track — in `order` sequence.
 *
 * Getting this backwards inverts the plan without erroring: the reader asks for
 * the 48-reading landmarks track and is handed the 365-reading full account, or asks for the
 * full account and is handed the skeleton. Both look like a working plan. Hence the
 * explicit sequence below, ranked smallest-first, and the check that the count
 * computed here matches the count the plan's own `tiers` block declares.
 * ======================================================================== */

'use strict';

window.ScripturePlan = (function () {
  const T = window.Triptych;
  const es = T.spanish;

  const PLAN = T.params.get('plan') || 'narrative-spine';
  const PLAN_PATH = 'structure/readings/' + PLAN + '.json';

  const TIER_SEQUENCE = ['landmarks', 'story', 'full-account'];

  const STORAGE_KEY = 'triptych.scripture.v1';
  // Reading progress belongs to the plan, the preferred Bible to the UI
  // language. Keep the original English preference key for returning readers.
  const BIBLE_KEY = es ? 'bible-es-US' : 'bible';
  const DEFAULT_BIBLE = es ? 'torres-amat' : 'douay-rheims';

  // Exact 73-book Catholic canon order matching `scripts/_canon.py`, used to
  // resolve `structure/paragraphs/<edition>/<NN-book>/<NNN>.json` paths
  // deterministically without fetching `structure/catena/index.json`.
  const CANON_TOKENS = [
    'Gen', 'Ex', 'Lev', 'Num', 'Deut', 'Jos', 'Judg', 'Ruth',
    '1Kings', '2Kings', '3Kings', '4Kings', '1Par', '2Par', '1Esd', '2Esd',
    'Tob', 'Jdt', 'Esth', 'Job', 'Ps', 'Prov', 'Eccles', 'Cant', 'Wis', 'Ecclus',
    'Is', 'Jer', 'Lam', 'Bar', 'Ezech', 'Dan', 'Os', 'Joel', 'Amos', 'Abd',
    'Jon', 'Mich', 'Nah', 'Hab', 'Soph', 'Agg', 'Zach', 'Mal', '1Mach', '2Mach',
    'Matt', 'Mark', 'Luke', 'John', 'Acts', 'Rom', '1Cor', '2Cor', 'Gal', 'Eph',
    'Phil', 'Col', '1Thess', '2Thess', '1Tim', '2Tim', 'Tit', 'Philem', 'Heb',
    'James', '1Pet', '2Pet', '1John', '2John', '3John', 'Jude', 'Apoc'
  ];

  function canonBookPath(token) {
    const pos = CANON_TOKENS.indexOf(token);
    if (pos < 0) return null;
    const num = String(pos + 1).padStart(2, '0');
    const match = /^(\d+)(.+)$/.exec(token);
    const stem = match ? match[2].toLowerCase() + '-' + match[1] : token.toLowerCase();
    return num + '-' + stem;
  }

  const PARAGRAPH_PACK_PREFIX = 'structure/paragraphs/';
  const PARAGRAPH_PACK_SUFFIX = '.json.gz';
  const SAFE_EDITION_ID = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

  /**
   * Resolve a chapter's paragraph-breaks target from `structure/paragraphs/index.json`:
   * either an edition gzip pack (`{ packed: true, path, key }`) when `pack_mode === 'edition-gzip'`,
   * or a direct per-chapter JSON file (`{ packed: false, path, key }`) when `pack_mode` is absent
   * (fixtures and indexed Lectern). Fails closed (`null`) on unknown or malformed pack metadata.
   */
  function paragraphTarget(index, bibleId, token, chapter) {
    if (!index || typeof index !== 'object' || !index.editions) return null;
    if (typeof bibleId !== 'string' || !bibleId || !Object.prototype.hasOwnProperty.call(index.editions, bibleId)) {
      return null;
    }
    const edition = index.editions[bibleId];
    if (!edition || typeof edition !== 'object') return null;
    const bookPath = canonBookPath(token);
    const chapterNum = Number(chapter);
    if (!bookPath || !Number.isInteger(chapterNum) || chapterNum < 1) return null;
    if (edition.chapters && typeof edition.chapters === 'object') {
      if (!Object.prototype.hasOwnProperty.call(edition.chapters, token)) return null;
      const present = edition.chapters[token];
      if (!Array.isArray(present) || present.indexOf(chapterNum) < 0) return null;
    }
    const width = Number.isInteger(index.chapter_digits) && index.chapter_digits > 0
      ? index.chapter_digits
      : 3;
    const key = bookPath + '/' + String(chapterNum).padStart(width, '0');
    const packMode = Object.prototype.hasOwnProperty.call(index, 'pack_mode') ? index.pack_mode : undefined;
    if (packMode === undefined || packMode === null) {
      if (typeof edition.path !== 'string') return null;
      return { packed: false, path: edition.path + key + '.json', key: key };
    }
    if (packMode !== 'edition-gzip') return null;
    if (index.pack_prefix !== PARAGRAPH_PACK_PREFIX || index.pack_suffix !== PARAGRAPH_PACK_SUFFIX) {
      return null;
    }
    if (!SAFE_EDITION_ID.test(bibleId)) return null;
    return {
      packed: true,
      path: PARAGRAPH_PACK_PREFIX + bibleId + PARAGRAPH_PACK_SUFFIX,
      key: key
    };
  }

  /**
   * Resolve a chapter's paragraph-breaks JSON path from `structure/paragraphs/index.json`,
   * or return `null` when the index lists no breaks for that edition/book/chapter.
   */
  function paragraphFilePath(index, bibleId, token, chapter) {
    if (!index || typeof index !== 'object' || !index.editions) return null;
    if (!bibleId || !Object.prototype.hasOwnProperty.call(index.editions, bibleId)) return null;
    const edition = index.editions[bibleId];
    if (!edition || typeof edition !== 'object' || typeof edition.path !== 'string') return null;
    const bookPath = canonBookPath(token);
    const chapterNum = Number(chapter);
    if (!bookPath || !Number.isInteger(chapterNum) || chapterNum < 1) return null;
    if (edition.chapters && typeof edition.chapters === 'object') {
      if (!Object.prototype.hasOwnProperty.call(edition.chapters, token)) return null;
      const present = edition.chapters[token];
      if (!Array.isArray(present) || present.indexOf(chapterNum) < 0) return null;
    }
    const width = Number.isInteger(index.chapter_digits) && index.chapter_digits > 0
      ? index.chapter_digits
      : 3;
    return edition.path + bookPath + '/' + String(chapterNum).padStart(width, '0') + '.json';
  }

  /**
   * Where a tier sits in the nesting, smallest first.
   *
   * An unrecognised tier is a data problem, not a reason to drop readings on
   * the floor: it ranks with the widest known tier, so the reading is still
   * offered at the fullest reading of the plan, and the mismatch is reported.
   */
  function tierRank(tier) {
    const rank = TIER_SEQUENCE.indexOf(tier);
    return rank < 0 ? TIER_SEQUENCE.length - 1 : rank;
  }

  /* ------------------------------------------------------------------------
   * Citations
   * --------------------------------------------------------------------- */

  /** A citation-shaped view of a reading, so the shared renderer serves it. */
  function readingCitation(reading) {
    return {
      ref: null,
      book: reading.book || null,
      token: reading.token || null,
      loci: reading.loci || {},
      edition_loci: reading.edition_loci || null,
      refused: reading.refused || null,
      unresolved: reading.unresolved || null
    };
  }

  /**
   * A reading's reference in the plan's own numbering — "Genesis 1:1-2:2".
   *
   * The display name is passed to the shared formatter so the reference reads
   * as the plan writes it rather than as the fragment path spells it: the path
   * needs "Gen", the reader wants "Genesis".
   */
  function readingReference(plan, reading) {
    const numbering = (plan && plan.numbering) || 'vulgate';
    const picked = T.lociFor(readingCitation(reading), numbering);
    const book = reading.book_label || reading.book || reading.token;
    if (!picked.loci) return book || '';
    return T.formatLoci(picked.loci, {
      book: book,
      ownerToken: reading.token || null
    });
  }

  /** Distinct chapters a set of readings touches, in the plan's numbering. */
  function chapterCount(plan, readings) {
    const numbering = (plan && plan.numbering) || 'vulgate';
    return T.chaptersNeeded(readings.map(readingCitation), numbering).length;
  }

  /* ------------------------------------------------------------------------
   * Tracks
   *
   * A track is a tier read as a course: its readings in plan order, cut into
   * the twelve periods, with every position a page needs to state already
   * computed. Building one walks the whole plan, so tracks are built once and
   * held; a reader stepping through 365 readings must not pay for that on
   * every step.
   * --------------------------------------------------------------------- */

  const built = new Map();

  function planPeriods(plan) {
    return (plan && plan.periods) || [];
  }

  function tierBlock(plan, tier) {
    const tiers = (plan && plan.tiers) || {};
    return tiers[tier] || {};
  }

  function tierLabel(plan, tier) {
    const declared = tierBlock(plan, tier).label;
    if (declared) return String(declared);
    return tier ? T.titleCase(tier) : (es ? 'Todos' : 'All');
  }

  /**
   * Grammatically sound track name with article: "the Landmarks track" /
   * "The Landmarks track", "The Story track", "The Full Account track".
   * Prevents doubled articles ("the The Story track" / "The The Full Account track").
   */
  function trackPhrase(viewOrLabel, options) {
    const raw = typeof viewOrLabel === 'string'
      ? viewOrLabel
      : (viewOrLabel && viewOrLabel.label) || '';
    const label = String(raw).trim();
    const cap = Boolean(options && options.capitalize);
    if (es) return (cap ? 'Nivel' : 'el nivel') + (label ? ' «' + label + '»' : '');
    if (!label) return cap ? 'The track' : 'the track';
    if (/^the\s+/i.test(label)) {
      const normalized = cap ? 'The ' + label.slice(4) : label;
      return normalized + ' track';
    }
    return (cap ? 'The ' : 'the ') + label + ' track';
  }

  /** The tiers this plan offers, smallest first. */
  function tiers(plan) {
    const declared = (plan && plan.tiers) || {};
    const present = new Set();
    for (const period of planPeriods(plan)) {
      for (const reading of period.readings || []) present.add(reading.tier);
    }
    const offered = TIER_SEQUENCE.filter((tier) => {
      return Object.prototype.hasOwnProperty.call(declared, tier) || present.has(tier);
    });
    return offered.length ? offered : [TIER_SEQUENCE[TIER_SEQUENCE.length - 1]];
  }

  function track(plan, tier) {
    const held = built.get(tier);
    if (held) return held;

    const wanted = tierRank(tier);
    const periods = [];
    const readings = [];

    for (const period of planPeriods(plan)) {
      const kept = (period.readings || [])
        .filter((reading) => tierRank(reading.tier) <= wanted)
        .sort((a, b) => Number(a.order) - Number(b.order));
      if (!kept.length) continue;

      const view = {
        key: String(period.key || period.label || periods.length + 1),
        label: period.label || period.key || (es ? 'Período ' : 'Period ') + (periods.length + 1),
        summary: period.summary ? String(period.summary).trim() : '',
        index: periods.length + 1,
        readings: [],
        chapters: chapterCount(plan, kept)
      };

      for (const reading of kept) {
        const entry = {
          key: String(reading.order),
          order: Number(reading.order),
          title: reading.title || readingReference(plan, reading) ||
            String(reading.order),
          reference: readingReference(plan, reading),
          book: reading.book_label || reading.book || reading.token || '',
          tier: reading.tier,
          note: reading.note ? String(reading.note).trim() : '',
          reading: reading,
          period: view,
          indexInPeriod: view.readings.length + 1,
          index: readings.length + 1
        };
        view.readings.push(entry);
        readings.push(entry);
      }

      periods.push(view);
    }

    // The plan's sequence is the point of it; nothing here is ever sorted by
    // title, and the periods keep the order the file gives them.
    readings.sort((a, b) => a.order - b.order);
    readings.forEach((entry, at) => { entry.index = at + 1; });
    for (const period of periods) {
      period.total = periods.length;
      period.first = period.readings[0].index;
      period.last = period.readings[period.readings.length - 1].index;
    }

    const view = {
      tier: tier,
      label: tierLabel(plan, tier),
      description: tierBlock(plan, tier).description
        ? String(tierBlock(plan, tier).description).trim() : '',
      declared: tierBlock(plan, tier).readings,
      readings: readings,
      periods: periods,
      count: readings.length,
      chapters: chapterCount(plan, readings.map((entry) => entry.reading)),
      books: new Set(readings.map((entry) => entry.reading.token ||
        entry.reading.book)).size
    };
    built.set(tier, view);
    return view;
  }

  function entryAt(view, key) {
    return view.readings.find((entry) => entry.key === String(key)) || null;
  }

  function periodAt(view, key) {
    return view.periods.find((period) => period.key === String(key)) || null;
  }

  /** Find the narrowest track that holds a reading key, or null if absent from the plan. */
  function findReadingAcrossTiers(plan, key) {
    const wanted = String(key);
    for (const tier of tiers(plan)) {
      const view = track(plan, tier);
      const entry = entryAt(view, wanted);
      if (entry) return { track: view, entry: entry };
    }
    return null;
  }

  function printVolumeHref(tier, editionId) {
    return '../reading-plans/' + encodeURIComponent(PLAN) + '-' +
      encodeURIComponent(tier) + '-' +
      encodeURIComponent(editionId || DEFAULT_BIBLE) + '.html';
  }

  function catenaChapterHref(token, chapter, bibleId) {
    const parts = [
      'book=' + encodeURIComponent(String(token)),
      'chapter=' + encodeURIComponent(String(chapter))
    ];
    if (bibleId) parts.push('bible=' + encodeURIComponent(String(bibleId)));
    return (es ? '../../catena/#' : '../catena/#') + parts.join('&');
  }

  /* ------------------------------------------------------------------------
   * Optional browser-local persistence (always yields to explicit URL hash)
   * --------------------------------------------------------------------- */

  function readStore() {
    try {
      if (typeof window === 'undefined' || !window.localStorage) return {};
      const raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return {};
      const parsed = JSON.parse(raw);
      return parsed && typeof parsed === 'object' && !Array.isArray(parsed) ? parsed : {};
    } catch (_error) {
      return {};
    }
  }

  function writeStore(data) {
    try {
      if (typeof window === 'undefined' || !window.localStorage) return;
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
    } catch (_error) {
      // Private browsing / quota errors degrade silently to session-only memory.
    }
  }

  function planBucket(store) {
    const plans = store.plans && typeof store.plans === 'object' ? store.plans : {};
    const bucket = plans[PLAN] && typeof plans[PLAN] === 'object' ? plans[PLAN] : {};
    return bucket;
  }

  function savedBible() {
    const saved = readStore()[BIBLE_KEY];
    return typeof saved === 'string' && saved ? saved : null;
  }

  function saveBible(bibleId) {
    if (!bibleId) return;
    const store = readStore();
    store[BIBLE_KEY] = String(bibleId);
    writeStore(store);
  }

  function lastPlace() {
    const bucket = planBucket(readStore());
    const last = bucket.last;
    if (!last || typeof last !== 'object') return null;
    if (typeof last.tier !== 'string' || typeof last.readingKey !== 'string') return null;
    return last;
  }

  function saveLastPlace(info) {
    if (!info || !info.tier || !info.readingKey) return;
    const store = readStore();
    if (!store.plans || typeof store.plans !== 'object') store.plans = {};
    if (!store.plans[PLAN] || typeof store.plans[PLAN] !== 'object') store.plans[PLAN] = {};
    store.plans[PLAN].last = {
      tier: String(info.tier),
      readingKey: String(info.readingKey),
      index: Number(info.index) || 1,
      total: Number(info.total) || 0,
      title: String(info.title || ''),
      reference: String(info.reference || ''),
      periodLabel: String(info.periodLabel || '')
    };
    writeStore(store);
  }

  function isRead(readingKey) {
    const bucket = planBucket(readStore());
    const read = bucket.read && typeof bucket.read === 'object' ? bucket.read : {};
    return read[String(readingKey)] === true;
  }

  function toggleRead(readingKey) {
    const key = String(readingKey);
    const store = readStore();
    if (!store.plans || typeof store.plans !== 'object') store.plans = {};
    if (!store.plans[PLAN] || typeof store.plans[PLAN] !== 'object') store.plans[PLAN] = {};
    if (!store.plans[PLAN].read || typeof store.plans[PLAN].read !== 'object') {
      store.plans[PLAN].read = {};
    }
    const next = store.plans[PLAN].read[key] !== true;
    if (next) store.plans[PLAN].read[key] = true;
    else delete store.plans[PLAN].read[key];
    writeStore(store);
    return next;
  }

  function readCount(view) {
    const bucket = planBucket(readStore());
    const read = bucket.read && typeof bucket.read === 'object' ? bucket.read : {};
    let count = 0;
    for (const entry of (view && view.readings) || []) {
      if (read[entry.key] === true) count += 1;
    }
    return count;
  }

  function periodReadCount(period) {
    const bucket = planBucket(readStore());
    const read = bucket.read && typeof bucket.read === 'object' ? bucket.read : {};
    let count = 0;
    for (const entry of (period && period.readings) || []) {
      if (read[entry.key] === true) count += 1;
    }
    return count;
  }

  /**
   * Check the file against itself: the cumulative count at each tier, computed
   * from the readings, against the count the `tiers` block declares. A plan
   * that disagrees with its own summary is the failure the header comment
   * exists to catch, so it is said out loud rather than logged.
   */
  function warnings(plan) {
    const problems = [];
    for (const tier of tiers(plan)) {
      const declared = tierBlock(plan, tier).readings;
      const computed = track(plan, tier).count;
      if (typeof declared === 'number' && declared !== computed) {
        problems.push(
          es ? 'El nivel «' + tierLabel(plan, tier) + '» anuncia ' + declared +
            ' lecturas y contiene ' + computed :
          'the ' + tier + ' tier declares ' + declared + ' readings but holds ' + computed
        );
      }
    }
    const unknown = new Map();
    for (const period of planPeriods(plan)) {
      for (const reading of period.readings || []) {
        if (TIER_SEQUENCE.indexOf(reading.tier) >= 0) continue;
        const name = String(reading.tier);
        unknown.set(name, (unknown.get(name) || 0) + 1);
      }
    }
    for (const [name, count] of unknown) {
      problems.push(
        es ? 'Se incluye' + (count === 1 ? '' : 'n') + ' en el nivel más amplio ' +
          plural(count, 'reading') + ' del nivel desconocido «' + name + '»' :
        count + ' reading' + (count === 1 ? '' : 's') + ' marked at the ' +
        'unrecognised tier "' + name + '", shown at the fullest tier'
      );
    }
    return problems;
  }

  /* ------------------------------------------------------------------------
   * Pacing
   *
   * How long a track takes is arithmetic on its reading count and nothing
   * else. No verse total is computed here: verse counts depend on chapter
   * lengths this page has not fetched, and the plan states its own in prose.
   * --------------------------------------------------------------------- */

  function plural(count, word) {
    if (es) {
      const words = { reading: 'lectura', chapter: 'capítulo', book: 'libro',
        day: 'día', week: 'semana', month: 'mes' };
      return count + ' ' + words[word] + (count === 1 ? '' : word === 'month' ? 'es' : 's');
    }
    return count + ' ' + word + (count === 1 ? '' : 's');
  }

  function progress(done, total) {
    if (es) return done + ' de ' + total + (done === 1 ? ' marcada como leída' : ' marcadas como leídas');
    return done + ' of ' + total + ' marked read';
  }

  function spanOfDays(days) {
    if (days < 14) return plural(days, 'day');
    const about = plural(days, 'day') + (es ? ' — unas ' : ' — about ');
    if (days < 70) return about +
      plural(Math.round(days / 7), 'week');
    // 365 days is a full year; calling a near-year count "12 months" makes
    // the fullest track sound slightly off from its annual framing.
    if (days < 330) return plural(days, 'day') + (es ? ' — unos ' : ' — about ') +
      plural(Math.round(days / 30.4), 'month');
    const years = days / 365;
    if (es) return plural(days, 'day') + (years < 1.1 ? ' — un año aproximadamente'
      : ' — unos ' + (Math.round(years * 10) / 10) + ' años');
    const rounded = years < 1.1 ? 'about a year'
      : 'about ' + (Math.round(years * 10) / 10) + ' years';
    return plural(days, 'day') + ' — ' + rounded;
  }

  function pacing(count) {
    return [
      { pace: es ? 'Una lectura al día' : 'One reading a day', takes: spanOfDays(count) },
      { pace: es ? 'Tres lecturas a la semana' : 'Three readings a week', takes: spanOfDays(Math.ceil(count / 3) * 7) },
      { pace: es ? 'Una lectura a la semana' : 'One reading a week', takes: spanOfDays(count * 7) }
    ];
  }

  /* ------------------------------------------------------------------------
   * The plan's own prose
   *
   * `omissions`, the tier descriptions and the period summaries are written as
   * hard-wrapped paragraphs. Blank lines separate paragraphs, wrapped lines
   * rejoin, and an indented paragraph is set as an aside. The omissions
   * account uses hyphenated lists immediately after a lead sentence.
   * --------------------------------------------------------------------- */

  function prose(text, className) {
    const out = document.createDocumentFragment();
    if (!text) return out;

    const blocks = String(text).replace(/\r\n/g, '\n').trim().split(/\n[ \t]*\n/);
    const joinLines = (part) => part.trim().split('\n').map((line) => line.trim()).join(' ');
    for (const block of blocks) {
      const [paragraph, ...items] = block.split(/^[ \t]*-[ \t]+/m);
      if (paragraph.trim()) {
        const indented = paragraph.trimEnd().split('\n').every((line) => /^ {2,}/.test(line));
        out.appendChild(T.el('p',
          (indented ? 'prose-aside' : 'prose-line') + (className ? ' ' + className : ''),
          joinLines(paragraph)));
      }
      if (items.length) {
        const list = T.el('ul', 'prose-line prose-list');
        for (const item of items) list.appendChild(T.el('li', null, joinLines(item)));
        out.appendChild(list);
      }
    }
    return out;
  }

  /** The first sentence of a summary, for a contents line that must stay short. */
  function firstSentence(text) {
    const flat = String(text || '').replace(/\s+/g, ' ').trim();
    const stop = flat.search(/[.!?](\s|$)/);
    return stop < 0 ? flat : flat.slice(0, stop + 1);
  }

  /* ------------------------------------------------------------------------
   * Loading
   * --------------------------------------------------------------------- */

  // Like _reading_plan_language.localized_plan, take only editorial fields
  // from the overlay. No translation can override an order, tier or locus.
  function spanishPlan(plan) {
    const text = plan.translations?.['es-US'];
    if (!text?.title || !text.omissions) return null;
    const tiers = {};
    for (const [key, tier] of Object.entries(plan.tiers)) {
      const copy = text.tiers?.[key];
      if (!copy?.label || !copy.description) return null;
      tiers[key] = { ...tier, label: copy.label, description: copy.description };
    }
    const periods = [];
    for (const period of plan.periods) {
      const copy = text.periods?.[period.key];
      if (!copy?.label || !copy.summary) return null;
      const readings = [];
      for (const reading of period.readings) {
        const row = text.readings?.[reading.order];
        const book = text.books?.[reading.book];
        if (!row?.title || !book || (reading.note && !row.note)) return null;
        readings.push({ ...reading, title: row.title, note: row.note, book_label: book });
      }
      periods.push({ ...period, label: copy.label, summary: copy.summary, readings });
    }
    return { ...plan, plan: text.title, omissions: text.omissions, tiers, periods };
  }

  async function load() {
    let file;
    try {
      file = await T.loadJSON(PLAN_PATH);
    } catch (error) {
      return {
        ok: false,
        message: es ? 'No se pudo cargar el plan de lectura «' + PLAN + '».' :
          'The reading plan "' + PLAN + '" could not be loaded: ' +
          (error.message || error)
      };
    }
    if (!file || !planPeriods(file).length) {
      return {
        ok: false,
        message: es ? 'El plan de lectura «' + PLAN + '» no contiene períodos.'
          : 'The reading plan "' + PLAN + '" lists no periods.'
      };
    }
    built.clear();
    if (es) {
      file = spanishPlan(file);
      if (!file) return { ok: false, message: 'No está disponible la versión completa del plan en español.' };
    }
    return { ok: true, plan: file };
  }

  /* ------------------------------------------------------------------------
   * The offline fallback
   *
   * What the pages show when they are opened straight off disk, where fetch is
   * refused. It is not the published plan and says so, and its diagnostics sit
   * in a period labelled as such, so that no real reading ever carries invented
   * data. The shared file registers the manifest and a few chapters; the plan
   * is registered here, once, for both pages.
   * --------------------------------------------------------------------- */

  T.setInlineNotice(
    es ? 'No se pudo acceder al plan en español. Comprueben la conexión e inténtenlo de nuevo.' :
    'No data root could be reached at "' + T.dataRoot + '", so these pages are ' +
    'showing their built-in fallback: three readings and a diagnostics period, ' +
    'which is not a reading plan. Serve the pages over HTTP with the corpus at ' +
    'that path, or try ?data=fixture.'
  );

  T.addInlineFiles({
    'structure/readings/narrative-spine.json': {
      schema: 'triptych-reading-structure/v1',
      plan: 'Built-in fallback (not the published reading plan)',
      canon: 'catholic-73',
      numbering: 'vulgate',
      tiers: {
        landmarks: { label: 'Landmarks', readings: 5, description: 'The fallback\'s smallest set.' },
        story: { label: 'The Story', readings: 6, description: 'The landmarks, plus one.' },
        'full-account': { label: 'The Full Account', readings: 7, description: 'Everything this fallback holds.' }
      },
      omissions:
        'This is the pages\' built-in fallback, not a reading plan. It holds ' +
        'three readings over the three chapters compiled into the shared ' +
        'script, plus a diagnostics period. Serve the corpus, or ?data=fixture, ' +
        'for a plan.',
      periods: [
        {
          key: 'demonstration',
          label: 'Demonstration',
          summary: 'Three readings over the chapters this fallback carries.',
          readings: [
            {
              order: 1,
              tier: 'landmarks',
              title: 'Creation',
              book: 'Genesis',
              token: 'Gen',
              note: 'The first lesson of the Easter Vigil.',
              loci: {
                vulgate: [{ chapter: 1, first: 1, last: 3 }],
                hebrew: [{ chapter: 1, first: 1, last: 3 }]
              },
              unresolved: null
            },
            {
              order: 2,
              tier: 'story',
              title: 'Lifting up the soul',
              book: 'Psalms',
              token: 'Ps',
              note: 'The Introit of the First Sunday of Advent draws on these verses.',
              loci: {
                vulgate: [{ chapter: 24, first: 1, last: 3 }],
                hebrew: [{ chapter: 25, first: 1, last: 3 }]
              },
              unresolved: null
            },
            {
              order: 3,
              tier: 'full-account',
              title: 'The night is passed',
              book: 'Romans',
              token: 'Rom',
              note: null,
              loci: {
                vulgate: [{ chapter: 13, first: 11, last: 12 }],
                hebrew: [{ chapter: 13, first: 11, last: 12 }]
              },
              unresolved: null
            }
          ]
        },
        {
          key: 'fallback-diagnostics',
          label: 'Fallback diagnostics (not part of any plan)',
          summary:
            'Synthetic entries, marked at the Landmarks tier so that they appear ' +
            'at every tier. Each exercises a failure the pages must explain ' +
            'rather than swallow.',
          readings: [
            {
              order: 9001,
              tier: 'landmarks',
              title: 'Diagnostic: unresolved reading',
              book: 'Psalms',
              token: 'Ps',
              note: 'The reason is shown in place of the text.',
              loci: {},
              unresolved: 'Ps has no chapter 151'
            },
            {
              order: 9002,
              tier: 'landmarks',
              title: 'Diagnostic: missing fragment',
              book: 'Tobias',
              token: 'Tob',
              note: 'No chapter file for Tob 3 exists in this fallback.',
              loci: {
                vulgate: [{ chapter: 3, first: 1, last: 2 }],
                hebrew: [{ chapter: 3, first: 1, last: 2 }]
              },
              unresolved: null
            },
            {
              order: 9003,
              tier: 'landmarks',
              title: 'Diagnostic: numbering absent',
              book: 'Psalms',
              token: 'Ps',
              note: 'Hebrew-only loci, read by a vulgate-numbered edition.',
              loci: { hebrew: [{ chapter: 25, first: 1, last: 1 }] },
              unresolved: null
            },
            {
              order: 9004,
              tier: 'landmarks',
              title: 'Diagnostic: verses absent from the fragment',
              book: 'Genesis',
              token: 'Gen',
              note: 'Genesis 1 is present in the fallback and has no verse 300.',
              loci: {
                vulgate: [
                  { chapter: 1, first: 1, last: 3 },
                  { chapter: 1, first: 300, last: 302 }
                ],
                hebrew: [
                  { chapter: 1, first: 1, last: 3 },
                  { chapter: 1, first: 300, last: 302 }
                ]
              },
              unresolved: null
            }
          ]
        }
      ]
    }
  });

  return {
    id: PLAN,
    path: PLAN_PATH,
    defaultBible: DEFAULT_BIBLE,
    TIER_SEQUENCE: TIER_SEQUENCE,
    CANON_TOKENS: CANON_TOKENS,
    tierRank: tierRank,
    load: load,
    tiers: tiers,
    tierLabel: tierLabel,
    trackPhrase: trackPhrase,
    tierBlock: tierBlock,
    track: track,
    entryAt: entryAt,
    periodAt: periodAt,
    findReadingAcrossTiers: findReadingAcrossTiers,
    printVolumeHref: printVolumeHref,
    catenaChapterHref: catenaChapterHref,
    canonBookPath: canonBookPath,
    paragraphTarget: paragraphTarget,
    paragraphFilePath: paragraphFilePath,
    savedBible: savedBible,
    saveBible: saveBible,
    lastPlace: lastPlace,
    saveLastPlace: saveLastPlace,
    isRead: isRead,
    toggleRead: toggleRead,
    readCount: readCount,
    periodReadCount: periodReadCount,
    warnings: warnings,
    readingCitation: readingCitation,
    readingReference: readingReference,
    chapterCount: chapterCount,
    pacing: pacing,
    plural: plural,
    progress: progress,
    prose: prose,
    firstSentence: firstSentence
  };
}());
