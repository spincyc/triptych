/* Searching the words of the commentary, without a server.
 *
 * scripts/_catena_search.py files every word of every published passage in
 * alphabetical runs, each with the places it stands. A query fetches the runs
 * its words are in and one table of documents, and is answered here. The words
 * of a passage are fetched only when it is about to be shown.
 *
 *   parse, readAddress, address   a query and its address; pure
 *   engine({ load })              search, rows, words; no document
 *   view({ root, load, … })       the page of results
 *
 * Ranking. A passage scores by how often it has the reader's words, how rare
 * those words are and how short it is (BM25); an inflected form counts for less
 * than the form typed. Where several words are asked for, a passage that has
 * them side by side in the reader's order counts double, and one that has them
 * near each other nearly so: closeness is the best sign that they are about one
 * thing. Comment on the verse stands above a passing mention and above a word
 * on a whole book, by a third, so a strong mention can still pass a weak
 * comment. A person's English stands a twentieth above a machine's, which
 * decides only between passages otherwise alike. Of one passage's own versions
 * the person's is shown, unless only the machine's keeps the words together. */

'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.CatenaSearch = api;
}(typeof self !== 'undefined' ? self : this, function () {

  const HOME = 'structure/catena/search/';
  const PARTS = 'structure/catena/parts/';
  const SCHEMA = 'triptych-catena-search/v1';

  /* --------------------------------------------------------------- words
   * As scripts/_catena_search.py has them; one test compares the two. */

  const MARKS = '\\u0300-\\u036f\\u0483-\\u0487\\u0591-\\u05bd\\u05bf\\u05c1\\u05c2\\u05c4\\u05c5\\u05c7';
  const WORD = new RegExp(`[\\p{L}\\p{N}][\\p{L}\\p{N}${MARKS}]*(?:['’][\\p{L}\\p{N}${MARKS}]+)*`, 'gu');
  const MARK = new RegExp(`[${MARKS}]+`, 'gu');
  const ROMAN = /^(?=[ivxlc]{2,})c{0,3}(?:xc|xl|l?x{0,3})(?:ix|iv|v?i{0,3})$/;
  const ONE_SYLLABLE = /^[^aeiou]*[aeiouy][^aeiouwxy]$/;
  const DOUBLED = /([bcdgkmnprtv])\1$/;

  function fold(word) {
    // eslint-disable-next-line no-control-regex
    const plain = /^[\x00-\x7f]*$/.test(word) ? word : word.replace(/’/g, "'").normalize('NFKD').replace(MARK, '');
    return plain.toLowerCase().replace(/'s$/, '').replace(/'/g, '').replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/ς/g, 'σ');
  }

  function unended(word, stem) {
    if (!/[aeiouy]/.test(stem) || stem.length < 3) return word;
    if (stem.length > 3 && DOUBLED.test(stem)) return stem.slice(0, -1);
    return ONE_SYLLABLE.test(stem) ? stem + 'e' : stem;
  }

  /** What files the forms of one word together. */
  function key(folded) {
    let word = folded;
    const before = word[word.length - 2];
    if (word.length > 3 && word.endsWith('s') && !'sui'.includes(before) && (!'ao'.includes(before) || word.endsWith('eas'))) {
      word = word.slice(0, -1);
    }
    if (word.length > 4 && word.endsWith('ied')) word = word.slice(0, -1);
    else if (word.length > 5 && (word.endsWith('ing') || word.endsWith('eth'))) word = unended(word, word.slice(0, -3));
    else if (word.length > 4 && word.endsWith('ed') && word[word.length - 3] !== 'e') word = unended(word, word.slice(0, -2));
    if (word.length > 3 && word.endsWith('ie')) word = word.slice(0, -2) + 'y';
    else if (word.length > 5 && word.endsWith('i')) word = word.slice(0, -1) + 'y';
    else if (word.length > 3 && word.endsWith('e') && word[word.length - 2] !== 'e' && !ONE_SYLLABLE.test(word.slice(0, -1))) {
      word = word.slice(0, -1);
    }
    if (word.length > 4 && word.endsWith('our')) word = word.slice(0, -3) + 'or';
    else if (word.length > 4 && word.endsWith('is')) word = word.slice(0, -1) + 'z';
    return latin(word);
  }

  /** Editors print classical u and i as v and j or not, as they please. */
  const latin = (word) => word.replace(/v/g, 'u').replace(/j/g, 'i');

  const isFigure = (folded) => folded.length < 2 || /^\p{N}/u.test(folded) || ROMAN.test(folded);

  /** Every word of a text with where it stands: [start, end, folded]. */
  function wordsOf(text) {
    const known = new Map(), out = [];
    for (const found of text.matchAll(WORD)) {
      let folded = known.get(found[0]);
      if (folded === undefined) known.set(found[0], folded = fold(found[0]));
      out.push([found.index, found.index + found[0].length, folded]);
    }
    return out;
  }

  /* --------------------------------------------------------------- query */

  /** Words, "quoted phrases", and words joined by a hyphen, which are a phrase. */
  function parse(said) {
    const text = String(said || '').normalize('NFC').replace(/\s+/g, ' ').trim();
    const clauses = [];
    for (const [whole, quoted] of text.matchAll(/["“”„«»]([^"“”„«»]*)(?:["“”„«»]|$)|[^\s"“”„«»]+/g)) {
      const words = wordsOf(quoted === undefined ? whole : quoted).map((one) => one[2]).filter(Boolean);
      if (!words.length) continue;
      const clause = { phrase: quoted !== undefined || words.length > 1, words, said: (quoted === undefined ? whole : quoted).trim() };
      if (!clauses.some((one) => one.phrase === clause.phrase && one.words.join(' ') === words.join(' '))) clauses.push(clause);
    }
    return { text, clauses };
  }

  const FILTERS = ['in', 'only', 'language', 'made'];
  const MADE = ['human', 'machine'];

  function clean(asked) {
    const out = { find: String((asked || {}).find || '').trim() };
    for (const name of FILTERS) out[name] = String((asked || {})[name] || '');
    if (!MADE.includes(out.made)) out.made = '';
    return out;
  }

  /** The search a page address asks for, or null where it asks for none. */
  function readAddress(hash) {
    const given = new URLSearchParams(String(hash || '').replace(/^#/, ''));
    return given.has('find') ? clean(Object.fromEntries(given)) : null;
  }

  function address(asked) {
    const query = clean(asked);
    return '#' + ['find'].concat(FILTERS).filter((name) => query[name] || name === 'find')
      .map((name) => name + '=' + encodeURIComponent(query[name])).join('&');
  }

  /* ----------------------------------------------- the coded lists of places */

  const BITS = new Int8Array(128).fill(-1);
  'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'.split('').forEach((one, n) => { BITS[one.charCodeAt(0)] = n; });
  const STEP = new Int8Array(128).fill(-1);
  for (let code = 33, n = 0; code < 127; code += 1) if (code !== 34 && code !== 92) { STEP[code] = n; n += 1; }

  /**
   * The places of some of a run's words, as pack_places wrote them. Lists stand
   * end to end with nothing between, so those before the last one wanted are
   * read and passed over: about a millisecond for each twenty thousand places.
   */
  function unpack(file, wanted, limit) {
    const letters = file.places, out = new Map(), stop = Math.max(...wanted);
    let at = 0, held = 0, spare = 0, list = null;
    function take(width) {
      let value = 0;
      while (width > 0) {
        if (!spare) { held = BITS[letters.charCodeAt(at)]; at += 1; spare = 6; if (!(held >= 0)) throw new Error('unreadable'); }
        const some = Math.min(width, spare);
        value = value * (1 << some) + ((held >> (spare - some)) & ((1 << some) - 1));
        spare -= some;
        width -= some;
      }
      return value;
    }
    function fill(first, last, low, high) {
      while (first < last) {
        const room = high - low + 1 - (last - first);
        const middle = (first + last) >> 1;
        let place = low + (middle - first);
        if (room > 0) {
          const width = 31 - Math.clz32(room + 1), short = 2 * (1 << width) - room - 1;
          const value = take(width);
          place += value < short ? value : value * 2 + take(1) - short;
        } else if (room < 0) throw new Error('unreadable');
        list[middle] = place;
        if (first < middle) fill(first, middle, low, place - 1);
        first = middle + 1;
        low = place + 1;
      }
    }
    for (let n = 0; n <= stop; n += 1) {
      list = new Uint32Array(file.counts[n]);
      fill(0, list.length, 0, limit - 1);
      if (wanted.has(n)) out.set(n, list);
    }
    return out;
  }

  /** The stretch of a run's words that one key files together: [first, after the last]. */
  function formsAt(file, name) {
    const edge = (past) => {
      let low = 0, high = file.words.length;
      while (low < high) {
        const middle = (low + high) >> 1, here = key(file.words[middle]);
        if (here < name || (past && here === name)) low = middle + 1; else high = middle;
      }
      return low;
    };
    return [edge(false), edge(true)];
  }

  /* -------------------------------------------------------------- engine */

  const RELATION = { direct: 1, passing: 0.67, bookwide: 0.67 };
  const PERSON = 1.05, INFLECTED = 0.6, SATURATION = 1.2, LENGTH = 0.6;

  const spread = (runs) => { const out = []; for (let n = 0; n < runs.length; n += 2) for (let i = 0; i < runs[n + 1]; i += 1) out.push(runs[n]); return out; };
  const summed = (gaps) => { let at = 0; return gaps.map((gap) => (at += gap)); };

  /** The document table, opened out: one entry for each document in every list. */
  function readTable(index, file) {
    const count = index.documents;
    const starts = new Uint32Array(count + 1);
    for (let n = 0; n < count; n += 1) starts[n + 1] = starts[n] + file.steps[STEP[file.length.charCodeAt(n)]];
    const passage = Uint32Array.from({ length: count }, (_, n) => n);
    for (const n of summed(file.again)) passage[n] = passage[n - 1];
    // The books a passage stands in beside its own, where there are any.
    const beside = new Map();
    for (const [token, gaps] of Object.entries(file.elsewhere)) for (const n of summed(gaps)) beside.set(n, (beside.get(n) || []).concat(token));
    const sources = file.sources.map(([person, author, work, year, language, made]) => ({ person, author, work, year, language, made }));
    const table = { count, starts, passage, beside, sources, people: file.people, books: file.books,
      source: spread(file.source), book: spread(file.book), relation: spread(file.relation), average: starts[count] / count };
    if (starts[count] !== index.places || [table.source, table.book, table.relation].some((one) => one.length !== count)) throw new Error('unreadable');
    return table;
  }

  /** The last run that begins at or before this key. */
  function runOf(firsts, name) {
    let low = 0, high = firsts.length;
    while (low < high) { const middle = (low + high) >> 1; if (firsts[middle] <= name) low = middle + 1; else high = middle; }
    return low - 1;
  }

  /** Several ascending lists as one, each place marked with whether it is the form typed. */
  function merged(lists) {
    if (lists.length === 1) return { places: lists[0].places, typed: lists[0].typed ? null : new Uint8Array(lists[0].places.length) };
    const total = lists.reduce((n, one) => n + one.places.length, 0);
    const places = new Uint32Array(total), typed = new Uint8Array(total), at = lists.map(() => 0);
    for (let n = 0; n < total; n += 1) {
      let best = -1;
      for (let i = 0; i < lists.length; i += 1) {
        if (at[i] < lists[i].places.length && (best < 0 || lists[i].places[at[i]] < lists[best].places[at[best]])) best = i;
      }
      places[n] = lists[best].places[at[best]];
      typed[n] = lists[best].typed ? 1 : 0;
      at[best] += 1;
    }
    return { places, typed };
  }

  /** Where these lists stand at these distances from each other: the start of each run. */
  function runs(parts, starts) {
    const lead = parts.reduce((a, b) => (b.places.length < a.places.length ? b : a));
    const at = parts.map(() => 0), out = [];
    let doc = 0;
    for (const place of lead.places) {
      while (starts[doc + 1] <= place) doc += 1;
      const first = place - lead.offset;
      if (first < starts[doc]) continue;
      let all = true;
      for (let i = 0; i < parts.length && all; i += 1) {
        const want = first + parts[i].offset, places = parts[i].places;
        if (parts[i] === lead) continue;
        while (at[i] < places.length && places[at[i]] < want) at[i] += 1;
        all = places[at[i]] === want && want < starts[doc + 1];
      }
      if (all) out.push(first);
    }
    return Uint32Array.from(out);
  }

  /** The documents a list stands in, and which stretch of the list is each one's. */
  function byDocument(list, starts) {
    const docs = [], from = [];
    let doc = -1;
    for (let n = 0; n < list.places.length; n += 1) {
      if (doc >= 0 && list.places[n] < starts[doc + 1]) continue;
      doc = doc < 0 ? 0 : doc;
      while (starts[doc + 1] <= list.places[n]) doc += 1;
      docs.push(doc);
      from.push(n);
    }
    from.push(list.places.length);
    return { docs, from, places: list.places, typed: list.typed };
  }

  /** The fewest words that hold one of each: how near each other they come. */
  function nearest(groups, at) {
    const next = groups.map((group, i) => group.from[at[i]]), end = groups.map((group, i) => group.from[at[i] + 1]);
    let best = Infinity;
    for (;;) {
      let low = 0, high = 0;
      for (let i = 0; i < groups.length; i += 1) {
        const place = groups[i].places[next[i]];
        if (place < groups[low].places[next[low]]) low = i;
        if (place > groups[high].places[next[high]]) high = i;
      }
      best = Math.min(best, groups[high].places[next[high]] - groups[low].places[next[low]] + 1);
      next[low] += 1;
      if (next[low] === end[low]) return best;
    }
  }

  function distance(a, b, most) {
    if (Math.abs(a.length - b.length) > most) return most + 1;
    let row = Array.from({ length: b.length + 1 }, (_, n) => n);
    for (let i = 1; i <= a.length; i += 1) {
      const next = [i];
      for (let j = 1; j <= b.length; j += 1) next[j] = Math.min(row[j] + 1, next[j - 1] + 1, row[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      row = next;
    }
    return row[b.length];
  }

  /**
   * `load(path)` answers with a parsed file and should keep what it has fetched.
   *
   * search(asked, { signal }) never throws. Its `state` is one of
   *   empty      nothing was typed            common     only words too common to be filed
   *   none       no passage has the words     found      see `total`, `books`, `hits`
   *   failed     nothing could be read        cancelled  another search took its place
   * `missing` names the words whose file did not come: the rest were searched
   * without them, and the answer has to say so.
   */
  function engine({ load }) {
    let opened = null;

    const open = () => {
      if (!opened) {
        opened = Promise.all([load(HOME + 'index.json'), load(HOME + 'documents.json.gz')]).then(([index, file]) => {
          if (index.schema !== SCHEMA) throw new Error('unreadable');
          return { index, table: readTable(index, file), grammar: new Set(index.function_words) };
        });
        opened.catch(() => { opened = null; });
      }
      return opened;
    };

    const runPath = (n) => HOME + 'words/' + String(n).padStart(3, '0') + '.json.gz';

    const blank = (asked, state) => ({ state, asked: clean(asked), query: parse(clean(asked).find), total: 0, exact: true, elsewhere: 0,
      books: [], testaments: [], people: [], made: [], languages: [], hits: [], searched: [], common: [], absent: [], suggestions: [], also: [], missing: [] });

    const search = (asked, { signal } = {}) => find(asked, signal).catch((problem) => Object.assign(blank(asked, 'failed'), { problem: String(problem) }));

    async function find(asked, signal) {
      const answer = blank(asked, 'empty'), { query } = answer;
      const gone = () => Boolean(signal && signal.aborted);
      if (!query.clauses.length) return answer;
      let held;
      try { held = await open(); } catch (problem) { return Object.assign(answer, { state: gone() ? 'cancelled' : 'failed' }); }
      if (gone()) return Object.assign(answer, { state: 'cancelled' });
      const { index, table, grammar } = held;
      const filed = (word) => !isFigure(word) && !grammar.has(word);

      /* Which files the words are in. */
      const files = new Map();
      for (const clause of query.clauses) {
        clause.filed = clause.words.map((word, offset) => ({ word, offset, key: key(word) })).filter((one) => filed(one.word));
        clause.checked = clause.phrase && clause.filed.length < clause.words.length;
        if (!clause.filed.length) answer.common.push(clause.words.join(' '));
        for (const one of clause.filed) files.set(runOf(index.words, one.key), null);
      }
      let live = query.clauses.filter((clause) => clause.filed.length);
      if (!live.length) return Object.assign(answer, { state: 'common' });
      files.delete(-1);
      await Promise.all(Array.from(files.keys(), (n) => load(runPath(n)).then((raw) => {
        const file = { words: raw.words.split(' '), counts: raw.counts, places: raw.places }, wanted = new Set();
        for (const clause of live) for (const one of clause.filed) {
          if (runOf(index.words, one.key) !== n) continue;
          for (let [i, end] = formsAt(file, one.key); i < end; i += 1) wanted.add(i);
        }
        file.lists = wanted.size ? unpack(file, wanted, index.places) : new Map();
        files.set(n, file);
      }).catch(() => {})));
      if (gone()) return Object.assign(answer, { state: 'cancelled' });

      /* The places of each word: every form of it, or only the form in quotation marks. */
      const formsOf = new Map();
      function sayList(one, exact) {
        const n = runOf(index.words, one.key), file = files.get(n), lists = [];
        if (n < 0) return lists;
        if (!file) throw new Error('missing');
        for (let [i, end] = formsAt(file, one.key); i < end; i += 1) {
          const word = file.words[i], typed = latin(word) === latin(one.word);
          if (!typed && exact) continue;
          if (!typed) formsOf.set(one.word, (formsOf.get(one.word) || []).concat([[word, file.counts[i]]]));
          lists.push({ typed, places: file.lists.get(i) });
        }
        return lists;
      }
      for (const clause of live) {
        try {
          const parts = clause.filed.map((one) => Object.assign({ offset: one.offset, word: one.word }, { lists: sayList(one, clause.phrase) }));
          const lost = parts.filter((part) => !part.lists.length);
          for (const part of lost) answer.absent.push(part.word);
          if (lost.length) { clause.hits = { docs: [], from: [0], places: new Uint32Array(0) }; continue; }
          for (const part of parts) Object.assign(part, merged(part.lists));
          clause.list = clause.phrase ? { places: runs(parts, table.starts), typed: null } : parts[0];
          clause.hits = byDocument(clause.list, table.starts);
          clause.parts = parts;
        } catch (problem) {
          clause.lost = true;
          answer.missing.push(clause.words.join(' '));
        }
      }
      live = live.filter((clause) => !clause.lost);
      answer.searched = live.map((clause) => clause.said);
      if (!live.length) return Object.assign(answer, { state: 'failed' });
      answer.also = Array.from(formsOf, ([word, forms]) => ({ word, forms: forms.sort((a, b) => b[1] - a[1]).map((one) => one[0]) }));
      answer.exact = !live.some((clause) => clause.checked);

      /* Every document that has them all. */
      const groups = live.map((clause) => clause.hits);
      const whole = live.length > 1 && live.every((clause) => !clause.phrase && clause.list) ? inOrder(query, live, table.starts) : null;
      const rarity = groups.map((group) => Math.log(1 + (table.count - group.docs.length + 0.5) / (group.docs.length + 0.5)));
      const at = groups.map(() => 0), found = [];
      const lead = groups.reduce((a, b) => (b.docs.length < a.docs.length ? b : a));
      let run = 0;
      for (const doc of lead.docs) {
        let all = true;
        for (let i = 0; i < groups.length && all; i += 1) {
          while (at[i] < groups[i].docs.length && groups[i].docs[at[i]] < doc) at[i] += 1;
          all = groups[i].docs[at[i]] === doc;
        }
        if (!all) continue;
        const source = table.sources[table.source[doc]];
        const shorter = 1 - LENGTH + LENGTH * (table.starts[doc + 1] - table.starts[doc]) / table.average;
        let score = 0;
        groups.forEach((group, i) => {
          let often = 0;
          for (let n = group.from[at[i]]; n < group.from[at[i] + 1]; n += 1) often += !group.typed || group.typed[n] ? 1 : INFLECTED;
          score += rarity[i] * often * (SATURATION + 1) / (often + SATURATION * shorter);
        });
        let close = 1, beside = true;
        if (groups.length > 1) {
          while (whole && run < whole.length && whole[run] < table.starts[doc]) run += 1;
          beside = Boolean(whole) && whole[run] < table.starts[doc + 1];
          if (!beside) close = Math.min(1, groups.length / nearest(groups, at));
          score *= beside ? 2 : 1 + 0.8 * close;
        }
        score *= RELATION[table.relation[doc]] * (isHuman(source) ? PERSON : 1);
        // Which of a passage's versions to show: a person's with the words near each other, a machine's with them side by side, any other.
        const fit = isHuman(source) ? (close >= 0.5 ? 3 : 1) : beside ? 2 : 0;
        found.push({ doc, score, source, fit });
      }
      if (!found.length) {
        answer.suggestions = suggestions(answer, files, index, live);
        return Object.assign(answer, { state: answer.missing.length === query.clauses.length ? 'failed' : 'none' });
      }
      return sift(answer, found, table);
    }

    /** The query's own words side by side, the unfiled ones between them passed over. */
    function inOrder(query, live, starts) {
      const parts = [];
      query.clauses.forEach((clause, offset) => { if (live.includes(clause)) parts.push({ offset: offset - query.clauses.indexOf(live[0]), places: clause.list.places }); });
      return runs(parts, starts);
    }

    /** Near spellings of a word nobody uses, from the file it would have been in. */
    function suggestions(answer, files, index, live) {
      const out = [];
      for (const word of new Set(answer.absent)) {
        const clause = live.find((one) => one.words.includes(word));
        const file = files.get(runOf(index.words, key(word)));
        if (!file || !clause) continue;
        const most = word.length < 6 ? 1 : 2, near = [];
        file.words.forEach((said, i) => {
          const far = file.counts[i] > 2 ? distance(word, said, most) : 0;
          if (far && far <= most) near.push([far, -file.counts[i], said]);
        });
        near.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
        for (const [, , said] of near.slice(0, 3)) out.push({ word, said, find: replaced(answer.query.text, word, said) });
      }
      return out;
    }

    function replaced(text, word, said) {
      const hit = wordsOf(text).find((one) => one[2] === word);
      return hit ? text.slice(0, hit[0]) + said + text.slice(hit[1]) : said;
    }

    /** Apply the filters, count what each other choice would give, and keep one version of each passage. */
    function sift(answer, found, table) {
      const { asked } = answer;
      const testaments = new Map(table.books.map(([token, , testament]) => [token, testament]));
      const booksOf = (doc) => [table.book[doc]].concat(table.beside.get(doc) || []);
      /** The book this passage is listed under in the present choice, its own first. */
      const under = (doc) => booksOf(doc).find((token) => !asked.in || token === asked.in || testaments.get(token) === asked.in);
      const tests = {
        in: ({ doc }) => Boolean(under(doc)),
        only: ({ source }) => !asked.only || source.person === asked.only,
        language: ({ source }) => !asked.language || source.language === asked.language,
        made: ({ source }) => !asked.made || (asked.made === 'human' ? isHuman(source) : /^machine/.test(source.made))
      };
      const names = Object.keys(tests);
      const tally = { in: new Map(), only: new Map(), language: new Map(), made: new Map() };
      const count = (name, value, doc) => {
        const seen = tally[name].get(value) || { count: 0, last: -1 };
        if (seen.last !== table.passage[doc]) { seen.count += 1; seen.last = table.passage[doc]; tally[name].set(value, seen); }
      };
      const best = new Map(), everywhere = new Set();
      for (const one of found) {
        everywhere.add(table.passage[one.doc]);
        const failing = names.filter((name) => !tests[name](one));
        if (failing.length > 1) continue;
        const may = (name) => !failing.length || failing[0] === name;
        if (may('in')) for (const token of booksOf(one.doc)) { count('in', token, one.doc); count('in', testaments.get(token), one.doc); }
        if (may('only')) count('only', one.source.person, one.doc);
        if (may('language')) count('language', one.source.language, one.doc);
        if (may('made')) for (const made of MADE) if (made === 'human' ? isHuman(one.source) : /^machine/.test(one.source.made)) count('made', made, one.doc);
        if (failing.length) continue;
        const passage = table.passage[one.doc];
        if (best.has(passage)) best.get(passage).push(one); else best.set(passage, [one]);
      }
      const many = (name, value) => (tally[name].get(value) || { count: 0 }).count;
      const hits = Array.from(best.values(), (versions) => {
        const score = Math.max(...versions.map((one) => one.score));
        const [shown, ...others] = versions.sort((a, b) => b.fit - a.fit || b.score - a.score || a.doc - b.doc);
        return { doc: shown.doc, score, person: shown.source.person, book: under(shown.doc),
          // An unchecked phrase may be in another version where it is not in this one.
          others: answer.exact ? [] : others.map(({ doc }) => ({ doc, book: under(doc) })),
          also: answer.exact ? others.filter((one) => one.source.made !== 'original').length : 0 };
      }).sort((a, b) => b.score - a.score || a.doc - b.doc);
      return Object.assign(answer, {
        state: hits.length ? 'found' : 'none', total: hits.length, elsewhere: everywhere.size, hits,
        books: table.books.map(([token, name, testament]) => ({ token, name, testament, count: many('in', token) })).filter((one) => one.count || one.token === asked.in),
        testaments: ['old', 'new'].map((testament) => ({ testament, count: many('in', testament) })),
        people: Object.entries(table.people).map(([person, name]) => ({ person, name, count: many('only', person) }))
          .filter((one) => one.count || one.person === asked.only).sort((a, b) => (a.name < b.name ? -1 : 1)),
        languages: Array.from(tally.language, ([language, one]) => ({ language, count: one.count })),
        made: MADE.map((made) => ({ made, count: many('made', made) }))
      });
    }

    /** What stands on a row: who, what, when, where. Rejects only if the table itself is gone. */
    async function rows(hits) {
      const { index, table } = await open();
      const file = (hit) => Math.floor(hit.doc / index.document_run);
      const files = new Map();
      await Promise.all(Array.from(new Set(hits.map(file)), (n) =>
        load(HOME + 'documents/' + String(n).padStart(2, '0') + '.json.gz').then((one) => files.set(n, Object.assign({}, one, { parts: spread(one.part) })), () => {})));
      return hits.map((hit) => {
        const source = table.sources[table.source[hit.doc]];
        const row = Object.assign({ doc: hit.doc, book: hit.book, also: hit.also || 0, relation: table.relation[hit.doc] }, source);
        const held = files.get(file(hit)), at = hit.doc % index.document_run;
        if (!held) return Object.assign(row, { id: '', part: '', place: '', address: null });
        let extent = held.extent[at];
        if (table.book[hit.doc] !== hit.book) extent = held.more[at].find((one) => one[0] === hit.book).slice(1);
        const [chapter, verse, last = verse, end = chapter] = extent;
        return Object.assign(row, { id: held.id[at], part: held.parts[at],
          place: chapter + ':' + verse + (end !== chapter ? '–' + end + ':' + last : last !== verse ? '–' + last : ''),
          address: { book: hit.book, chapter, verses: end !== chapter ? '' : last !== verse ? verse + '-' + last : String(verse), at: held.id[at] } });
      });
    }

    /** The words a row matched, in their context. Rejects where the passage did not come. */
    async function words(row, query) {
      if (!row.part) throw new Error('missing');
      const part = await load(PARTS + row.part + '.json.gz');
      const entry = Object.prototype.hasOwnProperty.call(part, row.id) ? part[row.id] : null;
      if (!entry || typeof entry.text !== 'string') throw new Error('missing');
      return context(entry.text, query);
    }

    return { open, blank, search, rows, words };
  }

  const isHuman = (source) => source.made === 'human' || (source.made === 'original' && source.language === 'en');

  /* ------------------------------------------------- the words in context */

  const BEFORE = 9, AFTER = 17, APART = 12;
  /** Characters that fit the room each row holds for its words: two lines on a wide page, four on a phone. */
  const ROOM = 160;

  /**
   * One or two stretches of the passage around the reader's words, as
   * [{ text, mark }]. `matched` is false where a quoted phrase with words of
   * grammar in it turns out not to be there: those words are not filed, so this
   * is where they are checked.
   */
  function context(raw, query) {
    const text = raw.normalize('NFC'), words = wordsOf(text), found = [];
    const keys = new Map(), keyOf = (word) => { if (!keys.has(word)) keys.set(word, key(word)); return keys.get(word); };
    // Headings and the verse quoted above a comment are often set in capitals; the comment itself reads better.
    const prose = ([at]) => /\p{Ll}/u.test(text[at]);
    let matched = true;
    const live = query.clauses.filter((clause) => clause.filed ? clause.filed.length : true);
    live.forEach((clause, which) => {
      const before = found.length;
      if (clause.phrase) {
        const wanted = clause.words.map(latin);
        for (let n = 0; n + wanted.length <= words.length; n += 1) {
          if (wanted.every((word, i) => latin(words[n + i][2]) === word)) found.push({ from: n, to: n + wanted.length - 1, which, typed: true, prose: prose(words[n]) });
        }
      } else {
        const name = key(clause.words[0]), typed = latin(clause.words[0]);
        words.forEach((word, n) => { if (keyOf(word[2]) === name) found.push({ from: n, to: n, which, typed: latin(word[2]) === typed, prose: prose(word) }); });
      }
      if (found.length === before && !clause.lost) matched = false;
    });
    found.sort((a, b) => a.from - b.from || b.to - a.to);
    /* The stretch with the most of the words asked for, then the nearest together, then the first. */
    const stretch = (needed) => {
      let best = null;
      found.forEach((start, n) => {
        const seen = new Set(), marks = [];
        let score = 0;
        for (let i = n; i < found.length && found[i].to - start.from <= APART + AFTER; i += 1) {
          if (needed && !needed.has(found[i].which) && !seen.size) return;
          if (!seen.has(found[i].which)) score += (needed && !needed.has(found[i].which) ? 0 : 100) + (found[i].typed ? 10 : 0) + (found[i].prose ? 5 : 0) - (found[i].from - start.from) / 4;
          seen.add(found[i].which);
          marks.push(found[i]);
        }
        if (!best || score > best.score) best = { score, seen, first: start.from, last: marks[marks.length - 1].to };
      });
      return best;
    };
    const spans = [], first = found.length ? stretch(null) : null;
    if (first) {
      spans.push(first);
      const rest = new Set(live.map((_, n) => n).filter((n) => !first.seen.has(n) && found.some((one) => one.which === n)));
      if (rest.size) spans.push(stretch(rest));
    } else if (words.length) spans.push({ first: 0, last: 0 });
    const cuts = spans.sort((a, b) => a.first - b.first).map((span) => ({
      from: Math.max(0, span.first - (spans.length > 1 ? 6 : BEFORE)),
      to: Math.min(words.length - 1, Math.max(span.last + 6, span.first + (spans.length > 1 ? 11 : AFTER))) }));
    cuts.forEach((cut, n) => {
      const { first, last } = spans[n];
      while (words[cut.to][1] - words[cut.from][0] > ROOM / cuts.length && (cut.to > last + 2 || cut.from < first - 2)) {
        if (cut.to - last > first - cut.from) cut.to -= 1; else cut.from += 1;
      }
    });
    if (cuts.length > 1 && cuts[1].from <= cuts[0].to + 3) cuts.splice(0, 2, { from: cuts[0].from, to: Math.max(cuts[0].to, cuts[1].to) });
    const pieces = [];
    const say = (said, mark) => { if (said) pieces.push({ text: said.replace(/[^\S\u00a0]+/g, ' '), mark }); };
    cuts.forEach((cut, n) => {
      say(n ? ' ' : cut.from ? '…\u00a0' : '', false);
      let at = cut.from ? words[cut.from][0] : 0;
      for (const one of found) {
        if (one.from < cut.from || one.to > cut.to || words[one.from][0] < at) continue;
        say(text.slice(at, words[one.from][0]), false);
        say(text.slice(words[one.from][0], words[one.to][1]), true);
        at = words[one.to][1];
      }
      const last = cut.to === words.length - 1;
      say(text.slice(at, last ? text.length : words[cut.to][1]).trimEnd() + (last ? '' : '\u00a0…'), false);
    });
    return { pieces, matched, times: found.length };
  }

  /* ------------------------------------------------- the page of results */

  const LANGUAGES = { en: 'English', la: 'Latin', grc: 'Greek', es: 'Spanish' };
  const FIRST = 3, ROWS = 10;

  const many = (n, one, more) => n.toLocaleString('en') + ' ' + (n === 1 ? one : more || one + 's');
  /** So many passages, or at most so many while any of them is still to be checked. */
  const atMost = (n, open, said = 'up to ') => (open ? said : '') + many(n, 'passage');
  const sayList = (words) => words.length < 2 ? words.join('') : words.slice(0, -1).join(', ') + ' and ' + words[words.length - 1];
  const quoted = (word) => '“' + word + '”';

  /**
   * Draw searches into `root`. The caller owns the address:
   *   load(path)      a parsed file, kept once fetched (T.createPackLoader(32).load)
   *   link(place)     the address of { book, chapter, verses, at }
   *   go(asked)       the reader changed the words or a filter; write
   *                   CatenaSearch.address(asked) and call show(asked)
   *   announce(said)  one line for a screen reader
   * Returns { show(asked, { focus }), cancel(), title(asked) }. `show` settles when the
   * first rows are drawn; a later `show` or `cancel` stops it.
   */
  function view({ root, load, link = placeAddress, go, announce = () => {}, languageName = (code) => LANGUAGES[code] || code }) {
    const search = engine({ load });
    let work = null;

    function el(tag, className, text) {
      const node = document.createElement(tag);
      if (className) node.className = className;
      if (text !== undefined && text !== null) node.textContent = text;
      return node;
    }

    function button(label, className, act) {
      const node = el('button', className, label);
      node.type = 'button';
      node.addEventListener('click', act);
      return node;
    }

    const clear = (node) => { while (node.firstChild) node.removeChild(node.firstChild); };

    /* ---- the words asked for, and the choices ---- */

    const form = el('form', 'search-form');
    form.setAttribute('role', 'search');
    const label = el('label', 'visually-hidden', 'Search the commentary');
    const input = el('input');
    input.type = 'search';
    input.id = label.htmlFor = 'commentary-search';
    input.placeholder = 'Words, or “an exact phrase”';
    input.setAttribute('enterkeyhint', 'search');
    input.setAttribute('autocapitalize', 'none');
    input.setAttribute('spellcheck', 'false');
    const send = el('button', null, 'Search');
    send.type = 'submit';
    for (const one of [label, input, send]) form.appendChild(one);
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      // The choices belong to the last search; new words begin from the whole library.
      if (input.value.trim()) go(clean({ find: input.value }));
    });
    const filters = el('div', 'search-filters'), body = el('div', 'search-body');

    function choice(name, title, groups, value, idle, act) {
      const field = el('label', 'search-field');
      field.appendChild(el('span', 'field-label', title));
      const select = el('select');
      select.name = name;
      for (const { label: said, options } of groups) {
        const into = said ? el('optgroup') : select;
        if (said) { into.label = said; select.appendChild(into); }
        for (const one of options) {
          const option = el('option', null, one.label + (one.count === undefined ? '' : ' (' + one.count.toLocaleString('en') + ')'));
          option.value = one.value;
          into.appendChild(option);
        }
      }
      select.value = value;
      select.disabled = idle;
      select.addEventListener('change', () => act(select.value));
      field.appendChild(select);
      filters.appendChild(field);
    }

    function choices(answer) {
      const { asked } = answer, idle = !answer.elsewhere;
      const from = filters.contains(document.activeElement) ? document.activeElement.name : '';
      // An unchecked phrase has no count to give for a choice.
      const counted = (one, count) => (answer.exact ? Object.assign(one, { count }) : one);
      clear(filters);
      const change = (some) => go(Object.assign({}, asked, some));
      const NAMES = { old: 'Old Testament', new: 'New Testament' };
      choice('in', 'Book', [{ options: [{ value: '', label: 'All books' }] }].concat(answer.testaments
        .filter(({ testament, count }) => count || asked.in === testament || answer.books.some((one) => one.testament === testament))
        .map(({ testament, count }) => ({ label: NAMES[testament], options: [counted({ value: testament, label: 'All the ' + NAMES[testament] }, count)]
          .concat(answer.books.filter((one) => one.testament === testament).map((one) => counted({ value: one.token, label: one.name }, one.count))) }))),
      asked.in, idle, (value) => change({ in: value }));
      choice('only', 'Author', [{ options: [{ value: '', label: 'All authors' }]
        .concat(answer.people.map((one) => counted({ value: one.person, label: one.name }, one.count))) }],
      asked.only, idle, (value) => change({ only: value }));
      const made = { human: 'No machine translation', machine: 'Machine translation only' };
      const texts = [{ value: '', label: 'All texts' }].concat(answer.made.filter((one) => one.count || one.made === asked.made)
        .map((one) => counted({ value: 'made:' + one.made, label: made[one.made] }, one.count)),
      answer.languages.length > 1 || asked.language ? answer.languages.map((one) => counted({ value: 'language:' + one.language,
        label: languageName(one.language) + ' only' }, one.count)) : []);
      choice('text', 'Text', [{ options: texts }], asked.made ? 'made:' + asked.made : asked.language ? 'language:' + asked.language : '', idle,
        (value) => change({ made: '', language: '', [value.split(':')[0] || 'made']: value.split(':')[1] || '' }));
      // A reader working through a choice stays on it when the choices are drawn again.
      const again = from && Array.from(filters.children, (one) => one.children[1]).find((one) => one.name === from);
      if (again) again.focus();
      return Boolean(again);
    }

    /* ---- one passage ---- */

    function authorName(said) {
      const cut = said.search(/, | \(/), node = el('span', 'work-writer');
      node.appendChild(el('span', 'work-author', cut < 0 ? said : said.slice(0, cut)));
      if (cut >= 0) node.appendChild(document.createTextNode(said.slice(cut)));
      return node;
    }

    function textKind(row) {
      const name = languageName(row.language);
      return row.made === 'original' ? name : name + ' (' + (row.made || 'maker unknown') + ')';
    }

    function drawRow(row) {
      const node = el('li', 'search-row');
      const line = el(row.address ? 'a' : 'div', 'search-link');
      if (row.address) line.href = link(row.address);
      line.appendChild(el('span', 'search-year', row.year === null ? 'undated' : row.year < 0 ? -row.year + ' BC' : String(row.year)));
      const who = el('span', 'search-who');
      who.appendChild(authorName(row.author));
      who.appendChild(document.createTextNode(' '));
      who.appendChild(el('i', 'work-title', row.work));
      line.appendChild(who);
      line.appendChild(el('span', 'search-facts', textKind(row) + (row.relation === 'passing' ? ' · in passing' : '') +
        (row.also ? ' · also in ' + many(row.also, 'other translation') : '')));
      const place = el('span', 'passage-place', row.place);
      line.appendChild(place);
      const words = el('span', 'search-words');
      words.lang = row.language;
      line.appendChild(words);
      node.appendChild(line);
      return { row, node, line, words };
    }

    function writeWords(drawn, found) {
      clear(drawn.words);
      for (const { text, mark } of found.pieces) drawn.words.appendChild(mark ? el('mark', null, text) : document.createTextNode(text));
    }

    function sayInstead(drawn, said) {
      clear(drawn.words);
      drawn.words.removeAttribute('lang');
      drawn.words.classList.add('is-lost');
      drawn.words.textContent = said;
    }

    const notHere = (drawn) => sayInstead(drawn, 'This passage does not have the phrase word for word.');

    function wordsLost(drawn, answer, signal) {
      sayInstead(drawn, drawn.row.part ? 'The words of this passage did not load.' : 'The place of this passage did not load.');
      if (!drawn.row.part) return;
      const retry = button('Try again', 'text-button', () => {
        drawn.node.removeChild(retry);
        drawn.words.classList.remove('is-lost');
        drawn.words.lang = drawn.row.language;
        fillWords([drawn], answer, signal);
      });
      drawn.node.appendChild(retry);
    }

    /** Rows stand first with room for their words, which are fetched as the reader comes near them. */
    function fillWords(drawn, answer, signal) {
      return Promise.all(drawn.map(async (one) => {
        await near(one.node, signal);
        if (signal.aborted) return;
        try {
          const found = await search.words(one.row, answer.query);
          if (signal.aborted) return;
          writeWords(one, found);
          if (one.check) one.check(found);
        } catch (problem) { if (!signal.aborted) wordsLost(one, answer, signal); }
      }));
    }

    function near(node, signal) {
      if (typeof IntersectionObserver !== 'function') return Promise.resolve();
      return new Promise((done) => {
        const watch = new IntersectionObserver((seen) => { if (seen.some((one) => one.isIntersecting)) finish(); }, { rootMargin: '300px' });
        const finish = () => { watch.disconnect(); done(); };
        signal.addEventListener('abort', finish);
        watch.observe(node);
      });
    }

    /* ---- passages under their books ---- */

    function variety(hits) {
      const met = new Set(), first = [], rest = [];
      for (const hit of hits) { (met.has(hit.person) ? rest : first).push(hit); met.add(hit.person); }
      return first.concat(rest);
    }

    function results(answer, signal, retitle) {
      const names = new Map(answer.books.map((one) => [one.token, one]));
      const groups = new Map();
      for (const hit of answer.hits) {
        if (!groups.has(hit.book)) groups.set(hit.book, { token: hit.book, hits: [], weight: 0, next: 0, shown: 0, list: null });
        const group = groups.get(hit.book);
        group.hits.push(hit);
        group.weight += hit.score / group.hits.length;
      }
      // The book with the best passages first, and of two alike the one with more of them.
      const order = Array.from(groups.values()).sort((a, b) => b.weight - a.weight);
      const single = order.length === 1, cap = single ? Infinity : FIRST;
      // Of many books each shows three passages: the best of three authors, where three wrote.
      if (!single) for (const group of order) group.hits = variety(group.hits);
      const most = (group) => Math.min(cap, group.hits.length);
      let more = null, running = false;

      /* A phrase with an unfiled word in it is counted by what may have it, less
       * what has been read and does not: "up to" stands until all are read. */
      const whole = { count: answer.hits.length };
      for (const group of order) group.count = names.get(group.token).count;
      for (const one of order.concat(whole)) Object.assign(one, { open: answer.exact ? 0 : one.count, without: 0 });
      const left = (one, said) => atMost(one.count - one.without, one.open, said);

      /** The first of a passage's versions that has the phrase, else one that did not load, else the first. */
      async function check(hit) {
        let kept = null;
        for (const version of [hit].concat(hit.others)) {
          const [row] = await search.rows([version]);
          const found = await search.words(row, answer.query).catch(() => null);
          if (found && found.matched) return { row, found };
          if (!kept || (kept.found && !found)) kept = { row, found };
        }
        return kept;
      }

      function checked(group, { matched }) {
        for (const one of [whole, group]) { one.open -= 1; if (!matched) one.without += 1; }
      }

      function recount() {
        retitle(whole.count === whole.without ? 'Nothing found' : left(whole, 'Up to '));
        for (const group of order) if (group.said) group.said.textContent = left(group);
      }

      function place(group) {
        if (group.list) return;
        const { name } = names.get(group.token);
        const node = el('section', 'search-group'), head = el('h3', 'tier-head');
        head.appendChild(el('span', 'tier-name', name));
        head.appendChild(group.said = el('span', 'tier-count', left(group)));
        if (group.count > most(group)) {
          const all = el('a', 'search-all', 'All in ' + name);
          const asked = Object.assign({}, answer.asked, { in: group.token });
          all.href = address(asked);
          all.addEventListener('click', (event) => {
            if (event.metaKey || event.ctrlKey || event.shiftKey || event.button) return;
            event.preventDefault();
            go(asked);
          });
          head.appendChild(all);
        }
        node.appendChild(head);
        node.appendChild(group.list = el('ol', 'search-rows'));
        group.list.setAttribute('role', 'list');
        body.insertBefore(node, foot);
      }

      /** The next ten or so passages, a few from each book in turn. */
      function pick() {
        const out = [];
        for (const group of order) {
          while (out.length < ROWS && group.shown + out.filter((one) => one.group === group).length < cap && group.next < group.hits.length) {
            out.push({ group, hit: group.hits[group.next] });
            group.next += 1;
          }
          if (out.length >= ROWS) break;
        }
        return out;
      }

      async function draw(focus) {
        if (running) return;
        running = true;
        let drawn = [], tries = 0;
        do {
          const picked = pick();
          if (!picked.length) break;
          tries += 1;
          // A phrase with "of" or "the" in it is checked in the passage before the passage is offered.
          const read = answer.exact ? null : await Promise.all(picked.map(({ hit }) => check(hit)));
          const rows = read ? read.map((one) => one.row) : await search.rows(picked.map((one) => one.hit));
          if (signal.aborted) return;
          const found = read && read.map((one) => one.found);
          drawn = drawn.concat(rows.map(drawRow).filter((one, n) => {
            const group = one.group = picked[n].group;
            if (found && found[n]) checked(group, found[n]);
            if (found && found[n] && !found[n].matched) return false;
            group.shown += 1;
            if (found && found[n]) writeWords(one, found[n]);
            else if (found) {
              one.check = (late) => {
                checked(group, late);
                recount();
                if (!late.matched) notHere(one);
              };
              wordsLost(one, answer, signal);
            }
            return true;
          }));
        } while (!answer.exact && drawn.length < ROWS && tries < 3);
        // All at once: rows that came in turns would push down the books below them.
        for (const { group, node } of drawn) { place(group); group.list.appendChild(node); }
        const further = order.filter((group) => group.next < group.hits.length && group.shown < cap);
        const none = !order.some((group) => group.shown), seen = order.reduce((n, group) => n + group.next, 0);
        if (more) { body.removeChild(more); more = null; }
        if (further.length) {
          more = el('div', 'search-more');
          if (none) more.appendChild(el('p', 'column-note', 'The ' + seen + ' likeliest passages do not have this phrase word for word.'));
          more.appendChild(button(!answer.exact ? 'Look for more' : single ? 'Show more passages'
            : 'Show ' + (further.length === 1 ? 'one more book' : further.length + ' more books'), 'text-button', () => draw(true)));
          body.insertBefore(more, foot);
        }
        running = false;
        if (focus && drawn.length && drawn[0].line.focus) drawn[0].line.focus({ preventScroll: true });
        if (answer.exact) fillWords(drawn, answer, signal);
        else {
          recount();
          if (none && seen === answer.hits.length) nothing(Object.assign({}, answer, { elsewhere: 0 }));
        }
      }
      return draw(false);
    }

    /* ---- what is said when there is less to show ---- */

    let foot = null;

    function note(said, state, act, offer) {
      const node = el('p', 'column-note', said);
      if (state) node.setAttribute('data-state', state);
      if (act) { node.appendChild(document.createTextNode(' ')); node.appendChild(button(offer, 'link-button', act)); }
      body.insertBefore(node, foot);
      return node;
    }

    function message(state, said, offers = []) {
      const box = el('div', 'nothing');
      box.setAttribute('data-state', state);
      box.appendChild(el('p', null, said));
      for (const [name, act] of offers) box.appendChild(button(name, 'text-button', act));
      body.insertBefore(box, foot);
    }

    function nothing(answer) {
      const { asked, query } = answer;
      const change = (some) => () => go(Object.assign({}, asked, some));
      if (answer.elsewhere && !answer.total) {
        const offers = [];
        if (asked.in) offers.push(['Search all books', change({ in: '' })]);
        if (asked.only) offers.push(['Search all authors', change({ only: '' })]);
        if (asked.made || asked.language) offers.push(['Search all texts', change({ made: '', language: '' })]);
        message('none', 'Nothing in this choice. In the whole library ' + atMost(answer.elsewhere, !answer.exact) + (answer.elsewhere === 1 ? ' has ' : ' have ') + 'these words.', offers);
        return;
      }
      const absent = Array.from(new Set(answer.absent));
      const phrase = query.clauses.some((clause) => clause.phrase);
      const plain = query.text.replace(/["“”„«»]/g, '');
      message('none', absent.length ? 'No passage here has the word ' + sayList(absent.map(quoted)) + '.'
        : query.clauses.length === 1 ? 'No passage here has these words side by side.' : 'No one passage here has all of this.',
      answer.suggestions.map((one) => ['Search for ' + one.find, change({ find: one.find })])
        .concat(phrase && !absent.length ? [['Search for the words apart', change({ find: plain })]] : []));
    }

    /** Why some of what was typed was not searched for. */
    function unfiled(said) {
      const figures = said.filter((one) => one.split(' ').every(isFigure)), rest = said.filter((one) => !figures.includes(one)), out = [];
      const are = (list) => sayList(list.map(quoted)) + (list.length === 1 ? ' is' : ' are');
      if (rest.length) out.push(are(rest) + ' in nearly every passage, so the search passes over ' + (rest.length === 1 ? 'it' : 'them') + '.');
      if (figures.length) out.push('Numbers and single letters are not in the index: ' + sayList(figures.map(quoted)) + (figures.length === 1 ? ' was' : ' were') + ' passed over.');
      return out.join(' ');
    }

    function footing(answer) {
      clear(foot);
      const held = answer.passages;
      const said = [];
      for (const { word, forms } of answer.also || []) said.push(quoted(word) + ' also finds ' + forms.slice(0, 4).join(', ') + (forms.length > 4 ? ' and other forms' : '') + '; quotation marks keep to the word typed.');
      if (said.length) foot.appendChild(el('p', null, said.join(' ')));
      if (held) {
        const apart = Object.entries(held).filter(([code]) => code !== 'en');
        foot.appendChild(el('p', null, 'The search reads the English of ' + many(held.en || 0, 'passage') +
          (apart.length ? ', and the ' + sayList(apart.sort((a, b) => b[1] - a[1]).map(([code]) => languageName(code))) + ' of ' +
            many(apart.reduce((n, one) => n + one[1], 0), 'passage') + ' that have no English here' : '') +
          '. The Latin or Greek behind an English version is not searched.'));
      }
    }

    /* ---- one search ---- */

    async function show(asked, { focus = false } = {}) {
      cancel();
      const mine = work = new AbortController(), { signal } = mine;
      const wanted = clean(asked);
      if (!root.contains(form)) {
        clear(root);
        for (const one of [form, filters, body]) root.appendChild(one);
        choices(search.blank(wanted, 'empty'));
      }
      input.value = wanted.find;
      clear(body);
      body.setAttribute('aria-busy', 'true');
      // Nothing stands below the results until they are drawn, so nothing is pushed down by them.
      body.appendChild(foot = el('div', 'search-foot'));
      foot.hidden = true;
      const waiting = el('p', 'waiting', 'Searching…');
      body.insertBefore(waiting, foot);
      const answer = await search.search(wanted, { signal });
      if (signal.aborted) return answer;
      const held = await search.open().then((one) => one.index.passages, () => null);
      if (signal.aborted) return answer;
      body.removeChild(waiting);
      const stayed = choices(answer);
      const again = () => show(wanted);
      const heading = el('h2', 'commentary-title', answer.state === 'found' ? atMost(answer.total, !answer.exact, 'Up to ') : { none: 'Nothing found', failed: 'The search did not load', common: 'Too common to search for' }[answer.state] || 'Search the commentary');
      heading.setAttribute('tabindex', '-1');
      const head = el('header', 'commentary-head');
      head.appendChild(heading);
      if (answer.state === 'found') {
        const books = new Set(answer.hits.map((one) => one.book)).size;
        head.appendChild(el('p', 'commentary-tally', 'with ' + sayList(answer.searched.map(quoted)) + (answer.exact && books > 1 ? ' · on ' + books + ' books' : '')));
      }
      body.insertBefore(head, foot);
      if (answer.missing.length && answer.state !== 'failed') {
        note('Part of the index did not load, so ' + sayList(answer.missing.map(quoted)) + (answer.missing.length === 1 ? ' was' : ' were') +
          ' left out of this search.' + (answer.state === 'found' ? ' The passages below may not have ' + (answer.missing.length === 1 ? 'it' : 'them') + '.' : ''), 'partial', again, 'Try again');
      }
      if (answer.state === 'found' && answer.common.length) note(unfiled(answer.common), 'common');
      if (answer.state === 'failed') message('failed', 'This is a fault in the connection or the file; it does not mean that nothing was found.', [['Try again', again]]);
      else if (answer.state === 'empty') message('empty', 'Type a word, or a phrase in quotation marks.');
      else if (answer.state === 'common') message('common', unfiled(answer.common) + ' Add a less common word.');
      else if (answer.state === 'none') nothing(answer);
      footing(Object.assign({ passages: held }, answer));
      if (focus && !stayed) heading.focus({ preventScroll: true });
      announce(answer.state === 'found' ? heading.textContent + ' ' + head.children[1].textContent : heading.textContent + '.');
      if (answer.state === 'found') await results(answer, signal, (text) => { heading.textContent = text; });
      if (!signal.aborted) { foot.hidden = false; body.setAttribute('aria-busy', 'false'); }
      return answer;
    }

    function cancel() { if (work) work.abort(); work = null; }

    return { show, cancel, title: (asked) => clean(asked).find + ' · Search · Catena Omnia', input };
  }

  /** `#book=John&chapter=3&verses=3-5&at=…`, in the page's own order of keys. */
  function placeAddress(place) {
    return '#' + ['book', 'chapter', 'verses', 'at'].filter((name) => place[name]).map((name) => name + '=' + encodeURIComponent(place[name])).join('&');
  }

  return { parse, readAddress, address, engine, view, fold, key, wordsOf, unpack, context, latin, isFigure };
}));
