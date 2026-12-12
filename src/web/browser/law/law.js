/* ===========================================================================
 * The Code, canon by canon — browser view controller
 * ===========================================================================
 *
 * Consumes the shared DOM-free `TriptychCode` and `TriptychLawModel` modules.
 * All DOM is constructed via `T.el` / `createElement` + `textContent` — never
 * `innerHTML`. Canonicalizing URL hashes uses `T.replaceHash()` so the browser
 * Back button works cleanly without trapping the reader.
 * ======================================================================== */

(function () {
  'use strict';

  const T = window.Triptych;
  const C = window.TriptychCode;
  const M = window.TriptychLawModel;

  const rawSlice = new URLSearchParams(window.location.search).get('slice');
  const SLICE = rawSlice ? (rawSlice.replace(/[^a-z0-9-]/gi, '') || 'invalid-slice') : 'code-of-canon-law';
  const ROOT = 'structure/act-history/' + SLICE;

  const headerHost = document.getElementById('law-header');
  const tallyEl = document.getElementById('tally');
  const scopeSummaryEl = document.getElementById('scope-summary');
  const disclaimerEl = document.getElementById('disclaimer');
  const bannerEl = document.getElementById('banner');
  const lookupForm = document.getElementById('lookup');
  const citationInput = document.getElementById('citation-input');
  const modeSelect = document.getElementById('mode-select');
  const lineSelect = document.getElementById('line-select');
  const langSelect = document.getElementById('lang-select');
  const lookupSubmit = document.getElementById('lookup-submit');
  const canonMain = document.getElementById('canon');
  const structurePanel = document.getElementById('structure');
  const structureButton = document.getElementById('structure-button');
  const structureFilter = document.getElementById('structure-filter');
  const structureView = document.getElementById('structure-view');
  const actsPanel = document.getElementById('acts');
  const actClassFilter = document.getElementById('act-class-filter');
  const actSearchInput = document.getElementById('act-search-input');
  const actsView = document.getElementById('acts-view');
  const stationAside = document.getElementById('station');
  const bodiesPanel = document.getElementById('bodies');
  const bodiesView = document.getElementById('bodies-view');
  const extentPanel = document.getElementById('extent');
  const extentView = document.getElementById('extent-view');

  let spine = null;
  let indexData = null;
  let indexPending = null;
  let searchManifest = null;
  let searchShards = null;
  let searchPending = null;
  const fragmentCache = new Map();
  const unitPackLoader = T.createPackLoader(16);

  let currentCanonKey = '';
  let currentUnitId = '';
  let currentActId = '';
  let currentViewTitle = 'The Code, Canon by Canon';
  let canonToken = 0;
  let stationToken = 0;
  let structureLoaded = false;
  let printCtl = null;

  /* ------------------------------------------------------------------------
   * Retryable JSON fetch cache (rejected promises are ALWAYS evicted!)
   * --------------------------------------------------------------------- */

  function loadFragment(path) {
    if (fragmentCache.has(path)) return fragmentCache.get(path);
    const pending = T.loadJSON('structure/act-history/' + path).catch(function (err) {
      fragmentCache.delete(path);
      throw err;
    });
    fragmentCache.set(path, pending);
    return pending;
  }

  function loadUnit(row, idx) {
    const packs = idx && idx.unit_packs;
    if (packs && packs.schema === 'triptych-hash-packs/v1' &&
        Number.isInteger(packs.buckets) && packs.buckets > 0) {
      const packPath = packs.prefix + T.bucketName(row.unit, packs.buckets) + packs.suffix;
      return unitPackLoader.load('structure/act-history/' + packPath).then(function (pack) {
        if (!pack || !Object.prototype.hasOwnProperty.call(pack, row.unit)) {
          throw new Error(row.unit + ' was not found in ' + packPath);
        }
        return pack[row.unit];
      });
    }
    return loadFragment(row.path || (SLICE + '/unit/' + row.unit + '.json'));
  }

  function loadIndex() {
    if (indexData) return Promise.resolve(indexData);
    if (!indexPending) {
      const unitsPath = (spine && spine.units_path) || (SLICE + '/units.json');
      indexPending = T.loadJSON('structure/act-history/' + unitsPath).then(function (data) {
        indexData = data;
        C.learnGroups(data);
        renderScopeSummary();
        return data;
      }).catch(function (err) {
        indexPending = null;
        throw err;
      });
    }
    return indexPending;
  }

  function loadSearchShards() {
    if (searchShards) return Promise.resolve(searchShards);
    if (!searchPending) {
      const manifestPath = (spine && spine.search_index) || (SLICE + '/search.json');
      searchPending = T.loadJSON('structure/act-history/' + manifestPath).then(function (manifest) {
        searchManifest = manifest;
        renderScopeSummary();
        const shards = (manifest && manifest.shards) || [];
        return Promise.all(shards.map(function (sh) {
          return T.loadJSON('structure/act-history/' + sh.path);
        }));
      }).then(function (loaded) {
        searchShards = loaded;
        return loaded;
      }).catch(function (err) {
        searchPending = null;
        throw err;
      });
    }
    return searchPending;
  }

  /* ------------------------------------------------------------------------
   * URL hash synchronization (replace on canonicalize, push on user action)
   * --------------------------------------------------------------------- */

  function announce(msg) {
    if (!msg) {
      bannerEl.hidden = true;
      bannerEl.textContent = '';
      return;
    }
    bannerEl.hidden = false;
    bannerEl.textContent = msg;
  }

  function hashPairs(overrides) {
    const o = overrides || {};
    const pairs = [];
    const canonVal = 'canon' in o ? o.canon : '';
    const unitVal = 'unit' in o ? o.unit : '';
    const queryVal = 'q' in o ? o.q : '';
    const lineVal = 'line' in o ? o.line : (lineSelect.value || '');
    const actVal = 'act' in o ? o.act : currentActId;
    const langVal = 'lang' in o ? o.lang : (langSelect.value || 'bilingual');
    if (canonVal) pairs.push(['canon', canonVal]);
    if (unitVal) pairs.push(['unit', unitVal]);
    if (queryVal) pairs.push(['q', queryVal]);
    if (lineVal) pairs.push(['line', lineVal]);
    if (actVal) pairs.push(['act', actVal]);
    if (langVal && langVal !== 'bilingual') pairs.push(['lang', langVal]);
    return pairs;
  }

  function syncHash(overrides, replace) {
    const pairs = hashPairs(overrides);
    if (replace) T.replaceHash(pairs);
    else T.writeHash(pairs);
  }

  /* ------------------------------------------------------------------------
   * Scope summary & opening landing
   * --------------------------------------------------------------------- */

  function renderScopeSummary() {
    if (!spine) return;
    const summary = M.scopeSummary(spine, indexData, searchManifest);
    const asOf = summary.recordedOn ? ' · Record as of ' + summary.recordedOn : '';
    tallyEl.textContent =
      summary.lines.length + ' bodies of law · ' +
      summary.totalActs + ' legislative acts · ' +
      (indexData ? (summary.totalCanons + ' catalogued canons (' + summary.totalUnits + ' units)') : 'loading canon index…') +
      ' · ' + summary.totalInterpretations + ' authentic interpretations' + asOf;

    disclaimerEl.textContent = summary.disclaimer;

    T.clear(scopeSummaryEl);
    summary.lines.forEach(function (line) {
      const card = T.el('button', 'scope-card' + (lineSelect.value === line.id ? ' scope-card-active' : ''));
      card.type = 'button';
      card.appendChild(T.el('span', 'scope-card-title', line.label));
      const statParts = [line.acts + ' acts'];
      if (indexData) {
        statParts.push(
          line.canons + (line.canonicalTotal ? ' / ' + line.canonicalTotal : '') + ' canons'
        );
        if (line.withLatin) statParts.push(line.withLatin + ' Latin');
        if (line.withEnglish) statParts.push(line.withEnglish + ' English');
      }
      card.appendChild(T.el('span', 'scope-card-stats', statParts.join(' · ')));
      card.addEventListener('click', function () {
        const nextLine = lineSelect.value === line.id ? '' : line.id;
        lineSelect.value = nextLine;
        renderScopeSummary();
        renderTimeline();
        if (structureLoaded) renderStructure();
        syncHash({
          canon: currentCanonKey ? citationInput.value.trim() : '',
          unit: currentUnitId,
          line: nextLine
        }, false);
      });
      scopeSummaryEl.appendChild(card);
    });
    scopeSummaryEl.hidden = false;
  }

  function renderLanding() {
    currentCanonKey = '';
    currentUnitId = '';
    currentViewTitle = 'The Code, Canon by Canon';
    T.clear(canonMain);
    canonMain.setAttribute('aria-busy', 'false');

    const box = T.el('div', 'lookup-invite');
    box.appendChild(T.el('h2', 'panel-title', 'Look up a canon or search the Codes'));
    box.appendChild(T.el('p', 'lookup-invite-lede',
      'Enter any modern or classical canon citation — or switch to bilingual search ' +
      'for Latin terms, English working translations, division rubrics, and papal acts.'));

    const examples = [
      { label: 'CIC 1983 c. 750 §2', q: 'CIC 1983 c. 750 §2' },
      { label: 'c. 1095', q: 'c. 1095' },
      { label: 'CIC 1917 c. 1081 §1', q: 'CIC 1917 c. 1081 §1' },
      { label: 'CCEO c. 1', q: 'CCEO c. 1' },
      { label: 'c. 1367 (Book VI renumbering)', q: 'CIC 1983 c. 1367' },
      { label: 'Search: matrimonium', q: 'matrimonium' },
      { label: 'Search: Mitis Iudex', q: 'Mitis Iudex' }
    ];
    const row = T.el('div', 'lookup-examples');
    examples.forEach(function (ex) {
      const btn = T.el('button', 'example-chip', ex.label);
      btn.type = 'button';
      btn.addEventListener('click', function () {
        citationInput.value = ex.q;
        modeSelect.value = 'auto';
        runLookup(ex.q, { push: true });
      });
      row.appendChild(btn);
    });
    box.appendChild(row);
    canonMain.appendChild(box);
    if (printCtl) printCtl.invalidate();
  }

  /* ------------------------------------------------------------------------
   * Bilingual body rendering helper (respects `langSelect` + `lang="la"`)
   * --------------------------------------------------------------------- */

  function formatCanonText(raw) {
    return String(raw || '')
      .replace(/\r\n/g, '\n')
      .replace(/\n+(?!(?:§|\d{1,2}\s*[°º]|\n))/g, ' ')
      .replace(/[ \t]{2,}/g, ' ')
      .trim();
  }

  function renderCanonBody(body, langMode) {
    const wrap = T.el('div', 'canon-side');

    if (body.state === C.WITHHELD) {
      const p = T.el('p', 'canon-withheld');
      p.appendChild(T.el('strong', null, 'Text withheld: '));
      p.appendChild(document.createTextNode(body.reason));
      wrap.appendChild(p);
      return wrap;
    }

    const hasLatin = body.state === C.PRESENT && Boolean(body.text);
    const hasEnglish = Boolean(body.translation);

    if (!hasLatin && !hasEnglish) {
      wrap.appendChild(T.el('p', 'canon-unread',
        'Text not yet transcribed in this record.'));
      return wrap;
    }

    const showLatin = (langMode !== 'english') || !hasEnglish;
    const showEnglish = (langMode !== 'latin') && hasEnglish;
    const grid = T.el('div', 'canon-text-grid' + (showLatin && showEnglish ? ' bilingual' : ''));

    if (showLatin && hasLatin) {
      const pane = T.el('div', 'canon-text-pane');
      pane.appendChild(T.el('p', 'canon-lang-label', 'Official Latin'));
      const txt = T.el('p', 'canon-text', formatCanonText(body.text));
      txt.setAttribute('lang', 'la');
      pane.appendChild(txt);
      grid.appendChild(pane);
    } else if (showLatin && !hasLatin) {
      const pane = T.el('div', 'canon-text-pane');
      pane.appendChild(T.el('p', 'canon-lang-label', 'Official Latin'));
      pane.appendChild(T.el('p', 'canon-unread', 'Latin text not yet transcribed.'));
      grid.appendChild(pane);
    }

    if (showEnglish) {
      const pane = T.el('div', 'canon-text-pane');
      const label = T.el('p', 'canon-lang-label', 'English ');
      const statusSuffix = body.translation_status ? ' [' + body.translation_status + ']' : '';
      label.appendChild(T.el('span', 'translation-badge', M.WORKING_TRANSLATION_BADGE + statusSuffix));
      pane.appendChild(label);
      pane.appendChild(T.el('p', 'canon-translation', formatCanonText(body.translation)));
      grid.appendChild(pane);
    }

    wrap.appendChild(grid);
    return wrap;
  }

  /* ------------------------------------------------------------------------
   * Open & render a Canon (complete with history, fontes, cites, backlinks)
   * --------------------------------------------------------------------- */

  async function openCanon(entry, options) {
    const opts = options || {};
    const token = ++canonToken;
    currentCanonKey = entry.key;
    const focusUnit = opts.unitId || (entry.rows[0] && entry.rows[0].unit) || '';
    currentUnitId = focusUnit;

    if (opts.updateHash !== false) {
      syncHash({
        canon: entry.canon,
        unit: opts.unitId || '',
        q: '',
        line: entry.line || lineSelect.value
      }, Boolean(opts.replace));
    }

    canonMain.setAttribute('aria-busy', 'true');
    T.clear(canonMain);
    canonMain.appendChild(T.el('p', 'placeholder', 'Loading ' + C.canonCitation(entry.canon) + '…'));

    try {
      const idx = await loadIndex();
      const loaded = await Promise.all(entry.rows.map(function (row) {
        return loadUnit(row, idx).then(function (frag) { return [row.unit, frag]; });
      }));
      if (token !== canonToken) return;

      const fragMap = new Map(loaded);
      const vm = M.canonView(entry, fragMap, spine, idx, { langMode: langSelect.value });
      renderCanonView(vm);
      announce('Showing ' + vm.citation + ' (' + vm.lineLabel + ')');
      if (opts.focus !== false) {
        canonMain.focus({ preventScroll: false });
      }
    } catch (error) {
      if (token !== canonToken) return;
      canonMain.setAttribute('aria-busy', 'false');
      T.clear(canonMain);
      const box = T.el('div', 'lookup-missing');
      box.appendChild(T.el('p', null, 'Could not load ' + C.canonCitation(entry.canon) + ': ' + (error.message || error)));
      const retry = T.el('button', 'link-button', 'Retry loading this canon');
      retry.type = 'button';
      retry.addEventListener('click', function () { openCanon(entry, { replace: true }); });
      box.appendChild(retry);
      canonMain.appendChild(box);
    }
  }

  function openUnitById(unitId, options) {
    return loadIndex().then(function (idx) {
      const row = (idx.units || []).find(function (r) { return r.unit === unitId; });
      if (!row) {
        announce('Unit ' + unitId + ' was not found in the canon index.');
        return;
      }
      const all = C.canons(idx.units || []);
      const entry = all.find(function (e) {
        return e.rows.some(function (r) { return r.unit === unitId; });
      });
      if (!entry) return;
      const asked = C.paragraphOf(row);
      const askedItem = C.itemOf(row);
      const target = Object.assign({}, entry);
      if (asked) target.asked = asked;
      if (askedItem) target.asked_item = askedItem;
      return openCanon(target, Object.assign({ unitId: unitId }, options || {}));
    });
  }

  function renderCanonView(vm) {
    currentViewTitle = vm.citation + ' — ' + vm.lineLabel;
    T.clear(canonMain);
    canonMain.setAttribute('aria-busy', 'false');

    const head = T.el('div', 'canon-head');
    head.appendChild(T.el('h2', 'canon-citation', vm.citation));
    head.appendChild(T.el('p', 'canon-line', vm.lineLabel));

    if (vm.trail.length) {
      const place = T.el('p', 'canon-place');
      vm.trail.forEach(function (step, i) {
        if (i > 0) place.appendChild(T.el('span', 'canon-place-sep', ' › '));
        if (step.kind) {
          place.appendChild(T.el('span', 'canon-place-kind', step.kind));
          place.appendChild(document.createTextNode(' '));
        }
        place.appendChild(document.createTextNode(step.label));
        if (step.latin_title && step.latin_title !== step.label) {
          place.appendChild(document.createTextNode(' '));
          const lat = T.el('span', 'canon-place-latin', '(' + step.latin_title + ')');
          lat.setAttribute('lang', 'la');
          place.appendChild(lat);
        }
      });
      head.appendChild(place);
    } else {
      head.appendChild(T.el('p', 'canon-place canon-place-none', 'Unplaced in the recorded structure.'));
    }
    canonMain.appendChild(head);

    canonMain.appendChild(T.el('p', 'canon-state', vm.standingSummary));

    if (vm.askedMissing) {
      const askedDesc = (vm.asked ? '§' + vm.asked : '') + (vm.askedItem ? (vm.asked ? ', ' : '') + vm.askedItem + '°' : '');
      canonMain.appendChild(T.el('p', 'asked-warning',
        'Notice: you cited ' + vm.citation + ' ' + askedDesc +
        ', which is not carried as a distinct paragraph/item in this canon. Showing all carried paragraphs below.'));
    }

    vm.paragraphs.forEach(function (para) {
      const block = T.el('article', 'canon-paragraph-block' + (para.askedMatch ? ' canon-paragraph-asked' : ''));

      const h3 = T.el('h3', 'canon-paragraph-head');
      h3.appendChild(T.el('span', null, para.name));
      if (para.askedMatch) {
        h3.appendChild(document.createTextNode(' '));
        h3.appendChild(T.el('span', 'asked-badge', 'the paragraph you cited'));
      }
      if (!para.standing) {
        h3.appendChild(document.createTextNode(' '));
        h3.appendChild(T.el('span', 'act-badge', 'abrogated / replaced'));
      }
      h3.appendChild(document.createTextNode(' '));
      const perm = T.el('a', 'unit-permalink', '#' + para.unit);
      perm.href = '#unit=' + encodeURIComponent(para.unit) + '&line=' + encodeURIComponent(vm.line);
      perm.addEventListener('click', function (ev) {
        ev.preventDefault();
        currentUnitId = para.unit;
        syncHash({ canon: vm.canon, unit: para.unit, q: '', line: vm.line }, false);
        announce('Address updated to ' + para.unit);
      });
      h3.appendChild(perm);
      block.appendChild(h3);

      block.appendChild(renderCanonBody(para.body, vm.langMode));

      if (para.body.established) {
        const estP = T.el('p', 'canon-established', 'Text established by ');
        const btn = T.el('button', 'link-button', para.body.established);
        btn.type = 'button';
        btn.addEventListener('click', function () { openStation(para.body.established, { push: true }); });
        estP.appendChild(btn);
        block.appendChild(estP);
      }

      if (para.moved_from || para.replaced_by || para.subject_note) {
        const noteBox = T.el('div', 'canon-renumber-banner');
        if (para.subject_note) noteBox.appendChild(T.el('p', null, para.subject_note));
        if (para.moved_from) noteBox.appendChild(T.el('p', null, 'Prior numbering: ' + para.moved_from));
        if (para.replaced_by) noteBox.appendChild(T.el('p', null, 'Relocated / succeeded by: ' + para.replaced_by));
        block.appendChild(noteBox);
      }

      // Cross-references: Fontes & cited_in_fontes
      if (para.fontes.length || para.citedInFontes.length) {
        const sec = T.el('div', 'crossref-section');
        sec.appendChild(T.el('h4', 'crossref-title', 'Sourced cross-Code fontes & parallels'));
        const ul = T.el('ul', 'crossref-list');
        para.fontes.forEach(function (f) {
          const li = T.el('li', 'crossref-item');
          li.appendChild(T.el('span', 'crossref-rel', f.relation));
          if (f.target_unit) {
            const btn = T.el('button', 'link-button', (f.target_name || f.target_unit) + (f.target_line ? ' (' + M.lineLabel(spine, f.target_line) + ')' : ''));
            btn.type = 'button';
            btn.addEventListener('click', function () { openUnitById(f.target_unit, { replace: false }); });
            li.appendChild(btn);
          } else {
            li.appendChild(document.createTextNode(f.target_citation || ''));
          }
          if (f.note) li.appendChild(document.createTextNode(' — ' + f.note));
          li.appendChild(T.el('span', 'crossref-source', 'Source: ' + f.source));
          ul.appendChild(li);
        });
        para.citedInFontes.forEach(function (f) {
          const li = T.el('li', 'crossref-item');
          li.appendChild(T.el('span', 'crossref-rel', 'referenced as ' + f.relation + ' by'));
          const btn = T.el('button', 'link-button', (f.name || f.unit) + (f.line ? ' (' + M.lineLabel(spine, f.line) + ')' : ''));
          btn.type = 'button';
          btn.addEventListener('click', function () { openUnitById(f.unit, { replace: false }); });
          li.appendChild(btn);
          if (f.note) li.appendChild(document.createTextNode(' — ' + f.note));
          li.appendChild(T.el('span', 'crossref-source', 'Source: ' + f.source));
          ul.appendChild(li);
        });
        sec.appendChild(ul);
        block.appendChild(sec);
      }

      // Intra-Code cites & cited_by
      if (para.cites.length || para.citedBy.length) {
        const sec = T.el('div', 'crossref-section');
        if (para.cites.length) {
          sec.appendChild(T.el('h4', 'crossref-title', 'Canons cited in this text'));
          const pills = T.el('div', 'cites-pills');
          para.cites.forEach(function (c) {
            const btn = T.el('button', 'cite-pill', c.name);
            btn.type = 'button';
            btn.addEventListener('click', function () { openUnitById(c.unit, { replace: false }); });
            pills.appendChild(btn);
          });
          sec.appendChild(pills);
        }
        if (para.citedBy.length) {
          const t2 = T.el('h4', 'crossref-title', 'Cited by (' + para.citedBy.length + ')');
          t2.style.marginTop = para.cites.length ? '0.6rem' : '0';
          sec.appendChild(t2);
          const pills = T.el('div', 'cites-pills');
          para.citedBy.forEach(function (c) {
            const btn = T.el('button', 'cite-pill', c.name);
            btn.type = 'button';
            btn.addEventListener('click', function () { openUnitById(c.unit, { replace: false }); });
            pills.appendChild(btn);
          });
          sec.appendChild(pills);
        }
        block.appendChild(sec);
      }

      // Triptych /texts/ backlinks
      if (para.triptychArticles.length) {
        const sec = T.el('div', 'crossref-section');
        sec.appendChild(T.el('h4', 'crossref-title', 'Discussed in Triptych publications'));
        const ul = T.el('ul', 'crossref-list');
        para.triptychArticles.forEach(function (art) {
          const li = T.el('li', 'crossref-item');
          const a = T.el('a', null, art.document);
          a.href = art.url;
          li.appendChild(a);
          li.appendChild(document.createTextNode(' (' + art.provider + ')'));
          ul.appendChild(li);
        });
        sec.appendChild(ul);
        block.appendChild(sec);
      }

      // Legislative history & authentic interpretations
      if (para.history.length) {
        const histSec = T.el('div', 'crossref-section');
        histSec.appendChild(T.el('h4', 'crossref-title', 'Legislative history & interpretations (' + para.history.length + ')'));
        const ul = T.el('ul', 'stop-list');
        para.history.forEach(function (stop) {
          const cls = stop.isInterpretation ? 'stop-interpreted'
            : stop.state === 'gone' ? 'stop-gone'
              : stop.state === 'entered' ? 'stop-entered'
                : 'stop-changed';
          const li = T.el('li', 'change-card ' + cls);

          const headLine = T.el('div', 'change-head');
          const actBtn = T.el('button', 'link-button', stop.date + ' — ' + stop.title);
          actBtn.type = 'button';
          actBtn.addEventListener('click', function () { openStation(stop.act, { push: true }); });
          headLine.appendChild(actBtn);
          const pillText = stop.isInterpretation
            ? 'authentic interpretation'
            : (stop.kinds.length ? stop.kinds.join(', ') : stop.state);
          headLine.appendChild(T.el('span', 'kind-pill', pillText));
          li.appendChild(headLine);

          const metaBits = [];
          if (stop.effective_date) metaBits.push('Effective ' + stop.effective_date);
          if (stop.instrument) metaBits.push(stop.instrument);
          if (stop.authority) metaBits.push(stop.authority);
          if (metaBits.length) li.appendChild(T.el('p', 'stop-meta', metaBits.join(' · ')));

          if (stop.isInterpretation && stop.interpretation) {
            const it = stop.interpretation;
            const ib = T.el('div', 'interp-body');
            if (it.withheld) {
              ib.appendChild(T.el('p', 'interpretation-withheld', 'Words withheld: ' + it.withheld));
            }
            if (it.dubium) {
              const p = T.el('p', null);
              p.appendChild(T.el('strong', null, 'Dubium: '));
              const sp = T.el('span', null, it.dubium);
              sp.setAttribute('lang', 'la');
              p.appendChild(sp);
              ib.appendChild(p);
            }
            if (it.responsum) {
              const p = T.el('p', null);
              p.appendChild(T.el('strong', null, 'Responsum: '));
              const sp = T.el('span', null, it.responsum);
              sp.setAttribute('lang', 'la');
              p.appendChild(sp);
              ib.appendChild(p);
            }
            if (it.question) {
              const p = T.el('p', null);
              p.appendChild(T.el('strong', null, 'Question: '));
              p.appendChild(document.createTextNode(it.question));
              ib.appendChild(p);
            }
            if (it.answer) {
              const p = T.el('p', null);
              p.appendChild(T.el('strong', null, 'Answer: '));
              p.appendChild(document.createTextNode(it.answer));
              ib.appendChild(p);
            }
            ib.appendChild(T.el('p', 'interp-meta', 'Force: ' + it.forceWords));
            if (it.papal_act) ib.appendChild(T.el('p', 'interp-meta', 'Papal disposition: ' + it.papalActWords));
            if (it.citation) ib.appendChild(T.el('p', 'interp-meta', 'Citation: ' + it.citation));
            li.appendChild(ib);
          } else {
            if (stop.before && stop.after) {
              const pair = T.el('div', 'stop-pair');
              const was = T.el('div', 'stop-was');
              was.appendChild(T.el('p', 'stop-side-title', 'Before this act'));
              was.appendChild(renderCanonBody(stop.before, vm.langMode));
              const now = T.el('div', 'stop-now');
              now.appendChild(T.el('p', 'stop-side-title', 'After this act'));
              now.appendChild(renderCanonBody(stop.after, vm.langMode));
              pair.appendChild(was);
              pair.appendChild(now);
              li.appendChild(pair);
            }
            if (stop.cited && stop.cited.length) {
              stop.cited.forEach(function (c) {
                if (c.basis) li.appendChild(T.el('p', 'basis', c.basis));
              });
            }
            if (stop.marker) li.appendChild(T.el('pre', 'marker', stop.marker));
          }
          ul.appendChild(li);
        });
        histSec.appendChild(ul);
        block.appendChild(histSec);
      }

      canonMain.appendChild(block);
    });

    if (printCtl) printCtl.invalidate();
  }

  /* ------------------------------------------------------------------------
   * Lookup dispatcher (strict citation vs bilingual search)
   * --------------------------------------------------------------------- */

  async function runLookup(rawQuery, options) {
    const opts = options || {};
    const query = String(rawQuery || '').trim();
    if (!query) {
      renderLanding();
      if (opts.push) syncHash({ canon: '', unit: '', q: '' }, false);
      return;
    }

    canonMain.setAttribute('aria-busy', 'true');
    const token = ++canonToken;

    try {
      const idx = await loadIndex();
      const mode = modeSelect.value || 'auto';
      const parsed = mode === 'search' ? null : C.parseCitation(query);

      let shards = [];
      if (!parsed && mode !== 'cite') {
        shards = await loadSearchShards();
      }
      if (token !== canonToken) return;

      const resolved = M.resolveLookup(query, {
        mode: mode,
        line: lineSelect.value || '',
        lang: langSelect.value === 'latin' ? 'la' : (langSelect.value === 'english' ? 'en' : 'all'),
        units: idx.units || [],
        shards: shards,
        stations: (spine && spine.stations) || [],
        divisions: C.groupsIn(idx)
      });

      if (resolved.kind === 'citation-single') {
        await openCanon(resolved.entry, {
          replace: Boolean(opts.replace),
          updateHash: opts.updateHash !== false
        });
        return;
      }

      canonMain.setAttribute('aria-busy', 'false');
      T.clear(canonMain);

      if (resolved.kind === 'citation-multiple') {
        currentCanonKey = '';
        currentUnitId = '';
        currentViewTitle = 'Disambiguate ' + query;
        if (opts.updateHash !== false) {
          syncHash({ canon: query, unit: '', q: '', line: lineSelect.value }, Boolean(opts.replace));
        }
        canonMain.appendChild(T.el('h2', 'panel-title',
          resolved.entries.length + ' canons match "' + query + '"'));
        const distinctBodies = new Set(resolved.entries.map(function (e) { return e.line; })).size;
        const choicesWrap = T.el('div', 'lookup-choices');
        choicesWrap.appendChild(T.el('p', 'weak',
          distinctBodies > 1
            ? 'Each body of law numbers independently, so one number stands in more than one of them.'
            : 'More than one canon answers to that — they are not the same canon.'));
        const ul = T.el('ul', 'choice-list');
        resolved.entries.forEach(function (entry) {
          const li = T.el('li', 'choice');
          const btn = T.el('button', 'link-button', C.canonCitation(entry.canon));
          btn.type = 'button';
          btn.addEventListener('click', function () { openCanon(entry, { replace: false }); });
          li.appendChild(btn);
          li.appendChild(T.el('span', 'choice-line', M.lineLabel(spine, entry.line)));
          const trail = C.chainOf(entry.rows[0]);
          if (trail.length) {
            li.appendChild(T.el('span', 'choice-place', trail.map(function (s) { return s.label; }).join(' › ')));
          }
          if (!entry.rows.some(function (r) { return r.standing; })) {
            li.appendChild(T.el('span', 'choice-gone', 'abrogated'));
          }
          ul.appendChild(li);
        });
        choicesWrap.appendChild(ul);
        canonMain.appendChild(choicesWrap);
        announce(resolved.entries.length + ' matching canons across bodies of law.');
        return;
      }

      if (resolved.kind === 'citation-missing' || resolved.kind === 'citation-invalid') {
        currentCanonKey = '';
        currentUnitId = '';
        if (opts.updateHash !== false) {
          syncHash({ canon: query, unit: '', q: '', line: lineSelect.value }, Boolean(opts.replace));
        }
        const box = T.el('div', 'lookup-missing lookup-none');
        box.appendChild(T.el('h2', 'panel-title', 'No exact match for "' + query + '"'));
        box.appendChild(T.el('p', null, resolved.reason));
        const switchBtn = T.el('button', 'link-button', 'Search full Latin & English text for "' + query + '" instead');
        switchBtn.type = 'button';
        switchBtn.addEventListener('click', function () {
          modeSelect.value = 'search';
          runLookup(query, { push: true });
        });
        box.appendChild(switchBtn);
        canonMain.appendChild(box);
        announce(resolved.reason);
        return;
      }

      if (resolved.kind === 'search') {
        currentCanonKey = '';
        currentUnitId = '';
        currentViewTitle = 'Search: ' + query;
        if (opts.updateHash !== false) {
          syncHash({ canon: '', unit: '', q: query, line: lineSelect.value }, Boolean(opts.replace));
        }
        renderSearchResults(query, resolved.hits);
      }
    } catch (error) {
      if (token !== canonToken) return;
      canonMain.setAttribute('aria-busy', 'false');
      T.clear(canonMain);
      canonMain.appendChild(T.el('p', 'lookup-missing', 'Lookup failed: ' + (error.message || error)));
    }
  }

  function renderSearchResults(query, hits) {
    const total = hits.totalCanons + hits.totalActs + hits.totalDivisions;
    canonMain.appendChild(T.el('h2', 'panel-title',
      total + ' result' + (total === 1 ? '' : 's') + ' for "' + query + '"'));

    if (!total) {
      canonMain.appendChild(T.el('p', 'lookup-missing',
        'No canons, division rubrics, or legislative acts matched "' + query + '" in the selected body of law.'));
      announce('0 search results for ' + query);
      return;
    }

    if (hits.canons.length) {
      canonMain.appendChild(T.el('h3', 'block-subtitle',
        'Canons (' + hits.canons.length + (hits.totalCanons > hits.canons.length ? ' of ' + hits.totalCanons : '') + ')'));
      const ul = T.el('ul', 'search-results');
      hits.canons.forEach(function (hit) {
        const li = T.el('li', 'search-hit');
        const btn = T.el('button', 'link-button', hit.name);
        btn.type = 'button';
        btn.addEventListener('click', function () { openUnitById(hit.unit, { replace: false }); });
        li.appendChild(btn);
        li.appendChild(T.el('span', 'choice-line', M.lineLabel(spine, hit.line)));
        li.appendChild(T.el('span', 'search-hit-tags', 'matched in: ' + hit.matchedIn.join(', ')));
        if (hit.snippet) {
          const sn = T.el('p', 'search-hit-snippet', hit.snippet);
          if (hit.matchedIn.indexOf('Latin text') !== -1 && hit.matchedIn.indexOf('English working translation') === -1) {
            sn.setAttribute('lang', 'la');
          }
          li.appendChild(sn);
        }
        ul.appendChild(li);
      });
      canonMain.appendChild(ul);
    }

    if (hits.acts.length) {
      canonMain.appendChild(T.el('h3', 'block-subtitle',
        'Legislative acts (' + hits.acts.length + (hits.totalActs > hits.acts.length ? ' of ' + hits.totalActs : '') + ')'));
      const ul = T.el('ul', 'search-results');
      hits.acts.forEach(function (act) {
        const li = T.el('li', 'search-hit');
        const btn = T.el('button', 'link-button', act.date + ' — ' + act.title);
        btn.type = 'button';
        btn.addEventListener('click', function () { openStation(act.id, { push: true }); });
        li.appendChild(btn);
        li.appendChild(T.el('span', 'choice-line', M.lineLabel(spine, act.line)));
        if (act.snippet) li.appendChild(T.el('p', 'search-hit-snippet', act.snippet));
        ul.appendChild(li);
      });
      canonMain.appendChild(ul);
    }

    if (hits.divisions.length) {
      canonMain.appendChild(T.el('h3', 'block-subtitle', 'Divisions & rubrics (' + hits.divisions.length + ')'));
      const ul = T.el('ul', 'search-results');
      hits.divisions.forEach(function (dv) {
        const li = T.el('li', 'search-hit');
        li.appendChild(T.el('strong', null, (dv.designation ? dv.designation + ' — ' : '') + dv.title));
        if (dv.latin_title && dv.latin_title !== dv.title) {
          const lat = T.el('span', 'division-latin', dv.latin_title);
          lat.setAttribute('lang', 'la');
          li.appendChild(lat);
        }
        if (dv.note) li.appendChild(T.el('p', 'search-hit-snippet', dv.note));
        ul.appendChild(li);
      });
      canonMain.appendChild(ul);
    }
    announce(total + ' search results for ' + query);
  }

  /* ------------------------------------------------------------------------
   * Structure tree (with live filter)
   * --------------------------------------------------------------------- */

  function renderDivisionNode(node, needle) {
    const labelText = [node.kind, node.label, node.latin_title].join(' ');
    const selfMatches = !needle || C.normalizeSearchText(labelText).indexOf(needle) !== -1;
    const matchedChildren = node.children.map(function (c) {
      return renderDivisionNode(c, selfMatches ? '' : needle);
    }).filter(Boolean);
    const matchedCanons = selfMatches
      ? node.canons
      : node.canons.filter(function (entry) {
        return C.normalizeSearchText(C.canonCitation(entry.canon)).indexOf(needle) !== -1;
      });
    if (needle && !selfMatches && !matchedChildren.length && !matchedCanons.length) {
      return null;
    }

    const details = T.el('details', 'division');
    if (needle) details.open = true;
    const summary = T.el('summary', 'division-summary');
    if (node.kind) summary.appendChild(T.el('span', 'division-kind', node.kind));
    summary.appendChild(document.createTextNode(node.label || node.id));
    if (node.latin_title && node.latin_title !== node.label) {
      const lat = T.el('span', 'division-latin', '(' + node.latin_title + ')');
      lat.setAttribute('lang', 'la');
      summary.appendChild(lat);
    }
    summary.appendChild(T.el('span', 'division-count', C.countIn(node) + ' canons'));
    details.appendChild(summary);

    matchedChildren.forEach(function (childEl) { details.appendChild(childEl); });
    if (matchedCanons.length) {
      let populated = false;
      function populateCanons() {
        if (populated) return;
        populated = true;
        const ul = T.el('ul', 'division-canons');
        matchedCanons.forEach(function (entry) {
          const li = T.el('li', null);
          const btn = T.el('button', 'link-button', C.canonCitation(entry.canon));
          btn.type = 'button';
          btn.addEventListener('click', function () { openCanon(entry, { replace: false }); });
          li.appendChild(btn);
          if (entry.rows.length > 1) {
            li.appendChild(T.el('span', 'choice-line', entry.rows.length + ' paragraphs'));
          }
          ul.appendChild(li);
        });
        details.appendChild(ul);
      }
      if (needle) {
        populateCanons();
      } else {
        details.addEventListener('toggle', function () {
          if (details.open) populateCanons();
        });
      }
    }
    return details;
  }

  function renderStructure() {
    if (!indexData) return;
    structureLoaded = true;
    structureButton.hidden = true;
    structureFilter.hidden = false;
    T.clear(structureView);

    const needle = C.normalizeSearchText(structureFilter.value || '');
    const selectedLine = lineSelect.value || '';
    const lines = ((spine && spine.lines) || []).filter(function (l) {
      return !selectedLine || l.id === selectedLine;
    });

    lines.forEach(function (line) {
      const rows = (indexData.units || []).filter(function (u) { return u.line === line.id; });
      if (!rows.length) return;
      const nodes = C.tree(rows).map(function (n) { return renderDivisionNode(n, needle); }).filter(Boolean);
      if (!nodes.length) return;
      const sec = T.el('div', 'structure-line');
      sec.appendChild(T.el('h3', 'block-subtitle', line.label + ' (' + C.canons(rows).length + ' canons)'));
      nodes.forEach(function (el) { sec.appendChild(el); });
      structureView.appendChild(sec);
    });
  }

  /* ------------------------------------------------------------------------
   * Embedded filterable Act Timeline & Station detail
   * --------------------------------------------------------------------- */

  function renderTimeline() {
    if (!spine) return;
    const tl = M.timelineView(spine, {
      line: lineSelect.value || '',
      actClass: actClassFilter.value || '',
      query: actSearchInput.value || ''
    });
    T.clear(actsView);

    if (!tl.stations.length) {
      actsView.appendChild(T.el('p', 'canon-unread', 'No legislative acts match the current filter.'));
      return;
    }

    const ul = T.el('ul', 'acts-list');
    tl.stations.forEach(function (st) {
      const classes = ['act'];
      if (st.stationKind === C.KIND.PRINTED) classes.push('act-printed');
      if (st.actClass === 'interpretation') classes.push('act-interpretation');
      if (st.actClass === 'rescript' || st.actClass === 'derogation') classes.push('act-' + st.actClass);
      if (st.id === currentActId) classes.push('act-selected');

      const li = T.el('li', classes.join(' '));
      const btn = T.el('button', 'act-open', st.date + ' — ' + st.title);
      btn.type = 'button';
      btn.addEventListener('click', function () { openStation(st.id, { push: true }); });
      li.appendChild(btn);

      const meta = T.el('p', 'act-meta');
      meta.appendChild(document.createTextNode(st.lineLabel));
      if (st.effectiveDate) meta.appendChild(document.createTextNode(' · eff. ' + st.effectiveDate));
      if (st.authority) meta.appendChild(document.createTextNode(' · ' + st.authority));
      if (st.actClassLabel) meta.appendChild(T.el('span', 'act-badge', st.actClassLabel));
      if (st.sameInstrumentAs) meta.appendChild(T.el('span', 'act-badge', 'cross-Code instrument'));
      li.appendChild(meta);

      const extentBits = [];
      const ch = st.changed || {};
      if (ch.units_entered) extentBits.push(ch.units_entered + ' entered');
      if (ch.units_changed) extentBits.push(ch.units_changed + ' amended');
      if (ch.units_gone) extentBits.push(ch.units_gone + ' abrogated');
      if (ch.interpretations) extentBits.push(ch.interpretations + ' interpretation' + (ch.interpretations === 1 ? '' : 's'));
      if (st.totalCanonsTouched) extentBits.push(st.totalCanonsTouched + ' canons in full act');
      if (extentBits.length) {
        li.appendChild(T.el('p', 'act-extent', extentBits.join(' · ')));
      }
      ul.appendChild(li);
    });
    actsView.appendChild(ul);
  }

  async function openStation(actId, options) {
    const opts = options || {};
    const station = ((spine && spine.stations) || []).find(function (s) { return s.id === actId; });
    if (!station) return;

    const token = ++stationToken;
    currentActId = actId;
    renderTimeline();
    if (opts.push) {
      syncHash({
        canon: currentCanonKey ? citationInput.value.trim() : '',
        unit: currentUnitId,
        act: actId
      }, false);
    }

    stationAside.hidden = false;
    T.clear(stationAside);
    stationAside.appendChild(T.el('p', 'placeholder', 'Loading act details…'));

    try {
      const results = await Promise.all([
        loadFragment(station.station_path),
        loadIndex().catch(function () { return null; })
      ]);
      if (token !== stationToken) return;
      const vm = M.actView(station, results[0], spine);
      renderActDetail(vm);
      if (opts.scroll !== false) {
        stationAside.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }
    } catch (error) {
      if (token !== stationToken) return;
      T.clear(stationAside);
      const p = T.el('p', 'lookup-missing', 'Could not load act details: ' + (error.message || error));
      const retry = T.el('button', 'link-button', 'Retry');
      retry.type = 'button';
      retry.addEventListener('click', function () { openStation(actId, { push: false }); });
      stationAside.appendChild(p);
      stationAside.appendChild(retry);
    }
  }

  function renderActDetail(vm) {
    T.clear(stationAside);
    const head = T.el('div', 'detail-head');
    head.appendChild(T.el('h3', 'detail-title', vm.title));
    const closeBtn = T.el('button', 'detail-close', 'Close');
    closeBtn.type = 'button';
    closeBtn.addEventListener('click', function () {
      currentActId = '';
      stationAside.hidden = true;
      renderTimeline();
      syncHash({
        canon: currentCanonKey ? citationInput.value.trim() : '',
        unit: currentUnitId,
        act: ''
      }, false);
    });
    head.appendChild(closeBtn);
    stationAside.appendChild(head);

    const dl = T.el('dl', 'facts');
    function fact(k, v) {
      if (!v) return;
      dl.appendChild(T.el('dt', null, k));
      dl.appendChild(T.el('dd', null, v));
    }
    fact('Body of law', vm.lineLabel);
    fact('Date', vm.date + (vm.effectiveDate ? ' (effective ' + vm.effectiveDate + ')' : ''));
    fact('Act class', vm.actClassLabel);
    fact('Station evidence', vm.stationKind + ' (' + vm.actCitation + ')');
    fact('Authority', vm.authority);
    fact('Instrument', vm.instrument);
    fact('Citation', vm.citation);
    if (vm.totalCanonsTouched) fact('Full act scope', vm.totalCanonsTouched + ' canons');
    stationAside.appendChild(dl);

    if (vm.effect) stationAside.appendChild(T.el('p', 'detail-effect', vm.effect));

    if (vm.twin) {
      const p = T.el('p', 'weak', 'Same papal instrument on another body of law: ');
      const btn = T.el('button', 'link-button', vm.twin.title + ' (' + vm.twin.lineLabel + ')');
      btn.type = 'button';
      btn.addEventListener('click', function () { openStation(vm.twin.id, { push: true }); });
      p.appendChild(btn);
      stationAside.appendChild(p);
    }

    if (vm.companions.length) {
      vm.companions.forEach(function (comp) {
        const p = T.el('p', 'weak', 'Companion parallel act: ');
        const btn = T.el('button', 'link-button', comp.title + (comp.lineLabel ? ' (' + comp.lineLabel + ')' : ''));
        btn.type = 'button';
        btn.addEventListener('click', function () { openStation(comp.id, { push: true }); });
        p.appendChild(btn);
        stationAside.appendChild(p);
      });
    }

    if (vm.witnesses.length) {
      const sec = T.el('div', 'panel-block');
      sec.appendChild(T.el('h4', 'crossref-title', 'Attesting witnesses'));
      const ul = T.el('ul', 'crossref-list');
      vm.witnesses.forEach(function (w) {
        const li = T.el('li', 'crossref-item');
        if (w.sources_url) {
          const a = T.el('a', null, w.label);
          a.href = w.sources_url;
          li.appendChild(a);
        } else {
          li.appendChild(document.createTextNode(w.label));
        }
        li.appendChild(document.createTextNode(' [' + w.rights + '; ' + w.read_from + ']'));
        ul.appendChild(li);
      });
      sec.appendChild(ul);
      stationAside.appendChild(sec);
    }

    if (vm.edges && Object.keys(vm.edges).length) {
      const details = T.el('details', 'fold');
      details.appendChild(T.el('summary', null, 'Lineage & editorial basis'));
      ['root_basis', 'parent_basis', 'distinct_edition_basis', 'reception_basis', 'act_citation_note'].forEach(function (key) {
        if (vm.edges[key]) {
          details.appendChild(T.el('p', 'basis', vm.edges[key]));
        }
      });
      stationAside.appendChild(details);
    }

    if (vm.units.length) {
      const sec = T.el('div', 'touched-group');
      sec.appendChild(T.el('h4', 'crossref-title', 'Canons reached (' + vm.units.length + ')'));
      const listHost = T.el('div', null);
      sec.appendChild(listHost);
      const PAGE_SIZE = 80;
      let rendered = 0;

      function renderBatch(count) {
        const end = Math.min(vm.units.length, rendered + count);
        for (let idx = rendered; idx < end; idx += 1) {
          const u = vm.units[idx];
          const d = T.el('details', 'touched');
          const sum = T.el('summary', 'touched-summary');
          sum.appendChild(T.el('span', 'touched-citation', C.citationOf(u.after || u.before || { unit: u.unit })));
          sum.appendChild(T.el('span', 'touched-state', u.kinds && u.kinds.length ? u.kinds.join(', ') : u.state));
          d.appendChild(sum);
          const body = T.el('div', 'touched-body');
          const openBtn = T.el('button', 'link-button', 'Open full canon history');
          openBtn.type = 'button';
          openBtn.addEventListener('click', function () { openUnitById(u.unit, { replace: false }); });
          body.appendChild(openBtn);
          if (u.cited && u.cited.length && u.cited[0].basis) {
            body.appendChild(T.el('p', 'basis', u.cited[0].basis));
          }
          d.appendChild(body);
          listHost.appendChild(d);
        }
        rendered = end;
      }

      renderBatch(PAGE_SIZE);
      if (rendered < vm.units.length) {
        const moreBtn = T.el('button', 'button-secondary',
          'Show more canons (' + rendered + ' of ' + vm.units.length + ' shown)');
        moreBtn.type = 'button';
        moreBtn.addEventListener('click', function () {
          renderBatch(200);
          if (rendered >= vm.units.length) {
            moreBtn.remove();
          } else {
            moreBtn.textContent = 'Show more canons (' + rendered + ' of ' + vm.units.length + ' shown)';
          }
        });
        sec.appendChild(moreBtn);
      }
      stationAside.appendChild(sec);
    }

    if (vm.interpretations.length) {
      const sec = T.el('div', 'touched-group');
      sec.appendChild(T.el('h4', 'crossref-title', 'Authentic interpretations (' + vm.interpretations.length + ')'));
      vm.interpretations.forEach(function (it) {
        const card = T.el('div', 'touched');
        const btn = T.el('button', 'link-button', it.unit);
        btn.type = 'button';
        btn.addEventListener('click', function () { openUnitById(it.unit, { replace: false }); });
        card.appendChild(btn);
        if (it.question) card.appendChild(T.el('p', null, it.question));
        if (it.answer) card.appendChild(T.el('p', 'interp-meta', it.answer));
        sec.appendChild(card);
      });
      stationAside.appendChild(sec);
    }

    // Lazy standing state inspection (retryable!)
    if (vm.statePath) {
      const stateFold = T.el('details', 'fold');
      stateFold.appendChild(T.el('summary', null, 'Read the Code as it stood after this act'));
      const stateHost = T.el('div', null);
      stateFold.appendChild(stateHost);
      let loaded = false;
      stateFold.addEventListener('toggle', function () {
        if (!stateFold.open || loaded) return;
        T.clear(stateHost);
        stateHost.appendChild(T.el('p', 'placeholder', 'Loading standing state…'));
        loadFragment(vm.statePath).then(function (standing) {
          loaded = true;
          const stVm = M.stateView({ id: vm.id, title: vm.title, date: vm.date, effective_date: vm.effectiveDate, line: vm.line }, standing, spine, { includeEmpty: false });
          T.clear(stateHost);
          stateHost.appendChild(T.el('p', 'interp-meta',
            stVm.totals.units + ' standing canons across ' + stVm.divisions.length + ' populated divisions' +
            (stVm.stateMode === 'pointers' ? ' (click any canon to read full text)' : '') + '.'));
          stVm.divisions.forEach(function (dv) {
            const box = T.el('details', 'division');
            const s = T.el('summary', 'division-summary', (dv.designation ? dv.designation + ' — ' : '') + dv.title + ' (' + dv.units.length + ')');
            box.appendChild(s);
            const ul = T.el('ul', 'division-canons');
            dv.units.forEach(function (u) {
              const li = T.el('li', null);
              const btn = T.el('button', 'link-button', u.name);
              btn.type = 'button';
              btn.addEventListener('click', function () { openUnitById(u.unit, { replace: false }); });
              li.appendChild(btn);
              if (u.incipit) {
                const inc = T.el('span', 'choice-place', u.incipit);
                inc.setAttribute('lang', 'la');
                li.appendChild(inc);
              }
              ul.appendChild(li);
            });
            box.appendChild(ul);
            stateHost.appendChild(box);
          });
        }).catch(function (err) {
          loaded = false;
          T.clear(stateHost);
          stateHost.appendChild(T.el('p', 'lookup-missing', 'Could not load standing state: ' + (err.message || err)));
        });
      });
      stationAside.appendChild(stateFold);
    }
  }

  /* ------------------------------------------------------------------------
   * Bodies, commonality & witnesses
   * --------------------------------------------------------------------- */

  function renderBodies() {
    const vm = M.bodiesView(spine, indexData, searchManifest);
    T.clear(bodiesView);

    vm.summary.lines.forEach(function (line) {
      const card = T.el('div', 'body-card');
      card.appendChild(T.el('h3', null, line.label));
      if (line.note) card.appendChild(T.el('p', null, line.note));
      bodiesView.appendChild(card);
    });

    if (vm.commonality.length) {
      bodiesView.appendChild(T.el('h3', 'block-subtitle', 'Computed shared legislative bases'));
      const ul = T.el('ul', 'commonality-list');
      vm.commonality.forEach(function (row) {
        const li = T.el('li', null);
        li.appendChild(T.el('strong', null, row.aLabel + ' / ' + row.bLabel + ': '));
        if (!row.sharedBase.length) {
          li.appendChild(document.createTextNode('No shared promulgating act in this graph.'));
        } else {
          row.sharedBase.forEach(function (base, i) {
            if (i > 0) li.appendChild(document.createTextNode(', '));
            const btn = T.el('button', 'link-button', base.date + ' — ' + base.title);
            btn.type = 'button';
            btn.addEventListener('click', function () { openStation(base.id, { push: true }); });
            li.appendChild(btn);
          });
        }
        ul.appendChild(li);
      });
      bodiesView.appendChild(ul);
    }

    if (vm.witnesses.length) {
      const fold = T.el('details', 'fold');
      fold.appendChild(T.el('summary', null, 'Registered witnesses & Source Library links (' + vm.witnesses.length + ')'));
      const ul = T.el('ul', 'witnesses-list');
      vm.witnesses.forEach(function (w) {
        const li = T.el('li', null);
        if (w.sources_url) {
          const a = T.el('a', null, w.label);
          a.href = w.sources_url;
          li.appendChild(a);
        } else {
          li.appendChild(document.createTextNode(w.label));
        }
        li.appendChild(document.createTextNode(' (' + w.printed + ', ' + w.language + ', ' + w.rights + ')'));
        ul.appendChild(li);
      });
      fold.appendChild(ul);
      bodiesView.appendChild(fold);
    }
  }

  /* ------------------------------------------------------------------------
   * Apply URL hash (used on initial boot and on browser Back/Forward!)
   * --------------------------------------------------------------------- */

  async function applyHash(params) {
    const hash = params || T.readHash();
    const lineParam = hash.get('line') || '';
    const langParam = hash.get('lang') || 'bilingual';
    const actParam = hash.get('act') || hash.get('station') || '';
    const unitParam = hash.get('unit') || '';
    const canonParam = hash.get('canon') || '';
    const queryParam = hash.get('q') || '';

    lineSelect.value = lineParam;
    if (lineSelect.selectedIndex < 0) lineSelect.value = '';
    langSelect.value = langParam;
    if (langSelect.selectedIndex < 0) langSelect.value = 'bilingual';

    renderScopeSummary();
    renderTimeline();
    if (structureLoaded) renderStructure();

    if (actParam) {
      openStation(actParam, { push: false, scroll: false });
    } else if (currentActId) {
      currentActId = '';
      stationAside.hidden = true;
      renderTimeline();
    }

    if (unitParam) {
      citationInput.value = canonParam || unitParam;
      await openUnitById(unitParam, { replace: true, updateHash: false, focus: false });
    } else if (canonParam) {
      citationInput.value = canonParam;
      modeSelect.value = 'auto';
      await runLookup(canonParam, { replace: true, updateHash: false });
    } else if (queryParam) {
      citationInput.value = queryParam;
      modeSelect.value = 'search';
      await runLookup(queryParam, { replace: true, updateHash: false });
    } else {
      citationInput.value = '';
      renderLanding();
    }
  }

  /* ------------------------------------------------------------------------
   * Boot
   * --------------------------------------------------------------------- */

  async function start() {
    T.setInlineNotice(
      'The canon-law record could not be reached. Serve these pages over HTTP with generated data at "' + T.dataRoot + '".'
    );
    try {
      spine = await T.loadJSON(ROOT + '.json');
    } catch (error) {
      T.doneBootstrapping();
      T.fillSelect(lineSelect, [{ value: '', label: 'The record could not be read' }]);
      lineSelect.disabled = true;
      citationInput.disabled = true;
      citationInput.placeholder = 'The record could not be read';
      modeSelect.disabled = true;
      langSelect.disabled = true;
      lookupSubmit.disabled = true;
      canonMain.setAttribute('aria-busy', 'false');
      T.clear(canonMain);
      canonMain.appendChild(T.el('p', 'lookup-missing lookup-none',
        'The canon-law record for "' + SLICE + '" could not be read: ' + (error.message || error)));
      return;
    }
    T.doneBootstrapping();
    C.readVocabulary(spine);

    // Populate line & act-class selects
    T.fillSelect(lineSelect, [{ value: '', label: 'All bodies of law' }].concat(
      (spine.lines || []).map(function (l) { return { value: l.id, label: l.label }; })
    ));
    const tl = M.timelineView(spine, {});
    T.fillSelect(actClassFilter, [{ value: '', label: 'All act classes' }].concat(
      tl.actClasses.map(function (cls) {
        return { value: cls, label: M.ACT_CLASS_LABELS[cls] || cls };
      })
    ));

    citationInput.disabled = false;
    modeSelect.disabled = false;
    lineSelect.disabled = false;
    langSelect.disabled = false;
    lookupSubmit.disabled = false;

    structurePanel.hidden = false;
    actsPanel.hidden = false;
    bodiesPanel.hidden = false;
    extentPanel.hidden = false;
    extentView.textContent = spine.extent || '';

    renderScopeSummary();
    renderTimeline();
    renderBodies();

    // Load canon index immediately in background so division labels & scope tallies are ready
    loadIndex().then(function () {
      renderBodies();
    }).catch(function () {});

    // Wire events
    lookupForm.addEventListener('submit', function (ev) {
      ev.preventDefault();
      runLookup(citationInput.value, { push: true });
    });

    lineSelect.addEventListener('change', function () {
      renderScopeSummary();
      renderTimeline();
      if (structureLoaded) renderStructure();
      if (citationInput.value.trim()) {
        runLookup(citationInput.value, { push: true });
      } else {
        syncHash({ canon: '', unit: '', q: '', line: lineSelect.value }, false);
      }
    });

    langSelect.addEventListener('change', function () {
      if (currentUnitId) {
        openUnitById(currentUnitId, { replace: true, focus: false });
      } else if (citationInput.value.trim()) {
        runLookup(citationInput.value, { replace: true });
      } else {
        syncHash({ canon: '', unit: '', q: '' }, true);
      }
    });

    structureButton.addEventListener('click', function () {
      structureButton.disabled = true;
      loadIndex().then(function () {
        renderStructure();
      }).catch(function (err) {
        structureButton.disabled = false;
        announce('Could not load structure: ' + (err.message || err));
      });
    });

    let structTimer = null;
    structureFilter.addEventListener('input', function () {
      window.clearTimeout(structTimer);
      structTimer = window.setTimeout(renderStructure, 120);
    });

    actClassFilter.addEventListener('change', renderTimeline);
    let actTimer = null;
    actSearchInput.addEventListener('input', function () {
      window.clearTimeout(actTimer);
      actTimer = window.setTimeout(renderTimeline, 120);
    });

    printCtl = T.bindPrint({
      root: canonMain,
      host: headerHost,
      label: 'Print selection',
      identity: function () { return currentViewTitle; },
      prepare: function () { return Promise.resolve(true); }
    });

    T.onHashChange(function (params) {
      applyHash(params);
    });

    await applyHash(T.readHash());
  }

  start();
}());
