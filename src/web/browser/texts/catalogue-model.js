/* ===========================================================================
 * The catalogue, as a model — what a choice selects, and in what order
 * ===========================================================================
 *
 * THE ONE THING THIS FILE OWNS: which documents a set of choices leaves, what
 * each of them is called, and the order they come back in.
 *
 * It is separate from texts.js for the reason catena-model.js is separate from
 * catena.js: the page's own derivation is the part worth checking, and a rule
 * that only ever runs in a browser is a rule nothing here can run. `document-
 * library check` replays THIS FILE under node against the tracked catalogue, so
 * there is one derivation and a check that would fail if a second were written
 * beside it.
 *
 * Three rules in here are the record rather than presentation:
 *
 *   A WORK HAS NO SINGLE TITLE. Forty-five works are issued in both editions,
 *   and the two title them differently far more often than not — "The Debt of
 *   Nature" against "The Four Last Things: The Hour That Cannot Be Delegated".
 *   So `nameOf` is asked of an edition and never of a work, and `order` takes
 *   its key from every visible edition at once — the earliest title, the latest
 *   revision, the longest extent — so that no ordering silently prefers one
 *   edition's answer to the other's.
 *
 *   AN UNRECORDED TITLE STAYS UNRECORDED. `nameOf` returns the document's path
 *   and the generator's stated reason, flagged, and never composes a name out
 *   of the path. A composed name is indistinguishable from a real one at a
 *   glance, which is the whole failure this catalogue sits inside.
 *
 *   AN UNKNOWN ORIGIN MAKES NO CLAIM. `driftOf` compares the state a document
 *   records as having produced it against the state declared now, and returns
 *   null the moment either side is missing. It is advisory and nothing gates
 *   on it. It compares two things, because the question has two halves: the
 *   workflow version, which somebody types, and the workflow-source digest,
 *   which moves the instant a fragment is edited. Comparing only the version
 *   answered the question nobody asked.
 *
 * It loads both as a browser global and as a node module, because the harness
 * needs the second and the page needs the first.
 * ======================================================================== */

