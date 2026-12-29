'use strict';

/* Shared by live complete-product reading and the thin discovery producer.
 * Only the existing model decides what each chapter contributes to the strip. */
async function chapterDensity(model, book, editionIds, chapterFile) {
  const rows = [];
  for (let chapter = 1; chapter <= book.chapters; chapter += 1) {
    const { where, file } = await chapterFile(book.token, chapter);
    const row = { chapter, held: !!where, fragments: 0, leads: 0, blocked: 0, refused: 0, unreadable: false };
    if (where === null) row.unreadable = true;
    if (where) {
      row.unreadable = !!model.chapterUnfetched(file);
      row.fragments = model.chapterTally(file);
      row.leads = model.chapterLeads(file).length;
      row.blocked = model.chapterBlocked(file).length;
      row.refused = editionIds.filter((id) => model.refusalNote(file, id, chapter)).length;
    }
    rows.push(row);
  }
  return rows;
}
/*
 * Catena Omnia, as `src/web/browser/catena/` assembles it.
 *
 * Every value below is a return of `catena-model.js`, `catena-passages.js` or `browser-core.js`,
 * called in the order the page modules (`catena.js`, `catena-store.js`, `catena-list.js`,
 * `catena-passage.js`) call them, except the few sentences marked `page:` — prose that lives in
 * the page scripts themselves so the terminal says what the page says. The model keeps the dated
 * chain's order and sets explicitly undated commentary apart in both readers.
 */
