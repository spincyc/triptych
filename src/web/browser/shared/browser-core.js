/* ===========================================================================
 * Triptych browser — the machinery both reading pages share
 * ===========================================================================
 *
 * THERE ARE TWO PAGES, AND THIS FILE IS NEITHER OF THEM.
 *
 *   liturgy/    Missal -> Type -> Mass -> Translation.   The propers of a Mass.
 *   scripture/  Tier -> Reading -> Translation.          An abridged reading plan.
 *
 * They are separate pages because they are separate tasks. What they share is
 * not the interface but the machinery, and the machinery lives here, once:
 *
 *   the chapter-fragment cache — one promise per bible/book/chapter, fetched
 *     once and re-used by every citation that lands in it, on either page
 *   verse-range slicing out of a fetched chapter
 *   the four failure renderings, each of which states its reason rather than
 *     rendering nothing:
 *       1. a citation the structure could not resolve
 *       2. loci absent for the numbering the chosen edition uses
 *       3. a chapter fragment this edition does not carry
 *       4. verses missing from a fragment that is present
 *   translation handling, including the `lang` each edition's text carries
 *   URL state, the render token that discards an overtaken selection, the data
 *     root, the fetch layer, and the select-filling that keeps order
 *
 * DUPLICATING ANY OF THAT INTO THE TWO PAGES IS HOW THEY WOULD DRIFT. A fix to
 * a failure rendering would land on one page and not the other; the cache would
 * be warm in one tab and cold in the other, and the same chapter would be
 * fetched twice by the same reader. Page-specific vocabulary — missals, kinds,
 * Masses, tiers, periods — belongs in the page. Anything the two pages must
 * agree about belongs here.
 *
 * WHY NOTHING IS PRE-RENDERED — READ THIS BEFORE "OPTIMISING"
 *
 * The obvious-looking improvement is to bake every Mass-and-translation pair
 * into a static page at build time. That is combinatorial, and it gets worse
 * with exactly the thing this project intends to do more of:
 *
 *   masses x translations = pages
 *
 * Two missals already carry some 600 Masses between them; the corpus tracks
 * more editions than two and means to add more. Every new translation would
 * multiply both calendars afresh, and the same chapter of the Psalter would be
 * copied into every page that cites it, in every edition, forever.
 *
 * Fragments make the cost additive instead:
 *
 *   masses + readings + (translations x chapters cited) = files
 *
 * So: do not turn this into static pages, do not inline verse text into the
 * structure files, and do not build a per-pair cache on disk. The join belongs
 * here, at read time.
 *
 * DEPLOYMENT
 *
 *   <site>/browse/      bibles.json, structure/, <edition>/chapters/...  (data)
 *   <site>/shared/      this file and browser-core.css
 *   <site>/liturgy/     the propers page
 *   <site>/scripture/   the reading-plan page
 *
 * The data lives once and both pages reach it at `../browse`, which is why the
 * default data root is a sibling directory rather than the page's own.
 *
 *   ?data=<root>   where the data lives, on this site (default: ../browse)
 *   ?data=fixture  the sample corpus in ../fixture, for demonstration
 *
 * No frameworks, no build step, no external requests of any kind. All output is
 * built with createElement/textContent, never innerHTML, so Latin orthography
 * and any other non-ASCII text passes through untouched.
 * ======================================================================== */