'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.CatalogueModel = api;
}(typeof self !== 'undefined' ? self : this, function () {

  const ANY = '';
  const READABLE = 'browser';
  const DOWNLOAD = 'pdf';

  function readerTarget(edition) {
    if (edition.available && !edition.available.reader) return null;
    return (edition.targets || {}).reader || edition.web || null;
  }

  function printTarget(edition) {
    if (edition.available && !edition.available.print) return null;
    return (edition.targets || {}).print || null;
  }

  /** A document's name, or its path and the reason there is none. */
  function nameOf(work, edition) {
    if (edition.title) return { text: edition.title, unrecorded: false, reason: null };
    return {
      text: work.leaf,
      unrecorded: true,
      reason: edition.title_absent || 'no title is recorded for this document'
    };
  }

  function pagesOf(edition) {
    return typeof edition.pages === 'number' ? edition.pages : null;
  }

  /**
   * Whole-number version ordering, or null where either side is not a number.
   *
   * String inequality said "behind" of a document recorded AHEAD of what the
   * repository declares, which is a different situation and sometimes the more
   * interesting one. Where a version is not a whole number this returns null
   * and the caller falls back to plain inequality rather than inventing an
   * order over strings it does not understand.
   */
  function compareVersions(recorded, current) {
    if (!/^\d+$/.test(recorded) || !/^\d+$/.test(current)) return null;
    const a = parseInt(recorded, 10);
    const b = parseInt(current, 10);
    return a < b ? -1 : (a > b ? 1 : 0);
  }

  /**
   * How the state that produced a document differs from the state now.
   *
   * ADVISORY, AND ONLY ADVISORY. Nothing gates on this. It is a finding aid,
   * the catalogue says so in its own advisory, and it grants no authority to
   * rebuild, reinstall or re-review anything. It is also NOT the research
   * staleness ledger, which asks a different question of different inputs and
   * lives in its own file under its own tool; none of that vocabulary is
   * borrowed here.
   *
   * DRIFT CANNOT BE COMPUTED FROM AN UNKNOWN ORIGIN. A document whose record
   * does not name the workflow and version that produced it returns null and
   * the page says nothing about it — not "current", not "unknown drift", not a
   * neutral mark that a reader would read as no news. There are two ways to
   * have no origin and they are the same claim, so they answer the same way:
   * the six fields were never recorded, or they were recorded as unrecoverable.
   * A workflow the repository no longer declares also returns null, because
   * the comparison has no right-hand side and inventing one would be a claim.
   *
   * TWO COMPARISONS, NOT ONE. `behind` compares versions, which move when an
   * operator decides they should. `revised` compares workflow-source digests,
   * which move whenever any fragment, schema or pipeline byte the workflow is
   * built from is edited. A document produced under the current version out of
   * guidance that has since been rewritten is `behind: false, revised: true`,
   * and before the digest travelled with the version that document was
   * reported as current — which was the one thing this comparison existed to
   * notice. A digest missing from either side is an absence: `revised` is then
   * null and no claim is made about it.
   */
  function driftOf(edition, workflows) {
    const produced = edition.produced;
    if (!produced || !produced.workflow_id || !produced.workflow_version) return null;
    let declared = null;
    for (const workflow of workflows || []) {
      if (workflow.id === produced.workflow_id) declared = workflow;
    }
    if (declared === null) return null;
    const recorded = String(produced.workflow_version);
    const current = String(declared.version);
    const order = compareVersions(recorded, current);
    const recordedDigest = produced.workflow_digest || null;
    const currentDigest = declared.digest || null;
    return {
      workflow: produced.workflow_id,
      recorded: recorded,
      current: current,
      recordedDigest: recordedDigest,
      currentDigest: currentDigest,
      behind: order === null ? recorded !== current : order < 0,
      ahead: order === null ? false : order > 0,
      revised: (recordedDigest && currentDigest)
        ? recordedDigest !== currentDigest
        : null
    };
  }

  /** Everything a reader can see of one document, for the Find box to match. */
  function haystack(work, edition) {
    return [
      work.leaf,
      work.section,
      work.category || '',
      work.kind || '',
      edition.title || '',
      edition.subject || '',
      edition.provider,
      (edition.models || []).join(' ')
    ].join(' ').toLowerCase();
  }

  /**
   * Does this edition survive the choices?
   *
   * Filters hide editions rather than works, so a work disappears only when
   * none of its editions survives. Asking by model otherwise leaves the other
   * edition standing beside the one that matched, and the count then says the
   * model wrote documents it did not.
   */
  function matches(work, edition, state) {
    if (state.edition && edition.provider !== state.edition) return false;
    if (state.author && (edition.models || []).indexOf(state.author) === -1) return false;
    if (state.reading === READABLE && !readerTarget(edition)) return false;
    // `pdf` remains a supported arrival hash for the old non-reader facet.
    if (state.reading === DOWNLOAD && readerTarget(edition)) return false;
    if (state.find && haystack(work, edition).indexOf(state.find) === -1) return false;
    return true;
  }

  function narrow(works, state) {
    const kept = [];
    for (const work of works || []) {
      if (state.section && work.section !== state.section) continue;
      if (state.kind && work.category_id !== state.kind && work.kind !== state.kind) continue;
      const editions = (work.editions || []).filter(function (one) {
        return matches(work, one, state);
      });
      if (editions.length) kept.push({ work: work, editions: editions });
    }
    return kept;
  }

  function compare(a, b) {
    if (a < b) return -1;
    if (a > b) return 1;
    return 0;
  }

  /**
   * Order, taking each key from every visible edition of the work.
   *
   * Ties fall back to the path, which is unique, so the order is total and a
   * reload never reshuffles the list. A work with no titled edition sorts after
   * every titled one rather than to the top: an unrecorded title is a gap, and
   * a gap must not be promoted to the front of the reader's attention by an
   * accident of collation.
   */
  function order(rows, sort) {
    const keyed = rows.map(function (row) {
      const titles = row.editions
        .map(function (one) { return one.title; })
        .filter(Boolean)
        .map(function (one) { return one.toLowerCase(); })
        .sort();
      const pages = row.editions.map(pagesOf).filter(function (one) {
        return one !== null;
      });
      const revised = row.editions.map(function (one) {
        return one.revised || '';
      }).sort();
      return {
        row: row,
        // U+FFFF sorts after every assigned character, so an untitled work
        // lands at the end of a title ordering, in path order among its kind.
        title: titles.length ? titles[0] : '￿' + row.work.leaf,
        pages: pages.length ? Math.max.apply(null, pages) : -1,
        revised: revised.length ? revised[revised.length - 1] : ''
      };
    });
    keyed.sort(function (a, b) {
      const leaf = compare(a.row.work.leaf, b.row.work.leaf);
      if (sort === 'title') return compare(a.title, b.title) || leaf;
      if (sort === 'pages') return compare(b.pages, a.pages) || leaf;
      if (sort === 'revised') return compare(b.revised, a.revised) || leaf;
      return compare(a.row.work.section, b.row.work.section) || leaf;
    });
    return keyed.map(function (one) { return one.row; });
  }

  /** What the narrowed list amounts to. Counted, never assumed. */
  function tally(rows) {
    let documents = 0;
    let pages = 0;
    let unrecorded = 0;
    for (const row of rows) {
      documents += row.editions.length;
      for (const edition of row.editions) {
        pages += pagesOf(edition) || 0;
        if (!edition.title) unrecorded += 1;
      }
    }
    return { works: rows.length, documents: documents, pages: pages, unrecorded: unrecorded };
  }

  return {
    ANY: ANY,
    READABLE: READABLE,
    DOWNLOAD: DOWNLOAD,
    nameOf: nameOf,
    pagesOf: pagesOf,
    readerTarget: readerTarget,
    printTarget: printTarget,
    compareVersions: compareVersions,
    driftOf: driftOf,
    matches: matches,
    narrow: narrow,
    order: order,
    tally: tally
  };
}));
