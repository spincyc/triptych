/* What the page fetches and keeps: the index, a chapter's commentary record, a
 * chapter of Scripture, and the words of one passage. A failure is never kept,
 * so asking again asks the network again. */

'use strict';

(function () {
  const T = window.Triptych;
  const M = window.CatenaModel;
  const { bag } = M;

  window.CatenaStore = function () {
    const chapters = new Map(), scripture = new Map(), paragraphFiles = new Map(), texts = new Map();
    const asking = new WeakMap();
    const parts = T.createPackLoader(16);
    const store = { index: null, paragraphs: null, bibles: null, canon: null, voices: null };
    const ABSENT = { absent: true };

    function cached(map, path, absent) {
      if (map.has(path)) return map.get(path);
      const pending = T.loadJSON(path).catch((error) => {
        map.delete(path);
        if (error instanceof T.NotFound && absent !== undefined) return absent;
        throw error;
      });
      map.set(path, pending);
      return pending;
    }

    store.start = async function () {
      // The shared loader answers a first failure from its built-in data for good. It has none for this page.
      T.doneBootstrapping();
      const [index, manifest, paragraphs] = await Promise.all([
        T.loadJSON('structure/catena/index.json'),
        T.loadBibles(),
        cached(paragraphFiles, 'structure/paragraphs/index.json', ABSENT)
          .then((file) => (file === ABSENT ? undefined : file), () => 'unreadable')
      ]);
      if (!manifest.ok) throw new Error(manifest.message);
      store.index = bag(index);
      store.paragraphs = paragraphs;
      store.bibles = M.bibleRoot(manifest.bibles);
      store.canon = M.canonRoot(store.index.canon);
      store.voices = M.voiceRoot(store.index);
      if (!store.canon.books.length || !store.bibles.bibles.length) throw new Error('unreadable');
    };

    store.book = (token) => M.bookOf(store.canon.books, token);

    /** A chapter's record; null where the index records none; `unfetched` where it would not come. */
    store.chapter = async function (token, chapter) {
      const target = M.chapterTarget(store.index, token, chapter);
      if (!target) return target === null ? { unfetched: 'the index' } : null;
      const raw = await cached(chapters, target.path, ABSENT);
      const file = raw === ABSENT ? null : raw;
      if (!M.spineUnreadable(file)) return file;
      chapters.delete(target.path);
      return { unfetched: target.logical || target.path };
    };

    function paragraphsOf(bible, token, chapter) {
      const target = M.paragraphTarget(store.paragraphs, bible.id, bag(store.book(token)).path, chapter, token);
      if (target === null) return Promise.resolve({ unfetched: true });
      if (!target) return Promise.resolve(undefined);
      return cached(paragraphFiles, target.path, ABSENT).then((raw) => {
        const file = raw === ABSENT ? undefined : raw;
        return target.packed ? M.paragraphEntry(file, target.key) : file;
      }, () => ({ unfetched: true }));
    }

    const shard = (path) => cached(scripture, path);

    store.scripture = (bible, token, chapter) => M.readScripture(store.index, token, chapter, bible, {
      file: shard,
      chapter: (book, number) => T.loadChapter(bible.id, book, number),
      paragraphs: (book, number) => paragraphsOf(bible, book, number),
      pick: (citation) => T.editionLoci(citation, bible),
      recast: (citation, picked) => T.recastLoci(citation, bible, store.index.numbering, picked),
      // A book this library has no name for is passed to the shared list by its token.
      format: (loci, { book }) => T.formatLoci(loci, { book: loci[0].book === 'Ps' ? 'Psalm' : book === loci[0].book ? '' : book })
    });

    store.verseProblem = (token, chapter, verses) => M.passageProblem(store.index, token, chapter, verses, shard);

    /** First and last verse of a chapter here, and its other psalm number. */
    store.bounds = async function (token, chapter) {
      const path = M.scripturePath(store.index, token);
      const file = path ? bag(await shard(path)) : {};
      const citation = bag(bag(file.chapters)[String(chapter)]);
      const locus = bag(M.list(bag(citation.loci).vulgate)[0]);
      const bounds = locus.last ? locus : bag(citation.canonical_bounds);
      const hebrew = M.list(bag(citation.loci).hebrew).map((one) => bag(one).chapter);
      return { first: M.whole(bounds.first), last: M.whole(bounds.last),
        hebrew: token === 'Ps' ? Array.from(new Set(hebrew.filter(M.whole))) : [] };
    };

    /** The opening words of a chapter, to tell two psalms apart. */
    store.incipit = async function (bible, token, chapter) {
      const read = await T.loadChapter(bible.id, token, chapter);
      const lines = read.ok ? M.chapterReading(read.verses).lines : [];
      const words = lines.slice(0, 2).map((line) => line.text).join(' ').split(/\s+/);
      return words.slice(0, 9).join(' ') + (words.length > 9 ? '…' : '');
    };

    /* One request per passage, whoever asks and however often. The model ties
     * each answer to the row that asked, so a late one cannot land elsewhere. */
    store.text = function (row) {
      const target = M.textTarget(store.index, row);
      const owner = M.rowTransport(row);
      if (!owner || !target) return Promise.resolve(null);
      if (target.mode === 'none') return Promise.resolve(M.textCompleted(owner, M.NO_TEXT));
      if (target.mode === 'invalid') return Promise.resolve(M.textCompleted(owner, M.textPayload(null)));
      if (asking.has(owner)) return asking.get(owner);
      if (texts.has(target.path)) return Promise.resolve(M.textCompleted(owner, texts.get(target.path)));
      const load = target.mode === 'packed'
        ? parts.load(target.partPath).then((part) => {
          if (M.packMissing(part, target.id)) throw new T.NotFound(target.id);
          return M.packedTextPayload(target.id, M.packSlice(part, target.id));
        })
        : T.loadJSON(target.path).then(M.textPayload);
      const asked = load.then((content) => {
        texts.set(target.path, content);
        return M.textCompleted(owner, content);
      }, (error) => { asking.delete(owner); throw M.textFailed(owner, error); });
      asking.set(owner, asked);
      return asked;
    };

    /** Roughly what reading these rows would download, in bytes. */
    store.weight = function (rows) {
      const files = new Map();
      for (const row of rows) {
        const target = M.textTarget(store.index, row);
        if (!target || texts.has(target.path)) continue;
        // A part averages 87 KB. Rows say how many words they hold, not how many bytes.
        if (target.mode === 'packed') files.set(target.partPath, (files.get(target.partPath) || 0) + 1);
        else files.set(target.path, 1);
      }
      return files.size * 90e3;
    };

    let people = null;
    /** One author's record: the name, and every chapter with a passage by that author. */
    store.author = function (person) {
      const path = M.sound(store.index.authors);
      if (!path) return Promise.resolve(null);
      people = people || T.createPackLoader(1).load(path).catch((error) => { people = null; throw error; });
      return people.then((file) => M.records(bag(file).authors).find((one) => one.person_id === person) || null);
    };

    return store;
  };
}());
