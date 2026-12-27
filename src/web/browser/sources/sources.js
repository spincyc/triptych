/* ===========================================================================
 * The Source Library — search the corpus, then read a work passage by passage
 * ===========================================================================
 *
 * Two views on one page, because they are one task interrupted rather than two
 * tasks: FIND a work, then READ it. The hash carries whichever you are in, so a
 * passage is linkable and Catena Omnia can send a reader straight to one.
 *
 * THREE LAYERS, AND YOU PAY FOR WHAT YOU OPEN. The generator writes them and
 * this file follows what it wrote:
 *
 *   index.json                 every work and edition, enough to search on.
 *                              No prose, no apparatus, no passages.
 *   <work-dir>/<edition>.json  one edition: its record, its artifacts, and
 *                              every passage with its locus and its rights
 *                              decision. STILL NO WORDS.
 *   text/<passage-id>.json     one passage's words. Fetched when opened.
 *
 * A reader searching the corpus fetches the first and nothing else. A reader
 * who opens an edition pays a median 3.4 KB for it. A reader who opens a
 * passage pays for that passage. Shipping 1,241 passages as one document would
 * have made every one of them pay for all of it — the failure the catena
 * measured at 605,923 bytes to render a chapter that held nothing.
 *
 * WHAT MAY BE SHOWN IS NOT DECIDED HERE. The generator applies the rights rule
 * and writes, per passage, either the text's location or the reason there is
 * none. This page renders whichever it is given and has no rule of its own — so
 * a page bug cannot publish a withheld text, because the words were never sent
 * to the browser in the first place.
 * ======================================================================== */

