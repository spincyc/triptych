/* ===========================================================================
 * How the Mass changed: the reader's pages
 * ===========================================================================
 *
 * Four pages, each with one question.
 *
 *   Through time      what changed in this Mass, when, and by whose act
 *   Side by side      how one prayer reads in several books
 *   Find your Church  what is here for a Church, an order or a diocese
 *   Shared            one part of the Mass through every rite, one change through
 *                     the centuries, and which prayers passed between rites
 *
 * This file draws; it decides nothing. Every sentence, state, date and source
 * comes from `structure/act-history/mass-*.json`, which `scripts/_mass_parts.py`
 * joins from the same records the year line, the map and the catalogue read
 * (guidance/time-machine.md §8, Rule 7). Which words differ is Git's answer,
 * found in the build under the project's one comparison form, so this page and
 * the Git history cannot disagree. There is no folding rule here.
 *
 * history.js owns the route. It asks `wanted`, then calls `start`.
 * ======================================================================== */

window.MassPages = (function () {
  'use strict';

  const T = window.Triptych;
  const DATA = 'structure/act-history/';
  const PAGES = {
    time: { link: 'history-changes-link', keys: ['use', 'part', 'at', 'from', 'to', 'events'] },
    books: { link: 'history-books-link', keys: ['use', 'books', 'prayer', 'spell', 'rubrics'] },
    churches: { link: 'history-churches-link', keys: ['q'] },
    connections: { link: 'history-connections-link', keys: ['theme', 'rite', 'from', 'to', 'story', 'family', 'chain', 'step', 'text', 'part'] }
  };
  const SVG = 'http://www.w3.org/2000/svg';

  /* ---------------------------------------------------------------- words */

  const BASIS = {
    compared: 'We read both books and compared this passage.',
    act: 'Taken from the act itself.',
    'unread-act': 'We have not read the act itself. This comes from what others report of it.',
    described: 'Taken from what the act or the book says about itself. We have not compared every word.',
    scholar: 'Taken from a scholar’s description. We have not compared the books ourselves.',
    catalogue: 'Known from a catalogue or book list only. We have not read the book itself.',
    books: 'Taken from our record of what each book has.'
  };
  const KIND = {
    borrowing: { label: 'Adopted from another book', joins: 'passed into', perhaps: 'may have passed into', arrow: true },
    reception: { label: 'Received from another book', joins: 'was received into', perhaps: 'may have been received into', arrow: true },
    'shared-text': { label: 'Same wording', joins: 'has the same words as', perhaps: 'may share words with' },
    'common-ancestry': { label: 'A common source', joins: 'shares a source with', perhaps: 'may share a source with' },
    'edition-succession': { label: 'Later edition of the same book', joins: 'was succeeded by', perhaps: 'may have been succeeded by', arrow: true }
  };
  const CERTAINTY = {
    sourced: 'Shown by the sources',
    attributed: 'A scholar’s judgement',
    disputed: 'Scholars disagree',
    unresolved: 'Not settled'
  };
  const NUMBERS = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten',
    'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty'];
  // Beside the changes, never among them: a diocese erected, a union, a bishop named.
  const CHURCH = 'Church government: no change to the Mass recorded';
  const SCRIPTS = { syr: ['Syriac', '\u0710\u072b'], syc: ['Syriac', '\u0710\u072b'], hy: ['Armenian', '\u0531\u0543'], cop: ['Coptic', '\u2c80\u2c98'], gez: ['Ethiopic', '\u1200\u1218'] };

  const count = function (n, one, many) { return n + ' ' + (n === 1 ? one : many || one + 's'); };
  const differ = function (n) { return count(n, 'word differs', 'words differ'); };
  const spelled = function (n) { return NUMBERS[n] || String(n); };
  const upper = function (text) { return text ? text.charAt(0).toUpperCase() + text.slice(1) : ''; };
  const lower = function (text) { return text ? text.charAt(0).toLowerCase() + text.slice(1) : ''; };
  const sentence = function (text) { return text && !/[.!?…”]$/.test(text) ? text + '.' : text; };

  /* ----------------------------------------------------------- small tools */

  function add(node, kids) {
    kids.flat(6).forEach(function (kid) {
      if (kid !== null && kid !== undefined && kid !== false && kid !== '') node.append(kid);
    });
    return node;
  }
  function E(tag, attrs) {
    const node = document.createElement(tag);
    Object.entries(attrs || {}).forEach(function (pair) {
      const name = pair[0], value = pair[1];
      if (value === null || value === undefined || value === false) return;
      if (name.indexOf('on') === 0) node.addEventListener(name.slice(2), value);
      else node.setAttribute(name, value === true ? '' : String(value));
    });
    return add(node, Array.prototype.slice.call(arguments, 2));
  }
  function foldout(title, attrs) {
    return add(E('details', attrs || {}, E('summary', {}, title)), Array.prototype.slice.call(arguments, 2));
  }
  function button(text, act, attrs) {
    return E('button', Object.assign({ type: 'button', class: 'mass-plain', onclick: act }, attrs || {}), text);
  }

  // Shape and colour both carry the state; the words are always beside it or in its name.
  const SHAPES = {
    reworded: [['circle', { cx: 8, cy: 8, r: 5.5, class: 'fill' }]],
    rubric: [['circle', { cx: 8, cy: 8, r: 4.6, class: 'line', 'stroke-width': 2.4 }]],
    added: [['path', { d: 'M8 2v12M2 8h12', class: 'line', 'stroke-width': 3.2 }]],
    first: [['circle', { cx: 8, cy: 8, r: 6, class: 'line', 'stroke-width': 1.8 }], ['path', { d: 'M8 5v6M5 8h6', class: 'line', 'stroke-width': 1.8 }]],
    removed: [['path', { d: 'M2 8h12', class: 'line', 'stroke-width': 3.6 }]],
    replaced: [['path', { d: 'M8 1.2 14.8 8 8 14.8 1.2 8z', class: 'fill' }]],
    moved: [['path', { d: 'M1 8h12M9 3.6 13.8 8 9 12.4', class: 'line', 'stroke-width': 2.6 }]],
    unchanged: [['path', { d: 'M4 8h8', class: 'line', 'stroke-width': 1.8 }]],
    base: [['circle', { cx: 8, cy: 8, r: 2.2, class: 'fill' }]],
    same: [['circle', { cx: 8, cy: 8, r: 5.5, class: 'fill' }]],
    other: [['circle', { cx: 8, cy: 8, r: 4.8, class: 'line', 'stroke-width': 1.8 }]],
    church: [['path', { d: 'M4 4h8v8H4z', class: 'line', 'stroke-width': 1.5 }]]
  };
  function mark(state) {
    const svg = document.createElementNS(SVG, 'svg');
    svg.setAttribute('viewBox', '0 0 16 16');
    svg.setAttribute('class', 'mass-mark is-' + state);
    svg.setAttribute('aria-hidden', 'true');
    (SHAPES[state] || []).forEach(function (shape) {
      const node = document.createElementNS(SVG, shape[0]);
      Object.entries(shape[1]).forEach(function (pair) { node.setAttribute(pair[0], pair[1]); });
      svg.append(node);
    });
    return svg;
  }

  const loaded = new Map();
  function load(path) {
    if (!loaded.has(path)) {
      const asked = T.loadJSON(DATA + path);
      loaded.set(path, asked);
      asked.catch(function () { loaded.delete(path); });
    }
    return loaded.get(path);
  }
  function safeHref(url) {
    if (T && typeof T.safeHref === 'function') return T.safeHref(url);
    const value = String(url === null || url === undefined ? '' : url).trim();
    if (!value || /[\u0000-\u001f\u007f]/.test(value)) return null;
    if (/^https:\/\/[^/\\]/i.test(value)) return value;
    return /^[a-z][a-z0-9+.-]*:/i.test(value) || /^[/\\]{2}/.test(value) ? null : value;
  }

  /* ---------------------------------------------------------------- links */

  // Only what differs from the page's own choice is written, and never the layout.
  function hashOf(pairs) {
    const kept = pairs.filter(function (pair) { return pair[1] !== '' && pair[1] !== null && pair[1] !== undefined; });
    return kept.length ? '#' + kept.map(function (pair) { return pair[0] + '=' + encodeURIComponent(pair[1]); }).join('&') : '';
  }
  function pairsOf(page, state) {
    return PAGES[page].keys.map(function (key) { return [key, state[key]]; });
  }
  function address(page, state) {
    const query = new URLSearchParams(window.location.search);
    query.delete('view'); query.delete('slice');
    if (page !== 'time') query.set('view', page);
    const text = query.toString();
    return (text ? '?' + text : window.location.pathname) + hashOf(pairsOf(page, state || {}));
  }
  function record(view, slice, hash) {
    const query = new URLSearchParams(window.location.search);
    query.set('view', view);
    if (slice) query.set('slice', slice); else query.delete('slice');
    return '?' + query.toString() + (hash || '');
  }
  function readTime(hash) {
    return { use: hash.get('use') || '', part: hash.get('part') || '', at: hash.get('at') || '',
      from: hash.get('from') || '', to: hash.get('to') || '', events: /^[01]$/.test(hash.get('events')) ? hash.get('events') : '' };
  }
  function readBooks(hash) {
    return { use: hash.get('use') || '', books: hash.get('books') || '', prayer: hash.get('prayer') || '',
      spell: hash.get('spell') === '1' ? '1' : '', rubrics: hash.get('rubrics') === '1' ? '1' : '' };
  }
  function readShared(hash) {
    return { theme: hash.get('theme') || '', rite: hash.get('rite') || '', from: hash.get('from') || '', to: hash.get('to') || '',
      story: hash.get('story') || '', family: hash.get('family') || '', chain: hash.get('chain') || '', step: hash.get('step') || '', text: hash.get('text') || '', part: hash.get('part') || '' };
  }

  /* ---------------------------------------------------------------- years */

  const yearOf = function (event) { return event.date ? Number(event.date.split('-')[0]) : null; };
  /** A date short enough for the margin of the table. */
  function shortWhen(when) {
    return String(when).replace(/ century$/, ' c.').replace(/^about /, 'c. ').replace(/^(c\. )?(\d\d)(\d\d)–\2(\d\d)$/, '$1$2$3–$4')
      .replace(/^Date not known$/, 'no date');
  }
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function fullWhen(event) {
    const bits = String(event.date || '').split('-');
    if (bits.length < 2 || event.when.indexOf(String(Number(bits[0]))) !== 0) return event.when;
    return (bits[2] ? Number(bits[2]) + ' ' : '') + MONTHS[Number(bits[1]) - 1] + ' ' + Number(bits[0]);
  }
  function gapBefore(earlier, later) {
    const a = earlier && yearOf(earlier), b = yearOf(later);
    return a && b && b - a >= 60 ? (b - a) + ' years with no change recorded' : '';
  }
  const ordinal = function (n) { return n + (n % 100 > 10 && n % 100 < 14 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th'); };
  /** Whole years, given either way round; one alone is enough. */
  function years(state) {
    const whole = function (text) { return /^\d{1,4}$/.test(text) ? Number(text) : null; };
    const a = whole(state.from), b = whole(state.to);
    return a !== null && b !== null && b < a ? [b, a] : [a, b];
  }

  /* ------------------------------------------------------- compared words */

  const SIGN = /^[✠℣℟]$/;
  /** One cell for each compared word, holding the word as it is printed. */
  function cells(units) {
    const out = [];
    (units || []).forEach(function (unit) {
      unit.slice(1).forEach(function (held) {
        const word = Array.isArray(held) ? held[0] : held, size = Array.isArray(held) ? held[1] : 1;
        // A printed piece that is no word of its own stays beside its neighbour.
        if (!size) { if (out.length) out[out.length - 1].word += ' ' + word; return; }
        for (let n = 0; n < size; n += 1) {
          out.push({ kind: SIGN.test(word) ? 'x' : unit[0], word: n ? '' : word });
        }
      });
    });
    return out;
  }
  /** The build's word runs for two books in either order: [i, old, j, new, ...]. */
  function pairOf(shelf, left, right, path) {
    const straight = (shelf.pairs[left + '|' + right] || {})[path];
    if (straight) return { words: straight[0], rules: straight[1], runs: straight.slice(2) };
    const turned = (shelf.pairs[right + '|' + left] || {})[path];
    if (!turned) return null;
    const runs = [];
    for (let n = 2; n < turned.length; n += 4) runs.push(turned[n + 2], turned[n + 3], turned[n], turned[n + 1]);
    return { words: turned[0], rules: turned[1], runs: runs };
  }
  /** Both texts as one: each piece is the same (=), only in the left (-), or only in the right (+). */
  function merged(shelf, left, right, path) {
    const a = cells((shelf.texts[left] || {})[path]), b = cells((shelf.texts[right] || {})[path]);
    const pair = left === right ? { words: 0, rules: 0, runs: [] } : pairOf(shelf, left, right, path);
    if (!pair) return null;
    const out = [];
    let i = 0, spelling = 0;
    const same = function (to, shift) {
      for (; i < to; i += 1) {
        const old = a[i], now = b[i + shift] || old;
        const other = old.word !== now.word && old.kind === 'p';
        if (other) spelling += 1;
        out.push({ side: '=', kind: now.kind, word: now.word, was: old.word !== now.word ? old.word : '' });
      }
    };
    let shift = 0;
    for (let n = 0; n < pair.runs.length; n += 4) {
      const start = pair.runs[n], old = pair.runs[n + 1], from = pair.runs[n + 2], now = pair.runs[n + 3];
      same(start, shift);
      a.slice(start, start + old).forEach(function (one) { out.push({ side: '-', kind: one.kind, word: one.word }); });
      b.slice(from, from + now).forEach(function (one) { out.push({ side: '+', kind: one.kind, word: one.word }); });
      i = start + old; shift = from + now - i;
    }
    same(a.length, shift);
    return { words: pair.words, rules: pair.rules, spelling: spelling, pieces: out };
  }
  const RTL = /^(?:syr|syc|ar|he|arc)\b/;
  function passage(result, options) {
    const host = E('div', { class: 'mass-text', lang: options.lang, dir: RTL.test(options.lang || '') ? 'rtl' : null });
    let block = null, kind = '', run = null, side = '';
    result.pieces.forEach(function (piece) {
      if (!piece.word) return;
      const rule = piece.kind === 'd';
      if (rule && !options.rubrics) return;
      if (!block || kind !== (rule ? 'd' : 'p')) {
        kind = rule ? 'd' : 'p'; side = '';
        block = E('p', { class: rule ? 'mass-direction' : 'mass-prayer' });
        host.append(block);
      }
      if (piece.kind === 'x') {
        side = '';
        const turned = options.rubrics && piece.side !== '=' ? (piece.side === '-' ? 'del' : 'ins') : 'span';
        block.append(E(turned, { class: 'mass-cross' }, piece.word), ' ');
        return;
      }
      if (piece.side === '=') {
        side = '';
        block.append(options.spell && piece.was
          ? E('span', { class: 'mass-spelling', title: options.other + ': ' + piece.was }, piece.word) : piece.word, ' ');
        return;
      }
      if (side !== piece.side) {
        side = piece.side;
        run = E(side === '-' ? 'del' : 'ins', {});
        block.append(run, ' ');
        run.append(piece.word);
      } else run.append(' ' + piece.word);
    });
    if (!host.firstChild) host.append(E('p', { class: 'mass-quiet', lang: 'en', dir: 'ltr' }, 'Only directions to the priest stand here.'));
    return host;
  }

  /* A letter the device cannot draw is drawn as the same box as any other. */
  const drawn = new Map();
  function canDraw(lang) {
    const script = SCRIPTS[(lang || '').split('-')[0]];
    if (!script) return true;
    if (!drawn.has(script[0])) {
      let can = true;
      try {
        const canvas = document.createElement('canvas');
        canvas.width = canvas.height = 40;
        const pen = canvas.getContext('2d', { willReadFrequently: true });
        const probe = E('span', { class: 'mass-text', lang: lang.split('-')[0], style: 'position:absolute;visibility:hidden' });
        document.body.append(probe);
        const face = window.getComputedStyle(probe).fontFamily;
        probe.remove();
        const draw = function (letter) {
          pen.clearRect(0, 0, 40, 40); pen.font = '28px ' + face; pen.textBaseline = 'middle'; pen.fillText(letter, 6, 20);
          return pen.getImageData(0, 0, 40, 40).data.join();
        };
        can = draw(script[1].charAt(0)) !== draw(script[1].charAt(1));
      } catch (error) { can = true; }
      drawn.set(script[0], can);
    }
    return drawn.get(script[0]);
  }
  function fontNotice(lang) {
    if (canDraw(lang)) return null;
    return E('p', { class: 'mass-notice' }, 'Your device has no typeface for ' + SCRIPTS[lang.split('-')[0]][0] +
      '. The words are here, but it cannot draw them.');
  }

  /* ------------------------------------------------------------- the frame */

  let host = null, page = 'time', ranked = null, focus = null, width = 'wide', redraw = null, latest = null;

  function measure() {
    const rem = parseFloat(window.getComputedStyle(document.documentElement).fontSize) || 16;
    const wide = (host.clientWidth || window.innerWidth) / rem;
    return wide >= 68 ? 'wide' : wide < 44 ? 'phone' : 'mid';
  }
  function heading(title, lede) {
    const name = document.getElementById('history-title'), line = document.getElementById('history-lede');
    if (name) name.textContent = title;
    if (line) line.textContent = lede;
    const was = /^.*?(\s+[|·—–-]\s+Triptych.*)?$/.exec(document.title);
    document.title = title + (was && was[1] ? was[1] : '');
  }
  function put(nodes) {
    hideTip();
    // A redraw nobody asked for (late data, a new width) leaves the keyboard where it was.
    if (!focus && host.contains(document.activeElement)) focus = document.activeElement.dataset.k || null;
    host.replaceChildren();
    add(host, nodes);
    host.setAttribute('aria-busy', 'false');
    if (focus) {
      const node = Array.from(host.querySelectorAll('[data-k]')).find(function (one) { return one.dataset.k === focus; });
      if (node) node.focus({ preventScroll: true });
      focus = null;
    }
  }
  /** To a heading further down the same page, for the eye and for the keyboard. */
  function reach(title) { title.scrollIntoView({ block: 'start' }); title.focus({ preventScroll: true }); }
  /** Opening something adds a Back step; typing and switches do not. */
  function go(state, step) {
    if (step) T.writeHash(pairsOf(page, state)); else T.replaceHash(pairsOf(page, state));
    return redraw(state);
  }
  function anew(state) {
    return pairsOf(page, state).some(function (pair) { return pair[1]; })
      ? E('a', { class: 'mass-plain', href: address(page, {}) }, 'Start again') : null;
  }
  function notHere(showing) {
    return E('p', { class: 'mass-notice', role: 'status' }, 'That link names something we do not have. Showing ' + showing + '.');
  }

  const told = function (change) {
    return change.says || (change.state === 'base' ? 'We have read this book’s own words here.' : change.reported ? 'Reported; not confirmed.' : 'See the record.');
  };
  function tipText(name, held) {
    const items = (held || []).map(told);
    const shown = items.slice(0, 2);
    const extra = items.length - shown.length;
    const tail = extra > 0 ? ' (+' + extra + ' more — open to read)' : '';
    let body = shown.join(' ');
    const budget = Math.max(80, 320 - String(name).length - 2 - tail.length);
    if (body.length > budget) {
      body = body.slice(0, budget - 1).replace(/\s+\S*$/, '') + '…';
    }
    return name + '. ' + body + tail;
  }

  let tip = null, tipOwner = null, tipTimer = null, tipHovered = false, tipEscBound = false;
  function clearTipTimer() { if (tipTimer) { clearTimeout(tipTimer); tipTimer = null; } }
  function hideTip() {
    clearTipTimer();
    tipHovered = false;
    tipOwner = null;
    if (tip) tip.remove();
    tip = null;
  }
  function scheduleHideTip() {
    clearTipTimer();
    if (typeof setTimeout !== 'function') { hideTip(); return; }
    tipTimer = setTimeout(function () {
      tipTimer = null;
      if (tipHovered) return;
      if (tipOwner && document.activeElement === tipOwner) return;
      hideTip();
    }, 140);
  }
  function showTip(node, text) {
    clearTipTimer();
    if (tip && tipOwner === node && tip.textContent === text) return;
    hideTip();
    if (!text) return;
    tipOwner = node;
    const box = node.getBoundingClientRect();
    tip = E('div', {
      class: 'mass-tip',
      role: 'tooltip',
      onmouseenter: function () { tipHovered = true; clearTipTimer(); },
      onmouseleave: function () { tipHovered = false; scheduleHideTip(); }
    }, text);
    document.body.append(tip);
    const left = Math.max(8, Math.min(window.innerWidth - tip.offsetWidth - 8, box.left + box.width / 2 - tip.offsetWidth / 2));
    const above = box.top - tip.offsetHeight - 6;
    tip.style.left = left + window.scrollX + 'px';
    tip.style.top = (above < 4 ? box.bottom + 6 : above) + window.scrollY + 'px';
  }
  /** One tab stop for a whole table; the arrow keys move between its buttons. */
  function arrows(table) {
    table.addEventListener('keydown', function (event) {
      const from = event.target.closest('td button');
      if (!from || event.altKey || event.ctrlKey || event.metaKey || !/^(?:Arrow(?:Up|Down|Left|Right)|Home|End)$/.test(event.key)) return;
      event.preventDefault();
      const row = from.closest('tr'), held = Array.from(row.querySelectorAll('td > button')), at = held.indexOf(from);
      const across = function (button) { return Math.abs(button.getBoundingClientRect().left - from.getBoundingClientRect().left); };
      let to = null;
      if (event.key === 'ArrowRight') to = held[at + 1];
      else if (event.key === 'ArrowLeft') to = held[at - 1];
      else if (event.key === 'Home') to = held[0];
      else if (event.key === 'End') to = held[held.length - 1];
      else {
        let next = row;
        do next = event.key === 'ArrowDown' ? next.nextElementSibling : next.previousElementSibling;
        while (next && !next.querySelector('td > button'));
        if (next) to = Array.from(next.querySelectorAll('td > button')).sort(function (a, b) { return across(a) - across(b); })[0];
      }
      if (!to) return;
      table.querySelectorAll('td > button').forEach(function (one) { one.tabIndex = -1; });
      to.tabIndex = 0; to.focus(); to.scrollIntoView({ block: 'nearest', inline: 'nearest' });
    });
  }
  function choice(label, value, groups, act, attrs) {
    const select = E('select', Object.assign({ onchange: function (event) { act(event.target.value); } }, attrs || {}));
    groups.forEach(function (group) {
      const into = group.label ? E('optgroup', { label: group.label }) : select;
      group.options.forEach(function (one) { into.append(E('option', { value: one[0], selected: one[0] === value }, one[1])); });
      if (into !== select) select.append(into);
    });
    return E('label', {}, E('span', {}, label), select);
  }
  // A narrow heading may break only where the word divides.
  const divided = function (text) { return text.replace(/\b(Open|Offer)(ing)/g, '$1\u00ad$2').replace(/\bCommunion/g, 'Commu\u00adnion').replace(/\bConclusion/g, 'Con\u00adclusion'); };
  function grouped(rows, key, option) {
    const out = [];
    rows.forEach(function (row) {
      let group = out.find(function (one) { return one.label === row[key]; });
      if (!group) out.push(group = { label: row[key], options: [] });
      group.options.push(option(row));
    });
    return out;
  }
  /** From and to, in whole years; empty means the whole time. */
  function yearsForm(now, move) {
    const from = E('input', { type: 'number', step: 1, min: 1, max: 2100, value: now.from, inputmode: 'numeric' });
    const to = E('input', { type: 'number', step: 1, min: 1, max: 2100, value: now.to, inputmode: 'numeric' });
    return foldout(now.from || now.to ? 'Years: ' + (now.from || 'the first') + ' to ' + (now.to || 'now') : 'Years', { class: 'mass-years' },
      E('form', { onsubmit: function (event) { event.preventDefault(); move({ from: from.value.trim(), to: to.value.trim(), at: '' }, true); } },
        E('label', {}, E('span', {}, 'From'), from), E('label', {}, E('span', {}, 'to'), to), E('button', { type: 'submit' }, 'Show')));
  }
  function sources(rows) {
    if (!rows || !rows.length) return null;
    return E('ul', {}, rows.map(function (row) {
      const href = safeHref(row.url);
      return E('li', {}, href ? E('a', { href: href, rel: 'noopener noreferrer' }, row.title) : row.title, row.at ? '. ' + upper(sentence(row.at)) : '');
    }));
  }

  /* --------------------------------------------------------------- themes */

  /** The theme a part belongs to: one that names this use, else one that names the part in every use. */
  function themeOf(links, use, part) {
    const all = (links && links.themes) || [];
    const holds = function (name) { return all.find(function (one) { return one.parts.indexOf(name) >= 0; }); };
    return holds(use + '/' + part) || holds(part) || null;
  }

  /* ---------------------------------------------------------- connections */

  function kindEntry(kind) {
    if (KIND[kind]) return KIND[kind];
    const words = upper(String(kind || 'related').replace(/-/g, ' '));
    return { label: words, joins: 'is linked to', perhaps: 'may be linked to' };
  }
  /** A disputed link must not read as a settled one, even in its smallest label. */
  function kindOf(link) {
    const entry = kindEntry(link.kind), sure = link.certainty === 'sourced' || link.certainty === 'attributed';
    return sure ? entry.label : 'Perhaps: ' + lower(entry.label);
  }
  function ends(link) {
    const kind = kindEntry(link.kind), sure = link.certainty === 'sourced' || link.certainty === 'attributed';
    const name = function (end) {
      const at = (end.at || [])[0];
      return at ? E('a', { href: address('time', { use: at[0], at: at[1] }) }, end.label) : E('b', {}, end.label);
    };
    return E('p', { class: 'mass-ends' }, name(link.from), ' ',
      E('span', { class: 'mass-joins' }, kind.arrow && sure ? E('span', { 'aria-hidden': 'true' }, '→ ') : null, sure ? kind.joins : kind.perhaps),
      ' ', name(link.to));
  }
  /** What is claimed, how sure it is and what it does not prove stand together. */
  function linkCard(id, links, told) {
    const link = links.links[id];
    if (!link) return null;
    const read = links.texts.filter(function (one) { return one.relationship_ids.indexOf(id) >= 0; });
    const chains = links.chains.filter(function (one) { return one !== told && one.links.indexOf(id) >= 0; });
    return E('article', { class: 'mass-link is-' + link.certainty },
      E('p', { class: 'mass-kind' }, kindOf(link), E('span', { class: 'mass-sure' }, CERTAINTY[link.certainty])),
      E('h3', {}, link.label), ends(link),
      link.basis ? E('p', {}, sentence(link.basis)) : null,
      link.scope ? E('p', { class: 'mass-quiet' }, 'What is meant: ' + sentence(lower(link.scope))) : null,
      link.limitations ? E('p', { class: 'mass-limit' }, E('b', {}, 'What this does not prove. '), sentence(link.limitations)) : null,
      foldout('How we know', { class: 'mass-how' }, sources(link.sources)),
      !read.length && !chains.length ? null : E('p', { class: 'mass-onward' },
        read.map(function (one) { return E('a', { href: address('connections', { text: one.id }) }, 'Read the words: ' + one.title); }),
        chains.map(function (one) {
          return E('a', { href: address('connections', { chain: one.id, step: one.links.indexOf(id) ? one.links.indexOf(id) + 1 : '' }) }, 'Follow it: ' + one.title);
        })));
  }

  /* --------------------------------------------------------- through time */

  function timePage(index) {
    const byUse = new Map(index.uses.map(function (use) { return [use.id, use]; }));
    let links = null, asked = false, hydrateLinks = null;

    async function draw(state) {
      const wanted = byUse.get(state.use || index.default_use), brief = wanted || byUse.get(index.default_use);
      const use = Object.assign({}, brief, await load(brief.path));
      if (latest !== state) return;  // another choice was made while this one loaded
      show(state, use, state.use && !wanted ? 'the Roman Mass' : '');
      if (index.mass_links_path && !links && !asked) {
        asked = true;
        load(index.mass_links_path).then(function (data) {
          links = data;
          if (hydrateLinks) hydrateLinks();
        }).catch(function () { asked = false; });
      }
    }

    function show(state, use, lost) {
      const parts = new Map(use.parts.map(function (part) { return [part.id, part]; }));
      const part = parts.has(state.part) ? state.part : '';
      if (state.part && !part) lost = lost || 'the whole Mass';
      const span = years(state);
      if ((state.from && span[0] === null) || (state.to && span[1] === null)) lost = lost || 'every year';
      const fits = function (event) {
        const year = yearOf(event);
        return (span[0] === null || (year !== null && year >= span[0])) && (span[1] === null || (year !== null && year <= span[1])) &&
          (!part || event.changes.some(function (one) { return one.part === part; }));
      };
      const rows = use.events.filter(fits);
      const seats = rows.flatMap(function (event) {
        return Array.from(new Set(event.changes.map(function (one) { return one.part; }))).filter(function (id) { return !part || id === part; })
          .map(function (id) { return event.id + '.' + id; });
      });
      const first = seats.indexOf(use.open) >= 0 ? use.open : part || span[0] !== null || span[1] !== null ? seats[seats.length - 1] : seats[0];
      let at = state.at;
      if (at && at !== 'none' && seats.indexOf(at) < 0) {
        const whole = seats.find(function (seat) { return seat.indexOf(at + '.') === 0; });  // a link to the reform alone
        if (!whole && use.events.every(function (event) { return at.indexOf(event.id) !== 0; })) lost = lost || use.called;
        at = whole || '';
      }
      const chosen = at || first || '';
      const now = { use: use.id === index.default_use ? '' : use.id, part: part, at: at && at !== first ? at : '',
        from: span[0] === null ? '' : String(span[0]), to: span[1] === null ? '' : String(span[1]), events: '' };
      // Shown in the whole history, hidden while one part of the Mass is read; the address keeps another choice.
      const church = state.events ? state.events === '1' : !part;
      now.events = church === !part ? '' : church ? '1' : '0';
      const lives = (use.life || []).filter(function (event) {
        const year = yearOf(event);
        return (span[0] === null || (year !== null && year >= span[0])) && (span[1] === null || (year !== null && year <= span[1]));
      });
      const life = church ? lives : [];
      const move = function (change, step) { return go(Object.assign({}, now, change), step); };
      const pick = function (seat) { focus = seat; return move({ at: seat }, true); };
      const dot = chosen.indexOf('.'), openId = chosen.slice(0, dot), openPart = chosen.slice(dot + 1);
      const opened = rows.find(function (event) { return event.id === openId; });
      const ends_ = use.events.filter(function (event) { return event.date; });
      // Whose Mass this is comes first: a name such as “Canons and knights” does not say it.
      heading('How the Mass changed' + (use.id === index.default_use ? '' : ': ' + use.title), (use.about ? use.about + ' ' : '') +
        'Each mark is a change recorded between ' + bare(ends_[0]) + ' and ' + bare(ends_[ends_.length - 1]) +
        (width === 'phone' ? '. Tap one to see what it was.' : '. Read across for one reform, down for one part.'));

      const used = new Set(use.events.flatMap(function (event) { return event.changes.map(function (one) { return one.state; }); }));
      const key = E('ul', { class: 'mass-key', 'aria-label': 'What the marks mean' }, index.states.filter(function (one) { return used.has(one.id); })
        .map(function (one) { return E('li', {}, mark(one.id), one.label); }), life.length ? E('li', {}, mark('church'), CHURCH) : null);
      const tools = E('div', { class: 'mass-tools' },
        choice('Church or rite', use.id, grouped(index.uses, 'group', function (one) { return [one.id, one.title]; }), function (value) {
          move({ use: value === index.default_use ? '' : value, part: '', at: '', from: '', to: '', events: '' }, true);
        }, { 'data-k': 'use' }),
        choice('Part of the Mass', part, [{ options: [['', 'The whole Mass']] }].concat(grouped(use.parts, 'group', function (one) { return [one.id, one.name]; })),
          function (value) { focus = 'part'; move({ part: value, at: '', events: '' }, true); }, { 'data-k': 'part' }),
        !(use.life || []).length ? null : E('label', { class: 'mass-tick' }, E('input', { type: 'checkbox', checked: church, 'data-k': 'events',
          onchange: function (event) { focus = 'events'; const on = event.target.checked; move({ events: on === !part ? '' : on ? '1' : '0' }); } }), 'Show Church events'),
        yearsForm(now, move), anew(now));
      const themeSlot = part ? E('span', { class: 'mass-links-theme' }) : null;
      const relatedSlot = E('div', { class: 'mass-links-related' });
      const detailSlots = [];
      const fillLinks = function () {
        if (!links || latest !== state) return;
        if (themeSlot) {
          themeSlot.replaceChildren();
          const theme = themeOf(links, use.id, part);
          if (theme) add(themeSlot, [' ', E('a', { href: address('connections', { theme: theme.id }) }, 'In every rite: ' + theme.title)]);
        }
        relatedSlot.replaceChildren();
        add(relatedSlot, [related(use, part)]);
        detailSlots.forEach(function (entry) {
          entry.slot.replaceChildren();
          add(entry.slot, detailLinks(use, entry.event, entry.partId));
        });
      };
      hydrateLinks = fillLinks;
      const said = part ? E('p', { class: 'mass-count' }, parts.get(part).name + ': ' + count(rows.length, 'date', 'dates') + ' of ' + use.events.length + ' record something here. ',
        button('Show the whole Mass', function () { move({ part: '', at: chosen === first ? '' : chosen, events: '' }, true); }), themeSlot) : null;
      const foot = [
        E('p', { class: 'mass-note' }, 'A blank means that we have recorded no change there. It does not prove that nothing changed. ' +
          'The rows are set in the order of their dates. Nothing here claims that one book was copied from another.'),
        relatedSlot, remainder(use)
      ];
      const body = [lost ? notHere(lost) : null, tools];
      if (!rows.length) {
        put(body.concat([E('p', { class: 'mass-head' }, 'We have recorded no change in those years.'), foot]));
        fillLinks();
        return;
      }
      if (width === 'phone') {
        put(body.concat([foldout('What the marks mean', { class: 'mass-how' }, key), said, list(use, rows, life, part, chosen, pick, move, detailSlots), foot]));
        fillLinks();
        return;
      }
      const card = opened ? detail(use, opened, openPart, seats, pick, parts, detailSlots) : null;
      const wide = width === 'wide';
      put(body.concat([key, said, E('div', { class: 'mass-split' },
        E('div', { class: 'mass-main' }, table(use, rows, life, part, opened, openPart, pick, move, wide ? null : card), wide ? foot : null),
        wide && card ? E('aside', { class: 'mass-card mass-side', 'aria-label': 'The chosen change', tabindex: '-1' }, card) : null), wide ? null : foot]));
      fillLinks();
    }

    // `after 1244` and `about 780–800` open at the year; a century stays a century.
    const bare = function (event) { return !event ? '' : /century/.test(event.when) ? 'the ' + event.when : String(yearOf(event)); };

    function table(use, rows, life, part, opened, openPart, pick, move, inline) {
      const groups = [];
      use.parts.forEach(function (one) {
        const last = groups[groups.length - 1];
        if (last && last[0] === one.group) last[1] += 1; else groups.push([one.group, 1]);
      });
      const edge = function (n) { return n === 0 || use.parts[n - 1].group !== use.parts[n].group; };
      const head = E('thead', {},
        E('tr', { class: 'mass-groups' }, E('td', { colspan: 2 }), groups.map(function (one) { return E('th', { colspan: one[1], scope: 'colgroup' }, E('span', {}, divided(one[0]))); })),
        E('tr', { class: 'mass-parts' }, E('td', { colspan: 2 }), use.parts.map(function (one) {
          return E('th', { scope: 'col' }, E('button', { type: 'button', 'aria-pressed': String(one.id === part), 'data-k': 'part-col:' + one.id, title: one.original || null,
            onclick: function () { focus = 'part-col:' + one.id; move({ part: one.id === part ? '' : one.id, at: '', events: '' }, true); } }, E('span', {}, one.name)), E('span', { class: 'mass-print', 'aria-hidden': 'true' }, one.name));
        })));
      const body = E('tbody', {});
      const labels = new Map(index.states.map(function (one) { return [one.id, one.label]; }));
      // A Church event has no part and no button in the table: a thin line in its place by date.
      const waiting = life.slice();
      const quiet = function (before) {
        while (waiting.length && (!before || comesFirst(waiting[0], before))) {
          const event = waiting.shift();
          body.append(E('tr', { class: 'mass-life' }, E('td', { class: 'mass-when' }, E('span', { title: event.dated || null }, shortWhen(event.when))),
            E('td', { colspan: use.parts.length + 1 }, churchLine(event))));
        }
      };
      const longest = Math.max.apply(null, rows.concat(life).map(function (row) { return shortWhen(row.when).length; }));
      rows.forEach(function (event, n) {
        const gap = part ? '' : gapBefore(rows[n - 1], event);
        if (gap) body.append(E('tr', { class: 'mass-gap' }, E('td'), E('td', { colspan: use.parts.length + 1 }, gap)));
        quiet(event);
        const row = E('tr', { class: event === opened ? 'is-open' : null },
          E('td', { class: 'mass-when' }, E('span', { title: event.dated || null }, shortWhen(event.when))),
          E('th', { scope: 'row', title: event.title + (event.who ? ', ' + event.who : '') }, E('span', {}, event.title)),
          use.parts.map(function (one, m) {
            const held = event.changes.filter(function (change) { return change.part === one.id; });
            const cell = E('td', { class: [edge(m) ? 'is-edge' : '', one.id === part ? 'is-part' : ''].join(' ').trim() || null });
            if (!held.length) return cell;
            const states = Array.from(new Set(held.map(function (change) { return change.state; }))), on = event === opened && one.id === openPart;
            const say = held.map(function (change) { return labels.get(change.state) + '. ' + told(change); }).join(' ');
            cell.append(E('button', {
              type: 'button', class: states.length > 2 ? 'is-many' : null, 'aria-pressed': String(on), tabindex: on ? 0 : -1, 'data-k': event.id + '.' + one.id,
              'aria-label': event.when + ', ' + one.name + '. ' + say, onclick: function () { pick(event.id + '.' + one.id); },
              onmouseenter: function (moved) { showTip(moved.currentTarget, tipText(one.name, held)); },
              onmouseleave: scheduleHideTip,
              onfocus: function (focused) { showTip(focused.currentTarget, tipText(one.name, held)); },
              onfocusin: function (focused) { showTip(focused.currentTarget, tipText(one.name, held)); },
              onblur: function (blurred) { if (!tipHovered && tipOwner === blurred.currentTarget) hideTip(); else scheduleHideTip(); }
            }, states.map(mark)));
            return cell;
          }));
        body.append(row);
        if (event === opened && inline) body.append(E('tr', { class: 'mass-inline' }, E('td', { colspan: use.parts.length + 2 }, E('div', { class: 'mass-card' }, inline))));
      });
      quiet(null);
      const made = E('table', { class: 'mass-grid', style: '--when:' + (longest * .52 + .6).toFixed(1) + 'rem;--parts:' + use.parts.length },
        E('caption', { class: 'visually-hidden' }, 'Changes to each part of ' + use.called + ', by date. The arrow keys move between marks; Enter opens one.'),
        E('colgroup', {}, E('col', { class: 'when' }), E('col', { class: 'what' }), use.parts.map(function () { return E('col'); })), head, body);
      if (!body.querySelector('td > button[tabindex="0"]')) { const one = body.querySelector('td > button'); if (one) one.tabIndex = 0; }
      arrows(made);
      return E('div', { class: 'mass-scroll' }, made);
    }

    const comesFirst = function (a, b) { const x = yearOf(a), y = yearOf(b); return x !== null && (y === null || x < y); };
    const churchLine = function (event) {
      return [mark('church'), E('a', { href: record('timeline', '', '#stage=' + encodeURIComponent(event.stage)), title: event.about || null }, event.title),
        E('span', { class: width === 'phone' ? 'mass-quiet' : 'visually-hidden' }, ' ' + CHURCH + '.')];
    };

    function list(use, rows, life, part, chosen, pick, move, detailSlots) {
      const parts = new Map(use.parts.map(function (one) { return [one.id, one]; }));
      const out = E('ol', { class: 'mass-list' }), waiting = life.slice();
      const quiet = function (before) {
        while (waiting.length && (!before || comesFirst(waiting[0], before))) {
          const event = waiting.shift();
          out.append(E('li', { class: 'mass-life' }, E('p', { class: 'mass-when' }, event.when), E('p', {}, churchLine(event))));
        }
      };
      rows.forEach(function (event, n) {
        const gap = part ? '' : gapBefore(rows[n - 1], event);
        if (gap) out.append(E('li', { class: 'mass-gap' }, gap));
        quiet(event);
        const touched = new Set(event.changes.map(function (one) { return one.part; }));
        const ids = Array.from(touched).filter(function (id) { return !part || id === part; });
        out.append(E('li', {}, E('h2', {}, event.title), E('p', { class: 'mass-when' }, [fullWhen(event), event.who].filter(Boolean).join(' · ')),
          E('div', { class: 'mass-where', 'aria-hidden': 'true' }, use.parts.map(function (one, m) {
            return E('i', { class: [touched.has(one.id) ? 'on' : '', m && use.parts[m - 1].group !== one.group ? 'gap' : ''].join(' ').trim() || null });
          })),
          ids.map(function (id) {
            const seat = event.id + '.' + id, open = seat === chosen, held = event.changes.filter(function (one) { return one.part === id; });
            return [E('button', { type: 'button', class: 'mass-change', 'aria-expanded': String(open), 'data-k': seat,
              onclick: function () { if (open) { focus = seat; move({ at: 'none' }); } else pick(seat); } },
              E('span', { class: 'mass-marks' }, Array.from(new Set(held.map(function (one) { return one.state; }))).map(mark)),
              E('span', {}, E('b', {}, parts.get(id).name + '. '), open ? '' : held.map(told).join(' '))),
              open ? E('div', { class: 'mass-card' }, detail(use, event, id, null, pick, parts, detailSlots)) : null];
          })));
      });
      quiet(null);
      return out;
    }

    function detailLinks(use, event, partId) {
      if (!links) return [];
      const out = [];
      const near = Object.keys(links.links).filter(function (id) {
        const link = links.links[id], here = links.parts[use.id + '/' + partId] || [];
        const elsewhere = Object.values(links.parts).some(function (ids) { return ids.indexOf(id) >= 0; });
        return [link.from, link.to].some(function (end) { return (end.at || []).some(function (at) { return at[0] === use.id && at[1] === event.id; }); }) &&
          (here.indexOf(id) >= 0 || !elsewhere);
      });
      if (near.length) out.push(E('section', { class: 'mass-near' }, E('h3', {}, 'Shared with another book'), near.map(function (id) { return linkCard(id, links); })));
      const told = links.stories.filter(function (one) {
        return one.steps.some(function (step) { return step.use === use.id && step.at === event.id + '.' + partId; });
      });
      const theme = themeOf(links, use.id, partId);
      if (told.length || theme) {
        out.push(E('p', { class: 'mass-onward' },
          told.map(function (one) { return E('a', { href: address('connections', { story: one.id }) }, 'Part of a longer story: ' + one.title); }),
          theme ? E('a', { href: address('connections', { theme: theme.id }) }, 'In every rite: ' + theme.title) : null));
      }
      return out;
    }

    function detail(use, event, partId, seats, pick, parts, detailSlots) {
      const part = parts.get(partId), labels = new Map(index.states.map(function (one) { return [one.id, one.label]; }));
      const held = event.changes.filter(function (one) { return one.part === partId; });
      const seat = seats ? seats.indexOf(event.id + '.' + partId) : -1;
      const out = seats ? [E('p', { class: 'mass-when' }, [fullWhen(event), event.who].filter(Boolean).join(' · ')), E('h2', {}, event.title)] : [];
      // Where a sentence and a compared passage tell the same change, they are told once.
      const read = held.find(function (one) { return one.compare; });
      const mate = read && held.find(function (one) { return one !== read && one.state === read.state && one.says && !one.reported; });
      held.forEach(function (change) {
        if (mate && change === read) return;
        out.push(oneChange(use, event, change === mate ? Object.assign({}, change, { compare: read.compare }) : change, part, labels));
      });
      if (event.named) {
        out.push(E('p', { class: 'mass-act' }, 'The act: ', event.act ? E('a', { href: record('map', event.act.split('/')[0], '#station=' + event.act.split('/')[1]) }, event.named) : event.named, '.'));
      }
      if (event.dated && event.dated !== event.when) out.push(E('p', { class: 'mass-quiet' }, 'Our record dates it: ' + sentence(event.dated)));
      const linkSlot = E('div', { class: 'mass-links-detail' });
      if (detailSlots) detailSlots.push({ slot: linkSlot, event: event, partId: partId });
      out.push(linkSlot);
      if (seats && seats.length > 1) {
        out.push(E('div', { class: 'mass-pager' },
          seat > 0 ? button('Earlier change', function () { pick(seats[seat - 1]); }) : E('span'),
          seat < seats.length - 1 ? button('Later change', function () { pick(seats[seat + 1]); }) : E('span')));
      }
      return out;
    }

    function oneChange(use, event, change, part, labels) {
      const box = E('section', { class: 'mass-one' });
      box.append(E('h3', {}, mark(change.state), E('span', {}, part.name + ': ' + lower(labels.get(change.state)))));
      if (change.reported) box.append(E('p', { class: 'mass-head' }, 'Reported; not confirmed.'));
      else if (change.says) box.append(E('p', { class: 'mass-head' }, change.says));
      else if (change.state === 'base') box.append(E('p', { class: 'mass-head' }, 'We have read this book’s own words here. The later books below are compared with it.'));
      const quote = function (term, text) { return text ? [E('dt', {}, term), E('dd', {}, text)] : null; };
      const pair = change.before || change.after ? E('dl', { class: 'mass-before' }, quote('Before', change.before), quote('After', change.after)) : null;
      if (pair && !change.compare) box.append(pair);
      else if (change.states) box.append(E('dl', { class: 'mass-before' }, quote('Our record', change.states)));
      if (change.compare) box.append(reading(use, change));
      const from = change.key.split(':')[0], act = from === 'act' ? change.key.slice(4).split('#')[0].split('/') : null;
      box.append(foldout('How we know', { class: 'mass-how' },
        E('p', {}, BASIS[change.basis] || ''), change.compare ? pair : null, sources(change.sources),
        change.before_at || change.after_at ? E('p', {}, [change.before_at && 'Before: ' + sentence(change.before_at), change.after_at && 'After: ' + sentence(change.after_at)].filter(Boolean).join(' ')) : null,
        change.items ? [E('p', {}, 'The texts concerned:'), E('ul', { class: 'mass-items' }, change.items.map(function (one) {
          return E('li', {}, one.slot && one.slot !== one.name ? upper(one.slot) : one.name, one.note ? ': ' + one.note : null);
        }))] : null,
        change.limits ? E('p', {}, E('b', {}, 'What this does not show. '), sentence(change.limits)) : null,
        change.transition ? E('p', {}, E('a', { href: record('timeline', '', '#transition=' + encodeURIComponent(change.transition)) }, 'Open the full record')) :
          act ? E('p', {}, E('a', { href: record('map', act[0], '#station=' + act[1]) }, 'Open the full record')) : null));
      return box;
    }

    /** The passage itself, with its differences marked, when both books are here to read. */
    function reading(use, change) {
      const box = E('div', { class: 'mass-reading' });
      const shelfId = change.compare[0], elder = change.compare[1], name = change.compare[2], paths = change.compare[3];
      const onward = function (path) { return address('books', { use: use.id === index.default_use ? '' : use.id, books: elder + ',' + name, prayer: path }); };
      if (!index.mass_texts_path) {
        box.append(E('p', {}, E('a', { href: onward(paths[0]) }, 'Read the two books side by side')));
        return box;
      }
      load(index.mass_texts_path).then(function (all) {
        return load(all.shelves.find(function (one) { return one.id === shelfId; }).path);
      }).then(function (shelf) {
        const names = new Map(shelf.parts.map(function (one) { return [one.id, one]; }));
        const books = new Map(shelf.books.map(function (one) { return [one.id, one]; }));
        const rows = paths.map(function (path) { return [path, merged(shelf, elder, name, path)]; }).filter(function (row) { return row[1] && row[1].words; });
        const notice = rows.length ? fontNotice(shelf.lang) : null;
        if (notice) box.append(notice);
        rows.forEach(function (row, n) {
          const title = names.get(row[0]) || { name: row[0] };
          box.append(foldout(E('span', {}, E('span', { lang: title.lang || null }, title.name), ': ' + differ(row[1].words)), { class: 'mass-passage', open: rows.length < 3 || !n },
            passage(row[1], { lang: shelf.lang, other: books.get(elder).name })));
        });
        if (rows.length) box.append(E('p', { class: 'mass-quiet' }, 'Struck through: only in ' + books.get(elder).name + '. Underlined: only in ' + books.get(name).name + '.'));
        box.append(E('p', {}, E('a', { href: onward(rows.length ? rows[0][0] : paths[0]) }, 'Read the two books side by side')));
      }).catch(function () { box.append(E('p', {}, E('a', { href: onward(paths[0]) }, 'Read the two books side by side'))); });
      return box;
    }

    function related(use, part) {
      if (!links) return null;
      const all = Array.from(new Set(use.parts.filter(function (one) { return !part || one.id === part; })
        .flatMap(function (one) { return links.parts[use.id + '/' + one.id] || []; })));
      if (!all.length) return null;
      if (!part) {
        return E('section', { class: 'mass-related' }, E('h2', {}, 'Shared with other books'), E('ul', { class: 'mass-lines' }, use.parts.filter(function (one) {
          return links.parts[use.id + '/' + one.id];
        }).map(function (one) {
          return E('li', {}, E('a', { href: address('connections', { part: use.id + '/' + one.id }) }, one.name), ' ',
            E('small', {}, count(links.parts[use.id + '/' + one.id].length, 'connection')));
        })));
      }
      return E('section', { class: 'mass-related' }, E('h2', {}, 'Shared with other books'), E('div', { class: 'mass-links' }, all.map(function (id) { return linkCard(id, links); })));
    }

    /** What is recorded but not yet placed, and what is not known at all. */
    function remainder(use) {
      return E('section', { class: 'mass-rest' },
        use.unplaced.length ? foldout('Recorded, but not yet placed in the table (' + use.unplaced.length + ')', { class: 'mass-how' }, E('ul', {}, use.unplaced.map(function (one) {
          const act = one.act ? one.act.split('/') : null;
          return E('li', {}, E('a', { href: act ? record('map', act[0], '#station=' + act[1]) : record('timeline', '', '#transition=' + encodeURIComponent(one.transition)) }, one.title),
            act ? ': ' + sentence(one.component) + (one.after ? ' ' + sentence(one.after) : '') : '. Before: ' + sentence(one.before) + ' After: ' + sentence(one.after));
        }))) : null,
        use.gaps.length ? foldout('What we do not have for ' + use.called, { class: 'mass-how' }, E('ul', {}, use.gaps.map(function (one) {
          return E('li', {}, E('b', {}, one.period + '. '), sentence(one.missing));
        }))) : null);
    }

    return { read: readTime, draw: draw };
  }

  /* --------------------------------------------------------- side by side */

  function booksPage(index, shelves) {
    const byUse = new Map(index.uses.map(function (use) { return [use.id, use]; }));
    const words = function (n) { return n === 0 ? 'q0' : n === 1 ? 'q1' : n <= 4 ? 'q2' : n <= 15 ? 'q3' : 'q4'; };
    let shelfSwitchToken = 0;

    async function draw(state) {
      const asked = state.books ? state.books.split(',').filter(Boolean) : [];
      const use = byUse.get(state.use);
      let lost = state.use && !use ? 'the Order of Mass in Latin books' : '';
      let row = asked.length ? shelves.find(function (one) { return asked.every(function (id) { return one.uses.indexOf(id.split('/')[0]) >= 0; }); }) : null;
      if (asked.length && !row) lost = 'the Order of Mass in Latin books';
      if (!row && use) row = shelves.find(function (one) { return one.id === use.shelves[0]; });
      if (!row && use && !use.shelves.length) lost = lost || 'the Order of Mass in Latin books. We have not yet read two books of ' + use.called;
      row = row || shelves[0];
      const shelf = await load(row.path);
      if (latest === state) show(state, row, shelf, use, asked, lost);
    }

    function show(state, row, shelf, use, asked, lost) {
      const books = new Map(shelf.books.map(function (one) { return [one.id, one]; }));
      const own = shelf.books.filter(function (one) { return use && (use.reads || []).indexOf(one.use) >= 0; });
      const base = books.get(shelf.base) || shelf.books[0];
      // The pair a reader first meets has read the part that most books have.
      const readIn = function (book, name) { return shelf.parts.some(function (one) { return one.group === name && shelf.texts[book][one.id]; }); };
      const known = Array.from(new Set(shelf.parts.map(function (one) { return one.group; })));
      const spread = known.map(function (name) { return shelf.books.filter(function (one) { return readIn(one.id, name); }).length; });
      const core = known[spread.indexOf(Math.max.apply(null, spread))];
      const kin = own.length ? own : shelf.books.filter(function (one) { return one.use === base.use; });
      const sure = kin.filter(function (one) { return readIn(one.id, core); }), line = sure.length ? sure : kin;
      const standard = line.length > 1 ? [line[0].id, line[line.length - 1].id]
        : line[0].id === base.id ? [base.id, shelf.books.find(function (one) { return one.id !== base.id; }).id] : [base.id, line[0].id];
      let chosen = asked.filter(function (id, n) { return books.has(id) && asked.indexOf(id) === n; }).slice(0, 4);
      if (asked.length && chosen.length !== Math.min(4, asked.length)) lost = lost || shelf.title;
      if (chosen.length === 1) chosen.push(chosen[0] === standard[0] ? standard[1] : standard[0]);
      if (!chosen.length) chosen = standard;
      const left = chosen[0], options = { spell: Boolean(state.spell), rubrics: Boolean(state.rubrics), lang: shelf.lang };
      const marked = shelf.marked;
      const has = function (book, path) { return Boolean(shelf.texts[book][path]); };
      const only = function (path) { return shelf.books.every(function (one) { return !has(one.id, path) || !cells(shelf.texts[one.id][path]).some(function (c) { return c.kind === 'p'; }); }); };
      // A book is compared where both were read. Of a section nobody read in it, nothing is said.
      const wasRead = function (book, path) { return Object.keys(shelf.texts[book]).some(function (one) { return one.split('/')[0] === path.split('/')[0]; }); };
      const worth = shelf.parts.filter(function (one) { return options.rubrics || !only(one.id); });
      const paths = worth.filter(function (one) { return has(left, one.id) || one.id === state.prayer; });
      // A long book is shown one part of the Mass at a time, first the part that most of the books have.
      const hasGroup = function (book, name) { return paths.some(function (one) { return one.group === name && has(book, one.id); }); };
      const groups = paths.length > 24 ? Array.from(new Set(paths.map(function (one) { return one.group; }))) : [''];
      const reach = groups.map(function (name) { return name ? shelf.books.filter(function (one) { return hasGroup(one.id, name); }).length : 0; });
      const home = groups[reach.indexOf(Math.max.apply(null, reach))];
      const beyond = shelf.books.map(function (one) { return { book: one, more: worth.filter(function (path) { return has(one.id, path.id) && !has(left, path.id); }).length }; })
        .filter(function (one) { return one.more > 5; }).sort(function (a, b) { return b.more - a.more; }).slice(0, 3);
      const tally = function (book, path) {
        if (!has(book, path)) return wasRead(book, path) ? null : undefined;
        if (!has(left, path)) return undefined;
        const found = merged(shelf, left, book, path);
        return { shown: found.words + (options.rubrics ? found.rules : 0) + (options.spell ? found.spelling : 0), found: found };
      };
      const inGroup = function (name) { return name ? paths.filter(function (one) { return one.group === name; }) : paths; };
      const firstOf = function (name, book) {
        const list = inGroup(name), differs = function (one) { const got = tally(book, one.id); return got && got.shown; };
        return (list.find(function (one) { return one.lang && differs(one); }) || list.find(differs) || list.find(function (one) { return has(book, one.id); }) || list[0]).id;
      };
      const firstPath = firstOf(home, chosen[1]);
      // `all` is every prayer; `canon/all` is every prayer of the part to which the canon belongs.
      const section = (/^(.+)\/all$/.exec(state.prayer) || [])[1], ofSection = section && paths.find(function (one) { return one.id.split('/')[0] === section; });
      const every = state.prayer === 'all' || Boolean(ofSection);
      const single = !every && paths.find(function (one) { return one.id === state.prayer; });
      const group = home && (ofSection || single || { group: home }).group, shown = inGroup(group);
      const allOf = !group || group === home ? 'all' : shown[0].id.split('/')[0] + '/all';
      const prayer = every ? allOf : single ? single.id : firstPath;
      if (state.prayer && prayer !== state.prayer) lost = lost || shelf.title;
      const implied = use && use.shelves.indexOf(shelf.id) >= 0 ? use.id : '';
      // The pair a reader gets unasked is left out of the address.
      const brief = function (ids) { return ids === standard.join() && (implied || shelf.id === shelves[0].id) ? '' : ids; };
      const now = { use: implied && implied !== index.default_use ? implied : '', books: brief(chosen.join()), prayer: prayer === firstPath ? '' : prayer,
        spell: state.spell, rubrics: state.rubrics };
      const move = function (change, step) { return go(Object.assign({}, now, change, 'books' in change ? { books: brief(change.books) } : {}), step); };
      const parts = new Map(shelf.parts.map(function (one) { return [one.id, one]; }));
      heading('One prayer, ' + spelled(shelf.books.length) + ' books', shelf.about + ' A number counts the words that differ from ' + books.get(left).name + '.');

      const onShelf = grouped(shelf.books.map(function (one) { return { group: '', id: one.id, name: one.name }; }), 'group', function (one) { return [one.id, one.name]; });
      const setBase = function (value) { focus = 'base'; move({ books: [value].concat(chosen.slice(1).filter(function (id) { return id !== value; })).concat(chosen.indexOf(value) > 0 ? [left] : []).slice(0, 4).join() }, true); };
      const tools = E('div', { class: 'mass-tools' },
        choice('Which prayers', shelf.id, [{ options: shelves.map(function (one) { return [one.id, one.title]; }) }], function (value) {
          const target = shelves.find(function (one) { return one.id === value; });
          if (!target) return;
          const to = (target.default_use && byUse.get(target.default_use))
            || index.uses.find(function (one) {
              return one.shelves && one.shelves.length === 1 && one.shelves[0] === value
                && Array.isArray(target.uses) && target.uses.some(function (u) { return (one.reads || []).indexOf(u) >= 0; });
            });
          focus = 'shelf';
          const token = ++shelfSwitchToken;
          if (to) go({ use: to.id === index.default_use ? '' : to.id, spell: state.spell, rubrics: state.rubrics }, true);
          else load(target.path).then(function (data) {
            if (token !== shelfSwitchToken || latest !== state) return;
            go({ books: data.books.slice(0, 2).map(function (one) { return one.id; }).join(), spell: state.spell, rubrics: state.rubrics }, true);
          }).catch(failed);
        }, { 'data-k': 'shelf' }),
        choice('Compare with', left, onShelf, setBase, { 'data-k': 'base' }),
        group ? choice('Part of the Mass', group, [{ options: groups.map(function (name) { return [name, name]; }) }], function (value) {
          focus = 'group';
          const kept = chosen.slice(1).filter(function (id) { return hasGroup(id, value); }), others = shelf.books.filter(function (one) { return one.id !== left && hasGroup(one.id, value); });
          const next = kept.length ? kept : others.length ? [others[others.length - 1].id] : chosen.slice(1);
          move({ books: [left].concat(next).join(), prayer: firstOf(value, next[0]) }, true);
        }, { 'data-k': 'group' }) : null,
        marked ? tick('Show directions to the priest', 'rubrics') : null, tick('Count spelling and punctuation', 'spell'), anew(now));
      function tick(label, name) {
        return E('label', { class: 'mass-tick' }, E('input', { type: 'checkbox', checked: Boolean(state[name]), 'data-k': name,
          onchange: function (event) { focus = name; move({ [name]: event.target.checked ? '1' : '' }); } }), label);
      }
      const open = function (book, path) {
        focus = book + '|' + path;
        const next = chosen.indexOf(book) > 0 ? chosen : [left, book];
        move({ books: next.join(), prayer: path }, true);
      };
      const also = function (book) {
        focus = 'also|' + book;
        const next = chosen.indexOf(book) > 0 ? chosen.filter(function (id) { return id !== book; }) : chosen.concat([book]);
        if (next.length > 1 && next.length < 5) move({ books: next.join(), prayer: prayer }, true);
      };
      const lead = width === 'phone' ? phone() : overview();
      const note = E('p', { class: 'mass-note' }, 'These books are set in the order of their dates. Nothing here claims that one was copied from another, and a date says when the book was made, not when its wording began. ' +
        (marked ? options.rubrics ? '' : 'Directions to the priest and signs of the cross are left out of the count.'
          : 'In these texts the directions to the priest are not marked apart, so they are counted with the prayers.'));
      const read = E(width === 'wide' && chosen.length === 2 ? 'aside' : 'section', { class: 'mass-card mass-side', 'aria-label': 'The chosen prayer', tabindex: '-1' }, pane());
      put([lost ? notHere(lost) : null, tools, width === 'wide' && chosen.length === 2
        ? E('div', { class: 'mass-split' }, E('div', { class: 'mass-main' }, lead, note, more(), order()), read)
        : E('div', {}, lead, read, note, more(), order())]);

      function more() {
        if (!beyond.length) return null;
        return E('p', { class: 'mass-note mass-onscreen' }, 'More prayers have been read in some books than in ' + books.get(left).name + '. To see them, compare with ',
          beyond.map(function (one, n) { return [n ? ' or ' : '', button(one.book.name, function () { setBase(one.book.id); }, { class: 'mass-plain is-inline' })]; }), '.');
      }
      function saying(book, path) {
        if (book === left) return 'The other books are compared with this one.';
        const got = tally(book, path);
        return got === null ? 'We do not find this prayer here.' : got === undefined ? 'We have not read this part of the book.' : got.shown ? upper(differ(got.shown)) + '.' : 'The same words.';
      }
      function overview() {
        const rows = shelf.books.filter(function (book) { return !group || chosen.indexOf(book.id) >= 0 || hasGroup(book.id, group); });
        const unread = shelf.books.filter(function (book) { return rows.indexOf(book) < 0; });
        const body = E('tbody', {}, rows.map(function (book) {
          const self = book.id === left, on = chosen.indexOf(book.id) > 0;
          return E('tr', { class: self ? 'is-base' : on ? 'is-open' : null },
            E('th', { scope: 'row', title: book.title }, E('span', {}, book.name)),
            E('td', { class: 'mass-also' }, self ? null : E('input', { type: 'checkbox', checked: on, 'data-k': 'also|' + book.id, 'aria-label': 'Read ' + book.name + ' beside ' + books.get(left).name,
              disabled: !on && chosen.length > 3 || on && chosen.length < 3, onchange: function () { also(book.id); } })),
            self ? E('td', { colspan: shown.length, class: 'mass-self' }, 'The other books are compared with this one.') : shown.map(function (one) {
              const got = tally(book.id, one.id), here = on && (one.id === prayer);
              if (got === undefined) return E('td', {}, E('span', { class: 'visually-hidden' }, 'not read'));
              return E('td', {}, E('button', { type: 'button', class: got === null ? 'none' : words(got.shown), 'aria-pressed': String(here), tabindex: here && book.id === chosen[1] ? 0 : -1, 'data-k': book.id + '|' + one.id,
                'aria-label': book.name + ', ' + one.name + ': ' + (got === null ? 'not found in this book' : got.shown ? differ(got.shown) : 'the same words'),
                onclick: function () { open(book.id, one.id); } }, got === null ? 'none' : got.shown ? String(got.shown) : '='));
            }));
        }));
        const made = E('table', { class: 'mass-books' }, E('caption', { class: 'visually-hidden' }, 'How many words of each prayer differ from ' + books.get(left).name + '. The arrow keys move between numbers; Enter opens one.'),
          E('colgroup', {}, E('col', { class: 'what' }), E('col', { class: 'also' }), shown.map(function () { return E('col'); })),
          E('thead', {}, E('tr', {}, E('td'), E('td', { class: 'mass-also' }, E('span', {}, 'Read beside')), shown.map(function (one) {
            return E('th', { scope: 'col', title: one.english || null }, E('span', { lang: one.lang || null }, one.name));
          }))), body);
        if (!body.querySelector('td > button[tabindex="0"]')) { const one = body.querySelector('td > button'); if (one) one.tabIndex = 0; }
        arrows(made);
        return [E('div', { class: 'mass-scroll' }, made), unread.length ? E('p', { class: 'mass-note' }, 'These books have no prayer in this table: ' + unread.map(function (one) { return one.name; }).join('; ') + '.') : null];
      }
      function phone() {
        const path = every ? firstOf(group, chosen[1]) : prayer;
        return [E('div', { class: 'mass-tools' }, choice('Prayer', prayer, [{ options: shown.map(function (one) { return [one.id, one.name]; }).concat([[allOf, 'All of them']]) }],
          function (value) { focus = 'prayer'; move({ prayer: value }, true); }, { 'data-k': 'prayer' })),
        E('ol', { class: 'mass-list' }, shelf.books.filter(function (book) { return !group || chosen.indexOf(book.id) >= 0 || hasGroup(book.id, group); }).map(function (book) {
          const on = chosen.indexOf(book.id) > 0;
          return E('li', {}, book.id === left ? E('p', { class: 'mass-change' }, E('span', {}, E('b', {}, book.name + '. '), saying(book.id, path)))
            : E('button', { type: 'button', class: 'mass-change', 'aria-pressed': String(on), 'data-k': book.id + '|' + path, onclick: function () { open(book.id, path); } },
              E('span', {}, E('b', {}, book.name + '. '), saying(book.id, path))));
        }))];
      }
      function pane() {
        const list = every ? shown.map(function (one) { return one.id; }) : [prayer], at = paths.findIndex(function (one) { return one.id === prayer; });
        const out = [E('p', { class: 'mass-when' }, chosen.map(function (id) { return books.get(id).name; }).join(' · ')), fontNotice(shelf.lang)];
        list.forEach(function (path) {
          const title = parts.get(path);
          out.push(E(every ? 'h3' : 'h2', { lang: title.lang || null }, title.name));
          if (title.english) out.push(E('p', { class: 'mass-quiet' }, sentence(title.english)));
          if (chosen.length === 2) out.push(one(path, chosen[1], true));
          else {
            out.push(E('div', { class: 'mass-columns', style: '--columns:' + chosen.length }, chosen.map(function (id) {
              return E('section', {}, E('h4', {}, books.get(id).name), one(path, id, false));
            })));
          }
        });
        out.push(E('p', { class: 'mass-quiet' }, 'Struck through: only in ' + books.get(left).name + '. Underlined: ' + (chosen.length === 2 ? 'only in ' + books.get(chosen[1]).name : 'not in ' + books.get(left).name) + '.' +
          (options.spell ? ' Dotted: spelled or pointed in another way.' : '')));
        // A word that the book itself does not print is never passed off as its own.
        chosen.forEach(function (id) {
          list.forEach(function (path) {
            const gap = ((shelf.supplied || {})[id] || {})[path], book = books.get(id).name;
            if (gap) out.push(E('p', { class: 'mass-quiet' }, parts.get(path).name + ': ' + (gap[0] === 'lost' ? 'the leaf of ' + book + ' is damaged here. ' : book + ' prints only the first or last words here. ') +
              'We supplied ' + count(gap[1], 'word') + ' from another book, without capitals or points.'));
          });
        });
        out.push(foldout('How we know', { class: 'mass-how' }, E('p', {}, 'We read each book and compared the words. A difference of spelling, capitals or punctuation is not counted unless you ask for it.'),
          E('ul', {}, chosen.map(function (id) {
            const book = books.get(id);
            return E('li', {}, book.title + (book.act ? '. ' : ''), book.act ? E('a', { href: record('map', book.act.split('/')[0], '#station=' + book.act.split('/')[1]) }, 'The act behind it') : null);
          })), E('p', {}, E('a', { href: record('catalogue', '', '') }, 'Every text we have read, with its source'))));
        out.push(E('div', { class: 'mass-pager' }, !every && at > 0 ? button('Earlier prayer', function () { focus = 'pager'; move({ prayer: paths[at - 1].id }, true); }) : E('span'),
          button(every ? 'One prayer at a time' : group ? 'All of this part' : 'All of them', function () { move({ prayer: every ? firstOf(group, chosen[1]) : allOf }, true); }),
          !every && at < paths.length - 1 ? button('Next prayer', function () { focus = 'pager'; move({ prayer: paths[at + 1].id }, true); }) : E('span')));
        return out;
      }
      function one(path, book, says) {
        if (!has(book, path)) return E('p', { class: 'mass-head' }, wasRead(book, path) ? 'We do not find this prayer in ' + books.get(book).name + '.' : 'We have not read this part of ' + books.get(book).name + '.');
        const other = has(left, path) ? left : book, found = merged(shelf, other, book, path);
        const said = other === book && book !== left ? (wasRead(left, path) ? 'We do not find this prayer in ' : 'We have not read this part of ') + books.get(left).name + '.' : says ? saying(book, path) : '';
        return [said ? E('p', { class: 'mass-head' }, said, !options.spell && says && found.spelling ? ' ' + count(found.spelling, 'other differs', 'others differ') + ' only in spelling or punctuation.' : '') : null,
          passage(found, Object.assign({ other: books.get(left).name }, options))];
      }
      /** Where books put the same prayers in another order, the order is drawn. */
      function order() {
        const main = shelf.books.map(function (book) { return { book: book, list: book.order.filter(function (path) { return !only(path); }) }; }).filter(function (one) { return one.list.length; });
        const common = main.length ? main[0].list.filter(function (path) { return main.every(function (one) { return one.list.indexOf(path) >= 0; }); }) : [];
        const strips = new Map();
        main.forEach(function (one) {
          const seen = one.list.filter(function (path) { return common.indexOf(path) >= 0; }), name = seen.join();
          if (!strips.has(name)) strips.set(name, { list: seen, books: [] });
          strips.get(name).books.push(one.book.name);
        });
        if (strips.size < 2) return null;
        const lists = Array.from(strips.values()), reference = lists[0].list;
        const strayed = strays(reference, lists.map(function (one) { return one.list; }));
        return E('section', { class: 'mass-order' }, E('h2', {}, 'The order of the prayers'), E('p', {}, 'The books put these prayers in different places. A prayer that moves is outlined.'),
          lists.map(function (one) {
            return E('div', {}, E('h3', {}, one.books.join(', ')), E('ol', {}, one.list.map(function (path) {
              return E('li', { class: strayed.has(path) ? 'is-moved' : null }, strayed.has(path) ? mark('moved') : null, E('span', { lang: parts.get(path).lang || null }, parts.get(path).name));
            })));
          }));
      }
    }
    return { read: readBooks, draw: draw };
  }
  /** The fewest prayers that must move to turn one order into the others. */
  function strays(reference, lists) {
    const out = new Set();
    lists.forEach(function (list) {
      const at = list.map(function (path) { return reference.indexOf(path); }), best = at.map(function () { return 1; }), from = at.map(function () { return -1; });
      let end = 0;
      at.forEach(function (value, n) {
        for (let m = 0; m < n; m += 1) if (at[m] < value && best[m] + 1 > best[n]) { best[n] = best[m] + 1; from[n] = m; }
        if (best[n] > best[end]) end = n;
      });
      const kept = new Set();
      for (let n = end; n >= 0; n = from[n]) kept.add(n);
      list.forEach(function (path, n) { if (!kept.has(n)) out.add(path); });
    });
    return out;
  }

  /* ------------------------------------------------------ find your Church */

  function churchesPage(index, data) {
    const names = new Map();
    // A name in dispute is searched, and reported when it is what was asked for; it is never a label.
    const common = new Map();
    index.names.forEach(function (row) {
      const into = row.common ? common : names;
      into.set(row.tradition, (into.get(row.tradition) || []).concat(row.names));
    });
    const uses = new Map(index.uses.map(function (use) { return [use.id, use]; }));
    let box = null, field = null;

    function draw(state) {
      heading('Find your Church', 'The Churches in communion with Rome today, and every rite, diocese and religious order whose Mass books we have dated so far.');
      if (!box) {
        box = E('div', { class: 'mass-found' });
        field = E('input', { type: 'search', placeholder: 'Ukrainian, Maronite, Sarum…', maxlength: 120, autocomplete: 'off', oninput: function () {
          T.replaceHash(pairsOf('churches', { q: field.value.trim() })); fill(field.value);
        } });
        put([E('div', { class: 'mass-tools' }, E('label', { class: 'mass-search' }, E('span', {}, 'Church, rite, place or order'), field)), box,
          E('p', { class: 'mass-note' }, 'A list of what we have read, not a list of every Church. Books marked “for comparison” belong to Orthodox and other Churches, and help to read the Catholic ones. ',
            E('a', { href: record('map', '', '') }, 'Map of the rites'), ' · ', E('a', { href: record('timeline', '', '#tradition=all') }, 'Every book by year'))]);
      }
      if (field.value.trim() !== state.q) field.value = state.q;
      fill(state.q);
    }
    const place = function (one) { return one.use ? index.uses.indexOf(one.use) : index.uses.length; };
    function fill(query) {
      const hits = [];
      data.churches.forEach(function (row) {
        const called = names.get(row.id) || [], also = common.get(row.id) || [], use = uses.get(row.use), family = data.families.find(function (one) { return one.id === row.family; });
        const rank = query.trim() ? ranked(query, [row.label].concat(called, also).join(' '), [row.about, row.region, row.place, family && family.label, use && use.title].filter(Boolean).join(' ')) : 1;
        const heard = query.trim() && !ranked(query, row.label, '') ? also.filter(function (name) { return ranked(query, name, ''); }) : [];
        if (rank) hits.push({ row: row, called: called, heard: heard, use: use, rank: rank });
      });
      box.replaceChildren();
      const best = Math.max.apply(null, hits.map(function (one) { return one.rank; }).concat([0]));
      const families = data.families.map(function (family) {
        const own = hits.filter(function (one) { return one.row.family === family.id; });
        own.sort(function (a, b) { return Number(Boolean(a.row.for_comparison)) - Number(Boolean(b.row.for_comparison)) || b.rank - a.rank || place(a) - place(b) || a.row.label.localeCompare(b.row.label); });
        return { label: family.label, rows: own, top: Math.max.apply(null, own.map(function (one) { return one.row.for_comparison ? 0 : one.rank; }).concat([0])) };
      }).filter(function (one) { return one.rows.length; });
      if (query.trim() && best > 1) families.sort(function (a, b) { return b.top - a.top; });
      // First the Churches themselves, with the Mass each has today; then the books.
      const today = data.in_communion.filter(function (one) { return !query.trim() || ranked(query, one.name, [one.group, uses.get(one.use).title].join(' ')); });
      if (today.length) box.append(E('h2', {}, query.trim() ? 'The Mass today' : 'The ' + today.length + ' Churches in communion with Rome, and their Mass today'), E('ul', { class: 'mass-churches' }, today.map(function (one) {
        return E('li', {}, E('a', { class: 'mass-church', href: address('time', { use: one.use === index.default_use ? '' : one.use, at: one.at }) }, one.name), E('p', { class: 'mass-today' }, one.today));
      })));
      if (today.length && !query.trim()) box.append(E('h2', {}, 'Every use we have dated, by rite'));
      families.forEach(function (family) {
        box.append(E(today.length && !query.trim() ? 'h3' : 'h2', {}, family.label), E('ul', { class: 'mass-churches' }, family.rows.map(entry)));
      });
      if (!hits.length && !today.length) box.append(E('p', { class: 'mass-head' }, 'Nothing here is called “' + query.trim() + '”.'), E('p', {}, 'Try a country, a city or an older name.'));
      T.statusLine(hits.length + today.length + ' found');
    }
    function entry(hit) {
      const row = hit.row, use = hit.use;
      const span = row.years && row.years.length ? row.years[0] === row.years[1] ? String(row.years[0]) : row.years[0] + '–' + row.years[1] : '';
      const reads = use && use.shelves.length && row.texts;
      return E('li', {}, E('a', { class: 'mass-church', href: use && !row.for_comparison ? address('time', { use: use.id === index.default_use ? '' : use.id }) : record('timeline', '', '#tradition=' + encodeURIComponent(row.id)) }, row.label),
        hit.called.length ? E('span', { class: 'mass-called' }, ' Also called ' + hit.called.join(', ')) : null,
        hit.heard.length ? E('span', { class: 'mass-called' }, ' Some people call it “' + hit.heard.join('” or “') + '”') : null,
        E('small', {}, [row.place, row.books ? count(row.books, 'dated book or reform', 'dated books and reforms') + (span ? ', ' + span : '') : row.events ? 'We have dates from its life, but not yet a book of its Mass' : 'We know this book, but have not yet read its text',
          row.for_comparison ? 'for comparison' : ''].filter(Boolean).join(' · '),
        reads ? [' · ', E('a', { href: address('books', { use: use.id === index.default_use ? '' : use.id }) }, 'text to read')] : row.texts ? ' · text to read' : null));
    }
    return { read: function (hash) { return { q: hash.get('q') || '' }; }, draw: draw };
  }

  /* --------------------------------------------------- shared between rites */

  function sharedPage(index, links) {
    const placed = Object.keys(links.parts).map(function (key) {
      const bits = key.split('/'), use = index.uses.find(function (one) { return one.id === bits[0]; });
      return { key: key, use: use, part: bits[1] };
    });
    const back = function () { return E('p', { class: 'mass-back' }, E('a', { href: address('connections', {}) }, 'All that the rites share')); };

    async function draw(state) {
      const chain = links.chains.find(function (one) { return one.id === state.chain; });
      const theme = links.themes.find(function (one) { return one.id === state.theme; });
      const story = links.stories.find(function (one) { return one.id === state.story; });
      const family = links.families.find(function (one) { return one.id === state.family; });
      const text = links.texts.find(function (one) { return one.id === state.text; });
      const place = placed.find(function (one) { return one.key === state.part; });
      const lost = (state.theme && !theme) || (state.story && !story) || (state.family && !family) || (state.chain && !chain) || (state.text && !text) || (state.part && !place) ? 'everything the rites share' : '';
      if (theme) return across(state, theme);
      if (story) return thread(story);
      if (family) return relatives(family);
      if (chain) return walk(state, chain);
      if (text) return words(text);
      if (place) return byPart(place);
      return all(lost);
    }
    const from = function (years) { return years.length ? years[0] === years[1] ? years[0] : years[0] + ' to ' + years[1] : ''; };
    const storyLine = function (one) {
      return E('li', {}, E('a', { href: address('connections', { story: one.id }) }, one.title), ' ',
        E('small', {}, count(one.steps.length, 'step') + ', ' + from([one.steps[0].when, one.steps[one.steps.length - 1].when])));
    };
    function all(lost) {
      heading('What the rites share', 'One part of the Mass through every rite, one change through the centuries, and prayers that passed from one book to another.');
      const linked = function (rows, key, small) {
        return E('ul', { class: 'mass-lines' }, rows.map(function (one) {
          const state = {}; state[key] = one.id;
          return E('li', {}, E('a', { href: address('connections', state) }, one.title), ' ', E('small', {}, small(one)));
        }));
      };
      const sections = [
        ['One part of the Mass in every rite', links.themes, function () {
          return E('ul', { class: 'mass-stories' }, links.themes.map(function (one) {
            return E('li', {}, E('h3', {}, E('a', { href: address('connections', { theme: one.id }) }, one.title)), E('p', {}, one.about),
              E('p', { class: 'mass-quiet' }, count(one.changes, 'change') + ' on ' + count(one.uses, 'page') + ', ' + from(one.years)));
          }));
        }],
        ['One change through the centuries', links.stories, function () {
          return links.themes.map(function (theme) {
            const own = links.stories.filter(function (one) { return one.theme === theme.id; });
            return own.length ? [E('h3', { class: 'mass-under' }, theme.title), E('ul', { class: 'mass-lines' }, own.map(storyLine))] : null;
          });
        }],
        ['A prayer from book to book', links.chains, function () { return linked(links.chains, 'chain', function (one) { return one.one_sentence; }); }],
        ['The same prayer in several books', links.texts, function () {
          return linked(links.texts, 'text', function (one) { return one.books.map(function (book) { return book.label; }).join(', '); });
        }],
        ['Which old books belong together', links.families, function () {
          return linked(links.families, 'family', function (one) { return one.books.length + ' books, ' + one.places.length + (one.kind === 'customs' ? ' customs' : ' words'); });
        }],
        ['By page and part', placed, function () {
          return E('ul', { class: 'mass-lines' }, placed.map(function (one) {
            return E('li', {}, E('a', { href: address('connections', { part: one.key }) }, one.use.title + ': ' + partName(one)), ' ', E('small', {}, count(links.parts[one.key].length, 'connection')));
          }));
        }]
      ].filter(function (one) { return one[1].length; }).map(function (one) { return { rows: one[1], title: E('h2', { tabindex: '-1' }, one[0]), name: one[0], body: one[2] }; });
      put([lost ? notHere(lost) : null,
        E('nav', { class: 'mass-onpage', 'aria-label': 'On this page' }, sections.map(function (one) {
          return button(one.name + ' (' + one.rows.length + ')', function () { reach(one.title); });
        })),
        sections.map(function (one) { return [one.title, one.body()]; }),
        E('p', { class: 'mass-note' }, 'Two books that share words need not have copied one another. Only “adopted” and “received” claim that a prayer passed from one to the other, and an arrow is drawn only then.')]);
    }

    /** One part of the Mass through every rite, by year. The rows are those of the pages themselves. */
    async function across(state, theme) {
      const held = await load(theme.path);
      if (latest !== state) return;
      const uses = new Map(index.uses.map(function (one) { return [one.id, one]; })), label = new Map(index.states.map(function (one) { return [one.id, one.label]; }));
      const groups = Array.from(new Set(index.uses.map(function (one) { return one.group; })))
        .filter(function (group) { return held.rows.some(function (row) { return row.seats.some(function (seat) { return uses.get(seat[0]).group === group; }); }); });
      const rite = groups.indexOf(state.rite) >= 0 ? state.rite : '', span = years(state);
      const now = { theme: theme.id, rite: rite, from: span[0] === null ? '' : String(span[0]), to: span[1] === null ? '' : String(span[1]) };
      const move = function (change, step) { return go(Object.assign({}, now, change), step); };
      const rows = held.rows.filter(function (row) {
        const year = yearOf(row);
        return (!rite || row.seats.some(function (seat) { return uses.get(seat[0]).group === rite; })) &&
          (span[0] === null || (year !== null && year >= span[0])) && (span[1] === null || (year !== null && year <= span[1]));
      });
      const stories = links.stories.filter(function (one) { return one.theme === theme.id; });
      heading(theme.title, theme.about + ' Every rite in one line of years.');
      const lists = [];
      rows.forEach(function (row) {
        const year = yearOf(row), name = year === null ? 'Date not known' : ordinal(Math.floor((year - 1) / 100) + 1) + ' century';
        if (!lists.length || lists[lists.length - 1].name !== name) lists.push({ name: name, rows: [], title: E('h2', { class: 'mass-century', tabindex: '-1' }, name) });
        lists[lists.length - 1].rows.push(row);
      });
      put([back(), E('div', { class: 'mass-tools' },
        choice('Part of the Mass', theme.id, [{ options: links.themes.map(function (one) { return [one.id, one.title]; }) }], function (value) {
          focus = 'theme'; move({ theme: value }, true);
        }, { 'data-k': 'theme' }),
        choice('Rites', rite, [{ options: [['', 'All rites']].concat(groups.map(function (one) { return [one, one]; })) }], function (value) {
          focus = 'rite'; move({ rite: value }, true);
        }, { 'data-k': 'rite' }),
        yearsForm(now, move),
        rite || now.from || now.to ? E('a', { class: 'mass-plain', href: address('connections', { theme: theme.id }) }, 'All rites and years') : null),
      stories.length ? [E('h2', {}, 'Stories'), E('ul', { class: 'mass-lines' }, stories.map(storyLine))] : null,
      rows.length ? E('p', { class: 'mass-count' }, count(rows.length, 'change') + (rows.length === held.rows.length ? '' : ' of ' + held.rows.length) + ', oldest first') :
        E('p', { class: 'mass-head' }, 'We have recorded no change here for that choice.'),
      lists.length < 4 ? null : E('nav', { class: 'mass-onpage mass-centuries', 'aria-label': 'Go to a century' }, E('span', {}, 'Century'), lists.map(function (list) {
        return button(list.name.replace(' century', '').replace('Date not known', 'no date'), function () { reach(list.title); }, { 'aria-label': list.name + ', ' + count(list.rows.length, 'change') });
      })),
      lists.map(function (list) {
        return [list.title, E('ol', { class: 'mass-thread' }, list.rows.map(function (row) {
          return E('li', { class: 'is-' + row.state }, E('b', { class: 'mass-when' }, upper(shortWhen(row.when))), mark(row.state),
            E('div', {}, E('p', { class: 'mass-kind' }, E('b', {}, row.seats.map(function (seat) { return uses.get(seat[0]).title; }).join(', ')),
              E('span', {}, label.get(row.state))),
            E('p', {}, row.says),
            E('p', { class: 'mass-quiet' }, row.reported ? 'Reported by others; not established. ' : null,
              E('a', { href: address('time', { use: row.seats[0][0] === index.default_use ? '' : row.seats[0][0], at: row.seats[0][1] }) }, row.title),
              row.seats.slice(1).map(function (seat) {
                return [' · ', E('a', { href: address('time', { use: seat[0] === index.default_use ? '' : seat[0], at: seat[1] }) }, uses.get(seat[0]).title)];
              }))));
        }))];
      }),
      E('p', { class: 'mass-note' }, 'The changes stand in the order of their dates. That one follows another does not show that it was caused by it. A rite that is missing here is one for which we have recorded no such change.')]);
    }
    const partName = function (one) { return ((one.use.part_names || {})[one.part]) || upper(one.part.replace(/-/g, ' ')); };

    function byPart(place) {
      heading(place.use.title + ': ' + partName(place), 'What this part of ' + place.use.called + ' shares with other books, how sure each statement is, and what it does not prove.');
      put([back(), E('p', {}, E('a', { href: address('time', { use: place.use.id === index.default_use ? '' : place.use.id, part: place.part }) }, 'See how it changed through time')),
        E('div', { class: 'mass-links' }, links.parts[place.key].map(function (id) { return linkCard(id, links); }))]);
    }
    // A story is told in the sentences of the changes themselves; each step leads to its change.
    function thread(story) {
      const label = new Map(index.states.map(function (one) { return [one.id, one.label]; }));
      const several = new Set(story.steps.map(function (one) { return one.use; })).size > 1;
      heading(story.title, story.one_sentence);
      put([back(), E('ol', { class: 'mass-thread' }, story.steps.map(function (one) {
        const use = index.uses.find(function (held) { return held.id === one.use; });
        return E('li', { class: 'is-' + one.state }, E('b', { class: 'mass-when' }, upper(one.when)), mark(one.state),
          E('div', {}, E('p', { class: 'mass-kind' }, label.get(one.state), E('span', {}, (several ? use.title + ': ' : '') + one.part)),
            E('p', {}, one.says),
            E('p', { class: 'mass-quiet' }, one.reported ? 'Reported by others; not established. ' : null,
              E('a', { href: address('time', { use: one.use === index.default_use ? '' : one.use, at: one.at }) }, 'See this change: ' + one.title))));
      })), E('p', { class: 'mass-limit' }, E('b', {}, 'How sure this is. '), sentence(upper(story.certainty))),
      links.themes.filter(function (one) { return one.id === story.theme; }).map(function (one) {
        return E('p', { class: 'mass-onward' }, E('a', { href: address('connections', { theme: one.id }) }, 'In every rite: ' + one.title));
      })]);
    }

    // One line for each book, one column for each word. A full mark agrees with the base; an open one differs.
    function relatives(family) {
      const same = function (book) { return book.cells.filter(function (cell) { return cell === 1; }).length; };
      const read = function (book) { return book.cells.filter(function (cell) { return cell !== null; }).length; };
      // A table of customs is told in plain English; a table of words gives the Latin of the books.
      const customs = family.kind === 'customs', blank = customs ? 'not found in this book' : 'cannot be read here';
      const said = function (place, cell) { return cell === null ? blank : (cell ? place.rome : place.other) || 'nothing at this place'; };
      const quoted = function (words) { return !words ? 'nothing' : customs ? words : E('i', { lang: 'la' }, words); };
      heading(family.title, family.one_sentence);
      put([back(), E('div', { class: 'mass-scroll', tabindex: '0', role: 'region', 'aria-label': customs ? 'The customs of each book' : 'The words of each book' }, E('table', { class: 'mass-family' },
        E('caption', {}, mark('same'), 'As in ' + family.base + '. ', mark('other'), customs ? 'Another custom. A blank: the book has no such place, says nothing about it, or lacks the page.' : 'Another wording. A blank: the place cannot be read in this copy.'),
        E('thead', {}, E('tr', {}, E('th', { scope: 'col' }, 'Book'), family.places.map(function (place, n) {
          return E('th', { scope: 'col' }, E('abbr', { title: place.where + ': ' + place.english }, String(n + 1)));
        }), E('th', { scope: 'col' }, 'As ' + family.base))),
        E('tbody', {}, family.books.map(function (book) {
          return E('tr', { class: family.base.indexOf(book.label) === 0 ? 'is-base' : '' }, E('th', { scope: 'row' }, book.label, E('small', {}, book.when)), book.cells.map(function (cell, n) {
            const words = said(family.places[n], cell);
            return E('td', { title: words }, cell === null ? null : mark(cell ? 'same' : 'other'), E('span', { class: 'visually-hidden' }, words));
          }), E('td', { class: 'mass-count' }, same(book) + ' of ' + read(book)));
        })))),
      E('h2', {}, customs ? 'The customs' : 'The words'), E('ol', { class: 'mass-places' }, family.places.map(function (place) {
        return E('li', {}, E('span', { class: 'mass-quiet' }, place.where + ': '), place.english + '. ', E('br'),
          mark('same'), quoted(place.rome), ' ', mark('other'), quoted(place.other));
      })),
      family.note ? E('p', {}, family.note) : null,
      E('p', { class: 'mass-limit' }, E('b', {}, 'How sure this is. '), sentence(family.certainty)),
      E('p', { class: 'mass-limit' }, E('b', {}, 'What would change this account. '), sentence(family.what_would_change_our_mind))]);
    }

    function walk(state, chain) {
      const asked = /^\d+$/.test(state.step) ? Number(state.step) : 1, step = Math.min(chain.links.length, Math.max(1, asked));
      heading(chain.title, chain.one_sentence);
      const to = function (n) { focus = 'step' + n; go({ chain: chain.id, step: n === 1 ? '' : String(n) }, true); };
      const noted = Object.keys(links.links).filter(function (id) { return chain.links.indexOf(id) < 0 && String(chain.note || '').indexOf(id) >= 0; });
      const note = noted.reduce(function (text, id) { return text.split(id).join('“' + links.links[id].label + '”'); }, chain.note || '');
      put([back(), E('p', { class: 'mass-limit' }, E('b', {}, 'How sure this is. '), sentence(upper(chain.certainty))),
        E('div', { class: 'mass-walk' }, E('ol', { class: 'mass-steps' }, chain.links.map(function (id, n) {
          const link = links.links[id];
          return E('li', {}, E('button', { type: 'button', 'aria-current': n + 1 === step ? 'step' : null, 'data-k': 'step' + (n + 1), onclick: function () { to(n + 1); } },
            E('b', {}, String(n + 1)), E('span', {}, link.label, E('small', {}, kindOf(link) + '. ' + CERTAINTY[link.certainty] + '.'))));
        })),
        E('div', {}, linkCard(chain.links[step - 1], links, chain),
          E('div', { class: 'mass-pager' }, step > 1 ? button('Earlier step', function () { to(step - 1); }) : E('span'),
            E('span', {}, 'Step ' + step + ' of ' + chain.links.length), step < chain.links.length ? button('Next step', function () { to(step + 1); }) : E('span')))),
        note ? E('p', {}, note) : null, noted.length ? E('div', { class: 'mass-links' }, noted.map(function (id) { return linkCard(id, links, chain); })) : null,
        E('p', { class: 'mass-limit' }, E('b', {}, 'What would change this account. '), sentence(chain.what_would_change_our_mind))]);
    }
    function words(text) {
      heading(text.title, 'The same prayer as ' + spelled(text.books.length) + ' books have it. Words underlined stand in more than one of the books in that language.');
      const say = function (row, book) {
        const held = row.text[book.key];
        if (!held) return E('span', { class: 'mass-quiet' }, held === null ? 'Not in this book' : 'Not quoted here');
        return E('span', { class: 'mass-text', lang: book.language, dir: RTL.test(book.language) ? 'rtl' : null }, held.map(function (word) {
          return [word[1] ? E('span', { class: 'mass-shared' }, word[0]) : word[0], ' '];
        }));
      };
      const lines = width === 'phone'
        ? E('ol', { class: 'mass-list' }, text.rows.map(function (row) {
          return E('li', {}, E('p', { class: 'mass-english' }, row.english), E('dl', { class: 'mass-before is-stacked' }, text.books.map(function (book) { return [E('dt', {}, book.label), E('dd', {}, say(row, book))]; })));
        }))
        : E('div', { class: 'mass-scroll', tabindex: 0, role: 'region', 'aria-label': text.title + ', in ' + spelled(text.books.length) + ' books' }, E('table', { class: 'mass-parallel' },
          E('thead', {}, E('tr', {}, E('td'), text.books.map(function (book) { return E('th', { scope: 'col' }, book.label); }))),
          E('tbody', {}, text.rows.map(function (row) {
            return E('tr', {}, E('th', { scope: 'row', class: 'mass-english' }, row.english), text.books.map(function (book) { return E('td', {}, say(row, book)); }));
          }))));
      put([back(), lines, text.note ? E('p', {}, text.note) : null,
        foldout('Where each text is printed', { class: 'mass-how', open: true }, E('ul', {}, text.books.map(function (book) {
          const href = safeHref(book.source && book.source.url);
          const title = (book.source && book.source.title) || '';
          return E('li', {}, E('b', {}, book.label + ': '), href ? E('a', { href: href, rel: 'noopener noreferrer' }, title) : title,
            '. ' + upper(sentence(book.locus)) + (book.read_from ? ' Read from the ' + sentence(book.read_from.replace(/^the /, '')) : ''));
        }))),
        E('h2', {}, 'What joins these books'), E('div', { class: 'mass-links' }, text.relationship_ids.map(function (id) { return linkCard(id, links); }))]);
    }
    return { read: readShared, draw: draw };
  }

  /* ---------------------------------------------------------------- start */

  /** Which of these pages an address asks for; null leaves it to history.js. */
  function wanted(view, hash) {
    if (view) return Object.prototype.hasOwnProperty.call(PAGES, view) ? view : null;
    const mine = PAGES.time.keys, held = Array.from(hash.keys());
    // `events` is a switch the year line has too, so alone beside its keys it decides nothing.
    return held.every(function (key) { return key === 'events'; }) || held.some(function (key) { return key !== 'events' && mine.indexOf(key) >= 0; }) ? 'time' : null;
  }

  /** Draws the page; resolves false when this data holds no Mass pages. */
  async function start(name, options) {
    page = name; ranked = options.searchRank;
    host = document.getElementById('mass');
    let manifest;
    try {
      manifest = await T.loadJSON(DATA + 'index.json');
    } catch (error) {
      // A 404 means legacy data predating index.json; transport/HTTP 5xx/JSON
      // failures belong to this page and must not silently dump into Timeline.
      if (error && (error.name === 'NotFound' || /\(404\)|\bHTTP 404\b/.test(String(error.message || '')))) return false;
      host.hidden = false;
      const failedLink = document.getElementById(PAGES[name].link);
      if (failedLink) failedLink.setAttribute('aria-current', 'page');
      failed(error);
      return true;
    }
    const required = name === 'books' ? 'mass_texts_path'
      : name === 'churches' ? 'mass_churches_path'
      : name === 'connections' ? 'mass_links_path'
      : null;
    if (!manifest || !manifest.mass_parts_path || (required && !manifest[required])) return false;
    host.hidden = false;
    const link = document.getElementById(PAGES[name].link);
    if (link) link.setAttribute('aria-current', 'page');
    try {
      const index = Object.assign({}, await load(manifest.mass_parts_path));
      ['mass_texts_path', 'mass_links_path'].forEach(function (key) { index[key] = manifest[key]; });
      T.doneBootstrapping();
      const view = name === 'time' ? timePage(index)
        : name === 'books' ? booksPage(index, (await load(manifest.mass_texts_path)).shelves)
        : name === 'churches' ? churchesPage(index, await load(manifest.mass_churches_path))
        : sharedPage(index, await load(manifest.mass_links_path));
      width = measure();
      host.dataset.width = width;
      redraw = async function (state) {
        latest = state;
        try { await view.draw(state); } catch (error) { failed(error); }
      };
      await redraw(view.read(T.readHash()));
      T.onHashChange(function (hash) { redraw(view.read(hash)); });
      window.addEventListener('resize', function () {
        if (window.matchMedia('print').matches) return;
        const now = measure();
        if (now !== width) { width = now; host.dataset.width = now; redraw(latest); }
      });
      window.addEventListener('scroll', hideTip, { passive: true });
      if (!tipEscBound) {
        tipEscBound = true;
        const onEsc = function (event) { if (event.key === 'Escape' && tip) hideTip(); };
        if (typeof document.addEventListener === 'function') document.addEventListener('keydown', onEsc);
        else if (typeof window.addEventListener === 'function') window.addEventListener('keydown', onEsc);
      }
    } catch (error) { failed(error); }
    return true;
  }
  function failed(error) {
    T.doneBootstrapping();
    put([E('p', { class: 'mass-head', role: 'alert' }, 'This page could not load its data. ', E('a', { href: window.location.href, onclick: function (event) { event.preventDefault(); window.location.reload(); } }, 'Reload'))]);
    if (window.console) window.console.error(error);
  }

  return { wanted: wanted, start: start, address: address,
    model: { shortWhen: shortWhen, ordinal: ordinal, themeOf: themeOf, gapBefore: gapBefore, years: years, merged: merged, cells: cells, pairOf: pairOf, strays: strays, hashOf: hashOf, kindOf: kindOf, tipText: tipText, BASIS: BASIS, KIND: KIND } };
}());