module.exports = function catena(realm) {
  realm.script('shared/browser-core.js');
  realm.script('catena/catena-model.js');
  realm.script('catena/catena-passages.js');
  const T = globalThis.Triptych;
  const M = globalThis.CatenaModel;
  const P = globalThis.CatenaPassages;
  M.useLanguageNames(T.languageName); // catena.js

  /* Per-path cache (matching catena-store.js): the model keys its projections
   * on the file object, so a chapter must be the same object each time it is
   * asked about, or a fragment's text could not be matched to its row. */
  const files = new Map();
  const ABSENT = { absent: true };
  function makePackLoader(limit) {
    if (typeof T.createPackLoader === 'function') return T.createPackLoader(limit);
    const cache = new Map();
    return {
      load: function (packPath) {
        if (cache.has(packPath)) {
          const hit = cache.get(packPath);
          cache.delete(packPath);
          cache.set(packPath, hit);
          return hit;
        }
        const pending = T.loadJSON(packPath);
        cache.set(packPath, pending);
        while (cache.size > limit) cache.delete(cache.keys().next().value);
        pending.catch(() => { if (cache.get(packPath) === pending) cache.delete(packPath); });
        return pending;
      }
    };
  }
  const textParts = makePackLoader(16);
  function cached(where, absent) {
    if (!files.has(where)) {
      files.set(where, T.loadJSON(where).then((file) => file, (error) => {
        if (error instanceof T.NotFound && absent !== undefined) return absent;
        files.delete(where);
        throw error;
      }));
    }
    return files.get(where);
  }
  const gone = new Map();
  function unfetched(where) {
    if (!gone.has(where)) gone.set(where, { unfetched: where });
    return gone.get(where);
  }

  let started = null;
  function start() { // catena-store.js
    if (!started) {
      started = Promise.all([
        T.loadJSON('structure/catena/index.json'),
        T.loadBibles(),
        cached('structure/paragraphs/index.json', ABSENT).then(
          (file) => (file === ABSENT ? undefined : file), () => 'unreadable'),
      ]).then(([index, manifest, paragraphs]) => {
        index = M.bag(index);
        if (!manifest.ok) throw new Error(manifest.message);
        const editions = M.bibleRoot(manifest.bibles);
        const canon = M.canonRoot(index.canon);
        const voices = M.voiceRoot(index);
        if (!canon.books.length) throw new Error('The catena index could not be read.');
        if (!editions.bibles.length) throw new Error('The published editions could not be read.');
        return { index, editions, canon, voices, paragraphs };
      });
      started.catch(() => { started = null; });
    }
    return started;
  }

  async function opening() {
    const { index, editions, canon, voices } = await start();
    const held = new Map(M.records(index.held).map((one) => [one.token, one]));
    return {
      numbering: index.numbering,
      holdings: M.commentaryHoldings(index, canon.books),
      books: canon.books.map((book) => {
        const record = held.get(book.token) || {};
        return {
          token: book.token, name: book.name, chapters: book.chapters,
          testament: book.testamentName, fragments: record.fragments || 0,
          present: (record.present || []).length,
        };
      }),
      bibles: editions.bibles.map((one) => ({
        id: one.id, label: one.label, language: one.language, numbering: one.numbering,
        languageName: M.sayLanguage(one.language), numberingLabel: one.numbering ? T.numberingLabel(one) : '',
      })),
      voices: voices.keys,
    };
  }

  async function chapterFile(token, chapter) {
    const { index } = await start();
    const target = M.chapterTarget(index, token, chapter);
    if (!target) return { where: target, file: target === null ? unfetched('the index record') : null };
    const where = target.logical || target.path;
    const raw = await cached(target.path, ABSENT);
    const file = raw === ABSENT ? null : raw;
    return { where, file: M.spineUnreadable(file) ? unfetched(where) : file };
  }

  async function address(token, chapter, bible, voice, verses) {
    const state = await start();
    const hash = new URLSearchParams();
    hash.set('book', token);
    hash.set('chapter', String(chapter));
    if (bible) hash.set('bible', bible);
    if (voice) hash.set('voice', voice);
    if (verses) hash.set('verses', verses);
    const problems = M.addressProblems(hash, state.canon, state.editions, state.voices);
    if (!problems.length) {
      const problem = await M.passageProblem(state.index, token, chapter, verses || '', cached);
      if (problem) problems.push(problem);
    }
    return { state, problems };
  }

  function describeRow(row, book, chapter, canonBooks) {
    const chapterSpans = M.fragmentChapterSpans(row, chapter);
    return {
      id: row.id, author: row.author, work: row.work, date: row.date,
      ...M.compositionDateMetadata(row),
      // What a reader is told beside the words: the date as recorded, whose words
      // these are, and what is to be known of the author and of this text.
      date_text: row.date_text ? P.recorded(row.date_text) : '',
      first_published: row.first_published ? P.recorded(row.first_published) : '',
      standing_note: row.standing_note || '', quality_note: row.quality_note || '',
      translation_kind: row.translation_kind || '',
      relation: row.relation || '', opening: row.opening || '',
      credit: row.voice === M.TRANSLATION ? P.credit(row) : '',
      language: row.language, voice: row.voice, text_words: row.text_words,
      locator: row.locator, edition: row.edition, edition_published: row.edition_published,
      translators: row.translators, rights: row.rights, attribution: row.attribution,
      rights_basis: row.rights_basis, review: row.review, text_refused: row.text_refused,
      text_note: row.text_note,
      extent: M.formatFragmentExtent(row, book.name, canonBooks),
      span: chapterSpans[0] || null,
      chapter_spans: chapterSpans,
      spans: chapterSpans.some((span) => span.crossesBefore || span.crossesAfter),
      chip: M.languageChip(row),
      reviewNote: row.review && row.review !== 'verified' ? row.review + ', not collated' : '', // catena-passage.js
    };
  }

  async function view(token, chapter, bibleId, voice, verses = '', excluded = []) {
    const { state, problems } = await address(token, chapter, bibleId, voice, verses);
    if (problems.length) {
      return { problems, heading: 'This address cannot be used as written' }; // page: catena.js
    }
    const { canon, editions, paragraphs } = state;
    const bibles = editions.bibles;
    const bible = bibles.find((one) => one.id === (bibleId || bibles[0].id));
    const book = canon.books.find((one) => one.token === M.sound(token));
    voice = voice || '';

    const [{ where, file }, reading] = await Promise.all([
      chapterFile(token, chapter),
      M.readScripture(state.index, token, chapter, bible, {
        file: (path) => cached(path),
        chapter: (nativeBook, number) => T.loadChapter(bible.id, nativeBook, number),
        paragraphs: (nativeBook, number) => {
          const native = canon.books.find((one) => one.token === nativeBook);
          const target = M.paragraphTarget(paragraphs, bible.id, M.bag(native).path, number, nativeBook);
          return target === null ? Promise.resolve({ unfetched: true })
            : target ? cached(target.path, ABSENT).then(
              (raw) => {
                const seen = raw === ABSENT ? undefined : raw;
                return target.packed ? M.paragraphEntry(seen, target.key) : seen;
              }, () => ({ unfetched: true }))
              : Promise.resolve(undefined);
        },
        pick: (citation) => T.editionLoci(citation, bible),
        recast: (citation, picked) => T.recastLoci(citation, bible, state.index.numbering, picked),
        format: T.formatLoci,
      })]);

    const missing = M.chapterUnfetched(file);
    const blocked = M.chapterBlocked(file);
    const leads = M.chapterLeads(file);
    const total = M.chapterTally(file);
    const held = M.chapterVoices(file);
    const allRows = missing ? [] : M.chapterFragments(file);
    const hasVoice = (key) => allRows.some((row) => M.matchesVoice(row, key));
    const selection = M.passageSelection(file, chapter, verses, voice, excluded);

    const voiceOptions = [{ value: '', label: 'Everything held' }];
    if (hasVoice('english')) {
      voiceOptions.push({ value: 'english', label: M.voiceLabel(M.parseVoiceKey('english')) });
    }
    if (hasVoice('english:human')) {
      voiceOptions.push({ value: 'english:human', label: M.voiceLabel(M.parseVoiceKey('english:human')) });
    }
    for (const entry of held) {
      if (entry.key === 'translation:en') continue;
      voiceOptions.push({ value: entry.key, label: M.voiceLabel(entry) });
    }
    if (voice && !voiceOptions.some((one) => one.value === voice)) {
      voiceOptions.push({
        value: voice,
        label: M.voiceLabel(M.parseVoiceKey(voice)) + ((missing || blocked.length || hasVoice(voice)) ? '' : ' — none here'),
      });
    }

    const refused = M.refusalNote(file, bible.id, chapter);
    const refusal = refused ? ( // page: catena.js
      'Boundary not established. Commentary on ' + book.name + ' ' + chapter +
      ' is anchored in Vulgate numbering, and this page will not guess where the boundary moves to in ' +
      bible.label + '. The commentary keeps its canonical address.'
    ) : '';

    // The model decides from the generator's verse record; equal chapter numbers
    // do not make equal verse numbers.
    const canonicalAligned = !!(reading.ok && !refusal && reading.direct);

    let scripture;
    let lastCanonicalVerse = null;
    if (!reading.ok) {
      scripture = { ok: false, problem: M.humanRefusal(reading.problem, bible.label), canonicalAligned: false };
    } else {
      const sections = reading.parts.map((part) => {
        const read = M.chapterReading(part.verses, part.marks);
        let current = null;
        const paragraphsOut = [];
        for (const line of read.lines) {
          if (!current || line.kind) {
            current = { kind: line.kind || '', verses: [] };
            paragraphsOut.push(current);
          }
          current.verses.push({ number: line.number, text: line.text });
        }
        return { label: part.label, verseCount: read.lines.length,
          paragraphs: paragraphsOut, note: M.paragraphNote(read) };
      });
      if (canonicalAligned && sections.length === 1 && sections[0].paragraphs.length) {
        const lastPara = sections[0].paragraphs[sections[0].paragraphs.length - 1];
        if (lastPara.verses.length) {
          lastCanonicalVerse = lastPara.verses[lastPara.verses.length - 1].number;
        }
      }
      scripture = {
        ok: true, verseCount: sections.reduce((sum, part) => sum + part.verseCount, 0),
        sections, note: [M.humanRecast(reading.note), reading.linkNote].filter(Boolean).join(' '), canonicalAligned,
      };
    }

    let chain = null;
    let verse_commentary = null;
    if (!missing) {
      const all = allRows;
      const shown = selection.visible;
      const heading = selection.heading;
      const notes = [];
      if (!shown.length) notes.push(selection.empty);
      else if (voice) {
        const others = held.filter(
          (one) => one.key !== voice && all.some((row) => M.matchesVoice(row, one.key) && !M.matchesVoice(row, voice))
        );
        const said = M.otherVoicesNote(voice, others);
        if (said) notes.push(said);
      }
      let absences = null; // catena-list.js: under a translation or English voice
      const asked = M.parseVoiceKey(voice);
      const absenceLanguage = asked && (asked.voice === M.TRANSLATION ? asked.language : asked.voice === 'english' ? 'en' : '');
      if (absenceLanguage) {
        const rows = M.absenceRows(index(state), file, absenceLanguage);
        absences = rows.length
          ? { summary: M.absenceSummary(rows, M.sayLanguage(absenceLanguage)), rows }
          : { unread: M.absencesUnread(index(state)), rows: [] };
      }
      const describe = (row) => describeRow(row, book, chapter, canon.books);
      const ordered = M.commentaryGroups(shown).flatMap((group) => group.fragments);
      const indexOfRow = new Map(ordered.map((row, idx) => [row, idx]));
      const by_verse_order = M.commentaryByVerse(ordered, chapter).map((row) => indexOfRow.get(row));
      const fragments = ordered.map((row) => {
        const versions = M.pairedVersions(row, all);
        const labels = M.versionLabels(versions, book.name, canon.books);
        const paired = versions.map(({ fragment, coverage, basis }, i) => ({
          fragment: describe(fragment), coverage, basis, label: labels[i] || '',
        }));
        return {
          ...describe(row),
          englishVersions: row.language === 'en' ? [] : paired,
          sourceVersions: row.language === 'en' ? paired : [],
        };
      });
      if (canonicalAligned) {
        verse_commentary = M.verseCommentaryMap(ordered, chapter, lastCanonicalVerse);
      }
      chain = { heading, notes: M.dedupeNotes(notes), total: all.length, shown: shown.length,
        absences, fragments, by_verse_order,
        authors: selection.authors, availability: selection.availability, contextNote: selection.contextNote };
    }

    const summary = M.chapterSummary({ total, shown: M.chapterFragments(file).filter((row) => M.matchesVoice(row, voice)).length,
      blocked: blocked.length, leads: leads.length, unfetched: !!missing, voice });

    return {
      problems: [],
      reference: book.name + ' ' + chapter + (verses ? ':' + verses : ''),
      testament: book.testamentName,
      book: { token: book.token, name: book.name, chapters: book.chapters },
      chapter,
      bible: { id: bible.id, label: bible.label, language: bible.language, numbering: bible.numbering },
      voice,
      verses,
      focusNote: selection.focusNote,
      voices: voiceOptions,
      held: !!where,
      tally: summary,
      refusal,
      scripture,
      verse_commentary,
      chain,
      leads,
      blocked,
      unfetched: missing ? 'The index records commentary on ' + book.name + ' ' + chapter + // page: catena.js
        ', but its record (' + missing + ') could not be read — a data or connection fault, not an empty chapter.' : '',
    };
  }

  function index(state) { return state.index; }

  async function body(token, chapter, voice, id, verses = '') { // catena-store.js, catena-passage.js
    if (!M.parseVerses(verses)) throw new Error('The commentary verse selection is invalid.');
    const { index, canon } = await start();
    const { file } = await chapterFile(token, chapter);
    const all = M.chapterFragments(file);
    const row = all.find((one) => one.id === id);
    if (!row) throw new Error('no fragment ' + id + ' stands under this chapter');
    if (row.text_refused) return { missing: true, said: row.text_note };
    const target = M.textTarget(index, row);
    const owner = M.rowTransport(row);
    if (!owner || !target) return { missing: true, said: 'This fragment cannot be opened.' };
    let completed;
    let loadedPart = null;
    if (target.mode === 'none') completed = M.textCompleted(owner, M.NO_TEXT);
    else if (target.mode === 'invalid') completed = M.textCompleted(owner, M.textPayload(null));
    else {
      try {
        if (target.mode === 'packed') {
          loadedPart = await textParts.load(target.partPath);
          if (M.packMissing(loadedPart, target.id)) {
            const NotFoundCtor = typeof T.NotFound === 'function' ? T.NotFound : Error;
            throw new NotFoundCtor(target.id);
          }
          completed = M.textCompleted(owner, M.packedTextPayload(target.id, loadedPart));
        } else {
          completed = M.textCompleted(owner, M.textPayload(await T.loadJSON(target.path)));
        }
      } catch (error) {
        completed = M.textFailed(owner, error);
      }
    }
    if (!M.bodyAsked(row, completed)) return { missing: true, said: 'This fragment cannot be opened.' };
    if (completed.failed) {
      const missing = typeof T.NotFound === 'function' && completed.error instanceof T.NotFound;
      return { missing: true, said: M.failureSaid(missing, completed.error) };
    }
    const content = completed.content;
    const say = M.bodySaying(content);
    const book = canon.books.find((one) => one.token === M.sound(token));
    const snippets = say.missing ? [] : M.matchingSnippets(content, token, chapter, verses).map((snippet) => ({
      id: snippet.id, text: snippet.text,
      blocks: M.textBlocks(content, { start: snippet.start, end: snippet.end }),
      start: snippet.start, end: snippet.end,
      locator: snippet.locator, basis: snippet.basis,
      extent: M.formatExtent(snippet.extent, book.name),
    }));
    const paired = say.missing ? [] : M.pairedVersions(row, all).map((version) => {
      let basis = version.basis;
      if (row.language !== 'en') {
        basis = M.versionBasis(content, version.fragment.id) || basis;
      } else if (loadedPart && !M.packMissing(loadedPart, version.fragment.id)) {
        basis = M.versionBasis(M.packedTextPayload(version.fragment.id, loadedPart), row.id) || basis;
      }
      return { ...version, basis };
    });
    const labels = paired.length ? M.versionLabels(paired, book.name, canon.books) : [];
    const versionsOut = paired.map(({ fragment, coverage, basis }, i) => ({
      id: fragment.id,
      passage_id: fragment.id,
      fragment: describeRow(fragment, book, chapter, canon.books),
      coverage,
      basis,
      label: labels[i] || '',
    }));
    const englishVersions = row.language === 'en' ? [] : versionsOut;
    const sourceVersions = row.language === 'en' ? versionsOut : [];
    const notes = say.missing ? [] : M.dedupeNotes(
      [content.basis]
        .concat(snippets.map((snippet) => snippet.basis))
        .concat(versionsOut.map((version) => version.basis))
    );
    return {
      missing: say.missing,
      said: say.said,
      text: say.missing ? '' : say.said,
      blocks: say.missing ? [] : M.textBlocks(content),
      basis: say.missing ? '' : content.basis,
      notes,
      date_basis: say.missing ? '' : content.date_basis,
      acknowledgement: content.present ? content.acknowledgement : '',
      acknowledgement_broken: content.present ? content.acknowledgement_broken : false,
      snippets,
      englishVersions,
      sourceVersions,
    };
  }

  /* Per-chapter counts for a book: the model's tally of each chapter's own
   * file. A fragment spanning two chapters counts in both (guidance/catena.md
   * Rule 6), so these do not sum to the book's total. */
  async function density(token) {
    const { canon, editions } = await start();
    const book = canon.books.find((one) => one.token === M.sound(token));
    if (!book) throw new Error('no book ' + token);
    const ids = editions.bibles.map((one) => one.id);
    const indexed = realm.read('structure/catena/density/' + book.token + '.json');
    if (indexed !== undefined) {
      const fields = ['chapter', 'held', 'fragments', 'leads', 'blocked', 'refused', 'unreadable'];
      if (!indexed || indexed.schema !== 'triptych-catena-density/v1' || indexed.token !== book.token ||
          JSON.stringify(indexed.editions) !== JSON.stringify(ids) || !Array.isArray(indexed.rows) ||
          indexed.rows.length !== book.chapters || indexed.rows.some((row, i) =>
            !row || Object.keys(row).length !== fields.length || fields.some((field) => !Object.hasOwn(row, field)) ||
            row.chapter !== i + 1 || typeof row.held !== 'boolean' || typeof row.unreadable !== 'boolean' ||
            ['fragments', 'leads', 'blocked', 'refused'].some((field) => !Number.isSafeInteger(row[field]) || row[field] < 0) ||
            row.refused > ids.length)) {
        throw new Error('The indexed chapter density does not describe this book and its editions.');
      }
      return indexed.rows;
    }
    return chapterDensity(M, book, ids, chapterFile);
  }

  return { opening, view, body, density };
};

module.exports.chapterDensity = chapterDensity;
