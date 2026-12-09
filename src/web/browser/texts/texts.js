/* Every document this project holds, listed from one generated file.
 *
 * The file is structure/documents/corpus.json, written by `document-library
 * structure`. This page reads it and nothing else. It does not walk the source
 * tree, it does not open a PDF, and it derives no fact the generator did not
 * already state — which is the point: the corpus is read once, by a tool a
 * check can run, and the browser only arranges what that tool wrote.
 *
 * What a choice selects, what a document is called, and what order the list
 * comes back in are in catalogue-model.js beside this file, which node can run
 * and `document-library check` does run. Everything here is markup.
 *
 * All output is built with createElement/textContent, never innerHTML.
 */
(function () {
  'use strict';

  const T = window.Triptych;
  const M = window.CatalogueModel;
  const CATALOGUE = 'structure/documents/corpus.json';
  /* The page sits one directory below the site root, and the PDFs, the web
     editions and the collection pages all hang off that root. */
  const SITE = '..';

  const SORTS = [
    { value: 'section', label: 'Section, then path' },
    { value: 'title', label: 'Title' },
    { value: 'revised', label: 'Last revised' },
    { value: 'pages', label: 'Extent' }
  ];

  const list = document.getElementById('reading');
  const detail = document.getElementById('detail');
  const tally = document.getElementById('tally');
  const authorSelect = document.getElementById('author-select');
  const editionSelect = document.getElementById('edition-select');
  const sectionSelect = document.getElementById('section-select');
  const kindSelect = document.getElementById('kind-select');
  const readingSelect = document.getElementById('reading-select');
  const sortSelect = document.getElementById('sort-select');
  const findInput = document.getElementById('find-input');
  const advisory = document.getElementById('advisory');

  let catalogue = null;
  let opened = null;
  let contributionsPromise = null;

  function loadContributions() {
    if (!contributionsPromise) {
      const path = (catalogue && catalogue.contributions_path) || 'structure/documents/contributions.json';
      contributionsPromise = T.loadJSON(path).then(function (doc) {
        return (doc && doc.contributions) || {};
      }).catch(function () {
        contributionsPromise = null;
        return null;
      });
    }
    return contributionsPromise;
  }

  /* ------------------------------------------------------------------------
   * Reading the record
   *
   * Every accessor below answers from the generated file or says it cannot.
   * None of them fills anything in.
   * --------------------------------------------------------------------- */

  function editionLabel(provider) {
    const known = (catalogue.providers || []).find((row) => row.id === provider);
    return known ? known.label : provider;
  }

  function extent(edition) {
    const pages = M.pagesOf(edition);
    return pages === null ? null : pages + (pages === 1 ? ' page' : ' pages');
  }

  function printLabel(issue) {
    if (issue.print_mode === 'native-pdf') return 'Generate PDF';
    if (issue.print_mode === 'browser') return 'Print / Generate PDF';
    return issue.print_mode === 'manual' ? 'Export instructions' : 'Print view';
  }

  /* A record's print link is a page action, drawn as the reader's Generate PDF
     is (site.css, "Page actions"); only an action that makes the print carries
     the accent and the page glyph. */
  function printClass(issue) {
    if (issue.print_mode === 'native-pdf') return 'print page-action page-action--pdf';
    if (issue.print_mode === 'browser') return 'print page-action page-action--print';
    return 'print page-action';
  }

  /* The target a listing opens for one edition or companion: web-readable
     works link their reader page; PDF-only works with native PDF support keep
     their `print=1` request so native-print.js generates the PDF in place;
     other print-only works strip `print=1` and link their print page. */
  function documentPage(issue) {
    const reader = M.readerTarget(issue);
    if (reader) return { href: reader, reader: true };
    const printed = M.printTarget(issue);
    if (!printed) return null;
    if (issue.print_mode === 'native-pdf') {
      return { href: printed, reader: false, nativePdf: true };
    }
    return { href: printed.replace(/([?&])print=1(&|$)/, function (match, lead, tail) {
      return tail ? lead : '';
    }), reader: false };
  }

  /* What a print-only listing link says: native PDF issues trigger in-place
     PDF generation directly, fixed-layout recipes link export instructions,
     and every other print-only edition links its print page. */
  function pageLabel(issue) {
    if (issue.print_mode === 'native-pdf') return 'Generate PDF';
    return issue.print_mode === 'manual' ? 'Export instructions' : 'Print edition';
  }

  function day(stamp) {
    return String(stamp || '').slice(0, 10);
  }

  function readState() {
    return {
      author: authorSelect.value || M.ANY,
      edition: editionSelect.value || M.ANY,
      section: sectionSelect.value || M.ANY,
      kind: kindSelect ? (kindSelect.value || M.ANY) : M.ANY,
      reading: readingSelect.value || M.ANY,
      sort: sortSelect.value || 'section',
      find: (findInput.value || '').trim().toLowerCase()
    };
  }

  /* ------------------------------------------------------------------------
   * Rendering
   * --------------------------------------------------------------------- */

  function link(className, href, text) {
    const node = T.el('a', className, text);
    node.href = href;
    return node;
  }

  function pill(text, className) {
    return T.el('span', 'pill' + (className ? ' ' + className : ''), text);
  }

  /* The one advisory mark on the card, beside the revision it qualifies.
   *
   * It says only what the record and the pipeline definition between them say,
   * and it appears only when they disagree. A document that records no origin
   * gets nothing here, because there is nothing to compare and a mark reading
   * "current" over an unknown origin would be the invented reassurance this
   * page exists to avoid. The claim is carried in the words, so it survives a
   * restyle, a stylesheet that never loads, and a copy-paste; `data-state`
   * carries it into the DOM as well, so it survives losing the text too. It
   * gates nothing: no check, no build and no release reads it. */
  function driftPill(edition) {
    const drift = M.driftOf(edition, catalogue.workflows || []);
    if (!drift) return null;
    /* Three things can be said and they are said in one place, in priority
       order, so a card never carries two of these at once. A version behind is
       the loudest; a version ahead of what the repository declares is the
       rarer case that string comparison used to report as "behind"; and a
       matching version whose workflow source has since been rewritten is the
       case that carrying only the version could not see at all. */
    let words = null;
    let state = null;
    if (drift.behind) {
      words = 'produced under ' + drift.workflow + ' v' + drift.recorded +
        ', now v' + drift.current;
      state = 'produced-under-an-earlier-workflow';
    } else if (drift.ahead) {
      words = 'produced under ' + drift.workflow + ' v' + drift.recorded +
        ', declared v' + drift.current;
      state = 'produced-under-a-later-workflow';
    } else if (drift.revised) {
      words = 'produced under ' + drift.workflow + ' v' + drift.recorded +
        ', guidance revised since';
      state = 'produced-under-revised-workflow-guidance';
    }
    if (words === null) return null;
    const node = pill(words);
    node.setAttribute('data-state', state);
    node.title =
      'Advisory only. The workflow that produced this document is not the ' +
      'workflow this repository declares today. It is not a statement that ' +
      'the document is wrong, and nothing in the project gates on it.';
    return node;
  }

  function editionRow(work, edition) {
    const row = T.el('div', 'edition');
    row.setAttribute('data-key', work.leaf + '|' + edition.provider);

    const head = T.el('p', 'edition-head');
    head.appendChild(T.el('span', 'edition-mark', editionLabel(edition.provider)));

    const name = M.nameOf(work, edition);
    const button = T.el('button', 'edition-title', name.text);
    button.type = 'button';
    button.setAttribute('aria-expanded', 'false');
    if (name.unrecorded) button.classList.add('unrecorded');
    button.addEventListener('click', function () {
      open(work, edition, button);
    });
    head.appendChild(button);
    row.appendChild(head);

    if (name.unrecorded) {
      row.appendChild(T.notice('this document states no title of its own — ' + name.reason));
    }

    if (edition.subject) row.appendChild(T.el('p', 'edition-subject', edition.subject));

    const meta = T.el('p', 'edition-meta');
    const measure = extent(edition);
    meta.appendChild(pill(measure || 'page extent unmeasured', measure ? '' : 'pill-absent'));
    if (edition.revised) meta.appendChild(pill('revised ' + day(edition.revised)));
    const drifted = driftPill(edition);
    if (drifted) meta.appendChild(drifted);
    for (const model of edition.models || []) meta.appendChild(pill(model, 'pill-model'));
    if (!(edition.models || []).length) {
      meta.appendChild(pill('authorship not stated', 'pill-absent'));
    }
    row.appendChild(meta);

    /* Web-readable works link their reader page, where Generate PDF lives in
       the reader toolbar. PDF-only works with native PDF support trigger
       in-place PDF generation directly via `print=1`; other print-only works
       link their print page. The full record below keeps all print links. */
    const where = T.el('p', 'edition-links');
    const page = documentPage(edition);
    if (page) {
      where.appendChild(link(page.reader ? 'read' : 'print', SITE + '/' + page.href,
        page.reader ? 'Read here' : pageLabel(edition)));
    } else {
      where.appendChild(T.el('span', 'absent', 'Print view unavailable'));
    }
    for (const issue of edition.also || []) {
      const companion = documentPage(issue);
      if (!companion) continue;
      const companionLabel = companion.reader
        ? T.titleCase(issue.kind)
        : (companion.nativePdf
          ? T.titleCase(issue.kind) + ' · PDF'
          : T.titleCase(issue.kind) + ' · ' + pageLabel(issue).toLowerCase());
      where.appendChild(link(companion.reader ? 'read' : 'print', SITE + '/' + companion.href,
        companionLabel));
    }
    row.appendChild(where);
    return row;
  }

  function workCard(row) {
    const card = T.el('article', 'work');
    const head = T.el('p', 'work-head');
    head.appendChild(T.el('span', 'work-section', row.work.section));
    if (row.work.category) head.appendChild(pill(row.work.category));
    head.appendChild(T.el('code', 'work-leaf', row.work.leaf));
    if (row.work.catalog_page) {
      head.appendChild(
        link('work-catalog', SITE + '/' + row.work.catalog_page, 'in the catalogue')
      );
    }
    card.appendChild(head);
    for (const edition of row.editions) card.appendChild(editionRow(row.work, edition));
    return card;
  }

  /* ------------------------------------------------------------------------
   * The record card: everything recorded about one document. Its classes are
   * `.record-*`, not `.detail-*`, because `shared/browser-core.css` owns
   * `.detail` for the panel the history and law pages draw; see `texts.css`.
   * --------------------------------------------------------------------- */

  function line(label, value) {
    const node = T.el('p', 'record-line');
    node.appendChild(T.el('span', 'record-label', label));
    node.appendChild(document.createTextNode(value));
    return node;
  }

  /* The production record in full, field by field, in the panel rather than on
   * the card: a digest and two commit ids are apparatus, and apparatus may be
   * deferred to a disclosure. What may not be deferred is the absence itself,
   * so a field the document could not recover prints the words saying so and
   * is never omitted, blanked, or filled with a plausible-looking value. */
  const PRODUCTION_FIELDS = [
    ['Workflow', 'workflow_id'],
    ['Workflow version', 'workflow_version'],
    ['Workflow digest', 'workflow_digest'],
    ['Run', 'run_id'],
    ['Seed commit', 'seed_commit'],
    ['Install commit', 'install_commit']
  ];

  function productionSection(edition) {
    /* A fragment and not a wrapper element: this section introduces no new
       class, so it cannot collide with a shared stylesheet's names. */
    const wrap = document.createDocumentFragment();
    const produced = edition.produced || {};
    const known = PRODUCTION_FIELDS.filter(function (pair) {
      return produced[pair[1]];
    });
    if (!known.length) {
      const none = line(
        'Production record',
        'nothing recorded, and no origin was invented for it'
      );
      none.setAttribute('data-state', 'not-recorded');
      wrap.appendChild(none);
      return wrap;
    }
    for (const pair of PRODUCTION_FIELDS) {
      const value = produced[pair[1]];
      const row = line(pair[0], value || 'not recorded');
      row.setAttribute('data-state', value ? 'recorded' : 'not-recorded');
      wrap.appendChild(row);
    }
    return wrap;
  }

  function open(work, edition, button) {
    const key = work.leaf + '|' + edition.provider;
    if (opened === key) {
      close();
      return;
    }
    opened = key;
    for (const other of document.querySelectorAll('.edition-title[aria-expanded="true"]')) {
      other.setAttribute('aria-expanded', 'false');
    }
    button.setAttribute('aria-expanded', 'true');

    T.clear(detail);
    detail.hidden = false;

    const name = M.nameOf(work, edition);
    const heading = T.el('h2', 'record-title', name.text);
    if (name.unrecorded) heading.classList.add('unrecorded');
    detail.appendChild(heading);
    detail.appendChild(
      T.el('p', 'record-sub', editionLabel(edition.provider) + ' edition of ' + work.leaf)
    );

    const dismiss = T.el('button', 'record-close', 'Close');
    dismiss.type = 'button';
    dismiss.addEventListener('click', close);
    detail.appendChild(dismiss);

    if (name.unrecorded) {
      detail.appendChild(T.notice(name.reason));
    } else {
      detail.appendChild(line('Title declared in', edition.title_source || 'not recorded'));
      if (edition.title_template) {
        detail.appendChild(line('Composed as', edition.title_template));
      }
    }
    if (edition.subject) detail.appendChild(line('Subject', edition.subject));

    const measure = extent(edition);
    detail.appendChild(line('Extent', measure || 'page extent unmeasured'));
    detail.appendChild(line('Last revised', edition.revised || 'not recorded'));
    detail.appendChild(line('Section', work.section));
    if (work.category) detail.appendChild(line('Type', work.category));
    if (work.catalog) detail.appendChild(line('Catalogued in', work.catalog));

    detail.appendChild(T.el('h3', 'record-heading', 'What produced it'));
    detail.appendChild(productionSection(edition));

    detail.appendChild(T.el('h3', 'record-heading', 'In the browser'));
    if (M.readerTarget(edition)) {
      detail.appendChild(
        line('Rendered', 'eligible, reviewed ' + day(edition.reviewed))
      );
    } else {
      detail.appendChild(
        line('Not rendered', edition.eligibility + ', reviewed ' + day(edition.reviewed))
      );
      if (edition.basis) {
        detail.appendChild(line(edition.basis, edition.rationale || ''));
      }
      if ((edition.blocking_constructs || []).length) {
        detail.appendChild(
          line('Blocked by', (edition.blocking_constructs || []).join(', '))
        );
      }
    }

    detail.appendChild(T.el('h3', 'record-heading', 'Issues'));
    detail.appendChild(issueLine('full', edition.pages, M.printTarget(edition), null,
      edition.status, edition.authorization, null, edition));
    for (const issue of edition.also || []) {
      detail.appendChild(issueLine(
        issue.kind,
        issue.pages,
        M.printTarget(issue),
        null,
        'status' in issue ? issue.status : edition.status,
        'authorization' in issue ? issue.authorization : edition.authorization,
        issue.title || null,
        issue
      ));
    }

    detail.appendChild(T.el('h3', 'record-heading', 'Authorship'));
    function renderContributions(host, entries) {
      if (entries && entries.length) {
        for (const contribution of entries) {
          const block = T.el('div', 'contribution');
          block.appendChild(T.el('p', 'contribution-model', contribution.model));
          block.appendChild(line('Configuration', contribution.qualifiers));
          block.appendChild(line('Agent and runtime', contribution.runtime));
          host.appendChild(block);
        }
      } else {
        host.appendChild(T.notice('this document records no contribution at all.'));
      }
    }
    if (edition.inherits) {
      detail.appendChild(
        line('Inherited from', edition.inherits)
      );
      detail.appendChild(T.notice(
        'this document is set from that one’s sources and records a pointer to ' +
        'its ledger rather than a copy of it. The models listed for it are that ' +
        'document’s; open that document for the roles they took.'
      ));
    } else if (Array.isArray(edition.contributions)) {
      renderContributions(detail, edition.contributions);
    } else if (edition.contributions_count === 0) {
      renderContributions(detail, []);
    } else {
      const authHost = T.el('div', 'contribution-host');
      authHost.appendChild(T.el('p', 'record-line', 'Loading authorship ledger…'));
      detail.appendChild(authHost);
      const contribKey = edition.provider + '/' + work.leaf;
      loadContributions().then(function (map) {
        if (opened !== key) return;
        T.clear(authHost);
        if (!map) {
          authHost.appendChild(T.notice('the authorship ledger could not be loaded.'));
          return;
        }
        renderContributions(authHost, map[contribKey] || []);
      });
    }

    detail.scrollIntoView({ block: 'nearest' });
    T.statusLine('Showing the full record of ' + name.text + '.');
  }

  function issueLine(kind, pages, printTarget, absent, status, authorization, title, issue) {
    const node = T.el('p', 'record-line');
    node.appendChild(T.el('span', 'record-label', T.titleCase(kind)));
    const measured = typeof pages === 'number' ? pages + 'pp' : 'page extent unmeasured';
    node.appendChild(document.createTextNode(
      measured + ' · ' + (status || 'no release status') +
      ' · ' + (authorization || 'no authorization recorded')
    ));
    if (title) {
      node.appendChild(T.el('span', 'record-aside', 'titled ' + title));
    }
    if (printTarget) {
      node.appendChild(document.createTextNode(' '));
      node.appendChild(link(printClass(issue), SITE + '/' + printTarget, printLabel(issue)));
    } else if (absent) {
      node.appendChild(T.el('span', 'absent', absent));
    } else {
      node.appendChild(T.el('span', 'absent', 'Print view unavailable'));
    }
    return node;
  }

  function close() {
    opened = null;
    detail.hidden = true;
    T.clear(detail);
    for (const other of document.querySelectorAll('.edition-title[aria-expanded="true"]')) {
      other.setAttribute('aria-expanded', 'false');
    }
  }

  /* ------------------------------------------------------------------------
   * The pass
   * --------------------------------------------------------------------- */

  function render(options) {
    const replace = Boolean(options && options.replace);
    const state = readState();
    const rows = M.order(M.narrow(catalogue.works, state), state.sort);
    const counted = M.tally(rows);

    close();
    T.clear(list);
    if (!rows.length) {
      list.appendChild(T.el('p', 'placeholder',
        'Nothing in the corpus matches those choices. Widen one of them.'));
    } else if (typeof document.createDocumentFragment === 'function') {
      const fragment = document.createDocumentFragment();
      for (const row of rows) fragment.appendChild(workCard(row));
      list.appendChild(fragment);
    } else {
      for (const row of rows) list.appendChild(workCard(row));
    }
    list.setAttribute('aria-busy', 'false');

    // "of 178" appears only while the list is narrowed. Printing it against the
    // unnarrowed corpus would restate a total the next line already gives.
    const whole = (catalogue.counted || {}).documents || 0;
    const unmeasured = rows.some((row) => row.editions.some((one) => M.pagesOf(one) === null));
    const summary =
      count(counted.works, 'work') + ' · ' + count(counted.documents, 'document') +
      (counted.pages ? ' · ' + count(counted.pages, 'page') : '') +
      (unmeasured ? ' · page extents unmeasured' : '') +
      (counted.documents === whole ? '' : ' of ' + whole);
    tally.textContent = summary +
      (counted.unrecorded ? ' · ' + count(counted.unrecorded, 'title') + ' unrecorded' : '');
    T.statusLine(summary + '.');

    const pairs = [
      ['author', state.author],
      ['edition', state.edition],
      ['section', state.section],
      ['kind', state.kind],
      ['reading', state.reading],
      ['sort', state.sort === 'section' ? '' : state.sort],
      ['find', state.find]
    ];
    // The shared writer declines to write an empty pair list, which is right
    // for a page that has never put anything in the address and wrong for one
    // whose reader has just cleared their LAST filter: the fragment naming
    // that filter stayed behind, so the address went on citing a narrowing
    // that was no longer in effect and a reload put it back. An unnarrowed
    // corpus is a state like any other, and the address has to be able to
    // reach it.
    if (pairs.some(function (pair) { return pair[1]; })) {
      if (replace) T.replaceHash(pairs);
      else T.writeHash(pairs);
    } else clearHash();
  }

  /* No choice is in effect, so the address carries no fragment.
   *
   * `replaceState` rather than assigning an empty hash: assigning leaves a
   * bare "#" in the address and fires a hashchange this page would answer by
   * restoring and re-rendering itself. A page opened straight off disk may
   * refuse the rewrite, and there the bare "#" is still the better of the two
   * — what must not survive is a fragment naming a filter nobody has set. */
  function clearHash() {
    if (!window.location.hash) return;
    try {
      window.history.replaceState(
        null, '', window.location.pathname + window.location.search);
    } catch (error) {
      window.location.hash = '';
    }
  }

  function count(number, noun) {
    return number.toLocaleString('en') + ' ' + noun + (number === 1 ? '' : 's');
  }

  /* ------------------------------------------------------------------------
   * Start
   * --------------------------------------------------------------------- */

  function fill() {
    const models = catalogue.models || [];
    T.fillSelect(authorSelect, [{ value: M.ANY, label: 'Any author' }].concat(
      models.map(function (model) {
        return { value: model.id, label: model.id + ' (' + model.documents + ')' };
      })
    ));
    T.fillSelect(editionSelect, [{ value: M.ANY, label: 'All editions' }].concat(
      (catalogue.providers || []).map(function (provider) {
        return { value: provider.id, label: provider.label + ' (' + provider.documents + ')' };
      })
    ));
    T.fillSelect(sectionSelect, [{ value: M.ANY, label: 'Every section' }].concat(
      (catalogue.sections || []).map(function (section) {
        return {
          value: section.id,
          label: T.titleCase(section.id) + ' (' + section.works + ')'
        };
      })
    ));
    if (kindSelect) {
      T.fillSelect(kindSelect, [{ value: M.ANY, label: 'All types' }].concat(
        (catalogue.categories || []).map(function (category) {
          return {
            value: category.id,
            label: category.label + ' (' + category.works + ')'
          };
        })
      ));
    }
    T.fillSelect(readingSelect, [
      { value: M.ANY, label: 'However held' },
      { value: M.READABLE, label: 'Readable here' },
      { value: M.DOWNLOAD, label: 'No reader edition' }
    ]);
    T.fillSelect(sortSelect, SORTS);
  }

  /* A hash value no option carries is not a state this page can be in.
   *
   * Assigned straight, the select fell to selectedIndex -1 and read BLANK,
   * while `readState` saw the same empty value and narrowed by nothing — so
   * the list came back unnarrowed under a control that named neither the
   * choice asked for nor the one in force. The control is put where the page
   * actually is, which is the first option, and `render` then writes the
   * address back to match. */
  function choose(select, value) {
    if (!value) {
      select.selectedIndex = 0;
      return;
    }
    select.value = value;
    if (select.selectedIndex < 0) select.selectedIndex = 0;
  }

  function restore() {
    const hash = T.readHash();
    choose(authorSelect, hash.get('author'));
    choose(editionSelect, hash.get('edition'));
    choose(sectionSelect, hash.get('section'));
    if (kindSelect) choose(kindSelect, hash.get('kind'));
    choose(readingSelect, hash.get('reading'));
    choose(sortSelect, hash.get('sort') || 'section');
    findInput.value = hash.get('find') || '';
  }

  async function start() {
    const selects = [authorSelect, editionSelect, sectionSelect, kindSelect, readingSelect, sortSelect].filter(Boolean);
    T.setInlineNotice(
      'No data root could be reached, so this page has nothing to list. Serve ' +
        'the pages over HTTP with the data at "' + T.dataRoot + '".'
    );
    try {
      catalogue = await T.loadJSON(CATALOGUE);
    } catch (error) {
      T.doneBootstrapping();
      for (const control of selects) {
        T.fillSelect(control, [{ value: '', label: 'Unavailable — the catalogue could not be read' }]);
        control.disabled = true;
      }
      findInput.placeholder = 'The catalogue could not be read';
      T.fail('The catalogue could not be loaded: ' + (error.message || error));
      return;
    }
    T.doneBootstrapping();

    fill();
    restore();
    for (const control of selects) {
      control.disabled = false;
      control.addEventListener('change', render);
    }
    findInput.disabled = false;
    let findPending = null;
    findInput.addEventListener('input', function () {
      window.clearTimeout(findPending);
      findPending = window.setTimeout(function () {
        render({ replace: true });
      }, 120);
    });
    T.onHashChange(function () {
      window.clearTimeout(findPending);
      restore();
      render();
    });

    // The file says what it is; the page prints that rather than its own copy.
    if (catalogue.advisory) advisory.textContent = catalogue.advisory;
    render();
  }

  start();
}());
