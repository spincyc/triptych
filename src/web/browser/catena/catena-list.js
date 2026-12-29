/* The commentary column: who wrote on these verses, one line for each passage,
 * the passage opening in place. Groups are drawn short and grow when asked;
 * passing mentions, introductions and everything not readable here wait closed. */

'use strict';

(function () {
  const T = window.Triptych;
  const M = window.CatenaModel;
  const P = window.CatenaPassages;
  const FIRST_ROWS = 60;

  function button(label, className, act) {
    const node = T.el('button', className, label);
    node.type = 'button';
    node.addEventListener('click', act);
    return node;
  }

  /** The name carries the weight; what is said about it ("under whose name…") does not. */
  function authorName(said) {
    const cut = said.search(/, | \(/);
    const node = T.el('span', 'work-writer');
    node.appendChild(T.el('span', 'work-author', cut < 0 ? said : said.slice(0, cut)));
    if (cut >= 0) node.appendChild(document.createTextNode(said.slice(cut)));
    return node;
  }

  /** Author and title are separate words to a reader who hears or copies them. */
  function writer(node, author, title) {
    node.appendChild(authorName(author));
    if (title) { node.appendChild(document.createTextNode(' ')); node.appendChild(T.el('i', 'work-title', title)); }
  }

  const UNDATED_NOTE = 'No year of writing is established for these. They follow in order of author; their place claims no year.';

  window.CatenaList = function (page) {
    const list = { shown: 0, heading: null };
    let rows = new Map(), order = [], stepping = [], column = null, chooser = null;

    /** A choice made inside the column redraws it: focus goes to the same control, or to the heading. */
    function choose(change, fromChooser) {
      page.go(change);
      const node = (fromChooser && chooser) || list.heading;
      if (node) node.focus({ preventScroll: true });
    }

    /* ------------------------------------------------------ one passage */

    function rowFor(passage, group) {
      const known = rows.get(passage);
      if (known) return known;
      const chapter = page.state.chapter;
      const node = T.el('li', 'passage-row');
      const head = T.el('div', 'passage-head');
      const toggle = button(null, 'passage-toggle', () => (row.open ? list.close(passage) : list.open(passage)));
      toggle.setAttribute('aria-expanded', 'false');
      const places = P.herePlaces(passage, chapter);
      const place = T.el('span', 'passage-place', places[0]);
      if (places.length > 1) place.appendChild(T.el('span', 'passage-more', ' +' + (places.length - 1)));
      toggle.appendChild(place);
      const line = T.el('span', 'passage-line');
      if (group.kind === 'verse') {
        const who = T.el('span', 'passage-who');
        writer(who, passage.author, passage.work);
        who.appendChild(document.createTextNode(' '));
        who.appendChild(T.el('span', 'passage-year', passage.dateText || 'undated'));
        line.appendChild(who);
      }
      const opening = T.el('span', passage.opening ? 'passage-opening' : 'passage-opening passage-locator',
        passage.opening ? P.opening(passage.opening) : passage.locator);
      if (passage.opening && passage.openingLanguage) opening.lang = passage.openingLanguage;
      line.appendChild(opening);
      const facts = P.languages(passage).join(', ');
      if (group.kind === 'verse' || facts !== group.facts) line.appendChild(T.el('span', 'passage-facts', facts));
      toggle.appendChild(line);
      head.appendChild(toggle);
      node.appendChild(head);
      const row = { passage, node, head, toggle, line, open: false, view: null, running: null,
        named: group.kind === 'work' && passage === group.passages[0] };
      rows.set(passage, row);
      return row;
    }

    function nextOf(passage) {
      const at = order.indexOf(passage);
      return at < 0 ? null : order[at + 1] || null;
    }

    /** Open a passage where it stands. Settles when its first words are there. */
    list.open = function (passage, { quiet } = {}) {
      const row = reveal(passage);
      if (!row) return Promise.resolve(false);
      if (row.open) { if (!quiet) page.opened(passage); return row.view.ready; }
      row.open = true;
      row.node.classList.add('is-open');
      row.toggle.setAttribute('aria-expanded', 'true');
      row.running = T.el('span', row.named ? 'passage-running repeats' : 'passage-running');
      writer(row.running, passage.author, passage.work);
      row.toggle.appendChild(row.running);
      row.toggle.appendChild(row.shut = T.el('span', 'passage-shut', 'Close'));
      row.view = window.CatenaPassage(page, passage, { next: nextOf(passage), close: () => list.close(passage) });
      row.toggle.setAttribute('aria-controls', row.view.id);
      row.node.appendChild(row.view.node);
      page.opened(passage, quiet);
      return row.view.ready;
    };

    /** Close it, and put the reader back at its line rather than below it. Closed quietly, it is the caller who settles the page. */
    list.close = function (passage, { quiet } = {}) {
      const row = rows.get(passage);
      if (!row || !row.open) return;
      const above = !quiet && row.node.getBoundingClientRect().top < page.barHeight();
      row.open = false;
      row.node.classList.remove('is-open');
      row.toggle.setAttribute('aria-expanded', 'false');
      row.toggle.removeAttribute('aria-controls');
      row.toggle.removeChild(row.running);
      row.toggle.removeChild(row.shut);
      row.node.removeChild(row.view.node);
      row.view = null;
      if (quiet) return;
      page.closed();
      if (above) page.scrollTo(row.node);
      row.toggle.focus({ preventScroll: true });
    };

    list.focus = function (passage) {
      const row = rows.get(passage);
      if (!row) return;
      page.scrollTo(row.node);
      row.toggle.focus({ preventScroll: true });
    };

    /** The passage at this height of the screen. Groups first: one out of sight is not laid out to be measured. */
    list.at = function (edge) {
      for (const section of tiers) {
        for (const { node, group } of section.groups) {
          if (node.getBoundingClientRect().bottom <= edge) continue;
          for (const passage of group.passages.filter((one) => rows.has(one))) {
            const box = rows.get(passage).node.getBoundingClientRect();
            if (box.bottom > edge) return { id: passage.id, from: box.top };
          }
        }
      }
      return null;
    };

    /** The line of a passage, drawn if it was not. */
    list.line = function (id) {
      const passage = list.find(id), row = passage && reveal(passage);
      return row ? row.node : null;
    };

    list.openRows = () => Array.from(rows.values()).filter((row) => row.open);

    /** Draw whatever is needed for this passage to have a line, and return it. */
    function reveal(passage) {
      for (const section of tiers) {
        if (!section.tier.passages.includes(passage)) continue;
        section.show(true);
        for (const drawn of section.groups) {
          if (drawn.group.passages.includes(passage)) { drawn.upTo(passage); return rows.get(passage); }
        }
      }
      return null;
    }

    /* ------------------------------------------------------ one group */

    function drawGroup(group, cap, level) {
      const facts = new Set(group.passages.map((one) => P.languages(one).join(', ')));
      group.facts = facts.size === 1 ? Array.from(facts)[0] : '';
      const node = T.el('section', 'writing');
      const year = T.el('p', 'work-year', group.dateText || '');
      node.appendChild(year);
      const head = T.el('h' + level, 'work-head');
      if (group.kind === 'verse') head.appendChild(T.el('span', 'work-author', group.label));
      else writer(head, group.author || 'Author not named', group.work);
      node.appendChild(head);
      const aside = T.el('p', 'work-facts');
      aside.appendChild(T.el('span', 'work-count', P.many(group.passages.length, 'passage')));
      if (group.kind !== 'verse' && group.facts) for (const one of P.languages(group.passages[0])) aside.appendChild(T.el('span', 'work-languages', one));
      if (group.published) aside.appendChild(T.el('span', 'work-printed', group.published));
      node.appendChild(aside);
      const items = T.el('ol', 'passages');
      items.setAttribute('role', 'list');
      node.appendChild(items);
      let drawn = 0, more = null;
      const draw = (to) => {
        for (; drawn < Math.min(to, group.passages.length); drawn += 1) items.appendChild(rowFor(group.passages[drawn], group).node);
        const left = group.passages.length - drawn;
        if (more && !left) { node.removeChild(more); more = null; }
        if (more) more.textContent = 'Show ' + left.toLocaleString('en') + ' more';
      };
      if (group.passages.length > cap) {
        more = button('', 'text-button work-more', () => {
          const first = drawn;
          draw(Infinity);
          rowFor(group.passages[first], group).toggle.focus({ preventScroll: true });
        });
        node.appendChild(more);
      }
      draw(cap);
      return { group, node, all: () => draw(Infinity),
        upTo: (passage) => { const at = group.passages.indexOf(passage); if (at >= drawn) draw(at + 1); } };
    }

    /* ------------------------------------------------------- the tiers */

    let tiers = [];

    function tierName(id) {
      if (id === 'passing') return 'Mentioned in passing';
      if (id === 'bookwide') return 'On the whole book';
      return page.state.verses ? (/-/.test(page.state.verses) ? 'On these verses' : 'On this verse') : 'On this chapter';
    }

    const TIER_NOTE = {
      passing: 'From works on another subject that quote or touch these verses.',
      bookwide: 'Introductions, and passages that take in the book or a long run of chapters.'
    };

    function drawTier(tier, first, alone) {
      const node = T.el('section', 'tier tier-' + tier.id);
      const head = T.el('h3', 'tier-head' + (alone && tier.id === 'direct' ? ' visually-hidden' : ''));
      const body = T.el('div', 'tier-body');
      const count = P.many(tier.passages.length, 'passage') + ' in ' + P.many(tier.works, 'work');
      const section = { tier, node, groups: [], show };
      let built = false, toggle = null;

      function build() {
        built = true;
        if (TIER_NOTE[tier.id]) body.appendChild(T.el('p', 'tier-note', TIER_NOTE[tier.id]));
        const cap = P.firstRows(tier.groups, FIRST_ROWS);
        let undated = false;
        for (const group of tier.groups) {
          if (group.undated && !undated) {
            undated = true;
            body.appendChild(T.el('h4', 'undated-head', 'Year of writing not established'));
            body.appendChild(T.el('p', 'tier-note', UNDATED_NOTE));
          }
          const drawn = drawGroup(group, cap, group.undated ? 5 : 4);
          section.groups.push(drawn);
          body.appendChild(drawn.node);
        }
      }

      function show(open) {
        if (open && !built) build();
        body.hidden = !open;
        if (toggle) toggle.setAttribute('aria-expanded', String(open));
      }

      if (first) {
        head.appendChild(T.el('span', 'tier-name', tierName(tier.id)));
        head.appendChild(T.el('span', 'tier-count', count));
      } else {
        toggle = button(null, 'tier-toggle', () => show(body.hidden));
        toggle.appendChild(T.el('span', 'tier-name', tierName(tier.id)));
        toggle.appendChild(T.el('span', 'tier-count', count));
        head.appendChild(toggle);
      }
      node.appendChild(head);
      node.appendChild(body);
      show(first);
      return section;
    }

    /* ----------------------------------------- what cannot be read here */

    function shut(id, label, count, fill, stands) {
      const section = T.el('section', 'tier tier-' + id);
      section.setAttribute('data-state', id);
      const head = T.el('h3', 'tier-head');
      const body = T.el('div', 'tier-body');
      body.hidden = true;
      const toggle = button(null, 'tier-toggle', () => {
        if (!body.firstChild) fill(body);
        body.hidden = !body.hidden;
        toggle.setAttribute('aria-expanded', String(!body.hidden));
      });
      toggle.setAttribute('aria-expanded', 'false');
      toggle.appendChild(T.el('span', 'tier-name', label));
      toggle.appendChild(T.el('span', 'tier-count', String(count)));
      head.appendChild(toggle);
      section.appendChild(head);
      section.appendChild(body);
      column.appendChild(section);
      if (stands) toggle.click();
    }

    function entries(body, rows, write) {
      const items = T.el('ul', 'plain-entries');
      for (const row of rows) { const item = T.el('li'); write(item, row); items.appendChild(item); }
      body.appendChild(items);
    }

    function named(item, who, what) {
      if (who) item.appendChild(T.el('span', 'work-author', who));
      if (who && what) item.appendChild(document.createTextNode(', '));
      if (what) item.appendChild(T.el('i', 'work-title', what));
    }

    function drawOthers(file) {
      const asked = M.parseVoiceKey(page.state.voice);
      const language = asked && (asked.voice === M.TRANSLATION ? asked.language : asked.voice === 'english' ? 'en' : '');
      if (language) {
        const absences = M.absenceRows(page.store.index, file, language);
        const unread = absences.length ? '' : M.absencesUnread(page.store.index);
        if (unread) column.appendChild(T.el('p', 'column-note', unread));
        if (absences.length) {
          const name = P.languageName(language);
          shut('absence', 'Works here with no ' + name + ' to show', absences.length, (body) => {
            body.appendChild(T.el('p', 'tier-note', M.absenceSummary(absences, name) + '.'));
            entries(body, absences, (item, row) => {
              named(item, row.author, row.work);
              for (const said of [row.reason, row.offer]) if (said) item.appendChild(T.el('p', 'entry-reason', said));
            });
            // With nothing to read in this language, why not is the answer.
          }, !list.shown);
        }
      }
      const blocked = M.chapterBlocked(file);
      if (blocked.length) {
        shut('blocked', 'We have these, but cannot show them yet', blocked.length, (body) =>
          entries(body, blocked, (item, row) => {
            named(item, row.named, '');
            if (row.why) item.appendChild(T.el('p', 'entry-reason', row.why));
          }));
      }
      const leads = M.chapterLeads(file);
      if (leads.length) {
        shut('lead', 'Believed to comment here; not checked', leads.length, (body) => {
          body.appendChild(T.el('p', 'tier-note', 'These come from a list of works to look for. Nothing here vouches for them, ' +
            'and the list has not been checked against the commentary above, so some may be there already.'));
          entries(body, leads, (item, row) => {
            named(item, row.who, row.title);
            if (row.when) item.appendChild(document.createTextNode(' '));
            if (row.when) item.appendChild(T.el('span', 'passage-year', row.when));
          });
        });
      }
    }

    /* ------------------------------------------------------- the column */

    function heading(chosen, works) {
      const book = page.store.book(page.state.book);
      const head = T.el('header', 'commentary-head');
      const title = T.el('h2', 'commentary-title', page.state.verses
        ? (/-/.test(page.state.verses) ? 'Verses ' : 'Verse ') + P.dashed(page.state.verses) : 'Commentary');
      title.setAttribute('tabindex', '-1');
      title.setAttribute('aria-label', 'Commentary on ' + P.placeName(book, page.state.chapter, page.state.verses));
      head.appendChild(title);
      list.heading = title;
      if (chosen.length) {
        head.appendChild(T.el('p', 'commentary-tally', P.many(works, 'work') + ' · ' + P.many(chosen.length, 'passage')));
      }
      if (page.state.verses) {
        const steps = T.el('div', 'verse-steps');
        const focus = M.parseVerses(page.state.verses);
        const go = (label, said, to) => {
          const node = button(label, 'icon-button', () => page.chooseVerse(String(to), to));
          node.setAttribute('aria-label', said);
          stepping.push([node, to]);
          steps.appendChild(node);
        };
        go('‹', 'Commentary on the verse before', focus.first - 1);
        go('›', 'Commentary on the verse after', focus.last + 1);
        list.bound();
        steps.appendChild(button('Whole chapter', 'text-button', () => page.wholeChapter()));
        head.appendChild(steps);
      }
      return head;
    }

    /** The last verse is known once Scripture has loaded. */
    list.bound = function () {
      for (const [node, to] of stepping) node.disabled = to < 1 || to > page.scripture.last;
    };

    function authorSelect(people) {
      const field = T.el('label', 'author-field');
      field.appendChild(T.el('span', 'field-label', 'Author'));
      const select = T.el('select');
      select.id = 'author-select';
      const items = [{ value: '', label: 'All authors (' + people.length + ')' }]
        .concat(people.map((one) => ({ value: one.person, label: one.name + ' (' + one.count + ')' })));
      if (page.state.only && !people.some((one) => one.person === page.state.only)) {
        items.push({ value: page.state.only, label: page.nameOf(page.state.only) + ' (none here)' });
      }
      T.fillSelect(select, items);
      select.value = page.state.only;
      select.addEventListener('change', () => choose({ only: select.value, at: '' }, true));
      chooser = select;
      field.appendChild(select);
      return field;
    }

    function empty(picked, all, kept) {
      const { verses, voice, only } = page.state;
      const where = P.placeName(page.store.book(page.state.book), page.state.chapter, verses);
      const box = T.el('div', 'nothing');
      const say = (said, label, change) => {
        box.appendChild(T.el('p', null, said));
        if (label) box.appendChild(button(label, 'text-button', () => choose(change)));
      };
      if (!all.length) {
        say(kept ? 'None of the commentary we have on ' + where + ' can be shown yet. What it is, and why, stands below.'
          : 'We have no commentary on ' + where + ' yet.');
      }
      else if (!picked.near.length) {
        say('No passage here is recorded on ' + where + '. The chapter has ' + P.many(all.length, 'passage') + '.', 'Show the whole chapter', { verses: '' });
      } else if (only && picked.spoken.length) {
        say('Nothing here by ' + page.nameOf(only) + ' on ' + where + '. Others wrote ' + P.many(picked.spoken.length, 'passage') + '.', 'Show all authors', { only: '' });
        page.elsewhere(only).then(({ name, places }) => {
          // The answer may come after the reader has gone to a chapter where this author is.
          if (!box.isConnected) return;
          if (name) {
            box.children[0].textContent = 'Nothing here by ' + name + ' on ' + where + '. Others wrote ' + P.many(picked.spoken.length, 'passage') + '.';
            const chosen = chooser && chooser.options[chooser.selectedIndex];
            if (chosen) chosen.textContent = name + ' (none here)';
          }
          if (!places.length) return;
          const line = T.el('p', 'elsewhere', 'The nearest chapters with ' + (name || 'this author') + ': ');
          places.forEach((one, n) => {
            const link = T.el('a', null, one.label);
            page.lead(link, { book: one.book, chapter: one.chapter, verses: '', at: '' });
            line.appendChild(document.createTextNode(n ? ', ' : ''));
            line.appendChild(link);
          });
          line.appendChild(document.createTextNode('.'));
          box.insertBefore(line, box.children[1]);
        }, () => {});
      } else {
        say('Nothing on ' + where + ' in this choice of language: ' + P.voiceName(voice) + '. In other languages there ' +
          (picked.near.length === 1 ? 'is ' : 'are ') + P.many(picked.near.length, 'passage') + '.', 'Show all languages', { voice: '' });
      }
      return box;
    }

    list.render = function (target, file) {
      column = target;
      rows = new Map(); order = []; tiers = []; stepping = []; chooser = null; list.shown = 0;
      T.clear(column);
      const book = page.store.book(page.state.book);
      const all = P.passagesOf(file, page.state.chapter, book.chapters);
      const picked = P.select(all, page.state);
      page.remember(all);
      const chosen = picked.chosen;
      list.all = all;
      list.shown = chosen.length;
      const arranged = P.arrange(chosen, page.state.order);
      const works = new Set(chosen.map((one) => one.workId || one.author + one.work)).size;
      const head = heading(chosen, works);
      column.appendChild(head);
      if (page.state.verses) column.appendChild(list.quote = T.el('blockquote', 'verse-quote'));
      else list.quote = null;
      const people = P.people(picked.spoken);
      if (people.length > 1 || page.state.only) head.appendChild(authorSelect(people));
      if (page.state.voice && picked.spoken.length && picked.spoken.length < picked.near.length) {
        const note = T.el('p', 'column-note', P.voiceName(page.state.voice) + ' only: ' +
          P.many(picked.near.length - picked.spoken.length, 'more passage') + ' in other languages. ');
        note.appendChild(button('Show all', 'link-button', () => choose({ voice: '' })));
        column.appendChild(note);
      }
      const nothing = chosen.length ? null : empty(picked, all, M.chapterBlocked(file).length);
      list.silence = nothing ? nothing.children[0].textContent : '';
      if (nothing) column.appendChild(nothing);
      arranged.forEach((tier, n) => {
        const section = drawTier(tier, n === 0, arranged.length === 1);
        tiers.push(section);
        column.appendChild(section.node);
        for (const group of tier.groups) order.push(...group.passages);
      });
      if (page.state.verses && all.length) {
        const others = M.chapterLeads(file).length + M.chapterBlocked(file).length;
        if (others) column.appendChild(T.el('p', 'column-note', 'What follows concerns the whole chapter, not these verses in particular.'));
      }
      drawOthers(file);
    };

    /** Every passage now listed, drawn and opened. */
    list.everything = function () {
      for (const section of tiers) { section.show(true); for (const group of section.groups) group.all(); }
      return order;
    };

    /** By any of its versions; one that serves several originals is found under the first. */
    list.find = (id) => order.find((one) => one.id === id || one.versions.some((v) => !v.partial && v.row.id === id)) ||
      order.find((one) => one.versions.some((v) => v.row.id === id)) || null;
    list.passages = () => order;
    return list;
  };
}());