window.Triptych = (function () {
  'use strict';

  /* ------------------------------------------------------------------------
   * Where the data is
   * --------------------------------------------------------------------- */

  const PARAMS = new URLSearchParams(window.location.search);
  // Interface language is independent of the selected Bible's language.
  const SPANISH = typeof document !== 'undefined' && document.documentElement?.lang === 'es-US';
  // Product links belong to the served site, independently of ?data= fixtures.
  // Capture while this shared script is executing, before currentScript clears.
  const SHARED_SCRIPT_SOURCE = typeof document !== 'undefined' &&
    document.currentScript ? document.currentScript.src : null;

  function sitePath(path) {
    const relative = typeof path === 'string' ? path.split(/[?#]/)[0] : '';
    if (!SHARED_SCRIPT_SOURCE || !/^[A-Za-z0-9][A-Za-z0-9._/-]*$/.test(relative) ||
        relative.split('/').some(function (part) {
          return !part || part === '.' || part === '..';
        })) throw new Error('Expected a site-relative product path');
    const root = new URL('../', SHARED_SCRIPT_SOURCE);
    const target = new URL(path, root);
    if (target.origin !== root.origin || !target.pathname.startsWith(root.pathname)) {
      throw new Error('Product path leaves the served site');
    }
    return target.href;
  }

  // The localized reader sits one level deeper. Follow its link to this
  // shared script so both languages use the same corpus, also on a subpath.
  const sharedPath = SHARED_SCRIPT_SOURCE && document.currentScript.getAttribute?.('src');
  const sitePrefix = typeof sharedPath === 'string' && sharedPath.match(/^((?:\.\.\/)+)shared\//)?.[1] || '../';
  const DEFAULT_DATA_ROOT = sitePrefix + 'browse';
  const FIXTURE_DATA_ROOT = sitePrefix + 'fixture';

  function configuredDataRoot() {
    if (typeof window !== 'undefined' && typeof window.TRIPTYCH_DATA_BASE_URL === 'string' &&
        window.TRIPTYCH_DATA_BASE_URL) {
      return window.TRIPTYCH_DATA_BASE_URL;
    }
    if (typeof document !== 'undefined' && typeof document.querySelector === 'function') {
      const meta = document.querySelector('meta[name="triptych-data-base"]');
      const value = meta && typeof meta.getAttribute === 'function' ? meta.getAttribute('content') : '';
      if (value) return value;
    }
    return DEFAULT_DATA_ROOT;
  }

  /**
   * Is this root on the site that served the page?
   *
   * `?data=` arrives in a link anyone can write, and the corpus it names is
   * printed under this site's name with its source links live. Another
   * origin is a deployment's decision, made in `configuredDataRoot`.
   */
  function servedHere(root) {
    try {
      const page = new URL(window.location.href || 'http://localhost/');
      const probe = new URL(root + '/bibles.json', page);
      return probe.protocol === page.protocol && probe.host === page.host;
    } catch (_) {
      return false;
    }
  }

  function resolveDataRoot(raw) {
    if (raw === 'fixture') return FIXTURE_DATA_ROOT;
    const requested = raw && (String(raw).replace(/\/+$/, '') || '.');
    if (requested && servedHere(requested)) return requested;
    return String(configuredDataRoot()).replace(/\/+$/, '') || '.';
  }

  const DATA_ROOT = resolveDataRoot(PARAMS.get('data'));

  function dataPath(path) {
    return DATA_ROOT + '/' + path;
  }

  function fetchOptions(url, extra) {
    const opts = Object.assign({}, extra);
    let sameOrigin = true;
    try {
      if (typeof window !== 'undefined' && window.location && window.location.href) {
        sameOrigin = new URL(url, window.location.href).origin === new URL(window.location.href).origin;
      }
    } catch (_) {
      sameOrigin = true;
    }
    opts.credentials = sameOrigin ? 'same-origin' : 'omit';
    return opts;
  }

  const UTF8_ENCODER = typeof TextEncoder === 'function' ? new TextEncoder() : null;

  function fnv1a32(text) {
    const bytes = UTF8_ENCODER ? UTF8_ENCODER.encode(String(text)) : [];
    let h = 0x811c9dc5;
    for (let i = 0; i < bytes.length; i += 1) {
      h ^= bytes[i];
      h = Math.imul(h, 0x01000193) >>> 0;
    }
    return h >>> 0;
  }

  function bucketName(key, buckets) {
    const width = Math.max(2, String(buckets - 1).length);
    return String(fnv1a32(key) % buckets).padStart(width, '0');
  }

  async function gunzipText(bytes, url) {
    if (bytes.byteLength < 2 || bytes[0] !== 0x1f || bytes[1] !== 0x8b) {
      return new TextDecoder('utf-8', { fatal: true }).decode(bytes);
    }
    if (typeof DecompressionStream !== 'function' || typeof ReadableStream !== 'function') {
      throw new Error(url + ' — this browser lacks gzip decompression support (DecompressionStream)');
    }
    const stream = new ReadableStream({
      start: function (controller) {
        controller.enqueue(bytes);
        controller.close();
      }
    }).pipeThrough(new DecompressionStream('gzip'));
    const reader = stream.getReader();
    const decoder = new TextDecoder('utf-8', { fatal: true });
    let text = '';
    try {
      while (true) {
        const step = await reader.read();
        if (step.done) break;
        text += decoder.decode(step.value, { stream: true });
      }
      text += decoder.decode();
      return text;
    } finally {
      reader.cancel().catch(function () {});
    }
  }

  function createPackLoader(maxEntries, concurrency = 4) {
    const limit = Number.isInteger(maxEntries) && maxEntries > 0 ? maxEntries : 16;
    const slots = Number.isInteger(concurrency) && concurrency > 0 ? concurrency : 4;
    const cache = new Map();
    // Keep a single promise per queued or active pack. Evicting one of these
    // to make room in the LRU would repeat the fetch, inflation and JSON parse.
    const pending = new Map();
    const queue = [];
    let active = 0;

    async function startNext() {
      if (active >= slots || !queue.length) return;
      const { path, promise, resolve, reject } = queue.shift();
      active += 1;
      try {
        const value = handedOn(await loadJSON(path), path);
        // clear() detaches earlier work without abandoning its callers.
        if (pending.get(path) === promise) {
          cache.set(path, promise);
          if (cache.size > limit) cache.delete(cache.keys().next().value);
        }
        resolve(value);
      } catch (error) {
        reject(error);
      } finally {
        if (pending.get(path) === promise) pending.delete(path);
        active -= 1;
        startNext();
      }
    }

    return {
      load: function (packPath) {
        if (cache.has(packPath)) {
          const hit = cache.get(packPath);
          cache.delete(packPath);
          cache.set(packPath, hit);
          return hit;
        }
        if (pending.has(packPath)) return pending.get(packPath);
        let resolve, reject;
        const promise = new Promise(function (accept, fail) {
          resolve = accept;
          reject = fail;
        });
        pending.set(packPath, promise);
        queue.push({ path: packPath, promise, resolve, reject });
        startNext();
        return promise;
      },
      clear: function () { cache.clear(); pending.clear(); }
    };
  }

  /* ------------------------------------------------------------------------
   * Fetch layer
   *
   * A 404 raises NotFound, which callers handle per file — a missing chapter is
   * a reportable gap, not a broken page. A transport failure at start-up — a
   * page opened straight off disk, where fetch is refused — switches to the
   * inline fallback once and says so. After start-up a transport failure is
   * reported against the citation that hit it, rather than silently replacing
   * the reader's corpus with a demonstration one.
   * --------------------------------------------------------------------- */

  class NotFound extends Error {}

  const inlineFiles = Object.create(null);
  let inlineMode = false;
  let bootstrapping = true;

  /** Each page adds its own structure file to the fallback; the shared parts
   *  (the manifest and a few chapters) are registered below. */
  function addInlineFiles(files) {
    for (const path of Object.keys(files)) inlineFiles[path] = files[path];
  }

  function hasInline(path) {
    return Object.prototype.hasOwnProperty.call(inlineFiles, path);
  }

  function fromInline(path) {
    if (!hasInline(path)) {
      throw new NotFound(path + ' is not in the built-in fallback');
    }
    return handedOn(JSON.parse(JSON.stringify(inlineFiles[path])), path);
  }

  /* A PARSED VALUE IS HANDED ON ONLY FROM A REALM THAT CANNOT TAKE IT FOR A
   * PROMISE. `loadJSON` is async, so what it returns resolves a promise, and
   * resolving a promise with an object asks the object for `then`. Nothing
   * JSON can encode is callable, so a parsed document can be taken for a
   * promise only through a `then` standing on one of the two prototypes
   * `JSON.parse` builds on — and one that answers `undefined` once and a
   * resolver the next time substitutes the whole document before any page
   * sees it (the Catena E1 hardening backlog: V16 finalized "HOSTILE
   * SECOND-THEN BODY" in place of the fragment's own words). So the body is
   * read as text — a string is never a thenable, where `response.json()`'s own
   * resolution was already one such ask — parsed here, and refused while either
   * prototype carries a `then`. The prototypes are asked by descriptor, so a
   * getter standing there is seen without being run, and the check and the
   * return have no `await` between them, so nothing can be installed in the
   * gap. Every page that loads through this file is covered: indexes,
   * spines, paragraphs, manifests and text alike. */
  function thenableRealm() {
    return Object.getOwnPropertyDescriptor(Object.prototype, 'then') !== undefined
      || Object.getOwnPropertyDescriptor(Array.prototype, 'then') !== undefined;
  }

  function handedOn(value, where) {
    if (thenableRealm()) {
      throw new Error(where + ' — refused: a "then" on a shared prototype could ' +
        'have replaced the document with another');
    }
    return value;
  }

  let inlineNotice =
    'No data root could be reached, so this page is showing its small built-in ' +
    'fallback rather than the corpus. Serve the pages over HTTP with the data ' +
    'at "' + DATA_ROOT + '".';

  function setInlineNotice(text) {
    inlineNotice = text;
  }

  // The built-in fallback stands in for a corpus that was never served. A page
  // served over HTTP takes it only where a banner can say so; elsewhere a
  // failed request is a dropped connection, and must stay retryable.
  const OPENED_FROM_DISK = window.location.protocol === 'file:';
  const RETRY_DELAY = 400;

  async function fetchWithRetry(url) {
    try {
      return await fetch(url, fetchOptions(url));
    } catch (error) {
      if (OPENED_FROM_DISK) throw error;
      if (typeof setTimeout === 'function') {
        await new Promise(function (resolve) { setTimeout(resolve, RETRY_DELAY); });
      }
      return fetch(url, fetchOptions(url));
    }
  }

  function mayStandIn() {
    return bootstrapping && (OPENED_FROM_DISK || !!document.getElementById('banner'));
  }

  function enterInlineMode() {
    if (inlineMode) return;
    inlineMode = true;
    showBanner(inlineNotice);
  }

  function doneBootstrapping() {
    bootstrapping = false;
  }

  function loadReaderJSON(cache, path, counters) {
    if (!cache.has(path)) {
      counters[path] = (counters[path] || 0) + 1;
      const pending = loadJSON(path);
      cache.set(path, pending);
      pending.catch(function () {
        if (cache.get(path) === pending) cache.delete(path);
      });
    }
    return cache.get(path);
  }

  async function loadJSON(path) {
    if (inlineMode) return fromInline(path);

    const url = dataPath(path);
    let response;
    try {
      response = await fetchWithRetry(url);
    } catch (error) {
      if (!mayStandIn()) {
        throw new Error(url + ' could not be reached: ' + (error.message || error));
      }
      enterInlineMode();
      return fromInline(path);
    }

    if (response.status === 404) throw new NotFound(url + ' was not found (404)');
    if (!response.ok) throw new Error(url + ' — HTTP ' + response.status);

    let text;
    try {
      if (String(path).endsWith('.gz') && typeof response.arrayBuffer === 'function') {
        text = await gunzipText(new Uint8Array(await response.arrayBuffer()), url);
      } else {
        text = await response.text();
      }
    } catch (error) {
      throw new Error(error && error.message ? error.message : url + ' — could not decode response');
    }

    let value;
    try {
      value = JSON.parse(text);
    } catch (error) {
      throw new Error(url + ' — the response was not valid JSON');
    }
    return handedOn(value, url);
  }

  /**
   * Is a file there, without downloading it?
   *
   * The propers page asks this of each candidate missal, and a missal structure
   * runs to hundreds of kilobytes: discovering which ones exist must not fetch
   * any of them. A server that refuses HEAD, or answers something other than
   * 200 or 404, is given the benefit of the doubt — a missal wrongly offered
   * explains itself when it is chosen, whereas one wrongly withheld is invisible.
   */
  async function exists(path) {
    if (inlineMode) return hasInline(path);
    try {
      const response = await fetch(dataPath(path), fetchOptions(dataPath(path), {
        method: 'HEAD'
      }));
      return response.status !== 404;
    } catch (error) {
      if (mayStandIn()) {
        enterInlineMode();
        return hasInline(path);
      }
      return true;
    }
  }

  /* ------------------------------------------------------------------------
   * Chapter cache — the point of the whole design. One promise per
   * bible/book/chapter, resolved once, re-used by every citation that lands in
   * it, on either page. The promise never rejects; it resolves to a result the
   * renderer can display either way.
   * --------------------------------------------------------------------- */

  const chapterCache = new Map();
  const bibleBookPacks = createPackLoader(16);
  // Chapters to a pack, Infinity for whole books, 0 for single chapter files.
  let biblePackSize = null;
  let biblePackSizePromise = null;

  function recordBiblePackSize(file) {
    const mode = file && file.chapter_pack_mode;
    const size = file && file.chapter_pack_size;
    biblePackSize = mode === 'book-gzip' ? Infinity
      : mode === 'chapter-group-gzip' && Number.isInteger(size) && size > 0 ? size : 0;
    return biblePackSize;
  }

  function ensureBiblePackSize() {
    if (inlineMode) return Promise.resolve(0);
    if (biblePackSize !== null) return Promise.resolve(biblePackSize);
    if (biblePackSizePromise) return biblePackSizePromise;
    const url = dataPath('bibles.json');
    biblePackSizePromise = Promise.resolve().then(function () {
      return fetchWithRetry(url);
    }).then(function (response) {
      if (!response || !response.ok) return recordBiblePackSize(null);
      return response.text().then(function (text) {
        return recordBiblePackSize(handedOn(JSON.parse(text), url));
      });
    }).catch(function () {
      return recordBiblePackSize(null);
    }).finally(function () {
      biblePackSizePromise = null;
    });
    return biblePackSizePromise;
  }

  function loadChapter(bibleId, book, chapter) {
    const key = bibleId + '|' + book + '|' + chapter;
    const held = chapterCache.get(key);
    if (held) return held;

    const directPath = bibleId + '/chapters/' + book + '/' + chapter + '.json';
    let packPath = null;
    function missing(path) {
      return {
        ok: false,
        problem: (SPANISH ? 'Falta el texto de esta edición para ' :
          'This edition has no fragment for ') + book + ' ' + chapter + ' (' + path + ').'
      };
    }
    const pending = ensureBiblePackSize().then(function (size) {
      if (size) {
        packPath = bibleId + '/books/' + book + (size === Infinity ? ''
          : '/' + (Math.floor((chapter - 1) / size) * size + 1)) + '.json.gz';
        return bibleBookPacks.load(packPath).then(function (pack) {
          const chapters = pack && pack.chapters;
          const chapterKey = String(chapter);
          if (!chapters || typeof chapters !== 'object' ||
              !Object.prototype.hasOwnProperty.call(chapters, chapterKey)) {
            return missing(packPath);
          }
          const fragment = chapters[chapterKey];
          const verses = fragment && fragment.verses;
          if (!verses || typeof verses !== 'object') {
            return { ok: false, problem: packPath + (SPANISH ? ' no contiene versículos.' : ' carries no verses') };
          }
          return { ok: true, verses: verses };
        });
      }
      return loadJSON(directPath).then(function (fragment) {
        const verses = fragment && fragment.verses;
        if (!verses || typeof verses !== 'object') {
          return { ok: false, problem: directPath + (SPANISH ? ' no contiene versículos.' : ' carries no verses') };
        }
        return { ok: true, verses: verses };
      });
    }).catch(function (error) {
      if (error instanceof NotFound) {
        return missing(packPath || directPath);
      }
      // Evict transient network / HTTP 5xx / parse failures so a later retry
      // can recover without forcing a full page reload.
      if (chapterCache.get(key) === pending) chapterCache.delete(key);
      return { ok: false, transient: true, problem: SPANISH
        ? 'No se pudo cargar ' + book + ' ' + chapter + '. Vuelvan a intentarlo.'
        : String(error.message || error) };
    });

    chapterCache.set(key, pending);
    return pending;
  }

  /* ------------------------------------------------------------------------
   * Small DOM helpers — everything goes through textContent.
   * --------------------------------------------------------------------- */

  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = text;
    return node;
  }

  // Interface labels have their own language inside quoted words.
  function composedLabel(text, language) {
    const label = el('span', 'composed-label', text);
    label.lang = language || 'en';
    return label;
  }

  function clear(node) {
    while (node.firstChild) node.removeChild(node.firstChild);
  }

  /* ------------------------------------------------------------------------
   * WHERE A MESSAGE LANDS
   *
   * There is no one document landmark. The instruments name their `<main>` four
   * different ways — `#reading` on catena, scripture, sources and texts, `#map`
   * on history, `#canon` on law, `#reader-document` on the liturgy reader — and
   * `fail` used to look up `#reading` alone and return silently when it was not
   * there. On the other three, `fail(text)` did NOTHING AT ALL: no error, no
   * spoken line, and the page's "Loading…" placeholder and `aria-busy="true"`
   * left standing, which is worse than an error, because it tells a reader the
   * corpus is arriving when it is not. History and law escaped that only by
   * open-coding their own failure rendering rather than calling `fail`, and the
   * liturgy reader by having its own; the trap was set for whoever called it
   * next.
   *
   * So a message is now aimed, in this order:
   *
   *   1. an element or an id passed by the caller, which always wins;
   *   2. the first of DOCUMENT_LANDMARKS the page actually carries.
   *
   * `#reading` is first in that list, so every caller that passed nothing
   * before still lands exactly where it did. The list is the contract: a new
   * instrument either names its `<main>` with one of these or passes its own
   * node, and `tools/tests/test_browser_collisions.py` fails if a published
   * page names it anything else.
   * --------------------------------------------------------------------- */

  const DOCUMENT_LANDMARKS = ['reading', 'map', 'canon', 'reader-document'];

  /** The element a page-level message belongs in, or null if there is none. */
  function documentRegion(target) {
    if (target && typeof target === 'object' && target.nodeType === 1) return target;
    if (typeof target === 'string' && target) return document.getElementById(target);
    for (const id of DOCUMENT_LANDMARKS) {
      const node = document.getElementById(id);
      if (node) return node;
    }
    return null;
  }

  /**
   * The strip above the reading area, for something true of the whole page.
   *
   * Aimed the same way as `fail`, but at one id rather than a list: `#banner`
   * is the only banner host in the tree. A page without one — the liturgy
   * reader is the live case — still shows nothing, including the inline-mode
   * notice, and fixing that means giving that page a banner host in its own
   * markup rather than inventing one from here.
   */
  function showBanner(text, target) {
    const banner = target && typeof target === 'object' && target.nodeType === 1
      ? target
      : document.getElementById(typeof target === 'string' && target ? target : 'banner');
    if (!banner) return;
    banner.textContent = text;
    banner.hidden = false;
  }

  /**
   * The one-line spoken summary.
   *
   * The reading area is not itself a live region: replacing it would read a
   * whole Mass aloud on every change. This says what changed instead.
   *
   * It needs no target and has never had the defect `fail` had: where the live
   * region is absent this MAKES one and appends it to the body, so the message
   * is spoken on every page in the tree, named or not.
   */
  function statusLine(text) {
    let status = document.getElementById('reading-status');
    if (!status) {
      status = el('p', 'visually-hidden');
      status.id = 'reading-status';
      status.setAttribute('role', 'status');
      status.setAttribute('aria-live', 'polite');
      document.body.appendChild(status);
    }
    status.textContent = text;
  }

  /** A stated reason, in place of the text that could not be shown. */
  function notice(text) {
    const node = el('p', 'notice');
    node.appendChild(el('strong', null, SPANISH ? 'No se muestra. ' : 'Not shown: '));
    node.appendChild(document.createTextNode(text));
    return node;
  }

  /**
   * The page could not be drawn, and this says why, in the page's own document
   * region. `target` is an element or an id; without one the region is found by
   * DOCUMENT_LANDMARKS above.
   *
   * The spoken line is said whether or not a region was found, because a reader
   * on a page with no landmark at all is still owed the reason.
   */
  function fail(text, target) {
    const region = documentRegion(target);
    if (region) {
      clear(region);
      region.appendChild(el('p', 'error', text));
      region.setAttribute('aria-busy', 'false');
    }
    statusLine(text);
  }

  const TITLE_CASE_MINOR = new Set([
    'a', 'an', 'and', 'as', 'at', 'by', 'for', 'from', 'in', 'of', 'on', 'or', 'the', 'to', 'with'
  ]);

  /** "after-pentecost" -> "After Pentecost"; "roman-1962" -> "Roman 1962". */
  function titleCase(id) {
    return String(id)
      .split(/[-_\s]+/)
      .filter(Boolean)
      .map((word, index) => {
        const lower = word.toLowerCase();
        if (index > 0 && TITLE_CASE_MINOR.has(lower)) return lower;
        return word.charAt(0).toUpperCase() + word.slice(1);
      })
      .join(' ');
  }

  /** Format structured JSON or raw archival locators into clean citation prose. */
  const RULE_BOOKS = [
    [/^RGMR\s+/, 'General Rubrics of the Missal'],
    [/^RG\s+/, 'General Rubrics'],
    [/^NUALC\s+/, 'Universal Norms on the Liturgical Year'],
    [/^IGMR\s+/, 'General Instruction of the Roman Missal'],
    [/^1920 typical edition,\s+(?:Rubricae generales,\s+)?/, 'Roman Missal 1920,'],
    [/^(?:DA|Divino afflatu),?\s+(?:Titulus\s+)?(?=[IVX])/, 'Divino afflatu (1911), Title'],
    [/^(?:ADA|Abhinc duos annos),?\s+(?:Titulus\s+)?(?=[IVX])/, 'Abhinc duos annos (1913), Title'],
    [/^ADA,\s+/, 'Abhinc duos annos (1913),'],
    [/^(?:Bonn )?General Rubrics\s+(?=[IVX])/, 'General Rubrics of the Missal'],
    [/^(?:Bonn )?Additions\s+(?=[IVX])/, 'Additions and Variations in the Rubrics of the Missal'],
    [/^Desclée, Breviarium Romanum, Pars Verna \(approved 1942\)/, 'the tables of the Roman Breviary (Desclée, 1942)']
  ];

  /**
   * Where a rule stands, in words a reader can look up. The records also name
   * scanned files and their leaves; those stay in the records.
   */
  function rulePlace(raw) {
    const books = [];
    let last = null;
    String(raw || '').split(/;\s*/).forEach(function (part) {
      let text = part.trim().replace(/, which .*$/, '');
      // A leaf of the scanned Missal says where only by its printed page.
      if (/^(?:Bonn|Tours|PDF|artifact)\b/.test(text) && !RULE_BOOKS.some(function (row) { return row[0].test(text); })) {
        const pages = (text.match(/\bprinted (?:pp?\. )?\d+[^);,]*/g) || []).map(function (one) {
          return one.replace(/^printed (?:pp?\. )?/, '').trim();
        });
        if (!pages.length) return;
        text = (/^Tours/.test(text) ? 'Roman Missal (Tours, 1922), ' : 'Roman Missal, ') +
          (pages.length > 1 || /\D/.test(pages[0]) ? 'pp. ' : 'p. ') + pages.join(', ');
      }
      let book = RULE_BOOKS.find(function (row) { return row[0].test(text); });
      if (book) text = text.replace(book[0], '');
      else if (last && /^(?:Titulus )?(?:[IVX]+\b|\d+(?:-\d+)?(?: [a-z])?$)/.test(text)) {
        book = last;
        text = text.replace(/^Titulus /, '');
      }
      last = book || null;
      text = text.replace(/\(the table has no[^)]*\)/g, '').replace(/\s*\(printed (pp?\. [^)]*)\)/g, ', $1')
        .replace(/,?\s*(?:and\s+)?(?:artifact |facsimile )*\b(?:PDF|artifact)(?: pp?\.)?\s*\d[\d–-]*(?:(?:, | and )\d[\d–-]*(?! [A-Z]))*/g, '')
        .replace(/\b(?:row|table) (\d+)/g, '(no. $1)').replace(/\bprinted (?=pp?\.)/g, '')
        .replace(/, nos\. \d[\d, –-]*$/, '').replace(/\s+/g, ' ').replace(/^[\s,]+|[\s,.]+$/g, '');
      if (!book && (!text || /\b(?:PDF|artifact|records?|raw|lines?|rows?|unit|column|sources?|formular(?:y|ies))\b|_|`/i.test(text))) return;
      const name = book ? book[1] : '';
      const held = name && books.find(function (row) { return row.name === name; });
      if (!held) books.push({ name: name, at: text ? [text] : [] });
      else if (text && held.at.indexOf(text) < 0) held.at.push(text);
    });
    return books.map(function (row) {
      const at = row.at.join(', ');
      return row.name + (row.name && /^[a-z]/.test(at) ? ', ' : ' ') + at;
    }).map(function (text) { return text.trim(); }).join('; ');
  }

  // Words of the project's records, which say nothing to a reader of a Missal.
  const RECORD_WORDS = new RegExp('[_`{}]|\\b[a-z]+[-a-z0-9]*\\.[a-z][-a-z0-9.]{6,}|\\b(?:artifact|raw|lines?|units?|witness(?:es)?|' +
    'formular(?:y|ies)|frames?|seated|unseated|represented|transcri\\w+|collat\\w+|OCR|hash|records?|recorded|corpus|slots?|' +
    'registered|dpi|verified|unverified|review(?:ed)?|coordinator|source-\\w+|typed|inventory|disposition\\w*|paragraph\\d|' +
    'module|modeled|composite|producer|lane|held|PDF|pdf|delta|payload|bodies|markers?|cues|wrapper|patch|resident|[Ss]ource-local|' +
    'target-?\\d*|exact-?\\w* material|binds?|evidence|attest\\w*|inspected|this project\\W|quarantine|campaign|adoption|' +
    'remediation|receipt|refusal\\w*|audit|uncollated|authenticated|owner|\\w+clearance|\\w+completeness|fidelity|' +
    'correspondence|lexical|projection|bounded|publication route)\\b|\\b\\d{4}-\\d\\d-\\d\\d\\b|[a-z]\\d{2,}|\\d(?:st|nd|rd|th)?/');

  /**
   * A note of the records in plain words: scanned leaves are named as pages of
   * the scan, and a sentence that speaks of the records themselves is left out.
   * What remains is the source's own words; nothing is put in their place.
   */
  function plainNote(raw) {
    const text = String(raw || '')
      .replace(/\b(?:Held )?1962 (?:CMAA )?(?:facsimile|control)\b,?/g, 'Roman Missal 1962,')
      .replace(/\b(?:registered |held |CMAA |digital |Latin )*facsimile,? /g, '').replace(/ https?:\/\/\S+/g, '')
      .replace(/\bThe controlling (?=1962|2002)/g, 'The ').replace(/\bdigital PDF(?: artifact)?\b/g, 'PDF')
      .replace(/, [a-z0-9-]+\/[a-z0-9-]+(?=,)|, occurrence \d+/g, '').replace(/\bsecondary-2002 /g, 'Missal of 2002, ')
      .replace(/\b(?:artifact|facsimile)(?: digital)? PDF\b/g, 'PDF').replace(/\bartifact (?=(?:pp?\.|pages?) ?\d)/g, 'PDF ')
      .replace(/,? ?\braw (?:text page )?lines? [\d–-]+/g, '').replace(/\bas printed, /g, '')
      .replace(/\s*\((?:marginal number )?read on the page image\)/g, '')
      .replace(/^Source formulary: /, '').replace(/\b(?:Mass )?formular(y|ies)\b/g, function (_word, end) {
        return end === 'y' ? 'Mass' : 'Masses';
      }).replace(/\s*\((?:\d{4} )?witness\)/g, '').replace(/\bDated entry \(\d\d-\d\d\) referring/g, 'The entry of the day, referring')
      .replace(/ for ot (\d+)/g, ' for week $1 in Ordinary Time')
      .replace(/\(printed (\[?\d+\]?)\)/g, '(p. $1)').replace(/\(printed (?=\[?\d)/g, '(pp. ').replace(/\/ printed (?=p)/g, '/ ')
      .replace(/\b[Pp]rinted (?=pp?\.)/g, '').replace(/\bprinted (?=[[\d])/g, '')
      .replace(/\bPDF (?:digital )?(?:(pp?)\. ?|pages? )?([\d][\d*]*)((?:[–-]| and |, )\d[\d*]*)*/g, function (whole) {
        const pages = whole.replace(/^\D+/, '');
        return (/\D/.test(pages.replace(/\*/g, '')) ? 'pages ' : 'page ') + pages + ' of the scan';
      });
    return text.split(/(?<=[a-z0-9»)”\]*]{2}[.;])\s+(?=\S)/).filter(function (part) {
      return part.trim() && !RECORD_WORDS.test(part);
    }).join(' ').replace(/\s+/g, ' ').replace(/ of the scan \/ /g, ' of the scan, ').replace(/\. (?=pp?\. ?[[\d*])/g, ', ').replace(/\. (?=\(page)/g, ' ')
      .replace(/^[\s,;.]+|[\s,;]+$/g, '');
  }

  /** The name of a book, without what the records say of the copy that was read. */
  function bookLabel(label) {
    return cleanWitnessDisplayLabel(label).replace(/, (?:Latin facsimile|pre-reform Latin witness|digital reproduction|historical Latin chant)$/, '');
  }

  function formatLocator(raw) {
    if (raw === null || raw === undefined) return '';
    let text = String(raw).replace(/Cummiskey,(\d{4})/g, 'Cummiskey, $1').trim();
    if (!text) return '';
    function formatSpan(values, singular, plural) {
      const items = (Array.isArray(values) ? values : [values])
        .filter((v) => v !== null && v !== undefined && String(v).trim() !== '')
        .map((v) => String(v).trim());
      if (!items.length) return '';
      if (items.length === 1) return singular + ' ' + items[0];
      return plural + ' ' + items[0] + '–' + items[items.length - 1];
    }
    function formatObject(obj) {
      if (!obj || typeof obj !== 'object' || Array.isArray(obj)) return '';
      const parts = [];
      const ctx = obj.locus_context || obj.context;
      if (typeof ctx === 'string' && ctx.trim()) parts.push(ctx.trim());
      const printed = obj.printed_pages !== undefined
        ? formatSpan(obj.printed_pages, 'printed p.', 'printed pp.')
        : obj.printed_page !== undefined
          ? formatSpan(obj.printed_page, 'printed p.', 'printed pp.')
          : obj.printed_folios !== undefined
            ? formatSpan(obj.printed_folios, 'printed f.', 'printed ff.')
            : obj.printed_folio !== undefined
              ? formatSpan(obj.printed_folio, 'printed f.', 'printed ff.')
              : '';
      const pdf = obj.artifact_pages !== undefined
        ? formatSpan(obj.artifact_pages, 'PDF p.', 'PDF pp.')
        : obj.artifact_page !== undefined
          ? formatSpan(obj.artifact_page, 'PDF p.', 'PDF pp.')
          : '';
      if (printed && pdf) parts.push(printed + ' (' + pdf + ')');
      else if (printed) parts.push(printed);
      else if (pdf) parts.push(pdf);
      if (obj.marginal_number !== undefined && obj.marginal_number !== null && String(obj.marginal_number).trim() !== '') {
        parts.push('no. ' + String(obj.marginal_number).trim());
      }
      if (!parts.length && typeof obj.columns === 'string' && obj.columns.trim()) {
        parts.push(obj.columns.trim());
      }
      return parts.join(', ');
    }
    let guard = 0;
    while (text.indexOf('{') >= 0 && guard < 8) {
      guard += 1;
      const start = text.indexOf('{');
      let depth = 0, inString = false, escaped = false, end = -1;
      for (let i = start; i < text.length; i += 1) {
        const ch = text[i];
        if (inString) {
          if (escaped) escaped = false;
          else if (ch === '\\') escaped = true;
          else if (ch === '"') inString = false;
        } else if (ch === '"') {
          inString = true;
        } else if (ch === '{') {
          depth += 1;
        } else if (ch === '}') {
          depth -= 1;
          if (depth === 0) { end = i; break; }
        }
      }
      if (end < 0) break;
      const candidate = text.slice(start, end + 1);
      let replacement = '';
      try {
        replacement = formatObject(JSON.parse(candidate));
      } catch (_error) {
        replacement = candidate.slice(1, -1).replace(/"/g, '');
      }
      const before = text.slice(0, start).replace(/\s+locus:\s*$/i, ': ');
      const after = text.slice(end + 1);
      text = (before + replacement + after).trim();
    }
    text = text
      .replace(/(?:Projection|Historical derivative) physical lines \[(\d+),\s*(\d+)\]\.?\s*/g, 'lines $1–$2. ')
      .replace(/\b1962 control (?:artifact(?: PDF)? )?/g, '1962 Missal, ')
      .replace(/\bartifact PDF\b/g, 'PDF').replace(/\bartifact (?:page|p\.)/g, 'PDF p.')
      .replace(/, where the unit begins|; text-free comparison/g, '')
      .replace(/\s*\.\s*\./g, '.')
      .replace(/\s{2,}/g, ' ')
      .replace(/\.\s*$/, '')
      .trim();
    return text;
  }

  /** The book a Latin text is read from, as a reader names it. The record keeps its own words. */
  function latinSourceLine(provenance) {
    const record = String(provenance.source_date || provenance.source_id);
    const ours = /^passage\.triptych\.|\bprojection\b/.test(record);
    const book = record.startsWith('passage.') ? '' : record
      .replace(/^(?:\d{4}-\d\d-\d\d|\d+ ?[A-Z][a-z]+ ?\d{4}) /, '')
      .replace(/^(?:corrected )?(?:project )?(?:editorial )?projection(?:;| from| of| over)? */, '')
      .replace(/\b(?:exact|complete|independent(?:ly)?|publishable|dated|page-(?:verified|checked)|witnessed|public-domain|antecedent|historical (?:wording|witness)|page-image witness|body)\b:?/g, ' ')
      .replace(/\(re-sourced[^)]*\)|, read on its page images|\s*Collated \d{4}-\d\d-\d\d\.?|; page-image collation \d{4}-\d\d-\d\d| on \d{4}-\d\d-\d\d$/g, '')
      .replace(/^complete(?=\d)| wording$|\.$/g, '').replace(/reimpressio, conformed state c\. /, 'reprint of the Missal as it stood about ')
      .replace(/([a-z])(\d{4})/g, '$1 $2').replace(/(\d{4})([A-Z])/g, '$1 $2').replace(/\s+/g, ' ').trim();
    const place = plainNote(formatLocator(provenance.verification_locator));
    return 'Latin source: ' + [ours ? 'edited by Triptych' + (book ? ' from ' + book : '') : book, place]
      .filter(Boolean).join(' · ');
  }

  /* ------------------------------------------------------------------------
   * Two kinds of station, in every act-keyed record
   *
   *   promulgated  an act stands behind it and its instrument is cited
   *   printed      a witness survives and no act has been located
   *
   * The difference is one of EVIDENCE, not of importance, and it is READ, never
   * inferred. Working it out from whether an instrument string happens to be
   * present is the guess the whole apparatus exists to prevent: a station whose
   * act is merely unread would come out looking like a station whose act is not
   * claimed at all, and the two are different claims.
   *
   * One allowance, and it is about the schema rather than about any station. A
   * file written before the distinction existed carries the field nowhere, and
   * every station in such a file is an act by the generator's own rule —
   * `act-history check` refuses a station without one. So a file that names the
   * field NOWHERE is read as all-promulgated; a file that names it ANYWHERE is
   * read literally, and a station missing it there is `unstated` and says so.
   *
   * It lives here because more than one page now reads it, and a rule about
   * evidence that each page kept its own copy of would be free to drift into
   * two answers about the same station.
   * --------------------------------------------------------------------- */

  const PROMULGATED = 'promulgated';
  const PRINTED = 'printed';
  const UNSTATED = 'unstated';

  function statedKind(station) {
    const value = station && (station.station_kind || station.station);
    return typeof value === 'string' && value ? value : null;
  }

  const stationKind = {
    PROMULGATED: PROMULGATED,
    PRINTED: PRINTED,
    UNSTATED: UNSTATED,

    /** Does this file speak the two-kinds vocabulary at all? */
    stated: function (stations) {
      return (stations || []).some((station) => statedKind(station) !== null);
    },

    of: function (station, stated) {
      return statedKind(station) || (stated ? UNSTATED : PROMULGATED);
    }
  };

  /* ------------------------------------------------------------------------
   * Selects
   *
   * Options are emitted in the order given and never re-sorted here: the
   * meaningful order — the temporal cycle, the calendar date, the plan's own
   * sequence — is the caller's to decide, and alphabetical order would destroy
   * every one of them.
   *
   * Groups are run-length: a new optgroup opens whenever the group label
   * changes. That keeps a 250-entry sanctoral navigable without ever moving an
   * option out of the order the caller put it in.
   * --------------------------------------------------------------------- */

  function fillSelect(select, items) {
    clear(select);

    const labels = new Set();
    for (const item of items) if (item.group) labels.add(item.group);
    const grouped = labels.size > 1;

    let parent = select;
    let openLabel = null;
    for (const item of items) {
      if (grouped) {
        const group = item.group || 'Other';
        if (group !== openLabel) {
          parent = document.createElement('optgroup');
          parent.label = group;
          parent.setAttribute('label', group);
          select.appendChild(parent);
          openLabel = group;
        }
      }
      const option = el('option', null, item.label);
      option.value = item.value;
      if (item.title) option.setAttribute('title', item.title);
      parent.appendChild(option);
    }

    select.disabled = !items.length;
  }

  function fillBibleSelect(select, bibles) {
    const languages = { en: 'inglés', la: 'latín', es: 'español' };
    fillSelect(
      select,
      bibles.map((bible) => ({
        value: bible.id,
        label: bible.language && !(SPANISH && bible.language === 'es') ? bible.label + ' (' +
          (SPANISH && languages[bible.language] || bible.language) + ')' : bible.label
      }))
    );
  }

  /**
   * How an edition numbers its psalms, in words: its numbering system and,
   * where it leaves psalm titles unnumbered, that too -- the King James prints
   * the Miserere as 51:1 where the Hebrew numbering it follows says 51:3, and a
   * label naming the system alone would describe a numbering it does not print.
   */
  function numberingLabel(bible) {
    if (SPANISH) {
      const label = bible.numbering === 'vulgate' ? 'numeración de la Vulgata' :
        bible.numbering === 'hebrew' ? 'numeración hebrea' : 'numeración ' + bible.numbering;
      return bible.psalm_titles === 'unnumbered' ? label + ', sin numerar los títulos de los salmos' : label;
    }
    const label = bible.numbering + ' numbering';
    return bible.psalm_titles === 'unnumbered' ? label + ', psalm titles unnumbered' : label;
  }

  function bibleMeta(bible) {
    const meta = [bible.label + ' — ' + numberingLabel(bible)];
    if (bible.psalter) {
      const psalters = { gallican: 'galicano', masoretic: 'masorético' };
      meta.push(SPANISH ? 'Salterio ' + (psalters[bible.psalter] || bible.psalter)
        : titleCase(bible.psalter) + ' psalter');
    }
    return meta;
  }

  async function loadBibles() {
    let file;
    try {
      file = await loadJSON('bibles.json');
    } catch (error) {
      doneBootstrapping();
      return {
        ok: false,
        message: SPANISH ? 'No se pudo cargar la lista de traducciones de la Biblia.'
          : 'The translation list could not be loaded: ' + (error.message || error)
      };
    }
    doneBootstrapping();
    recordBiblePackSize(file);
    const bibles = (file && file.bibles) || [];
    if (!bibles.length) {
      return { ok: false, message: SPANISH ? 'La lista de traducciones está vacía.'
        : 'bibles.json lists no translations.' };
    }
    return { ok: true, bibles: bibles };
  }

  /* ------------------------------------------------------------------------
   * Loci
   * --------------------------------------------------------------------- */

  /**
   * The loci key an edition reads, as the manifest states it.
   *
   * `bibles.json` names it per edition (`loci`): the numbering system, or the
   * Hebrew numbering as an edition that leaves psalm titles unnumbered prints
   * it. The page takes the key and computes nothing; a manifest written before
   * the key existed falls back to the edition's numbering, which is the key
   * every title-numbering edition reads anyway.
   */
  function lociKey(bible) {
    return (bible && (bible.loci || bible.numbering)) || null;
  }

  /**
   * Pick the loci a given edition can actually read.
   *
   * Structure files key loci by how an edition is addressed -- numbering
   * system and psalm-title convention -- because the psalter is numbered
   * differently in the Vulgate and Hebrew traditions and the same citation
   * lands on different chapters, and an edition that leaves psalm titles
   * unnumbered prints most psalms a verse or two lower. No numbering logic
   * ships to the browser: the page reads the key its edition's manifest entry
   * names (`lociKey`) and takes the loci already computed for it. An edition
   * whose key has no entry is a gap in the data, and is reported rather than
   * silently guessed at — FAILURE 2.
   *
   * `edition`, where given, is the edition's id. An edition whose own printing
   * departs from the addressing it reads -- the Clementine opens Vulgate Psalm
   * 115 at verse 1, not 10 -- has its loci under `edition_loci[edition]`,
   * written by the generator from that edition's verse-alias table, and they
   * win. A reason the generator recorded for refusing the edition or the
   * addressing (`refused`) is the answer when no loci stand for it.
   *
   * The book token may sit on the locus or on the citation that owns it: a
   * reading names its book once and lets its loci carry chapter and verses
   * only. The token is what the fragment path is built from, so it wins over
   * the display name.
   */
  function lociFor(citation, numbering, edition) {
    const loci = (citation && citation.loci) || {};
    const refused = (citation && citation.refused) || {};
    const departures = (citation && citation.edition_loci) || {};
    if (edition && typeof refused[edition] === 'string') {
      return { problem: refused[edition] };
    }
    const own = edition ? departures[edition] : undefined;
    const chosen = Array.isArray(own) ? own : loci[numbering];
    const owner = (citation && (citation.token || citation.book)) || null;

    if (!Array.isArray(chosen) && typeof refused[numbering] === 'string') {
      return { problem: refused[numbering] };
    }

    if (Array.isArray(chosen) && chosen.length) {
      const resolved = [];
      for (const locus of chosen) {
        const book = locus.book || owner;
        if (!book) {
          return {
            problem: SPANISH ? 'La cita no indica el libro.'
              : 'the citation names no book, so there is no fragment to fetch'
          };
        }
        resolved.push({
          book: book,
          chapter: locus.chapter,
          first: locus.first,
          last: locus.last
        });
      }
      return { loci: resolved };
    }

    const offered = Object.keys(loci).filter((key) => {
      return Array.isArray(loci[key]) && loci[key].length;
    });
    if (!offered.length) {
      return {
        problem: SPANISH ? 'La cita no indica un pasaje que se pueda localizar.'
          : 'the citation carries no loci at all, so there is nothing to fetch'
      };
    }
    return {
      problem: SPANISH ? 'La cita no tiene correspondencia en la numeración de esta edición.' :
        'this edition numbers by "' + numbering + '", and the citation carries ' +
        'loci only for ' + offered.map((key) => '"' + key + '"').join(', ') + '.'
    };
  }

  /** The loci one edition reads for a citation: its key, and its own departures. */
  function editionLoci(citation, bible) {
    return lociFor(citation, lociKey(bible), (bible && bible.id) || null);
  }

  /**
   * OPEN BOUNDS — `first` or `last` may be null, and null is not zero.
   *
   * A structure file spells "from the start of the chapter" as a null `first`
   * and "to the end of it" as a null `last`, because neither page may be made
   * to know how many verses a chapter has in an edition it has not fetched. So
   * a reading of Genesis 1:1-2:2 is stored as two loci — {1, 1, null} and
   * {2, null, 2} — and a whole chapter as {7, null, null}.
   *
   * `Number(null)` is 0, which is finite, so any arithmetic that forgets this
   * silently turns "to the end of the chapter" into "up to verse 0" and shows
   * an empty passage with a confident reason attached. Every bound therefore
   * goes through here, and an absent bound becomes an infinity rather than a
   * number.
   */
  function bound(value, whenAbsent) {
    if (value === null || value === undefined || value === '') return whenAbsent;
    const number = Number(value);
    return Number.isFinite(number) ? number : whenAbsent;
  }

  function openStart(locus) {
    return bound(locus.first, null) === null;
  }

  function openEnd(locus) {
    return bound(locus.last, null) === null;
  }

  /**
   * Loci that continue one another are one span, not two.
   *
   * A citation running from one chapter into the next arrives as a locus with
   * an open end followed by a locus with an open start, and printing them
   * separately ("Gen 1:1-, Gen 2:-2") describes a reading nobody asked for.
   * A run is joined when the previous locus runs to the end of its chapter,
   * the next begins at the start of the chapter after it, and both name the
   * same book.
   */
  function lociRuns(loci) {
    const runs = [];
    for (const locus of loci) {
      const held = runs.length ? runs[runs.length - 1] : null;
      const tail = held ? held[held.length - 1] : null;
      const continues = tail &&
        tail.book === locus.book &&
        openEnd(tail) && openStart(locus) &&
        Number(locus.chapter) === Number(tail.chapter) + 1;
      if (continues) held.push(locus);
      else runs.push([locus]);
    }
    return runs;
  }

  // Display labels for deuterocanonical additions that non-Vulgate editions
  // print as separate books when `edition_loci` moves off the owner token.
  const CROSS_BOOK_NAMES = SPANISH ? {
    Sus: 'Susana',
    Bel: 'Bel y el dragón',
    SgThree: 'Cántico de los tres jóvenes',
    EsthGr: 'Ester griego'
  } : {
    Sus: 'Susanna',
    Bel: 'Bel and the Dragon',
    SgThree: 'Song of the Three Children',
    EsthGr: 'Greek Esther'
  };

  function bookDisplayName(token, bookLabel, ownerToken) {
    if (bookLabel && (!ownerToken || token === ownerToken)) return bookLabel;
    return CROSS_BOOK_NAMES[token] || token;
  }

  /**
   * One run, in the notation the plan's own prose uses: "Genesis 1:1-2:2",
   * "Genesis 3:1-24", "Psalm 46", "Daniel 1-6".
   *
   * When `ownerToken` is supplied and a cross-book `edition_loci` run leaves
   * that owner book (for example Daniel 13 -> Sus 1 / Bel 1 in the KJV),
   * `bookLabel` is NOT stamped over the foreign book token.
   *
   * A run left open at one end only — which this corpus does not produce, but
   * a hand-written structure file could — is printed with "ff." rather than
   * with a verse number nobody computed.
   */
  function formatRun(run, bookLabel, ownerToken) {
    const head = run[0];
    const tail = run[run.length - 1];
    const book = bookDisplayName(head.book, bookLabel, ownerToken);
    const from = Number(head.chapter);
    const to = Number(tail.chapter);
    const separator = SPANISH ? ', ' : ':';
    const following = SPANISH ? ' ss.' : 'ff.';

    if (openStart(head) && openEnd(tail)) {
      return book + ' ' + (from === to ? from : from + '-' + to);
    }

    if (from === to) {
      const lo = openStart(head) ? 1 : bound(head.first, 1);
      if (openEnd(tail)) return book + ' ' + from + separator + lo + following;
      const hi = bound(tail.last, lo);
      return book + ' ' + from + separator + (lo === hi ? String(lo) : lo + '-' + hi);
    }

    const opening = openStart(head) ? String(from) : from + separator + bound(head.first, 1);
    const closing = openEnd(tail) ? to + following : to + separator + bound(tail.last, 1);
    return book + ' ' + opening + '-' + closing;
  }

  /**
   * "Ps 24:1-3, Ps 24:4" — used where the structure names no reference.
   *
   * `options.book` substitutes a display name for the fragment token, so a
   * page that knows the citation names one book can print "Genesis 1:1-2:2"
   * where the path needs "Gen". Pass it or omit it consistently: `recastLoci`
   * compares two formattings of the same citation, and comparing a formatting
   * that names the book differently would report a difference that is not one.
   */
  function formatLoci(loci, options) {
    const book = (options && options.book) || null;
    const ownerToken = (options && options.ownerToken) || null;
    return lociRuns(loci).map((run) => formatRun(run, book, ownerToken)).join(SPANISH ? '; ' : ', ');
  }

  /**
   * Every distinct chapter a list of citations needs, under this loci key --
   * and, where `edition` is given, as that edition's own departures place them.
   */
  function chaptersNeeded(citations, numbering, edition) {
    const wanted = new Map();
    // A psalm's response can come from another psalm or another book.
    const asked = citations.concat(citations.map((one) => one && one.response).filter(Boolean));
    for (const citation of asked) {
      if (!citation || citation.unresolved) continue;
      const picked = lociFor(citation, numbering, edition);
      if (!picked.loci) continue;
      for (const locus of picked.loci) {
        wanted.set(locus.book + '|' + locus.chapter, {
          book: locus.book,
          chapter: locus.chapter
        });
      }
    }
    return Array.from(wanted.values());
  }

  /**
   * Fetch every chapter a selection needs, in one pass, through the cache.
   * A chapter already held costs nothing; a chapter cited twice is fetched once.
   */
  async function fetchFragments(bible, citations, state, bibles) {
    if (state && state.scriptureCompanion) return fetchReaderFragments(bible, citations, state, bibles);
    const chapters = chaptersNeeded(citations, lociKey(bible), bible.id);
    const results = await Promise.all(
      chapters.map((needed) => loadChapter(bible.id, needed.book, needed.chapter))
    );
    const fragments = new Map();
    chapters.forEach((needed, index) => {
      fragments.set(needed.book + '|' + needed.chapter, results[index]);
    });
    return { fragments: fragments, chapters: chapters };
  }

  /**
   * Liturgy's optional named Latin companion. Each edition reads the citation's
   * own generated loci and refusals through the existing chapter loader. The
   * returned bundle is explicit; legacy two-argument fetchFragments consumers
   * retain their exact shape, requests and rendering.
   */
  async function fetchReaderFragments(bible, citations, state, bibles) {
    const descriptor = state && state.scriptureCompanion;
    if (!descriptor) return fetchFragments(bible, citations);
    const held = (bibles || []).filter(function (row) {
      return row.id === descriptor.id && row.language === SOURCE_LANGUAGE;
    });
    if (held.length !== 1 || (descriptor.numbering || null) !== (held[0].numbering || null)) {
      throw new Error('The named Latin Bible companion is not held with this numbering.');
    }
    const companion = held[0];
    const loaded = await Promise.all([
      fetchFragments(bible, citations),
      companion.id === bible.id ? null : fetchFragments(companion, citations)
    ]);
    return { fragments: loaded[0].fragments, chapters: loaded[0].chapters,
      companion: { bible: companion, fragments: (loaded[1] || loaded[0]).fragments } };
  }

  /* ------------------------------------------------------------------------
   * Rendering
   * --------------------------------------------------------------------- */

  /** The range a locus asks for, said in words, for a failure that must name it. */
  function locusRange(locus) {
    const where = locus.book + ' ' + locus.chapter;
    if (openStart(locus) && openEnd(locus)) return 'no verses at all in ' + where;
    if (openEnd(locus)) {
      return 'no verses from ' + bound(locus.first, 1) + ' onward in ' + where;
    }
    if (openStart(locus)) {
      return 'no verses up to ' + bound(locus.last, 1) + ' in ' + where;
    }
    const first = bound(locus.first, 1);
    const last = bound(locus.last, first);
    return 'no verse' + (first === last ? ' ' : 's ') +
      (first === last ? String(first) : first + '-' + last) + ' in ' + where;
  }

  /** The verses a chapter holds of one locus, in ascending order. */
  function versesWithin(fragment, locus) {
    const first = bound(locus.first, -Infinity);
    const last = bound(locus.last, Infinity);
    return Object.keys(fragment.verses)
      .map(Number)
      .filter((n) => Number.isFinite(n) && n >= first && n <= last)
      .sort((a, b) => a - b);
  }

  /**
   * Render one locus out of an already-fetched chapter.
   *
   * Verses are emitted in ascending numeric order WITHIN the locus, but loci
   * are emitted in the order the citation lists them — a chant citation such as
   * "Psalm 138:18, 5-6" is deliberately out of sequence and must stay that way.
   *
   * `options.showChapter` prints the chapter before the text. A citation that
   * stays inside one chapter does not want it; one that runs across three does,
   * because the verse numbers restart at each boundary and a reader with no
   * marker cannot tell a new chapter from a repeated verse.
   *
   * Carries FAILURE 3 (the fragment is not there at all) and FAILURE 4 (the
   * fragment is there and the verses are not).
   */
  function renderLocus(locus, fragment, language, options) {
    const out = document.createDocumentFragment();
    out.passage = null;
    if (!fragment.ok) {
      out.appendChild(notice(fragment.problem));
      return out;
    }

    // Absent bounds are infinities, never zero: see `bound` above.
    const first = bound(locus.first, -Infinity);
    const last = bound(locus.last, Infinity);
    const numbers = versesWithin(fragment, locus);

    if (!numbers.length) {
      out.appendChild(notice(SPANISH
        ? 'Esta edición no contiene los versículos de ' + formatLoci([locus]) + '.'
        : 'this edition has ' + locusRange(locus) + '.'));
      return out;
    }

    if (options && options.showChapter) {
      const mark = el('p', 'chapter-mark');
      if (options.chapterLabel) {
        mark.appendChild(el('span', 'chapter-mark-word', options.chapterLabel + ' '));
      } else {
        mark.appendChild(el('span', 'chapter-mark-word', SPANISH || language === 'es' ? 'Capítulo ' : 'Chapter '));
      }
      mark.appendChild(el('span', 'chapter-mark-number', String(locus.chapter)));
      out.appendChild(mark);
    }

    // Optional biblical paragraph breaks (verse-number string -> 'printed'|'projected').
    // Callers that omit `options.paragraphs` get the exact legacy single-passage DOM.
    const breaks = options && options.paragraphs && typeof options.paragraphs === 'object'
      ? options.paragraphs
      : null;

    // A segment after the first joins the passage already open, so a citation
    // cited in pieces reads as the one passage it is.
    const joining = options && options.into;
    let passage = joining || null;
    if (!breaks) {
      passage = joining || el('p', 'passage');
      // The edition's own language, so that Latin is spoken and hyphenated as
      // Latin and English as English.
      if (language) passage.lang = language;
      if (joining && options.elide) {
        passage.appendChild(el('span', 'elision', ' … '));
      }
    }

    // Which words of a verse are a title is a fact about the edition, and
    // `bibles.json` states it: `true` where the verse is nothing but title,
    // else the position at which the verse itself begins.
    const titled = ((options && options.verseTitles && options.verseTitles[locus.book]) || {})[
      String(locus.chapter)] || {};
    const titleOf = function (number) {
      return Object.prototype.hasOwnProperty.call(titled, String(number)) ? titled[String(number)] : null;
    };
    const omitTitles = Boolean(options && options.omitTitles) &&
      numbers.some(function (number) { return titleOf(number) !== true; });

    let firstInLocus = true;
    for (const number of numbers) {
      if (omitTitles && titleOf(number) === true) continue;
      if (breaks) {
        const breakKind = Object.prototype.hasOwnProperty.call(breaks, String(number))
          ? breaks[String(number)]
          : null;
        const shouldOpen = !passage || (breakKind && (!firstInLocus || Boolean(joining)));
        if (shouldOpen) {
          passage = el('p', 'passage');
          if (language) passage.lang = language;
          if (breakKind === 'projected') passage.classList.add('passage-projected');
          out.appendChild(passage);
        }
        if (firstInLocus && joining && options.elide) {
          passage.appendChild(el('span', 'elision', ' … '));
        }
      }
      const verse = el('span', 'verse');
      const marker = el('sup', 'verse-num', String(number));
      marker.setAttribute('aria-hidden', 'true');
      verse.appendChild(marker);
      // The number is repeated for assistive technology, which does not get the
      // typographic cue that a superscript is a verse marker.
      const spanishLabel = SPANISH || language === 'es';
      const label = el('span', 'visually-hidden', (spanishLabel ? 'Versículo ' : 'Verse ') + number + '. ');
      label.lang = spanishLabel ? 'es' : 'en';
      verse.appendChild(label);
      const rawText = String(fragment.verses[number] || '');
      const title = titleOf(number);
      if (title === true) {
        verse.appendChild(el('span', 'psalm-superscription', rawText));
        verse.appendChild(document.createTextNode(' '));
      } else if (title !== null) {
        if (!omitTitles) {
          verse.appendChild(el('span', 'psalm-superscription', rawText.slice(0, title).trim()));
          verse.appendChild(document.createTextNode(' '));
        }
        verse.appendChild(document.createTextNode(rawText.slice(title) + ' '));
      } else {
        verse.appendChild(document.createTextNode(rawText + ' '));
      }
      passage.appendChild(verse);
      firstInLocus = false;
    }
    if (!breaks && !joining) out.appendChild(passage);

    out.passage = passage;

    // Gaps are only reported between bounds that were actually asked for. An
    // open end has no expected last verse, so the scan stops at the last verse
    // the fragment holds rather than inventing verses that were never claimed;
    // a bounded locus still reports a missing tail, as it always did.
    const from = Number.isFinite(first) ? first : numbers[0];
    const to = Number.isFinite(last) ? last : numbers[numbers.length - 1];
    const gaps = [];
    for (let n = from; n <= to; n += 1) {
      if (!numbers.includes(n)) gaps.push(n);
    }
    if (gaps.length && gaps.length < to - from + 1) {
      out.appendChild(
        notice(
          SPANISH ? 'Falta' + (gaps.length > 1 ? 'n los versículos ' : ' el versículo ') +
            gaps.join(', ') + ' de ' + locus.book + ' ' + locus.chapter + ' en esta edición.' :
          'verse' + (gaps.length > 1 ? 's ' : ' ') + gaps.join(', ') +
          ' of ' + locus.book + ' ' + locus.chapter +
          ' — absent from this edition\'s fragment.'
        )
      );
    }

    return out;
  }

  /**
   * Where a structure file's own numbering differs from the edition's, say so.
   *
   * A postconciliar Mass cites "Psalm 25:1-3" because the missal numbers by the
   * Hebrew psalter; a Vulgate-numbered edition holds that text at Psalm 24. The
   * text shown is right and the reference shown is right, and a reader who
   * notices that they disagree is owed the reason rather than left to doubt one
   * of them.
   */
  function formatOptionsFor(citation, options) {
    const ownerToken = (options && options.ownerToken) || (citation && citation.token) || null;
    if (!options) return ownerToken ? { ownerToken: ownerToken } : null;
    if (options.ownerToken || !ownerToken) return options;
    return Object.assign({ ownerToken: ownerToken }, options);
  }

  function recastLoci(citation, bible, sourceNumbering, picked, options) {
    const written = citationNumbering(citation, sourceNumbering);
    if (!picked.loci) return null;
    const formatOpts = formatOptionsFor(citation, options);
    if (citation.lectionary_reconstruction) {
      return citation.lectionary_reconstruction.printed_ref +
        ' (OLM 448, Year II) · Bible reconstruction · ' + formatLoci(picked.loci, formatOpts) +
        ' as this edition prints it';
    }
    if (!written) return null;
    const source = lociFor(citation, written);
    if (!source.loci) return null;
    if (formatLoci(source.loci, formatOpts) === formatLoci(picked.loci, formatOpts)) {
      return null;
    }
    // An edition whose own printing departs from its numbering is not "in"
    // that numbering at this citation, so it is not said to be.
    const departs = Boolean(
      citation.edition_loci && Array.isArray(citation.edition_loci[bible.id])
    );
    if (SPANISH) {
      return formatLoci(picked.loci, formatOpts) +
        (departs ? ' según esta edición' : ' según la ' + numberingLabel(bible) + ' de esta edición');
    }
    const recastNumbering = numberingLabel(bible)
      .replace(/\bhebrew\b/i, 'Hebrew')
      .replace(/\bvulgate\b/i, 'Vulgate');
    return formatLoci(picked.loci, formatOpts) + (departs
      ? ' as this edition prints it'
      : ' in this edition\'s ' + recastNumbering);
  }

  /**
   * The psalm numbering a citation is written in: its own, which the generator
   * states on every psalm citation, else the structure file's. A psalm number
   * names nothing until its system is said, and one Missal cites in both -- the
   * postconciliar antiphons keep the Missal's Vulgate numbers inside a
   * Hebrew-numbered file -- so a file-wide numbering cannot be trusted for one.
   */
  function citationNumbering(citation, sourceNumbering) {
    return (citation && citation.numbering) || sourceNumbering || null;
  }

  /** "Vulgate numbering", for a citation that states its psalm numbering; else null. */
  function psalmNumberingLabel(citation) {
    const numbering = citation && citation.numbering;
    if (!numbering) return null;
    if (SPANISH) return numberingLabel(citation);
    return String(numbering).charAt(0).toUpperCase() + String(numbering).slice(1) +
      ' numbering';
  }

  // The projection records precise reasons for a refused conversion in
  // English. The reader is told what is true first; the record stays folded.
  function citationProblem(block, reason, recorded) {
    if (!recorded) {
      block.appendChild(notice(reason));
      return;
    }
    // A book this Bible has not got is no failure of the page, and its record speaks plainly.
    if (!SPANISH && /^This Bible does not contain /.test(reason)) {
      block.appendChild(el('p', 'composed-note', reason));
      return;
    }
    block.appendChild(notice(SPANISH ? 'No se pudo precisar el pasaje exacto en esta edición. ' +
      'Prueben con otra traducción.'
      : 'the exact verses could not be placed in this Bible, which divides or words this passage differently. ' +
        'Another translation may have them.'));
    const details = el('details', 'fold');
    details.appendChild(el('summary', 'fold-summary', SPANISH ? 'Motivo de la dificultad (en inglés)' : 'The recorded reason'));
    const text = el('p', 'fold-body', reason);
    text.lang = 'en';
    details.appendChild(text);
    block.appendChild(details);
  }

  /**
   * One citation, with its reference line and its text — or with the reason
   * there is no text. Carries FAILURE 1 (unresolved) and FAILURE 2 (numbering).
   *
   * `sourceNumbering` is the numbering the structure file's own references are
   * written in, where the caller knows it.
   *
   * `options.book`    a display name for the book, where the caller knows one
   *                   that reads better than the fragment token
   * `options.showRef` false where the caller has already given the reference a
   *                   better place than a line above the text. The recast note
   *                   survives either way: a reader who is shown one numbering
   *                   and given another edition's text is owed the reason.
   */
  function renderCitation(citation, bible, fragments, sourceNumbering, options) {
    const block = el('div', 'citation');
    const showRef = !(options && options.showRef === false);

    if (citation.unresolved) {
      block.appendChild(
        el('p', 'citation-ref',
          citation.ref || (options && options.book) || citation.book ||
          citation.token || (SPANISH ? 'Cita sin identificar' : 'Unlabelled citation'))
      );
      citationProblem(block, String(citation.unresolved), true);
      return block;
    }

    const picked = editionLoci(citation, bible);
    const formatOpts = formatOptionsFor(citation, options);
    const label = citation.ref ||
      (picked.loci ? formatLoci(picked.loci, formatOpts) : null) ||
      (options && options.book) || citation.book || citation.token ||
      (SPANISH ? 'Cita sin identificar' : 'Unlabelled citation');
    const recast = recastLoci(citation, bible, sourceNumbering, picked, formatOpts);
    if (showRef) {
      const line = el('p', 'citation-ref', label);
      // Which psalm numbering the reference above is written in; the recast
      // note, where there is one, says where this edition prints it.
      const written = psalmNumberingLabel(citation);
      if (written) line.appendChild(el('span', 'citation-numbering', written));
      if (recast) line.appendChild(el('span', 'citation-recast', recast));
      block.appendChild(line);
    } else if (recast) {
      block.appendChild(el('p', 'citation-ref citation-ref-recast-only', recast));
    }

    const recension = citation.recension && citation.recension[lociKey(bible)];
    if (recension) block.appendChild(el('p', 'citation-recension', recension));
    const response = citation.response && renderResponse(citation.response, bible, fragments);
    if (response) block.appendChild(response);

    if (!picked.loci) {
      citationProblem(block, picked.problem, citation.refused && (
        citation.refused[bible.id] || citation.refused[lociKey(bible)]));
      return block;
    }

    // Verse numbers restart at a chapter or book boundary, so a citation that
    // crosses one must say where the boundary is.
    const chapters = new Set(picked.loci.map((locus) => locus.book + '|' + locus.chapter));
    const books = new Set(picked.loci.map((locus) => locus.book));
    const showChapter = chapters.size > 1;
    const multiBook = books.size > 1;
    const paraMap = options && options.paragraphs && typeof options.paragraphs.get === 'function'
      ? options.paragraphs
      : null;
    const ownerToken = (formatOpts && formatOpts.ownerToken) || null;
    const ownerBookLabel = (options && options.book) || citation.book || null;

    // A citation is one passage even when it is cited in segments: the
    // reference line above already names them ("Psalm 24:16, 18"), so the words
    // run on as they are sung rather than breaking into a paragraph apiece. A
    // gap between segments is marked, because the omitted verses are not
    // silence — they are text the missal chose to pass over.
    let previous = null;
    let open = null;
    for (const locus of picked.loci) {
      const key = locus.book + '|' + locus.chapter;
      const fragment = fragments.get(key) ||
        { ok: false, problem: locus.book + ' ' + locus.chapter +
          (SPANISH ? ' no se pudo cargar.' : ' was not loaded.') };
      const abuts = previous !== null &&
        previous.book === locus.book &&
        previous.chapter === locus.chapter &&
        previous.last !== null && previous.last !== undefined &&
        locus.first === previous.last + 1;
      // A new chapter (or book) opens a new passage, since its verse numbers
      // restart and the chapter mark has to sit between them; within one
      // chapter the segments join, with an ellipsis where verses were passed over.
      const sameChapter = previous !== null &&
        previous.book === locus.book &&
        previous.chapter === locus.chapter;
      const rendered = renderLocus(locus, fragment, bible.language, {
        showChapter: showChapter && !sameChapter,
        chapterLabel: multiBook ? bookDisplayName(locus.book, ownerBookLabel, ownerToken) : null,
        into: sameChapter ? open : null,
        elide: sameChapter && !abuts,
        paragraphs: paraMap ? (paraMap.get(key) || null) : null,
        verseTitles: bible.verse_titles || null,
        omitTitles: Boolean(options && options.omitTitles)
      });
      block.appendChild(rendered);
      if (rendered.passage) open = rendered.passage;
      previous = locus;
    }

    return block;
  }

  /**
   * The verse a psalm's response is taken from, in the reader's own Bible. The
   * approved wording is not held, so the label says whose words these are.
   */
  function renderResponse(response, bible, fragments) {
    if (!editionLoci(response, bible).loci) return null;
    const box = el('div', 'psalm-response');
    box.appendChild(el('p', 'psalm-response-label',
      (response.adapted ? 'Response based on ' : 'Response from ') + response.ref +
      ', in your Bible’s words'));
    box.appendChild(renderCitation(response, bible, fragments, null, { showRef: false, omitTitles: true }));
    return box;
  }

  /* ------------------------------------------------------------------------
   * The render token
   *
   * A selection made while fragments are in flight overtakes the one before it.
   * The newest render wins; an older one that comes back late throws its work
   * away rather than painting over the reader's current choice.
   * --------------------------------------------------------------------- */

  let renderToken = 0;

  function beginRender() {
    renderToken += 1;
    return renderToken;
  }

  function isCurrentRender(token) {
    return token === renderToken;
  }

  /* ------------------------------------------------------------------------
   * URL state
   *
   * The hash carries the whole selection, so a link is shareable and a reload
   * lands where the reader was. The keys differ per page and are the page's
   * business; the mechanics are not.
   *
   * A hash the page wrote itself is recognised by its text rather than by a
   * flag, so a flag can never be left set and swallow the reader's next Back.
   * --------------------------------------------------------------------- */

  let lastWritten = null;

  function readHash() {
    return new URLSearchParams(window.location.hash.replace(/^#/, ''));
  }

  function hashText(pairs) {
    const parts = [];
    for (const [key, value] of pairs) {
      if (value === null || value === undefined || value === '') continue;
      parts.push(key + '=' + encodeURIComponent(value));
    }
    return parts.length ? '#' + parts.join('&') : '';
  }

  function writeHash(pairs) {
    const next = hashText(pairs);
    if (window.location.hash === next) return;
    lastWritten = next;
    window.location.hash = next;
  }

  /** Canonicalize incremental state without filling the Back-button history. */
  function replaceHash(pairs) {
    const next = hashText(pairs);
    if (window.location.hash === next) return;
    window.history.replaceState(
      window.history.state,
      '',
      window.location.pathname + window.location.search + next
    );
  }

  function onHashChange(handler) {
    window.addEventListener('hashchange', () => {
      if (window.location.hash === lastWritten) {
        lastWritten = null;
        return;
      }
      handler(readHash());
    });
  }

  /* ------------------------------------------------------------------------
   * Keyboard stepping, shared because both pages step through a list
   * --------------------------------------------------------------------- */

  /**
   * Arrow keys step through whatever list the page is showing — but never
   * while a control has focus: left and right belong to the select the reader
   * is operating.
   */
  function onArrowStep(step) {
    document.addEventListener('keydown', (event) => {
      if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
      const target = event.target;
      if (target && target.closest && target.closest('select, input, textarea, button, summary, a, [contenteditable]')) {
        return;
      }
      if (event.key === 'ArrowLeft') step(-1);
      if (event.key === 'ArrowRight') step(1);
    });
  }

  /* ------------------------------------------------------------------------
   * The shared part of the offline fallback
   *
   * This is not the data contract and it is not a corpus: it is what the pages
   * show when they are opened straight off disk, where fetch is refused, so
   * that neither page is ever blank. The manifest and a few chapters are shared;
   * each page registers its own structure file.
   * --------------------------------------------------------------------- */

  addInlineFiles({
    'bibles.json': {
      bibles: [
        {
          id: 'douay-rheims',
          label: 'Douay-Rheims (Challoner)',
          language: 'en',
          numbering: 'vulgate',
          psalter: 'gallican'
        },
        {
          id: 'clementine-vulgate',
          label: 'Clementine Vulgate',
          language: 'la',
          numbering: 'vulgate',
          psalter: 'gallican'
        }
      ]
    },

    'douay-rheims/chapters/Ps/24.json': {
      book: 'Ps',
      chapter: 24,
      verses: {
        1: 'Unto the end, a psalm for David. To thee, O Lord, have I lifted up my soul.',
        2: 'In thee, O my God, I put my trust; let me not be ashamed.',
        3: 'Neither let my enemies laugh at me: for none of them that wait on thee shall be confounded.',
        4: 'Let all them be confounded that act unjust things without cause. Shew, O Lord, thy ways to me, and teach me thy paths.'
      }
    },

    'douay-rheims/chapters/Rom/13.json': {
      book: 'Rom',
      chapter: 13,
      verses: {
        11: 'And that, knowing the season, that it is now the hour for us to rise from sleep. For now our salvation is nearer than when we believed.',
        12: 'The night is passed And the day is at hand. Let us, therefore cast off the works of darkness and put on the armour of light.'
      }
    },

    'douay-rheims/chapters/Gen/1.json': {
      book: 'Gen',
      chapter: 1,
      verses: {
        1: 'In the beginning God created heaven, and earth.',
        2: 'And the earth was void and empty, and darkness was upon the face of the deep; and the spirit of God moved over the waters.',
        3: 'And God said: Be light made. And light was made.'
      }
    },

    'clementine-vulgate/chapters/Ps/24.json': {
      book: 'Ps',
      chapter: 24,
      verses: {
        1: 'In finem. Psalmus David. Ad te, Domine, levavi animam meam:',
        2: 'Deus meus, in te confido; non erubescam.',
        3: 'Neque irrideant me inimici mei: etenim universi qui sustinent te, non confundentur.',
        4: 'Confundantur omnes iniqua agentes supervacue. Vias tuas, Domine, demonstra mihi, et semitas tuas edoce me.'
      }
    },

    'clementine-vulgate/chapters/Rom/13.json': {
      book: 'Rom',
      chapter: 13,
      verses: {
        11: 'Et hoc scientes tempus: quia hora est jam nos de somno surgere. Nunc enim propior est nostra salus, quam cum credidimus.',
        12: 'Nox præcessit, dies autem appropinquavit. Abjiciamus ergo opera tenebrarum, et induamur arma lucis.'
      }
    },

    'clementine-vulgate/chapters/Gen/1.json': {
      book: 'Gen',
      chapter: 1,
      verses: {
        1: 'In principio creavit Deus cælum et terram.',
        2: 'Terra autem erat inanis et vacua, et tenebræ erant super faciem abyssi: et spiritus Dei ferebatur super aquas.',
        3: 'Dixitque Deus: Fiat lux. Et facta est lux.'
      }
    }
  });

  /* ------------------------------------------------------------------------
   * Propers
   *
   * WHAT A PROPER IS, AND HOW IT READS, IS SHARED. Two pages now show the text
   * of a Mass: the propers browser, which reaches it by choosing a Mass, and the
   * assembly page, which reaches it by choosing a date. They must not disagree
   * about what a Collect looks like, when an incipit earns its place, which
   * translation is shown, or how an absent text is said — so none of that lives
   * in either page.
   *
   * Page-specific vocabulary stays in the page. A proper is not page-specific.
   * --------------------------------------------------------------------- */

  // The missals hold their orations in Latin; a translation is an addition to
  // that, never a replacement of it.
  const SOURCE_LANGUAGE = 'la';
  const LANGUAGE_NAMES = SPANISH ? {
    la: 'Latín',
    en: 'Inglés',
    fr: 'Francés',
    de: 'Alemán',
    es: 'Español',
    it: 'Italiano',
    pl: 'Polaco',
    pt: 'Portugués',
    nl: 'Neerlandés',
    grc: 'Griego',
    el: 'Griego',
    he: 'Hebreo',
    syr: 'Siríaco',
    ar: 'Árabe',
    hy: 'Armenio',
    cop: 'Copto'
  } : {
    la: 'Latin',
    en: 'English',
    fr: 'French',
    de: 'German',
    es: 'Spanish',
    it: 'Italian',
    pl: 'Polish',
    pt: 'Portuguese',
    nl: 'Dutch',
    grc: 'Greek',
    el: 'Greek',
    he: 'Hebrew',
    syr: 'Syriac',
    ar: 'Arabic',
    hy: 'Armenian',
    cop: 'Coptic'
  };

  function languageName(code) {
    return Object.prototype.hasOwnProperty.call(LANGUAGE_NAMES, code)
      ? LANGUAGE_NAMES[code]
      : String(code || '').toUpperCase();
  }

  // Translate display labels only. The edition's own slot names identify
  // appointments, source alternatives and Ordinary seats throughout the reader.
  const SPANISH_MASS_PARTS = Object.freeze({
    'Introit': 'Introito', 'Collect': 'Oración colecta', 'Epistle': 'Epístola',
    'Lesson': 'Lectura', 'Gradual': 'Gradual', 'Alleluia': 'Aleluya', 'Tract': 'Tracto',
    'First Lesson': 'Primera lectura', 'Second Lesson': 'Segunda lectura',
    'Third Lesson': 'Tercera lectura', 'Fourth Lesson': 'Cuarta lectura', 'Fifth Lesson': 'Quinta lectura',
    'First Gradual': 'Primer gradual', 'Second Gradual': 'Segundo gradual',
    'Third Gradual': 'Tercer gradual', 'Fourth Gradual': 'Cuarto gradual',
    'Sequence': 'Secuencia', 'Gospel': 'Evangelio', 'Last Gospel': 'Último Evangelio', 'Offertory': 'Ofertorio',
    'Secret': 'Secreta', 'Communion': 'Comunión', 'Postcommunion': 'Poscomunión',
    'Entrance Antiphon': 'Antífona de entrada', 'First Reading': 'Primera lectura',
    'Responsorial Psalm': 'Salmo responsorial', 'Second Reading': 'Segunda lectura',
    'Third Reading': 'Tercera lectura', 'Fourth Reading': 'Cuarta lectura', 'Canticle': 'Cántico',
    'Gospel Acclamation': 'Aclamación antes del Evangelio', 'Verse Before the Gospel': 'Versículo antes del Evangelio',
    'Prayer over the Offerings': 'Oración sobre las ofrendas', 'Communion Antiphon': 'Antífona de comunión',
    'Prayer after Communion': 'Oración después de la comunión', 'Prayer over the People': 'Oración sobre el pueblo',
    'Oratio super populum': 'Oración sobre el pueblo', 'Oratio': 'Oración',
    'Sprinkling with Holy Water': 'Aspersión con agua bendita', 'Prayers after Low Mass': 'Oraciones después de la misa rezada',
    'The Priest at the Foot of the Altar': 'El sacerdote al pie del altar',
    'The Lessons and the Offertory': 'Las lecturas y el ofertorio', 'The Prefaces': 'Los prefacios',
    'The Canon of the Mass': 'Canon de la misa', 'The Communion': 'La comunión',
    'The Ablutions and the Last Gospel': 'Las abluciones y el último Evangelio',
    'The Beginning of Mass': 'Comienzo de la misa', 'The Ablutions and the End of Mass': 'Las abluciones y el final de la misa',
    'The Introductory Rites': 'Ritos iniciales', 'The Liturgy of the Word': 'Liturgia de la Palabra',
    'The Creed and the Universal Prayer': 'Credo y oración universal',
    'The Preparation of the Gifts': 'Preparación de los dones', 'The Eucharistic Prayer': 'Plegaria eucarística',
    'The Communion Rite': 'Rito de la comunión', 'The Concluding Rites': 'Ritos de conclusión',
    'Entrance and veneration of the altar': 'Entrada y veneración del altar', 'Sign of the Cross': 'Señal de la cruz',
    'The Greeting': 'Saludo', 'Trinitarian greeting': 'Saludo trinitario', 'Grace and peace': 'Gracia y paz',
    'The Lord be with you': 'El Señor esté con ustedes', 'Bishop only — Pax vobis': 'Solo el obispo · Pax vobis',
    'Common greeting response': 'Respuesta al saludo', 'Penitential Act, form I': 'Acto penitencial, fórmula I',
    'Penitential Act, form II': 'Acto penitencial, fórmula II', 'Penitential Act, form III': 'Acto penitencial, fórmula III',
    'The Alleluia or Lenten acclamation': 'Aleluya o aclamación cuaresmal', 'The Homily': 'Homilía',
    'The Nicene Creed': 'Credo niceno', "The Apostles' Creed": 'Credo de los Apóstoles',
    'The Universal Prayer': 'Oración universal', 'Over the bread': 'Sobre el pan',
    'The mingling': 'Mezcla del agua y el vino', 'Over the chalice': 'Sobre el cáliz',
    'The washing of hands': 'Lavatorio de las manos', 'Orate fratres and Suscipiat': 'Orate fratres y Suscipiat',
    'The dialogue before the Preface': 'Diálogo antes del prefacio', 'The Preface': 'Prefacio',
    'Sanctus and Benedictus': 'Sanctus y Benedictus',
    'The acclamation after the consecration': 'Aclamación después de la consagración',
    'The final doxology': 'Doxología final', "The Lord's Prayer": 'Padrenuestro', 'The embolism': 'Embolismo',
    'The prayer for peace': 'Oración por la paz', 'The Pax': 'La paz',
    'The invitation to exchange peace': 'Invitación a darse la paz',
    'The fraction and commingling': 'Fracción del pan e inmixtión',
    "The priest's private preparation": 'Preparación privada del sacerdote',
    'The invitation to Communion': 'Invitación a la comunión', 'Behold the Lamb of God': 'Presentación del Cordero de Dios',
    'Blessed are those invited': 'Invitación a la cena del Señor', 'Lord, I am not worthy': 'Respuesta de los fieles',
    'The purification': 'Purificación', 'The Blessing': 'Bendición',
    'The dismissal': 'Despedida', 'The paschal Dismissal, with a double Alleluia': 'Despedida pascual con doble aleluya',
    'The veneration of the altar and departure': 'Veneración del altar y salida'
  });

  /* What the older Missals print beside the name of a part, to tell it from another. */
  const PART_QUALIFIERS = Object.freeze({
    'altera': 'another', 'alterum': 'another', 'vel': 'or', 'in plurali': 'for several',
    'Altera oratio': 'another', 'Altera secreta': 'another', 'Altera postcommunio': 'another',
    'Item altera oratio': 'another', 'Item altera secreta': 'another', 'Item altera postcommunio': 'another',
    'Altera oratio, in plurali': 'another, for several',
    'Pro Martyre tantum': 'for a Martyr only', 'Pro pluribus Martyribus tantum': 'for several Martyrs only',
    'Pro Martyre tantum, item altera oratio': 'another, for a Martyr only',
    'Pro Martyre tantum, item altera secreta': 'another, for a Martyr only',
    'Pro Martyre tantum, item altera postcommunio': 'another, for a Martyr only',
    'Pro pluribus Virginibus Martyribus': 'for several Virgin Martyrs',
    'Pro pluribus Martyribus quae non sint Virgines': 'for several Martyrs who are not Virgins',
    'alterum in Communi plurimorum Martyrum': 'another, from the Common of Several Martyrs',
    'altera in Communi unius Martyris': 'another, from the Common of One Martyr',
    'altera Epistola in Communi unius Martyris': 'another, from the Common of One Martyr',
    'alterum in Communi Martyrum tempore paschali': 'another, from the Common of Martyrs in Eastertide',
    'altera pro Doctoribus': 'another, for Doctors',
    'In Adventu': 'in Advent', 'Tempore paschali': 'in Eastertide',
    'In ipso die Dedicationis': 'on the day of the Dedication itself',
    'In ecclesia ipsa dedicata': 'in the dedicated church itself',
    'Extra ecclesiam ipsam dedicatam': 'outside the dedicated church',
    'Pro defunctis fratribus, propinquis et benefactoribus': 'for deceased brethren, relatives and benefactors',
    'Pro omnibus fidelibus defunctis': 'for all the faithful departed',
    'Praesente defuncti cadavere': 'the body being present',
    'Consecrator dicit': 'the consecrator says', 'Consecratus dicit': 'the consecrated says',
    'Pontifex dicit': 'the bishop says', 'Abbas dicit': 'the abbot says', 'Electus dicit': 'the elect says',
    'De S. Maria': 'of Our Lady', 'S. Telesphori': 'of Saint Telesphorus'
  });

  function massPartName(label, language) {
    // The sentence under such a heading says that the text is open.
    label = label && label.replace(/ — appointment not established$/, '');
    const told = language !== 'es' && language !== SOURCE_LANGUAGE && / \(([^()]+)\)$/.exec(label || '');
    if (told && Object.hasOwn(PART_QUALIFIERS, told[1])) {
      return label.slice(0, told.index) + ' (' + PART_QUALIFIERS[told[1]] + ')';
    }
    // The two names of parts that the older Missals' records keep in Latin.
    if (language === 'en' && label === 'Oratio super populum') return 'Prayer over the People';
    if (language === 'en' && label === 'Oratio') return 'Prayer';
    if (language !== 'es' || !label) return label;
    if (/^Eucharistic Prayer [IV]+\b/.test(label)) return label.replace('Eucharistic Prayer', 'Plegaria eucarística');
    if (label.startsWith('Private preparation — ')) return label.replace('Private preparation', 'Preparación privada');
    const part = label.split(' (')[0];
    if (part.startsWith('The ') && Object.hasOwn(SPANISH_MASS_PARTS, part.slice(4))) {
      return massPartName(label.slice(4), language);
    }
    if (!Object.hasOwn(SPANISH_MASS_PARTS, part)) return label;
    return SPANISH_MASS_PARTS[part] + label.slice(part.length)
      .replace('(shorter form)', '(forma breve)').replace('(alternative)', '(otra opción)')
      .replace('(first formula)', '(primera fórmula)').replace('(short peace formula)', '(fórmula breve de paz)')
      .replace('(proclamation of the Gospel)', '(anuncio del Evangelio)')
      .replace('(glorifying the Lord by one’s life)', '(glorificación del Señor con la vida)');
  }

  /* A Mass's `name` is its identity; `titles` is what a reader reads (la, en,
   * and a note or incipit kept apart). The day's rubrics carry names alone, so
   * a name finds its titles through the Masses last shown. */
  const celebrationTitles = new Map();
  let titleOrder = ['en'];

  /** Latin leads where the page sets Latin first; Spanish reads English over Latin. */
  function useTitles(structure, state) {
    const wanted = state && state.languages && state.languages.orations || 'en';
    titleOrder = state && state.textDisplay === 'latin-and-selected' && wanted !== 'la' ? ['la', 'en']
      : wanted === 'es' ? ['en', 'la'] : [wanted];
    celebrationTitles.clear();
    (structure && structure.masses || []).forEach(function (mass) {
      if (mass.titles) celebrationTitles.set(mass.name, mass.titles);
    });
  }

  /** A Mass, or its name, as {text, lang, note, incipit, second}. */
  function titleOf(row) {
    const name = String(typeof row === 'string' ? row : row && (row.name || row.key) || '');
    const titles = row && row.titles || celebrationTitles.get(name);
    const before = row && row.before || '';
    if (!titles) return { text: before + name, lang: null };
    const other = { la: 'en', en: 'la' };
    const lang = titles[titleOrder[0]] ? titleOrder[0] : other[titleOrder[0]] || (titles.en ? 'en' : 'la');
    const second = titleOrder[1] && titles[other[lang]];
    return { text: before + titles[lang], lang: before ? null : lang, note: titles.note && titles.note[lang] || null,
      incipit: titles.incipit || null, second: second ? { text: second, lang: other[lang] } : null };
  }

  /** The heading of a part of a long rite, above the first Proper of that part. */
  function partTitle(titles, level) {
    const title = titleOf({ name: titles.en, titles: titles });
    const node = el('p', 'rite-part');
    node.setAttribute('role', 'heading');
    node.setAttribute('aria-level', String(level).slice(1));
    [title, title.second].filter(Boolean).forEach(function (part, index) {
      if (index) node.append(' ');
      const span = el('span', index ? 'rite-part-second' : null, part.text);
      span.lang = part.lang;
      node.append(span);
    });
    return node;
  }

  /** One line for lists, links and tabs. */
  function titleText(row) {
    const title = titleOf(row);
    const aside = [title.note, title.incipit].filter(Boolean).join(' · ');
    return title.text + (aside ? ' (' + aside + ')' : '');
  }

  /** The one-line title as an element that says which language it is in; `bare` leaves out the note. */
  function titleNode(tag, row, className, bare) {
    const title = titleOf(row);
    const node = el(tag, className || null, bare ? title.text : titleText(row));
    if (title.lang) node.lang = title.lang;
    if (!bare && title.incipit && title.lang !== 'la') {
      const incipit = el('span', null, title.incipit);
      incipit.lang = 'la';
      node.textContent = node.textContent.slice(0, -title.incipit.length - 1);
      node.append(incipit, ')');
    }
    return node;
  }

  /** One celebration named inside a heading, in the reader's own language where it is held. */
  function nameNode(name, language, className) {
    const titles = celebrationTitles.get(name);
    if (language === SOURCE_LANGUAGE || !titles || !titles.en) return titleNode('span', name, className, true);
    const node = el('span', className, titles.en);
    node.lang = 'en';
    return node;
  }

  /** Writes a heading and the quiet line under it; returns the one-line title. */
  function showTitle(node, row) {
    const title = titleOf(row);
    node.textContent = title.text.charAt(0).toLocaleUpperCase() + title.text.slice(1);
    if (title.lang) node.lang = title.lang;
    else node.removeAttribute('lang');
    const held = node.nextElementSibling;
    if (held && held.classList.contains('celebration-aside')) held.remove();
    const parts = [title.second, title.note && { text: title.note, lang: title.lang },
      title.incipit && { text: title.incipit, lang: 'la' }].filter(Boolean);
    if (parts.length) {
      const aside = el('p', 'celebration-aside');
      parts.forEach(function (part, index) {
        if (index) aside.append(' · ');
        const span = el('span', null, part.text);
        span.lang = part.lang;
        aside.appendChild(span);
      });
      node.after(aside);
    }
    const line = titleText(row);
    return line.charAt(0).toLocaleUpperCase() + line.slice(1);
  }

  /**
   * One year of a cycle-varying proper: its citations and its own words.
   *
   * A cycle is an object and not a list of citations, because a proper may vary
   * in kind as well as in text — an acclamation composed one year and
   * scriptural the next — so each year carries both. Every reader of `cycles`
   * goes through here, so the shape is asserted in one place rather than
   * assumed in four; assuming it is what threw a TypeError on every
   * cycle-bearing Mass when the shape changed under the pages.
   */
  const SUNDAY_CYCLE_KEYS = Object.freeze(['A', 'B', 'C']);
  const WEEKDAY_CYCLE_KEYS = Object.freeze(['I', 'II']);

  function cycleFrom(proper, family, key) {
    const held = (proper && proper[family] && proper[family][key]) || null;
    if (!held) return { citations: [], text: null };
    return {
      citations: held.citations || [],
      text: held.text || null,
      translations: held.translations || [],
      unavailable_translations: held.unavailable_translations || [],
      untranslated: held.untranslated || [],
      latin: held.latin || null,
      coverage: held.coverage || null,
      text_status: held.text_status || null
    };
  }

  function cycleKeysFrom(proper, family, allowed) {
    const rows = (proper && proper[family]) || {};
    const keys = Object.keys(rows);
    const invalid = keys.filter((key) => allowed.indexOf(key) < 0);
    if (invalid.length) {
      throw new Error(family + ' carries unsupported Lectionary cycle keys: ' + invalid.join(', '));
    }
    return keys
      .sort()
      .filter((key) => {
        const cycle = cycleFrom(proper, family, key);
        return cycle.citations.length || cycle.text ||
          cycle.translations.some((translation) => translation && translation.text) ||
          cycle.unavailable_translations.length || cycle.untranslated.length ||
          (cycle.latin && cycle.latin.withheld);
      });
  }

  /** Sunday-cycle material is owned only by the generated `cycles` object. */
  function sundayCycleOf(proper, key) {
    return cycleFrom(proper, 'cycles', key);
  }

  function sundayCycleKeysOf(proper) {
    return cycleKeysFrom(proper, 'cycles', SUNDAY_CYCLE_KEYS);
  }

  /** Ferial I/II material is independent and owned only by `weekday_cycles`. */
  function weekdayCycleOf(proper, key) {
    return cycleFrom(proper, 'weekday_cycles', key);
  }

  function weekdayCycleKeysOf(proper) {
    return cycleKeysFrom(proper, 'weekday_cycles', WEEKDAY_CYCLE_KEYS);
  }

  /**
   * Backward-compatible generic access for renderers whose selected cycle key
   * already identifies its family. The source objects remain distinct.
   */
  function cycleOf(proper, key) {
    if (SUNDAY_CYCLE_KEYS.indexOf(key) >= 0) return sundayCycleOf(proper, key);
    if (WEEKDAY_CYCLE_KEYS.indexOf(key) >= 0) return weekdayCycleOf(proper, key);
    return { citations: [], text: null };
  }

  /** Every held Lectionary variant, without merging the two source objects. */
  function cycleKeysOf(proper) {
    return sundayCycleKeysOf(proper).concat(weekdayCycleKeysOf(proper));
  }

  /** A cycle as people say it: "Year A" for Sundays, "Year II" for weekdays. */
  function cycleLabel(key) {
    return 'Year ' + key;
  }

  /** Every citation a Mass carries, including each cycle's. */
  function citationsOf(mass) {
    const found = [];
    for (const proper of (mass && mass.propers) || []) {
      for (const citation of proper.citations || []) found.push(citation);
      for (const key of cycleKeysOf(proper)) {
        for (const citation of cycleOf(proper, key).citations) found.push(citation);
      }
    }
    return found;
  }

  /**
   * A stand-in for a formulary nobody has transcribed yet.
   *
   * The compiler writes one proper named "Placeholder", whose body is a sentence
   * about the corpus rather than a prayer. Rendering it as a proper prints an
   * oration that does not exist, under a slot name that is not a slot name, and
   * a reader counting the parts of the Mass off the page would count wrong. It
   * is recognised here, once, so that both pages say the same quiet thing about
   * it — one line for the Mass, never one line per slot.
   */
  function isPlaceholder(proper) {
    return Boolean(proper) && proper.name === 'Placeholder';
  }

  /** Is this Mass a day the calendar keeps whose propers are not compiled? */
  function massIsUncompiled(mass) {
    const propers = (mass && mass.propers) || [];
    return propers.length > 0 && propers.every(isPlaceholder);
  }

  /**
   * Does this Mass carry anything to read?
   *
   * A placeholder is not content. Most of the sanctoral is presently a registry
   * entry and a placeholder: the calendar knows the day, and the propers for it
   * have not been compiled. That is worth saying once, plainly, rather than
   * printing a sentence about the corpus where a prayer belongs.
   */
  function massHasContent(mass) {
    for (const proper of (mass && mass.propers) || []) {
      if (isPlaceholder(proper)) continue;
      if (proper.text || proper.incipit) return true;
      if ((proper.translations || []).some((translation) => translation && translation.text)) return true;
      if ((proper.citations || []).length) return true;
      if (cycleKeysOf(proper).length) return true;
    }
    return false;
  }

  /**
   * Every language a missal can render its composed propers in, with how much
   * of the missal each one actually reaches.
   *
   * The coverage is counted rather than assumed. A translation set that reaches
   * a tenth of the orations is a legitimate state — the rights position differs
   * sharply between the two missals and partial coverage is expected to be
   * permanent, not temporary — so the reader is owed the figure instead of a
   * dropdown that implies completeness.
   */
  function orationLanguagesOf(structure) {
    const report = structure && structure.coverage;
    return report && report.schema === 'triptych-missal-coverage/v1'
      ? report.languages : Array.from(new Set([SOURCE_LANGUAGE].concat(
        (structure && structure.translations || []).map(function (row) { return row.lang; }).filter(Boolean)
      ))).map(function (lang) { return { lang: lang }; });
  }

  /** The label an orations control gives one of those languages. */
  function orationLanguageLabel(entry) {
    // A zero denominator is not a ratio: "0 of 0" reads as a total absence.
    // Once a missal's orations/translations are complete, omit the "N of M" ratio.
    if (entry.lang === 'es') return 'Español' + (!Number.isInteger(entry.targets)
      ? ' — cobertura sin evaluar'
      : entry.targets === 0 ? ' — sin textos propios'
        : entry.available_targets >= entry.targets ? ''
          : ' — ' + entry.available_targets + ' de ' + entry.targets + ' textos disponibles');
    return languageName(entry.lang) + (!Number.isInteger(entry.targets)
      ? ' — texts not counted'
      : entry.targets === 0 ? ' — no texts'
        : entry.available_targets >= entry.targets ? ''
          : ' — ' + entry.available_targets + ' of ' + entry.targets + ' texts');
  }

  /** Compact select-option label so dropdowns stay readable without truncation. */
  function orationOptionLabel(entry) {
    const name = languageName(entry.lang);
    if (!Number.isInteger(entry.targets)) return name;
    if (entry.targets === 0) return name + ' (no texts)';
    if (entry.available_targets >= entry.targets) return name;
    return name + ' (' + entry.available_targets.toLocaleString('en-US') + '/' +
      entry.targets.toLocaleString('en-US') + ')';
  }

  const COVERAGE_RELATIONSHIPS = Object.freeze({
    'exact-target': 'in the Missal’s own words',
    'historical-antecedent': 'from an older translation',
    'study-translation': 'from our own study translation',
    'bible-reconstruction': 'from the Bible',
    'unresolved': 'not compared with this Missal'
  });

  function validateBodyLanguages(unit) {
    if (!unit || !Object.prototype.hasOwnProperty.call(unit, 'body_languages')) return;
    if (!Array.isArray(unit.body_languages) || unit.body_languages.length !== 1 ||
        unit.body_languages[0] !== 'en' || unit.component !== 'proper-body' ||
        !unit.scripture_component || typeof unit.scripture_component !== 'object' ||
        Array.isArray(unit.scripture_component)) {
      throw new Error('language-only body coverage requires English scope and a separate Scripture component');
    }
  }

  function languageBodyTargetMatches(proper, row) {
    if (!row || !row.target || row.target.extent !== 'body') return false;
    const unit = proper.coverage;
    validateBodyLanguages(unit);
    if (!unit || !unit.body_languages || !unit.body_languages.includes(row.lang)) return false;
    const target = row.target;
    function identity(parts) {
      return parts.map(function (one) {
        return encodeURIComponent(String(one)).replace(/[!'()*]/g, function (c) {
          return '%' + c.charCodeAt(0).toString(16).toUpperCase();
        });
      }).join(':');
    }
    const prefix = decodeURIComponent(unit.target_id.split(':')[0]).split(':').slice(0, 2);
    const source = identity(prefix.concat([target.mass, target.form_id,
      target.proper, target.occurrence]));
    return identity([source, unit.cycle_family || 'all', target.cycle]) === unit.target_id &&
      target.proper === proper.name;
  }

  function coverageUnitsOf(owner) {
    if (!owner) return [];
    validateBodyLanguages(owner.coverage);
    const units = owner.coverage && owner.coverage.schema === 'triptych-missal-unit-coverage/v1'
      ? [owner.coverage] : [];
    ['cycles', 'weekday_cycles'].forEach(function (family) {
      Object.values(owner[family] || {}).forEach(function (child) {
        units.push.apply(units, coverageUnitsOf(child));
      });
    });
    return units;
  }

  /** Select report units through existing resolved events, never re-resolve a Mass. */
  function selectedCoverageUnits(result, structure) {
    const units = [];
    function visit(event) {
      if (event.kind === 'proper-choice') {
        (event.options || []).forEach(function (option) {
          if (event.selection && event.selection.state === 'selected' &&
              option.id !== event.selection.option) return;
          (option.events || []).forEach(visit);
        });
        return;
      }
      if (event.kind !== 'proper' || !event.selected || event.selected.kind === 'absent') return;
      (event.orationGroups || []).forEach(function (group) {
        (group.members || []).forEach(function (member) { if (member.id !== event.id) visit(member); });
      });
      const hook = (event.sourceHooks || []).find(function (row) { return row.kind === 'proper-structure'; });
      if (!hook) return;
      const mass = (structure.masses || []).find(function (row) {
        return hook.id.slice(0, hook.id.lastIndexOf('/')) === structure.calendar + '/' + row.key;
      });
      const proper = mass && mass.propers[Number(hook.id.slice(hook.id.lastIndexOf('/') + 1)) - 1];
      if (!proper) return;
      const selected = event.selected;
      const cycles = selected.kind === 'cycle-alternatives'
        ? selected.alternatives.map(function (row) { return row.cycle; })
        : selected.cycle ? [selected.cycle] : [];
      coverageUnitsOf(proper).forEach(function (unit) {
        if (!unit.cycle || unit.cycle === 'all' || cycles.indexOf(unit.cycle) >= 0) units.push(unit);
      });
    }
    (result && result.events || []).forEach(visit);
    return units;
  }

  function selectedOrdinaryElements(ordinary, events) {
    const selected = new Set((events || []).filter(function (event) {
      return event.kind === 'ordinary-element';
    }).map(function (event) { return event.id.slice('ordinary-element/'.length); }));
    return ordinary ? Array.from(ordinaryElementIndex(ordinary).values())
      .filter(function (element) { return selected.has(element.key); }) : [];
  }

  function selectedOrdinaryCoverageUnits(result, ordinary) {
    return selectedOrdinaryElements(ordinary, result && result.events)
      .filter(function (element) { return element.coverage; })
      .map(function (element) { return element.coverage; });
  }

  function ordinaryWitnessLinks(ordinary, events) {
    const links = new Map();
    selectedOrdinaryElements(ordinary, events).forEach(function (element) {
      (element.missal_witness_links || []).forEach(function (link) { links.set(link.url, link); });
    });
    return Array.from(links.values());
  }

  /** Only report identities and dispositions are aggregated; text rows are never counted. */
  function summarizeCoverage(units) {
    const unique = new Map(units.map(function (unit) {
      validateBodyLanguages(unit); return [unit.occurrence_id, unit];
    }));
    const languages = new Map();
    const codes = new Set(['la', 'en']);
    unique.forEach(unit => (unit.languages || []).forEach(row => codes.add(row.lang)));
    codes.forEach(function (lang) {
      languages.set(lang, {
        lang: lang, targets: new Set(), occurrences: 0, available: 0,
        available_targets: new Set(), exact_target: 0, exact_target_targets: new Set(),
        scripture_targets: new Set(), scripture_occurrences: 0,
        mixed_targets: new Set(), mixed_occurrences: 0,
        availability: Object.fromEntries(['available', 'not-publishable', 'not-sourced',
          'unresolved', 'inapplicable', 'absent-in-witness'].map(function (value) { return [value, 0]; })),
        relationships: Object.fromEntries(Object.keys(COVERAGE_RELATIONSHIPS).map(function (value) { return [value, 0]; })),
        collations: Object.fromEntries(['collated', 'uncollated', 'not-applicable', 'unresolved'].map(function (value) { return [value, 0]; })),
        witnesses: new Map()
      });
    });
    const targets = new Set();
    const witnesses = new Set();
    unique.forEach(function (unit) {
      targets.add(unit.target_id);
      (unit.languages || []).forEach(function (entry) {
        const row = languages.get(entry.lang);
        if (unit.scripture_component) {
          row.scripture_targets.add(unit.scripture_component.target_id);
          row.scripture_occurrences += 1;
          if (!unit.body_languages || unit.body_languages.includes(entry.lang)) {
            row.mixed_targets.add(unit.target_id); row.mixed_occurrences += 1;
          }
        }
        if (unit.component === 'scripture') {
          row.scripture_targets.add(unit.target_id); row.scripture_occurrences += 1; return;
        }
        if (unit.body_languages && !unit.body_languages.includes(entry.lang)) return;
        row.targets.add(unit.target_id); row.occurrences += 1;
        row.availability[entry.availability] = (row.availability[entry.availability] || 0) + 1;
        row.relationships[entry.relationship] = (row.relationships[entry.relationship] || 0) + 1;
        row.collations[entry.collation] = (row.collations[entry.collation] || 0) + 1;
        if (entry.availability === 'available') {
          row.available += 1; row.available_targets.add(unit.target_id);
          if (entry.relationship === 'exact-target' || (entry.witnesses || []).some(function (witness) {
            return witness.relationship === 'exact-target';
          })) {
            row.exact_target += 1; row.exact_target_targets.add(unit.target_id);
          }
        }
        (entry.witnesses || []).forEach(function (witness) {
          witnesses.add(JSON.stringify([unit.target_id, entry.lang, witness.id]));
          if (!row.witnesses.has(witness.id)) row.witnesses.set(witness.id, Object.assign({}, witness, {
            available: 0, available_targets: new Set(), relationships: new Set(), publication_bases: new Set(), aliases: new Set(), collations: new Set()
          }));
          const held = row.witnesses.get(witness.id);
          held.available += 1; held.available_targets.add(unit.target_id);
          held.relationships.add(witness.relationship); held.publication_bases.add(witness.publication_basis);
          held.collations.add(witness.collation);
          (witness.aliases || []).forEach(function (alias) { held.aliases.add(alias); });
        });
      });
    });
    return { schema: 'triptych-missal-coverage/v1', scope: 'selection', denominator: 'represented-units',
      count_basis: {
        canonical_targets: 'distinct source-owned targets within this recension',
        occurrences: 'appointed units, including distinct cycle owners',
        witness_alternatives: 'distinct published translation witnesses per target and language'
      }, counts: {
      canonical_targets: targets.size, occurrences: unique.size, witness_alternatives: witnesses.size
    }, languages: Array.from(languages.values()).map(function (row) {
      ['targets', 'available_targets', 'exact_target_targets', 'scripture_targets', 'mixed_targets'].forEach(function (key) {
        row[key] = row[key].size;
      });
      row.witnesses = Array.from(row.witnesses.values()).sort(function (a, b) { return a.id < b.id ? -1 : a.id > b.id ? 1 : 0; }).map(function (witness) {
        witness.available_targets = witness.available_targets.size;
        witness.targets = witness.available_targets; witness.occurrences = witness.available;
        witness.relationships = Array.from(witness.relationships).filter(Boolean).sort();
        witness.publication_bases = Array.from(witness.publication_bases).filter(Boolean).sort();
        witness.aliases = Array.from(witness.aliases).sort();
        witness.collations = Array.from(witness.collations).filter(Boolean).sort();
        delete witness.relationship;
        delete witness.collation;
        delete witness.publication_basis;
        return witness;
      });
      return row;
    }) };
  }

  function cleanWitnessDisplayLabel(label) {
    return String(label || '')
      .replace(/\s*\(Internet Archive delivery locator[^)]*\)/gi, '')
      .replace(/Cummiskey,(\d{4})/g, 'Cummiskey, $1')
      // The name of the book stays; what the records say of the copy does not.
      .replace(/^(?:Antecedent English \([^)]*\)|Historical antecedent English|Historical English): /, '')
      .replace(/, revised 1945 expression, (?:title-dated|actual) 1946 Benziger printing/, ', 1945 revision, printed 1946 (Benziger)')
      .replace(/; separately identified page-image witness$/, '')
      .replace(/: English carried over Holy See Latin of 1931-1975 admitted on the qualified-public-domain basis$/, ', for Latin texts of 1931–1975')
      .replace(/(Lefebvre) O\.S\.B\.; [^)]*catalogue-supported 1925; English prayer translator unnamed/, '$1, about 1925; translator not named')
      .replace(/ · qualified source basis$/, ', from Latin published on a qualified basis')
      .replace(/\s{2,}/g, ' ')
      .trim();
  }

  const RIGHTS_WORDS = Object.freeze({
    'public-domain': 'In the public domain',
    'qualified-public-domain': 'Published on a qualified basis',
    'project-created': 'Our own work'
  });

  /** The standing of a text's rights, in words. */
  function rightsWords(value) {
    return value ? RIGHTS_WORDS[value] || titleCase(String(value).replace(/-/g, ' ')) : null;
  }

  function coverageWitnesses(report, language) {
    const row = report && (report.languages || []).find(function (entry) { return entry.lang === language; });
    return (row && row.witnesses || []).map(function (witness) {
      const displayLabel = cleanWitnessDisplayLabel(witness.label);
      const complete = Number.isInteger(row.occurrences) && row.occurrences > 0 &&
        witness.available >= row.occurrences;
      const rel = witness.relationships && witness.relationships.length ? witness.relationships.map(function (value) {
        return COVERAGE_RELATIONSHIPS[value];
      }).filter(Boolean).join(', ') : '';
      const suffix = complete
        ? (rel ? ' — ' + rel : '')
        : ' — ' + witness.available + ' of ' + row.occurrences + ' texts' + (rel ? '; ' + rel : '');
      return Object.assign({}, witness, { label: displayLabel + suffix });
    });
  }

  /** How many of a Mass's own texts are here, and what stands in place of the others. */
  function coverageNoticeText(report, language, witnessId, component) {
    const row = report && (report.languages || []).find(function (entry) { return entry.lang === language; });
    if (!row || !(report.counts && report.counts.occurrences)) return '';
    const witness = witnessId && (row.witnesses || []).find(function (entry) {
      return entry.id === witnessId || (entry.aliases || []).indexOf(witnessId) >= 0;
    });
    const counts = bibleUseCounts(row);
    const bible = counts.reconstructions && (counts.reconstructions === 1 ? '1 text is' : counts.reconstructions + ' texts are') +
      ' taken from the chosen Bible, not from the Missal.';
    if (!row.occurrences) return bible || '';
    // A text said twice is one text, except where one book is asked for it at each place.
    const total = witnessId ? row.occurrences : row.targets;
    const here = witnessId ? witness ? witness.available : 0 : row.available_targets;
    const whole = component === 'Ordinary' ? 'of the Order of Mass' : 'proper to this Mass';
    const where = ' here in ' + languageName(language) + (witnessId ? ', in the version you chose.' : '.');
    const own = witnessId ? witness && here === total &&
      (witness.relationships || []).every(function (value) { return value === 'exact-target'; })
      : row.exact_target >= row.occurrences;
    return [
      here >= total ? (total === 1 ? 'The one text ' : 'All ' + total + ' texts ') + whole + (total === 1 ? ' is' : ' are') + where
        : here ? here + ' of ' + total + ' texts ' + whole + (here === 1 ? ' is' : ' are') + where
          : 'None of the ' + total + ' texts ' + whole + ' is' + where,
      here && !own && 'Not all of it is this Missal’s own wording.',
      bible
    ].filter(Boolean).join(' ');
  }

  /** The same for the Sources panel, with the kinds of wording counted. */
  function coverageSummaryText(report, language, witnessId, component) {
    const row = report && (report.languages || []).find(function (entry) { return entry.lang === language; });
    const notice = coverageNoticeText(report, language, witnessId, component);
    if (!notice || !row.occurrences) return notice;
    const kinds = Object.keys(row.relationships || {}).filter(function (value) { return row.relationships[value] > 0; });
    const counts = bibleUseCounts(row);
    return [notice,
      kinds.length > 1 && kinds.map(function (value) {
        return row.relationships[value] + ' ' + (COVERAGE_RELATIONSHIPS[value] || 'of another kind');
      }).join(', ') + '.',
      counts.beside && 'Beside ' + (counts.beside === 1 ? '1 text' : counts.beside + ' texts') +
        ' the cited passage of the chosen Bible is also shown.'
    ].filter(Boolean).join(' ');
  }

  /** Show the full or compact designator supplied by the source registry. */
  function missalLabel(row, compact) {
    if (!row || typeof row !== 'object') return 'Missal edition';
    const short = row.edition_short || row.short;
    const label = row.label !== (row.id || row.calendar) ? row.label : null;
    // The Roman Missal goes by its year where there is no room for the whole name.
    const year = compact && /^Roman Missal, .*\b(\d{4})\b[^,\d]*$/.exec(row.edition || '');
    if (year) return 'Roman Missal (' + year[1] + ')';
    // A selector row keeps the short form as its label beside the full edition.
    return (compact ? short || label || row.edition : row.edition || short || label) || 'Missal edition';
  }

  function sourceComparisonHash(comparison, bible) {
    const params = new URLSearchParams({missal: comparison.calendar, type: comparison.kind, mass: comparison.mass,
      orations: 'la', mode: 'read', ordinary: '0', location: comparison.location});
    if (bible) params.set('bible', bible);
    if (comparison.form_id !== 'main') params.set('form', comparison.form_id);
    if (comparison.option) params.set('proper-choices', JSON.stringify({[comparison.location]: comparison.option}));
    return params.toString();
  }

  function historicalPassageHash(witness) {
    return new URLSearchParams({edition: witness.edition_id, passage: witness.passage_id}).toString();
  }

  /** The forms this book has of a Mass; one it lacks is named only where a link opens it. */
  function bookForms(mass, open) {
    return (mass && mass.forms || []).filter(function (form) { return !form.absent_from_book || form.id === open; });
  }

  /** A source link belongs to the exact selected form, even on a calendar with several rites that day. */
  function missalWitnessLinks(mass, formId) {
    if (!mass) return [];
    const forms = mass.forms || [];
    const sections = mass.missal_witness_links || [];
    if (!forms.length) return sections;
    const form = forms.find(function (row) { return row.id === formId; });
    return (form && form.missal_witness_links || []).concat(sections);
  }

  /**
   * An address held in data, if a link may carry it: https, or a path within
   * this site. Anything else (another scheme, another host without one, or a
   * control character a browser would drop) is null and stays plain words.
   */
  function safeHref(url) {
    const value = String(url === null || url === undefined ? '' : url).trim();
    if (!value || /[\u0000-\u001f\u007f]/.test(value)) return null;
    if (/^https:\/\/[^/\\]/i.test(value)) return value;
    return /^[a-z][a-z0-9+.-]*:/i.test(value) || /^[/\\]{2}/.test(value) ? null : value;
  }

  /** Give an anchor its address from data; without a safe one it is no link. */
  function pointTo(anchor, url) {
    const href = safeHref(url);
    if (href) anchor.href = href;
    return anchor;
  }

  function publishedPrayerLink(witness, passage) {
    const inPublisher = witness.url.startsWith('https://rmhealey.com/docs/RMU/#');
    const label = inPublisher ? 'Read in the U.S. English Missal'
      : passage && witness.edition_label ? bookLabel(witness.edition_label) : 'Read the published English prayer';
    const link = el('a', 'published-prayer-link', label);
    pointTo(link, witness.url);
    link.title = [bookLabel(witness.edition_label), plainNote(witness.locus)].filter(Boolean).join(' · ');
    // Keep a normal link for other editions, modified clicks and readers without dialogs.
    if (!inPublisher) return link;
    link.addEventListener('click', function (event) {
      if (event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      const dialog = el('dialog', 'missal-publisher-dialog');
      if (typeof dialog.showModal !== 'function') return;
      event.preventDefault();
      dialog.setAttribute('aria-label', 'U.S. English Roman Missal');
      const header = el('header');
      const publisher = el('a', null, 'Open publisher’s page');
      pointTo(publisher, witness.url);
      publisher.target = '_blank';
      publisher.rel = 'noopener noreferrer';
      const close = el('button', null, 'Close');
      close.type = 'button';
      close.autofocus = true;
      close.addEventListener('click', () => dialog.close());
      header.append(el('strong', null, 'U.S. English Roman Missal'), publisher, close);
      const frame = el('iframe');
      frame.title = plainNote(witness.locus) || 'U.S. English Roman Missal';
      frame.setAttribute('sandbox', '');
      frame.referrerPolicy = 'no-referrer';
      frame.src = witness.url;
      dialog.append(header, frame);
      document.body.appendChild(dialog);
      dialog.addEventListener('close', function () {
        dialog.remove();
        if (link.isConnected) link.focus({preventScroll: true});
      }, {once: true});
      dialog.showModal();
    });
    return link;
  }

  function prayerWitness(mass, form, role) {
    const sources = missalWitnessLinks(mass, form).filter(link =>
      link.language === 'en' && (link.prayer_roles || []).includes(role));
    return sources.find(link => link.url.startsWith('https://rmhealey.com/docs/RMU/#')) || sources[0];
  }

  function displayMissalWitnessLinks(shell, links) {
    const host = shell.querySelector('.reader-witness-links');
    if (!host) return;
    host.replaceChildren();
    const seen = new Set();
    for (const link of links) {
      if (!link || seen.has(link.url)) continue;
      seen.add(link.url);
      const languages = (link.languages || [link.language]).map(languageName).join(' and ');
      const anchor = el('a', null, [languages, bookLabel(link.edition_label), plainNote(link.locus)].filter(Boolean).join(' · '));
      pointTo(anchor, link.url);
      host.appendChild(anchor);
    }
  }

  function renderJanuaryPrayer(prayer, source, state, heading) {
    const section = el('section', 'proper january-prayer');
    section.dataset.januaryPrayer = prayer.role;
    section.appendChild(el(heading || 'h3', 'proper-name', massPartName(prayer.role, state.languages.orations)));
    const paired = state.textDisplay === 'latin-and-selected' && state.languages.orations !== 'la';
    const hasLatin = (prayer.bodies || []).some(one => one.language === 'la');
    const showLatin = state.languages.orations === 'es' && hasLatin &&
      !(prayer.bodies || []).some(one => one.language === 'es');
    const languages = paired || showLatin ? ['la', state.languages.orations] : [state.languages.orations];
    const container = paired ? el('div', 'text-pair') : section;
    for (const language of languages) {
      const body = (prayer.bodies || []).find(one => one.language === language);
      const side = textSide(language, {sourceId: body && body.source_id,
        relationship: body && body.relation, availability: body ? 'held' : 'unavailable'});
      if (body) {
        const text = el('p', 'composed', body.text);
        text.lang = language;
        side.appendChild(text);
        side.appendChild(el('p', 'composed-note unit-witness-context', body.credit));
        side.appendChild(el('p', 'composed-note unit-witness-context', body.notice));
      } else {
        const note = el('p', 'composed-note unit-absence', language === 'es'
          ? 'Oración no disponible en español. Consulte el Misal en latín.'
          : absenceSentence(language, 'unresolved'));
        if (language === 'es') note.lang = 'es';
        note.setAttribute('data-unit-absence', language + ':unavailable');
        side.appendChild(note);
      }
      container.appendChild(side);
    }
    if (paired) section.appendChild(container);
    const link = el('a', 'january-missal-source', source.label + ' ' +
      (source.phase === 'before-epiphany' ? 'before' : 'after') + ' Epiphany · Latin Missal (2002)');
    pointTo(link, source.latin_url);
    link.title = plainNote(prayer.latin_locus);
    section.appendChild(link);
    if (languages.includes('en') && (source.english_prayer_roles || []).includes(prayer.role)) {
      section.appendChild(publishedPrayerLink({url: source.english_prayer_url, locus: source.english_prayer_locus}));
    }
    return section;
  }

  function ordinaryElementIndex(ordinary) {
    const elements = new Map();
    for (const section of ordinary.sections || []) {
      for (const element of section.elements || []) elements.set(element.key, element);
    }
    for (const frame of ordinary.lesson_frames || []) {
      const request = frame.passion && frame.passion.request;
      if (request) elements.set(request.key, request);
    }
    for (const frame of ordinary.special_mass_frames || []) {
      for (const part of frame.parts || []) elements.set(part.element.key, part.element);
    }
    return elements;
  }

  /** The divisions of the Order, and those that single Masses have of their own. */
  function ordinarySectionIndex(ordinary) {
    const sections = new Map((ordinary && ordinary.sections || []).map((one) => [one.key, one]));
    for (const frame of ordinary && ordinary.special_mass_frames || []) {
      for (const one of frame.sections || []) sections.set(one.key, one);
    }
    return sections;
  }

  function typedUnplacedSeat(event) {
    const seat = event && event.seat;
    return event && event.kind === 'proper' && seat &&
      seat.placement === 'unseated' && /^unplaced\//.test(seat.id || '') &&
      ['before-frame', 'after-frame'].indexOf(seat.region) >= 0 &&
      typeof seat.basis === 'string' && Boolean(seat.basis.trim());
  }

  function decorateUnplacedProper(section, event) {
    if (!typedUnplacedSeat(event)) return section;
    const region = event.seat.region;
    section.classList.add('proper-unplaced', 'proper-unplaced-' + region);
    section.dataset.unplacedRegion = region;
    section.dataset.unplacedBasis = event.seat.basis;
    const position = region === 'before-frame' ? 'before' : 'after';
    const note = el('p', 'composed-note proper-unplaced-note',
      'The Missal places this ' + position + ' the Order of Mass.');
    note.setAttribute('role', 'note');
    const heading = section.querySelector(':scope > .proper-name');
    if (heading) heading.after(note);
    else section.prepend(note);
    return section;
  }

  function properChoiceLabel(event) {
    // The part of the Mass, as the texts to choose from name it.
    const chosen = event.selection && event.selection.option;
    const options = (event.options || []).filter(function (option) { return !chosen || option.id === chosen; });
    const parts = [];
    (options.some(function (option) { return (option.events || []).length; }) ? options : event.options || [])
      .forEach(function (option) {
        (option.events || []).forEach(function (member) {
          const name = String(member.editionSlotLabel || member.name || '').split(' (')[0].trim();
          if (name && parts.indexOf(name) < 0) parts.push(name);
        });
      });
    return parts.length && parts.length < 4 ? parts.join(chosen ? ', ' : ' or ')
      : titleCase(String(event.group).replace(/[-_]+/g, ' '));
  }

  function riteOpeningLink(mass, form) {
    const opening = missalWitnessLinks(mass, form).find(link => link.rite_opening);
    if (!opening) return null;
    const link = el('a', 'missal-rite-source', 'Read the complete rite in the ' + bookLabel(opening.edition_label));
    pointTo(link, opening.url);
    link.title = plainNote(opening.locus);
    return link;
  }

  function riteReadingNote(mass, form, disposition) {
    const section = el('section', 'missal-frame-limitation candidate-limitation');
    // The Absolution and the occasional prayers belong to no day and are no Mass.
    const prayersOnly = ['requiem', 'votive', 'occasional-prayers'].includes(mass && mass.kind);
    section.appendChild(el('h2', null, disposition.applicability === 'none'
      ? (prayersOnly ? 'Prayers only' : 'Liturgy of the day') : 'Propers of this Mass'));
    const opening = riteOpeningLink(mass, form);
    if (opening) section.appendChild(opening);
    const basis = el('details', 'composed-note missal-frame-basis');
    basis.appendChild(el('summary', null, disposition.applicability === 'none'
      ? (prayersOnly ? 'About these prayers' : 'About this ceremony') : 'Why only the Propers appear here'));
    // The record's own reasons speak of the project; only its plain note is shown.
    const own = (mass && mass.forms || []).find(function (one) { return one.id === form && one.ordinary_frame; });
    const said = ((own || mass || {}).ordinary_frame || {}).public_note || plainNote(disposition.basis);
    if (!said) return section;
    basis.appendChild(el('p', null, said));
    section.appendChild(basis);
    return section;
  }

  /**
   * A `mixed` unit's citation expansion stands beside the Missal's own text
   * and is not a reconstruction of it; only a Scripture-only unit is. The two
   * are counted apart so the notice agrees with each unit's own claim.
   */
  function bibleUseCounts(row) {
    const beside = Math.min(row.mixed_occurrences || 0, row.scripture_occurrences || 0);
    return { reconstructions: (row.scripture_occurrences || 0) - beside, beside: beside };
  }

  /**
   * The recension caveat both entrances state, from the structure's public
   * `recension_coverage`, `stands_before`, and the Mass's `recension` stamp.
   * `editionName` maps a calendar id to its edition label.
   */
  function recensionContext(structure, mass, editionName) {
    const name = typeof editionName === 'function' ? editionName : function (id) { return id; };
    const boundaries = structure && Array.isArray(structure.stands_before)
      ? structure.stands_before.filter(function (id) {
        return typeof id === 'string' && id;
      }) : [];
    const candidate = structure && structure.recension_coverage;
    const coverage = candidate && typeof candidate === 'object' && !Array.isArray(candidate)
      ? candidate : null;
    const inheritance = coverage && coverage.inheritance &&
      typeof coverage.inheritance === 'object' ? coverage.inheritance : {};
    const stamp = mass && mass.recension && typeof mass.recension === 'object'
      ? mass.recension : null;
    if (!coverage && !stamp && !boundaries.length) return null;
    const sourceId = stamp && typeof stamp.text_from === 'string' && stamp.text_from
      ? stamp.text_from : null;
    const additional = stamp && Array.isArray(stamp.also) ? stamp.also.filter(function (row) {
      return row && typeof row === 'object' && typeof row.kind === 'string' && row.kind;
    }) : [];
    const coverageStatus = coverage && coverage.status || null;
    const inheritanceSource = inheritance.source_calendar || null;
    // The Mass itself says where its words come from; the list says what is still missing.
    const notice = mass ? sourceId &&
      'This Mass is given as in the ' + name(sourceId) + '. Its wording has not been fully compared with this missal.'
      : [coverageStatus === 'partial' && 'Not every Mass of this missal is listed yet.',
        inheritanceSource && 'Many are given as in the ' + name(inheritanceSource) +
          ', and their wording has not been fully compared with this missal.'].filter(Boolean).join(' ');
    return {
      notice: notice || null,
      textSource: sourceId ? name(sourceId) : null,
      departure: stamp && stamp.kind || null,
      departureAct: stamp && stamp.act || null,
      departureBasis: stamp && stamp.basis || null,
      additional: additional,
      boundaries: boundaries,
      boundaryLabel: boundaries.length ? boundaries.join('; ') : null,
      sourceId: sourceId
    };
  }

  function coverageWitnessMatches(owner, language, requested, translation) {
    const actual = translation.source_id || translation.source || '';
    if (requested === actual || requested === 'project-created' && !actual) return true;
    const entry = owner.coverage && (owner.coverage.languages || []).find(function (row) { return row.lang === language; });
    return Boolean(entry && (entry.witnesses || []).some(function (row) {
      return (row.id === requested || (row.aliases || []).indexOf(requested) >= 0) &&
        (row.id === actual || (row.aliases || []).indexOf(actual) >= 0);
    }));
  }

  function coverageWitnessIdentity(owner, language, translation) {
    const actual = translation.source_id || translation.source || '';
    const entry = owner.coverage && (owner.coverage.languages || []).find(function (row) { return row.lang === language; });
    const witness = entry && (entry.witnesses || []).find(function (row) {
      return row.id === actual || (row.aliases || []).indexOf(actual) >= 0;
    });
    return witness ? witness.id : actual || 'project-created';
  }

  /* ------------------------------------------------------------------------
   * ℣ and ℟
   *
   * The versicle and the response have their own marks, and a book with no
   * sort for them prints "V." and "R." instead. The artifacts hold what the
   * book prints, and they are the things that carry the hashes, so THE
   * SUBSTITUTION IS MADE HERE, at the moment of setting, and never in the
   * record. Nothing upstream is edited to suit a stylesheet.
   *
   * THE RULE IS DELIBERATELY NARROW, BECAUSE THE WIDE ONE IS WRONG. Every
   * single "V." in the 1861 Ordinary — all four of them — is the V of
   * "the B. V. M.", the Blessed Virgin Mary, and not one is a versicle;
   * "P. Com." is a Post Communion. A blanket replacement would have set all
   * four as ℣, produced something that reads correctly, and been wrong every
   * time. So a letter is a mark only where it OPENS A CLAUSE — at the start of
   * the text, or after sentence or clause punctuation — and never where the
   * token in front of it is itself a single letter and a point, which is what
   * an initial in a name looks like.
   *
   * "P." IS LEFT EXACTLY AS THE BOOK PRINTS IT, and that is not an oversight
   * either. It marks the priest and not the versicle, and the two part company:
   * at the server's Misereatur the 1861 book prints "R. May Almighty God be
   * merciful to thee … P. Amen.", where the priest's line IS the response.
   * Setting every "P." as ℣ would have made the respondent the versicler at
   * that place and at every other place like it. There is no glyph for "the
   * priest", so there is nothing here to substitute, and the book stands.
   * --------------------------------------------------------------------- */

  const VERSICLE_MARKS = { V: '℣', R: '℟' };
  const VERSICLE_NAMES = { V: 'Versicle.', R: 'Response.' };

  const VERSICLE_CANDIDATE = /([VR])(?:\/\.?|\.)(?=\s|$)|([℣℟])\.?(?=\s|$)/g;
  const PRINTED_ROLE_LETTERS = { '℣': 'V', '℟': 'R' };
  // Start of text; after sentence or clause punctuation; at the head of a line,
  // whatever ended the one above — liturgical verse is set a colon to the line
  // and most lines end in no punctuation at all; and just inside a bracket,
  // which is how the Exsultet prints the dialogue a deacon may omit.
  const OPENS_A_CLAUSE = /(^|[.;:,!?)\]"'’”—-]\s+|\n\s*|[([]\s*)$/;
  const AN_INITIAL_BEFORE = /(^|[\s(])[A-Za-z]\.\s+$/;

  /** One mark, named for a reader who cannot see it. */
  function versicleMark(letter, language) {
    const node = el('span', 'vr-mark');
    // ℣ and ℟ are announced as nothing at all by most screen readers, and as
    // "V" and "R" by the rest, so the word is given beside the glyph and the
    // glyph is taken away from the reading.
    const glyph = el('span', 'vr-glyph', VERSICLE_MARKS[letter]);
    glyph.setAttribute('aria-hidden', 'true');
    node.appendChild(glyph);
    const label = el('span', 'visually-hidden', language === 'es'
      ? (letter === 'V' ? 'Versículo.' : 'Respuesta.') : VERSICLE_NAMES[letter]);
    label.lang = language === 'es' ? 'es' : 'en';
    node.appendChild(label);
    return node;
  }

  /** Where the versicle and response marks fall in a whole text. */
  function versicleMarksIn(source) {
    const marks = [];
    let found;
    VERSICLE_CANDIDATE.lastIndex = 0;
    while ((found = VERSICLE_CANDIDATE.exec(source)) !== null) {
      const before = source.slice(0, found.index);
      if (!OPENS_A_CLAUSE.test(before) || AN_INITIAL_BEFORE.test(before)) continue;
      marks.push({ start: found.index, end: found.index + found[0].length,
        letter: found[1] || PRINTED_ROLE_LETTERS[found[2]] });
    }
    return marks;
  }

  /** One stretch [from, to); `lineStart` survives inline rubric splits. */
  function appendVersicled(target, source, from, to, marks, lineStart, language) {
    const opening = lineStart === undefined ? from : lineStart;
    let at = from;
    marks.forEach(function (mark) {
      if (mark.start < from || mark.end > to) return;
      if (mark.start > at) target.appendChild(document.createTextNode(source.slice(at, mark.start)));
      // The source explicitly opens another versicle or response here. Give
      // it a line of its own even when the artifact stores the exchange in
      // one paragraph. Hard wraps and P./R. speaker letters create no turns.
      if (source.slice(opening, mark.start).trim()) target.appendChild(el('br'));
      target.appendChild(versicleMark(mark.letter, language));
      at = mark.end;
    });
    if (at < to) target.appendChild(document.createTextNode(source.slice(at, to)));
  }

  /** A text with its versicle and response marks set, as a fragment. */
  function versicled(text, language) {
    const fragment = document.createDocumentFragment();
    const source = text === null || text === undefined ? '' : String(text);
    appendVersicled(fragment, source, 0, source.length, versicleMarksIn(source), 0, language);
    return fragment;
  }

  /* ------------------------------------------------------------------------
   * Who is speaking
   *
   * The 1861 book mixes two axes.
   * `P.` marks the PRIEST — a person. `R.` marks a RESPONSE — a position in a
   * dialogue, whoever makes it. They are not two values of one thing, and the
   * book prints them in one column as though they were:
   *
   *   priest   P. I confess to Almighty God, &c.
   *   server   R. May Almighty God be merciful to thee…
   *   server   R. I confess to Almighty God…
   *   priest   P. May Almighty God be merciful unto you…
   *
   * In the fourth row the priest's `P.` line IS the response to the server. So
   * setting every `P.` as ℣ would put "versicle" over a response — and in two
   * rubric elements `P.` is not a speaker mark at all but an abbreviation
   * inside running text ("is said the P. COMMUNION"). A printed R. names a
   * response; a printed P. must never be recast as a versicle.
   *
   * Where reviewed child rows exist their speaker and dialogue_role supply
   * each cue. Otherwise a marked element may hold a two-party dialogue inside one
   * element — "P. The Lord be with you. R. And with thy spirit." carries
   * `speaker: priest`, which names the first line only. Drop every mark and the
   * server's responses are printed as the priest's words. Only a leading P.
   * that repeats the declared priest is removed. Each existing marked change
   * starts its own line; source hard wraps create no additional turns.
   *
   * Nothing upstream is edited: the artifacts keep what the book prints.
   * --------------------------------------------------------------------- */

  const SPEAKER_WORDS = {
    priest: 'Priest', server: 'Server', all: 'All', bishop: 'Bishop',
    communicant: 'Communicant', 'deacon-or-priest': 'Deacon or priest',
    lector: 'Reader', deacon: 'Deacon', people: 'People'
  };
  const SPEAKER_CUES = {
    priest: 'P', server: 'S', all: 'All', bishop: 'B',
    communicant: 'C', 'deacon-or-priest': 'D/P', lector: 'L', deacon: 'D', people: 'People'
  };
  const DIALOGUE_ROLE_WORDS = { versicle: 'Versicle', response: 'Response' };
  const SPANISH_SPEAKERS = {
    priest: 'Sacerdote', server: 'Monaguillo', all: 'Todos', bishop: 'Obispo',
    communicant: 'Comulgante', 'deacon-or-priest': 'Diácono o sacerdote',
    lector: 'Lector', deacon: 'Diácono', people: 'Pueblo'
  };
  const SPANISH_CUES = Object.assign({}, SPEAKER_CUES, {server: 'M', all: 'Todos', bishop: 'O', people: 'Pueblo'});
  const SPANISH_ROLES = { versicle: 'Versículo', response: 'Respuesta' };
  const DIALOGUE_ROLE_CUES = { versicle: '℣', response: '℟' };
  const MARK_WORDS = { 'P.': 'Priest', 'R.': 'Response' };
  // Only where a mark can be a speaker at all. A rubric is printed matter about
  // the Mass, not words said in it, and it is where both false positives live.
  const SPOKEN_KINDS = { dialogue: true, prayer: true, form: true };
  const A_MARK = /(^|[.;:,!?)\]"'’”]\s+|\n\s*)(P\.|R(?:\/\.?|\.)|℟\.?)(?=\s|$)/g;

  function speakerTag(word, speaker, opening, language) {
    const tag = el(
      'span',
      'speaker-tag' + (speaker ? ' is-' + speaker : '') + (opening ? ' is-opening-cue' : '')
    );
    // The cue has its own language, independent of the quoted words.
    tag.lang = language === 'es' ? 'es' : 'en';
    if (language === 'es') word = SPANISH_SPEAKERS[speaker] || word;
    if (!opening) {
      tag.textContent = word;
      return tag;
    }

    // This cue comes only from the element's structured `speaker` field. It is
    // presentation furniture, not another word of the Ordinary; keep the full
    // identity for assistive technology and the compact role mark for sighted
    // readers. Interior P./R. marks remain untouched because they are held in
    // opaque prose and are not trustworthy turn boundaries.
    tag.setAttribute('data-presentation-only', 'speaker-cue');
    tag.appendChild(el('span', 'visually-hidden', word));
    const mark = el('span', 'cue-mark');
    mark.setAttribute('data-cue', (language === 'es' ? SPANISH_CUES : SPEAKER_CUES)[speaker] || word);
    mark.setAttribute('aria-hidden', 'true');
    tag.appendChild(mark);
    return tag;
  }

  /** One explicit turn cue, with one accessible label and no spoken glyph. */
  function structuredTurnCue(turn, language) {
    if (turn.action === true || turn.gloss === true) return null;
    const spanish = language === 'es';
    const speakerWord = (spanish ? SPANISH_SPEAKERS : SPEAKER_WORDS)[turn.speaker] || null;
    // A checked printed R./V. is evidence for its own typographic sign even
    // when the target edition's dialogue_role has not been classified. This
    // normalizes only a declared, matching source marker; it assigns no role
    // to a speaker, and never turns the priest's P. into a versicle.
    const printed = turnBody(turn).marker;
    const letter = printed && /^(?:V|R)(?:\/\.?|\.)$/.test(printed)
      ? printed.charAt(0) : PRINTED_ROLE_LETTERS[printed && printed.replace(/\.$/, '')] || null;
    const roles = spanish ? SPANISH_ROLES : DIALOGUE_ROLE_WORDS;
    const roleWord = roles[turn.dialogue_role] || (letter ? (letter === 'V' ? roles.versicle : roles.response) : null);
    const visible = DIALOGUE_ROLE_CUES[turn.dialogue_role] ||
      (letter ? VERSICLE_MARKS[letter] : null) ||
      (spanish ? SPANISH_CUES : SPEAKER_CUES)[turn.speaker] || null;
    if (!visible || (!speakerWord && !roleWord)) return null;

    // Dialogue role and speaker are independent axes. A priest may answer and
    // a server may initiate, so the explicit role chooses only the visible
    // ℣/℟ mark while the single accessible label retains both held facts.
    const fullLabel = roleWord && speakerWord
      ? roleWord + ' — ' + speakerWord
      : roleWord || speakerWord;
    const tag = el(
      'span',
      'speaker-tag is-opening-cue ordinary-turn-cue' +
        (turn.speaker ? ' is-' + turn.speaker : '')
    );
    tag.setAttribute('data-presentation-only', 'speaker-cue');
    tag.lang = spanish ? 'es' : 'en';
    tag.appendChild(el('span', 'visually-hidden', fullLabel));
    const mark = el('span', 'cue-mark');
    mark.setAttribute('data-cue', visible);
    if (DIALOGUE_ROLE_CUES[turn.dialogue_role] || letter) {
      mark.setAttribute('data-dialogue-mark', 'true');
    }
    mark.setAttribute('aria-hidden', 'true');
    tag.appendChild(mark);
    return tag;
  }

  /**
   * A turn's spoken matter, apart from the book's own printed head letter.
   *
   * `printed_marker` is a reviewed inventory declaration, validated by the
   * generator: the row is exactly that marker, one space, then spoken text. The
   * structured cue already says who speaks or which side of the dialogue this
   * is, so the printed letter would be a second visible cue on one turn. It is
   * kept on the row as data, never re-read as a speaker or a role, and if the
   * declaration does not fit the text the row is shown exactly as printed.
   */
  function turnBody(turn) {
    const text = String(turn.text === null || turn.text === undefined ? '' : turn.text);
    const marker = typeof turn.printed_marker === 'string' ? turn.printed_marker : '';
    if (!marker || !text.startsWith(marker + ' ') || text.length <= marker.length + 1) {
      return { marker: null, body: text };
    }
    return { marker: marker, body: text.slice(marker.length + 1) };
  }

  /** Exact source-owned turns inside one Ordinary element and semantic event. */
  function structuredTurns(held, locus) {
    const body = el('div', 'composed ordinary-dialogue');
    body.lang = held.lang;
    if (locus) body.appendChild(el('span', 'ordinary-locus', locus));

    for (const turn of held.turns) {
      const action = turn.action === true;
      const gloss = turn.gloss === true;
      const row = el('p', 'ordinary-turn' + (action ? ' is-action' : '') + (gloss ? ' is-gloss' : ''));
      if (gloss) {
        row.setAttribute('data-gloss', 'true');
        row.setAttribute('role', 'note');
        row.setAttribute('aria-label', held.lang === 'es' ? 'Traducción de la fuente' : 'Source translation');
      }
      if (turn.speaker) row.setAttribute('data-speaker', turn.speaker);
      if (turn.dialogue_role) {
        row.setAttribute('data-dialogue-role', turn.dialogue_role);
      }
      if (action) row.setAttribute('data-action', 'true');

      // One visible cue per turn. Only where the structured cue is set does the
      // printed letter step aside; a turn with no structured cue keeps it.
      const cue = structuredTurnCue(turn, held.lang);
      const spokenPart = cue ? turnBody(turn) : { marker: null, body: turn.text };
      if (cue) row.appendChild(cue);
      if (spokenPart.marker) row.setAttribute('data-printed-marker', spokenPart.marker);
      const text = el('span', 'ordinary-turn-text', spokenPart.body);
      text.lang = held.lang;
      row.appendChild(text);
      body.appendChild(row);
    }
    return body;
  }

  /**
   * One element's words, with every change of speaker made plain.
   *
   * Returns a fragment. The element's own speaker opens it; a mark inside the
   * text opens each further turn.
   */
  function spoken(element, text, language) {
    const source = String(text === null || text === undefined ? '' : text);
    if (!SPOKEN_KINDS[element.kind]) return document.createTextNode(source);

    const fragment = document.createDocumentFragment();
    // `all` is frequently attached to a composite element whose first turn is
    // the priest (for example the postconciliar Greeting). Without structured
    // turns it is not an honest opening cue, so do not present it as one. And
    // because nothing then announces the opening speaker, a leading P./R. is
    // not furniture there: it is the only attribution the first line has, and
    // it is kept like an interior mark (the Preface dialogue, the Pax).
    const opening = element.speaker !== 'all'
      ? SPEAKER_WORDS[element.speaker] || null
      : null;
    if (opening) {
      fragment.appendChild(speakerTag(opening, element.speaker, true, language));
    }

    // Explicit V./R. marks already name their dialogue roles. Use the same
    // setting as a Proper; a hard wrap or an unmarked speaker creates no turn.
    if (versicleMarksIn(source).some(function (mark) { return mark.letter === 'V'; })) {
      fragment.appendChild(versicled(source, language));
      return fragment;
    }

    let at = 0;
    let found;
    let first = true;
    let droppedLast = false;
    A_MARK.lastIndex = 0;
    while ((found = A_MARK.exec(source)) !== null) {
      const response = /^[R℟]/.test(found[2]);
      const word = MARK_WORDS[response ? 'R.' : 'P.'];
      const start = found.index + found[1].length;
      if (AN_INITIAL_BEFORE.test(source.slice(0, start))) continue;
      // A priest's leading letter may repeat the declared speaker. A response
      // mark retains its independent role even when the speaker is known.
      const leading = first && source.slice(0, start).trim() === '';
      first = false;
      if (leading && opening && found[2] === 'P.') {
        at = start + found[2].length;
        droppedLast = true;
        continue;
      }
      // The source's R. explicitly names a response; P. names only the
      // priest. Keep those independent axes and the existing marked boundary.
      if (start > at) {
        fragment.appendChild(document.createTextNode(source.slice(at, start)));
      }
      if (source.slice(0, start).trim()) fragment.appendChild(el('br'));
      fragment.appendChild(response
        ? versicleMark('R', language) : speakerTag(word, 'priest', false, language));
      at = start + found[2].length;
      droppedLast = false;
    }
    // The space after a DROPPED mark was that mark's own spacing, and left in
    // place it opened the turn with a double space. The space after a KEPT
    // word label separates the label from the words, exactly as it does for
    // every interior turn above; stripping it here glued the last label to its
    // text in copied and announced text ("ResponseEt cum spiritu tuo.").
    const rest = source.slice(at);
    const tail = droppedLast ? rest.replace(/^[ \t]+/, '') : rest;
    if (tail) fragment.appendChild(document.createTextNode(tail));
    return fragment;
  }

  /** The Ordinary's words, shared by the browser and terminal readers. */
  function ordinaryText(element, held, locus) {
    if (Array.isArray(held.turns) && held.turns.length) return structuredTurns(held, locus);
    const body = el('p', element.kind === 'heading' ? 'ordinary-head' : 'composed');
    if (locus) body.appendChild(el('span', 'ordinary-locus', locus));
    body.appendChild(spoken(element, held.text, held.lang));
    body.lang = held.lang;
    return body;
  }

  /* ------------------------------------------------------------------------
   * Checked internal structure (C2 gap G14)
   *
   * `text_structure` is the generator's projection of a body's checked
   * stanza boundaries and typed inline actions, as offsets into the exact
   * published string (`guidance/web-data.md`). The words are never edited to
   * carry it: a stanza is a group of the text's own characters, and a rubric
   * printed inside a prayer -- the Pentecost genuflection -- is set as a rubric
   * span, not spoken text. A structure that does not fit its text is ignored
   * whole rather than half applied.
   * --------------------------------------------------------------------- */

  function usableStructure(text, structure) {
    if (!structure || typeof structure !== 'object') return null;
    const length = text.length;
    const stanzas = Array.isArray(structure.stanzas) ? structure.stanzas : [];
    const actions = Array.isArray(structure.actions) ? structure.actions : [];
    const ordered = stanzas.every(function (offset, index) {
      return Number.isInteger(offset) && offset >= 0 && offset < length &&
        (index === 0 ? offset === 0 : offset > stanzas[index - 1]);
    });
    let last = -1;
    const spans = actions.every(function (action) {
      const fits = action && action.kind === 'rubric' && Number.isInteger(action.start) &&
        Number.isInteger(action.end) && action.start > last && action.end > action.start &&
        action.end <= length;
      if (fits) last = action.end - 1;
      return fits;
    });
    if (!ordered || !spans || (!stanzas.length && !actions.length)) return null;
    return { stanzas: stanzas, actions: actions };
  }

  /** One rubric printed inside the text, set as a rubric and named once. */
  function inlineRubric(source, action, marks) {
    const node = el('span', 'inline-rubric');
    node.setAttribute('data-inline-action', action.kind);
    // Assistive technology is told what the italic and the red say; the
    // label is English interface text inside a paragraph of the text's own
    // language, so it carries its own `lang`. A mark that says who speaks, or
    // counts the singers, speaks for itself: only a lone V. or R. is a cipher.
    const words = source.slice(action.start, action.end).trim();
    const reply = /^(Omnes |All )?([RV])\.$/.exec(words);
    const marked = reply && marks.some(function (one) { return one.start >= action.start && one.end <= action.end; });
    const cue = marked || /^(?:\d+\.?|[IVX]+|\d+ (?:et|and) \d+|\p{Lu}\p{L}+:)$/u.test(words);
    if (!cue) {
      const label = el('span', 'visually-hidden', reply
        ? (reply[2] === 'R' ? 'Response' : 'Versicle') + (reply[1] ? ', all: ' : ': ') : 'Rubric: ');
      label.lang = 'en';
      node.appendChild(label);
    }
    if (reply && !marked) {
      const printed = el('span', null, words);
      printed.setAttribute('aria-hidden', 'true');
      node.appendChild(printed);
      return node;
    }
    appendVersicled(node, source, action.start, action.end, marks);
    return node;
  }

  /**
   * The words a prayer has on its day in place of what the book prints there:
   * the saint's name for N., or one of two readings. `scripts/_said_words.py`
   * marks them. A row with `commemorated` waits until the page knows whether
   * the Mass is said or commemorated.
   */
  function saidRows(side, held) {
    return (side && side.said_words || []).filter(function (row) {
      return row.commemorated === undefined || held && held.commemorated;
    }).map(function (row) {
      return {kind: 'said', start: row.start, end: row.end,
        text: row.commemorated === undefined ? row.said : row.commemorated};
    });
  }

  function saidWords(source, row) {
    if (!/^N(?!\p{L})/u.test(source.slice(row.start, row.end))) return document.createTextNode(row.text);
    const node = el('span', 'supplied-name', row.text);
    node.title = SPANISH ? 'El libro imprime N.' : 'The book prints N.';
    return node;
  }

  /** Append [from, to) of the text, with its rubric spans, to `target`. */
  function appendStructured(target, source, from, to, actions, marks) {
    let at = from;
    actions.forEach(function (action) {
      if (action.start < from || action.end > to) return;
      appendVersicled(target, source, at, action.start, marks, from);
      target.appendChild(action.kind === 'said' ? saidWords(source, action) : inlineRubric(source, action, marks));
      at = action.end;
    });
    appendVersicled(target, source, at, to, marks, from);
  }

  /** A text held in short lines is verse, and its lines and blank lines are the poem's own. */
  function isVerse(source) {
    const lines = source.split('\n').filter(function (line) { return line.trim(); });
    return lines.length > 3 && lines.every(function (line) { return line.length <= 64; }) &&
      source.length / lines.length <= 48;
  }

  function blankLineStarts(source) {
    const starts = [0];
    source.replace(/\n[ \t]*\n\s*(?=\S)/g, function (gap, at) { starts.push(at + gap.length); return gap; });
    return starts.length > 1 ? starts : null;
  }

  /**
   * The composed element for a body: a paragraph, or, where checked stanza
   * boundaries are recorded, a group whose stanzas are paragraphs of their
   * own. Either way the element carries the `composed` class, the language,
   * and the label as its first child, so every consumer reads one shape.
   * `said` are the rows of `saidRows`, offsets into this same text.
   */
  function composedBody(text, structure, label, said) {
    const source = String(text);
    const usable = usableStructure(source, structure);
    const marks = versicleMarksIn(source);
    const verse = isVerse(source);
    const stanzas = usable && usable.stanzas.length > 1 ? usable.stanzas : verse ? blankLineStarts(source) : null;
    const node = el(stanzas ? 'div' : 'p', 'composed' + (stanzas ? ' composed-stanzas' : '') + (verse ? ' composed-verse' : ''));
    if (label) node.appendChild(label);
    const actions = (usable ? usable.actions : []).concat(said || []).sort(function (a, b) { return a.start - b.start; });
    if (!stanzas) {
      appendStructured(node, source, 0, source.length, actions, marks);
      return node;
    }
    node.setAttribute('data-stanzas', String(stanzas.length));
    stanzas.forEach(function (start, index) {
      const end = index + 1 < stanzas.length ? stanzas[index + 1] : source.length;
      const stanza = el('p', 'stanza');
      appendStructured(stanza, source, start, end, actions, marks);
      // A boundary sits after whitespace; that whitespace is the gap the
      // stanza break already shows.
      const tail = stanza.lastChild;
      if (tail && tail.nodeType === 3) tail.nodeValue = tail.nodeValue.replace(/\s+$/, '');
      node.appendChild(stanza);
    });
    return node;
  }

  /* ------------------------------------------------------------------------
   * Copying from the reader
   *
   * What a reader copies is the text they see: the ℣ and ℟ glyphs, the words,
   * a rubric printed in the text, and a stanza or paragraph break where one is
   * shown. Not the labels written for assistive technology ("Verse 7.",
   * "Versicle."), and not the reader's apparatus lines about the text. The
   * browser's own serialisation gets both wrong -- the glyph sits in an
   * unselectable cue and the hidden words sit in selectable spans -- so the
   * plain-text flavour is written here from the selection itself.
   * --------------------------------------------------------------------- */

  const COPY_SKIP = '.visually-hidden, .verse-num, .composed-label, .unit-claim, ' +
    '.citation-numbering, [data-copy="skip"], button, select, input, textarea, ' +
    'script, style, template, svg';
  const PARAGRAPH_BLOCKS = new Set(['P', 'BLOCKQUOTE']);
  // The Ordinary's dialogue rows set their cue in generated content and copy
  // their accessible speaker label in its place; that is the Ordinary
  // renderer's own contract, so a selection reaching one is left to the
  // browser rather than serialised by these rules.
  const COPY_DEFERS = '.ordinary-dialogue, .ordinary-turn, .speaker-tag, .cue-mark';

  const DEFER = {};

  function copyText(range) {
    let text = '';
    function newlines(count) {
      if (!text) return;
      const trailing = /\n*$/.exec(text)[0].length;
      if (trailing < count) text = text.replace(/ +$/, '') + '\n'.repeat(count - trailing);
    }
    function walk(node) {
      if (!range.intersectsNode(node)) return;
      if (node.nodeType === 3) {
        let value = node.nodeValue;
        if (node === range.endContainer) value = value.slice(0, range.endOffset);
        if (node === range.startContainer) value = value.slice(range.startOffset);
        const verse = node.parentElement && node.parentElement.closest('.composed-verse');
        value = verse ? value.replace(/[ \t]*\n\s*/g, '\n').replace(/[ \t]+/g, ' ') : value.replace(/\s+/g, ' ');
        if (!text || /\s$/.test(text)) value = value.replace(/^ /, '');
        text += value;
        return;
      }
      if (node.nodeType !== 1) return;
      if (node.matches(COPY_DEFERS) && !node.hasAttribute('data-source-local-cue')) throw DEFER;
      if (node.matches(COPY_SKIP) || node.hidden) return;
      const style = getComputedStyle(node);
      if (style.display === 'none' || style.visibility === 'hidden') return;
      const parentStyle = node.parentElement ? getComputedStyle(node.parentElement) : null;
      const block = !/^inline/.test(style.display) || node.tagName === 'BR';
      const lines = PARAGRAPH_BLOCKS.has(node.tagName) ? 2 : 1;
      if (block) newlines(lines);
      else if (parentStyle && /flex|grid/.test(parentStyle.display) && text && !/\s$/.test(text)) {
        // Flex items -- a heading's name beside its reference -- are laid
        // out apart, so they are copied apart.
        text += ' ';
      }
      if (node.tagName === 'BR') return;
      node.childNodes.forEach(walk);
      if (block) newlines(lines);
    }
    try {
      const anchor = range.commonAncestorContainer;
      const element = anchor.nodeType === 1 ? anchor : anchor.parentElement;
      if (element && element.closest(COPY_DEFERS)) return null;
      walk(anchor);
    } catch (error) {
      if (error === DEFER) return null;
      throw error;
    }
    return text.replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
  }

  function onReaderCopy(event) {
    const selection = document.getSelection && document.getSelection();
    if (!selection || selection.isCollapsed || !selection.rangeCount || !event.clipboardData) return;
    const range = selection.getRangeAt(0);
    const anchor = range.commonAncestorContainer;
    const element = anchor.nodeType === 1 ? anchor : anchor.parentElement;
    const inside = element && element.closest('.reader-document');
    const around = element && element.querySelector && element.querySelector('.reader-document');
    if (!inside && !around) return;
    const text = copyText(range);
    if (!text) return;
    event.clipboardData.setData('text/plain', text);
    event.preventDefault();
  }

  if (typeof document !== 'undefined' && document.addEventListener) {
    document.addEventListener('copy', onReaderCopy);
  }

  /**
   * The composed text to show, and what to say about it.
   *
   * A proper with no translation in the chosen language is the ordinary case,
   * not an error — but it must not silently fall back to Latin and let the
   * reader believe they are looking at the English they asked for. The absence
   * is stated where the text would have been.
   */
  function properBodyUnavailable(proper) {
    const status = proper && proper.text_status;
    return Boolean(status && status.state === 'unavailable' &&
      status.scope === 'proper-body');
  }

  function orationFor(proper, wanted, witness) {
    const asked = wanted || SOURCE_LANGUAGE;
    if (asked === SOURCE_LANGUAGE) {
      if (proper.latin && proper.latin.withheld) {
        return {
          text: null, lang: SOURCE_LANGUAGE, missing: true, wanted: asked,
          source: null, availability: 'unavailable', reason: 'latin-withheld',
          unavailableState: ['rights-restricted', 'unavailable'].includes(proper.latin.state)
            ? proper.latin.state : 'unavailable',
          held: false
        };
      }
      if (properBodyUnavailable(proper)) {
        return {
          text: null, lang: SOURCE_LANGUAGE, missing: true, wanted: asked,
          source: null, availability: 'unavailable', reason: 'latin-unavailable',
          unavailableState: 'unavailable', held: false
        };
      }
      return {
        text: proper.text, lang: SOURCE_LANGUAGE, missing: false, source: null,
        structure: proper.text_structure || null, side: proper
      };
    }
    const rawCandidates = (proper.translations || []).filter((translation) => {
      return translation && translation.lang === asked && translation.text;
    });
    const grouped = new Map();
    const conflicts = new Set();
    rawCandidates.forEach(function (translation) {
      const id = coverageWitnessIdentity(proper, asked, translation);
      if (grouped.has(id) && grouped.get(id).text !== translation.text) conflicts.add(id);
      else grouped.set(id, translation);
    });
    const candidates = Array.from(grouped.values());
    if (candidates.some(function (translation) {
      return conflicts.has(coverageWitnessIdentity(proper, asked, translation)) &&
        (!witness || coverageWitnessMatches(proper, asked, witness, translation));
    })) return {
      text: null, lang: asked, missing: true, wanted: asked, source: null,
      availability: 'unavailable', reason: 'conflicting-witness', held: false
    };
    const found = witness
      ? candidates.find((translation) => {
          return coverageWitnessMatches(proper, asked, witness, translation);
        })
      : (candidates.length === 1 ? candidates[0] : null);
    if (found) {
      return {
        text: found.text,
        structure: found.text_structure || null,
        side: found,
        lang: asked,
        missing: false,
        source: found.source_id || found.source || null,
        sourceLabel: found.source_label || null,
        caution: found.caution || null,
        publicLabel: found.public_label || null,
        publicNote: found.public_note || null,
        wordingNote: found.wording_note || null,
        rights: found.rights || null,
        notice: found.notice || null
      };
    }
    if (!witness && candidates.length > 1) {
      return {
        text: null, lang: asked, missing: true, wanted: asked,
        source: null, availability: 'choice-required',
        reason: 'translation-choice-required', held: false
      };
    }
    const unavailable = (proper.unavailable_translations || []).concat(
      proper.untranslated || []
    ).find((translation) => {
      return translation && translation.lang === asked &&
        !(proper.source === 'scripture' && translation.target &&
          translation.target.extent === 'body' && !languageBodyTargetMatches(proper, translation));
    });
    if (unavailable && !(proper.translations || []).some((translation) => {
      return translation && translation.lang === asked && translation.text;
    })) {
      const state = unavailable.state || 'unavailable';
      const latinUnavailable = properBodyUnavailable(proper) && !proper.text;
      const blocksFallback = Boolean(witness) || state === 'rights-restricted' || latinUnavailable;
      return {
        text: blocksFallback ? null : (proper.text || null),
        lang: blocksFallback ? asked : SOURCE_LANGUAGE,
        missing: true,
        wanted: asked,
        source: null,
        availability: 'unavailable',
        reason: state === 'rights-restricted'
          ? state : (latinUnavailable ? 'text-unavailable' : state),
        unavailableState: state,
        held: false,
        extent: unavailable.target && unavailable.target.extent || null
      };
    }
    if (witness) return {
      text: null, lang: asked, missing: true, wanted: asked,
      source: null, availability: 'unavailable',
      reason: 'absent-in-witness', held: false
    };
    if (properBodyUnavailable(proper) && !proper.text) {
      return {
        text: null, lang: asked, missing: true, wanted: asked,
        source: null, availability: 'unavailable', reason: 'text-unavailable',
        unavailableState: 'unavailable', held: false
      };
    }
    return {
      text: proper.text,
      lang: SOURCE_LANGUAGE,
      missing: true,
      wanted: asked,
      source: null
    };
  }

  /* ------------------------------------------------------------------------
   * Claim-local truth
   *
   * Each displayed unit says locally what it is. The typed reasons are the
   * unit coverage record's own `availability` values, which are the vision's
   * five distinct absences; the page never parses prose to recover them, and a
   * unit without a coverage record falls back to the same public dispositions
   * `_missal_coverage.absence` derives that value from.
   * --------------------------------------------------------------------- */

  const ABSENCES = Object.freeze(['inapplicable', 'absent-in-witness', 'not-sourced', 'not-publishable', 'unresolved']);

  /** What is true of a text that is not here, in one sentence for its reader. */
  function absenceSentence(lang, availability, spanish) {
    const latin = lang === SOURCE_LANGUAGE;
    if (spanish) return {
      'inapplicable': 'Este texto no corresponde a esta Misa.',
      'absent-in-witness': 'El libro elegido no trae este texto en ' + (latin ? 'latín.' : 'español.'),
      'not-publishable': 'El texto en ' + (latin ? 'latín' : 'español') + ' no puede publicarse aquí.'
    }[availability] || (latin ? 'El latín todavía no se da aquí.' : 'Todavía no está traducido aquí.');
    return {
      'inapplicable': 'This text is not part of this Mass.',
      'absent-in-witness': 'The chosen book does not have this text in ' + languageName(lang) + '.',
      'not-publishable': 'The ' + languageName(lang) + ' text may not be published here.'
    }[availability] || (latin ? 'The Latin is not given here yet.' : 'Not translated here yet.');
  }

  function unitCoverageOf(owner) {
    const unit = owner && owner.coverage;
    validateBodyLanguages(unit);
    return unit && unit.schema === 'triptych-missal-unit-coverage/v1' ? unit : null;
  }

  function typedAvailability(owner, lang) {
    const unit = unitCoverageOf(owner);
    const entry = unit && (unit.languages || []).find(function (row) { return row.lang === lang; });
    if (entry && ABSENCES.indexOf(entry.availability) >= 0) {
      return entry.availability;
    }
    if (lang === SOURCE_LANGUAGE) {
      return owner && owner.latin && owner.latin.state === 'rights-restricted'
        ? 'not-publishable' : 'unresolved';
    }
    const rows = [].concat(owner && owner.unavailable_translations || [],
      owner && owner.untranslated || []).filter(function (row) {
      return row && row.lang === lang;
    });
    if (rows.some(function (row) { return row.state === 'rights-restricted'; })) return 'not-publishable';
    return rows.length ? 'unresolved' : 'not-sourced';
  }

  /** One absent language of a unit: its typed reason, and the sentence for the page. */
  function absenceClause(owner, lang, spanish) {
    const availability = typedAvailability(owner, lang);
    const older = !spanish && lang === SOURCE_LANGUAGE && availability === 'unresolved' &&
      (owner.historical_sources || []).some(witness => witness.text);
    return {
      lang: lang,
      availability: availability,
      text: older ? 'The Missal’s own Latin is not given here yet; an older printing stands in its place.'
        : absenceSentence(lang, availability, spanish)
    };
  }

  /**
   * Whether the citation passages of this owner are Bible reconstructions.
   *
   * A citation is expanded from the selected Bible, which does not establish
   * the Missal's own wording (incipit, part-verse, adaptation, ending). The unit
   * coverage record says so as `bible-reconstruction`, on the unit itself or on
   * its `scripture_component`; only a unit with no record falls back to the
   * expansion itself.
   */
  function isBibleReconstruction(owner, fallbackOwner) {
    const unit = unitCoverageOf(owner) || unitCoverageOf(fallbackOwner);
    if (!unit) return true;
    if (unit.scripture_component) {
      return unit.scripture_component.relationship === 'bible-reconstruction';
    }
    return unit.component === 'scripture' && (unit.languages || []).some(function (row) {
      return row.relationship === 'bible-reconstruction';
    });
  }

  function reconstructionMarker(spanish) {
    const node = el('p', 'unit-claim', spanish
      ? 'Texto bíblico para el estudio · Puede diferir del Misal y del Leccionario.'
      : 'Set from the Bible · the Missal’s own wording may differ');
    if (spanish) node.lang = 'es';
    node.setAttribute('data-unit-claim', 'bible-reconstruction');
    return node;
  }

  /**
   * The claim for citation passages set beneath the Missal's own text.
   *
   * A `mixed` unit prints the Missal's wording above and expands its citations
   * below. Those passages are then not a reconstruction standing in for the
   * Missal's words, which are shown; they are the cited text in the selected
   * Bible edition, and that is what the line says (C2 G9 follow-up).
   */
  function bibleTextMarker(bible, spanish) {
    const edition = bible && (bible.label || bible.id);
    const node = el('p', 'unit-claim', (spanish ? 'Texto de la Biblia' : 'Bible text') +
      (edition ? ' · ' + edition : '') + (spanish ? ' · Pasaje citado por el Misal.' : ' · not the Missal’s wording'));
    if (spanish) node.lang = 'es';
    node.setAttribute('data-unit-claim', 'bible-text');
    return node;
  }

  /** The Bibles a claim is about, by their own names, for the page's one note. */
  function nameClaimedBibles(claim, bible, companion) {
    const names = [companion && companion.bible, bible].filter(Boolean)
      .map(function (one) { return String(one.label || one.id || '').trim(); }).filter(Boolean)
      .filter(function (name, index, all) { return all.indexOf(name) === index; });
    if (claim && names.length) claim.setAttribute('data-unit-bible', names.join('|'));
    return claim;
  }

  /** Which claim a unit's citation passages carry, given what was shown above. */
  function citationClaim(owner, fallbackOwner, source, missalTextShown, bible, language) {
    if (!isBibleReconstruction(owner, fallbackOwner)) return null;
    return source === 'mixed' && missalTextShown
      ? bibleTextMarker(bible, language === 'es') : reconstructionMarker(language === 'es');
  }

  /**
   * One owner's composed words and the claim-local account of what is absent.
   *
   * A requested translation that is missing never suppresses the held original:
   * the Latin stays visible, labelled as Latin, beside the exact typed absence of
   * the translation. No other witness of the translation is borrowed.
   */
  /** A readable petition, with its immutable historical ending in apparatus. */
  function renderExecutionSource(container, held) {
    const selected = held.executionSource;
    const source = selected.source;
    const range = source.ranges[0];
    const body = composedBody(source.source_text.slice(range.start, range.end), null,
      composedLabel('English prayer without the ending its book prints'));
    body.lang = 'en';
    body.setAttribute('data-execution-petition', source.record_sha256);
    container.appendChild(body);
    const apparatus = el('details', 'text-note execution-source-apparatus');
    apparatus.setAttribute('data-copy', 'skip');
    const book = held.structure && (held.structure.translations || []).find(function (one) {
      return one.source_id === source.source_id && one.lang === 'en';
    });
    apparatus.setAttribute('data-translation-book', book && book.public_label || source.source_label.split(/,| \(/)[0]);
    apparatus.setAttribute('data-translation-rights', 'public-domain');
    apparatus.appendChild(el('summary', null, 'The prayer as its book prints it'));
    const cue = source.ranges[2];
    apparatus.appendChild(el('p', 'composed-note', source.source_text));
    apparatus.appendChild(el('p', 'composed-note historical-ending-cue',
      'Ending in the book: ' + source.source_text.slice(cue.start, cue.end) +
      ' It is not said here, because the two prayers are said under one ending.'));
    const whole = held.structure && (held.structure.translations || []).some(function (one) {
      return one.lang === 'en' && one.source_id !== source.source_id;
    });
    apparatus.appendChild(el('p', 'composed-note', source.source_label +
      '. An older translation, not approved for liturgical use.' +
      (whole ? '' : ' No translation of the whole prayer is held for this Missal.')));
    if (selected.state === 'unresolved') {
      const note = el('p', 'composed-note unit-absence execution-source-unresolved',
        selected.unresolved.map(function (reason) {
          return {'companion-English-conclusion-unbound': 'The book gives no English for the ending of the second prayer.',
            'source-name-placeholder-unbound': 'The book prints N. where the name is said.',
            'companion-English-unavailable-in-selected-witness': 'The chosen translation has no English of the second prayer.',
            'later-shared-conclusion-unbound': 'The English of the later shared ending is not held.'}[reason] || reason;
        }).join(' '));
      note.dataset.unitAbsence = 'unresolved:oration-execution';
      apparatus.appendChild(note);
    }
    container.appendChild(apparatus);
    return {text: null, lang: 'en', shown: true, missing: false, source: source.source_id,
      sourceLabel: source.source_label, rights: 'public-domain', executionScoped: true};
  }

  /** Witness offers from selected, applied execution contexts, separate from body coverage. */
  function executionWitnesses(result, ordinaryChoices, language) {
    const choices = ordinaryChoices.slice();
    if (language !== 'en') return choices;
    const counts = new Map();
    const seen = new Set();
    function visit(event) {
      if (event.kind === 'proper-choice') {
        (event.options || []).filter(function (option) {
          return event.selection.state === 'selected' && option.id === event.selection.option;
        }).forEach(function (option) { (option.events || []).forEach(visit); });
      }
      if (event.executionSource && !seen.has(event.id)) {
        seen.add(event.id);
        const source = event.executionSource.source;
        if (!counts.has(source.source_id)) counts.set(source.source_id, {source: source, count: 0});
        counts.get(source.source_id).count++;
      }
      (event.orationGroups || []).forEach(function (group) { (group.members || []).forEach(visit); });
    }
    (result && result.events || []).forEach(visit);
    counts.forEach(function (row, id) {
      const existing = choices.find(function (choice) { return choice.id === id || (choice.aliases || []).indexOf(id) >= 0; });
      const label = row.count + ' execution-scoped source petitions';
      if (existing) existing.label += ' · ' + label;
      else choices.push({id: id, aliases: row.source.source_aliases, label: row.source.source_label + ' · ' + label,
        execution_sources: row.count, whole_body_translations_added: 0});
    });
    return choices;
  }

  /** Whether the words already have the name that this relation leaves unbound. */
  function namedOtherwise(owner, execution) {
    return execution.state !== 'name-bound' && (owner.translations || []).some(function (side) {
      return side.text === execution.relation.template.text && saidRows(side).length > 0;
    });
  }

  function renderNameExecution(container, held) {
    const selected = held.nameExecution, relation = selected.relation;
    const source = relation.template, controller = relation.name_controller;
    const bound = selected.state === 'name-bound';
    const name = controller.text.slice(controller.name_span.start, controller.name_span.end);
    // Only the two attested source intervals participate. Every outside source
    // character, including commas, titles, can not and the actual cue, survives.
    const text = bound ? source.text.slice(0, source.placeholder.start) + name + source.text.slice(source.placeholder.end) : source.text;
    const body = composedBody(text, null, composedLabel(bound
      ? 'Derived reading · historical prayer and attested name'
      : 'Historical Common template · name remains unbound'));
    body.lang = 'en';body.dataset.nameExecutionState = selected.state;
    container.appendChild(body);
    const apparatus = el('details', 'text-note name-execution-apparatus');
    apparatus.setAttribute('data-copy', 'skip');
    const book = held.structure && (held.structure.translations || []).find(function (one) {
      return one.source_id === relation.source_id && one.lang === 'en';
    });
    apparatus.setAttribute('data-translation-book', book && book.public_label || relation.source_label.split(/,| \(/)[0]);
    apparatus.setAttribute('data-translation-rights', 'public-domain');
    apparatus.appendChild(el('summary', null, 'The prayer as its book prints it'));
    apparatus.appendChild(el('p', 'composed-note',
      (bound ? 'This name binding is a separately reviewed execution inference for this occurrence. ' : 'This name relation is limited to ' + relation.accepted_date + ' and its stated Mass conditions; it is not applied here. ') + 'The historical prayer itself prints N.; no historically printed named English prayer is claimed.'));
    if (relation.canonical_latin_sha256 !== relation.named_normative_latin_sha256) apparatus.appendChild(el('p', 'composed-note',
      'The canonical Latin remains its Common template with N. The separately reviewed named Latin controller is distinct.'));
    apparatus.appendChild(el('p', 'composed-note', 'Historical source: ' + relation.source_label));
    const full = el('div', 'name-execution-sources');
    full.appendChild(el('p', 'composed-note', 'Historical template and literal name source'));
    if (bound) full.appendChild(el('p', 'composed-note historical-name-template', source.text));
    full.appendChild(el('p', 'composed-note historical-name-controller', controller.text));
    apparatus.appendChild(full);
    apparatus.appendChild(el('p', 'composed-note',
      'The literal English ending is retained: ' + relation.conclusion.literal_english_cue + ' No conclusion tail or response is supplied.'));
    container.appendChild(apparatus);
    if (!bound) {
      const note = el('p', 'composed-note unit-absence name-execution-hold', 'Name execution remains unresolved: ' + selected.unresolved.map(function (reason) { return {'exact-dated-occurrence-not-adopted': 'this date has no adopted name relation', 'accepted-Mass-of-Office-use-unbound': 'the Mass-of-Office use is unbound', 'exact-own-Mass-of-Office-not-selected': 'the exact own Mass is not selected', 'unexpected-use-context-for-own-Mass-of-Office': 'a foreign or unsupported use context was supplied for the own Mass', 'accepted-ordinary-commemoration-not-applied': 'this ordinary commemoration is not applied', 'explicit-Mass-form-and-conventual-context-unbound': 'the Mass form and conventual status are not established', 'source-backed-Mass-use-context-differs': 'the supplied Mass context differs from the source conditions', 'ordinary-commemoration-not-applicable-in-nonconventual-sung-Mass': 'an ordinary commemoration is not applicable in a non-conventual sung Mass', 'later-shared-conclusion-unbound': 'the later shared conclusion is unbound'}[reason] || reason; }).join('; ') + '.');
      note.dataset.unitAbsence = 'unresolved:finite-name-execution';container.appendChild(note);
    }
    return {text: null, lang: 'en', shown: true, missing: false, source: null, executionScoped: true, nameExecutionScoped: true};
  }

  function renderConclusionExecution(container, owner, held) {
    const language = held.orations || SOURCE_LANGUAGE;
    const execution = held.conclusionExecution && held.conclusionExecution.languages[language];
    if (!execution || execution.state !== 'source-derived-complete') return null;
    const original = orationFor(owner, language, held.translationWitness || null);
    const member = execution.member;
    const qualifiedSource = Object.prototype.hasOwnProperty.call(member, 'qualification');
    const oldMethod = 'roman-1962-rg115-conclusion-execution-20261112';
    const newMethod = 'missal-finite-oration-conclusion-execution-20261112-v2';
    const newGroup = execution.execution_extent && execution.execution_extent.method_id === newMethod;
    const newMember = member.source_method === newMethod;
    if ((newGroup && ![oldMethod, newMethod].includes(member.source_method)) ||
        (member.source_method && ![oldMethod, newMethod].includes(member.source_method)) ||
        (newMember && (!qualifiedSource || !newGroup)) || (qualifiedSource && !newMember) ||
        (qualifiedSource && (typeof member.qualification !== 'string' || !member.qualification.trim() ||
          !member.body_fidelity || typeof member.body_fidelity !== 'object' || Array.isArray(member.body_fidelity)))) {
      throw new Error('conclusion execution lacks its exact source qualification');
    }
    if (!original.text || original.text !== member.source_text) {
      throw new Error('conclusion execution no longer matches its exact quoted source');
    }
    const wrapper = el('div', 'conclusion-execution');
    wrapper.lang = language;
    wrapper.dataset.executionState = execution.state;
    wrapper.dataset.conclusionGroup = String(execution.conclusion_group);
    wrapper.dataset.conclusionRole = member.role;
    let prefix = 0;
    while (prefix < member.source_text.length && member.source_text[prefix] === member.priest_text[prefix]) prefix += 1;
    const sourceStructure = usableStructure(member.source_text, original.structure);
    const structure = sourceStructure && {
      stanzas: sourceStructure.stanzas.filter(function (offset) { return offset < prefix; }),
      actions: sourceStructure.actions.filter(function (action) { return action.end <= prefix; })
    };
    const correction = member.display_correction;
    // These three finite readings have no source-owned internal structure.
    // If one is added later, retain the admitted execution until its display
    // offsets receive a separate review; never reuse offsets after insertion.
    const corrected = correction && correction.state === 'applied' && !sourceStructure;
    const body = composedBody(corrected ? member.display_text : member.priest_text, structure,
      composedLabel((corrected ? (member.role === 'petition' ? 'Editorial reading in the shared conclusion group' : 'Editorial reading with sourced conclusion') :
        member.role === 'petition' ? 'Prayer in the shared conclusion group' :
        'Prayer with its ending') + ' · ' + languageName(language)),
      corrected ? null : saidRows(original.side, held).filter(function (row) { return row.end <= prefix; }));
    body.dataset.speaker = 'priest';
    wrapper.appendChild(body);
    if (execution.response) {
      const response = el('p', 'conclusion-response');
      response.dataset.speaker = 'response';
      response.appendChild(versicleMark('R'));
      response.appendChild(document.createTextNode(' ' + execution.response.text));
      wrapper.appendChild(response);
    }
    container.appendChild(wrapper);
    if (correction) {
      const note = el('p', 'composed-note conclusion-editorial-note', corrected
        ? correction.annotation
        : 'Editorial correction unavailable; the source-derived execution is retained.');
      note.lang = 'en';
      note.setAttribute('role', 'note');
      note.setAttribute('data-copy', 'skip');
      container.appendChild(note);
    }
    // The record's own account of the ending stays in the data; a reader needs
    // to know that it was supplied, and when the words are this project's.
    const ours = language !== SOURCE_LANGUAGE && qualifiedSource &&
      /^Original Triptych study rendering\b/.test(member.qualification);
    const qualification = el('p', 'composed-note conclusion-execution-qualification',
      'The ending is written out in full.' + (ours ? ' Its English is this project’s own study translation.' : ''));
    qualification.lang = 'en';
    qualification.setAttribute('data-copy', 'skip');
    if (ours) qualification.setAttribute('data-ending-origin', 'project');
    container.appendChild(qualification);
    const quotation = el('details', 'conclusion-source-quotation');
    quotation.setAttribute('data-copy', 'skip');
    quotation.appendChild(el('summary', 'composed-note', 'The prayer as the book prints it'));
    const quoted = composedBody(member.source_text, original.structure, null);
    quoted.lang = language;
    quotation.appendChild(quoted);
    container.appendChild(quotation);
    container.appendChild(translationCredits(original));
    return Object.assign({}, original, {shown: true, executionScoped: true});
  }

  function latinStudyPresentation(owner) {
    const latin = owner.latin, provenance = latin && latin.provenance;
    if (!provenance || provenance.relationship !== 'source-based-latin-study-reconstruction') return null;
    const publication = latin.publication;
    const present = function (text) { return typeof text === 'string' && !!text.trim(); };
    const sourceId = function (text, prefix) {
      return present(text) && text.startsWith(prefix) && /^[a-zA-Z0-9_.-]+$/.test(text);
    };
    const surfaces = publication && publication.surfaces;
    if (latin.withheld !== false || latin.state !== undefined && latin.state !== 'available' ||
        !present(owner.text) || !/^[a-f0-9]{64}$/.test(latin.text_sha256 || '') ||
        provenance.status !== 'collated' || !sourceId(provenance.source_id, 'passage.') ||
        !present(provenance.source_date) || !['medium', 'high'].includes(provenance.provenance_confidence) ||
        !publication || publication.status !== 'permitted' || publication.basis !== 'qualified-nonoriginal-adaptation' ||
        !Array.isArray(surfaces) || surfaces.slice().sort().join(',') !== 'cli,corpus-data,download,print,public-git,web' ||
        !Array.isArray(publication.source_ids) || !publication.source_ids.length ||
        new Set(publication.source_ids).size !== publication.source_ids.length ||
        !publication.source_ids.every(function (id) { return sourceId(id, 'artifact.'); }) ||
        !present(latin.note) || !present(publication.notice)) {
      throw new Error('Latin study reconstruction lacks its complete qualified source presentation');
    }
    return {note: latin.note, notice: publication.notice,
      credit: 'Latin study reconstruction source: ' + provenance.source_date};
  }

  /**
   * A text admitted on the policy's priority-6 `qualified-public-domain` basis
   * is never shown unmarked: its adopted rights record's verbatim notice, and
   * the Holy See publication the words were first published in, travel beside
   * the words. A permitted qualified body without its notice is a producer
   * defect and fails closed rather than rendering as if it were public domain.
   */
  const QUALIFIED_PUBLIC_DOMAIN = 'qualified-public-domain';
  function latinQualifiedPresentation(owner) {
    const latin = owner.latin, publication = latin && latin.publication;
    // An adapted oration read as the Missal's own; a study reconstruction has its own notice.
    const adapted = publication && publication.basis === 'qualified-nonoriginal-adaptation' &&
      latin.provenance && latin.provenance.relationship === 'editorial-projection-exact-to-target';
    if (!publication || !adapted && publication.basis !== QUALIFIED_PUBLIC_DOMAIN) return null;
    if (latin.withheld !== false || publication.status !== 'permitted') return null;
    const present = function (text) { return typeof text === 'string' && !!text.trim(); };
    if (!present(publication.notice)) {
      throw new Error(publication.basis + ' Latin lacks its rights notice');
    }
    const first = present(publication.first_publication) ? publication.first_publication : null;
    return {notice: publication.notice, basis: publication.basis,
      credit: first ? 'First published: ' + first +
        (present(publication.first_publication_body) ? ' · ' + publication.first_publication_body : '') : null};
  }

  /*
   * The older missals end most prayers with the first words of the ending. A tap
   * on them opens the whole, in the wording of the table in the Lasance missal of
   * 1945 (its conclusions.json; test_prayer_endings holds the two together).
   */
  const PRAYER_ENDINGS = [
    { la: /Per\s+D[oó]minum(?:\s+nostrum(?:\s+Jesum\s+Christum)?)?\.$/, en: /(?:Through (?:our|the) Lord|Thro')\.$/i,
      whole: { la: 'Per Dominum nostrum Jesum Christum filium tuum, qui tecum vivit et regnat in unitate Spiritus Sancti, Deus, per omnia saecula saeculorum.',
        en: 'Through Our Lord Jesus Christ, Thy Son, Who liveth and reigneth with Thee in the unity of the Holy Ghost, God, world without end.' } },
    { la: /Per\s+e[uú][mn]dem\s+D[oó]minum(?:\s+nostrum)?\.$/, en: /Thro(?:ugh|') the same(?: (?:our )?Lord)?\.$/i,
      whole: { la: 'Per eumdem Dominum nostrum Jesum Christum, filium tuum, qui tecum vivit et regnat in unitate Spiritus Sancti, Deus, per omnia saecula saeculorum.',
        en: 'Through the same Jesus Christ, Thy Son, Who liveth and reigneth with Thee in the unity of the Holy Ghost, God, world without end.' } },
    { la: /Qui\s+tecum(?:\s+vivit(?:\s+et\s+regnat(?:\s+in\s+unit[aá]te)?)?)?\.$/, en: /Who with Thee(?: liveth(?: and reigneth)?)?\.$/i,
      whole: { la: 'Qui tecum vivit et regnat in unitate Spiritus Sancti, Deus, per omnia saecula saeculorum.',
        en: 'Who with Thee liveth and reigneth in the unity of the Holy Ghost, God, world without end.' } },
    { la: /Qui\s+vivis(?:\s+et\s+regnas(?:\s+cum\s+Deo\s+Patre(?:\s+in\s+unit[aá]te)?)?)?\.$/, en: /Who livest(?: and reignest)?\.$/i,
      whole: { la: 'Qui vivis et regnas, cum Deo Patre in unitate Spiritus Sancti, Deus, per omnia saecula saeculorum.',
        en: 'Who livest and reignest, with God the Father, in the unity of the Holy Ghost, God, world without end.' } }
  ];

  /**
   * The ending a text prints short, or null. English takes the table's English only
   * where it too says "Thee", and where the Latin, if held, names the same ending.
   * A prayer that names the Holy Spirit ends "in unitate ejusdem": its cue stays shut.
   */
  function shortEnding(text, language, latin) {
    const body = String(text).trimEnd();
    const row = PRAYER_ENDINGS.find(function (one) { return one[language] && one[language].test(body); });
    if (!row || /\bsp[ií]rit(?:us|um|ui?)?(?![a-zà-ÿ])|\bGhost\b/i.test(body + ' ' + (latin || '')) || language === 'en' && (!/\b(?:Thee|Thou|Thy|Thine)\b/i.test(body) ||
        latin && !row.la.test(String(latin).trimEnd()))) return null;
    return { start: body.search(row[language]), whole: row.whole[language] };
  }

  /** Let the short ending of a composed prayer open the whole one, and close it again. */
  function openableEnding(node, text, language, latin) {
    const ending = shortEnding(text, language, latin);
    let tail = node;
    while (tail && tail.nodeType !== 3) tail = tail.lastChild;
    const cue = ending && String(text).trimEnd().slice(ending.start);
    if (!cue || !tail || !tail.nodeValue.trimEnd().endsWith(cue)) return;
    tail.nodeValue = tail.nodeValue.trimEnd().slice(0, -cue.length);
    const button = el('span', 'prayer-ending', cue);
    button.setAttribute('role', 'button');
    button.tabIndex = 0;
    button.title = 'Show the whole ending';
    button.setAttribute('aria-expanded', 'false');
    function toggle() {
      const open = button.getAttribute('aria-expanded') === 'false';
      button.setAttribute('aria-expanded', String(open));
      button.textContent = open ? ending.whole : cue;
      button.title = open ? 'Show it as the book prints it' : 'Show the whole ending';
    }
    button.addEventListener('click', toggle);
    button.addEventListener('keydown', function (event) {
      if (event.key !== 'Enter' && event.key !== ' ') return;
      event.preventDefault();
      toggle();
    });
    tail.parentNode.appendChild(button);
  }

  /**
   * The versions of one text where several books hold it and the reader has
   * named none, in the order the inventory records: the maintainer chose Caswall
   * as the voice of the five Sequences, and another of the Dies irae beside it.
   */
  function heldVersions(owner, language, witness) {
    if (witness || orationFor(owner, language, null).reason !== 'translation-choice-required') return [];
    const ids = [];
    owner.translations.forEach(function (row) {
      if (!row || row.lang !== language || !row.text) return;
      const id = coverageWitnessIdentity(owner, language, row);
      if (ids.indexOf(id) < 0) ids.push(id);
    });
    return ids.every(Boolean) ? ids : [];
  }

  function renderSingleOrationState(container, owner, held, scope, parentSource) {
    const versions = heldVersions(owner, held.orations || SOURCE_LANGUAGE, held.translationWitness);
    if (versions.length) {
      // The first is set as any text is; each other stands folded under it.
      const named = function (id) { return Object.assign({}, held, {translationWitness: id}); };
      const first = renderSingleOrationState(container, owner, named(versions[0]), scope, parentSource);
      orationCredits(container, first);
      versions.slice(1).forEach(function (id) {
        const other = el('details', 'text-note other-version');
        const summary = el('summary');
        other.appendChild(summary);
        const result = renderSingleOrationState(other, owner, named(id), scope, parentSource);
        summary.textContent = (SPANISH ? 'Otra versión: ' : 'Another version: ') +
          (result.publicLabel || result.sourceLabel || id);
        orationCredits(other, result);
        container.appendChild(other);
      });
      first.creditsShown = true;
      return first;
    }
    const conclusion = renderConclusionExecution(container, owner, held);
    if (conclusion) return conclusion;
    if (held.nameExecution && held.orations === 'en') return renderNameExecution(container, held);
    if (held.executionSource && held.orations === 'en') return renderExecutionSource(container, held);
    const asked = held.orations || SOURCE_LANGUAGE;
    const oration = orationFor(owner, asked, held.translationWitness || null);
    const latinHeld = Boolean(owner.text) && !(owner.latin && owner.latin.withheld);
    const original = !held.separateOriginal && !oration.text && oration.missing && asked !== SOURCE_LANGUAGE && latinHeld
      ? owner.text : null;
    const selectedText = oration.missing && (held.separateOriginal || !latinHeld) ? null : oration.text;
    const shown = selectedText || original;
    const shownLang = selectedText ? oration.lang : SOURCE_LANGUAGE;
    // A Latin fallback is the owner's own text, and carries its structure;
    // a structure travels only with the exact words it was checked against.
    const structure = oration.text ? oration.structure : (owner.text_structure || null);
    const study = shown && shownLang === SOURCE_LANGUAGE ? latinStudyPresentation(owner) : null;
    if (shown) {
      const bodySource = owner.source || parentSource;
      let kind = bodySource === 'mixed' ? 'Missal text' : 'Prayer';
      if (bodySource === 'scripture') {
        const coverage = unitCoverageOf(owner);
        const language = coverage && (coverage.languages || []).find(function (row) { return row.lang === shownLang; });
        const witness = language && (language.witnesses || []).find(function (row) {
          return oration.source && (row.id === oration.source || row.source_id === oration.source ||
            (row.aliases || []).includes(oration.source));
        });
        // The grade belongs to the selected witness. An unrelated witness or
        // an unclassified translation does not acquire a historical claim.
        const relationship = witness ? witness.relationship : shownLang === SOURCE_LANGUAGE && language && language.relationship;
        kind = relationship === 'historical-antecedent' ? 'Historical scriptural text' : 'Scriptural text';
      }
      const label = asked === 'es'
        ? composedLabel(shownLang === 'es' ? 'Traducción al español' : 'Texto en latín', 'es')
        : composedLabel(kind + (shownLang !== SOURCE_LANGUAGE ? ' · ' + languageName(shownLang)
          : (asked !== SOURCE_LANGUAGE ? ' · ' + languageName(SOURCE_LANGUAGE) : '')));
      const composed = composedBody(shown, structure, label, saidRows(oration.text ? oration.side : owner, held));
      composed.lang = shownLang;
      if (shownLang === SOURCE_LANGUAGE && asked !== SOURCE_LANGUAGE) {
        composed.setAttribute('data-unit-original', SOURCE_LANGUAGE);
      }
      openableEnding(composed, shown, shownLang, latinHeld && owner.text);
      container.appendChild(composed);
      const qualified = shownLang === SOURCE_LANGUAGE ? latinQualifiedPresentation(owner) : null;
      if (qualified) {
        const mark = el('p', 'composed-note latin-rights-qualification', qualified.notice);
        mark.lang = 'en'; mark.setAttribute('role', 'note'); mark.setAttribute('data-copy', 'skip');
        mark.setAttribute('data-publication-basis', qualified.basis);
        container.appendChild(mark);
        if (qualified.credit) {
          const credit = el('p', 'composed-note latin-source-credit', qualified.credit);
          credit.lang = 'en'; credit.setAttribute('data-copy', 'skip'); container.appendChild(credit);
        }
      }
      if (study) {
        [study.note].concat(study.notice === study.note ? [] : [study.notice]).forEach(function (text) {
          const note = el('p', 'composed-note latin-source-qualification', text);
          note.lang = 'en'; note.setAttribute('role', 'note'); note.setAttribute('data-copy', 'skip');
          // Only the rights notice carries its basis; what the text IS stays open.
          if (text === study.notice && study.notice !== study.note) {
            note.setAttribute('data-publication-basis', owner.latin.publication.basis);
          }
          container.appendChild(note);
        });
        const credit = el('p', 'composed-note latin-source-credit', study.credit);
        credit.lang = 'en'; credit.setAttribute('data-copy', 'skip'); container.appendChild(credit);
      }
      const latinProvenance = owner.latin && owner.latin.provenance;
      if (shownLang === SOURCE_LANGUAGE && owner.latin && owner.latin.withheld === false &&
          owner.latin.state !== 'unavailable' &&
          owner.latin.publication && owner.latin.publication.status === 'permitted' &&
          latinProvenance && latinProvenance.status === 'collated' &&
          latinProvenance.relationship === 'exact-transcription') {
        const qualification = owner.latin && owner.latin.note || owner.notes;
        if (typeof qualification === 'string' && qualification.trim()) {
          // A remark on the text is shown whole or not at all; the source line stands either way.
          if (!RECORD_WORDS.test(qualification)) {
            const note = el('p', 'composed-note latin-source-qualification', qualification);
            note.lang = 'en';
            container.appendChild(note);
          }
          if (latinProvenance.source_date || latinProvenance.source_id) {
            container.appendChild(el('p', 'composed-note latin-source-credit', latinSourceLine(latinProvenance)));
          }
        }
      }
      const context = shownLang === SOURCE_LANGUAGE && owner.latin && owner.latin.target_context;
      // `evidence` says how the wording was checked; the three frozen cohorts have none.
      const evidence = context && context.evidence;
      if (context && Object.keys(context).length === (evidence === undefined ? 3 : 4) &&
          (evidence === undefined || (typeof evidence === 'string' && evidence.trim())) &&
          context.scope === 'witness-state-only' && context.civil_date_authority === false &&
          typeof context.label === 'string' && context.label.trim() &&
          owner.latin.withheld === false &&
          owner.latin.publication && owner.latin.publication.status === 'permitted' &&
          ['public-domain', 'project-created', 'permission', 'licensed', QUALIFIED_PUBLIC_DOMAIN].includes(owner.latin.publication.basis) &&
          owner.latin.provenance && owner.latin.provenance.status === 'collated' &&
          owner.latin.provenance.relationship === 'editorial-projection-exact-to-target') {
        const note = el('p', 'composed-note unit-witness-context',
          'The Latin follows the ' + context.label + '; its use on this civil date is unverified.' +
          (evidence ? ' How it was checked: ' + evidence + '.' : ''));
        note.lang = 'en';
        note.setAttribute('data-target-witness-context', context.scope);
        container.appendChild(note);
      }
    }
    oration.shown = Boolean(shown);
    if (!oration.missing) return oration;

    // Said where the translation would have been, not in a footnote: a reader
    // who asked for English and is reading Latin needs to know that at the text.
    const sentences = [];
    const absences = [];
    const spanish = asked === 'es';
    function clause(lang) {
      const one = absenceClause(owner, lang, spanish);
      sentences.push(one.text);
      absences.push(one.lang + ':' + one.availability);
    }
    if (asked === SOURCE_LANGUAGE) {
      clause(SOURCE_LANGUAGE);
    } else if (oration.reason === 'conflicting-witness') {
      sentences.push(spanish ? 'La fuente contiene versiones contradictorias. No se eligió ninguna traducción.'
        : 'Conflicting readings of this witness remain unresolved; no translation was selected.');
    } else if (oration.reason === 'translation-choice-required') {
      sentences.push(spanish ? 'Hay varias traducciones al español. Elija una fuente para leer la oración.'
        : 'Several ' + languageName(asked) +
        ' translations are held. Choose a witness before reading one.');
    } else if (oration.reason === 'absent-in-witness') {
      sentences.push(absenceSentence(asked, 'absent-in-witness', spanish));
      absences.push(asked + ':absent-in-witness');
    } else {
      clause(asked);
    }
    if (asked !== SOURCE_LANGUAGE && !held.separateOriginal) {
      if (shown && shownLang === SOURCE_LANGUAGE) sentences.push(spanish
        ? (study ? 'Se muestra una reconstrucción en latín para el estudio.' : 'Se muestra el original en latín.')
        : (study ? 'The Latin study reconstruction is shown.' : 'The Latin original is shown.'));
      else if (!latinHeld) clause(SOURCE_LANGUAGE);
    }
    const note = el('p', 'composed-note unit-absence', sentences.join(' '));
    if (spanish) note.lang = 'es';
    if (absences.length) note.setAttribute('data-unit-absence', absences.join(' '));
    container.appendChild(note);
    return oration;
  }

  /** One labelled language side; metadata is passed from its source owner. */
  function textSide(language, metadata) {
    const facts = metadata || {};
    const side = el('section', 'text-side');
    side.setAttribute('data-text-language', language);
    ['sourceId', 'rights', 'relationship', 'availability'].forEach(function (key) {
      if (facts[key]) side.setAttribute('data-text-' + key.replace(/[A-Z]/g, function (one) {
        return '-' + one.toLowerCase();
      }), facts[key]);
    });
    if (facts.collation) side.setAttribute('data-text-collation', facts.collation);
    // What a text is, is said of a text that is there.
    const relation = facts.relationship && (!facts.availability || facts.availability === 'held') &&
      readerRelation(language, facts.relationship, facts.rights, facts.collation);
    const label = el('p', 'text-side-label');
    label.lang = 'en';
    label.appendChild(el('span', 'text-side-lang', languageName(language)));
    if (relation) {
      const words = el('span', 'text-side-relation', ' · ' + relation);
      if (SPANISH) words.lang = 'es';
      label.appendChild(words);
    }
    const meta = [facts.rights && String(facts.rights).replace(/-/g, ' ')].filter(Boolean);
    if (meta.length) {
      label.appendChild(el('span', 'text-side-meta', ' · ' + meta.join(' · ')));
    }
    side.appendChild(label);
    return side;
  }

  /**
   * Which book a translation comes from, what a reader should know of that book,
   * and any remark about these words. The short name and note are the source
   * row's own; one without them shows its full caution.
   */
  function translationCredits(oration) {
    const credits = el('div', 'translation-credits');
    if (oration.lang === 'es') credits.lang = 'es';
    const label = oration.publicLabel || String(oration.sourceLabel || '').trim() || oration.source;
    if (label) {
      credits.appendChild(el('p', 'composed-note translation-credit',
        (oration.lang === 'es' ? 'Traducción · ' : 'Translation: ') + label));
      credits.setAttribute('data-translation-book', label);
    }
    if (oration.source) credits.setAttribute('data-translation-source', oration.source);
    if (oration.rights) credits.setAttribute('data-translation-rights', oration.rights);
    const note = oration.publicNote || oration.caution;
    if (note) credits.appendChild(el('p', 'composed-note translation-qualification', note));
    if (oration.wordingNote) credits.appendChild(el('p', 'composed-note translation-wording', oration.wordingNote));
    // Required acknowledgements always travel verbatim with the words. They
    // never enter a closed disclosure, even for a classified public-domain source.
    // A priority-6 `qualified-public-domain` translation must carry one.
    if (oration.rights === QUALIFIED_PUBLIC_DOMAIN && !(typeof oration.notice === 'string' && oration.notice.trim())) {
      throw new Error('qualified-public-domain translation lacks its rights notice');
    }
    if (oration.notice) {
      const notice = el('p', 'composed-note translation-notice', oration.notice);
      if (oration.rights) notice.setAttribute('data-publication-basis', oration.rights);
      credits.appendChild(notice);
    }
    return credits;
  }

  function orationCredits(container, oration) {
    if (oration.executionScoped) return;
    container.appendChild(translationCredits(oration));
  }

  // This is an offered historical reading of one source, never an automatic
  // execution of the current Mass. The producer/executor owns its authority.
  function sourceLocalActorReading(owner, held) {
    try {
      const offer = held.sourceLocalActorOffer;
      if (!offer || offer.state !== 'available' || offer.scope !== 'source-local-1970' ||
          held.conclusionExecution || held.nameExecution || held.executionSource) return null;
      const target = offer.target;
      if (!Array.isArray(target) || target.length !== 5 ||
          !target.slice(0, 4).every(value => typeof value === 'string' && value.trim()) ||
          !Number.isInteger(target[4]) || target[4] < 1 || owner.name !== target[2] ||
          (owner.form_id || 'main') !== target[1]) return null;
      const equal = (left, right) => {
        const ordered = value => Array.isArray(value) ? value.map(ordered) :
          value && typeof value === 'object' ? Object.keys(value).sort().reduce((out, key) => {
            out[key] = ordered(value[key]); return out;
          }, {}) : value;
        return JSON.stringify(ordered(left)) === JSON.stringify(ordered(right));
      };
      const coverage = unitCoverageOf(owner);
      const coordinate = coverage && coverage.target_id.split(':');
      if (!coordinate || coordinate.length !== 3 ||
          !equal(decodeURIComponent(coordinate[0]).split(':').map(decodeURIComponent),
            ['postconciliar', 'proper', target[0], target[1], target[2], String(target[4])]) ||
          decodeURIComponent(coordinate[1]) !== (coverage.cycle_family || 'all') ||
          decodeURIComponent(coordinate[2]) !== target[3]) return null;
      const sources = owner.source_local_actor_sequences;
      if (!Array.isArray(sources) || sources.length !== 1) return null;
      const source = sources[0];
      const method = 'postconciliar-finite-source-local-actor-sequences-20261113';
      if (!source || source.schema !== 'triptych-source-local-actor-source/v1' ||
          source.method_id !== method || source.calendar !== 'postconciliar' ||
          !equal(source.target, target) || source.source_preserved !== true ||
          source.target_2008_authenticated !== false ||
          source.context.execution_scope !== offer.scope ||
          typeof source.qualification !== 'string' || !source.qualification.trim()) return null;
      const asked = held.orations || SOURCE_LANGUAGE;
      const languages = held.textDisplay === 'latin-and-selected' && asked !== SOURCE_LANGUAGE
        ? [SOURCE_LANGUAGE, asked] : [asked];
      if (!languages.every(language => ['en', 'la'].includes(language))) return null;
      const readings = [];
      for (const language of languages) {
        const original = orationFor(owner, language, language === SOURCE_LANGUAGE ? null : held.translationWitness || null);
        if (original.missing || original.lang !== language || !original.text) return null;
        const candidates = language === SOURCE_LANGUAGE ? [owner.latin] :
          (owner.translations || []).filter(row => row.lang === language && row.text === original.text &&
            (!held.translationWitness || coverageWitnessMatches(owner, language, held.translationWitness, row)));
        if (candidates.length !== 1) return null;
        const publication = candidates[0] && candidates[0].publication_owner;
        const part = source.languages[language];
        if (!part || !publication || publication.schema !== 'triptych-source-local-publication-owner/v1' ||
            publication.calendar !== source.calendar || publication.language !== language ||
            !equal(publication.target, target) || publication.passage_id !== part.publication_passage_id ||
            publication.body_sha256 !== part.body_sha256 || !Array.isArray(part.sequence)) return null;
        const accounted = [];
        const spanText = span => {
          if (!span || span.offset_units !== 'utf16' || !Number.isInteger(span.start) ||
              !Number.isInteger(span.end) || span.start < 0 || span.end <= span.start || span.end > original.text.length) {
            throw new Error('Invalid source-local span');
          }
          accounted.push([span.start, span.end]);
          return original.text.slice(span.start, span.end);
        };
        const sequence = part.sequence.map(spec => {
          const unit = Object.assign({}, spec);
          if (!Array.isArray(unit.source_hooks) || !unit.source_hooks.length ||
              !unit.source_hooks.every(value => typeof value === 'string' && value.trim())) throw new Error('Unbound source-local unit');
          if (unit.kind === 'action') {
            if (unit.role !== 'silent-prayer' || unit.action !== 'silent-prayer' || unit.participants !== 'all' ||
                unit.speaker !== null || unit.dialogue_role !== null || unit.text !== null ||
                unit.spoken_text !== null || unit.source_span !== null) throw new Error('Invalid source-local action');
          } else {
            if (unit.kind !== 'spoken' || ![null, 'priest', 'people'].includes(unit.speaker) ||
                ![null, 'response'].includes(unit.dialogue_role)) throw new Error('Invalid source-local turn');
            if (unit.source_span !== null) unit.text = spanText(unit.source_span);
            else if (unit.role !== 'response' || unit.dialogue_role !== 'response' || unit.speaker !== 'people' ||
                     unit.response_source !== 'separately-sourced-response' || unit.text !== 'Amen.') throw new Error('Invalid source-local response');
            if (unit.nonspoken_role_marker && (unit.dialogue_role !== 'response' ||
                unit.nonspoken_role_marker.text !== 'R.' || spanText(unit.nonspoken_role_marker) !== 'R.')) throw new Error('Invalid source marker');
            if (typeof unit.text !== 'string' || !unit.text.trim()) throw new Error('Empty source-local turn');
          }
          return unit;
        });
        if (sequence.filter(unit => unit.dialogue_role === 'response').length !== 1 ||
            sequence[sequence.length - 1].role !== 'response') return null;
        let end = 0;
        for (const span of accounted.sort((a, b) => a[0] - b[0])) {
          if (span[0] < end || original.text.slice(end, span[0]).trim()) return null;
          end = span[1];
        }
        if (original.text.slice(end).trim()) return null;
        const expected = {
          schema: 'triptych-source-local-actor-sequence/v1', state: 'source-derived-complete',
          execution_extent: {state: 'source-derived-complete', method_id: method},
          execution_scope: offer.scope, calendar: source.calendar, target: target, language: language,
          source_text: original.text, body_sha256: part.body_sha256, source_preserved: true,
          target_2008_authenticated: false, qualification: source.qualification,
          source_selection: source.context.source_selection, sequence: sequence
        };
        const result = offer.languages[language];
        if (!equal(result, expected)) return null;
        readings.push({language: language, result: result});
      }
      // Freeze the validated local view against later mutation of adapter data.
      return JSON.parse(JSON.stringify(readings));
    } catch (_error) { return null; }
  }

  function sourceLocalActorSequence(reading) {
    const result = reading.result;
    const wrapper = el('div', 'source-local-actor-sequence');
    wrapper.lang = reading.language;
    wrapper.setAttribute('data-execution-scope', result.execution_scope);
    wrapper.setAttribute('data-source-target', JSON.stringify(result.target));
    const label = el('p', 'composed-label source-local-actor-label', '1970 source sequence');
    label.lang = 'en'; label.setAttribute('data-copy', 'skip');
    wrapper.appendChild(label);
    for (const unit of result.sequence) {
      if (unit.kind === 'action') {
        const action = el('p', 'composed-note source-local-actor-action', 'All pray in silence');
        action.lang = 'en'; action.setAttribute('data-copy', 'skip');
        action.setAttribute('data-action', 'silent-prayer'); action.setAttribute('data-participants', 'all');
        wrapper.appendChild(action);
        continue;
      }
      const turn = el('p', 'composed source-local-actor-turn');
      if (unit.speaker) turn.setAttribute('data-speaker', unit.speaker);
      if (unit.dialogue_role) turn.setAttribute('data-dialogue-role', unit.dialogue_role);
      const cue = structuredTurnCue(unit);
      if (cue) {
        cue.setAttribute('data-source-local-cue', 'true');
        cue.setAttribute('data-copy', 'skip');
        turn.appendChild(cue);
      }
      if (unit.nonspoken_role_marker) turn.setAttribute('data-printed-marker', unit.nonspoken_role_marker.text);
      turn.appendChild(el('span', 'source-local-actor-words', unit.text));
      wrapper.appendChild(turn);
    }
    const qualification = el('p', 'composed-note source-local-actor-qualification', result.qualification);
    qualification.lang = 'en'; qualification.setAttribute('role', 'note'); qualification.setAttribute('data-copy', 'skip');
    wrapper.appendChild(qualification);
    const quotation = el('details', 'source-local-actor-quotation');
    quotation.setAttribute('data-copy', 'skip');
    quotation.appendChild(el('summary', 'composed-note', 'Source quotation'));
    quotation.appendChild(el('p', 'composed source-local-actor-source-text', result.source_text));
    wrapper.appendChild(quotation);
    return wrapper;
  }

  function renderOrationState(container, owner, held, scope, parentSource) {
    const readings = sourceLocalActorReading(owner, held);
    if (!readings) return renderQuotedOrationState(container, owner, held, scope, parentSource);
    const controls = el('div', 'source-local-actor-controls');
    controls.setAttribute('data-copy', 'skip');
    const toggle = el('button'); toggle.type = 'button';
    controls.appendChild(toggle);
    const content = el('div', 'source-local-actor-reading');
    let selected = held.sourceLocalActorScope === 'source-local-1970';
    let result;
    function render() {
      const stillBound = JSON.stringify(sourceLocalActorReading(owner, held)) === JSON.stringify(readings);
      if (!stillBound) selected = false;
      controls.hidden = !stillBound;
      clear(content);
      result = renderQuotedOrationState(content, owner, held, scope, parentSource);
      if (!result.creditsShown) orationCredits(content, result);
      result.creditsShown = true;
      if (selected) readings.forEach(reading => {
        const side = readings.length === 1 ? content : Array.from(content.querySelectorAll('[data-text-language]')).find(node => node.getAttribute('data-text-language') === reading.language);
        const quoted = side.querySelector('.composed');
        const sequence = sourceLocalActorSequence(reading);
        quoted.parentNode.insertBefore(sequence, quoted);
        quoted.remove();
      });
      if (selected) content.querySelectorAll('.composed-note, .translation-credits').forEach(note => note.setAttribute('data-copy', 'skip'));
      content.setAttribute('data-source-local-view', selected ? 'sequence' : 'quotation');
      toggle.textContent = selected ? 'Show source quotation' : 'Read the 1970 source sequence';
      toggle.setAttribute('aria-pressed', String(selected));
    }
    toggle.addEventListener('click', function () { selected = !selected; render(); });
    render();
    container.appendChild(controls); container.appendChild(content);
    return result;
  }

  function publishedProperLink(proper) {
    const source = publishedPrayerLink(proper.published_english_source, true);
    source.dataset.publishedProper = proper.name;
    return source;
  }

  function renderQuotedOrationState(container, owner, held, scope, parentSource) {
    const asked = held.orations || SOURCE_LANGUAGE;
    if (held.textDisplay !== 'latin-and-selected' || asked === SOURCE_LANGUAGE) {
      return renderSingleOrationState(container, owner, held, scope, parentSource);
    }
    const pair = el('div', 'text-pair');
    const coverage = unitCoverageOf(owner);
    const latin = orationFor(owner, SOURCE_LANGUAGE, null);
    const selected = orationFor(owner, asked,
      held.translationWitness || heldVersions(owner, asked, null)[0] || null);
    function metadata(lang, selection) {
      if (lang === 'en' && held.nameExecution) return {sourceId: held.nameExecution.relation.source_id, rights: 'public-domain', relationship: held.nameExecution.state === 'name-bound' ? 'derived-name-execution' : 'historical-template-quotation', availability: 'held'};
      if (lang === 'en' && held.executionSource) return {sourceId: held.executionSource.source.source_id,
        rights: 'public-domain', relationship: 'execution-petition-only', availability: 'held'};
      const row = coverage && (coverage.languages || []).find(function (one) { return one.lang === lang; });
      const witness = row && (row.witnesses || []).find(function (one) {
        return one.id === selection.source || one.source_id === selection.source ||
          (one.aliases || []).includes(selection.source);
      });
      const original = lang === SOURCE_LANGUAGE && owner.latin || {};
      return {
        sourceId: selection.source || original.provenance && original.provenance.source_id,
        rights: selection.rights || original.publication && original.publication.basis,
        relationship: witness && witness.relationship || row && row.relationship,
        collation: witness && witness.collation || row && row.collation,
        availability: selection.missing ? selection.availability || 'unavailable' :
          (selection.text ? 'held' : 'unavailable')
      };
    }
    const originalSide = textSide(SOURCE_LANGUAGE, metadata(SOURCE_LANGUAGE, latin));
    const originalResult = renderSingleOrationState(originalSide, owner,
      Object.assign({}, held, { orations: SOURCE_LANGUAGE, translationWitness: null }), scope, parentSource);
    if (!originalResult.shown && !originalResult.missing) {
      const absence = absenceClause(owner, SOURCE_LANGUAGE);
      const note = el('p', 'composed-note unit-absence', absence.text);
      note.setAttribute('data-unit-absence', SOURCE_LANGUAGE + ':' + absence.availability);
      originalSide.appendChild(note);
    }
    const provenance = owner.latin && owner.latin.provenance;
    if (originalResult.shown && provenance && !originalSide.querySelector('.latin-source-credit') &&
        (provenance.source_date || provenance.source_id)) {
      originalSide.appendChild(el('p', 'composed-note latin-source-credit', latinSourceLine(provenance)));
    }
    const selectedSide = textSide(asked, metadata(asked, selected));
    const result = renderSingleOrationState(selectedSide, owner,
      Object.assign({}, held, { separateOriginal: true }), scope, parentSource);
    if (!result.creditsShown) orationCredits(selectedSide, result);
    if (asked === 'en' && owner.published_english_source) {
      selectedSide.appendChild(publishedProperLink(owner));
    }
    pair.appendChild(originalSide);
    pair.appendChild(selectedSide);
    container.appendChild(pair);
    result.creditsShown = true;
    result.shown = result.shown || originalResult.shown;
    return result;
  }

  function citationReadingRole(citation, source) {
    if (!Object.prototype.hasOwnProperty.call(citation, 'reading_role')) return null;
    const role = citation.reading_role;
    if (!role || typeof role !== 'object' || Array.isArray(role) ||
        Object.keys(role).sort().join(',') !== 'kind,locus,schema,source_id' ||
        role.schema !== 'triptych-proper-citation-role/v1' ||
        !['embedded-quotation', 'following-psalm'].includes(role.kind) ||
        typeof role.source_id !== 'string' || !/^passage\.[a-z0-9][a-z0-9_.-]*$/.test(role.source_id) ||
        typeof role.locus !== 'string' || !role.locus.trim() || source !== 'mixed' ||
        role.kind === 'following-psalm' && citation.book !== 'Psalms') {
      throw new Error('invalid source-owned Proper citation role');
    }
    return role;
  }

  function appendProperCitation(container, citation, source, bodyShown, bible, fragments, numbering, companion, showRef) {
    const role = citationReadingRole(citation, source);
    const rendered = renderScriptureCitation(citation, bible, fragments, numbering,
      {showRef: showRef === true, omitTitles: true}, companion);
    if (role && role.kind === 'embedded-quotation' && bodyShown) {
      const apparatus = el('details', 'source-citation-apparatus');
      apparatus.setAttribute('data-copy', 'skip');
      apparatus.setAttribute('data-citation-role', role.kind);
      apparatus.setAttribute('data-citation-source', role.source_id);
      apparatus.appendChild(el('summary', 'composed-note',
        'Scripture reference · ' + citation.ref + ' · quoted in the text above'));
      apparatus.appendChild(el('p', 'composed-note', 'Reference text only; not an additional appointed reading.'));
      apparatus.appendChild(rendered);
      container.appendChild(apparatus);
      return;
    }
    if (role && role.kind === 'following-psalm') {
      const editions = [bible, companion && companion.bible].filter(Boolean)
        .map(function (one) { return one.label || one.id; }).filter(Boolean)
        .filter(function (name, index, all) { return all.indexOf(name) === index; });
      const note = el('p', 'unit-claim',
        'Following psalm · Bible reconstruction' + (editions.length ? ' · ' + editions.join(' / ') : '') +
        '; the Missal’s own wording may differ. The Gloria Patri and the repeated antiphon are not set out here.');
      note.setAttribute('data-unit-claim', 'bible-reconstruction');
      container.appendChild(note);
    }
    container.appendChild(rendered);
  }

  /**
   * Where a text's cited passages are set. Beside words of the Missal's own they
   * are a comparison: a side whose language the Missal's words already give is
   * marked, and the reading leaves it to Study. The Bible stays in view for a
   * language the Missal's text is missing in. A psalm that follows the text is
   * read in its own right and is never marked.
   */
  function citationHost(container, beside, bible, companion) {
    if (!beside) return {of: function () { return container; }, close: function () {}};
    const shown = new Set(Array.from(container.querySelectorAll('.composed:not(.lesson-cue)'),
      function (body) { return body.lang; }));
    const host = el('div', 'cited-passages');
    return {
      of: function (role) {
        if (role && role.kind === 'following-psalm') return container;
        if (!host.parentNode) container.appendChild(host);
        return host;
      },
      close: function () {
        host.querySelectorAll('.scripture-side').forEach(function (side) {
          if (shown.has(side.getAttribute('data-text-language'))) side.setAttribute('data-missal-text-given', '');
        });
        if ([bible, companion && companion.bible].filter(Boolean).every(function (one) { return shown.has(one.language); })) {
          host.setAttribute('data-missal-text-given', '');
        }
      }
    };
  }

  /* A reading longer than LONG_READING letters runs apart beside its translation; a
     line is common to both columns after no fewer than COMMON_LINE letters. */
  const LONG_READING = 1500;
  const COMMON_LINE = 350;

  /**
   * The verses at which both columns of a long reading begin a line together:
   * where each edition has just ended a sentence. Nothing is matched by its
   * words, so there are none unless both print the same verses of the same
   * chapters.
   */
  function commonLines(citation, sides) {
    const loci = sides.map((side) => editionLoci(citation, side.bible).loci);
    if (!loci[0] || JSON.stringify(loci[0]) !== JSON.stringify(loci[1])) return null;
    const lines = new Map();
    let letters = 0;
    let since = 0;
    let chapter = null;
    let ended = false;
    for (const locus of loci[0]) {
      const key = locus.book + '|' + locus.chapter;
      const held = sides.map((side) => side.fragments.get(key));
      if (!held.every((fragment) => fragment && fragment.ok)) return null;
      const numbers = versesWithin(held[0], locus);
      if (String(numbers) !== String(versesWithin(held[1], locus))) return null;
      if (key !== chapter) since = 0;
      chapter = key;
      if (!lines.has(key)) lines.set(key, {});
      for (const number of numbers) {
        if (ended && since >= COMMON_LINE) {
          lines.get(key)[number] = 'common';
          since = 0;
        }
        const words = held.map((fragment) => String(fragment.verses[number] || '').trim());
        since += Math.max(words[0].length, words[1].length);
        letters += Math.max(words[0].length, words[1].length);
        ended = words.every((text) => /[.?!][^\p{L}\p{N}]*$/u.test(text));
      }
    }
    return letters > LONG_READING ? lines : null;
  }

  function renderScriptureCitation(citation, bible, fragments, numbering, options, companion) {
    if (!companion) return renderCitation(citation, bible, fragments, numbering, options);
    const sameEdition = companion.bible.id === bible.id;
    const pair = el('div', sameEdition ? 'scripture-single' : 'text-pair scripture-pair');
    const lines = sameEdition ? null
      : commonLines(citation, [companion, { bible: bible, fragments: fragments }]);
    const shown = lines ? Object.assign({}, options, { paragraphs: lines }) : options;
    const columns = [];
    function side(edition, chapters) {
      const node = textSide(edition.language, { sourceId: edition.id, rights: edition.rights });
      node.classList.add('scripture-side');
      node.setAttribute('data-bible-edition', edition.id);
      node.setAttribute('data-bible-numbering', lociKey(edition));
      if (edition.edition) node.setAttribute('data-bible-witness', edition.edition);
      const label = el('p', 'text-side-label scripture-edition', bibleMeta(edition).join(' · '));
      node.appendChild(label);
      const body = el('div', 'text-side-body');
      columns.push(body.appendChild(renderCitation(citation, edition, chapters, numbering, shown)));
      node.appendChild(body);
      return node;
    }
    // The citation is the common semantic fragment. Loci/verses inside each
    // side remain in that edition's own order and are never zipped together.
    pair.appendChild(side(companion.bible, companion.fragments));
    if (!sameEdition) pair.appendChild(side(bible, fragments));
    // The style sheet sets the numbered parts of the two columns side by side.
    if (lines && columns[0].children.length === columns[1].children.length) {
      pair.classList.add('in-step');
      columns.forEach((column) => Array.from(column.children)
        .forEach((part, index) => part.setAttribute('style', '--step: ' + (index + 3))));
    }
    return pair;
  }

  // A sentence that places a text in its book, or tells one text from another.
  const PAGE_SENTENCE = new RegExp('\\b(?:Bonn|Mame|Tours|Lefebvre|PDF|Missale Romanum|facsimile|printed (?:at|on|under|p)|pp?\\. ?\\d)|' +
    '^(?:The (?:proper )?(?:Collect|Secret|Postcommunion|Communion) (?:of|names)|Vigil of|Separate |Its text |Consult |' +
    'The applicable |The (?:two )?Eastertide )|not (?:a )?Scripture passages?|\\bseated\\b|\\bOrdinary element\\b|night variant');

  /**
   * One source note may hold a direction for the rite, a remark on the wording
   * and the place in the book. The direction is set as the book's other
   * directions are; the place belongs with the sources.
   */
  function noteParts(text) {
    const parts = {direction: [], remark: [], page: []};
    String(text).split(/(?<=[a-z0-9»)”]{2}[.!?])\s+(?=[A-Z«“‘])/).forEach(function (sentence) {
      parts[/^If /.test(sentence) && PAGE_SENTENCE.test(sentence) ? 'remark' : PAGE_SENTENCE.test(sentence) ? 'page' :
        /\b(?:books|wording|Missal)\b/.test(sentence) ? 'remark' : 'direction'].push(sentence);
    });
    return {direction: parts.direction.join(' '), remark: parts.remark.join(' '), page: parts.page.join(' ')};
  }

  function repeatsItsOpening(text) {
    const words = String(text || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().match(/[a-zæœ]+/g) || [];
    return words.length > 10 && (' ' + words.slice(5).join(' ') + ' ').includes(' ' + words.slice(0, 5).join(' ') + ' ');
  }

  /**
   * After the psalm verse of an Introit the antiphon is said again (1962 rubrics,
   * n. 427): a direction says so. Where the book prints the Gloria Patri by its
   * first words only, the notes on the text give what it prints.
   */
  function appendRepeatedAntiphon(section, proper, held) {
    // The Requiem of 1962 prints the whole antiphon a second time.
    if ([proper].concat(proper.translations || []).some((side) => repeatsItsOpening(side.text))) return;
    const line = el('p', 'rite-direction', SPANISH ? 'Se repite la antífona.' : 'The antiphon is repeated.');
    const cues = [proper].concat(proper.translations || []).filter(function (side) {
      const lang = side === proper ? SOURCE_LANGUAGE : side.lang;
      return lang === held.orations || lang === SOURCE_LANGUAGE && held.textDisplay === 'latin-and-selected';
    }).flatMap(function (side) {
      return (side.conditional_spans || []).filter(function (span) { return span.cue === 'gloria-patri'; });
    }).map(function (span) { return '“' + span.text.replace(/\s+/g, ' ') + '”'; });
    const texts = section.querySelectorAll('.text-pair, .composed');
    const last = Array.from(texts).filter(function (one) { return !one.parentElement.closest('.text-pair'); }).pop();
    if (last) last.after(line);
    else section.appendChild(line);
    if (!cues.length) return;
    const note = el('p', 'composed-note printed-cue-note', (SPANISH
      ? 'El libro imprime el Gloria Patri solo con sus primeras palabras: '
      : 'The book prints the Gloria Patri by its first words only: ') + Array.from(new Set(cues)).join(' · '));
    line.after(note);
  }

  /**
   * One proper, with its text.
   *
   *   options.numbering  the numbering the structure file's references are in
   *   options.orations   the language the composed propers are asked for
   *   options.heading    the level this proper's name sets at, default h3
   *
   * The level is an option because a proper is a top-level thing on the propers
   * page and a part of the Mass inside the Ordinary's frame, where the sections
   * of the rite stand above it. A page that set every heading at h3 whatever it
   * was nested in would tell a reader moving by headings that the Introit and
   * "The Priest at the Foot of the Altar" are peers, which they are not.
   */
  function renderProper(proper, bible, fragments, options) {
    const bundle = fragments && fragments.fragments ? fragments : null;
    const companion = bundle && bundle.companion;
    if (bundle) fragments = bundle.fragments;
    const held = options && options.nameExecution && namedOtherwise(proper, options.nameExecution)
      ? Object.assign({}, options, {nameExecution: null}) : options || {};
    // The adapter leaves out the words unsaid on the day, or gives the book's
    // rubric about them where no day is known.
    const unsaid = held.unsaid || {};
    if (unsaid.proper) proper = unsaid.proper;
    // On a dated page the year is known, and its reading stands as any other.
    const yearly = held.dated && held.cycle && !proper.text && !(proper.citations || []).length &&
      cycleKeysOf(proper).indexOf(held.cycle) >= 0 && cycleOf(proper, held.cycle);
    if (yearly) {
      proper = Object.assign({}, proper, yearly,
        { source: yearly.source || proper.source, coverage: yearly.coverage || proper.coverage, cycles: null, weekday_cycles: null });
    }
    const numbering = held.numbering || null;
    const level = held.heading || 'h3';
    const under = 'h' + Math.min(6, Number(String(level).slice(1) || 3) + 1);
    const section = el('section', 'proper');

    const plain = proper.heading && !proper.heading.said && proper.heading.text;
    const label = held.partName || plain || proper.name;
    const name = massPartName(label || 'Proper', held.orations);
    const heading = el(level, 'proper-name', name);
    if (held.orations === 'es' && label && name !== label) heading.lang = 'es';
    // "Vigil Mass", "Mass at Dawn" — the form this proper belongs to, where a
    // day carries more than one.
    if (held.partOf) heading.appendChild(titleNode('span', held.partOf, 'proper-form proper-owner', true));
    else if (proper.form) heading.appendChild(el('span', 'proper-form', proper.form));

    // The reference belongs beside the name, not on a line of its own: one
    // heading says what this proper is and where it comes from. Segments stay
    // together in that one reference, since they are one passage.
    const refs = (proper.citations || []).map((citation) => citation.ref).filter(Boolean);
    if (refs.length) {
      const reference = el('span', 'proper-ref', refs.join('; '));
      // The psalm numbering those references are written in, inside the
      // reference so it travels and is removed with it. One proper's citations
      // share one numbering (its own, else its Missal's), so it is said once;
      // the citations below print no reference line of their own.
      const written = (proper.citations || []).map(psalmNumberingLabel).find(Boolean);
      if (written) reference.appendChild(el('span', 'citation-numbering', written));
      heading.appendChild(reference);
    }
    if (proper.part_title) section.appendChild(partTitle(proper.part_title, level));
    section.appendChild(heading);
    const consultation = proper.source_consultation;
    const frameNote = consultation ? {text: consultation.note, url: consultation.url} : held.frameNote;
    if (frameNote) {
      const parts = noteParts(frameNote.text);
      if (parts.direction) section.appendChild(el('p', 'rite-direction', parts.direction));
      if (parts.remark) section.appendChild(el('p', 'composed-note', parts.remark));
      const page = plainNote(parts.page);
      if (page || frameNote.url) {
        const note = el('p', 'composed-note printed-page-note', page);
        if (frameNote.url) {
          note.append(page ? ' ' : '');
          const link = el('a', 'missal-rite-source', 'View the printed page');
          pointTo(link, frameNote.url);
          if (consultation) link.title = [bookLabel(consultation.edition_label), plainNote(consultation.locus)].filter(Boolean).join(' · ');
          note.appendChild(link);
        }
        section.appendChild(note);
      }
    }
    const direction = unsaid.rubric || proper.direction;
    if (direction) {
      const wanted = held.orations || SOURCE_LANGUAGE;
      const langs = held.textDisplay === 'latin-and-selected' && wanted !== SOURCE_LANGUAGE
        ? [SOURCE_LANGUAGE, wanted] : [wanted];
      for (const lang of langs) {
        const rubric = el('i', 'inline-rubric', direction[lang]);
        rubric.lang = lang;
        const line = el('p', 'composed-note');
        const locus = direction.locus || (proper.conditional_spans || [{}])[0].locus;
        if (locus) line.title = plainNote(locus);
        line.appendChild(rubric);
        section.appendChild(line);
      }
    }
    const cue = held.lessonPreparation;
    if (cue) {
      const langs = held.textDisplay === 'latin-and-selected' && held.orations !== 'la'
        ? ['la', held.orations] : [held.orations || 'la'];
      const group = el('div', 'lesson-preparation');
      group.title = plainNote(cue.cueLocus);
      for (const lang of langs) {
        if (!cue.opening[lang]) continue;
        const line = el('p', 'composed lesson-cue');
        line.lang = lang;
        line.appendChild(document.createTextNode(cue.opening[lang]));
        if (cue.kneel) {
          line.appendChild(document.createTextNode(' ' + cue.kneel[lang] + ' '));
          line.appendChild(el('i', 'inline-rubric', cue.silence[lang]));
          line.appendChild(document.createTextNode(' ' + cue.rise[lang]));
        }
        group.appendChild(line);
      }
      section.appendChild(group);
    }


    // The incipit is the passage's own opening words, so printing it above the
    // passage says the same thing twice. It earns its place only when the words
    // themselves are not shown.
    const selectedCycle = held.cycle && (
      proper.cycles && proper.cycles[held.cycle] ||
      proper.weekday_cycles && proper.weekday_cycles[held.cycle]
    ) || null;
    const latinWithheld = Boolean(
      selectedCycle && selectedCycle.latin && selectedCycle.latin.withheld ||
      proper.latin && proper.latin.withheld
    );
    const showsWords = Boolean(proper.text) || refs.length > 0;
    if (proper.incipit && !showsWords && !latinWithheld) {
      section.appendChild(el('p', 'proper-incipit', proper.incipit));
    }

    // Composed propers — Collects, Secrets, Postcommunions — are not scripture
    // and have no citation to resolve. Where the structure file carries the
    // text, it is shown; where it carries only the incipit, that is said, once
    // and quietly. It is not a failure: the corpus indexes these propers by
    // their opening words and does not hold their bodies.
    const hasOrationState = Boolean(proper.text) ||
      (proper.translations || []).some((translation) => translation && translation.text) ||
      (proper.unavailable_translations || []).concat(proper.untranslated || []).some(function (row) {
        return proper.source !== 'scripture' || !row.target || row.target.extent !== 'body' ||
          (languageBodyTargetMatches(proper, row) && row.lang === held.orations);
      }) ||
      Boolean(proper.latin && proper.latin.withheld) ||
      properBodyUnavailable(proper);
    let missalTextShown = false;
    if (hasOrationState) {
      const oration = renderOrationState(section, proper, held, null);
      missalTextShown = Boolean(oration.shown);
      if (!oration.creditsShown) orationCredits(section, oration);
    } else if (proper.incipit && proper.source === 'composed') {
      section.appendChild(
        el('p', 'composed-note',
          'Only the first words of this prayer are given here.')
      );
    }

    if (missalTextShown && /^Introit\b/.test(proper.name || '')) appendRepeatedAntiphon(section, proper, held);

    if (held.orations === 'en' && proper.published_english_source &&
        (!hasOrationState || held.textDisplay !== 'latin-and-selected')) {
      section.appendChild(publishedProperLink(proper));
    }
    // An older printing stands in the column only where the Missal's own Latin
    // is not given; beside it, it is one of the other printings.
    const olderPrintings = [];
    if (proper.historical_sources?.length && (held.orations === 'la' || held.textDisplay === 'latin-and-selected')) {
      const latinSide = section.querySelector('[data-text-language="la"]') || section;
      const given = latinSide.querySelector('.composed[lang="la"]');
      for (const witness of proper.historical_sources || []) {
        if (!witness.text) continue;
        const quote = el('div', 'historical-prayer');
        quote.dataset.historicalPrayer = proper.name;
        quote.appendChild(el('p', 'composed-note', 'Historical Latin · ' + witness.edition_label));
        const body = el('p', 'composed', witness.text);
        body.lang = 'la';
        quote.appendChild(body);
        if (given) olderPrintings.push(quote);
        else latinSide.appendChild(quote);
      }
    }
    if ((proper.historical_sources || []).length || proper.source_comparison) {
      const note = el('details', 'witness-readings');
      note.dataset.historicalSources = proper.name;
      note.appendChild(el('summary', null, 'Other Latin printings'));
      note.append(...olderPrintings);
      for (const witness of proper.historical_sources || []) {
        const paragraph = el('p', 'composed-note');
        const text = el('a', null, 'Read the Latin · ' + witness.edition_label);
        text.href = '../sources/index.html' + window.location.search + '#' + historicalPassageHash(witness);
        const scan = el('a', null, 'View the printed page');
        pointTo(scan, witness.url);
        scan.title = plainNote(witness.locus);
        paragraph.append(text, document.createTextNode(' · '), scan);
        note.appendChild(paragraph);
      }
      if (proper.source_comparison) {
        const comparison = proper.source_comparison;
        const link = el('a', null, 'Compare the ' + comparison.proper + ' in the ' + comparison.edition_short);
        link.href = 'index.html' + window.location.search + '#' + sourceComparisonHash(comparison, bible && bible.id);
        const paragraph = el('p', 'composed-note');
        paragraph.appendChild(link);
        note.appendChild(paragraph);
      }
      section.appendChild(note);
    }
    if ((proper.witness_readings || []).length) {
      const note = el('details', 'witness-readings');
      note.open = held.orations === 'la' || held.textDisplay === 'latin-and-selected';
      note.appendChild(el('summary', null, 'Compare two Latin printings'));
      const list = el('ul');
      proper.witness_readings.forEach(function (witness) {
        const item = el('li');
        const link = el('a', null, witness.edition_label);
        pointTo(link, witness.url);
        link.title = plainNote(witness.locus);
        const reading = el('span', null, witness.reading);
        reading.lang = 'la';
        item.append(link, document.createTextNode(' · '), reading);
        list.appendChild(item);
      });
      note.appendChild(list);
      section.appendChild(note);
    }
    if (proper.published_latin_source && (held.orations === 'la' || held.textDisplay === 'latin-and-selected')) {
      const witness = proper.published_latin_source;
      const link = el('a', 'published-latin-link', 'Read the published Latin text');
      pointTo(link, witness.url);
      link.title = [bookLabel(witness.edition_label), plainNote(witness.locus)].filter(Boolean).join(' · ');
      link.dataset.publishedLatinProper = proper.name;
      section.appendChild(link);
    }
    if (held.structure && held.eventId &&
        ['Collect', 'Prayer over the Offerings', 'Prayer after Communion'].includes(proper.name)) {
      const [kind, edition, owner] = held.eventId.split('/');
      if (kind === 'proper' && edition === 'postconciliar') {
        const mass = held.structure.masses.find(row => row.key === owner);
        const form = proper.form_id || 'main';
        if (!proper.text && (held.orations === 'la' || held.textDisplay === 'latin-and-selected')) {
          const latin = missalWitnessLinks(mass, form).find(link => link.scope === 'form' && link.language === 'la');
          if (latin) {
            const link = el('a', 'published-latin-link', 'Read the Latin Mass texts');
            pointTo(link, latin.url);
            link.title = [bookLabel(latin.edition_label), plainNote(latin.locus)].filter(Boolean).join(' · ');
            section.appendChild(link);
          }
        }
        if (held.orations === 'en') {
          const witness = prayerWitness(mass, form, proper.name);
          if (witness) section.appendChild(publishedPrayerLink(witness));
        }
      }
    }

    const citations = proper.citations || [];
    // One quiet claim before the passages it qualifies, never a note per verse.
    const claim = citations.some(function (citation) {
      const role = citationReadingRole(citation, proper.source);
      return !role || role.kind === 'embedded-quotation' && !missalTextShown;
    }) ? citationClaim(proper, null, proper.source, missalTextShown, companion ? null : bible, held.orations) : null;
    const cited = citationHost(section, proper.source === 'mixed' && missalTextShown, bible, companion);
    if (claim) cited.of().appendChild(nameClaimedBibles(claim, bible, companion));
    for (const citation of citations) {
      appendProperCitation(cited.of(citation.reading_role), citation, proper.source, missalTextShown,
        bible, fragments, numbering, companion);
    }
    cited.close();

    // A cycle-varying proper reads differently in each year of the lectionary.
    // The structure file keeps the years apart, and so does this: merging them
    // would hand the reader three readings with no way to tell which is this
    // year's. A year may carry composed words instead of, or beside, a reading.
    //
    // `options.cycle` narrows it to the one year the caller is showing, which is
    // what a page that knows the date wants; without it every year is shown,
    // which is what a page that knows only the Mass wants.
    const cycleKeys = held.cycle
      ? cycleKeysOf(proper).filter((key) => key === held.cycle)
      : cycleKeysOf(proper);
    for (const key of cycleKeys) {
      const cycle = cycleOf(proper, key);
      const block = el('div', 'cycle');
      block.appendChild(el(under, 'cycle-name', cycleLabel(key)));
      let cycleTextShown = false;
      if (cycle.text || cycle.translations.some((translation) => translation && translation.text) ||
          cycle.unavailable_translations.length || cycle.untranslated.length ||
          (cycle.latin && cycle.latin.withheld) || properBodyUnavailable(cycle)) {
        cycleTextShown = Boolean(
          renderOrationState(block, cycle, held, 'for this cycle', proper.source).shown);
      }
      const cycleClaim = cycle.citations.some(function (citation) {
        const role = citationReadingRole(citation, cycle.source || proper.source);
        return !role || role.kind === 'embedded-quotation' && !cycleTextShown;
      }) ? citationClaim(cycle, proper, cycle.source || proper.source, cycleTextShown, companion ? null : bible, held.orations) : null;
      const cycleCited = citationHost(block, (cycle.source || proper.source) === 'mixed' && cycleTextShown, bible, companion);
      if (cycleClaim) cycleCited.of().appendChild(nameClaimedBibles(cycleClaim, bible, companion));
      for (const citation of cycle.citations) {
        appendProperCitation(cycleCited.of(citation.reading_role), citation, cycle.source || proper.source, cycleTextShown,
          bible, fragments, numbering, companion, true);
      }
      cycleCited.close();
      section.appendChild(block);
    }

    if (!hasOrationState && !proper.incipit && !citations.length && !cycleKeys.length) {
      section.appendChild(notice('this proper carries neither a citation nor a text.'));
    }

    if (held.orationGroups && held.orationGroups.length) {
      appendOrationGroups(section, held.orationGroups, held.eventId, held.structure,
        bible, fragments, held);
    }
    if (held.orationContext) {
      const context = el('p', 'composed-note unit-absence inseparable-oration-context',
        orationContextText(held.orationContext));
      context.setAttribute('role', 'note');
      context.dataset.unitAbsence = 'unresolved:inseparable-oration-assembly';
      section.appendChild(context);
    }
    return section;
  }

  function orationContextText(context) {
    if (!context || context.kind !== 'inseparable-use-context-unresolved') {
      throw new Error('invalid inseparable oration use context');
    }
    return 'In the Mass of the day this prayer is joined to another under one ending (RG 110). ' +
      'This page has no date and does not settle which Mass is said, so it shows the prayer alone. The page of the day joins them.';
  }

  /** The first shown text under `root` that still has an N. for the priest to
   *  fill. A commemoration inside it says so for itself. */
  function leavesName(root) {
    return Array.from(root.querySelectorAll('.composed')).find(function (body) {
      const other = body.closest('details, .commemorated-oration');
      return (!other || !root.contains(other)) && /(?<!\p{L})N(?!\p{L}|\.\s*S\.)/u.test(wordsOf(body));
    });
  }

  /** Render exact separately attributed bodies, never a synthesized prayer. */
  function appendOrationGroups(section, groups, eventId, structure, bible, fragments, options) {
    (groups || []).forEach(function (group) {
      if (group.count !== 1 || !Array.isArray(group.members) ||
          (group.kind === 'inseparable' ? group.members.length !== 2 :
            ['commemoration', 'seasonal'].includes(group.kind) ? group.members.length !== (group.absent ? 0 : 1) : true)) {
        throw new Error('invalid counted oration presentation');
      }
      const wrapper = el('div', group.kind === 'inseparable' ? 'inseparable-oration-group' : 'commemorated-oration');
      wrapper.dataset.orationCount = '1';
      wrapper.dataset.orationBasis = group.locus;
      if (group.conclusion_group) wrapper.dataset.conclusionGroup = String(group.conclusion_group);
      if (group.execution && (group.execution.unresolved || []).indexOf('intermediate-conclusion-spans-unbound') >= 0 && group.position === 2) {
        const absence = el('p', 'composed-note unit-absence oration-execution-absence',
          'One ending is said for all of these commemorations. Each prayer is shown with the ending cue its book prints.');
        absence.dataset.unitAbsence = 'unresolved:oration-execution-boundaries';
        wrapper.appendChild(absence);
      }
      if (group.execution && (group.execution.unresolved || []).indexOf('source-name-placeholder-unbound') >= 0) {
        const absence = el('p', 'composed-note unit-absence oration-execution-absence',
          group.members.some(function (member) { return member.nameExecution && member.nameExecution.state === 'name-bound'; })
            ? 'The name is put in the English only; the Latin keeps N.' : 'The book prints N. where the name is said.');
        absence.dataset.unitAbsence = 'unresolved:oration-source-name';
        wrapper.appendChild(absence);
      }
      group.members.forEach(function (member) {
        if (member.id === eventId) return;
        const hook = (member.sourceHooks || []).find(function (one) { return one.kind === 'proper-structure'; });
        const owner = hook && structure && (structure.masses || []).find(function (one) {
          return hook.id.slice(0, hook.id.lastIndexOf('/')) === structure.calendar + '/' + one.key;
        });
        const proper = owner && owner.propers[Number(hook.id.slice(hook.id.lastIndexOf('/') + 1)) - 1];
        if (!proper) throw new Error('inseparable prayer has no exact production owner: ' + member.id);
        const level = Number(String(options.heading || 'h3').slice(1)) || 3;
        const rendered = renderProper(proper, bible, fragments, Object.assign({}, options, {
          // What the page knows of the Mass's own prayer says nothing of this one.
          orationGroups: null, unsaid: null, partName: null, partOf: null, frameNote: null,
          executionSource: member.executionSource || null, nameExecution: member.nameExecution || null,
          conclusionExecution: member.conclusionExecution || null, heading: 'h' + Math.min(6, level + 1),
          commemorated: group.kind === 'commemoration'
        }));
        const title = rendered.querySelector('.proper-name');
        if (title && member.of_name) {
          title.textContent = (group.alternative ? (SPANISH ? 'O bien: ' : 'Or: ') : '') +
            (group.ending ? group.slot : proper.heading && !proper.heading.said ? proper.heading.text : proper.name) + ' — ';
          title.appendChild(nameNode(member.of_name, options.orations, 'proper-of'));
        }
        const before = [];
        if (group.ending) {
          if (group.private_only) before.push(SPANISH ? 'Solo en la Misa privada, no en la cantada ni en la conventual.' : group.private_only);
          if (group.position === 2 && group.slot !== 'Secret') {
            before.push(SPANISH ? 'Se dice de nuevo «Oremos».' : '“Let us pray” is said again.');
          }
        }
        if (before.length) {
          const rule = el('p', 'rite-direction', before.join(' '));
          if (title) title.after(rule);
          else rendered.prepend(rule);
        }
        wrapper.appendChild(rendered);
        if (group.kind === 'seasonal') {
          if (group.name_note && leavesName(rendered)) wrapper.appendChild(el('p', 'composed-note', group.name_note));
        } else if (leavesName(rendered)) {
          wrapper.appendChild(el('p', 'composed-note', SPANISH ? 'En lugar de N. se dice el nombre del santo.'
            : 'In place of N. the name of the saint is said.'));
        }
      });
      if (group.ending) {
        if (group.absent) {
          const line = el('p', 'composed-note unit-absence');
          line.dataset.unitAbsence = 'unresolved:commemoration-' + group.absent;
          line.append(group.slot + ' — ', nameNode(group.of_name, options.orations, null), group.absent === 'free' ? '.' : group.absent === 'said-already'
            ? (SPANISH ? '. Esta oración ya se ha dicho en esta Misa. El Misal manda tomar otra del Común o del propio.'
              : '. This prayer was already said in this Mass. The Missal has another taken from the Common or the proper.')
            : (SPANISH ? '. Esta oración aún falta en esta edición.' : '. This edition does not hold this prayer yet.'));
          wrapper.appendChild(line);
        }
        const notes = [];
        if (group.absent && group.private_only) {
          notes.push(SPANISH ? 'Solo en la Misa privada, no en la cantada ni en la conventual.' : group.private_only);
        }
        if (group.absent || group.alternative) {
          // The line above, or the first of the two prayers, has already said it.
        } else if (group.ending === 'not-said') {
          notes.push(SPANISH ? 'Aquí no se dice la conclusión: sigue enseguida la oración siguiente.'
            : 'Its ending is not said: the next prayer follows at once.');
        } else if (group.position > 2) {
          notes.push(SPANISH ? 'Su conclusión cierra también las oraciones anteriores, desde la segunda.'
            : 'Its ending also closes the prayers before it, from the second on.');
        }
        if (notes.length) wrapper.appendChild(el('p', 'rite-direction', notes.join(' ')));
        section.appendChild(wrapper);
        return;
      }
      if (group.kind === 'inseparable') {
        const second = /^a second\b/.test(group.conclusion || '');
        wrapper.prepend(el('p', 'rite-direction inseparable-oration-note', SPANISH
          ? 'Estas dos oraciones se dicen con una sola conclusión' + (second ? ', la segunda.' : '.')
          : 'These two prayers are said under one ending' + (second ? ', the second of this Mass.' : '.')));
      } else wrapper.appendChild(el('p', 'composed-note commemoration-conclusion-note', 'This prayer is said under the second ending.'));
      section.appendChild(wrapper);
    });
  }

  /**
   * The one line a Mass gets when its formulary is not compiled.
   *
   * Small, quiet, and singular. It must not read as a failure — nothing failed —
   * and it must not let a reader conclude the Mass is short: the day is kept and
   * its propers are appointed, and what is missing is this repository's
   * transcription of them.
   */
  function uncompiledNote(mass) {
    const node = el('p', 'uncompiled');
    node.appendChild(el('span', 'uncompiled-mark', 'Not yet transcribed'));
    node.appendChild(document.createTextNode(
      'This missal keeps the day and appoints its Mass; the propers of it are not ' +
      'in this repository yet' +
      (mass && mass.registry ? ' (registry ' + mass.registry + ')' : '') + '.'));
    return node;
  }

  /* ------------------------------------------------------------------------
   * Composing the page a reader reads
   *
   * The renderers above state every fact beside every unit, because each unit
   * must stand alone in Study, in Compare, in the terminal and in a test. Set
   * one after another down a whole Mass, the same facts drown the words: three
   * hundred language labels and a paragraph of copyright law inside a prayer.
   *
   * So the finished page is composed once, here, for both entrances. NOTHING IS
   * REMOVED. A fact that repeats is said in full where it first applies and
   * marked where it applies again; a rights notice stays beside its words behind
   * one press; and each full sentence stays in the document and in the
   * accessibility tree. Which of these a mode shows is the stylesheet's decision
   * (`reader-instrument.css`): Study and Compare keep every label in full.
   *
   * It reads only what the renderers wrote and may run twice without harm.
   * --------------------------------------------------------------------- */

  // Matter set around the words, and never part of them.
  const PAGE_FURNITURE = '.visually-hidden, .composed-label, .speaker-tag, .cue-mark, ' +
    '.ordinary-locus, .proper-ref, .verse-num, .vr-mark, .text-side-label, .inline-rubric';

  // A text on a qualified basis carries its notice open beside it: the record
  // that admits it (holy-see-twenty-year-term-rights-v1.toml, [admission.notices])
  // asks for that. Only our own "not approved" line is folded.
  const QUALIFIED_NOTICE = /\bqualified basis\b/;

  /**
   * What a witness is, in words a reader uses. The record's own terms stay on
   * the side as data. A Latin text whose relation to the target edition is open
   * but which was read against its printing carries no warning: that check, and
   * what it covers, stands in the page's note on its texts.
   */
  function plainRelation(language, relationship, rights, collation) {
    const latin = language === SOURCE_LANGUAGE;
    const ours = rights === 'project-created';
    switch (relationship) {
      case 'exact-target': return 'Missal text';
      case 'own':
        if (!ours) return 'Missal text';
        return latin ? 'edited by Triptych from older printings' : 'Triptych study translation';
      case 'historical-antecedent':
      case 'antecedent':
        // The antecedent may be the source this project translated from.
        if (ours) return latin ? 'edited by Triptych from older printings' : 'Triptych study translation';
        return latin ? 'older printing' : 'older translation';
      case 'historical-latin-projection': return 'older printing';
      case 'original-study-translation': return 'Triptych study translation';
      case 'study-translation': return ours ? 'Triptych study translation' : 'study translation';
      case 'bible-reconstruction': return 'from the Bible';
      case 'derived-name-execution': return 'older translation, with the name supplied';
      case 'historical-template-quotation': return 'older translation';
      case 'execution-petition-only': return 'older translation';
      case 'unresolved':
        if (ours) return latin ? 'edited by Triptych from older printings' : 'Triptych study translation';
        return !latin ? 'older translation' : collation === 'collated' ? '' : 'wording not verified';
      default: return relationship ? 'source not classified' : '';
    }
  }

  const SPANISH_PLAIN_RELATIONS = Object.freeze({
    'Missal text': 'texto del Misal',
    'edited by Triptych from older printings': 'editado por Triptych según impresos antiguos',
    'Triptych study translation': 'traducción de estudio de Triptych',
    'older printing': 'impreso antiguo',
    'older translation': 'traducción antigua',
    'study translation': 'traducción de estudio',
    'from the Bible': 'de la Biblia',
    'older translation, with the name supplied': 'traducción antigua, con el nombre añadido',
    'older translation, petition only': 'traducción antigua, solo la petición',
    'wording not verified': 'texto sin verificar',
    'source not classified': 'fuente sin clasificar'
  });

  /** The same words in the page's own language. */
  function readerRelation(language, relationship, rights, collation) {
    const plain = plainRelation(language, relationship, rights, collation);
    return SPANISH && plain ? SPANISH_PLAIN_RELATIONS[plain] || plain : plain;
  }

  /** Words without case, accent, ligature or point, for comparing openings. */
  function openingWords(text) {
    return String(text || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '')
      .replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/j/g, 'i').replace(/&c\.?/g, ' ')
      .replace(/[^\p{L}\p{N}]+/gu, ' ').trim().split(' ').filter(Boolean);
  }

  /** Whether a heading only says again the words that stand under it. */
  function repeatsOpening(heading, text, whole) {
    const title = openingWords(heading);
    const words = openingWords(text);
    if (!title.length) return false;
    // A printed Ant., V., R. or P. opens the line but is not one of its words.
    while (words.length && /^(?:ant|[vrps])$/.test(words[0]) && words[0] !== title[0]) words.shift();
    let same = 0;
    while (same < title.length && title[same] === words[same]) same += 1;
    // An incipit may pass over a word of the text; three words identify it.
    return same === title.length || (!whole && same >= 3);
  }

  // The parts of the Mass that every missal calls by name. Their incipit is
  // their title, so it stays, once, even above the same words.
  const NAMED_PART =
    /^(?:Kyrie(?:,? eleison)?|Gloria in excelsis(?: Deo)?|Credo|Sanctus|Pater noster|Agnus Dei|Confiteor)(?![\p{L}])/iu;

  /** The words of a rendered node, without the furniture set around them. */
  function wordsOf(node) {
    let said = '';
    (function walk(one) {
      if (one.nodeType === 3) { said += one.nodeValue; return; }
      if (one.nodeType !== 1 || one.matches(PAGE_FURNITURE)) return;
      if (/^(?:BR|P|DIV|SECTION)$/.test(one.nodeName)) said += ' ';
      Array.from(one.childNodes).forEach(walk);
    }(node));
    return said;
  }

  function wordNodes(node) {
    const found = [];
    (function walk(one) {
      if (one.nodeType === 3) { if (one.nodeValue.trim()) found.push(one); return; }
      if (one.nodeType === 1 && !one.matches(PAGE_FURNITURE)) Array.from(one.childNodes).forEach(walk);
    }(node));
    return found;
  }

  /** Set [start, end) of one text node inside a span; the text is unchanged. */
  function wrapWords(node, start, end, className) {
    const match = start > 0 ? node.splitText(start) : node;
    const rest = match.nodeValue.length > end - start ? match.splitText(end - start) : null;
    const span = el('span', className);
    match.parentNode.replaceChild(span, match);
    span.appendChild(match);
    return rest;
  }

  // The capitals a compositor sets after a drop initial: "BESTIR, O Lord",
  // "WE BESEECH Thee", "PRæceptis". Two capitals at least, from the first word.
  const OPENING_CAPITALS =
    /^([^\p{L}]*)(\p{Lu}(?:\p{Lu}+(?:[ \u00a0]\p{Lu}{2,})*|(?:[ \u00a0]\p{Lu}{2,})+))(?!\p{Lu})/u;

  function dressOpening(body) {
    if (body.querySelector('.opening-capitals')) return;
    const node = wordNodes(body)[0];
    const found = node && OPENING_CAPITALS.exec(node.nodeValue);
    if (!found) return;
    const after = wordsOf(body).trim().slice(found[0].trim().length);
    // A text wholly in capitals is set so on purpose (HOC EST ENIM CORPUS
    // MEUM), and "III." is a number.
    if (!/\p{Ll}/u.test(after) || (/^[IVXLCDM]+$/.test(found[2]) && /^\s*\./.test(after))) return;
    // The first letter keeps its height, as the initial it stands for did.
    wrapWords(node, found[1].length + 1, found[0].length, 'opening-capitals');
  }

  function dressCrosses(body) {
    wordNodes(body).forEach(function (node) {
      if (node.parentNode.className === 'cross-mark') return;
      let held = node;
      while (held) {
        const at = held.nodeValue.search(/[✠✝☩]/);
        if (at < 0) return;
        held = wrapWords(held, at, at + 1, 'cross-mark');
      }
    });
  }

  /** One press shows the whole note; the note itself is moved, never reworded. */
  function foldNote(note, className, summary, open) {
    if (note.closest('details')) return null;
    const details = el('details', className);
    details.setAttribute('data-copy', 'skip');
    if (open) details.setAttribute('open', '');
    const head = el('summary', null, summary);
    head.lang = SPANISH ? 'es' : 'en';
    details.appendChild(head);
    note.parentNode.insertBefore(details, note);
    details.appendChild(note);
    return details;
  }

  /** The language and witness of each column, said when it changes. */
  function composeLabels(root) {
    const last = {};
    const repeated = new Map();
    root.querySelectorAll('.text-side').forEach(function (side) {
      const label = side.querySelector(':scope > .text-side-label');
      if (!label) return;
      const language = side.getAttribute('data-text-language');
      const scripture = side.classList.contains('scripture-side');
      const held = side.getAttribute('data-text-availability');
      const stream = language + (scripture ? '/scripture' : '/text');
      const said = scripture ? side.getAttribute('data-bible-edition')
        : (label.querySelector('.text-side-relation') || {}).textContent || '';
      const absent = !scripture && held && held !== 'held';
      // An absent side names itself in its own notice and changes nothing.
      const repeats = absent ? stream in last : last[stream] === said;
      repeated.set(side, repeats);
      if (!absent) last[stream] = said;
    });
    // The page says it at the first such text and lists the others at its head.
    root.querySelectorAll(UNCHECKED_LATIN).forEach(function (words, index) {
      words.toggleAttribute('data-said-above', index > 0);
    });
    // Facing columns keep their first lines level: both are named, or neither.
    repeated.forEach(function (repeats, side) {
      const row = Array.from(side.parentNode.children).filter(function (one) { return repeated.has(one); });
      side.toggleAttribute('data-label-repeats', row.every(function (one) { return repeated.get(one); }));
    });
  }

  // The label of a Latin text whose words were not read against its printing.
  const UNCHECKED_LATIN = '.text-side[data-text-language="la"][data-text-relationship="unresolved"]' +
    ':not([data-text-collation="collated"], [data-text-rights="project-created"]) > .text-side-label > .text-side-relation';

  // What one text of the Order of Mass is; one with no counterpart in the Missal warns at the text.
  const ORDINARY_NOTES = '.ordinary-reading-note:not([data-no-counterpart])';

  const listed = function (names, and) {
    return names.length < 2 ? names.join('') : names.slice(0, -1).join(', ') + ' ' + and + ' ' + names[names.length - 1];
  };

  /** The Mass part a note stands under, with the saint a commemoration names. */
  function partOf(node) {
    const proper = node.closest('.proper');
    const heading = proper && proper.querySelector(':scope > .proper-name');
    if (!heading) return '';
    return Array.from(heading.childNodes).filter(function (one) {
      return !(one.classList && one.classList.contains('proper-ref'));
    }).map(function (one) { return one.textContent; }).join('').replace(/\s+/g, ' ').trim();
  }

  /** Equal notes of one kind, gathered: each text with the parts it stands under. */
  function gathered(root, selector, key) {
    const found = new Map();
    root.querySelectorAll(selector).forEach(function (node) {
      const words = key ? key(node) : node.textContent;
      if (!found.has(words)) found.set(words, {words: words, node: node, parts: []});
      const part = partOf(node);
      const held = found.get(words).parts;
      if (part && held.indexOf(part) < 0) held.push(part);
    });
    return Array.from(found.values()).sort(function (a, b) { return b.parts.length - a.parts.length; });
  }

  /**
   * What the page's texts are taken from, one line for each book or printing.
   * The most frequent stands alone; any other names the parts it supplies.
   */
  function sourceLines(root, spanish) {
    const lines = [];
    const line = function (parts, text) {
      const item = el('li');
      if (parts) item.appendChild(el('span', 'source-parts', parts.join(', ') + ': '));
      item.appendChild(document.createTextNode(text));
      lines.push(item);
      return item;
    };
    gathered(root, '.translation-credits[data-translation-book]', function (credits) {
      const note = credits.querySelector('.translation-qualification');
      return credits.getAttribute('data-translation-book') + '\n' + (note ? note.textContent : '');
    }).forEach(function (book, index) {
      const said = book.words.split('\n');
      const item = line(index && book.parts, said[0] + (said[1] ? '. ' + said.slice(1).join('\n') : ''));
      const source = book.node.getAttribute('data-translation-source');
      if (/^edition\.[a-z0-9_.-]+$/i.test(source || '')) {
        const link = el('a', null, spanish ? 'Biblioteca de fuentes' : 'Source Library');
        link.href = '../sources/#edition=' + encodeURIComponent(source);
        item.append(' ', link);
      }
    });
    gathered(root, '.translation-wording').forEach(function (note) { line(note.parts, note.words); });
    const latin = gathered(root, '[data-target-witness-context]');
    latin.forEach(function (note, index) { line(index && note.parts, note.words); });
    const unchecked = gathered(root, UNCHECKED_LATIN, function () { return ''; })[0];
    if (unchecked && unchecked.parts.length) line(unchecked.parts, spanish
      ? 'latín sin cotejar todavía con el impreso.' : 'Latin wording not yet checked against a printing.');
    const pages = Array.from(root.querySelectorAll('.printed-page-note a[href]'));
    if (pages.length) {
      const item = line(null, spanish ? 'Páginas impresas: ' : 'Printed pages: ');
      pages.forEach(function (page, index) {
        const link = el('a', null, partOf(page));
        link.href = page.href;
        link.title = page.title;
        item.append(index ? ', ' : '', link);
      });
    }
    [['.execution-source-apparatus', 'the English book prints an ending of its own, which is not said here. Study shows the prayer as printed.'],
      ['.name-execution-apparatus', 'the English book prints N. where the name is said. Study shows the prayer as printed.']].forEach(function (one) {
      const units = gathered(root, one[0], function () { return ''; })[0];
      if (units) line(units.parts, one[1]);
    });
    if (root.querySelector('.conclusion-execution')) {
      line(null, 'Where the books print only the first words of a prayer’s ending, the ending is written out in full. Study shows the printed form.');
      const ours = gathered(root, '[data-ending-origin="project"]')[0];
      if (ours) line(ours.parts, 'The English of the ending is this project’s own study translation.');
    }
    return lines;
  }

  /** What each text of the Order of Mass is, folded below the books. */
  function ordinaryNotes(root, spanish) {
    const notes = gathered(root, ORDINARY_NOTES);
    if (!notes.length) return [];
    const each = el('details', 'text-note');
    each.appendChild(el('summary', null, spanish ? 'El Ordinario, texto por texto' : 'The Order of Mass, text by text'));
    const list = el('ul');
    notes.forEach(function (note) {
      const latin = note.node.getAttribute('data-text-language') === SOURCE_LANGUAGE && !/^Latin\b/.test(note.words)
        ? languageName(SOURCE_LANGUAGE) : '';
      const of = [note.parts.join(', '), latin].filter(Boolean).join(' · ');
      list.appendChild(el('li', null, (of ? of + ': ' : '') + note.words));
    });
    each.appendChild(list);
    return [each];
  }

  /** The books the page's translations come from, and what they are not. */
  function booksSentence(root, spanish) {
    const found = gathered(root, '[data-translation-book]', function (credits) {
      return credits.getAttribute('data-translation-book');
    });
    if (!found.length) return '';
    const names = found.map(function (one) { return one.words.replace(/^Triptych study\b/, 'Triptych’s own study').replace(/^(?=Daily|Little)/, spanish ? '' : 'the '); });
    if (names.length > 3) names.splice(2, names.length, spanish ? 'otros libros' : 'other books');
    const language = languageName((found[0].node.closest('[data-text-language]') || found[0].node).getAttribute('data-text-language') || 'en');
    if (spanish) return 'Las oraciones se toman de ' + listed(names, 'y') + '.';
    // A rightsholder's text keeps its own words about what it is.
    const unapproved = found.every(function (one) {
      return ['public-domain', 'qualified-public-domain', 'project-created'].includes(one.node.getAttribute('data-translation-rights'));
    });
    return 'The ' + language + ' of the prayers and chants is from ' + listed(names, 'and') +
      (unapproved ? ', not approved for liturgical use.' : '.');
  }

  /**
   * Texts of the Missal that are not here but have a link to where they stand.
   * The page says so once; at the text the link is enough.
   */
  function elsewhereSentence(root) {
    const closed = [];
    const pending = [];
    let prayers = true;
    root.querySelectorAll('.proper').forEach(function (proper) {
      const absences = Array.from(proper.querySelectorAll('.unit-absence[data-unit-absence]:not([lang="es"])'));
      const links = proper.querySelectorAll('.published-prayer-link, .published-latin-link, .january-missal-source');
      if (!absences.length || !links.length || proper.querySelector('.composed, .passage') || proper.querySelector('.proper')) return;
      // Paper prints the address, for it has nothing else to give of this text.
      links.forEach(function (link) { link.setAttribute('data-only-here', ''); });
      absences.forEach(function (note) {
        note.getAttribute('data-unit-absence').split(' ').forEach(function (one) {
          const pair = one.split(':');
          const list = pair[1] === 'not-publishable' ? closed : pending;
          const name = languageName(pair[0]);
          if (list.indexOf(name) < 0) list.push(name);
        });
        (note.closest('.text-pair') || note.closest('.text-side') || note).setAttribute('data-said-above', '');
      });
      prayers = prayers && /Collect|Prayer/.test(partOf(proper.firstElementChild));
    });
    if (!closed.length && !pending.length) return '';
    return 'This Missal’s ' + (prayers ? 'own prayers' : 'other texts') + [
      closed.length ? ' may not be published here in ' + listed(closed, 'or') : '',
      pending.length ? ' are not given here in ' + listed(pending, 'or') + ' yet' : ''
    ].filter(Boolean).join(' and') + '. Each has a link to a place where it can be read.';
  }

  /** Where the page's words come from: said once at its head, marked at each unit. */
  function composeSources(root) {
    const names = [];
    let language = 'en';
    let marked = 0;
    root.querySelectorAll('.unit-claim[data-unit-claim="bible-reconstruction"][data-unit-bible]')
      .forEach(function (claim) {
        const owner = claim.parentNode;
        const refs = owner.classList.contains('cycle')
          ? owner.querySelectorAll('.citation-ref')
          : owner.querySelectorAll(':scope > .proper-name > .proper-ref');
        if (!refs.length) return;
        claim.getAttribute('data-unit-bible').split('|').forEach(function (name) {
          const short = name.replace(/\s*\([^()]*\)\s*$/, '');
          if (names.indexOf(short) < 0) names.push(short);
        });
        refs.forEach(function (ref) {
          ref.setAttribute('data-claim-mark', '');
          ref.title = claim.textContent;
        });
        claim.setAttribute('data-claim-marked', '');
        if (claim.lang === 'es') language = 'es';
        marked += 1;
      });
    root.querySelectorAll(':scope > .scripture-basis, :scope > .scripture-basis-more')
      .forEach(function (old) { old.remove(); });
    const spanish = language === 'es' || !!root.querySelector('.translation-credits[lang="es"]');
    const said = [];
    if (marked) {
      const called = listed(names.map(function (name) {
        return spanish || /^the /i.test(name) ? name : 'the ' + name;
      }), spanish ? 'y' : 'and');
      said.push(spanish
        ? 'El texto bíblico se toma de ' + called + '; puede diferir del Misal y del Leccionario.'
        : 'Scripture is set from ' + called + '; the Missal’s own wording may differ.');
    }
    const books = booksSentence(root, spanish);
    if (books) said.push(books);
    const elsewhere = elsewhereSentence(root);
    if (elsewhere) said.push(elsewhere);
    const lines = sourceLines(root, spanish).concat(scriptureEditions(root));
    const ordinary = ordinaryNotes(root, spanish);
    if (!said.length && !lines.length && !ordinary.length) return;
    const head = [];
    if (said.length) {
      const note = el('p', 'scripture-basis');
      note.setAttribute('role', 'note');
      if (marked) {
        note.appendChild(el('span', 'scripture-basis-mark', '†'));
        note.firstChild.setAttribute('aria-hidden', 'true');
      }
      note.appendChild(document.createTextNode((marked ? ' ' : '') + said.join(' ')));
      head.push(note);
    }
    if (lines.length || ordinary.length) {
      const more = el('details', 'text-note scripture-basis-more');
      more.appendChild(el('summary', null, spanish ? 'Sobre estos textos' : 'About these texts'));
      const list = el('ul');
      list.append(...lines);
      if (lines.length) more.appendChild(list);
      more.append(...ordinary);
      head.push(more);
    }
    head.forEach(function (node) {
      node.lang = spanish ? 'es' : 'en';
      node.setAttribute('data-copy', 'skip');
    });
    root.prepend(...head);
  }

  /**
   * How each Bible on the page numbers, and where its number for a passage is
   * not the Missal's: gathered once here, and marked where it stands so that
   * the reading need not repeat it on screen.
   */
  function scriptureEditions(root) {
    const said = new Set();
    root.querySelectorAll('.text-side > .scripture-edition').forEach(function (line) {
      line.setAttribute('data-said-above', '');
      said.add(line.textContent);
    });
    root.querySelectorAll('.citation-ref-recast-only').forEach(function (line) {
      // Of many readings offered, the head speaks only of those the reader chose.
      if (line.closest('.offer-text')) return;
      line.setAttribute('data-said-above', '');
      const owner = line.closest('.proper');
      const ref = owner && owner.querySelector('.proper-name > .proper-ref');
      const written = ref && ref.querySelector('.citation-numbering');
      said.add((ref ? ref.firstChild.textContent + (written ? ' (' + written.textContent + ')' : '') + ': ' : '') +
        line.textContent);
    });
    return Array.from(said, function (text) { return el('li', null, text); });
  }

  /** In every view, what a book is stands once, folded, where it first supplies a text. */
  function foldSourceNotes(root) {
    const told = new Set();
    root.querySelectorAll('.translation-qualification, [data-target-witness-context]').forEach(function (note) {
      const words = note.textContent;
      note.toggleAttribute('data-told', told.has(words));
      if (told.has(words)) return;
      told.add(words);
      foldNote(note, 'text-note source-note', !note.matches('.translation-qualification') ? 'About this Latin'
        : note.closest('[lang="es"]') ? 'Sobre esta traducción' : 'About this translation');
    });
  }

  /** Ordinary headings that only repeat the line under them, and named parts. */
  function composeIncipits(root) {
    let named = '';
    root.querySelectorAll('.ordinary-element, .ordinary-division').forEach(function (node) {
      if (node.classList.contains('ordinary-division')) { named = ''; return; }
      if (node.classList.contains('is-heading')) { named = openingWords(wordsOf(node)).join(' '); return; }
      const heading = node.querySelector(':scope > .proper-name');
      if (!heading || heading.hasAttribute('data-incipit')) return;
      const title = wordsOf(heading).trim();
      const bodies = Array.from(node.querySelectorAll('.composed'));
      if (!bodies.some(function (body) { return repeatsOpening(title, wordsOf(body)); })) return;
      const part = NAMED_PART.exec(title);
      const key = part && openingWords(part[0])[0];
      // A printed head already names this part, or it was named just above.
      const already = !!key && (' ' + named + ' ').indexOf(' ' + key + ' ') >= 0;
      heading.setAttribute('data-incipit', part && !already ? 'title' : 'repeats-text');
      if (!part) return;
      named = key;
      const first = heading.firstChild;
      if (!already && first && first.nodeType === 3 && first.nodeValue.length > part[0].length) {
        wrapWords(first, part[0].length, first.nodeValue.length, 'incipit-rest');
      }
    });
  }

  /** What N. means, said once, under the first text that has one. */
  function composeOpenNames(root) {
    root.querySelectorAll('.open-name-note').forEach(function (old) { old.remove(); });
    const body = leavesName(root);
    const owner = body && body.closest('.proper, .ordinary-element');
    if (!owner) return;
    let block = body;
    while (block.parentNode !== owner) block = block.parentNode;
    const note = el('p', 'composed-note open-name-note',
      SPANISH ? 'Donde aparece N. se dice un nombre.' : 'Where N. stands, a name is said.');
    note.setAttribute('role', 'note');
    note.setAttribute('data-copy', 'skip');
    block.after(note);
  }

  function composeReading(root) {
    if (!root || typeof root.querySelectorAll !== 'function') return;
    const shell = root.closest('[data-reader-mode]');
    const mode = shell && shell.getAttribute('data-reader-mode');
    const reading = mode === 'read' || mode === 'missal';
    composeLabels(root);
    // One form of the Mass is named under its title, not at every part.
    // The Mass a part is borrowed from is no such form and keeps its name.
    const forms = Array.from(root.querySelectorAll('.proper-name > .proper-form:not(.proper-owner)'));
    if (new Set(forms.map(function (name) { return name.textContent; })).size === 1) {
      forms.forEach(function (name) { name.remove(); });
    }
    composeIncipits(root);
    composeOpenNames(root);
    if (reading) composeSources(root);
    if (mode === 'study') root.querySelectorAll('.cited-passages[data-missal-text-given]').forEach(function (passages) {
      foldNote(passages, 'text-note', SPANISH ? 'El mismo pasaje en la Biblia' : 'The same passage in the Bible');
    });
    foldSourceNotes(root);
    root.querySelectorAll('[data-publication-basis]').forEach(function (note) {
      if (note.getAttribute('data-publication-basis') !== 'project-created' || QUALIFIED_NOTICE.test(note.textContent)) return;
      foldNote(note, 'publication-note', SPANISH ? 'Traducción propia' : 'Our own wording, not approved for Mass', !reading);
    });
    // A note that the Missal prints no such text here warns before the words.
    // Any other note follows them, and names the witness when it changes.
    // Reading, one of each kind stays beside its text; the head of the page lists them all.
    let named = null;
    const kinds = new Set();
    root.querySelectorAll(ORDINARY_NOTES).forEach(function (note) {
      const kind = readerRelation(note.getAttribute('data-text-language'),
        note.getAttribute('data-text-relationship'), note.getAttribute('data-text-rights'));
      const folded = foldNote(note, 'text-note', (SPANISH ? 'Sobre este texto' : 'About this text') +
        (kind && kind !== named ? ': ' + kind : ''), !reading);
      if (folded && kind && kind !== named) folded.setAttribute('data-names-witness', '');
      if (folded && reading) {
        folded.parentNode.appendChild(folded);
        folded.toggleAttribute('data-said-above', kinds.has(kind));
      }
      kinds.add(kind);
      named = kind;
    });
    root.querySelectorAll('.composed, .ordinary-turn-text').forEach(function (body) {
      if (body.classList.contains('ordinary-dialogue')) return;
      dressCrosses(body);
      if (!body.closest('.is-rubric, .is-heading, .is-action, .ordinary-head-rubric')) dressOpening(body);
    });
  }

  /**
   * Compose each reading as it lands. Both controllers end a render by setting
   * `aria-busy="false"` on the one reading landmark, so that is the signal; the
   * observer runs before the browser paints, and a loading line is left alone.
   */
  function installComposition() {
    if (typeof window.MutationObserver !== 'function') return;
    const root = document.getElementById('reader-document');
    if (!root) return;
    const compose = function () {
      if (root.getAttribute('aria-busy') === 'false') composeReading(root);
    };
    new window.MutationObserver(compose).observe(root, { attributes: true, attributeFilter: ['aria-busy'] });
    compose();
    // A printed page cannot be pressed: a rights notice is open on paper.
    let opened = [];
    window.addEventListener('beforeprint', function () {
      root.querySelectorAll('details.publication-note:not([open])').forEach(function (one) {
        one.open = true;
        opened.push(one);
      });
    });
    window.addEventListener('afterprint', function () {
      opened.forEach(function (one) { one.open = false; });
      opened = [];
    });
  }

  /** Prepare the complete route selection before opening browser print.
   * beforeprint itself cannot await a lazy source request. */
  function bindPrint(options) {
    const root = options.root;
    root.classList.add('browser-print-content');
    // A page action (site.css, "Page actions"): at the end of its header,
    // beside the first line under the title.
    const actions = el('div', 'browser-print-actions page-actions');
    const button = el('button', 'page-action page-action--print',
      options.label || (SPANISH ? 'Imprimir selección' : 'Print this selection'));
    button.type = 'button';
    const status = el('p', 'browser-print-status');
    status.setAttribute('role', 'status');
    actions.appendChild(button);
    actions.appendChild(status);
    const host = options.host || root.parentNode;
    host.classList.add('page-actions-host');
    host.appendChild(actions);
    const identity = el('p', 'browser-print-identity');
    const refusal = el('p', 'browser-print-refusal',
      SPANISH ? 'La selección aún no está lista para imprimir. Usen el botón de impresión de la página para cargar y comprobar la selección completa.' :
      'This selection is not ready to print. Use the page’s Print button to load and check the complete selection.');
    root.parentNode.insertBefore(identity, root);
    root.parentNode.insertBefore(refusal, root);
    document.body.classList.add('browser-print-enabled');
    let prepared = false;
    let revision = 0;
    let disclosed = null;

    function ready() {
      return root.isConnected && !root.hidden &&
        root.getAttribute('aria-busy') !== 'true' &&
        (options.ready ? options.ready() : prepared);
    }

    function restore() {
      if (disclosed) {
        for (const [details, wasOpen] of disclosed) details.open = wasOpen;
        disclosed = null;
      }
      document.body.classList.remove('browser-print-blocked');
    }

    window.addEventListener('beforeprint', function () {
      restore();
      document.body.classList.toggle('browser-print-blocked', !ready());
      if (!ready()) return;
      identity.textContent = (options.identity ? options.identity() : document.title) +
        (SPANISH ? ' — Copia impresa desde el navegador. ' : ' — Flowed browser copy. ') + window.location.href;
      disclosed = Array.from(root.querySelectorAll('details'))
        .filter((details) => !details.closest('[hidden]'))
        .map((details) => [details, details.open]);
      for (const [details] of disclosed) details.open = true;
    });
    window.addEventListener('afterprint', restore);
    if (window.matchMedia) {
      const media = window.matchMedia('print');
      const changed = function (event) { if (!event.matches) restore(); };
      if (media.addEventListener) media.addEventListener('change', changed);
      else if (media.addListener) media.addListener(changed);
    }

    button.addEventListener('click', async function () {
      const selected = revision;
      const address = window.location.href;
      button.disabled = true;
      status.textContent = SPANISH ? 'Preparando la selección completa…' : 'Preparing the complete selection…';
      try {
        const result = options.prepare ? await options.prepare() : true;
        if (selected !== revision || address !== window.location.href) {
          throw new Error(SPANISH ? 'La selección cambió. Vuelvan a imprimir la selección actual.'
            : 'The selection changed. Print the current selection again.');
        }
        prepared = result !== false;
        if (!prepared || !ready()) throw new Error(SPANISH ? 'No se pudo cargar la selección completa.'
          : 'The complete selection could not be loaded.');
        status.textContent = '';
        window.print();
      } catch (error) {
        prepared = false;
        status.textContent = (SPANISH ? 'No se puede imprimir. ' : 'Print unavailable: ') + (error.message || error);
      } finally {
        button.disabled = false;
      }
    });
    return {
      invalidate: function () { revision += 1; prepared = false; status.textContent = ''; },
      button: button
    };
  }

  /* ------------------------------------------------------------------------
   * What the pages may use
   * --------------------------------------------------------------------- */

  installComposition();

  return {
    // configuration
    params: PARAMS,
    spanish: SPANISH,
    dataRoot: DATA_ROOT,
    dataPath: dataPath,
    sitePath: sitePath,

    // fetching
    NotFound: NotFound,
    loadJSON: loadJSON,
    loadReaderJSON: loadReaderJSON,
    exists: exists,
    loadChapter: loadChapter,
    fnv1a32: fnv1a32,
    bucketName: bucketName,
    createPackLoader: createPackLoader,
    addInlineFiles: addInlineFiles,
    setInlineNotice: setInlineNotice,
    isInline: function () { return inlineMode; },
    doneBootstrapping: doneBootstrapping,

    // translations
    loadBibles: loadBibles,
    fillBibleSelect: fillBibleSelect,
    bibleMeta: bibleMeta,
    numberingLabel: numberingLabel,
    lociKey: lociKey,
    editionLoci: editionLoci,
    citationNumbering: citationNumbering,
    psalmNumberingLabel: psalmNumberingLabel,

    // loci and fragments
    lociFor: lociFor,
    formatLoci: formatLoci,
    chaptersNeeded: chaptersNeeded,
    fetchFragments: fetchFragments,
    fetchReaderFragments: fetchReaderFragments,

    // propers, shared by both pages that show the text of a Mass
    SOURCE_LANGUAGE: SOURCE_LANGUAGE,
    languageName: languageName,
    massPartName: massPartName,
    useTitles: useTitles,
    titleOf: titleOf,
    titleText: titleText,
    titleNode: titleNode,
    nameNode: nameNode,
    showTitle: showTitle,
    cycleOf: cycleOf,
    cycleKeysOf: cycleKeysOf,
    sundayCycleOf: sundayCycleOf,
    sundayCycleKeysOf: sundayCycleKeysOf,
    weekdayCycleOf: weekdayCycleOf,
    weekdayCycleKeysOf: weekdayCycleKeysOf,
    cycleLabel: cycleLabel,
    citationsOf: citationsOf,
    isPlaceholder: isPlaceholder,
    massIsUncompiled: massIsUncompiled,
    massHasContent: massHasContent,
    orationLanguagesOf: orationLanguagesOf,
    orationLanguageLabel: orationLanguageLabel,
    orationOptionLabel: orationOptionLabel,
    formatLocator: formatLocator,
    rulePlace: rulePlace,
    plainNote: plainNote,
    bookLabel: bookLabel,
    coverageUnitsOf: coverageUnitsOf,
    selectedCoverageUnits: selectedCoverageUnits,
    selectedOrdinaryCoverageUnits: selectedOrdinaryCoverageUnits,
    ordinaryWitnessLinks: ordinaryWitnessLinks,
    summarizeCoverage: summarizeCoverage,
    coverageWitnesses: coverageWitnesses, rightsWords: rightsWords,
    executionWitnesses: executionWitnesses,
    coverageSummaryText: coverageSummaryText,
    coverageNoticeText: coverageNoticeText,
    missalLabel: missalLabel,
    sourceComparisonHash: sourceComparisonHash,
    historicalPassageHash: historicalPassageHash,
    missalWitnessLinks: missalWitnessLinks,
    prayerWitness: prayerWitness,
    publishedPrayerLink: publishedPrayerLink,
    renderJanuaryPrayer: renderJanuaryPrayer,
    displayMissalWitnessLinks: displayMissalWitnessLinks,
    ordinaryElementIndex: ordinaryElementIndex, ordinarySectionIndex: ordinarySectionIndex,
    typedUnplacedSeat: typedUnplacedSeat,
    decorateUnplacedProper: decorateUnplacedProper,
    properChoiceLabel: properChoiceLabel,
    riteOpeningLink: riteOpeningLink,
    riteReadingNote: riteReadingNote,
    recensionContext: recensionContext,
    safeHref: safeHref,
    pointTo: pointTo,
    absenceSentence: absenceSentence,
    bookForms: bookForms,
    orationFor: orationFor,
    versicled: versicled,
    ordinaryText: ordinaryText,
    translationCredits: translationCredits,
    composedBody: composedBody,
    textSide: textSide,
    renderProper: renderProper,
    shortEnding: shortEnding,
    orationContextText: orationContextText,
    uncompiledNote: uncompiledNote,
    composeReading: composeReading,
    repeatsOpening: repeatsOpening,

    // rendering
    el: el,
    clear: clear,
    notice: notice,
    renderLocus: renderLocus,
    renderCitation: renderCitation,
    recastLoci: recastLoci,
    showBanner: showBanner,
    statusLine: statusLine,
    fail: fail,
    documentRegion: documentRegion,
    titleCase: titleCase,
    fillSelect: fillSelect,
    bindPrint: bindPrint,

    // act-keyed records, shared by every page that draws one
    stationKind: stationKind,

    // sequencing
    beginRender: beginRender,
    isCurrentRender: isCurrentRender,
    readHash: readHash,
    writeHash: writeHash,
    replaceHash: replaceHash,
    onHashChange: onHashChange,
    onArrowStep: onArrowStep
  };
}());
