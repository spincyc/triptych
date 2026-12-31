'use strict';

/* The Catena page, replayed under node for test_catena_production.py:
 *
 *   node _catena_replay.cjs ROOT PLAN.json
 *
 * reads scenario names, a line each, and answers each with its report on one
 * line. Nothing is kept from one scenario to the next.
 *
 * Every file the page is made of is the real one, its index.html included;
 * only the DOM, the network and the bible chapter text are stubbed — the
 * chapter text because it is generated into the build. */

const fs = require('fs');
const pathlib = require('path');
const zlib = require('zlib');
const { openPage, Element } = require('./_catena_dom.cjs');

// V7: the plan arrives as a FILE, not as an argv element. V6 passed the whole
// scenario list as one argument, and the V7 additions carried it past
// `ARG_MAX` — `OSError: [Errno 7] Argument list too long`, which is a limit of
// the operating system and not of the harness. A path costs nothing and has no
// ceiling.
const [, , ROOT, PLAN_PATH] = process.argv;
const PLAN = JSON.parse(fs.readFileSync(PLAN_PATH, 'utf8'));
const DATA = require(ROOT + '/tools/tests/_product_data.cjs').browserDataRoot(ROOT);
const BROWSER = pathlib.join(ROOT, 'src/web/browser');

/* WHAT THE PAGE LET ESCAPE.
 *
 * Node aborts the process on an unhandled rejection, so a page that lets a
 * failing body write out of its own settle handler would take the whole
 * replay down with it — every scenario in the plan, not only the one that
 * forced the failure — and the probe would be deciding the result instead of
 * reporting it. Recording them keeps the run alive and turns the escape into
 * a FACT about the page: a sink that contains its writes escapes nothing,
 * and one that does not escapes exactly once per failure it did not catch.
 *
 * Nothing is suppressed. Every escape is journalled with the scenario and
 * the step in force, and the assertions require the journal to be empty. */
const escaped = [];
let currentScenario = '';
let currentStep = 'start';
process.on('unhandledRejection', (reason) => {
  escaped.push({
    scenario: currentScenario,
    step: currentStep,
    said: String((reason && reason.message) || reason)
  });
});

/* As many as the longest chapter has; the page takes those that are the chapter's. */
const VERSES = {};
for (let n = 1; n <= 176; n += 1) VERSES[String(n)] = 'Verse ' + n + ' of the stub chapter.';