(function () {
  'use strict';

  const T = window.Triptych;
  const M = window.ReaderModel;

  const SPINE = 'structure/sources/index.json';
  const NATIVE_SCRIPTURE = 'structure/sources/native-scripture.json';
  let nativeScripturePromise;

  function nativeScripture() {
    if (!nativeScripturePromise) {
      nativeScripturePromise = T.loadJSON(NATIVE_SCRIPTURE).catch(function () { return null; });
    }
    return nativeScripturePromise;
  }

  const HISTORY_XREFS = 'structure/act-history/edition-cross-references.json';
  let historyXrefsPromise = null;

  function loadHistoryXrefs() {
    if (!historyXrefsPromise) {
      historyXrefsPromise = T.loadJSON(HISTORY_XREFS).catch(function () { return null; });
    }
    return historyXrefsPromise;
  }

  const elements = {
    tally: document.getElementById('tally'),
    advisory: document.getElementById('advisory'),
    reading: document.getElementById('reading'),
    controls: document.getElementById('controls'),
    author: document.getElementById('author-select'),
    category: document.getElementById('category-select'),
    language: document.getElementById('language-select'),
    period: document.getElementById('period-select'),
    rights: document.getElementById('rights-select'),
    sort: document.getElementById('sort-select'),
    readable: document.getElementById('readable-input'),
    find: document.getElementById('find-input'),
    finder: document.getElementById('finder'),
    reader: document.getElementById('reader')
  };

  let spine = null;
  let biblePrints = [];
  let state = M.blank();
  // The edition currently open, its fetched payload, and where in it we are.
  let open = null;
  let printReady = false;
  const printing = T.bindPrint({
    root: elements.reader,
    host: document.querySelector('.page-header'),
    label: 'Print selected passage',
    ready: function () { return printReady && Boolean(open); },
    identity: function () {
      const passage = open.payload.passages[open.at];
      return titleOf(open.payload.work) + ' — ' +
        (open.payload.edition.title || open.edition.id) + ' — ' +
        (passage.locus || passage.id);
    }
  });
  // Hide the passage print action while browsing the Finder or error views so
  // it only appears when an edition with passages is actually open.
  const printActions = printing.button && printing.button.parentElement;
  function setPrintVisible(visible) {
    if (printActions) printActions.hidden = !visible;
  }
  setPrintVisible(false);

  /* ---------------------------------------------------------------------
   * Labels. Every one of them says what the record says, or says nothing.
   * ------------------------------------------------------------------ */

  function titleOf(work) {
    return work.title || work.id;
  }

  function authorOf(work) {
    return work.author || 'No responsible creator recorded';
  }

  function editionLabel(edition) {
    // Date and language do not identify an edition. Several works carry two
    // editions with the same date, language and passage count, so lead with the
    // source-authored title and fall back to the stable id when it is absent.
    const parts = [edition.title || edition.id];
    if (edition.date) parts.push(edition.date);
    if (edition.language) parts.push(T.languageName(edition.language));
    parts.push(
      edition.passages === 1 ? '1 passage' : edition.passages + ' passages'
    );
    if (edition.readable > 0) parts.push(edition.readable + ' readable');
    return parts.join(' · ');
  }

  /* ---------------------------------------------------------------------
   * The controls, filled from the facets the generator counted
   * ------------------------------------------------------------------ */

  function fillControls() {
    const facets = spine.facets || {};
    T.fillSelect(elements.author, [{ value: '', label: 'Every author' }].concat(
      (facets.authors || []).map(function (one) {
        return { value: one.id, label: one.id + ' (' + one.works + ')' };
      })
    ));
    T.fillSelect(elements.category, [{ value: '', label: 'Every kind' }].concat(
      (facets.categories || []).map(function (one) {
        return { value: one.id, label: one.id + ' (' + one.works + ')' };
      })
    ));
    T.fillSelect(elements.language, [{ value: '', label: 'Every language' }].concat(
      (facets.languages || []).map(function (one) {
        return {
          value: one.id,
          label: T.languageName(one.id) + ' (' + one.editions + ')'
        };
      })
    ));
    T.fillSelect(elements.period, [{ value: '', label: 'Every period' }].concat(
      (facets.periods || []).map(function (one) {
        return { value: one.id, label: one.label + ' (' + one.editions + ')' };
      })
    ));
    // The rights control is not a curiosity. It is how a reader asks the one
    // question this corpus answers differently from a library catalogue: what
    // may I actually read, and what is only identified for me.
    T.fillSelect(elements.rights, [{ value: '', label: 'Any rights status' }].concat(
      (facets.rights || []).map(function (one) {
        return {
          value: one.id,
          label: one.id + ' (' + one.artifacts + ' artifacts · ' +
            one.editions + ' editions)'
        };
      })
    ));
    T.fillSelect(elements.sort, [
      { value: 'author', label: 'Author' },
      { value: 'title', label: 'Title' },
      { value: 'date', label: 'Earliest edition' },
      { value: 'readable', label: 'Readable passage count' }
    ]);
    elements.readable.disabled = false;
    elements.find.disabled = false;
  }

  function readControls() {
    state = {
      author: elements.author.value,
      category: elements.category.value,
      language: elements.language.value,
      period: elements.period.value,
      rights: elements.rights.value,
      readable: elements.readable.checked,
      find: elements.find.value.trim().toLowerCase(),
      sort: elements.sort.value || 'author'
    };
  }

  function writeControls() {
    elements.author.value = state.author;
    elements.category.value = state.category;
    elements.language.value = state.language;
    elements.period.value = state.period;
    elements.rights.value = state.rights;
    elements.readable.checked = Boolean(state.readable);
    elements.find.value = state.find;
    elements.sort.value = state.sort;
  }

  /* ---------------------------------------------------------------------
   * The finder
   * ------------------------------------------------------------------ */

  let discovery = null;
  let finderRequest = 0;
  let hashRequest = 0;
  let finderPage = 0;
  let finderChoices = null;
  const FINDER_PAGE_SIZE = 40;

  async function renderFinder() {
    const request = ++finderRequest;
    const choices = JSON.stringify(state);
    if (choices !== finderChoices) { finderPage = 0; finderChoices = choices; }
    const all = !M.unfiltered(state);
    elements.finder.setAttribute('aria-busy', 'true');
    elements.tally.textContent = all ? 'Searching the complete source catalogue…' : 'Loading source results…';
    try {
      if (all) await discovery.all();
      else await discovery.ensure((finderPage + 1) * FINDER_PAGE_SIZE);
    } catch (error) {
      if (request !== finderRequest) return;
      elements.finder.setAttribute('aria-busy', 'false');
      elements.tally.textContent = 'Source results could not be loaded: ' + (error.message || error);
      T.clear(elements.finder);
      return;
    }
    if (request !== finderRequest) return;
    elements.finder.setAttribute('aria-busy', 'false');
    const rows = M.order(M.narrow(spine.works || [], state), state.sort);
    const counted = all ? M.tally(rows) : spine.counted;
    elements.tally.textContent =
      counted.works + ' works · ' + counted.editions + ' editions · ' +
      counted.passages + ' passages · ' + counted.readable + ' readable here';

    T.clear(elements.finder);
    if (!rows.length) {
      elements.finder.appendChild(
        T.el('p', 'placeholder',
          'No work in the corpus matches those choices. The corpus holds ' +
          spine.counted.works + ' works in all.')
      );
      T.statusLine('No works match.');
      return;
    }

    const pages = Math.ceil(counted.works / FINDER_PAGE_SIZE);
    finderPage = Math.min(finderPage, pages - 1);
    if (pages > 1) {
      const paging = T.el('nav', 'finder-pages');
      paging.setAttribute('aria-label', 'Source results pages');
      paging.appendChild(T.el('span', '', 'Page ' + (finderPage + 1) + ' of ' + pages + ' · '));
      for (const direction of [-1, 1]) {
        const button = T.el('button', '', direction < 0 ? 'Previous works' : 'Next works');
        button.type = 'button';
        button.disabled = finderPage + direction < 0 || finderPage + direction >= pages;
        button.addEventListener('click', function () { finderPage += direction; renderFinder(); });
        paging.appendChild(button);
      }
      elements.finder.appendChild(paging);
    }
    for (const row of rows.slice(finderPage * FINDER_PAGE_SIZE, (finderPage + 1) * FINDER_PAGE_SIZE)) {
      elements.finder.appendChild(renderWorkCard(row));
    }
    T.statusLine(
      counted.works + ' works, ' + counted.readable + ' passages readable here.'
    );
  }

  function renderWorkCard(row) {
    const work = row.work;
    const card = T.el('article', 'work');
    card.appendChild(T.el('h3', 'work-title', titleOf(work)));
    card.appendChild(T.el('p', 'work-author', authorOf(work)));
    if (work.category) card.appendChild(T.el('p', 'work-kind', work.category));

    // The aliases, shown rather than merely searchable. A reader who knows this
    // work as the City of God should see that name on the card that calls it
    // De civitate Dei, instead of doubting they have found the right thing.
    if ((work.alternate_titles || []).length) {
      card.appendChild(
        T.el('p', 'work-aliases', 'Also: ' + work.alternate_titles.join(' · '))
      );
    }

    const list = T.el('ul', 'edition-list');
    for (const edition of row.editions) {
      const item = T.el('li', 'edition');
      const button = T.el('button', 'edition-open', editionLabel(edition));
      button.type = 'button';
      button.addEventListener('click', function () {
        openEdition(work, edition, null);
      });
      item.appendChild(button);
      if (!edition.readable) {
        item.appendChild(
          T.el('span', 'edition-withheld', 'no text readable here')
        );
      }
      list.appendChild(item);
    }
    card.appendChild(list);
    return card;
  }

  /* ---------------------------------------------------------------------
   * The reader
   * ------------------------------------------------------------------ */

  const editionCache = new Map();
  const passageCache = new Map();
  const editionPacks = T.createPackLoader(16);
  const textPacks = T.createPackLoader(16);

  async function loadCached(cache, limit, path) {
    if (cache.has(path)) {
      const value = cache.get(path);
      cache.delete(path);
      cache.set(path, value);
      return value;
    }
    const value = await T.loadJSON(path);
    cache.set(path, value);
    if (cache.size > limit) cache.delete(cache.keys().next().value);
    return value;
  }

  async function loadEdition(logicalPath) {
    const target = M.editionPackTarget(spine, logicalPath);
    if (!target) throw new Error('The edition pack index is invalid for ' + logicalPath);
    if (!target.packed) {
      return M.hydrateEdition(await loadCached(editionCache, 24, target.path));
    }
    const pack = await editionPacks.load(target.path);
    if (!pack || typeof pack !== 'object' || !Object.prototype.hasOwnProperty.call(pack, target.key)) {
      throw new T.NotFound(logicalPath + ' is not in ' + target.path);
    }
    return M.hydrateEdition(pack[target.key]);
  }

  async function loadPassageText(passageId, directPath) {
    const target = M.textPackTarget(spine, passageId, directPath);
    if (!target) throw new T.NotFound((passageId || directPath || '') + ' is not addressable');
    if (!target.packed) {
      return loadCached(passageCache, 96, target.path);
    }
    const pack = await textPacks.load(target.path);
    if (!pack || typeof pack !== 'object' || !Object.prototype.hasOwnProperty.call(pack, target.key)) {
      throw new T.NotFound(passageId + ' is not in ' + target.path);
    }
    // One text is published once: a passage the Catena shows is kept with its
    // chapter there, and this bucket says where.
    const path = M.textPartPath(pack[target.key]);
    if (path === '') return pack[target.key];
    if (!path) throw new Error('The text location recorded for ' + passageId + ' cannot be used.');
    const part = await textPacks.load(path);
    if (!part || typeof part !== 'object' || !Object.prototype.hasOwnProperty.call(part, target.key)) {
      throw new T.NotFound(passageId + ' is not in ' + path);
    }
    return part[target.key];
  }

  async function openEdition(work, edition, wantedPassage, canonicalize, nativeKey) {
    printReady = false;
    printing.invalidate();
    setPrintVisible(false);
    const token = T.beginRender();
    const path = M.editionPath(spine, work, edition);
    if (!path) {
      open = null;
      showReader();
      T.fail('The index records no file for ' + edition.id + '.', elements.reader);
      const back = T.el('button', 'back', '← Back to the corpus');
      back.type = 'button';
      back.addEventListener('click', showFinder);
      elements.reader.appendChild(back);
      return;
    }
    showReader();
    T.clear(elements.reader);
    elements.reader.appendChild(T.el('p', 'placeholder', 'Loading the edition…'));

    let payload, scripture;
    try {
      [payload, scripture] = await Promise.all([loadEdition(path), nativeScripture()]);
    } catch (error) {
      if (!T.isCurrentRender(token)) return;
      T.clear(elements.reader);
      elements.reader.appendChild(
        T.el('p', 'error',
          'This edition could not be loaded: ' + (error.message || error))
      );
      return;
    }
    if (!T.isCurrentRender(token)) return;

    // A passage named in the link and absent from this edition is NOT passage
    // one. Rounding the miss up to the first passage left the address bar
    // naming one passage while the page printed another — a citation that
    // lies, which is worse than a link that plainly fails. The same refusal
    // the passage-alone route already gives is given here.
    let at = 0;
    if (wantedPassage) {
      at = (payload.passages || []).findIndex(function (one) {
        return one.id === wantedPassage;
      });
      if (at < 0) {
        reportPassageNotHere(wantedPassage);
        return;
      }
    }
    const greek = scripture && scripture.greek_edition_id === edition.id;
    if (nativeKey && (wantedPassage || !greek || !Object.hasOwn(scripture.rows, nativeKey))) {
      open = null;
      T.clear(elements.reader);
      elements.reader.appendChild(T.el('p', 'error', 'The requested native Greek row has no reviewed entry here.'));
      return;
    }
    open = { work: work, edition: edition, payload: payload, at: at, scripture: scripture,
             greek: greek, nativeKey: nativeKey || '' };
    // Opening from the finder names the first passage just as exactly as a
    // deep link does. This matters most for a one-passage edition: there is no
    // Next button whose later use could accidentally finish the address.
    if (canonicalize) replaceReaderHash();
    else writeHash();
    renderReader();
  }

  function showReader() {
    elements.finder.hidden = true;
    elements.controls.hidden = true;
    elements.reader.hidden = false;
  }

  function showFinder() {
    printReady = false;
    printing.invalidate();
    setPrintVisible(false);
    open = null;
    elements.reader.hidden = true;
    elements.controls.hidden = false;
    elements.finder.hidden = false;
    writeHash();
    renderFinder();
  }

  function appendCompleteBiblePrint(head, edition) {
    if (head.querySelector('[data-complete-bible-print]')) return;
    const complete = M.biblePrintForEdition(biblePrints, edition.id);
    if (!complete) return;
    // The edition's PDF is a page action (site.css, "Page actions"), at the end
    // of the reader head, beside the first line under its title.
    const line = T.el('p', 'complete-bible-print page-actions');
    const link = T.el('a', 'page-action page-action--pdf', 'Print complete edition');
    link.href = T.sitePath(complete.href);
    link.setAttribute('aria-label', 'Print complete edition — ' + complete.label);
    link.dataset.completeBiblePrint = complete.id;
    line.appendChild(link);
    head.classList.add('page-actions-host');
    head.appendChild(line);
  }

  function renderReader() {
    const payload = open.payload;
    const work = payload.work || {};
    const edition = payload.edition || {};
    const passages = payload.passages || [];

    setPrintVisible(passages.length > 0);
    T.clear(elements.reader);

    const back = T.el('button', 'back', '← Back to the corpus');
    back.type = 'button';
    back.addEventListener('click', showFinder);
    elements.reader.appendChild(back);

    const head = T.el('header', 'reader-head');
    head.appendChild(T.el('h2', 'reader-title', work.title || work.id));
    head.appendChild(T.el('p', 'reader-author', authorOf(work)));
    head.appendChild(T.el('p', 'reader-edition', edition.title || edition.id));
    const facts = [];
    if (edition.date) facts.push(edition.date);
    if (edition.language) facts.push(T.languageName(edition.language));
    if ((edition.translators || []).length) {
      facts.push('tr. ' + edition.translators.join(', '));
    }
    if ((edition.editors || []).length) {
      facts.push('ed. ' + edition.editors.join(', '));
    }
    if (facts.length) head.appendChild(T.el('p', 'reader-facts', facts.join(' · ')));
    if (edition.publication) {
      head.appendChild(T.el('p', 'reader-publication', edition.publication));
    }
    appendCompleteBiblePrint(head, edition);
    elements.reader.appendChild(head);
    const historySlot = T.el('div', 'source-history-slot');
    elements.reader.appendChild(historySlot);
    renderHistoryLinks(edition.id, historySlot);

    if (open.greek) {
      elements.reader.appendChild(renderNativeRows());
      if (!passages.length || open.nativeKey) {
        renderApparatus();
        return;
      }
    }
    if (!passages.length) {
      elements.reader.appendChild(
        T.el('p', 'placeholder',
          'This edition is identified, but no passage of it has been addressed ' +
          'yet. There is nothing to step through.')
      );
      renderApparatus();
      return;
    }

    elements.reader.appendChild(renderNavigation(passages));
    const body = T.el('div', 'passage-body');
    body.id = 'passage-body';
    elements.reader.appendChild(body);
    renderPassage();
    renderApparatus();
  }

  function nativeLabel(row) {
    return row.title + ' ' + (row.chapter ? row.chapter + ':' : '') + row.verse +
      ' (row ' + row.ordinal + ')';
  }

  function nativeLink(key, row) {
    const link = T.el('a', 'native-row-link', nativeLabel(row));
    link.href = '#' + new URLSearchParams({edition: open.scripture.greek_edition_id, native: key});
    return link;
  }

  function renderNativeRows() {
    const section = T.el('section', 'native-scripture');
    const rows = open.scripture.rows;
    if (!open.nativeKey) {
      section.appendChild(T.el('h3', null, 'Greek passages with commentary'));
      const list = T.el('ul');
      for (const [key, row] of Object.entries(rows)) {
        const item = T.el('li');
        item.appendChild(nativeLink(key, row));
        list.appendChild(item);
      }
      section.appendChild(list);
      return section;
    }
    const row = rows[open.nativeKey];
    section.appendChild(T.el('h3', null, nativeLabel(row)));
    const greek = T.el('p', 'native-running-text', row.text);
    greek.lang = 'grc';
    section.appendChild(T.el('p', 'acknowledgement', row.rights_basis));
    section.appendChild(greek);
    for (const item of row.commentary) {
      const link = T.el('a', 'native-commentary-link', item.author + ', ' + item.title + ' ' + item.locus);
      link.href = '#' + new URLSearchParams({passage: item.passage_id});
      section.appendChild(link);
      const layer = {'running-text': 'Running text', 'apparatus': 'Critical apparatus',
                     'running-text-and-apparatus': 'Running text and critical apparatus'}[item.evidence];
      section.appendChild(T.el('p', 'native-evidence', layer + '. ' + item.basis));
      const print = T.el('a', null, 'Swete, printed page ' + item.print_page);
      print.href = item.print_url;
      print.rel = 'noreferrer';
      section.appendChild(print);
    }
    return section;
  }

  function appendNativeReferences(body, passageId) {
    if (!open.scripture) return;
    for (const [key, row] of Object.entries(open.scripture.rows)) {
      if (row.commentary.some(item => item.passage_id === passageId)) {
        const reference = T.el('p', 'native-source-reference', 'Greek Scripture: ');
        reference.appendChild(nativeLink(key, row));
        body.appendChild(reference);
      }
    }
  }

  function renderHistoryLinks(editionId, host) {
    if (!editionId || !host) return;
    loadHistoryXrefs().then(function (index) {
      if (!open || !open.edition || open.edition.id !== editionId) return;
      const entry = index && index.editions && index.editions[editionId];
      if (!entry) return;
      const hasAny = (entry.stages && entry.stages.length) ||
        (entry.catalogue_records && entry.catalogue_records.length) ||
        (entry.native_texts && entry.native_texts.length) ||
        (entry.law_links && entry.law_links.length);
      if (!hasAny) return;
      T.clear(host);
      const hasLaw = entry.law_links && entry.law_links.length;
      const hasHist = (entry.stages && entry.stages.length) ||
        (entry.catalogue_records && entry.catalogue_records.length) ||
        (entry.native_texts && entry.native_texts.length);
      if (hasLaw) {
        const lawBox = T.el('section', 'source-history-links');
        lawBox.setAttribute('aria-label', 'In The Code, Canon by Canon');
        lawBox.appendChild(T.el('h3', 'source-history-title', 'In The Code, Canon by Canon'));
        const lawList = T.el('ul', 'source-history-list');
        entry.law_links.forEach(function (lk) {
          const item = T.el('li', null);
          const a = T.el('a', null, lk.label);
          a.href = lk.url;
          item.appendChild(a);
          lawList.appendChild(item);
        });
        lawBox.appendChild(lawList);
        host.appendChild(lawBox);
      }
      if (!hasHist) return;
      const box = T.el('section', 'source-history-links');
      box.setAttribute('aria-label', 'In the Missal Timeline');
      box.appendChild(T.el('h3', 'source-history-title', 'In the Missal Timeline'));
      const list = T.el('ul', 'source-history-list');
      (entry.stages || []).forEach(function (st) {
        const item = T.el('li', null);
        const stageLink = T.el('a', null, st.tradition_label + ' — ' + st.label + ' (' + st.date_label + ')');
        stageLink.href = '../history/?view=timeline#tradition=' + encodeURIComponent(st.tradition_id) +
          '&stage=' + encodeURIComponent(st.id);
        item.appendChild(stageLink);
        list.appendChild(item);
      });
      (entry.catalogue_records || []).forEach(function (rec) {
        const item = T.el('li', null);
        const recordLink = T.el('a', null, 'Source catalogue record: ' + rec.title + ' (' + rec.date_label + ')');
        recordLink.href = '../history/?view=catalogue#record=' + encodeURIComponent(rec.id);
        item.appendChild(recordLink);
        list.appendChild(item);
      });
      (entry.comparisons || []).forEach(function (comp) {
        const item = T.el('li', null);
        const comparisonLink = T.el('a', null, 'Witness comparison: ' + comp.title);
        comparisonLink.href = '../history/?view=catalogue#compare=' + encodeURIComponent(comp.id);
        item.appendChild(comparisonLink);
        list.appendChild(item);
      });
      box.appendChild(list);
      host.appendChild(box);
    });
  }

  function renderNavigation(passages) {
    const bar = T.el('nav', 'passage-nav');
    bar.setAttribute('aria-label', 'Passages of this edition');

    if (passages.length > 1) {
      const previous = T.el('button', 'step previous', '‹ Previous');
      previous.type = 'button';
      previous.dataset.passageStep = '-1';
      previous.disabled = open.at <= 0;
      previous.addEventListener('click', function () { step(-1); });
      bar.appendChild(previous);
    }

    const field = T.el('div', 'field');
    const label = T.el('label', null, 'Passage');
    label.setAttribute('for', 'passage-select');
    const select = T.el('select');
    select.id = 'passage-select';
    T.fillSelect(select, passages.map(function (one, index) {
      // The dropdown states, on every row, whether that passage can be read.
      // A reader choosing where to go next is owed that before they go, not
      // after — otherwise the control promises text it will not deliver.
      const mark = one.readable ? one.words + ' words' : 'not shown here';
      return {
        value: String(index),
        label: (index + 1) + '. ' + (one.locus || one.id) + ' — ' + mark
      };
    }));
    select.value = String(open.at);
    select.addEventListener('change', function () {
      const chosen = Number(select.value);
      if (!Number.isInteger(chosen) || chosen < 0 || chosen >= passages.length) return;
      open.at = chosen;
      writeHash();
      renderPassage();
      refreshNavigation();
    });
    field.appendChild(label);
    field.appendChild(select);
    bar.appendChild(field);

    if (passages.length > 1) {
      const next = T.el('button', 'step next', 'Next ›');
      next.type = 'button';
      next.dataset.passageStep = '1';
      next.disabled = open.at >= passages.length - 1;
      next.addEventListener('click', function () { step(1); });
      bar.appendChild(next);
    }

    bar.appendChild(
      T.el('p', 'passage-count',
        'Passage ' + (open.at + 1) + ' of ' + passages.length)
    );
    return bar;
  }

  function refreshNavigation() {
    const bar = elements.reader.querySelector('.passage-nav');
    if (!bar) return;
    const passages = open.payload.passages || [];
    const select = bar.querySelector('#passage-select');
    if (select) select.value = String(open.at);
    const previous = bar.querySelector('[data-passage-step="-1"]');
    const next = bar.querySelector('[data-passage-step="1"]');
    const atStart = open.at <= 0;
    const atEnd = open.at >= passages.length - 1;
    // Disabling the button that was just used moves focus to the document body
    // in Chromium. Put it on the stable selector first, so reaching either end
    // of the sequence does not strand a keyboard reader at the top of the page.
    if (select && (
      (previous && document.activeElement === previous && atStart) ||
      (next && document.activeElement === next && atEnd)
    )) {
      select.focus();
    }
    if (previous) previous.disabled = atStart;
    if (next) next.disabled = atEnd;
    const count = bar.querySelector('.passage-count');
    if (count) {
      count.textContent = 'Passage ' + (open.at + 1) + ' of ' + passages.length;
    }
    refreshApparatusSelection();
  }

  function step(by) {
    const passages = open.payload.passages || [];
    const next = open.at + by;
    if (next < 0 || next >= passages.length) return;
    open.at = next;
    writeHash();
    renderPassage();
    refreshNavigation();
  }

  async function renderPassage() {
    printReady = false;
    printing.invalidate();
    const body = document.getElementById('passage-body');
    if (!body) return;
    const passage = (open.payload.passages || [])[open.at];
    if (!passage) return;

    // Showing ANY passage supersedes whatever render is still running, and the
    // token is taken here rather than beside the fetch below for that reason.
    // Taken later, selecting a withheld passage left the previous passage's
    // fetch believing it was current: it came back, took a child off this
    // passage's notes, and painted another passage's words under this
    // passage's heading and its refusal.
    const token = T.beginRender();

    T.clear(body);
    const head = T.el('div', 'passage-head');
    head.appendChild(T.el('h3', 'passage-locus', passage.locus || passage.id));
    if ((passage.states || []).length) {
      head.appendChild(
        T.el('span', 'passage-states', passage.states.join(' · '))
      );
    }
    body.appendChild(head);

    // The editorial note on this passage: what was read, and how far the
    // reading went. It belongs above the text because it bounds it.
    if (passage.context) {
      body.appendChild(T.el('p', 'passage-context', passage.context));
    }

    if (!passage.readable) {
      // ABSENCE WITH ITS REASON. Never a blank, never a quiet omission. The
      // record is here, named, dated and bounded; what is missing is the
      // permission or the bytes, and the reader is told which.
      body.appendChild(T.notice(passage.reason));
      body.appendChild(renderProvenance(passage));
      if (passage.notes) body.appendChild(T.el('p', 'passage-notes', passage.notes));
      T.statusLine((passage.locus || 'This passage') + ' is not shown here.');
      return;
    }

    body.appendChild(T.el('p', 'placeholder', 'Loading ' + passage.words + ' words…'));
    let text;
    try {
      text = await loadPassageText(passage.id, passage.text_path);
    } catch (error) {
      if (!T.isCurrentRender(token)) return;
      body.removeChild(body.lastChild);
      body.appendChild(
        T.notice('the text of this passage could not be loaded: ' +
          (error.message || error))
      );
      body.appendChild(renderProvenance(passage));
      if (passage.notes) body.appendChild(T.el('p', 'passage-notes', passage.notes));
      return;
    }
    if (!T.isCurrentRender(token)) return;
    body.removeChild(body.lastChild);

    // A licensed text carries its licence at the point of use, ABOVE the words
    // and not in a page footer, because a reader who copies the passage out has
    // to carry the condition with it. A footer does not travel with a
    // selection; this does.
    if (passage.acknowledgement) {
      const note = T.el('p', 'acknowledgement');
      note.appendChild(T.el('strong', null, 'Licence: '));
      note.appendChild(document.createTextNode(passage.acknowledgement));
      body.appendChild(note);
    }

    const prose = T.el('div', 'passage-text');
    prose.lang = text.language || open.payload.edition.language || 'en';
    // The transcription is set paragraph by paragraph on its own line breaks.
    // Raw physical lines from an OCR artifact keep their line structure,
    // hyphenation and all, because normalising them here would present a
    // corrected text as though the artifact carried it.
    for (const paragraph of String(text.text || '').split(/\n\s*\n/)) {
      if (!paragraph.trim()) continue;
      const block = T.el('p', 'passage-paragraph');
      for (const [index, line] of paragraph.split('\n').entries()) {
        if (index) block.appendChild(T.el('br'));
        block.appendChild(document.createTextNode(line));
      }
      prose.appendChild(block);
    }
    body.appendChild(prose);
    const versions = M.passageVersions(open.payload, passage.id);
    if (versions.length) {
      const nav = T.el('nav', 'passage-versions');
      nav.setAttribute('aria-label', 'Related passage versions');
      const list = T.el('ul');
      for (const version of versions) {
        const item = T.el('li');
        const link = T.el('a', null, version.label);
        link.href = '#' + new URLSearchParams({edition: version.editionId, passage: version.passageId});
        item.appendChild(link);
        list.appendChild(item);
      }
      nav.appendChild(list);
      body.appendChild(nav);
    }
    appendNativeReferences(body, passage.id);
    // A successful transport with no body is not a complete printable passage.
    printReady = typeof text.text === 'string' && Boolean(text.text.trim());

    body.appendChild(renderProvenance(passage));
    if (passage.notes) body.appendChild(T.el('p', 'passage-notes', passage.notes));
    T.statusLine(
      (passage.locus || 'Passage') + ', ' + passage.words + ' words, now shown.'
    );
  }

  /** Whose bytes these are, and under what. Shown for a text and for a refusal
   *  alike: the reader weighing a refusal needs the same facts as the reader
   *  weighing a text. */
  function renderProvenance(passage) {
    const source = T.el('p', 'passage-source');
    const controller = T.el('span', 'source-controller');
    if (passage.artifact_id) {
      controller.appendChild(document.createTextNode('Controlling artifact: '));
      controller.appendChild(T.el('code', 'source-identifier', passage.artifact_id));
      controller.appendChild(document.createTextNode('.'));
    } else {
      controller.textContent = 'No controlling artifact is recorded.';
    }
    source.appendChild(controller);
    const parts = [];
    if (passage.artifact_type) parts.push(passage.artifact_type);
    if (passage.rights) parts.push(passage.rights);
    if (passage.rights_jurisdiction) parts.push(passage.rights_jurisdiction);
    if (passage.storage) parts.push('stored ' + passage.storage);
    source.appendChild(T.el('span', 'source-facts', parts.join(' · ')));
    if (passage.rights_basis && !passage.acknowledgement) {
      source.appendChild(T.el('span', 'source-basis', passage.rights_basis));
    }
    if (passage.segment_id) {
      source.appendChild(
        T.el('span', 'source-segment',
          'The passage is narrowed within that artifact through segment ' +
          passage.segment_id + '; the segment does not replace its controller.')
      );
    }
    if (passage.source_url) {
      const link = T.el('a', 'source-url', passage.source_url);
      link.href = passage.source_url;
      link.rel = 'noreferrer';
      source.appendChild(link);
    }
    return source;
  }

  /** The edition's artifacts, under the reading, where they explain it. */
  function renderApparatus() {
    const artifacts = open.payload.artifacts || [];
    if (!artifacts.length) return;
    const section = T.el('details', 'apparatus');
    section.appendChild(
      T.el('summary', null,
        artifacts.length === 1
          ? 'The one source artifact for this edition'
          : 'The ' + artifacts.length + ' source artifacts for this edition')
    );
    const list = T.el('ul', 'artifact-list');
    for (const artifact of artifacts) {
      const item = T.el('li', 'artifact');
      item.dataset.artifactId = artifact.id || '';
      if (artifact.id) {
        item.appendChild(T.el('code', 'artifact-id', artifact.id));
      } else {
        item.appendChild(T.el('span', 'artifact-id', 'No artifact id recorded'));
      }
      const selection = T.el(
        'span', 'artifact-selection', 'Controls the selected passage'
      );
      selection.hidden = true;
      item.appendChild(selection);
      item.appendChild(T.el(
        'span', 'artifact-relationship',
        artifact.edition_owned
          ? 'Owned by this edition'
          : 'Controls a passage in this edition; owned by another edition'
      ));
      item.appendChild(T.el('span', 'artifact-type', artifact.artifact_type || ''));
      item.appendChild(T.el('span', 'artifact-rights', artifact.rights || ''));
      item.appendChild(T.el('span', 'artifact-storage', 'stored ' + artifact.storage));
      if (artifact.rights_basis) {
        item.appendChild(T.el('span', 'artifact-basis', artifact.rights_basis));
      }
      list.appendChild(item);
    }
    section.appendChild(list);
    elements.reader.appendChild(section);
    refreshApparatusSelection();

    const work = open.payload.work || {};
    if (work.description) {
      const about = T.el('details', 'apparatus');
      about.appendChild(T.el('summary', null, 'About this work'));
      about.appendChild(T.el('p', null, work.description));
      elements.reader.appendChild(about);
    }
  }

  /** Keep the edition-level source list tied to the passage being read. */
  function refreshApparatusSelection() {
    if (!open) return;
    const passage = (open.payload.passages || [])[open.at];
    const controller = passage && passage.artifact_id;
    for (const item of elements.reader.querySelectorAll('.artifact[data-artifact-id]')) {
      const selected = Boolean(controller) && item.dataset.artifactId === controller;
      if (selected) item.setAttribute('aria-current', 'true');
      else item.removeAttribute('aria-current');
      const note = item.querySelector('.artifact-selection');
      if (note) note.hidden = !selected;
    }
  }

  /* ---------------------------------------------------------------------
   * URL state, and the link that arrives from Catena Omnia
   * ------------------------------------------------------------------ */

  function writeHash() {
    if (open) {
      const passage = (open.payload.passages || [])[open.at];
      T.writeHash([
        ['edition', open.edition.id],
        ['passage', passage && !open.nativeKey ? passage.id : ''],
        ['native', open.nativeKey]
      ]);
      return;
    }
    T.writeHash([
      ['author', state.author],
      ['category', state.category],
      ['language', state.language],
      ['period', state.period],
      ['rights', state.rights],
      ['readable', state.readable ? '1' : ''],
      ['find', state.find],
      ['sort', state.sort === 'author' ? '' : state.sort]
    ]);
  }

  /** Complete an arrived reader address without adding a phantom Back stop. */
  function replaceReaderHash() {
    const passage = open && (open.payload.passages || [])[open.at];
    T.replaceHash([
      ['edition', open && open.edition.id],
      ['passage', passage && !open.nativeKey ? passage.id : ''],
      ['native', open.nativeKey]
    ]);
  }

  /** The finder query is canonical state, but partial keystrokes are not trips. */
  function replaceFinderHash() {
    T.replaceHash([
      ['author', state.author],
      ['category', state.category],
      ['language', state.language],
      ['period', state.period],
      ['rights', state.rights],
      ['readable', state.readable ? '1' : ''],
      ['find', state.find],
      ['sort', state.sort === 'author' ? '' : state.sort]
    ]);
  }

  /**
   * Follow a link that names a passage and nothing else.
   *
   * This is the edge Catena Omnia links across: a fragment there knows its
   * passage id and nothing about this page's layout. The route is written by
   * the generator into the passage's own text file — the edition it belongs to
   * and where that edition's file is — so the id is LOOKED UP rather than taken
   * apart. Deriving an edition from the shape of a passage id would make a
   * renamed record a broken link that nothing notices.
   */
  async function followPassage(passageId) {
    let pointer;
    try {
      pointer = await loadPassageText(passageId, (spine.texts || '') + passageId + '.json');
    } catch (error) {
      return null;
    }
    const wanted = M.passageEdition(pointer);
    for (const work of spine.works || []) {
      for (const edition of work.editions || []) {
        if (edition.id === wanted) return { work: work, edition: edition };
      }
    }
    return null;
  }

  /**
   * A passage the corpus does not offer here. Said plainly, with the corpus
   * still reachable, rather than dropping the reader on a list with no
   * explanation of why the link did not work — or, worse, on some other
   * passage under the id they asked for.
   *
   * Nothing is open once this is said, so the hash the reader arrived on is
   * left exactly as they sent it and no later step can rewrite it to name a
   * passage that is still being refused.
   */
  function reportPassageNotHere(passageId) {
    open = null;
    setPrintVisible(false);
    showReader();
    T.clear(elements.reader);
    const back = T.el('button', 'back', '← Back to the corpus');
    back.type = 'button';
    back.addEventListener('click', showFinder);
    elements.reader.appendChild(back);
    elements.reader.appendChild(
      T.el('p', 'error',
        'No passage with the id “' + passageId + '” can be opened here. It may ' +
        'be a record whose text this repository may not serve, in which case ' +
        'it is findable in the corpus below under its own work.')
    );
  }

  /** An explicit edition id is a citation, not a finder filter. Refuse a miss. */
  function reportEditionNotHere(editionId) {
    open = null;
    setPrintVisible(false);
    showReader();
    T.clear(elements.reader);
    const back = T.el('button', 'back', '← Back to the corpus');
    back.type = 'button';
    back.addEventListener('click', showFinder);
    elements.reader.appendChild(back);
    elements.reader.appendChild(
      T.el('p', 'error',
        'No edition with the id “' + editionId + '” can be opened here. The ' +
        'address has been left unchanged so it cannot be mistaken for another ' +
        'edition.')
    );
  }

  function facetValues(name) {
    return new Set(((spine.facets || {})[name] || []).map(function (one) {
      return String(one.id);
    }));
  }

  /** Finder values are enumerated state. Unknown values collapse to the
   *  unfiltered/default value and the resulting address is written below. */
  function validFacet(hash, key, facet) {
    const value = hash.get(key) || '';
    return !value || facetValues(facet).has(value) ? value : '';
  }

  async function applyHash(hash) {
    const request = ++hashRequest;
    ++finderRequest;
    const editionId = hash.get('edition');
    const passageId = hash.get('passage');
    const nativeKey = hash.get('native');
    if (nativeKey && (!editionId || passageId)) {
      open = null;
      showReader();
      T.clear(elements.reader);
      elements.reader.appendChild(T.el('p', 'error', 'A native Greek row belongs to its stated Scripture edition.'));
      return;
    }
    if (editionId || passageId) {
      T.statusLine('Looking up the source address…');
      try { await discovery.all(); }
      catch (error) {
        if (request === hashRequest) T.fail('The source address could not be loaded: ' + (error.message || error));
        return;
      }
      if (request !== hashRequest) return;
    }

    if (editionId) {
      for (const work of spine.works || []) {
        for (const edition of work.editions || []) {
          if (edition.id === editionId) {
            await openEdition(work, edition, passageId, true, nativeKey);
            return;
          }
        }
      }
    }
    if (passageId) {
      const found = await followPassage(passageId);
      if (request !== hashRequest) return;
      if (found) {
        await openEdition(found.work, found.edition, passageId, true);
        return;
      }
      reportPassageNotHere(passageId);
      return;
    }
    if (editionId) {
      reportEditionNotHere(editionId);
      return;
    }

    const sorts = new Set(['author', 'title', 'date', 'readable']);
    const askedSort = hash.get('sort') || 'author';
    state = {
      author: validFacet(hash, 'author', 'authors'),
      category: validFacet(hash, 'category', 'categories'),
      language: validFacet(hash, 'language', 'languages'),
      period: validFacet(hash, 'period', 'periods'),
      rights: validFacet(hash, 'rights', 'rights'),
      readable: hash.get('readable') === '1',
      find: (hash.get('find') || '').toLowerCase(),
      sort: sorts.has(askedSort) ? askedSort : 'author'
    };
    writeControls();
    setPrintVisible(false);
    elements.reader.hidden = true;
    elements.controls.hidden = false;
    elements.finder.hidden = false;
    renderFinder();
    // Drops unknown keys and invalid enumerated values, normalises Find, and
    // never manufactures a history entry merely for correcting an address.
    replaceFinderHash();
  }

  /* ---------------------------------------------------------------------
   * Start
   * ------------------------------------------------------------------ */

  async function start() {
    T.setInlineNotice(
      'The source corpus could not be reached, so this page has nothing to ' +
      'show. Serve the pages over HTTP with the data at "' + T.dataRoot + '".'
    );
    try {
      discovery = M.discovery(await T.loadJSON(SPINE), T.loadJSON);
      spine = discovery.file;
    } catch (error) {
      T.doneBootstrapping();
      for (const control of [elements.author, elements.category, elements.language,
        elements.period, elements.rights, elements.sort]) {
        T.fillSelect(control, [{ value: '', label: 'Unavailable — the corpus could not be read' }]);
        control.disabled = true;
      }
      elements.find.placeholder = 'The corpus could not be read';
      T.fail('The source corpus could not be loaded: ' + (error.message || error));
      return;
    }
    T.doneBootstrapping();

    // This optional discovery request never holds up the corpus or chooses an
    // edition. If it finishes after navigation, update only the current header.
    T.loadJSON('bibles.json').then(function (manifest) {
      biblePrints = Array.isArray(manifest.bibles) ? manifest.bibles : [];
      if (!open) return;
      const head = elements.reader.querySelector('.reader-head');
      if (head) appendCompleteBiblePrint(head, open.payload.edition || {});
    }).catch(function () {
      // Without an owner-declared offer, no complete-edition link is invented.
    });

    elements.advisory.textContent = spine.advisory || '';
    fillControls();
    writeControls();

    for (const control of [
      elements.author, elements.category, elements.language,
      elements.period, elements.rights, elements.sort
    ]) {
      control.addEventListener('change', function () {
        readControls();
        writeHash();
        renderFinder();
      });
    }
    elements.readable.addEventListener('change', function () {
      readControls();
      writeHash();
      renderFinder();
    });
    let searchTimer = null;
    elements.find.addEventListener('input', function () {
      readControls();
      // Typing rewrites the current finder address rather than manufacturing
      // a Back-button stop for every partial query.
      replaceFinderHash();
      ++finderRequest;
      if (searchTimer !== null) clearTimeout(searchTimer);
      searchTimer = setTimeout(function () { searchTimer = null; renderFinder(); }, 120);
    });

    // Arrow keys step through the passages of an open edition, and do nothing
    // in the finder, where there is no sequence to step through.
    T.onArrowStep(function (by) {
      if (open) step(by);
    });
    T.onHashChange(function (hash) {
      if (searchTimer !== null) clearTimeout(searchTimer);
      searchTimer = null;
      applyHash(hash);
    });

    elements.reading.setAttribute('aria-busy', 'false');
    await applyHash(T.readHash());
  }

  start();
}());
