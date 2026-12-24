/* A typed Bible reference to this site's address: canon token, Vulgate chapter,
 * verses '' | '3' | '3-8'. Pure. A number that differs between Bibles is a
 * `choice`, or an `exact` with a `note`. The caller checks last verses, and
 * finishes `from`-last for "ff" and for a range into another chapter.
 *
 * Numbering, as tools/tests/test_catena_reference.py checks it: the Douay's
 * psalm-numbering.tsv, deuterocanon-numbering.tsv and book-index.tsv
 * (challoner-gutenberg-1581); for Joel and Malachi `citation_divergences` in
 * src/sources/calendars/postconciliar/propers.yaml. */

'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.CatenaReference = api;
}(typeof self !== 'undefined' ? self : this, function () {

  // Names beyond the canon's own, folded. A name's start is found by rule, so
  // "exod" and "1 tim" are not listed.
  const NAMES = `Gen:gn
Ex:exodo exodi
Lev:lv levitico levitici
Num:nm nb numeros numeri numerorum
Deut:dt deuteronomio deuteronomium deuteronomii
Jos:josue
Judg:jud jdg jgs judicum jueces jc
Ruth:rt
1Par,2Par:chronicles paralipomenon paralipomenos cronicas
1Esd:ez esdras esdrae
1Esd,2Esd:!esdras esdrae
2Esd:nehemias nehemiae
Tob:tobias tb tobiae
Jdt:jdth jt jud
Esth:ester es
Job:jb
Ps:pss psm pslm psalmi psalmus psalmo salmos slm
Prov:prv proverbios proverbia proverbiorum
Eccles:eccl ecc eccle ec qoheleth koheleth ecl eclesiastes
Cant:songsongs songsolomon sos sg ss ct cnt canticles canticlecanticles canticumcanticorum cantares cantarcantares
Wis:wisdomsolomon ws wisd sapientiae sabiduria sb
Ecclus:bensira wisdombensira ecclesiasticus eccli ec eclesiastico eclo
Is:isaias isaiae
Jer:jeremias jr jeremiae
Lam:lamentationsjeremiah lm lamentaciones lamentationes threni
Bar:br
Ezech:ez ezk ezequiel ezechielis
Dan:dn danielis
Os:osee oseas
Joel:jl joelis
Amos:am
Abd:abdias abdiae
Jon:jonas jnh jonae
Mich:micheas miqueas michaeae
Nah:nahum
Hab:habacuc hb habakuk
Soph:sophonias zp sofonias so
Agg:aggeus hg ageo
Zach:zacharias zc zacarias
Mal:malachias ml malaquias
1Mach,2Mach:maccabees machabees mcc machabaeorum macabeos m
Matt:mt mateo matthaeum matthaeus
Mark:mk mrk mr mc marcos marcum marcus
Luke:lk lc lucas lucam
John:jn jhn juan johannes joannes joannem
Acts:hechos hch actus
Rom:rm romanos
1Cor,2Cor:corinthians corinthios corintios
Gal:galatas
Eph:efesios ephesios
Phil:php phlp pp flp filipenses philippenses
Col:colosenses colossenses
1Thess,2Thess:thessalonians ts tesalonicenses thessalonicenses
1Tim,2Tim:timothy tm timoteo timotheum
Tit:tt tito titum
Philem:phlm phm flm filemon philemonem
Heb:hb hebreos hebraeos
James:jas jm santiago stgo jacobi
1Pet,2Pet:peter pt p pedro petri
1John,2John,3John:!jn jhn j juan joannis
Jude:jud jd judas judae
Apoc:rv re revelations apocalypse apocalipsis apocalypsis apc
1Kings,2Kings:sm s samuelis kingdoms regnorum`;
  // Modern reading first.
  const KINGS = { 1: ['3Kings', '1Kings'], 2: ['4Kings', '2Kings'], 3: ['3Kings'], 4: ['4Kings'] };
  const KINGS_NAMES = 'kings king kgs kg ki k reg regum reyes re';

  // Token, chapter, verses to take off, name.
  const PARTS = new Map([['susanna susana sus', 'Dan', 13, 0, 'Susanna'],
    ['beldragon belanddragon bel', 'Dan', 14, 1, 'Bel and the Dragon'],
    ['letterofjeremiah epistleofjeremiah epjer', 'Bar', 6, 0, 'The Letter of Jeremiah']]
    .flatMap((part) => part[0].split(' ').map((name) => [name, part.slice(1)])));
  const NOT_HELD = /^[34](?:es|ez|ma)/;

  const STOP = new Set(('the of to and st saint san santo epistle letter book gospel according prophecy ' +
    'prophet holy paul apostle apostles apostoles apostolorum de del la el los las a al carta libro evangelio segun liber ad in ' +
    'epistola evangelium secundum').split(' '));
  const ORDINAL = {};
  ['first primera primero primer prima primus', 'second segunda segundo secunda secundus',
    'third tercera tercero tercer tertia tertius', 'fourth cuarta cuarto quarta quartus']
    .forEach((line, at) => line.split(' ').forEach((word) => { ORDINAL[word] = at + 1; }));
  const CHAPTER = /^(?:chapters?|chap|chs?|caps?|capitulo|caput|cc?)$/;
  const VERSE = /^(?:verses?|vers|ver|versiculos?|vv?)$/;

  // `english`: Hebrew psalm numbers, titles unnumbered, Vulgate chapters.
  const LABELS = [
    ['vulgate', 'vulgat[ae]|vulg?|vg|lxx|douay(?:[ -]*rheims)?|dr[abc]?'],
    ['hebrew', 'hebrew|heb|mt|nabre?'],
    ['english', 'kjv|nkjv|rsv(?:-?2?ce)?|nrsv(?:-?ce|ue)?|esv|niv|nasb']
  ];
  const LABEL = LABELS.map((pair) => pair[1]).join('|');
  const TAIL = new RegExp('(\\d[a-z]{0,2}[\\s,)\\]]*[\\s(\\[]+)(' + LABEL + ')\\.?[\\s)\\]]*$');

  // Hebrew psalms not simply one less here: [psalm here, added to the verse,
  // Hebrew first, last, whole piece].
  const PIECES = {
    9: [[9, 0, 1, 21, '']], 10: [[9, 21, 1, 18, '22-39']],
    114: [[113, 0, 1, 8, '1-8']], 115: [[113, 8, 1, 18, '9-26']],
    116: [[114, 0, 1, 9, ''], [115, -9, 10, 19, '']],
    147: [[146, 0, 1, 11, ''], [147, -11, 12, 20, '']]
  };
  // `english_offset` by Hebrew psalm; x where not uniform.
  const TITLES = '0x1x11111011x000011x11000000x1100101011111xx11111022x21x1112111110' +
    '11110x001110011011100110010000000x01000001x0000000000000000x000000000x000101000x000x';

  const squash = (name) => String(name).toLowerCase().replace(/[^a-z0-9]/g, '');
  const span = (first, last) => (!first ? '' : first === last || !last ? String(first) : first + '-' + last);

  let made;
  function indexOf(canon) {
    if (made && made.canon === canon) return made;
    const books = Array.isArray(canon) ? canon : [];
    const byToken = new Map(), keys = new Map();
    for (const book of books) byToken.set(book.token, book);
    const add = (key, tokens) => {
      const known = tokens.filter((token) => byToken.has(token));
      if (known.length) keys.set(key, Array.from(new Set((keys.get(key) || []).concat(known))));
    };
    for (const n of [1, 2, 3, 4]) for (const name of KINGS_NAMES.split(' ')) add(n + name, KINGS[n]);
    for (const name of ['kings', 'kgs', 'reyes', 'regum']) add(name, ['3Kings', '4Kings', '1Kings', '2Kings']);
    for (const line of NAMES.split('\n')) {
      const tokens = line.split(':')[0].split(',');
      // `!`: the bare name is another book's. Short forms need their numeral too.
      const bare = !line.includes('!');
      for (const name of line.replace('!', '').split(':')[1].split(' ')) {
        if (tokens[1]) tokens.forEach((token, at) => add((at + 1) + name, [token]));
        if (!tokens[1] || (bare && name.length > 2)) add(name, tokens);
      }
    }
    for (const book of books) for (const own of [book.token, book.name]) {
      if (!keys.has(squash(own))) add(squash(own), [book.token]);
    }
    made = { canon, byToken, keys, order: books.map((book) => book.token) };
    return made;
  }

  // Folded text, with each character's place in the original.
  function plain(text) {
    let raw = String(text || '').slice(0, 300);
    if (/%[0-9a-f]{2}/i.test(raw)) { try { raw = decodeURIComponent(raw); } catch (_) { /* kept */ } }
    raw = raw.replace(/^\s*#?(?:ref=)?/i, '').replace(/\+/g, ' ');
    let out = '';
    const at = [];
    for (let i = 0; i < raw.length; i += 1) {
      const mapped = raw[i] === '\n' ? ';' : raw[i].normalize('NFKD').replace(/[\u0300-\u036f]/g, '')
        .toLowerCase().replace(/[\u2010-\u2015\u2212]/g, '-').replace(/[^a-z0-9:.,;\-/()[\]&]/g, ' ');
      for (const letter of mapped) { out += letter; at.push(i); }
    }
    return { raw, text: out, slice: (from) => raw.slice(from < at.length ? at[from] : raw.length) };
  }

  function roman(word) {
    if (!/^(?=.)c{0,3}(?:xc|xl|l?x{0,3})(?:ix|iv|v?i{0,3})$/.test(word)) return 0;
    const worth = { i: 1, v: 5, x: 10, l: 50, c: 100 };
    return Array.from(word).reduce((sum, letter, i) =>
      sum + (worth[letter] < worth[word[i + 1]] ? -1 : 1) * worth[letter], 0);
  }

  const sorted = (index, tokens) => index.order.filter((token) => tokens.has(token));

  // As written, then as the start of a name.
  function look(index, key, prefix) {
    const tries = [key];
    if (/^i[aeou]/.test(key)) tries.push('j' + key.slice(1));
    const joined = key.match(/^(i{1,3}|iv)([a-z]{2,})$/);
    if (joined) tries.push(roman(joined[1]) + joined[2]);
    for (const one of tries) if (index.keys.has(one)) return index.keys.get(one);
    if (!prefix) return null;
    for (const one of tries) {
      if (one.replace(/^\d/, '').length < 2) continue;
      const found = new Set();
      index.keys.forEach((tokens, name) => {
        if (name.startsWith(one)) tokens.forEach((token) => found.add(token));
      });
      if (found.size && found.size < 6) return sorted(index, found);
    }
    return null;
  }

  function readName(index, text) {
    const numeral = text.match(/^(?:1st|2nd|3rd|4th|[1-4](?:[ao]|ra|da|ro|do|er)?)(?![a-z0-9])|^[1-4](?=[a-z])/);
    let end = numeral ? numeral[0].length : 0, n = numeral ? Number(numeral[0][0]) : 0;
    const name = text.slice(end).match(/^[\s.-]*([a-z][a-z.\s-]*)/);
    const found = { tokens: null, key: '', part: null, chapter: 0, end };
    if (!name) return found;
    found.end = end += name[0].length;
    let words = name[1].split(/[^a-z]+/).filter(Boolean);
    const ordinal = n ? -1 : words.findIndex((word) => ORDINAL[word]);
    if (ordinal >= 0) n = ORDINAL[words.splice(ordinal, 1)[0]];
    else if (!n && words.length > 1 && /^(?:i{1,3}|iv)$/.test(words[0])) n = roman(words.shift());
    if (words[0] === 'the') words.shift();
    const said = words.filter((word) => !STOP.has(word));
    if (said[0] && !PARTS.has(words.join(''))) words = said;
    const key = (some) => (n || '') + some.join('');
    found.key = key(words);
    const known = (some, prefix) => {
      found.part = PARTS.get(key(some)) || null;
      return found.part ? [found.part[0]] : some.length ? look(index, key(some), prefix) : null;
    };
    // "John iii. 16", "Jude v. 3"
    const left = words.slice();
    let verse = '', chapter = 0, tokens = known(left, left.length === 1);
    while (!tokens && left.length > 1) {
      const word = left.pop();
      if (VERSE.test(word) && !verse && !chapter) verse = word;
      else if (!chapter && roman(word) && !CHAPTER.test(word)) chapter = roman(word);
      else if (!CHAPTER.test(word)) break;
      tokens = known(left, left.length === 1);
    }
    if (!tokens) { tokens = known(words, true); verse = chapter = 0; }
    found.single = !!found.part || (tokens || []).every((token) => index.byToken.get(token).chapters === 1);
    return Object.assign(found, { tokens, chapter: chapter || (verse && (found.single ? 1 : verse === 'v' ? 5 : 0)) || 0 });
  }

  const VERSES = /^(\d+)(?:\s*(ff?|sqq?|ss?)(?![a-z])|[a-z]{1,2}(?![a-z]))?/;

  function readNumbers(text, chapter, single, psalms) {
    const got = { chapter, first: 0, last: 0, from: 0, pair: 0, half: '', into: 0, chapters: 0, end: 0 };
    text = text.replace(/(^|[\d\s:.,])((?:versiculos?|verses?|vers?|vv?)\.?)(?=\s*\d)/g,
      (all, before, word) => before + ':'.padEnd(word.length));
    let comma = false;
    const eat = (pattern) => {
      const hit = text.slice(got.end).match(pattern);
      if (hit) got.end += hit[0].length;
      return hit;
    };
    // "50 (51)", "50/51", "50:3 (51:3)".
    const pairing = (verse) => {
      const hit = psalms && !got.pair && eat(new RegExp('^\\s*[/([][a-z.\\s]*(\\d+)' +
        (verse ? '\\s*[:.,][\\d\\s-]+' : '') + '[a-z\\s]*[)\\]]?'));
      if (hit) got.pair = Number(hit[1]);
    };
    const verses = () => {
      const one = eat(VERSES);
      if (!one) return;
      got.first = got.last = Number(one[1]);
      if (/^(?:f|sq|s)$/.test(one[2])) got.last += 1;
      else if (one[2]) got.from = got.first;
      else {
        const cross = text.slice(got.end).match(/^\s*-\s*(\d+)\s*([:.,])\s*(\d+)[a-z]?/);
        // "7,15-8,4" crosses; "7,15-18,20" is a list.
        if (cross && (cross[2] !== ',' || (comma && Number(cross[1]) === got.chapter + 1))) {
          eat(/^.*?[:.,]\s*\d+[a-z]?/);
          if (Number(cross[1]) === got.chapter) got.last = Number(cross[3]);
          else got.into = Number(cross[1]);
          return;
        }
        const end = eat(/^\s*-\s*(\d+)(?:[a-z]{1,2}(?![a-z]))?/);
        // "105-12" is 105-112.
        if (end) got.last = Number(Number(end[1]) < got.first ? one[1].slice(0, -end[1].length) + end[1] : end[1]);
      }
    };
    eat(/^[\s:.,([-]+/);
    if (!chapter) {
      const head = text.slice(got.end).match(/^(\d+)\s*([ab](?![a-z]))?(\s*[:.]\s*\d)?/);
      if (!head) { got.end = 0; return got; }
      got.chapter = Number(head[1]);
      if (single && !head[3] && (got.chapter > 1 || /^\d+\s*-/.test(head.input))) {
        got.chapter = 1;
        verses();
        return got;
      }
      got.half = head[2];
      eat(/^\d+(?:\s*[ab](?![a-z]))?/);
      pairing();
      const more = eat(/^\s*-\s*(\d+)(?:\s*:\s*\d+)?/);
      if (more) { got.chapters = Number(more[1]); return got; }
      const mark = text.slice(got.end).match(/^[\s:.,]+(?=\d)/);
      if (!mark) return got;
      comma = mark[0].trim() === ',';
      got.end += mark[0].length;
    }
    verses();
    pairing(true);
    return got;
  }

  const MODERN = ' in most modern Bibles (Hebrew numbering)', OLD = ' in the Vulgate and Douay';
  const plainly = (h) => h < 9 || h > 147;
  const hebrewOf = (n) => ({ 9: '9–10', 113: '114–115', 114: '116', 115: '116', 147: '147' }[n] || (plainly(n) ? n : n + 1));

  function fromHebrew(h, first, last) {
    const pieces = PIECES[h] || [[plainly(h) ? h : h - 1, 0, 1, 999, '']];
    return pieces.filter((piece) => !first || (first <= piece[3] && last >= piece[2])).map((piece) => ({
      chapter: piece[0],
      verses: first ? span(Math.max(first, piece[2]) + piece[1], Math.min(last, piece[3]) + piece[1]) : piece[4],
      why: 'Psalm ' + h + (pieces[1] ? ':' + piece[2] + '–' + piece[3] : '') + MODERN
    }));
  }

  function psalm(got, system, notes) {
    const n = got.chapter, first = got.first, last = got.last;
    const less = Number(TITLES[n - 1]);
    if (got.half && (n === 9 || n === 113)) {
      return fromHebrew(n + (n > 9 ? 1 : 0) + (got.half === 'b' ? 1 : 0), first, last);
    }
    if (got.pair) {
      for (const [v, h] of [[n, got.pair], [got.pair, n]]) {
        const here = (one) => one.chapter === v;
        if (Math.max(v, h) > 150 || !fromHebrew(h).some(here)) continue;
        return [fromHebrew(h, first, last).find(here) || { chapter: v, verses: span(first, last), why: '' }];
      }
      return 'Psalm ' + n + ' and Psalm ' + got.pair + ' are not one psalm in the two numberings.';
    }
    if (first && less !== 0 && !(system === 'english' && less) && system !== 'vulgate') {
      notes.push('Bibles that leave psalm titles unnumbered (KJV, RSV) ' + (less ? 'count ' + less + ' fewer in this one: their verse ' +
        first + ' is verse ' + (first + less) + ' here.' : 'may count these verses differently.'));
    }
    // The Douay prints 115 from verse 10 and 147 from verse 12.
    const back = n === 115 && first > 10 ? 9 : n === 147 && first > 11 ? 11 : 0;
    const vulgate = { chapter: n, verses: first ? span(first - back, last - back) : '',
      why: 'Psalm ' + n + OLD + ', ' + hebrewOf(n) + ' in most modern Bibles' };
    const add = (system === 'english' && first && less) || 0;
    const hebrew = fromHebrew(n, first && first + add, last + add);
    if (system === 'vulgate') return [vulgate];
    if (system) return hebrew;
    if (n === 9) notes.push('Psalm 9 here is Psalms 9 and 10 in most modern Bibles.');
    if (n === 9 || plainly(n)) return [vulgate];
    return hebrew.some((one) => one.chapter === n && one.verses === vulgate.verses) ? hebrew : hebrew.concat(vulgate);
  }

  /** Joel 3 = 2:28-32 here, Joel 4 = 3; Malachi 3:19-24 = 4:1-6. */
  function prophet(token, got, system, notes) {
    const n = got.chapter, first = got.first, last = got.last, nabre = ' in Bibles with the Hebrew chapters (NABRE)';
    const at = (chapter, less, end, why) => ({ chapter, verses: first ? span(first - less, Math.min(last, end) - less) : '', why });
    if (token === 'Mal') {
      if (n === 3 && (!first || last > 18)) notes.push('Malachi 4 here is Malachi 3:19–24' + nabre + '.');
      return [n < 3 || n > 3 || last < 19 ? at(n, 0, 999, '') : first < 19 ? at(3, 0, 18, '') : at(4, 18, 999, '')];
    }
    if (n === 4) return [at(3, 0, 999, 'Joel 4' + nabre)];
    const here = at(n, 0, 999, 'Joel 3 in the Vulgate, Douay, KJV and RSV, Joel 4' + nabre);
    if (n < 3 || system === 'vulgate' || system === 'english') return [here];
    const early = first > 5 ? [] : [Object.assign(at(2, -27, 5, 'Joel 3' + nabre), first ? {} : { verses: '28-32' })];
    return system === 'hebrew' ? early : [here].concat(early);
  }

  function label(book, chapter, verses) {
    return (book.token === 'Ps' ? 'Psalm' : book.name) + ' ' + chapter + (verses ? ':' + verses.replace('-', '–') : '');
  }

  function parseReference(text, canon) {
    const index = indexOf(canon), typed = plain(text);
    const start = typed.text.match(/^[^a-z0-9]*(?:(?:cf|cfr|see|vide)\b[\s.:]*)?/)[0].length;
    const said = typed.raw.trim(), range = (message) => ({ kind: 'range', message });
    if (!said) return { kind: 'empty' };
    const stop = typed.text.indexOf(';', start);
    let body = typed.text.slice(start, stop < 0 ? undefined : stop), system = '';
    const tail = body.match(TAIL);
    if (tail) {
      system = LABELS.find((pair) => new RegExp('^(?:' + pair[1] + ')$').test(tail[2]))[0];
      body = body.slice(0, tail.index + tail[1].length);
    }
    const found = readName(index, body), key = found.key, tokens = found.tokens, part = found.part;
    const name = typed.slice(start).slice(0, found.end).replace(/[\s.,:;-]+$/, '');
    if (!tokens) {
      const answer = { kind: 'unknown', text: said, part: (key && name) || said, suggestions: near(index, key) };
      if (NOT_HELD.test(key)) answer.note = 'That book is not in this canon.';
      return answer;
    }
    const got = readNumbers(body.slice(found.end), found.chapter, found.single, tokens[0] === 'Ps');
    const notes = [], n = got.chapter || 1;
    if (/(?:^|\D)0+(?!\d)/.test(body.slice(found.end, found.end + got.end))) {
      return range('Chapters and verses are counted from 1.');
    }
    if (got.last < got.first || (got.into && got.into < n) || (got.chapters && got.chapters < n)) {
      return range('That range runs backwards.');
    }
    got.chapter = n;

    let options = [], limit = 'There is no such verse in that numbering.';
    for (const token of tokens) {
      const book = index.byToken.get(token), last = book.chapters;
      const put = (chapter, verses) => options.push({ token, chapter, verses, why: '' });
      if (part) {
        notes.push(part[3] + ' is ' + label(book, part[1], '') + ' here.');
        if (n !== 1 && n !== part[1]) return range(notes[0]);
        // Bel 1 closes Daniel 13.
        if (got.first && got.first <= part[2]) put(13, '65');
        else put(part[1], got.first ? span(got.first - part[2], got.last - part[2]) : '');
      } else if (last === 1 && n > 1 && !got.first && !found.chapter) {
        // "Jud 5" may be Jude, verse 5.
        put(1, String(n));
      } else if (n > last && !(token === 'Joel' && n === 4)) {
        limit = token === 'Ps' ? 'Psalms are numbered 1 to 150.'
          : book.name + ' has ' + (last === 1 ? 'one chapter.' : last + ' chapters.');
      } else if (/^(?:Ps|Joel|Mal)$/.test(token)) {
        const places = token === 'Ps' ? psalm(got, system, notes) : prophet(token, got, system, notes);
        if (typeof places === 'string') return range(places);
        for (const place of places) options.push(Object.assign({ token }, place));
      } else put(n, span(got.first, got.last));
    }

    const kings = /^\d?(?:k|re)/.test(key) && !/^\d?(?:kingd|regn)/.test(key) && /Kings/.test(tokens[0]);
    if (kings) {
      // A label settles "1 Kings".
      if (/^\d/.test(key) && system && options.length > 1) {
        options = options.filter((one) => (one.token[0] < 3) === (system === 'vulgate'));
      }
      for (const one of options) {
        one.why = index.byToken.get(one.token).name + ' in modern Bibles, ' + one.token[0] + ' Kings' + OLD;
      }
    }
    if (!options.length) return range(limit);
    const only = !options[1], one = options[0];
    if (only && one.why && (kings || one.chapter !== n || one.verses !== span(got.first, got.last))) {
      notes.unshift('This is ' + one.why + '.');
    }
    if (/^[12]es/.test(key)) {
      notes.push('This is ' + index.byToken.get(tokens[0]).name + ', which the Douay calls ' + key[0] +
        ' Esdras; the apocryphal book of that name is not in this canon.');
    }
    if (!only && tokens[1]) notes.push('“' + name + '” can mean more than one book.');
    else if (!only && tokens[0] === 'Ps') notes.push('Psalms are numbered here as in the Vulgate and Douay.');
    if (got.into) notes.push('The passage opens at verse ' + got.first + ' and runs on into chapter ' + got.into + '.');
    else if (got.from) notes.push('Read on from verse ' + got.first + '.');
    if (got.chapters) notes.push('Only the first chapter of the range is opened.');

    const over = (!tail ? typed.slice(start + found.end + got.end) : stop < 0 ? '' : typed.slice(stop))
      .replace(/^[\s.,;:&()\]–—-]+|[\s.,;:!?)\]”"’']+$/g, '');
    if (over) notes.push('Read as far as this; “' + over + '” was left out.');

    const shown = options.map((one) => {
      const book = index.byToken.get(one.token), why = one.why || (tokens[1] && book.title) || '';
      const verses = got.into ? '' : one.verses;
      const place = { book: one.token, chapter: one.chapter, verses, label: label(book, one.chapter, verses) };
      if (got.from || got.into) place.from = parseInt(one.verses, 10);
      // The caller may fill `incipit` with the opening words it holds.
      return only ? place : Object.assign(place, { why }, one.token === 'Ps' ? { incipit: '' } : {});
    });
    const answer = Object.assign(only ? { kind: 'exact' } : { kind: 'choice', options: shown }, only && shown[0],
      { note: Array.from(new Set(notes)).join(' ') });
    if (over) answer.rest = over;
    return answer;
  }

  const naming = (index, tokens) => tokens.map((token) => ({ book: token, name: index.byToken.get(token).name }));

  const cuts = (word) => [word].concat(Array.from(word, (_, i) => word.slice(0, i) + word.slice(i + 1)));

  // One letter wrong, missing, added or swapped.
  function near(index, key) {
    const bare = key.replace(/^\d/, ''), mine = new Set(cuts(bare)), close = new Set();
    if (bare.length > 2) index.keys.forEach((tokens, name) => {
      const other = name.replace(/^\d/, '');
      if (other.length > 3 && cuts(other).some((cut) => mine.has(cut))) tokens.forEach((token) => close.add(token));
    });
    return naming(index, sorted(index, close)).slice(0, 5);
  }

  // That name itself, the canon's own names, then others.
  function suggest(prefix, canon, limit) {
    const index = indexOf(canon), text = plain(prefix).text.replace(/^[^a-z0-9]+/, '');
    const found = readName(index, text);
    const key = found.key || (text.match(/^[1-4](?=[\s.]*$)/) || [''])[0];
    if (!key) return [];
    const finished = found.tokens && /\d/.test(text.slice(found.end));
    const out = new Set(finished ? found.tokens : look(index, key, false));
    if (!finished) {
      for (const digit of [/^$/, /^\d/]) for (const token of index.order) {
        if (squash(index.byToken.get(token).name).replace(digit, '').startsWith(key)) out.add(token);
      }
      index.keys.forEach((tokens, name) => { if (name.startsWith(key)) tokens.forEach((token) => out.add(token)); });
    }
    return naming(index, Array.from(out)).slice(0, limit > 0 ? limit : 8);
  }

  return { parseReference, suggest };
}));