const _packCache = new Map();
function _readPack(onDisk) {
  if (_packCache.has(onDisk)) return _packCache.get(onDisk);
  if (!fs.existsSync(onDisk)) return null;
  const raw = fs.readFileSync(onDisk);
  const text = raw.length >= 2 && raw[0] === 0x1f && raw[1] === 0x8b
    ? zlib.gunzipSync(raw).toString('utf8')
    : raw.toString('utf8');
  const parsed = JSON.parse(text);
  _packCache.set(onDisk, parsed);
  return parsed;
}
function _fnv1a32(str) {
  const bytes = Buffer.from(String(str), 'utf8');
  let h = 0x811c9dc5;
  for (let i = 0; i < bytes.length; i += 1) {
    h ^= bytes[i];
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  return h >>> 0;
}
function _bucketName(key, buckets) {
  const width = Math.max(2, String(buckets - 1).length);
  return String(_fnv1a32(key) % buckets).padStart(width, '0');
}
function _clone(value) {
  return value === null || value === undefined ? value : JSON.parse(JSON.stringify(value));
}

function corpusFile(path, packedMode) {
  const chapter = /^([a-z0-9-]+)\/chapters\/([^/]+)\/(\d+)\.json$/.exec(path);
  if (chapter) return { book: chapter[2], chapter: Number(chapter[3]), verses: VERSES };
  const onDisk = pathlib.join(DATA, path);
  if (packedMode) {
    if (!fs.existsSync(onDisk)) return null;
    if (path.endsWith('.json.gz')) return { __rawBytes: fs.readFileSync(onDisk) };
    return JSON.parse(fs.readFileSync(onDisk, 'utf8'));
  }
  if (path === 'structure/catena/index.json' && fs.existsSync(onDisk)) {
    const parsed = JSON.parse(fs.readFileSync(onDisk, 'utf8'));
    delete parsed.chapter_packs;
    delete parsed.text_parts;
    return parsed;
  }
  if (path === 'structure/paragraphs/index.json' && fs.existsSync(onDisk)) {
    const parsed = JSON.parse(fs.readFileSync(onDisk, 'utf8'));
    delete parsed.pack_mode;
    delete parsed.pack_prefix;
    delete parsed.pack_suffix;
    return parsed;
  }
  if (fs.existsSync(onDisk)) return JSON.parse(fs.readFileSync(onDisk, 'utf8'));
  // Synthesize direct-mode files from packed DATA so direct-mode E1 scenarios stay runnable.
  const spineMatch = /^structure\/catena\/([0-9]+-[a-z0-9-]+)\/([0-9]+)\.json$/.exec(path);
  if (spineMatch) {
    return _clone(_readPack(pathlib.join(DATA,
      'structure/catena/chapters/' + spineMatch[1] + '/' + spineMatch[2] + '.json.gz')));
  }
  const textMatch = /^structure\/catena\/text\/([a-z0-9._-]+)\.json$/.exec(path);
  if (textMatch) {
    const id = textMatch[1];
    const packs = (_readPack(pathlib.join(DATA, 'structure/sources/index.json')) || {}).text_packs;
    const held = packs && _readPack(pathlib.join(DATA,
      packs.prefix + _bucketName(id, packs.buckets) + packs.suffix));
    if (held && Object.prototype.hasOwnProperty.call(held, id) && held[id].part) {
      return _clone(_readPack(pathlib.join(DATA, held[id].part))[id]);
    }
    return null;
  }
  const paraMatch = /^structure\/paragraphs\/([a-z0-9-]+)\/([0-9]+-[a-z0-9-]+\/[0-9]+)\.json$/.exec(path);
  if (paraMatch) {
    const pack = _readPack(pathlib.join(DATA, 'structure/paragraphs/' + paraMatch[1] + '.json.gz'));
    return pack && Object.prototype.hasOwnProperty.call(pack, paraMatch[2])
      ? _clone(pack[paraMatch[2]]) : null;
  }
  return null;
}

/* A scenario `patch` edits INSIDE a real corpus file — one field of one
 * source, one array — so a trace can ride real data with a projected
 * field, without replacing the whole record. */
function mergeInto(base, extra) {
  for (const key in extra) {
    const value = extra[key];
    if (base[key] && typeof base[key] === 'object'
        && value && typeof value === 'object' && !Array.isArray(value)) {
      mergeInto(base[key], value);
    } else {
      base[key] = value;
    }
  }
}

/* WHICH PASSAGE EACH LINE IS, taken from the page's own list. */
function watchList(window, page) {
  const real = window.CatenaList;
  window.CatenaList = (one) => (page.list = real(one));
}

const has = (node, name) => node.classList.contains(name);
const said = (node) => (node ? node.textContent : null);
const idOf = (link) => decodeURIComponent(String(link.href).replace('../sources/#passage=', ''));
const inOrder = (map, node) => node.children.map((one) => map(one));

/** The facts a definition list states, as { term: words }. */
function facts(list) {
  const out = {};
  let term = null;
  for (const one of list.children) {
    if (one.localName === 'dt') term = said(one); else out[term] = said(one);
  }
  return out;
}

/** One open passage as its reader has it. */
function openPassage(row) {
  const all = row.descendants();
  const of = (name) => all.filter((one) => has(one, name));
  const shown = (node) => !node.closest('[hidden]');
  return {
    place: said(of('passage-place')[0]),
    author: said(of('passage-running')[0]),
    standing: said(of('author-note')[0]),
    choices: of('version-choice').map((one) => said(one) + (one.getAttribute('aria-pressed') === 'true' ? '*' : '')),
    credits: of('version').map((one) => said(one.children[0])),
    texts: of('fragment-text').map(said),
    missing: of('missing').map(said),
    languages: of('fragment-text').map((one) => one.getAttribute('lang')),
    snippets: of('fragment-snippets').map(said),
    folds: all.filter((one) => one.localName === 'details' && shown(one)).map((one) => said(one.children[0])),
    places: of('passage-places').flatMap((one) => one.descendants().filter((a) => a.localName === 'a').map((a) => [said(a), a.href])),
    notes: of('fragment-notes').filter(shown).flatMap((one) => one.children.slice(1).map(said)),
    sources: of('source-version').map((one) => ({ language: said(one.children[0]), facts: facts(one.children[1]),
      link: one.children[2] ? one.children[2].href : null })),
    actions: of('passage-actions').flatMap((one) => one.children.filter(shown).map(said)),
    cite: of('passage-cite').filter(shown).map((one) => ({ status: said(one.children[0]), field: one.children[1].hidden ? null : one.children[1].value })),
    next: said(of('step-button')[0])
  };
}

function inspect(page, document, location, journals, history) {
  const reading = page.reading;
  /* THE WHOLE PAGE'S SIZE, which is a budget: taken before the next lines. */
  const size = document.documentElement.descendants().length;
  /* What is shut is written only when it is opened. Open and shut each such
   * section, so that its words are read here with the rest; it ends as it was. */
  for (const one of reading.descendants().filter((node) => has(node, 'tier-toggle'))) {
    const body = one.closest('.tier').children[1];
    if (!body.firstChild && /tier-(absence|blocked|lead)/.test(one.closest('.tier').className)) { one.click(); one.click(); }
  }
  const nodes = reading.descendants();
  const withClass = (name) => nodes.filter((one) => has(one, name));
  const first = (name) => withClass(name)[0] || null;
  const texts = (name) => withClass(name).map(said);
  const byId = (id) => document.getElementById(id);
  const labels = (id) => byId(id).descendants().filter((one) => one.localName === 'option').map(said);
  const facet = (row, name) => row.descendants().filter((one) => has(one, name)).map(said)[0] || null;
  const rows = withClass('passage-row');
  const known = page.list && first('commentary-column') && !first('waiting') && first('commentary-head') ? page.list.passages() : [];
  const sources = withClass('source-version');
  const fact = (term) => sources.map((one) => facts(one.children[1])[term]).filter((one) => one !== undefined);
  const partly = /^Partly public domain/;
  const section = (name) => {
    const node = first('tier-' + name);
    if (!node) return null;
    const body = node.children[1];
    return { count: said(node.descendants().find((one) => has(one, 'tier-count'))), open: !body.hidden, label: facet(node, 'tier-name'),
      note: said(body.children.find((one) => has(one, 'tier-note'))),
      passages: node.descendants().filter((one) => has(one, 'passage-row')).length,
      rows: body.descendants().filter((one) => one.localName === 'li').map((li) => ({
        author: facet(li, 'work-author'), work: facet(li, 'work-title'), year: facet(li, 'passage-year'), said: said(li),
        nodes: li.childNodes.filter((one) => one.nodeType !== 3 || said(one).trim()).map((one) => (one.nodeType === 3 ? '#text' : one.className)),
        reasons: li.descendants().filter((one) => has(one, 'entry-reason')).map(said) })) };
  };
  const absence = section('absence'), blocked = section('blocked'), lead = section('lead');
  const absent = absence ? absence.rows : [];
  return {
    hash: location.hash,
    title: document.title,
    mode: document.body.getAttribute('data-catena'),
    referenceText: said(byId('reference')),
    tallyText: said(first('commentary-tally')),
    commentaryTitle: said(first('commentary-title')),
    statusText: said(byId('reading-status')),
    bannerText: byId('banner').hidden ? null : said(byId('banner')),
    voice: byId('language-select').value,
    voiceLabels: labels('language-select'),
    selectValues: { book: byId('book-select').value, chapter: byId('chapter-select').value, bible: byId('bible-select').value },
    bookLabels: labels('book-select').slice(0, 3),
    bibleLabels: labels('bible-select'),
    bibleValues: byId('bible-select').options.map((one) => String(one.value === undefined ? '' : one.value)),
    stepButtons: [Boolean(byId('prev-button').disabled), Boolean(byId('next-button').disabled)],
    layout: reading.getAttribute('data-layout'),
    /* THE REFERENCE BOX. */
    reference: { value: byId('reference-input').value, open: !byId('reference-panel').hidden, message: said(byId('reference-message')),
      invalid: byId('reference-input').getAttribute('aria-invalid'), active: byId('reference-input').getAttribute('aria-activedescendant'),
      placeholder: byId('reference-input').getAttribute('placeholder'),
      options: byId('reference-options').children.map((one) => inOrder(said, one)) },
    viewOpen: !byId('view-panel').hidden,
    openAll: [said(byId('open-all')), said(byId('open-all-note'))],
    nodes: size,
    repeatedIds: document.documentElement.descendants().map((one) => one.id).filter((one, n, all) => one && all.indexOf(one) !== n),
    classes: [...new Set(nodes.map((one) => one.className).filter(Boolean))].sort(),
    dataStates: [...new Set(nodes.map((one) => one.getAttribute('data-state')).filter((one) => one !== null))].sort(),
    /* EVERY DOM LANGUAGE ATTRIBUTE UNDER THE READING REGION, as `class=value`,
     * so that an assertion names the sink and the value together. */
    langAttributes: nodes.filter((one) => one.hasAttribute('lang')).map((one) => (one.className || one.localName) + '=' + one.getAttribute('lang')),
    /* SCRIPTURE, verse by verse, in rendered order. */
    scriptureShown: Boolean(first('scripture-text')),
    partHeads: texts('part-head'),
    verseNumbers: texts('verse-num'),
    verseTexts: texts('verse'),
    verseLinks: withClass('verse-trigger').map((one) => ({ number: said(one), href: one.href, label: one.getAttribute('aria-label'),
      passages: one.getAttribute('data-passages'), tab: one.getAttribute('tabindex') })),
    versesChosen: withClass('verse-chosen').map((one) => one.getAttribute('data-verse')),
    /* WHERE THE PAGE LEADS: the chapters before and after, and the nearest with an author. */
    chapterLinks: ['step-back', 'step-on'].map((name) => (first(name) ? first(name).href : null)),
    nearest: withClass('elsewhere').flatMap((one) => one.children.map((a) => a.href)),
    /* The line at the top of the screen, and how far above it the line begins. */
    atTop: rows.filter((one) => one.getBoundingClientRect().bottom > 1).slice(0, 1).map((one) => [facet(one, 'passage-opening'), one.getBoundingClientRect().top])[0] || null,
    printBlocked: document.body.classList.contains('browser-print-blocked'),
    paragraphNote: said(first('paragraph-note')),
    projected: withClass('projected').length,
    paragraphs: withClass('passage-paragraph').length,
    notes: texts('column-note'),
    refusal: said(first('refusal')),
    refusalCount: withClass('refusal').length,
    notices: texts('notice'),
    failed: withClass('failed').map((one) => ({ column: one.closest('.commentary-column') ? 'commentary' : one.closest('.scripture-column') ? 'scripture' : 'page',
      said: said(one.children[0]), retry: Boolean(one.children[1]) })),
    failureText: withClass('failed').map((one) => said(one.children[0])).join(' ') || null,
    waiting: texts('waiting'),
    /* THE COMMENTARY: tiers, the works in them, and a line for each passage. */
    tiers: withClass('tier').filter((one) => ['tier-direct', 'tier-passing', 'tier-bookwide'].some((name) => has(one, name))).map((one) => ({
      id: one.className.split('tier-')[1], name: facet(one, 'tier-name'), count: facet(one, 'tier-count'),
      open: !one.children[1].hidden, rows: one.descendants().filter((row) => has(row, 'passage-row')).length })),
    works: withClass('writing').map((one) => [one, one.children.find((x) => has(x, 'work-head'))]).map(([one, head]) => ({ author: facet(head, 'work-writer') || facet(head, 'work-author'), work: facet(head, 'work-title'),
      date: facet(one, 'work-year'), printed: facet(one, 'work-printed'), count: facet(one, 'work-count'), languages: one.descendants().filter((x) => has(x, 'work-languages')).map(said),
      rows: one.descendants().filter((x) => has(x, 'passage-row')).length, more: facet(one, 'work-more') })),
    undatedHeads: texts('undated-head'),
    rows: rows.map((one) => ({ place: facet(one, 'passage-place'), opening: facet(one, 'passage-opening'), facts: facet(one, 'passage-facts'),
      who: facet(one, 'passage-who'), open: has(one, 'is-open'), relation: one.closest('.tier').className.split('tier-')[1] })),
    rowCount: rows.length,
    fragmentCount: known.length,
    /* EVERY RECORD THE LISTED PASSAGES STAND FOR, in the order of the list. */
    fragmentIds: Array.from(new Set(known.flatMap((one) => one.versions.map((v) => v.row))), (row) => row.id),
    listed: known.slice(0, 60).map((one) => ({ id: one.id, author: one.author, work: one.work, date: one.date, dateText: one.dateText, undated: one.undated,
      relation: one.relation, person: one.person, spans: one.spans, voices: one.versions.map((v) => [v.row.voice, v.row.language]) })),
    openPassages: rows.filter((one) => has(one, 'is-open')).slice(0, 12).map(openPassage),
    empty: said(first('nothing')),
    emptyActions: first('nothing') ? first('nothing').descendants().filter((one) => one.localName === 'button').map(said) : [],
    authorOptions: byId('author-select') ? labels('author-select') : [],
    authorChosen: byId('author-select') ? byId('author-select').value : null,
    /* WHAT IS NOT COMMENTARY HERE: each kind in its own shut section, a row
     * for each record. A row's text is what a screen reader announces and what
     * a copy takes, so two facts must not run together in it. */
    sections: Object.fromEntries([['absence', absence], ['blocked', blocked], ['lead', lead]].filter((one) => one[1])
      .map(([name, one]) => [name, { label: one.label, count: one.count, open: one.open, note: one.note, commentary: one.passages }])),
    blocked: blocked ? blocked.rows.map((one) => one.said) : [],
    leads: lead ? lead.rows.map((one) => one.said) : [],
    absenceSummary: absence ? absence.note.replace(/\.$/, '') : null,
    absenceAuthors: absent.map((one) => one.author || ''),
    absenceWorks: absent.map((one) => one.work || ''),
    absenceReasons: absent.flatMap((one) => one.reasons).filter((one) => !partly.test(one)),
    absencePartials: absent.flatMap((one) => one.reasons).filter((one) => partly.test(one)),
    absenceRowTexts: absent.map((one) => one.said),
    absenceRowNodes: absent.map((one) => one.nodes),
    /* EVERY LANGUAGE THE PAGE NAMES, wherever it names one. */
    languages: ['work-languages', 'passage-facts', 'version-choice', 'source-language'].flatMap(texts),
    /* WHAT THE OPEN PASSAGES SAY OF THEIR SOURCES. */
    fragmentTexts: texts('fragment-text'),
    credits: texts('version-credit'),
    fragmentNotes: withClass('fragment-notes').flatMap((one) => one.children.slice(1).map(said)),
    sourceLines: fact('Edition'),
    licences: fact('Licence'),
    attributions: fact('Attribution'),
    linkText: said(first('fragment-whole')),
    linkHref: first('fragment-whole') ? first('fragment-whole').href : null,
    openIds: withClass('fragment-whole').map(idOf),
    errorSections: withClass('catena-error').map((one) => {
      const inside = one.descendants(), anchor = inside.find((a) => a.localName === 'a');
      return { heading: said(one.children[0]), state: one.getAttribute('data-state'),
        details: inside.filter((a) => has(a, 'error-detail')).map(said), recoveryHref: anchor ? anchor.href : null };
    }),
    staticEntry: Boolean(first('static-entry')),
    /* THE SEARCH, as catena-search.js drew it. */
    search: withClass('search-form').length ? {
      asked: byId('commentary-search').value,
      groups: withClass('search-group').map((one) => said(one.children[0])),
      results: withClass('search-row').map((one) => ({ who: facet(one, 'search-who'), place: facet(one, 'passage-place'), words: facet(one, 'search-words'),
        href: one.children[0].href || null })),
      choices: withClass('search-field').map((one) => one.descendants().filter((x) => x.localName === 'option').map(said)),
      more: facet(reading, 'search-more'), notes: nodes.filter((one) => one.getAttribute('data-state')).map(said) } : null,
    doors: nodes.filter((one) => has(one, 'door-place')).map(said),
    // TERMINAL STATE: a region left claiming work in progress is a render that
    // threw and that nothing else here would show.
    busy: reading.getAttribute('aria-busy'),
    activeElement: document.activeElement === document.body ? 'body' : document.activeElement.id || document.activeElement.className || document.activeElement.localName,
    released: journals.released.count,
    statusWrites: journals.statusWrites.slice(),
    hashWrites: journals.hashWrites.slice(),
    replaced: journals.replaced.slice(),
    replacedStates: journals.replacedStates.slice(),
    historyState: journals.stateOf(history.state),
    historyLength: history.length,
    scrolls: journals.scrolls.slice(),
    copied: journals.copied.slice(),
    /* FILES OF THE PAGE'S OWN that were fetched after it had started. */
    late: journals.late.slice(),
    /* THE JOURNAL, OWNED: each request with its sequence and the step in force
     * when it was made. 'start' is the bootstrap, before any step ran. */
    requests: journals.requests.map((one) => ({ seq: one.seq, path: one.path, kind: one.kind, phase: one.phase, outcome: one.outcome })),
    fetched: journals.fetched.slice()
  };
}

/* Files the page asks for while it runs: a script runs and then says so, a
 * style sheet only says so, and one named in `without` fails. `without` may be
 * mended by a step, as a connection is. */
function loadLate(document, scenario, late, runFile) {
  const real = document.head.appendChild.bind(document.head);
  document.head.appendChild = (node) => {
    real(node);
    const file = node.src || node.href;
    late.push(file);
    setTimeout(() => {
      const lost = (scenario.without || []).some((piece) => file.includes(piece));
      if (!lost && node.src) runFile(file);
      node.dispatch(lost ? 'error' : 'load');
    }, 0);
    return node;
  };
}

/* HEIGHTS, for a scenario about the reader's place: each line of the list has
 * `size.line`, an open one ten times as much, and all else is as high as what
 * it holds. Returns what puts the plain measure back. */
function measure(window, reading, size) {
  const plain = Element.prototype.getBoundingClientRect;
  const height = (node) => (node.hidden ? 0 : has(node, 'passage-row') ? size.line * (has(node, 'is-open') ? 10 : 1)
    : node.children.reduce((sum, one) => sum + height(one), 0));
  Element.prototype.getBoundingClientRect = function () {
    if (!reading.contains(this) || this.closest('[hidden]')) return plain.call(this);
    let top = -window.scrollY;
    for (let at = this; at !== reading; at = at.parentNode) {
      for (const one of at.parentNode.children) { if (one === at) break; top += height(one); }
    }
    return { top, bottom: top + height(this), left: 0, right: 0, width: 0, height: height(this) };
  };
  return () => { Element.prototype.getBoundingClientRect = plain; };
}

/* An element that leaves the screen has no size: a browser tells whoever
 * watches it, and gives it no lines. */
function watchSizes() {
  const watched = new Map();
  global.ResizeObserver = class {
    constructor(act) { this.act = act; this.seen = []; }
    observe(node) { this.seen.push(node); watched.set(node, { act: this.act, on: true }); }
    disconnect() { for (const node of this.seen) watched.delete(node); this.seen = []; }
  };
  return () => {
    const changed = Array.from(watched).filter(([node, one]) => one.on !== node.isConnected);
    for (const [node, one] of changed) { one.on = node.isConnected; one.act([]); }
    return changed.length;
  };
}

async function settleRun(packed, page, fetched) {
  const turns = async () => {
    for (let round = 0; round < 6; round += 1) {
      for (let turn = 0; turn < 120; turn += 1) await Promise.resolve();
      await new Promise((accept) => setTimeout(accept, 0));
    }
  };
  await turns();
  if (!packed) return;
  const deadline = Date.now() + 5000;
  let quiet = 0, count = fetched.length;
  while (Date.now() < deadline && quiet < 2) {
    await new Promise((accept) => setTimeout(accept, 15));
    await turns();
    const waiting = page.reading.getAttribute('aria-busy') === 'true'
      || page.reading.descendants().some((one) => has(one, 'fragment-text') && said(one) === 'Loading…');
    quiet = waiting || fetched.length !== count ? 0 : quiet + 1;
    count = fetched.length;
  }
}

async function run(scenario) {
  const { document, scripts } = openPage(pathlib.join(BROWSER, 'catena/index.html'));
  const page = { reading: document.getElementById('reading'), list: null };
  let unmeasure = () => {};
  /* THE HISTORY, as a browser keeps it: entries with an address and a state,
   * and a place among them. A push writes a new entry; `replaceState` changes
   * the one that stands; Back and Forward move. Each is recorded apart, because
   * "the reader's own address is never rewritten" is a claim about which. */
  const entries = [{ hash: scenario.hash || '', state: null }];
  let place = 0;
  const hashWrites = [];
  const replaced = [];
  const replacedStates = [];
  const scrolls = [];
  const copied = [];
  const late = [];
  const resized = watchSizes();
  const hashOf = (url) => { const cut = String(url).indexOf('#'); return cut >= 0 ? String(url).slice(cut) : ''; };
  const stateOf = (state) => (state && typeof state.catena === 'number' && Object.keys(state).length === 1 ? 'numbered' : state === undefined ? null : state);
  const push = (hash, state) => { entries.length = place + 1; entries.push({ hash, state }); place += 1; };
  const location = {
    search: '',
    pathname: '/catena/',
    get href() { return 'https://example.test/catena/' + entries[place].hash; },
    get hash() { return entries[place].hash; },
    set hash(next) { push(String(next), null); hashWrites.push(String(next)); }
  };
  const window = {
    location: location,
    history: {
      get state() { return entries[place].state; },
      get length() { return entries.length; },
      pushState: (state, title, url) => {
        push(hashOf(url), state === undefined ? null : state);
        hashWrites.push(hashOf(url));
      },
      replaceState: (state, title, url) => {
        // The page numbers each entry it stands on, so that Back can find its
        // place. That is a stamp; an address is REPLACED only when it changes.
        const kept = hashOf(url) === entries[place].hash;
        entries[place] = { hash: hashOf(url), state: state === undefined ? null : state };
        if (kept) return;
        replaced.push(String(url));
        replacedStates.push(stateOf(state));
      }
    },
    listeners: Object.create(null),
    addEventListener: (type, handler) => {
      (window.listeners[type] = window.listeners[type] || []).push(handler);
    },
    innerHeight: 900,
    scrollY: 0,
    scrollTo: ({ top }) => { window.scrollY = top; scrolls.push(top); },
    scrollBy: ({ top }) => window.scrollTo({ top: window.scrollY + top }),
    requestAnimationFrame: (act) => setTimeout(act, 0),
    getSelection: () => ({ isCollapsed: true, toString: () => '' }),
    matchMedia: (query) => ({
      media: query,
      matches: scenario.narrow ? /max-width/.test(query) : /min-width/.test(query),
      addEventListener: () => {}
    })
  };
  const navigator = { clipboard: { writeText: async (said) => {
    if (scenario.noClipboard) throw new Error('refused');
    copied.push(said);
  } } };
  const moved = () => { for (const handler of window.listeners.hashchange || []) handler({}); };
  const overrides = scenario.files || {};
  const fetched = [];
  const settle = async () => { await settleRun(Boolean(scenario.packed || scenario.search), page, fetched); if (resized()) await settleRun(false, page, fetched); };
  /* THE OWNED JOURNAL. Beside the flat path list, each request records its
   * sequence and the step in force when it was made, so a test asserts WHOSE
   * request each one is rather than slicing counts. */
  const requests = [];
  const phase = { now: 'start' };

  /* Requests parked in flight: a scenario naming path fragments in `defer`
   * holds every matching response until a `release` step resolves it (or
   * rejects it as a transport failure) — real interleaving, not timing
   * luck. */
  const parked = new Map();
  const lost = new Set();
  /* How many parked requests have actually been let go. A test that
   * claims nothing stale survived must be able to show that something
   * late really happened. */
  const released = { count: 0 };

  /* V13: THE PROJECTION IDENTITIES EACH CONSUMER SAW, THE ROWS EACH
   * PROJECTION PRODUCED, AND THE PROJECTION EACH REQUEST BELONGS TO.
   * Declared here, above the transport, because `fetch` writes into
   * `owners` and the model wrappers below write into the other two. */
  const projectionIds = {};
  const projectionRows = [];
  const owners = {};
  /* V14: THE OBJECT EACH CONSUMER ACTUALLY RECEIVED.
   *
   * The V13 review refused V13's identity proof, and was exact about why:
   * the harness called `chapterProjection(file)` itself, beside the
   * consumer, and compared `.id` STRINGS. Two equal ids are two equal
   * strings. What a reviewer is owed is the reference that crossed the
   * consumer boundary, taken where it crossed it.
   *
   * `chapterWitness` is a bounded observation seam in the model: it hands
   * this recorder the exact object the consumer is about to read, and it
   * cannot change what the consumer gets. Identity is decided HERE, in the
   * same realm, by a `Map` keyed on the object — SameValueZero on an object
   * key IS `===`. The integers below are labels for that decision, not the
   * decision; two consumers sharing a label shared an object. */
  const identities = new Map();
  let identityNext = 0;
  const refOf = (object) => {
    if (object === null || typeof object !== 'object') return -1;
    if (!identities.has(object)) identities.set(object, ++identityNext);
    return identities.get(object);
  };
  const witnessLog = [];
  const consumerRefs = {};
  const authoritativeRefs = [];
  const projectionRowRefs = {};
  /* THE ASK THAT CAUSED THE REQUEST ABOUT TO BE MADE. `fragmentText(row)`
   * asks the model for the row's address and then reaches the transport in
   * the same synchronous turn, so the transport consumes the ask that caused
   * it rather than looking for a projected row whose path string matches.
   * A cache hit consumes nothing, which is why the next ask clears it. */
  let pendingAsk = null;
  const asks = [];
  /* V15: THE TRANSPORT OWNER, AND THE BODY APPLICATION.
   *
   * The V14 review found ownership recorded at the address decision and
   * nowhere afterwards, so the roster ended one step before the step that
   * writes the page. `transports` is what the page asked the model for when
   * it created a request — the owner object, the row inside it and the
   * address — and `applied` is what the page held when it wrote a body: the
   * row, the projection that row belongs to, and the content itself. Neither
   * is inferred from a path afterwards. */
  const transports = [];
  const applied = [];
  /* THE BODY A TEXT REQUEST WAS ANSWERED WITH, short enough to read in a
   * ledger and long enough to name a planted marker. */
  /* Taken by OWN DESCRIPTOR, for the same reason the model takes its
   * members that way. This is the journal's own reading of a served
   * document, and a journal that ran a planted accessor — or answered from
   * a planted prototype — would be reporting on itself. It is not a
   * consumer and it may not behave like one. */
  const bodyOf = (doc) => {
    if (!doc || typeof doc !== 'object') return '';
    const spot = Object.getOwnPropertyDescriptor(doc, 'text');
    const said = spot && Object.hasOwn(spot, 'value') ? spot.value : undefined;
    return typeof said === 'string' ? said.slice(0, 48) : '';
  };
  currentScenario = scenario.name;
  currentStep = 'start';

  global.window = window;
  global.document = document;
  global.location = location;
  /* WHAT KIND OF REQUEST IT WAS. V11: the packaged journal has to be
   * readable without the harness, so the type each address stands for is
   * recorded beside it rather than inferred from a prefix by whoever reads
   * the log. Derived from the address alone — no request may name its own
   * kind. */
  const kindOf = (path) =>
    path === 'bibles.json' ? 'editions'
      : path === 'structure/catena/index.json' ? 'catena-index'
        : path === 'structure/paragraphs/index.json' ? 'paragraph-index'
          : path.startsWith('structure/catena/text/') ? 'text'
            : path.startsWith('structure/catena/') ? 'spine'
              : path.startsWith('structure/paragraphs/') ? 'paragraphs'
                : 'scripture';
  global.fetch = async (url) => {
    const path = String(url).replace(/^\.\.\/browse\//, '');
    fetched.push(path);
    /* The journal entry is MUTABLE ON PURPOSE: `outcome` is the one field
     * that moves after the request is made, so a snapshot taken while a
     * request is parked says `held` and the same entry says `released`
     * once it is let go. That is what makes a genuinely-late proof
     * readable from the journal alone. */
    const record = { seq: requests.length, path: path, kind: kindOf(path),
                     phase: phase.now, outcome: 'completed' };
    requests.push(record);
    const has = Object.prototype.hasOwnProperty.call(overrides, path);
    /* V15: HOW MANY TIMES THIS PATH HAS BEEN ASKED, counting this one. Under
     * V14 the question could not arise: one path was one request whatever
     * asked, so one body per path was all a scenario could need. V15 lets two
     * owners ask one address, and a proof that B rendered B's own answer
     * needs A's answer and B's to be DIFFERENT DOCUMENTS at the same path.
     * `bodies` names the answers in order; the last repeats. */
    const turn = fetched.filter((one) => one === path).length - 1;
    const takes = (scenario.bodies || {})[path];
    const body = takes
      ? JSON.parse(JSON.stringify(takes[Math.min(turn, takes.length - 1)]))
      : has ? overrides[path] : corpusFile(path, Boolean(scenario.packed));
    const extra = (scenario.patch || {})[path];
    if (extra && body) mergeInto(body, extra);
    /* A SUCCESSFUL FETCH THAT ANSWERS JSON `null`, which `files` cannot
     * express: there a null body IS the 404, and the two are different facts
     * about the world. A 200 carrying `null` is a valid JSON document that
     * is not the record asked for, and it is the one the V5 review proved
     * threw past the request catch and left the page loading for ever. */
    const raw = scenario.raw || {};
    const rawly = Object.prototype.hasOwnProperty.call(raw, path);
    const served = body;
    // A fixture for a packed file is given as what the pack holds.
    const finished = has && served && path.endsWith('.gz') ? { __rawBytes: zlib.gzipSync(JSON.stringify(served)) } : served;
    /* V13: WHO OWNS THIS REQUEST. The page composes no text address of its
     * own, so a `structure/catena/text/…` request can only have come off a
     * projected row — and the row names which projection made it. A request
     * no projection's rows account for is recorded with an empty owner
     * rather than attributed to the nearest one. */
    const held = record.kind === 'text'
      ? projectionRows.filter((one) => one.paths.indexOf(path) !== -1)[0]
      : undefined;
    /* V14: THE ASK THAT CAUSED THIS REQUEST, consumed here. The V13 review
     * found ownership reconstructed by taking the FIRST projected row whose
     * path string matched, which is ambiguous the moment two rows carry one
     * path. The model records the row and its projection when the address is
     * resolved, and the transport takes that record rather than searching
     * for one. The path match survives only as the parent's answer, where
     * there is no ask to consume. */
    const caused = record.kind === 'text' ? pendingAsk : null;
    if (record.kind === 'text') pendingAsk = null;
    owners[record.seq] = {
      // THE ROUTE AS IT STOOD WHEN THE REQUEST WAS MADE, not as it stands
      // when the journal is read. A prewarmed body is fetched under chapter
      // one and read under chapter two, and a journal that stamped both with
      // the later hash would say the earlier request was made somewhere it
      // was not.
      route: location.hash,
      projection: caused ? caused.id : (held ? held.id : ''),
      // V14: the owner as an OBJECT, not as a matched string. -1 where the
      // model exposed no ask, which is the parent.
      owner: caused ? caused.row : -1,
      ownerProjection: caused ? caused.projection : -1,
      ownerPath: caused ? caused.path : '',
      byPath: held ? held.id : '',
      body: held || record.kind === 'text'
        ? bodyOf(rawly ? raw[path] : served) : ''
    };
    const answering = async () => finished;
    /* The shared loader reads a body as TEXT and parses it itself
     * (`browser-core.js` `loadJSON`, the KI-049 thenable refusal), so each
     * answer is also offered as the JSON a server would send; `json` stays
     * for anything that still asks for it. */
    const response = rawly
      ? { ok: true, status: 200, json: async () => raw[path],
          text: async () => JSON.stringify(raw[path]) }
      : (served === null || served === undefined)
        ? { ok: false, status: 404, json: async () => null, text: async () => 'null' }
        : (finished && finished.__rawBytes)
          ? { ok: true, status: 200,
              arrayBuffer: async () => finished.__rawBytes.buffer.slice(
                finished.__rawBytes.byteOffset,
                finished.__rawBytes.byteOffset + finished.__rawBytes.byteLength),
              text: async () => zlib.gunzipSync(finished.__rawBytes).toString('utf8') }
          : { ok: true, status: 200, json: answering,
              text: async () => JSON.stringify(finished) };
    /* V15: WHICH ASK OF THIS PATH IS HELD. `defer` parks every request whose
     * path carries the piece, which is the whole of the V14 axis. `deferTurn`
     * parks only the listed asks of it, so A's request may be held while B's
     * request for the same address goes through — the sequence the V14 review
     * required and V14 could not construct, because there was no second
     * request to let through. */
    const turning = scenario.deferTurn || {};
    const named = Object.keys(turning).filter((piece) => path.includes(piece))[0];
    const park = named !== undefined
      ? turning[named].indexOf(turn) !== -1
      : (scenario.defer || []).some((piece) => path.includes(piece));
    /* A LOST CONNECTION STAYS LOST while the page asks again of its own
     * accord: the shared loader retries a dropped request once, and only then
     * tells the page. */
    if (lost.has(path)) {
      record.outcome = 'failed';
      throw new Error('the network failed');
    }
    if (park) {
      record.outcome = 'held';
      return new Promise((resolve, reject) => {
        if (!parked.has(path)) parked.set(path, []);
        parked.get(path).push({
          resolve: () => { record.outcome = 'released'; resolve(response); },
          reject: (error) => { record.outcome = 'failed'; reject(error); }
        });
      });
    }
    return response;
  };

  const wanted = scripts.filter((src) => !(scenario.without || []).some((piece) => src.includes(piece)))
    .concat(scenario.scripts || []);
  /* The page waits before it asks again for a dropped file. Its waits keep
   * their order here and lose their length, so a replay sees what follows. */
  const unhurried = (act, delay, ...given) => setTimeout(act, 0, ...given);
  const runFile = (file) => {
    const source = fs.readFileSync(pathlib.join(BROWSER, 'catena', file), 'utf8');
    new Function('window', 'self', 'document', 'fetch', 'location', 'navigator', 'setTimeout', source)(
      window, window, document, global.fetch, location, navigator, unhurried);
    if (file.endsWith('catena-list.js')) watchList(window, page);
  };
  loadLate(document, scenario, late, runFile);
  wanted.forEach(runFile);
  /* V13: WHICH PROJECTION EACH CONSUMER READ, AND WHICH ONE OWNS EACH
   * REQUEST.
   *
   * The V12 review asked for two things this records. §6: prove that ONE
   * normalized projection identity is what readability, the tally, the
   * rendering, the request/cache/body and the ownership line each used —
   * "not only equal values". §13: ship the ownership rows so a reviewer can
   * check the claim without rerunning the harness.
   *
   * Every model entry point that takes a chapter is asked, before it
   * answers, which projection that chapter resolves to. `chapterProjection`
   * is itself the memoized lookup, so ASKING costs nothing: it returns the
   * projection already made and advances no pass. The ids each consumer saw
   * are kept as a set per consumer, so "one identity, everywhere" is a
   * comparison of lists and not of values.
   *
   * `owners` binds a request to a projection through the row that carried
   * its address: the page composes no text address of its own, so the only
   * thing that can name `structure/catena/text/…` is a row, and the row came
   * from exactly one projection. */
  /* THE PARENT HAS NO PROJECTION TO ASK ABOUT, and this file is replayed
   * against the uncorrected parent as evidence. So every hook below degrades
   * to a recorded absence rather than throwing: at the parent the ids are ''
   * and the census is 0, which is a fact about the parent and reads as one,
   * and every behavioural scenario still runs and still differs. */
  {
    const model = window.CatenaModel;
    const asked = (file) => (typeof model.chapterProjection === 'function'
      ? model.chapterProjection(file).id : '');
    const note = (who, file) => {
      const id = asked(file);
      if (!projectionIds[who]) projectionIds[who] = [];
      if (!projectionIds[who].includes(id)) projectionIds[who].push(id);
      return id;
    };
    const watch = (who, name, at) => {
      const real = model[name];
      if (typeof real !== 'function') return;
      model[name] = function () {
        note(who, arguments[at || 0]);
        return real.apply(this, arguments);
      };
    };
    watch('readability', 'spineUnreadable');
    watch('voices', 'chapterVoices');
    watch('blocked', 'chapterBlocked');
    watch('leads', 'chapterLeads');
    watch('withdrawn', 'chapterReplacement');
    watch('refusal', 'refusalNote');
    watch('absences', 'absenceRows', 1);
    const projected = model.chapterFragments;
    model.chapterFragments = function (file) {
      const id = note('rows', file);
      const made = projected.apply(this, arguments);
      const paths = made.map((row) => row.text_path).filter(Boolean);
      const held = projectionRows.filter((one) => one.id === id)[0];
      if (held) held.paths = paths;
      else projectionRows.push({ id: id, paths: paths });
      return made;
    };
  }
  /* V14: THE WITNESS. Installed on the production seam, never around it.
   *
   * The recorder is handed the projection each consumer is about to read,
   * at the moment the consumer reads it, and — for the request consumer —
   * the row whose address is being resolved. Nothing here recomputes a
   * projection: `rowProjection` is a `WeakMap` lookup on the row itself, so
   * asking it advances no pass and normalizes nothing.
   *
   * At the parent there is no `chapterWitness`, so every V14 identity
   * journal is empty there. That is the parent's answer to the review's
   * first finding and it reads as one: the parent cannot show which object
   * any consumer received, because it offers no way to look. */
  if (typeof window.CatenaModel.chapterWitness === 'function') {
    const model = window.CatenaModel;
    model.chapterWitness((consumer, projection, detail) => {
      const ref = refOf(projection);
      if (consumer === 'normalize') {
        if (authoritativeRefs.indexOf(ref) === -1) {
          authoritativeRefs.push(ref);
          projectionRowRefs[ref] = (projection.rows || []).map(refOf);
        }
      }
      if (!consumerRefs[consumer]) consumerRefs[consumer] = [];
      if (consumerRefs[consumer].indexOf(ref) === -1) {
        consumerRefs[consumer].push(ref);
      }
      const entry = { consumer: consumer, projection: ref, step: phase.now };
      if (consumer === 'request') {
        entry.row = refOf(detail);
        entry.path = detail && typeof detail === 'object'
          ? String(detail.text_path || '') : '';
        entry.owned = refOf(model.rowProjection(detail));
        entry.id = projection.id;
        asks.push(entry);
        pendingAsk = { row: entry.row, projection: entry.projection,
                       id: entry.id, path: entry.path };
      }
      if (consumer === 'transport') {
        entry.owner = refOf(detail);
        entry.row = refOf(detail && detail.row);
        entry.held = refOf(detail && detail.projection);
        entry.path = detail ? String(detail.path || '') : '';
        entry.owned = refOf(model.rowProjection(detail && detail.row));
        entry.id = projection.id;
        transports.push(entry);
      }
      if (consumer === 'body') {
        const wrote = detail && detail.row;
        entry.row = refOf(wrote);
        entry.owned = refOf(model.rowProjection(wrote));
        entry.path = wrote && typeof wrote === 'object'
          ? String(wrote.text_path || '') : '';
        entry.id = projection.id;
        entry.body = bodyOf(detail && detail.content);
        entry.frozen = Boolean(detail && detail.content
          && typeof detail.content === 'object'
          && Object.isFrozen(detail.content));
        /* V16 §D: EVERYTHING THE APPLICATION BOUND, as objects. V15's body
         * detail was `{row, content}` and nothing else, so the sink could
         * be tied to a row and to no transport, no owner and no address —
         * which is precisely how an actual B row came to authorize A's
         * answer. The owner, the projection the owner holds, the address it
         * asked, the finalized value's own identity, whether the completion
         * was a failure and whether the write was confirmed are each taken
         * HERE, at the recording, and each is a label — so `===` is what
         * the assertions downstream are really asking.
         *
         * At the parent these fields are absent from the detail and read
         * as `-1` / `false`, which is the parent's own answer: it recorded
         * an application it could not tie to an owner or to a write. */
        entry.owner = refOf(detail && detail.owner);
        entry.ownerProjection = refOf(detail && detail.projection);
        entry.ownerPath = detail && detail.path !== undefined
          ? String(detail.path || '') : '';
        entry.content = refOf(detail && detail.content);
        entry.failed = Boolean(detail && detail.failed);
        entry.wrote = Boolean(detail && detail.wrote === true);
        const held = detail && detail.content;
        const object = held !== null && typeof held === 'object';
        entry.contentKeys = object ? Object.keys(held) : [];
        entry.contentPrototype = !object ? '-'
          : Object.getPrototypeOf(held) === null ? 'null'
            : Object.getPrototypeOf(held) === Object.prototype
              ? 'Object' : 'other';
        entry.contentScalars = object && entry.contentKeys.every(
          (name) => typeof held[name] === 'string'
            || typeof held[name] === 'boolean');
        /* V16 §C: THE VALUES THEMSELVES, taken by OWN DESCRIPTOR for the
         * same reason `bodyOf` is. Without them the sealed record could be
         * asserted to have the right SHAPE while carrying members no file
         * stated — which is exactly the defect a polluted `Object.prototype`
         * produces in a value built from an ordinary literal, and it is
         * invisible to a key list. */
        entry.contentValues = {};
        for (const name of entry.contentKeys) {
          const spot = Object.getOwnPropertyDescriptor(held, name);
          entry.contentValues[name] =
            spot && Object.hasOwn(spot, 'value') ? spot.value : null;
        }
        applied.push(entry);
      }
      witnessLog.push(entry);
    });
  }
  /* THE OWNERSHIP JOURNAL, derived from the request journal so its outcomes
   * move with it. A journalled request IS a cache miss: the page's cache
   * answers before `fetch` is reached, so a body that is shown with no row
   * here is the hit, and that absence is the claim a test asserts. */
  const ownershipNow = () => requests.map((one) => ({
    seq: one.seq,
    scenario: scenario.name,
    route: (owners[one.seq] || {}).route || '',
    projection: (owners[one.seq] || {}).projection || '',
    // V14: the owning ROW and its projection, as object labels, beside the
    // projection id the path match used to be the only source of.
    owner: (owners[one.seq] || {}).owner === undefined
      ? -1 : owners[one.seq].owner,
    ownerProjection: (owners[one.seq] || {}).ownerProjection === undefined
      ? -1 : owners[one.seq].ownerProjection,
    ownerPath: (owners[one.seq] || {}).ownerPath || '',
    byPath: (owners[one.seq] || {}).byPath || '',
    path: one.path,
    kind: one.kind,
    step: one.phase,
    outcome: one.outcome,
    cache: 'miss',
    body: (owners[one.seq] || {}).body || ''
  }));
  /* ONE SNAPSHOT, TAKEN THE SAME WAY EVERYWHERE. V13: the bootstrap
   * snapshot was taken by a second call that carried none of the ownership
   * axes, so a dump that asked for them found a hole in the first snapshot
   * of every scenario. There is one taker now, and everything it takes
   * carries the same fields. */
  const take = () => {
    const taken = inspect(page, document, location, { fetched, hashWrites, replaced, statusWrites, released, requests, replacedStates, scrolls, copied, late, stateOf }, window.history);
    taken.ownership = ownershipNow();
    taken.projectionIds = JSON.parse(JSON.stringify(projectionIds));
    taken.projectionPasses = (typeof window.CatenaModel.chapterPasses === 'function' ? window.CatenaModel.chapterPasses() : 0);
    taken.consumerRefs = JSON.parse(JSON.stringify(consumerRefs));
    taken.authoritativeRefs = authoritativeRefs.slice();
    taken.projectionRowRefs = JSON.parse(JSON.stringify(projectionRowRefs));
    taken.witness = JSON.parse(JSON.stringify(witnessLog));
    taken.asks = JSON.parse(JSON.stringify(asks));
    taken.transports = JSON.parse(JSON.stringify(transports));
    taken.applied = JSON.parse(JSON.stringify(applied));
    taken.escaped = escaped.filter((one) => one.scenario === scenario.name)
      .map((one) => ({ step: one.step, said: one.said }));
    return taken;
  };
  // Every spoken line, in order — the single announcement channel, so
  // duplicate or missing announcements are visible, not just the last one.
  // `fail` speaks through its own internal reference to statusLine, so it
  // is recorded at its own seam.
  const statusWrites = [];
  const realStatus = window.Triptych.statusLine;
  window.Triptych.statusLine = (text) => {
    statusWrites.push(String(text));
    realStatus(text);
  };
  const realFail = window.Triptych.fail;
  window.Triptych.fail = (text, target) => {
    statusWrites.push(String(text));
    realFail(text, target);
  };
  await settle();

  const snapshots = {};
  snapshots.start = take();

  for (const step of scenario.steps || []) {
    // The step's label is in force BEFORE it runs, so every request it
    // causes is journalled under the step that owns it.
    phase.now = step.label || step.do;
    currentStep = phase.now;
    const inside = (name) => page.reading.descendants().filter((one) => has(one, name));
    const byId = (id) => document.getElementById(id);
    const choose = (id, value) => {
      const select = byId(id);
      select.focus();
      select.value = value;
      select.dispatch('change');
    };
    const named = (nodes, label) => nodes.find((one) => said(one) === label || one.getAttribute('aria-label') === label);
    if (step.do === 'hash') {
      // A typed address, or a link followed by the browser: a new entry with no
      // state of ours, and a hashchange event. Not a write of the page's.
      push(step.value, null);
      moved();
    } else if (step.do === 'back' || step.do === 'forward') {
      place = Math.max(0, Math.min(entries.length - 1, place + (step.do === 'back' ? -1 : 1)));
      moved();
    } else if (step.do === 'echo') {
      // The browser's DELAYED event for a move that has already been handled.
      moved();
    } else if (step.do === 'recoverByLink') {
      // Keyboard recovery: the reader is ON the recovery link when following it.
      const anchor = inside('error-recovery').flatMap((one) => one.descendants()).find((one) => one.localName === 'a');
      if (anchor) { anchor.focus(); push(anchor.href, null); moved(); }
    } else if (step.do === 'selectVoice') choose('language-select', step.value);
    else if (step.do === 'selectChapter') choose('chapter-select', step.value);
    else if (step.do === 'selectBook') choose('book-select', step.value);
    else if (step.do === 'selectBible') choose('bible-select', step.value);
    else if (step.do === 'selectAuthor') choose('author-select', step.value);
    else if (step.do === 'arrange') {
      for (const one of document.querySelectorAll('#view-panel input')) if (one.name === step.name) one.checked = one.value === step.value;
      document.querySelectorAll('#view-panel input').find((one) => one.name === step.name && one.checked).dispatch('change');
    } else if (step.do === 'type' || step.do === 'refer') {
      const input = byId('reference-input');
      input.focus();
      input.value = step.value;
      input.dispatch('input');
      if (step.do === 'refer') byId('reference-form').dispatch('submit');
    } else if (step.do === 'key') {
      document.activeElement.dispatch('keydown', { key: step.key });
    } else if (step.do === 'pick') byId('reference-options').children[step.index || 0].click();
    else if (step.do === 'press') {
      // A button of the page by its id, its words or its spoken name.
      const buttons = document.documentElement.descendants().filter((one) => one.localName === 'button' && !one.closest('[hidden]'));
      const node = byId(step.id) || named(step.last ? buttons.reverse() : buttons, step.label_of);
      if (!node) throw new Error('no button ' + (step.id || step.label_of));
      node.focus();
      node.click();
    } else if (step.do === 'verse') {
      const link = inside('verse-trigger').find((one) => said(one) === step.value);
      link.focus();
      link.dispatch('click', { button: 0 });
    } else if (step.do === 'follow') {
      // A link of the page, by its place among those of one class.
      const link = inside(step.link)[step.index || 0];
      link.focus();
      push(link.href, null);
      moved();
    } else if (step.do === 'choose') {
      const select = document.querySelectorAll('select').find((one) => one.name === step.name);
      select.focus();
      select.value = step.value;
      select.dispatch('change');
    } else if (step.do === 'scroll') window.scrollY = step.to;
    else if (step.do === 'measure') { unmeasure(); unmeasure = measure(window, page.reading, step); }
    else if (step.do === 'print') for (const act of window.listeners.beforeprint) act();
    else if (step.do === 'mend') scenario.without = [];
    else if (step.do === 'openTier') {
      for (const one of inside('tier-toggle')) if (!step.tier || one.closest('.tier-' + step.tier)) one.click();
    } else if (step.do === 'release') {
      // Let a parked request finish — successfully, or as the transport
      // failure the reader's network really produces.
      for (const [path, waiting] of Array.from(parked)) {
        if (!path.includes(step.path)) continue;
        parked.delete(path);
        if (step.outcome === 'fail') lost.add(path);
        for (const one of waiting) {
          released.count += 1;
          if (step.outcome === 'fail') one.reject(new Error('the network failed'));
          else one.resolve();
        }
      }
    } else if (step.do === 'openFragmentOf') {
      const passage = page.list.passages().filter((one) => (step.id ? one.versions.some((v) => v.row.id === step.id) : one.author === step.author))[step.index || 0];
      if (!passage) throw new Error('no passage of ' + (step.id || step.author));
      page.list.open(passage);
    } else if (step.do === 'openFirstFragment') {
      const toggle = inside('passage-toggle')[0];
      if (toggle) toggle.click();
    } else if (step.do === 'openEveryFragment') {
      // Every passage, and every version of it: the complete set of requests
      // the chapter can cause.
      for (const passage of page.list.everything()) page.list.open(passage, { quiet: true });
      await settle();
      const texts = page.reading.descendants().filter((one) => has(one, 'version-choice'));
      for (const one of texts) if (one.getAttribute('aria-pressed') !== 'true') { one.click(); await settle(); }
    } else throw new Error('no step ' + step.do);
    await settle();
    lost.clear();
    /* V13: the ownership journal and the projection census travel WITH the
     * snapshot, so a step's sinks and the projection that owns them are read
     * together rather than joined by hand afterwards. */
    snapshots[step.label || step.do] = take();
  }

  const report = take();
  unmeasure();
  report.snapshots = snapshots;
  report.ownership = ownershipNow();
  report.projectionIds = projectionIds;
  report.projectionPasses = (typeof window.CatenaModel.chapterPasses === 'function' ? window.CatenaModel.chapterPasses() : 0);
  return report;
}

(async () => {
  for await (const name of require('node:readline').createInterface({ input: process.stdin })) {
    let report;
    try {
      report = await run(PLAN.find((one) => one.name === name));
    } catch (error) {
      report = { error: String((error && error.stack) || error) };
    }
    process.stdout.write(JSON.stringify(report) + '\n');
  }
})();
