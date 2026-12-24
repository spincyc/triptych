/* From one chapter's rows to what a reader is shown: passages, their order, and
 * the words that describe them. Pure: no document, no network.
 *
 * A PASSAGE is one piece of commentary by one author. Its original and its
 * translations are versions of it, never separate entries or separate counts. */

'use strict';

(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./catena-model.js'));
  else root.CatenaPassages = factory(root.CatenaModel);
}(typeof self !== 'undefined' ? self : this, function (M) {

  const MACHINE = /claude|chatgpt|openai|anthropic|\bgpt\b|gemini|\bai\b|machine/i;
  const ASSISTED = /assisted/i;
  const TIERS = ['direct', 'passing', 'bookwide'];

  const many = (n, one, more) => n.toLocaleString('en') + ' ' + (n === 1 ? one : more || one + 's');
  const slug = (text) => String(text).normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

  /* ------------------------------------------------------------ passages */

  const extentsOf = (row) => [row.extent].concat(row.additional_extents || []);

  /** "1.2" before "1.10": digits compare as numbers. */
  function byLocator(a, b) {
    const parts = (text) => String(text || '').match(/\d+|\D+/g) || [];
    const left = parts(a), right = parts(b);
    for (let n = 0; n < Math.min(left.length, right.length); n += 1) {
      if (left[n] === right[n]) continue;
      const x = Number(left[n]), y = Number(right[n]);
      if (!Number.isNaN(x) && !Number.isNaN(y)) { if (x !== y) return x - y; } else return left[n] < right[n] ? -1 : 1;
    }
    return left.length - right.length;
  }

  function translationKind(row) {
    if (row.voice !== M.TRANSLATION) return '';
    if (row.translation_kind) return row.translation_kind;
    // Rows written before the kind was recorded: a machine can be recognised by
    // the name it is credited under. A human is never assumed.
    const names = row.translators.join(' ');
    return ASSISTED.test(names) && MACHINE.test(names) ? 'machine-assisted' : MACHINE.test(names) ? 'machine' : '';
  }

  function relationOf(row, chapters) {
    if (row.relation) return row.relation;
    const { first_chapter: first, last_chapter: last } = row.extent;
    return last - first > 2 || (chapters > 1 && first === 1 && last === chapters) ? 'bookwide' : 'direct';
  }

  /** The original, then English, a person's before a machine's, then the rest. */
  const VERSION_ORDER = (row) => (row.voice === M.ORIGINAL ? 0 : row.language !== 'en' ? 3 : M.matchesVoice(row, 'english:human') ? 1 : 2);
  const made = new WeakMap();

  const ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI', 'XVII', 'XVIII', 'XIX', 'XX'];

  /** A date as its record gives it, in one form: "c. 366–384", "370–378" for 370/378, "5th century". */
  function recorded(said) {
    return String(said).replace(/^(?:ca?\.|around)\s*/i, 'c. ').replace(/(\d)\s*-\s*(\d)/g, '$1\u2013$2')
      .replace(/^(c\. )?(\d{3,4})\/(\d{3,4})$/, '$1$2\u2013$3')
      .replace(/^saec\. ([IVX]+)$/, (whole, n) => {
        const at = ROMAN.indexOf(n);
        return at < 1 ? whole : at + (['', 'st', 'nd', 'rd'][at] || 'th') + ' century';
      });
  }

  /** The first range lies inside the second. */
  function within(a, b) {
    const at = (chapter, verse) => (chapter && verse ? chapter * 1000 + verse : NaN);
    return a.token === b.token && (place(a) === place(b) || (at(b.first_chapter, b.first_verse) <= at(a.first_chapter, a.first_verse) &&
      at(a.last_chapter, a.last_verse) <= at(b.last_chapter, b.last_verse)));
  }

  /** Where a passage is recorded: its first version's ranges, widened where another whole version reaches further. */
  function reach(versions) {
    let out = extentsOf(versions[0].row);
    for (const { row, partial } of versions) {
      for (const extent of partial ? [] : extentsOf(row)) {
        if (out.some((one) => within(extent, one))) continue;
        const wider = out.map((one) => (within(one, extent) ? extent : one));
        out = wider.includes(extent) ? Array.from(new Set(wider)) : out.concat(extent);
      }
    }
    return out;
  }

  /** Every passage standing under this chapter, in the order its rows were given.
   *
   * Only a `whole` link joins rows into one passage. A version tied by `excerpt` is
   * shown under every original it serves, never joins them, and is not counted as a
   * passage of its own when at least one of its originals is in the chapter. */
  function passagesOf(file, chapter, chapters) {
    const rows = M.chapterFragments(file);
    const held = made.get(rows);
    if (held) return held;
    const at = new Map(), parent = rows.map((_, n) => n), excerpts = new Map();
    rows.forEach((row, n) => { if (row.id && !at.has(row.id)) at.set(row.id, n); });
    const find = (n) => { while (parent[n] !== n) n = parent[n] = parent[parent[n]]; return n; };
    rows.forEach((row, n) => {
      for (const link of row.english_versions) {
        const other = at.get(link.passage_id);
        if (other === undefined || other === n || rows[other].work_id !== row.work_id) continue;
        if (link.coverage !== 'whole') { excerpts.set(other, (excerpts.get(other) || []).concat(n)); continue; }
        const a = find(n), b = find(other);
        if (a !== b) parent[Math.max(a, b)] = Math.min(a, b);
      }
    });
    const groups = new Map();
    rows.forEach((row, n) => {
      const key = find(n);
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push({ row, partial: false });
    });
    const served = [];
    for (const [version, originals] of excerpts) {
      const own = find(version);
      const under = new Set(originals.map(find).filter((key) => key !== own));
      if (under.size && groups.get(own).length === 1) served.push(own);
      for (const key of under) groups.get(key).push({ row: rows[version], partial: true });
    }
    for (const key of served) groups.delete(key);
    const out = Array.from(groups.values(), (versions, seq) => {
      versions.sort((a, b) => a.partial - b.partial || VERSION_ORDER(a.row) - VERSION_ORDER(b.row));
      const lead = versions[0].row;
      const said = versions.find((v) => v.row.opening && v.row.language === 'en') || versions.find((v) => v.row.opening);
      const extents = reach(versions);
      const spans = M.fragmentChapterSpans({ extent: extents[0], additional_extents: extents.slice(1) }, chapter)
        .filter((span, n, every) => every.findIndex((one) => one.start === span.start && one.end === span.end) === n);
      const undated = Boolean(M.compositionDateLabel(lead));
      return Object.freeze({
        id: lead.id || 'row-' + seq,
        seq,
        versions,
        author: lead.author,
        person: lead.person || slug(lead.author),
        work: lead.work,
        workId: lead.work_id,
        locator: lead.locator,
        date: lead.date || '',
        dateText: lead.date_text ? recorded(lead.date_text).split(/[,(]/)[0].trim() : undated ? '' : String(lead.date || ''),
        undated,
        published: lead.first_published ? 'First published ' + recorded(lead.first_published) : '',
        relation: relationOf(lead, chapters),
        spans,
        extents,
        opening: said ? said.row.opening : '',
        openingLanguage: said ? said.row.language : '',
        words: (said ? said.row : (versions.find((v) => v.row.language === 'en') || versions[0]).row).text_words || 0
      });
    });
    made.set(rows, out);
    return out;
  }

  /* ----------------------------------------------------------- selection */

  const touches = (passage, focus) => !focus || !focus.key || passage.spans.some((span) =>
    span.start <= focus.last && (span.end === null || span.end >= focus.first));

  const speaks = (passage, voice) => !voice || passage.versions.some((v) => M.matchesVoice(v.row, voice));

  function select(passages, { verses = '', voice = '', only = '' }) {
    const focus = M.parseVerses(verses);
    const near = passages.filter((one) => touches(one, focus));
    const spoken = near.filter((one) => speaks(one, voice));
    return { near, spoken, chosen: only ? spoken.filter((one) => one.person === only) : spoken };
  }

  /** Who is here, with how much, in the order they first appear. */
  function people(passages) {
    const out = new Map();
    for (const one of passages) {
      if (!one.author) continue;
      const seen = out.get(one.person);
      if (seen) seen.count += 1;
      else out.set(one.person, { person: one.person, name: one.author, count: 1 });
    }
    return Array.from(out.values()).sort((a, b) => (a.name < b.name ? -1 : a.name > b.name ? 1 : 0));
  }

  const start = (one) => (one.spans.length ? (one.spans[0].crossesBefore ? 0 : one.spans[0].start) : Infinity);
  const end = (one) => (one.spans.length ? one.spans[0].end ?? Infinity : Infinity);
  const byDate = (a, b) => a.undated - b.undated || (Number(a.date) || 0) - (Number(b.date) || 0) || a.seq - b.seq;
  const byPlace = (a, b) => start(a) - start(b) || end(a) - end(b) || byLocator(a.locator, b.locator) || a.seq - b.seq;

  function byWork(passages) {
    const groups = new Map();
    for (const one of passages) {
      const key = [one.person, one.workId || one.work, one.date, one.dateText, one.undated].join('\n');
      if (!groups.has(key)) {
        groups.set(key, { key, kind: 'work', author: one.author, person: one.person, work: one.work,
          date: one.date, dateText: one.dateText, undated: one.undated, published: one.published, seq: one.seq, passages: [] });
      }
      groups.get(key).passages.push(one);
    }
    const name = (group) => group.author + '\n' + group.work;
    return Array.from(groups.values()).map((group) => {
      group.passages.sort(byPlace);
      return group;
    }).sort((a, b) => a.undated - b.undated ||
      (a.undated ? (name(a) < name(b) ? -1 : 1) : byDate(a, b)));
  }

  function byVerse(passages) {
    const groups = new Map();
    for (const one of passages.slice().sort((a, b) => start(a) - start(b) || byDate(a, b))) {
      const verse = start(one);
      const key = 'v' + verse;
      if (!groups.has(key)) {
        groups.set(key, { key, kind: 'verse', verse, undated: false, passages: [],
          label: verse === 0 ? 'Continuing from the chapter before' : verse === Infinity ? 'On the chapter' : 'Verse ' + verse });
      }
      groups.get(key).passages.push(one);
    }
    return Array.from(groups.values());
  }

  /** On these verses; in passing; on the whole book. Never mixed, always counted. */
  function arrange(passages, order) {
    return TIERS.map((id) => {
      const mine = passages.filter((one) => one.relation === id);
      return { id, passages: mine, works: new Set(mine.map((one) => one.workId || one.author + one.work)).size,
        groups: order === 'verse' ? byVerse(mine) : byWork(mine) };
    }).filter((tier) => tier.passages.length);
  }

  /** How many passages each group may show at first, so a long chapter stays short. */
  function firstRows(groups, budget) {
    const cost = (cap) => groups.reduce((n, group) => n + Math.min(cap, group.passages.length), 0);
    let cap = 1;
    for (const next of [2, 3, 4, 6, 8, 12, 20, 40, Infinity]) {
      if (cost(next) > budget) break;
      cap = next;
    }
    return cap;
  }

  /** How many of these passages stand on any of these verses. */
  const standingOn = (passages, first, last) =>
    passages.filter((one) => touches(one, { key: true, first, last })).length;

  /* --------------------------------------------------------------- words */

  const chapterName = (book, chapter) => (book.token === 'Ps' ? 'Psalm' : book.name) + ' ' + chapter;
  const dashed = (verses) => String(verses).replace('-', '\u2013');
  const placeName = (book, chapter, verses) => chapterName(book, chapter) + (verses ? ':' + dashed(verses) : '');

  /** "8:28", "8:28–30", "8:31–9:5". */
  function place(extent) {
    if (!extent.first_chapter || !extent.first_verse || !extent.last_chapter || !extent.last_verse) return 'no verse';
    const first = extent.first_chapter + ':' + extent.first_verse;
    if (extent.first_chapter !== extent.last_chapter) return first + '\u2013' + extent.last_chapter + ':' + extent.last_verse;
    return extent.first_verse === extent.last_verse ? first : first + '\u2013' + extent.last_verse;
  }

  const sameBook = (passage) => passage.extents[0].token;
  const isHere = (passage, extent, chapter) => extent.token === sameBook(passage) &&
    extent.first_chapter <= chapter && chapter <= extent.last_chapter;

  /** The places in this chapter, shortest true form first; the rest are counted, not listed. */
  function herePlaces(passage, chapter) {
    const here = passage.extents.filter((extent) => isHere(passage, extent, chapter))
      .sort((a, b) => a.first_chapter - b.first_chapter || a.first_verse - b.first_verse).map(place);
    return here.length ? here : [place(passage.extents[0])];
  }

  /** Every other place this passage is recorded on, in canon order. */
  function otherPlaces(passage, chapter, canon) {
    const order = new Map(canon.map((book, n) => [book.token, n]));
    const out = new Map();
    const put = (token, number, verses, label) => {
      const book = M.bookOf(canon, token);
      if (!book || number < 1 || number > book.chapters) return;
      const key = token + number + ':' + verses;
      if (!out.has(key)) out.set(key, { token, chapter: number, verses, label: label || placeName(book, number, verses), rank: order.get(token) });
    };
    for (const extent of passage.extents) {
      if (!isHere(passage, extent, chapter)) {
        const one = extent.first_chapter === extent.last_chapter;
        const book = M.bookOf(canon, extent.token);
        put(extent.token, extent.first_chapter, one
          ? extent.first_verse + (extent.last_verse === extent.first_verse ? '' : '-' + extent.last_verse) : '',
        book && !one ? (book.token === 'Ps' ? 'Psalms' : book.name) + ' ' + place(extent) : '');
      } else if (extent.last_chapter - extent.first_chapter <= 3) {
        for (let n = extent.first_chapter; n <= extent.last_chapter; n += 1) {
          if (n !== chapter) put(extent.token, n, '');
        }
      }
    }
    return Array.from(out.values()).sort((a, b) => a.rank - b.rank || a.chapter - b.chapter || parseInt(a.verses || 0, 10) - parseInt(b.verses || 0, 10));
  }

  /** English names throughout; the site's own list gives Spanish its Spanish name. */
  const languageName = (code) => (code === 'es' ? 'Spanish' : M.sayLanguage(code)) || 'Language not recorded';

  /** "English (machine)", "Latin": what this passage can be read in. */
  function languages(passage) {
    const out = [];
    for (const { row } of passage.versions.slice().sort((a, b) => (b.row.language === 'en') - (a.row.language === 'en'))) {
      const name = languageName(row.language);
      const word = row.voice === M.TRANSLATION ? translationKind(row) || 'maker unknown' : '';
      const said = word ? name + ' (' + word + ')' : name;
      if (!out.includes(said)) out.push(said);
    }
    return out;
  }

  /** The opening words cut at a word, so that two lines hold them. */
  function opening(said) {
    let text = (/^[a-z]/.test(said) ? '… ' : '') + said;
    const whole = text.length <= 118 && /[.!?]["”’)]*$/.test(text);
    if (text.length > 118) text = text.slice(0, text.lastIndexOf(' ', 114));
    text = text.replace(/[\s,;:–—-]+$/, '');
    if (!whole) text += /[.!?]["”’)]*$/.test(text) ? ' …' : '…';
    // The last two words stay together, so that no line holds one short word.
    return text.replace(/ (\S+(?: …)?)$/, '\u00a0$1');
  }

  /** Whose words these are, said above them. */
  function credit(row) {
    const language = languageName(row.language);
    if (row.voice !== M.TRANSLATION) return row.voice === M.ORIGINAL ? language + ', the author’s own language' : language;
    const names = M.joinNames(row.translators);
    const kind = translationKind(row);
    const how = kind === 'machine' ? 'Machine translation' : kind === 'machine-assisted' ? 'Machine-assisted translation' : 'Translation';
    return (names ? how + ' by ' + names : how + '; no translator is named') +
      (kind ? '' : '. The record does not say whether a person or a machine made it');
  }

  /** The licence a reader must be told of, in its short form. */
  function licenceName(note) {
    const said = String(note || '');
    const by = said.match(/CC BY(?:-(?:SA|NC|ND))*(?: ?\d\.\d)?/);
    const spelled = said.match(/Creative Commons Attribution((?:[- ](?:NonCommercial|ShareAlike|NoDerivatives))*)(?: (\d\.\d))?/i);
    if (!by && spelled) {
      return 'CC BY' + spelled[1].replace(/[- ]NonCommercial/i, '-NC').replace(/[- ]ShareAlike/i, '-SA').replace(/[- ]NoDerivatives/i, '-ND') +
        (spelled[2] ? ' ' + spelled[2] : '');
    }
    return by ? by[0] : /CC0/.test(said) ? 'Public domain (CC0)' : '';
  }

  const stopped = (text) => { const said = String(text || '').trim(); return said && !/[.!?]$/.test(said) ? said + '.' : said; };

  /** A reference another reader can check, in plain text and as BibTeX. */
  function citation(passage, row, where, address, day) {
    const locator = row.locator && !where.endsWith(row.locator) ? row.locator : '';
    const text = [
      stopped([passage.author, passage.work, locator].filter(Boolean).join(', ')),
      stopped('On ' + where), stopped(credit(row)), stopped(row.edition), stopped(row.edition_published),
      'Catena Omnia, ' + address + ' (read ' + day + ').'
    ].filter(Boolean).join(' ');
    const safe = (value) => String(value).replace(/[{}\\]/g, '').replace(/([&%$#_])/g, '\\$1');
    const bibtex = '@misc{' + slug(passage.person + '-' + where) + ',\n' + [
      ['author', '{' + safe(passage.author) + '}'],
      ['title', safe(passage.work + (locator ? ', ' + locator : ''))],
      ['note', safe('On ' + where + '. ' + stopped(credit(row)))],
      ['howpublished', safe([row.edition, row.edition_published].filter(Boolean).join('. '))],
      ['url', address.replace(/[{}\\]/g, '')],
      ['urldate', day]
    ].map(([key, value]) => '  ' + key + ' = {' + value + '}').join(',\n') + '\n}';
    return { text, bibtex };
  }

  /** The commentary languages worth offering on this chapter. */
  function voiceOptions(passages, wanted) {
    const has = (voice) => passages.some((one) => speaks(one, voice));
    const rows = passages.flatMap((one) => one.versions.map((v) => v.row));
    const options = [{ value: '', label: 'All languages' }];
    if (has('english')) options.push({ value: 'english', label: 'English' });
    if (has('english:human')) options.push({ value: 'english:human', label: 'English, no machine translation' });
    if (has(M.ORIGINAL)) options.push({ value: M.ORIGINAL, label: 'The author’s own language' });
    const others = new Set(rows.filter((row) => row.voice === M.TRANSLATION && row.language && row.language !== 'en')
      .map((row) => row.language));
    for (const code of Array.from(others).sort()) {
      options.push({ value: M.TRANSLATION + ':' + code, label: languageName(code) + ' translation' });
    }
    if (wanted && !options.some((one) => one.value === wanted)) {
      options.push({ value: wanted, label: voiceName(wanted) + (has(wanted) ? '' : ' (none here)') });
    }
    return options;
  }

  function voiceName(voice) {
    if (!voice) return 'All languages';
    if (voice === 'english') return 'English';
    if (voice === 'english:human') return 'English, no machine translation';
    if (voice === M.ORIGINAL) return 'The author’s own language';
    return languageName((M.parseVoiceKey(voice) || {}).language) + ' translation';
  }

  return { passagesOf, select, people, arrange, firstRows, standingOn, touches, speaks,
    many, chapterName, placeName, place, dashed, recorded, languageName, herePlaces, otherPlaces, languages, opening, credit,
    licenceName, citation, voiceOptions, voiceName };
}));
