/* Catena Omnia: a chapter of Scripture beside everything here written on it.
 *
 * The address is the state. Every choice writes it, every arrival reads it, and
 * only what changed is drawn again: a new Bible redraws Scripture, a verse
 * redraws the commentary. Scripture and commentary load and fail separately.
 *
 * Loaded before this: catena-reference (typed references), catena-model (the
 * data contract, shared with the terminal reader), catena-passages (rows into
 * passages), catena-store (fetching), catena-scripture, catena-passage and
 * catena-list (what is drawn). catena-search answers words that are not a
 * reference, and is loaded when a reader first searches. */

'use strict';

(function () {
  const T = window.Triptych;
  const M = window.CatenaModel;
  const P = window.CatenaPassages;
  const R = window.CatenaReference;
  const $ = (id) => document.getElementById(id);
  M.useLanguageNames(T.languageName);

  const reading = $('reading'), reference = $('reference'), banner = $('banner'), bar = $('workspace-bar');
  const bookSelect = $('book-select'), chapterSelect = $('chapter-select');
  const bibleSelect = $('bible-select'), voiceSelect = $('language-select');
  const steps = [[$('prev-button'), -1], [$('next-button'), 1], [$('pane-prev'), -1], [$('pane-next'), 1]];
  const paneBar = $('pane-bar'), paneScripture = $('pane-scripture'), paneCommentary = $('pane-commentary');
  const input = $('reference-input'), message = $('reference-message'), optionList = $('reference-options');
  const viewButton = $('view-button'), editions = $('edition-controls');

  const PLAIN = { order: 'work', layout: 'split' };
  const KEYS = ['book', 'chapter', 'bible', 'voice', 'verses', 'at', 'only', 'order', 'layout'];
  const state = { book: '', chapter: 0, bible: '', voice: '', verses: '', at: '', only: '', order: 'work', layout: 'split' };

  const store = window.CatenaStore();
  const page = { state, store, prefer: '' };
  const scripture = page.scripture = window.CatenaScripture(page);
  const list = page.list = window.CatenaList(page);

  const names = new Map(), places = new Map();
  let shown = null, mode = '', entry = 0, printing = null, printHost = null, turn = 0;

  const breathe = () => new Promise((done) => setTimeout(done));
  const media = (query) => typeof window.matchMedia === 'function' && window.matchMedia(query).matches;
  const isNarrow = () => media('(max-width: 59.9375rem)');

  function button(label, className, act) {
    const node = T.el('button', className, label);
    node.type = 'button';
    node.addEventListener('click', act);
    return node;
  }

  /* --------------------------------------------------------- the address */

  function pairs(change) {
    const next = Object.assign({}, state, change);
    return KEYS.map((key) => [key, next[key] === PLAIN[key] ? '' : String(next[key] || '')]);
  }

  page.address = (change) => '#' + pairs(change).filter((pair) => pair[1])
    .map(([key, value]) => key + '=' + encodeURIComponent(value).replace(/%3A/g, ':')).join('&');

  /** Links to elsewhere carry the reader's choices, so each is written again when a choice changes. */
  const leads = new WeakMap();
  page.lead = function (link, change) {
    leads.set(link, change);
    link.href = page.address(change);
  };
  function readdress() {
    for (const link of reading.querySelectorAll('a')) if (leads.has(link)) link.href = page.address(leads.get(link));
  }

  page.link = (change) => window.location.href.replace(/#.*$/, '') + page.address(Object.assign({ order: 'work', layout: 'split' }, change));

  /** Each history entry has a number, so that Back can return to its place. */
  function write(replace, as) {
    const next = as || page.address();
    if (window.location.hash === next && entry && (window.history.state || {}).catena === entry) return;
    if (!replace || !entry) entry = Date.now() + Math.random();
    window.history[replace ? 'replaceState' : 'pushState']({ catena: entry }, '', next);
  }

  /** A full address keeps the order and spelling its reader gave it. */
  function saysAll(raw) {
    const given = new URLSearchParams(raw.slice(1));
    return pairs({}).every(([key, value]) => (key === 'chapter' ? String(Number(given.get(key))) : given.get(key) || '') === value);
  }

  /** What stands at the top of the screen. A height in pixels is kept as well, for a page that has neither. */
  function standing() {
    const edge = page.barHeight();
    const from = [() => list.at(edge), () => scripture.at(edge)];
    if (isNarrow()) from.reverse();
    return from[0]() || from[1]();
  }

  function leave() {
    turn += 1;
    if (mode === 'start') places.set(0, { y: window.scrollY || 0 });
    if (mode === 'search' && entry) places.set(entry, { y: window.scrollY || 0, focus: results.contains(document.activeElement) ? document.activeElement : null });
    if (!shown || !entry) return;
    places.set(entry, { y: window.scrollY || 0, top: standing(), column: shown.scripture.scrollTop || 0,
      open: list.openRows().map((row) => row.passage.id).concat(shown.kept || []) });
  }

  /** Make a choice: write it down, then draw what it changes. */
  page.go = function (change, { replace = false } = {}) {
    const next = Object.assign({}, state, change);
    if (next.book !== state.book || next.chapter !== state.chapter) {
      if (!('verses' in change)) next.verses = '';
      if (!('at' in change)) next.at = '';
    }
    if (!replace) leave();
    say('');
    return show(next, { replace });
  };

  function show(next, { replace = false, back = null, arrival = '' } = {}) {
    const before = shown && Object.assign({}, state);
    Object.assign(state, next);
    write(replace || Boolean(arrival), arrival && saysAll(arrival) ? arrival : '');
    controls();
    if (!before || before.book !== state.book || before.chapter !== state.chapter) return openChapter(back);
    title();
    const redraw = ['verses', 'voice', 'only', 'order'].some((key) => before[key] !== state[key]);
    if (before.bible !== state.bible) drawScripture(T.beginRender());
    else if (redraw) scripture.choose();
    if (redraw) drawCommentary(back ? back.open : null);
    readdress();
    if (state.at && before.at !== state.at) openAt();
    if (back) settle(back);
    return before.verses === state.verses ? Promise.resolve() : refuted();
  }

  /** True when the chapter has no such verses: a fault in the address, and said as one. */
  async function refuted() {
    const at = shown, { book, chapter, verses } = state;
    const problem = verses ? await store.verseProblem(book, chapter, verses) : null;
    // A check that could not be made is not a fault in the address.
    if (!problem || /could not be/.test(problem.note) || at !== shown || verses !== state.verses) return false;
    state.verses = '';
    invalid([problem]);
    return true;
  }

  /* --------------------------------------------------------- the chapter */

  function title() {
    const said = P.placeName(store.book(state.book), state.chapter, state.verses);
    reference.textContent = said;
    document.title = said + ' · Catena Omnia';
    return said;
  }

  function setMode(next) {
    if (next !== 'search' && finder && !kept) finder.cancel();
    mode = next;
    document.body.setAttribute('data-catena', next);
    paneBar.hidden = next !== 'chapter';
    viewButton.disabled = next !== 'chapter';
    if (next !== 'chapter') { shown = null; openAllNote(); if (printing) printing.invalidate(); }
  }

  function region(className, label) {
    const node = T.el('div', className);
    node.setAttribute('role', 'region');
    node.setAttribute('aria-label', label);
    return node;
  }

  const waiting = (column, what) => { T.clear(column); column.appendChild(T.el('p', 'waiting', 'Loading the ' + what + '…')); };

  async function openChapter(back) {
    const token = T.beginRender();
    const keepFocus = reading.contains(document.activeElement);
    const top = reading.getBoundingClientRect().top;
    closeOverlay();
    setMode('chapter');
    title();
    T.clear(reading);
    shown = { scripture: region('scripture-column', 'Scripture'), commentary: region('commentary-column', 'Commentary'),
      read: null, file: undefined, failed: {} };
    reading.appendChild(shown.scripture);
    reading.appendChild(shown.commentary);
    reading.appendChild(chapterSteps());
    waiting(shown.scripture, 'Scripture');
    waiting(shown.commentary, 'commentary');
    scripture.reset();
    if (keepFocus) reading.focus({ preventScroll: true });
    if (!back && top < 0 && !state.at && !state.verses) page.scrollTo(reading);
    layout();
    printing.invalidate();
    reading.setAttribute('aria-busy', 'true');

    const mine = shown, checked = refuted();
    const drawn = [drawScripture(token), loadCommentary(back)];
    if (await checked) return;
    await Promise.all(drawn);
    if (mine !== shown) return;
    reading.setAttribute('aria-busy', 'false');
    if (back) settle(back);
    else if (state.at) await openAt();
    else if (state.verses) { if (isNarrow()) toCommentary(); else scripture.show(M.parseVerses(state.verses).first); }
    announce();
  }

  function announce() {
    if (!shown || reading.getAttribute('aria-busy') === 'true') return;
    T.statusLine(reference.textContent + '. ' + (shown.failed.commentary ? 'The commentary did not load.'
      : list.shown ? P.many(list.shown, 'passage') + ' of commentary.' : list.silence) +
      (shown.failed.scripture ? ' The Scripture did not load.' : ''));
  }

  /** Put the reader back where that history entry was left. */
  function settle(back) {
    if (!shown) return;
    const at = shown;
    const move = () => {
      if (at !== shown) return;
      at.scripture.scrollTop = back.column;
      const node = back.top && (back.top.id ? list.line(back.top.id) : (scripture.nodes.get(back.top.verse) || [])[0]);
      if (node) window.scrollBy({ top: node.getBoundingClientRect().top - back.top.from, behavior: 'instant' });
      else window.scrollTo({ top: back.y, behavior: 'instant' });
    };
    move();
    // Once more when what is now in sight has its real height.
    if (typeof window.requestAnimationFrame === 'function') window.requestAnimationFrame(() => { move(); window.requestAnimationFrame(move); });
  }

  function failed(column, said, retry) {
    T.clear(column);
    const box = T.el('div', 'failed');
    box.setAttribute('data-state', 'error');
    box.appendChild(T.el('p', null, said));
    if (retry) box.appendChild(button('Try again', 'text-button', retry));
    column.appendChild(box);
  }

  function neighbour(delta) {
    const books = store.canon.books;
    const at = books.findIndex((one) => one.token === state.book);
    if (at < 0) return null;
    const chapter = state.chapter + delta;
    if (chapter >= 1 && chapter <= books[at].chapters) return { book: books[at], chapter };
    const book = books[at + delta];
    return book ? { book, chapter: delta > 0 ? 1 : book.chapters } : null;
  }

  function step(delta) {
    const to = mode === 'chapter' && neighbour(delta);
    return to ? page.go({ book: to.book.token, chapter: to.chapter }) : null;
  }

  function chapterSteps() {
    const nav = T.el('nav', 'chapter-steps');
    nav.setAttribute('aria-label', 'Previous and next chapter');
    for (const delta of [-1, 1]) {
      const to = neighbour(delta);
      if (!to) continue;
      const link = T.el('a', delta < 0 ? 'step-back' : 'step-on');
      page.lead(link, { book: to.book.token, chapter: to.chapter, verses: '', at: '' });
      link.appendChild(T.el('span', 'step-kind', delta < 0 ? 'Previous chapter' : 'Next chapter'));
      link.appendChild(T.el('span', 'step-name', P.chapterName(to.book, to.chapter)));
      nav.appendChild(link);
    }
    return nav;
  }

  /* ----------------------------------------------------------- Scripture */

  /** A reason a reader can use, or '' when the only thing to say is "try again". */
  function plainProblem(problem, bible, place) {
    if (/has no fragment for/.test(problem)) return bible.label + ' does not contain ' + place + '.';
    if (/^[a-z0-9-]+: /.test(problem)) return M.humanRefusal(problem, bible.label);
    if (!problem || /could not be|HTTP|fetch|\.json|\.gz|structure\//i.test(problem)) return '';
    return M.humanRefusal(problem, bible.label);
  }

  async function drawScripture(token) {
    const at = shown;
    // Until the new text stands, the old one is not read as if it were this Bible's, nor printed under its name.
    at.read = null;
    const bible = store.bibles.bibles.find((one) => one.id === state.bible);
    const place = P.chapterName(store.book(state.book), state.chapter);
    const retry = () => { waiting(at.scripture, 'Scripture'); drawScripture(T.beginRender()); };
    const [read, bounds] = await Promise.all([
      store.scripture(bible, state.book, state.chapter).catch(() => ({ ok: false, problem: '' })),
      store.bounds(state.book, state.chapter).catch(() => null)
    ]);
    if (!T.isCurrentRender(token) || at !== shown) return;
    const scrolled = at.scripture.scrollTop || 0;
    at.read = read;
    at.failed.scripture = !read.ok;
    if (!read.ok) {
      scripture.render(at.scripture, { bible, token: state.book, chapter: state.chapter, read });
      for (const row of list.openRows()) row.view.link(false);
      const said = plainProblem(read.problem, bible, place);
      failed(at.scripture, said || 'The Scripture for ' + place + ' did not load.', said ? null : retry);
      return;
    }
    const hebrew = bounds && bounds.hebrew.length && bible.numbering !== 'hebrew' && String(bounds.hebrew) !== String(state.chapter)
      ? 'Psalm ' + bounds.hebrew.join(' and ') + ' in the Hebrew numbering that most modern Bibles use.' : '';
    at.failed.scripture = !scripture.render(at.scripture, { bible, token: state.book, chapter: state.chapter, read, hebrew,
      refused: refusal(bible, place) });
    at.scripture.scrollTop = scrolled;
    joined();
  }

  function refusal(bible, place) {
    const said = shown.file ? M.refusalNote(shown.file, bible.id, state.chapter) : '';
    if (!said) return null;
    const note = T.el('p', 'column-note refusal');
    note.setAttribute('data-state', 'refusal');
    note.appendChild(T.el('strong', null, 'Where this chapter begins and ends in this edition is not settled. '));
    note.appendChild(document.createTextNode('The commentary on ' + place + ' follows the Vulgate’s verses, and this page ' +
      'will not guess where they fall in ' + bible.label + '.'));
    return note;
  }

  /* ---------------------------------------------------------- commentary */

  async function loadCommentary(back) {
    const at = shown;
    const file = await store.chapter(state.book, state.chapter).catch(() => ({ unfetched: true }));
    if (at !== shown) return;
    at.failed.commentary = Boolean(M.chapterUnfetched(file) || (file && file.unfetched));
    if (at.failed.commentary) {
      voices([]);
      failed(at.commentary, 'The commentary on ' + P.chapterName(store.book(state.book), state.chapter) +
        ' did not load. It is recorded here, so this is a fault in the connection or the file, not an empty chapter.', () => {
        waiting(at.commentary, 'commentary');
        loadCommentary(back);
      });
      announce();
      return;
    }
    // The largest chapters hold thousands of rows: read, merge and draw them in turn, not at a stroke.
    M.chapterFragments(file);
    await breathe();
    P.passagesOf(file, state.chapter, store.book(state.book).chapters);
    await breathe();
    if (at !== shown) return;
    // No file is an answer too: this chapter has no commentary yet.
    at.file = file;
    const bible = store.bibles.bibles.find((one) => one.id === state.bible);
    if (at.read && at.read.ok && M.refusalNote(file, bible.id, state.chapter)) drawScripture(T.beginRender());
    drawCommentary(back ? back.open : [state.at].filter(Boolean));
  }

  /** Draw the list for the present choice, with the same passages open as before. */
  function drawCommentary(open) {
    if (!shown || shown.file === undefined) return;
    const held = open || list.openRows().map((row) => row.passage.id).concat(shown.kept || []);
    list.render(shown.commentary, shown.file);
    shown.kept = held.filter((id) => !list.find(id));
    voices(list.all);
    for (const id of held) { const one = list.find(id); if (one) list.open(one, { quiet: true }); }
    paneCommentary.textContent = 'Commentary ' + (list.shown ? list.shown.toLocaleString('en') : '');
    openAllNote();
    joined();
    announce();
  }

  /** What needs both halves: counts on the verse numbers, and the verse quoted above its commentary. */
  function joined() {
    if (!shown || shown.file === undefined || !shown.read) return;
    list.bound();
    const picked = P.select(list.all, { voice: state.voice, only: state.only });
    if (scripture.linked) scripture.count(picked.chosen);
    const open = list.openRows();
    for (const row of open) row.view.link(scripture.linked);
    scripture.mark(open.length ? open[open.length - 1].passage.spans : null);
    if (!list.quote) return;
    const said = scripture.linked ? scripture.words(M.parseVerses(state.verses)) : '';
    list.quote.textContent = said;
    list.quote.hidden = !said;
    if (said) list.quote.lang = store.bibles.bibles.find((one) => one.id === state.bible).language || '';
  }

  /** Keep every author's name met so far, for a chapter where that author is absent. */
  page.remember = (passages) => { for (const one of passages) names.set(one.person, one.author); };
  page.nameOf = (person) => names.get(person) || 'this author';

  /** Where else an author comments: the nearest chapter before this one and the nearest after. */
  page.elsewhere = async function (person) {
    const author = await store.author(person);
    if (!author) return { name: '', places: [] };
    names.set(person, author.name);
    const books = store.canon.books, rank = new Map(books.map((book, n) => [book.token, n]));
    const place = (token, chapter) => rank.get(token) * 1000 + chapter;
    const here = place(state.book, state.chapter), held = new Set();
    for (const work of M.records(author.works)) {
      for (const one of M.records(work.books)) for (const [chapter] of M.list(one.chapters)) if (rank.has(one.token)) held.add(place(one.token, chapter));
    }
    const sorted = Array.from(held).sort((a, b) => a - b);
    const near = [sorted.filter((one) => one < here).pop(), sorted.find((one) => one > here)].filter((one) => one !== undefined);
    return { name: author.name, places: near.map((one) => {
      const book = books[Math.floor(one / 1000)], chapter = one % 1000;
      return { book: book.token, chapter, label: P.chapterName(book, chapter) };
    }) };
  };

  /* -------------------------------------------------- moving between them */

  page.barHeight = () => (bar.offsetHeight || 0) + 1;

  page.scrollTo = function (node) {
    if (typeof node.scrollIntoView === 'function') node.scrollIntoView({ block: 'start', behavior: 'instant' });
  };

  function toCommentary() {
    if (isNarrow() || shown.commentary.getBoundingClientRect().top < 0) page.scrollTo(shown.commentary);
  }

  page.chooseVerse = function (said, number) {
    if (!said) return page.wholeChapter(number);
    const fromList = shown.commentary.contains(document.activeElement);
    page.go({ verses: said, at: '', layout: state.layout === 'scripture' ? 'split' : state.layout });
    if (!shown) return undefined;
    toCommentary();
    if ((isNarrow() || fromList) && list.heading) list.heading.focus({ preventScroll: true });
    if (fromList && !isNarrow()) scripture.show(number);
    return undefined;
  };

  /** Show the whole chapter again, at the verse the reader came from. */
  page.wholeChapter = function (number) {
    const focus = M.parseVerses(state.verses);
    page.go({ verses: '', layout: state.layout === 'commentary' ? 'split' : state.layout });
    if (!scripture.show(number || (focus && focus.first) || 1, true) && list.heading) list.heading.focus();
  };

  page.seeVerses = function (passage) {
    if (state.layout === 'commentary') page.go({ layout: 'split' }, { replace: true });
    scripture.mark(passage.spans);
    scripture.show(Math.max(1, passage.spans[0].start), true);
  };

  page.onlyAuthor = function (person, name) {
    names.set(person, name);
    page.go({ only: person, at: '' });
    toCommentary();
    if (list.heading) list.heading.focus({ preventScroll: true });
  };

  page.wantedVersion = (passage) => (passage.versions.some((v) => v.row.id === state.at) ? state.at : '');

  page.passageSource = function (box) {
    const row = list.openRows().find((one) => one.view.node.contains(box));
    if (!row) return;
    row.view.source.open = true;
    row.view.source.scrollIntoView({ block: 'center', behavior: 'instant' });
    row.view.source.children[0].focus({ preventScroll: true });
  };

  page.opened = function (passage, quiet) {
    printing.invalidate();
    if (quiet) return;
    scripture.mark(passage.spans);
    if (passage.spans.length && !isNarrow()) scripture.show(Math.max(1, passage.spans[0].start));
    if (list.find(state.at) !== passage) state.at = passage.id;
    write(true);
    openAllNote();
  };

  /** After one passage is closed, or all of them. */
  page.closed = function () {
    printing.invalidate();
    const open = list.openRows(), named = list.find(state.at);
    scripture.mark(open.length ? open[open.length - 1].passage.spans : null);
    if (named && !open.some((row) => row.passage === named)) { state.at = ''; write(true); }
    openAllNote();
  };

  page.openPassage = function (passage, { from } = {}) {
    if (from) list.close(from, { quiet: true });
    const ready = list.open(passage);
    list.focus(passage);
    return ready;
  };

  /** Open the passage the address names, or say plainly why it cannot be. */
  async function openAt() {
    if (!shown || shown.file === undefined) return;
    const asked = state.at, gone = M.chapterReplacement(shown.file, asked), id = gone ? gone.replaced_by : asked;
    const passage = list.find(id);
    const note = T.el('div', 'nothing');
    note.setAttribute('data-state', 'at');
    if (passage) {
      state.at = id;
      page.openPassage(passage);
      if (!gone) return;
      // Above its text, where the reader now is: the head of the list may be far out of sight.
      note.appendChild(T.el('p', null, 'This link was to an earlier English translation. It was ' +
        gone.reason.charAt(0).toLowerCase() + gone.reason.slice(1) + ' The text below replaces it.'));
      const body = list.openRows().find((row) => row.passage === passage).view.node;
      body.insertBefore(note, body.children[0]);
      return;
    }
    const hidden = list.all.some((one) => one.versions.some((v) => v.row.id === id));
    if (hidden) {
      note.appendChild(T.el('p', null, 'The passage in this link is hidden by the present choice of verses, language or author.'));
      note.appendChild(button('Show it', 'text-button', () => page.go({ verses: '', voice: '', only: '', at: asked })
        .then(openAt)));
    } else {
      note.appendChild(T.el('p', null, 'The passage in this link is not in this chapter. Its address is kept as written: '));
      note.appendChild(T.el('code', null, asked));
      const link = T.el('a', null, 'Look for it in the Source Library');
      link.href = '../sources/#passage=' + encodeURIComponent(asked);
      const line = T.el('p');
      line.appendChild(link);
      note.appendChild(line);
    }
    const head = shown.commentary.children[0];
    shown.commentary.insertBefore(note, head ? head.nextSibling : null);
    page.scrollTo(shown.commentary);
  }

  /* -------------------------------------------------------- the controls */

  function fillChapters() {
    const book = store.book(state.book);
    const items = [];
    for (let n = 1; n <= book.chapters; n += 1) items.push({ value: String(n), label: String(n) });
    T.fillSelect(chapterSelect, items);
    chapterSelect.setAttribute('data-book', state.book);
  }

  function controls() {
    if (chapterSelect.getAttribute('data-book') !== state.book) fillChapters();
    bookSelect.value = state.book;
    chapterSelect.value = String(state.chapter);
    bibleSelect.value = state.bible;
    // The choice stands while its chapter loads, whether or not the last chapter could offer it.
    voiceSelect.value = state.voice;
    if (voiceSelect.value !== state.voice) voices([]);
    for (const [node, delta] of steps) {
      const to = neighbour(delta);
      node.disabled = !to;
      node.setAttribute('aria-label', (delta < 0 ? 'Previous chapter' : 'Next chapter') + (to ? ': ' + P.chapterName(to.book, to.chapter) : ''));
    }
    for (const one of document.querySelectorAll('#view-panel input')) one.checked = state[one.name] === one.value;
    layout();
  }

  function layout() {
    reading.setAttribute('data-layout', state.layout);
    paneBar.setAttribute('data-layout', state.layout);
  }

  function voices(passages) {
    // Where nothing was read, nothing is said about what is absent.
    T.fillSelect(voiceSelect, passages.length ? P.voiceOptions(passages, state.voice)
      : [{ value: '', label: P.voiceName('') }].concat(state.voice ? [{ value: state.voice, label: P.voiceName(state.voice) }] : []));
    voiceSelect.value = state.voice;
    voiceSelect.disabled = !passages.length && !state.voice;
  }

  function say(text) {
    banner.textContent = text || '';
    banner.hidden = !text;
  }

  /* One menu at a time. Escape, or a move elsewhere, closes it. */
  const overlays = { reference: { panel: $('reference-panel'), owner: input }, view: { panel: $('view-panel'), owner: viewButton } };
  let overlay = null;

  function openOverlay(name) {
    if (overlay === name) return;
    closeOverlay();
    overlay = name;
    overlays[name].panel.hidden = false;
    overlays[name].owner.setAttribute('aria-expanded', 'true');
  }

  function closeOverlay(refocus) {
    if (!overlay) return;
    const { panel, owner } = overlays[overlay];
    panel.hidden = true;
    owner.setAttribute('aria-expanded', 'false');
    input.removeAttribute('aria-activedescendant');
    overlay = null;
    if (refocus) owner.focus();
  }

  /* --------------------------------------------------- the reference box */

  let options = [], active = -1;

  function interpret(text) {
    const own = mode === 'chapter' && /^\s*(?:v|\d)/i.test(text) && M.readVerseEntry(text, state.chapter);
    if (own && own.key) {
      return { kind: 'exact', book: state.book, chapter: state.chapter, verses: own.key, note: '',
        label: P.placeName(store.book(state.book), state.chapter, own.key) };
    }
    return R.parseReference(text, store.index.canon);
  }

  function offer(said, choices) {
    message.textContent = said || '';
    message.hidden = !said;
    T.clear(optionList);
    options = choices;
    active = -1;
    input.removeAttribute('aria-activedescendant');
    choices.forEach((one, n) => {
      const item = T.el('li', 'reference-option');
      item.id = 'reference-option-' + n;
      item.setAttribute('role', 'option');
      item.setAttribute('aria-selected', 'false');
      item.appendChild(T.el('span', 'option-label', one.label));
      if (one.why) item.appendChild(T.el('span', 'option-why', one.why));
      item.addEventListener('mousedown', (event) => event.preventDefault());
      item.addEventListener('click', one.pick);
      one.node = item;
      optionList.appendChild(item);
    });
    if (said || choices.length) openOverlay('reference'); else if (overlay === 'reference') closeOverlay();
  }

  function point(to) {
    if (!options.length) return;
    active = (to + options.length) % options.length;
    options.forEach((one, n) => one.node.setAttribute('aria-selected', String(n === active)));
    input.setAttribute('aria-activedescendant', options[active].node.id);
  }

  const complete = (book) => ({ label: book.name, pick: () => {
    input.value = book.name + ' ';
    input.focus();
    preview();
  } });

  function choices(read) {
    return read.options.map((one) => {
      const choice = { label: one.label, why: one.why, pick: () => arriveAt(one, read.note) };
      return choice;
    });
  }

  /** Psalms that differ only by number are told apart by their first words. */
  function incipits(read) {
    read.options.forEach((one, n) => {
      if (one.book !== 'Ps') return;
      const choice = options[n];
      const bible = store.bibles.bibles.find((b) => b.id === state.bible) || store.bibles.bibles[0];
      store.incipit(bible, one.book, one.chapter).then((words) => {
        if (words && options[n] === choice) choice.node.appendChild(T.el('span', 'option-incipit', words));
      }, () => {});
    });
  }

  /** Words that are no reference may still be words to find. */
  const finding = (text) => (text.trim() ? [{ label: 'Search the commentary for “' + text.trim() + '”', pick: () => find(sought(text)) }] : []);
  const sought = (text) => '#find=' + encodeURIComponent(text.trim());

  function preview() {
    const text = input.value;
    if (!text.trim()) return offer('', []);
    const read = interpret(text);
    if (read.kind === 'exact') return offer(read.note, [{ label: read.label, why: 'Open', pick: () => arriveAt(read, read.note) }]);
    if (read.kind === 'choice') { offer(read.note, choices(read)); return incipits(read); }
    let near = R.suggest(text, store.index.canon, 6);
    if (!near.length) near = read.suggestions || [];
    // No book begins like this, so a search is likely next.
    if (read.kind === 'unknown' && !near.length) searchModule().catch(() => {});
    return offer('', near.map(complete).concat(read.kind === 'unknown' ? finding(text) : []));
  }

  function refer(text, arrival) {
    turn += 1;
    const read = interpret(text);
    if (read.kind === 'exact') return arriveAt(read, read.note, arrival);
    if (read.kind === 'choice') { offer(read.note || 'Which do you mean?', choices(read)); incipits(read); }
    else if (read.kind === 'range') offer(read.message, []);
    else if (read.kind === 'empty') offer('Type a reference, such as Romans 8:28 or Psalm 22.', []);
    else if (!read.suggestions.length && !/\d/.test(text)) return find(sought(text), arrival);
    else {
      offer('“' + (read.part || read.text) + '” is not a book we recognise. ' + (read.note || (read.suggestions.length ? 'Did you mean one of these?'
        : 'Type a book and chapter, such as Romans 8:28.')), read.suggestions.map(complete).concat(finding(text)));
    }
    input.setAttribute('aria-invalid', 'true');
    input.focus();
    return null;
  }

  async function arriveAt(place, note, arrival) {
    const book = store.book(place.book), mine = turn += 1;
    let verses = place.verses || '';
    if (place.from || verses) {
      const bounds = await store.bounds(place.book, place.chapter).catch(() => null);
      if (mine !== turn) return;
      if (bounds && bounds.last) {
        if (place.from) verses = place.from < bounds.last ? place.from + '-' + bounds.last : String(place.from);
        const focus = M.parseVerses(verses);
        if (focus.first < bounds.first || focus.last > bounds.last) {
          const name = P.chapterName(book, place.chapter);
          offer(name + ' has ' + bounds.last + ' verses.', [{ label: name, why: 'Open the whole chapter',
            pick: () => arriveAt({ book: place.book, chapter: place.chapter, verses: '' }, '') }]);
          input.setAttribute('aria-invalid', 'true');
          input.focus();
          return;
        }
      }
    }
    closeOverlay();
    input.value = '';
    input.removeAttribute('aria-invalid');
    input.blur();
    const same = shown && place.book === state.book && place.chapter === state.chapter;
    const done = page.go({ book: place.book, chapter: place.chapter, verses, at: '' }, { replace: Boolean(arrival) });
    say(note || '');
    if (same && verses) { toCommentary(); scripture.show(M.parseVerses(verses).first); }
    reference.focus({ preventScroll: true });
    await done;
  }

  /* ----------------------------------------------------------- searching */

  let finder = null, kept = '', searching = null;
  const results = T.el('div', 'search');

  /** Most visits never search, so its two files are fetched when one first does. */
  function searchModule() {
    if (searching) return searching;
    const script = T.el('script'), sheet = T.el('link');
    script.src = 'catena-search.js';
    sheet.rel = 'stylesheet';
    sheet.href = 'catena-search.css';
    searching = Promise.all([sheet, script].map((node) => new Promise((done, fail) => {
      node.addEventListener('load', done);
      node.addEventListener('error', fail);
      document.head.appendChild(node);
    }))).then(() => window.CatenaSearch);
    searching.catch(() => { searching = null; script.remove(); sheet.remove(); });
    return searching;
  }

  function find(address, replace) {
    if (!replace) leave();
    entry = Date.now() + Math.random();
    window.history[replace ? 'replaceState' : 'pushState']({ catena: entry }, '', address);
    return drawSearch(null, true);
  }

  /** The search module draws its own page; this one keeps the address and the way back. */
  async function drawSearch(back, focus) {
    const at = entry, raw = window.location.hash;
    T.beginRender();
    closeOverlay();
    setMode('search');
    say('');
    input.value = '';
    input.removeAttribute('aria-invalid');
    reference.textContent = 'Search';
    if (!back) window.scrollTo({ top: 0, behavior: 'instant' });
    let S;
    if (!finder) {
      document.title = 'Search · Catena Omnia';
      T.clear(reading);
      reading.appendChild(T.el('p', 'waiting', 'Loading the search…'));
      try { S = await searchModule(); } catch (problem) {
        if (entry !== at) return;
        failed(reading, 'The search did not load.', () => drawSearch(back, focus));
        T.statusLine('The search did not load.');
        return;
      }
      if (entry !== at) return;
      finder = finder || S.view({ root: results, load: T.createPackLoader(32).load, go: (asked) => find(S.address(asked)), announce: T.statusLine,
        languageName: P.languageName, link: ({ book, chapter, verses = '', at: id = '' }) => page.address({ book, chapter, verses, at: id, only: '', voice: '', layout: 'split' }) });
    }
    S = window.CatenaSearch;
    const asked = S.readAddress(raw);
    document.title = finder.title(asked);
    if (!results.isConnected) { T.clear(reading); reading.appendChild(results); }
    reading.setAttribute('aria-busy', 'false');
    // The results a reader comes back to are the ones they left, with all they had asked to see.
    if (!back || kept !== raw) {
      kept = '';
      const answer = await finder.show(asked, { focus });
      if (entry !== at) return;
      if (answer.state === 'found' && !answer.missing.length) kept = raw;
    }
    if (!back) return;
    window.scrollTo({ top: back.y, behavior: 'instant' });
    if (back.focus && results.contains(back.focus)) back.focus.focus({ preventScroll: true });
  }

  /* --------------------------------------------------------- everything */

  const size = (bytes) => (bytes < 1e6 ? 'less than 1 MB' : 'about ' + Math.round(bytes / 1e6) + ' MB');
  let opening = null;

  /** The version a passage opens in, near enough to weigh it. */
  const firstRow = (one) => (one.versions.find((v) => v.row.language === 'en') || one.versions[0]).row;

  function openAllNote() {
    const node = $('open-all'), note = $('open-all-note');
    if (opening) return;
    const waitingFor = shown ? list.passages().length - list.openRows().length : 0;
    node.disabled = !waitingFor;
    $('close-all').disabled = !shown || !list.openRows().length;
    const every = shown ? list.passages().length : 0;
    node.textContent = !shown ? 'Open every passage' : !waitingFor ? 'Every passage is open' :
      every === 1 ? 'Open the passage' : 'Open all ' + P.many(every, 'passage');
    note.textContent = overlay === 'view' && waitingFor
      ? 'Downloads ' + size(store.weight(list.passages().map(firstRow))) + '.' : '';
  }

  async function openEverything() {
    if (opening) { opening.stop = true; return; }
    const job = opening = { stop: false }, at = shown;
    const node = $('open-all'), note = $('open-all-note');
    const passages = list.everything();
    node.textContent = 'Stop';
    for (let n = 0; n < passages.length && !job.stop && at === shown; n += 8) {
      note.textContent = 'Opening ' + Math.min(n + 8, passages.length) + ' of ' + passages.length + '…';
      await Promise.all(passages.slice(n, n + 8).map((one) => list.open(one, { quiet: true })));
      await new Promise((done) => setTimeout(done));
    }
    opening = null;
    joined();
    openAllNote();
  }

  function bindPrinting() {
    printHost = T.el('div', 'print-host');
    $('view-actions').appendChild(printHost);
    $('view-actions').appendChild(T.el('p', 'field-note', 'Prints this chapter and the passages now open.'));
    printing = T.bindPrint({ root: reading, host: printHost, label: 'Print this page',
      identity: () => 'Catena Omnia: ' + reference.textContent + '. ' + store.bibles.bibles.find((one) => one.id === state.bible).label +
        (state.voice ? '. Commentary: ' + P.voiceName(state.voice) : '') + (state.only ? '. Only ' + page.nameOf(state.only) : ''),
      prepare: async () => { await Promise.all(list.openRows().map((row) => row.view.ready)); return true; },
      ready: () => Boolean(shown && shown.file !== undefined && shown.read && !shown.failed.scripture && !shown.failed.commentary) &&
        list.openRows().every((row) => row.view.complete()) });
  }

  /* ----------------------------------------------------------- the start */

  const DOORS = [
    ['Gen', 1, 'The six days'], ['Ps', 21, 'My God, my God, why hast thou forsaken me'], ['Is', 53, 'The suffering servant'],
    ['Matt', 5, 'The Sermon on the Mount'], ['John', 1, 'In the beginning was the Word'], ['Rom', 8, 'Life in the Spirit']
  ];

  function startPage() {
    T.beginRender();
    setMode('start');
    entry = 0;
    reference.textContent = 'Choose a passage';
    document.title = 'Catena Omnia';
    T.clear(reading);
    const doors = T.el('section', 'start-doors');
    doors.appendChild(T.el('h2', 'start-heading', 'Places to begin'));
    const rows = T.el('ul');
    for (const [token, chapter, said] of DOORS) {
      const book = store.book(token);
      if (!book || chapter > book.chapters) continue;
      const item = T.el('li'), link = T.el('a');
      link.href = page.address({ book: token, chapter, verses: '', at: '', only: '' });
      link.appendChild(T.el('span', 'door-place', P.chapterName(book, chapter)));
      link.appendChild(T.el('span', 'door-said', said));
      item.appendChild(link);
      rows.appendChild(item);
    }
    doors.appendChild(rows);
    reading.appendChild(doors);
    const testaments = new Map();
    for (const book of store.canon.books) {
      if (!testaments.has(book.testamentName)) testaments.set(book.testamentName, []);
      testaments.get(book.testamentName).push(book);
    }
    for (const [name, books] of testaments) {
      const section = T.el('section', 'start-books');
      section.appendChild(T.el('h2', 'start-heading', name));
      const grid = T.el('ul', 'book-grid');
      for (const book of books) grid.appendChild(bookItem(book));
      section.appendChild(grid);
      reading.appendChild(section);
    }
    reading.setAttribute('aria-busy', 'false');
  }

  let unfolded = null;

  function bookItem(book) {
    const item = T.el('li', 'book-item');
    const to = (chapter) => page.address({ book: book.token, chapter, verses: '', at: '', only: '' });
    if (book.chapters === 1) {
      const link = T.el('a', 'book-name', book.name);
      link.href = to(1);
      item.appendChild(link);
      return item;
    }
    const chapters = T.el('div', 'book-chapters');
    chapters.hidden = true;
    const toggle = button(book.name, 'book-name', () => {
      const open = chapters.hidden;
      if (unfolded && unfolded !== fold) unfolded(false);
      fold(open);
    });
    toggle.setAttribute('aria-expanded', 'false');
    function fold(open) {
      if (open && !chapters.firstChild) {
        for (let n = 1; n <= book.chapters; n += 1) {
          const link = T.el('a', null, String(n));
          link.href = to(n);
          link.setAttribute('aria-label', P.chapterName(book, n));
          chapters.appendChild(link);
        }
      }
      chapters.hidden = !open;
      toggle.setAttribute('aria-expanded', String(open));
      unfolded = open ? fold : null;
    }
    item.appendChild(toggle);
    item.appendChild(chapters);
    return item;
  }

  /* ------------------------------------------------------------ arrival */

  function invalid(bad) {
    T.beginRender();
    setMode('error');
    reference.textContent = 'Address not used';
    document.title = 'Address not used · Catena Omnia';
    voices([]);
    T.clear(reading);
    const section = T.el('section', 'catena-error');
    section.setAttribute('data-state', 'error');
    section.appendChild(T.el('h2', 'start-heading', 'This address cannot be used as written'));
    for (const one of bad) {
      const row = T.el('p', 'error-detail');
      row.appendChild(T.el('code', null, one.key + '=' + one.value));
      row.appendChild(document.createTextNode(' ' + one.note + '.'));
      section.appendChild(row);
    }
    const recover = T.el('p', 'error-recovery', 'The address is left as written. ');
    const link = T.el('a', null, 'Open ' + P.placeName(store.book(state.book), state.chapter, state.verses) + ' instead');
    link.href = page.address();
    recover.appendChild(link);
    recover.appendChild(document.createTextNode(', or type a reference above.'));
    section.appendChild(recover);
    reading.appendChild(section);
    reading.setAttribute('aria-busy', 'false');
    T.statusLine('The address is unchanged; the values not used are listed.');
  }

  /** The state an address asks for, leaving out what could not be used. */
  function readState(hash, broken) {
    const take = (key) => (broken.has(key) ? '' : hash.get(key) || '');
    const book = take('book') || (store.book('Gen') || store.canon.books[0]).token;
    return { book, chapter: Number(take('chapter')) || 1, bible: take('bible') || store.bibles.bibles[0].id,
      voice: take('voice'), verses: take('verses'), at: take('at'), only: take('only'),
      order: take('order') || 'work', layout: take('layout') || 'split' };
  }

  const FIND_KEYS = ['find', 'in', 'only', 'language', 'made'];

  function searchProblems(given) {
    const bad = [];
    for (const key of new Set(given.keys())) {
      const all = given.getAll(key);
      if (!FIND_KEYS.includes(key)) bad.push({ key, value: all.join(', '), note: 'is not used in a search address' });
      else if (all.length > 1) bad.push({ key, value: all.join(', '), note: 'is cited more than once' });
    }
    const made = given.get('made') || '';
    if (made && made !== 'human' && made !== 'machine') bad.push({ key: 'made', value: made, note: 'may be “human” or “machine”' });
    return bad;
  }

  function refuse(bad) {
    shown = null;
    if (!state.book) Object.assign(state, readState(new URLSearchParams(), new Set()));
    controls();
    invalid(bad);
  }

  function arrive() {
    const raw = window.location.hash;
    const target = raw.slice(1);
    const traversed = (window.history.state || {}).catena;
    if (M.pageAnchor(raw) && $(target)) {
      if (mode === 'chapter') write(true);
      else if (!mode) startPage();
      (target === 'reading' ? reading : $(target)).focus();
      return;
    }
    say('');
    if (!target) {
      leave();
      startPage();
      if (places.has(0)) window.scrollTo({ top: places.get(0).y, behavior: 'instant' });
      return;
    }
    const hash = T.readHash();
    if (hash.has('find')) {
      leave();
      const bad = searchProblems(hash);
      if (bad.length) { refuse(bad); return; }
      const back = traversed && places.get(traversed);
      entry = traversed || Date.now() + Math.random();
      if (!traversed) window.history.replaceState({ catena: entry }, '', raw);
      drawSearch(back, false);
      return;
    }
    if (!/=/.test(raw) || hash.has('ref')) {
      if (hash.has('ref')) {
        const bad = [];
        for (const key of new Set(hash.keys())) {
          if (key !== 'ref') bad.push({ key, value: hash.getAll(key).join(', '), note: 'cannot be used with ref' });
          else if (hash.getAll(key).length > 1) bad.push({ key, value: hash.getAll(key).join(', '), note: 'is cited more than once' });
        }
        if (bad.length) { leave(); refuse(bad); return; }
      }
      let text = hash.get('ref');
      if (text === null) try { text = decodeURIComponent(target); } catch (malformed) { text = target; }
      if (!mode) startPage();
      input.value = text;
      refer(text, true);
      return;
    }
    if (mode === 'chapter' && raw === page.address()) return;
    leave();
    const bad = M.addressProblems(hash, store.canon, store.bibles, store.voices);
    const next = readState(hash, new Set(bad.map((one) => one.key)));
    if (bad.length) { shown = null; Object.assign(state, next); controls(); invalid(bad); return; }
    const back = traversed && places.get(traversed);
    entry = traversed || Date.now() + Math.random();
    show(next, { arrival: raw, back });
  }

  const NO_BOOKS = 'The list of books could not be read, so nothing can be opened yet. Check your connection and try again.';

  function unavailable() {
    T.beginRender();
    setMode('error');
    reference.textContent = 'Unavailable';
    for (const select of [bookSelect, chapterSelect, bibleSelect, voiceSelect]) {
      T.fillSelect(select, [{ value: '', label: 'Unavailable' }]);
      select.disabled = true;
    }
    failed(reading, NO_BOOKS, start);
    reading.setAttribute('aria-busy', 'false');
    T.statusLine(NO_BOOKS);
  }

  let bound = false;

  async function start() {
    document.body.setAttribute('data-catena', window.location.hash.length > 1 ? (/[#&]find=/.test(window.location.hash) ? 'search' : 'chapter') : 'start');
    reference.textContent = 'Loading…';
    input.setAttribute('placeholder', 'Loading…');
    for (const select of [bookSelect, bibleSelect, voiceSelect]) T.fillSelect(select, [{ value: '', label: 'Loading…' }]);
    try { await store.start(); } catch (problem) { unavailable(); return; }
    T.fillSelect(bookSelect, store.canon.books.map((book) => ({ value: book.token, label: book.name })));
    T.fillSelect(bibleSelect, store.bibles.bibles.map((bible) => ({ value: bible.id,
      label: bible.label + (bible.language === 'en' || /\(/.test(bible.label) || !M.sayLanguage(bible.language) ? '' : ' (' + M.sayLanguage(bible.language) + ')') })));
    state.bible = store.bibles.bibles[0].id;
    input.disabled = $('reference-go').disabled = false;
    input.setAttribute('placeholder', 'Reference, or words to find');
    if (!bound) { bound = true; bind(); }
    arrive();
  }

  function bind() {
    bindPrinting();
    $('reference-form').addEventListener('submit', (event) => {
      event.preventDefault();
      if (overlay === 'reference' && active >= 0) options[active].pick(); else refer(input.value);
    });
    input.addEventListener('input', () => { turn += 1; input.removeAttribute('aria-invalid'); preview(); });
    input.addEventListener('focus', () => { if (input.value.trim() && overlay !== 'reference') preview(); });
    input.addEventListener('keydown', (event) => {
      if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
        if (!options.length) return;
        event.preventDefault();
        point(event.key === 'ArrowDown' ? active + 1 : active < 0 ? -1 : active - 1);
      }
    });
    bookSelect.addEventListener('change', () => page.go({ book: bookSelect.value, chapter: 1 }));
    chapterSelect.addEventListener('change', () => page.go({ chapter: Number(chapterSelect.value) }));
    bibleSelect.addEventListener('change', () => page.go({ bible: bibleSelect.value }));
    voiceSelect.addEventListener('change', () => page.go({ voice: voiceSelect.value, at: '' }));
    for (const [node, delta] of steps) node.addEventListener('click', () => step(delta));
    T.onArrowStep(step);

    viewButton.addEventListener('click', () => {
      if (overlay === 'view') { closeOverlay(); return; }
      openOverlay('view');
      openAllNote();
    });
    for (const one of document.querySelectorAll('#view-panel input')) {
      one.addEventListener('change', () => { if (one.checked) page.go({ [one.name]: one.value }, { replace: true }); });
    }
    $('view-done').addEventListener('click', () => closeOverlay(true));
    $('open-all').addEventListener('click', openEverything);
    $('close-all').addEventListener('click', () => {
      for (const row of list.openRows()) list.close(row.passage, { quiet: true });
      page.closed();
    });
    document.addEventListener('keydown', (event) => { if (event.key === 'Escape' && overlay) closeOverlay(true); });
    const outside = (event) => {
      if (!overlay) return;
      const { panel, owner } = overlays[overlay];
      if (!panel.contains(event.target) && !owner.contains(event.target)) closeOverlay();
    };
    document.addEventListener('pointerdown', outside);
    document.addEventListener('focusin', outside);

    if (typeof window.matchMedia === 'function') {
      const wide = window.matchMedia('(min-width: 75rem)');
      const place = () => {
        if (wide.matches) bar.insertBefore(editions, document.querySelector('.view-menu'));
        else $('view-editions').appendChild(editions);
      };
      place();
      wide.addEventListener('change', place);
    }
    if (typeof ResizeObserver === 'function') {
      new ResizeObserver(() => document.documentElement.style.setProperty('--catena-bar', bar.offsetHeight + 'px')).observe(bar);
    }
    bindPanes();
    // Back is answered here, by passage. The browser would first move the page being left.
    window.history.scrollRestoration = 'manual';
    window.addEventListener('hashchange', arrive);
  }

  /* On a phone the two halves follow one another; the bar at the foot says
   * which one is on screen and goes to the other where it was left. */
  function bindPanes() {
    const left = {};
    let current = '', queued = false;
    const boundary = () => shown.commentary.getBoundingClientRect().top;
    function look() {
      queued = false;
      if (!shown || !isNarrow()) return;
      const now = boundary() < window.innerHeight / 2 ? 'commentary' : 'scripture';
      left[now] = { shown, verses: state.verses, into: -shown[now].getBoundingClientRect().top };
      if (now === current) return;
      current = now;
      for (const [node, name] of [[paneScripture, 'scripture'], [paneCommentary, 'commentary']]) {
        if (name === now) node.setAttribute('aria-current', 'true'); else node.removeAttribute('aria-current');
      }
    }
    const go = (name) => {
      const at = left[name], column = shown[name];
      if (current !== name && at && at.shown === shown && at.verses === state.verses) {
        window.scrollBy({ top: column.getBoundingClientRect().top + at.into, behavior: 'instant' });
      } else page.scrollTo(column);
      look();
    };
    paneScripture.addEventListener('click', () => go('scripture'));
    paneCommentary.addEventListener('click', () => go('commentary'));
    window.addEventListener('scroll', () => {
      if (queued) return;
      queued = true;
      window.requestAnimationFrame(look);
    }, { passive: true });
    page.look = look;
  }

  start();
}());
