/* One open passage: whose words, in which language, the words, and after them
 * everything that supports them: other places, notes, source and licence. */

'use strict';

(function () {
  const T = window.Triptych;
  const M = window.CatenaModel;
  const P = window.CatenaPassages;
  const textNode = (said) => document.createTextNode(said);
  let serial = 0;

  function button(label, className, act) {
    const node = T.el('button', className, label);
    node.type = 'button';
    node.addEventListener('click', act);
    return node;
  }

  function fold(label, className) {
    const node = T.el('details', className);
    node.appendChild(T.el('summary', null, label));
    return node;
  }

  /* ---------------------------------------------------------- the words */

  function appendInline(parent, raw, spans) {
    let at = 0;
    for (const [from, to, tag, className] of spans) {
      if (from < at) continue;
      if (from > at) parent.appendChild(textNode(raw.slice(at, from)));
      parent.appendChild(T.el(tag, className, raw.slice(from, to)));
      at = to;
    }
    if (at < raw.length) parent.appendChild(textNode(raw.slice(at)));
  }

  /** Set the text in paragraphs, or as it stands when its structure does not account for every word. */
  function renderBlocks(container, content, raw, range) {
    const parts = [];
    let cursor = 0;
    for (const block of M.textBlocks(content, range)) {
      const at = raw.indexOf(block.text, cursor);
      if (at < 0 || /\S/.test(raw.slice(cursor, at))) { parts.length = 0; break; }
      parts.push({ gap: raw.slice(cursor, at), block });
      cursor = at + block.text.length;
    }
    const tail = raw.slice(cursor);
    if (!parts.length || /\S/.test(tail)) { container.textContent = raw; return; }
    T.clear(container);
    for (const { gap, block } of parts) {
      if (gap) container.appendChild(textNode(gap));
      const node = T.el(block.kind === 'lemma' ? 'blockquote' : 'p', block.kind === 'lemma' ? 'fragment-lemma' : 'fragment-para');
      const spans = block.notes.map(([from, to]) => [from, to, 'span', 'ed-note']);
      if (block.speaker) spans.push([block.speaker[0], block.speaker[1], 'strong', 'speaker-name']);
      if (block.transition) spans.push([block.transition[0], block.transition[1], 'em', 'lemma-transition']);
      spans.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
      appendInline(node, block.text, spans);
      container.appendChild(node);
    }
    if (tail) container.appendChild(textNode(tail));
  }

  const REFUSED = 'The words of this passage cannot be shown: its record gives no usable place to find them.';
  const NO_WORDS = 'No text of this passage is recorded, so nothing of it can be shown.';
  const UNREADABLE = 'The words of this passage could not be read.';

  /* ------------------------------------------------- one version's text */

  function versionText(page, passage, version, alone, stands) {
    const row = version.row;
    const box = T.el('div', 'version');
    const head = T.el('p', 'version-credit', P.credit(row));
    if (version.partial) head.appendChild(textNode('. This covers part of the passage only: ' + P.herePlaces({ extents: [row.extent] }, page.state.chapter)[0]));
    if (row.quality_note) head.appendChild(T.el('span', 'version-note', ' ' + row.quality_note));
    box.appendChild(head);
    const text = T.el('div', 'fragment-text is-waiting', 'Loading…');
    box.appendChild(text);
    const one = { row, box, text, notes: [], licence: row.acknowledgement || '', broken: row.acknowledgement_broken, ready: false };

    function licence() {
      // Terms a reader must keep are named above the words they cover.
      const name = P.licenceName(one.licence) || 'Licence terms';
      if (one.licence && !/CC0|public domain/i.test(one.licence)) {
        const note = head.querySelector('.version-note');
        head.insertBefore(textNode(' · '), note);
        head.insertBefore(button(name, 'link-button version-licence', () => page.passageSource(box)), note);
      }
    }

    one.load = function () {
      if (one.pending) return one.pending;
      if (row.text_refused) {
        text.className = 'fragment-text missing';
        text.textContent = REFUSED;
        return (one.pending = Promise.resolve(false));
      }
      const write = (completed, said, draw) => {
        try { draw(); } catch (problem) { return false; }
        const whole = text.textContent === said;
        if (whole) M.bodyApplied(row, completed, true);
        return whole;
      };
      one.pending = page.store.text(row).then((completed) => {
        // A late answer writes nothing into a passage that has left the page.
        if (!stands() || !M.bodyAsked(row, completed)) return false;
        const body = completed.content, say = M.bodySaying(body);
        if (say.missing) {
          text.className = 'fragment-text missing';
          const why = body === M.NO_TEXT ? NO_WORDS : UNREADABLE;
          write(completed, why, () => { text.textContent = why; });
          return false;
        }
        text.className = 'fragment-text';
        // Only the author's words are in the author's language; what this page says in their place is not.
        if (row.language) text.lang = row.language;
        one.ready = write(completed, say.said, () => renderBlocks(text, body, say.said));
        one.licence = one.licence || body.acknowledgement;
        one.broken = !one.licence && (one.broken || body.acknowledgement_broken);
        licence();
        excerpts(body);
        if (body.basis) one.notes.push('Verses: ' + body.basis);
        for (const link of row.english_versions) {
          const ground = M.versionBasis(body, link.passage_id);
          if (ground) one.notes.push('Translation: ' + ground);
        }
        if (row.composition_date_basis || body.date_basis) one.notes.push('Date: ' + (row.composition_date_basis || body.date_basis));
        return one.ready;
      }, () => {
        one.pending = null;
        text.className = 'fragment-text missing';
        text.textContent = 'The words of this passage did not load. ';
        text.appendChild(button('Try again', 'link-button', () => {
          text.className = 'fragment-text is-waiting';
          text.textContent = 'Loading…';
          one.load().then(alone);
        }));
        return false;
      });
      return one.pending;
    };

    // Reviewed sections on the chosen verses come first; the whole passage stays beneath.
    function excerpts(body) {
      const found = M.matchingSnippets(body, row.extent.token, page.state.chapter, page.state.verses);
      if (!found.length) return;
      const nearest = T.el('div', 'fragment-snippets');
      for (const snippet of found) {
        nearest.appendChild(T.el('p', 'version-credit', 'On ' + P.place(snippet.extent) + ' · ' + snippet.locator));
        const words = T.el('div', 'fragment-text snippet-text');
        if (row.language) words.lang = row.language;
        renderBlocks(words, body, snippet.text, snippet);
        nearest.appendChild(words);
        one.notes.push('Section on ' + P.place(snippet.extent) + ': ' + snippet.basis);
      }
      const context = fold('The whole passage, ' + P.place(row.extent), 'fragment-context');
      box.insertBefore(nearest, text);
      box.insertBefore(context, text);
      context.appendChild(text);
    }
    return one;
  }

  /* ----------------------------------------------------- what follows it */

  function links(page, passage) {
    const places = P.otherPlaces(passage, page.state.chapter, page.store.canon.books);
    if (!places.length) return null;
    const node = fold('Other places (' + places.length + ')', 'passage-places');
    const list = T.el('ul');
    for (const one of places) {
      const item = T.el('li');
      const link = T.el('a', null, one.label);
      page.lead(link, { book: one.token, chapter: one.chapter, verses: '', at: passage.id });
      item.appendChild(link);
      list.appendChild(item);
    }
    node.appendChild(list);
    return node;
  }

  function source(one) {
    const row = one.row;
    const list = T.el('dl', 'source-facts');
    const fact = (term, said) => {
      if (!said) return;
      list.appendChild(T.el('dt', null, term));
      list.appendChild(T.el('dd', null, said));
    };
    fact('Place in the work', row.locator);
    fact('Written', row.date_text ? P.recorded(row.date_text) : row.date);
    fact('First published', row.first_published && P.recorded(row.first_published));
    fact('Edition', [row.edition, row.edition_published].filter(Boolean).join('. '));
    fact(row.voice === M.TRANSLATION ? 'Translator' : 'Credit', row.translators.join('; '));
    fact('Rights', { licensed: 'Used under licence', 'public-domain': 'Public domain', permission: 'Used by permission' }[row.rights] || row.rights);
    fact('Attribution', row.attribution);
    fact('Basis', row.rights_basis);
    fact('Licence', one.licence || (one.broken ? 'The recorded licence notice could not be read.' : ''));
    fact('Checked', row.review && row.review !== 'verified' ? row.review + '; not compared with the printed page' : '');
    const box = T.el('div', 'source-version');
    box.appendChild(T.el('p', 'source-language', P.languages({ versions: [one] })[0]));
    box.appendChild(list);
    if (row.id) {
      const whole = T.el('a', 'fragment-whole', 'Open in the Source Library');
      whole.href = '../sources/#passage=' + encodeURIComponent(row.id);
      box.appendChild(whole);
    }
    return box;
  }

  /* -------------------------------------------------- link, cite, copy */

  function copier(page, host) {
    const status = T.el('p', 'share-status');
    status.setAttribute('role', 'status');
    const field = T.el('textarea', 'share-text');
    field.setAttribute('readonly', '');
    field.setAttribute('aria-label', 'Text to copy');
    field.setAttribute('rows', '5');
    field.hidden = true;
    host.appendChild(status);
    host.appendChild(field);
    const copy = async function (said, done) {
      field.hidden = true;
      try {
        await navigator.clipboard.writeText(said);
        status.textContent = done;
      } catch (refused) {
        field.value = said;
        field.hidden = false;
        status.textContent = 'This browser did not allow copying. Select the text below and copy it.';
        field.focus();
        field.select();
      }
    };
    copy.tell = (said) => { field.hidden = true; status.textContent = said; };
    return copy;
  }

  /* ---------------------------------------------------------- the whole */

  /** Build the body of an open passage. `ready` settles when its first words stand. */
  window.CatenaPassage = function (page, passage, { next, close }) {
    const id = 'passage-' + (serial += 1);
    const body = T.el('div', 'passage-body');
    body.id = id;
    // Asked for English that no machine made, a reader is shown none that one did.
    const voice = page.state.voice, human = voice === 'english:human';
    const versions = passage.versions.filter((v) => !human || v.row.language !== 'en' || M.matchesVoice(v.row, voice));
    const english = versions.filter((v) => v.row.language === 'en');
    const original = versions.filter((v) => v.row.voice !== M.TRANSLATION && v.row.language !== 'en');
    const rest = versions.filter((v) => !english.includes(v) && !original.includes(v));
    const choices = [];
    if (english.length) choices.push({ key: 'english', label: 'English', versions: english });
    if (original.length) choices.push({ key: 'original', label: P.languageName(original[0].row.language), versions: original });
    for (const version of rest) {
      const code = version.row.language;
      const same = choices.find((one) => one.key === 'other:' + code);
      if (same) same.versions.push(version);
      else choices.push({ key: 'other:' + code, label: P.languageName(code), versions: [version] });
    }
    if (english.length && original.length) choices.splice(2, 0, { key: 'both', label: 'Both', versions: original.concat(english) });

    const texts = new Map();
    const entry = (version) => {
      if (!texts.has(version)) texts.set(version, versionText(page, passage, version, settle, () => body.isConnected));
      return texts.get(version);
    };
    const area = T.el('div', 'versions');
    let current = null;

    const switcher = T.el('div', 'version-switch');
    switcher.setAttribute('role', 'group');
    switcher.setAttribute('aria-label', 'Language of this passage');
    for (const one of choices) {
      one.button = button(one.label, 'version-choice', () => { bibtex.hidden = true; page.prefer = one.key; show(one); });
      switcher.appendChild(one.button);
    }
    const standing = versions.map((v) => v.row.standing_note).find(Boolean);
    if (standing) body.appendChild(T.el('p', 'author-note', standing));
    if (choices.length > 1) body.appendChild(switcher);
    body.appendChild(area);

    const foot = T.el('div', 'passage-foot');
    const places = links(page, passage);
    const notes = fold('Notes', 'fragment-notes');
    const sources = fold('Source, edition and licence', 'passage-source');
    if (places) foot.appendChild(places);
    foot.appendChild(notes);
    foot.appendChild(sources);

    const where = P.placeName(page.store.book(page.state.book), page.state.chapter, '').replace(/ \d+$/, ' ') +
      P.herePlaces(passage, page.state.chapter).join(', ');
    const shown = () => (current.key === 'both' ? english[0] : current.versions[0]);
    // A version that covers part of several passages does not say which of them is meant.
    const idOf = (version) => (version.partial ? '' : version.row.id) || passage.id;
    const address = (version) => page.link({ at: idOf(version) });
    const share = T.el('div', 'passage-actions');
    const cited = T.el('div', 'passage-cite');
    cited.hidden = true;
    const copy = copier(page, cited);
    const reveal = (said, done) => { cited.hidden = false; return copy(said, done); };
    const citation = (version) => P.citation(passage, version.row, where, address(version), new Date().toISOString().slice(0, 10));
    /** Each version shown, followed by its own citation: two translators are never credited as one. */
    const copyText = () => {
      bibtex.hidden = true;
      const standing = current.versions.filter((v) => entry(v).ready), left = current.versions.length - standing.length;
      if (!standing.length) { cited.hidden = false; copy.tell('There are no words here to copy yet.'); return null; }
      return reveal(standing.map((v) => entry(v).text.textContent.trim() + '\n\n' + citation(v).text).join('\n\n'),
        'Text copied, with its source.' + (left ? ' ' + P.many(left, 'version') + ' not loaded, and left out.' : ''));
    };
    share.appendChild(button('Link', 'text-button', () => { bibtex.hidden = true; return reveal(address(shown()), 'Link copied.'); }));
    share.appendChild(button('Cite', 'text-button', () => reveal(citation(shown()).text, 'Citation copied.').then(() => { bibtex.hidden = false; })));
    share.appendChild(button('Copy text', 'text-button', copyText));
    const bibtex = button('Copy as BibTeX', 'link-button', () => copy(citation(shown()).bibtex, 'BibTeX copied.'));
    bibtex.hidden = true;
    cited.appendChild(bibtex);
    // Scripture may load after this passage, or in an edition whose verses cannot be matched.
    const verses = button('See the verses', 'text-button', () => page.seeVerses(passage));
    const link = (linked) => { verses.hidden = !linked || !passage.spans.length; };
    link(page.scripture.linked);
    share.appendChild(verses);
    if (page.state.only !== passage.person) {
      share.appendChild(button('Only ' + passage.author.replace(/,.*/, ''), 'text-button', () => page.onlyAuthor(passage.person, passage.author)));
    }
    foot.appendChild(share);
    foot.appendChild(cited);

    const steps = T.el('div', 'passage-steps');
    if (next) {
      const go = button('', 'step-button', () => page.openPassage(next, { from: passage }));
      go.appendChild(T.el('span', 'step-kind', 'Next passage'));
      go.appendChild(T.el('span', 'step-name', next.author + ', ' + P.herePlaces(next, page.state.chapter)[0]));
      steps.appendChild(go);
    }
    steps.appendChild(button('Close', 'text-button passage-end', close));
    foot.appendChild(steps);
    body.appendChild(foot);

    /** Bring the notes and sources in line with the versions now shown. */
    function settle() {
      const showing = current.versions.map(entry);
      T.clear(sources);
      sources.appendChild(T.el('summary', null, 'Source, edition and licence'));
      for (const one of showing) sources.appendChild(source(one));
      const said = M.dedupeNotes(showing.flatMap((one) => one.notes));
      T.clear(notes);
      notes.appendChild(T.el('summary', null, 'Notes on the verses and the date'));
      for (const note of said) notes.appendChild(T.el('p', null, note));
      notes.hidden = !said.length;
    }

    function show(choice) {
      current = choice;
      for (const one of choices) one.button.setAttribute('aria-pressed', String(one === choice));
      T.clear(area);
      area.className = 'versions' + (choice.key === 'both' ? ' side-by-side' : '');
      for (const version of choice.versions) area.appendChild(entry(version).box);
      settle();
      return Promise.all(choice.versions.map((v) => entry(v).load())).then((all) => { settle(); return all.every(Boolean); });
    }

    const wanted = [page.wantedVersion(passage), page.prefer];
    const asked = versions.find((v) => v.row.id && v.row.id === wanted[0]);
    const first = (asked && page.prefer !== 'both' && choices.find((one) => one.key !== 'both' && one.versions.includes(asked))) ||
      choices.find((one) => one.key === page.prefer) ||
      (voice && choices.find((one) => one.key !== 'both' && one.versions.some((v) => M.matchesVoice(v.row, voice)))) || choices[0];
    const view = { node: body, id, source: sources, ready: null, link, complete: () => current.versions.every((v) => entry(v).ready) };
    view.ready = show(first);
    return view;
  };
}());
