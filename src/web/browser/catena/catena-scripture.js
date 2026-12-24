/* The Scripture column: one chapter in one edition, its verse numbers the way
 * into the commentary, with the chosen verse filled and the open passage's
 * extent ruled in the margin. */

'use strict';

(function () {
  const T = window.Triptych;
  const M = window.CatenaModel;
  const P = window.CatenaPassages;

  function paragraphNote(read) {
    const count = (kind) => read.lines.filter((line) => line.kind === kind).length;
    const printed = count('printed'), projected = count('projected');
    if (printed || projected) {
      return 'Paragraphs: ' + [printed ? printed + ' printed in this edition' : '',
        projected ? projected + ', marked ¶, supplied where other editions agree' : ''].filter(Boolean).join('; ') + '.';
    }
    return read.marksUnread ? 'The record of this chapter’s paragraphs could not be read.'
      : 'No paragraphs are recorded for this edition here, so the chapter runs on.';
  }

  window.CatenaScripture = function (page) {
    /* `nodes` is keyed by canonical verse: what a printed number opens is the
     * generator's record of which verses it carries, never the number itself. */
    const view = { nodes: new Map(), last: 0, linked: false, column: null, text: null };
    let numbers = [], rules = [], ruled = [], watcher = null;

    /** One printed chapter of the edition; a canonical chapter may take in two. Returns its note. */
    function part(one, bible, linked, headed) {
      const read = M.chapterReading(one.verses, one.marks);
      if (headed) view.text.appendChild(T.el('h3', 'part-head', one.label));
      if (!read.lines.length) {
        view.text.appendChild(T.el('p', 'column-note', 'This edition’s text of ' + (one.label || 'this chapter') + ' could not be read.'));
        return '';
      }
      const body = T.el('div', 'passage');
      if (bible.language) body.lang = bible.language;
      let paragraph = null;
      for (const line of read.lines) {
        if (!paragraph || line.kind) {
          paragraph = T.el('p', 'passage-paragraph' + (line.kind === 'projected' ? ' projected' : ''));
          body.appendChild(paragraph);
        }
        const verse = T.el('span', 'verse');
        const printed = String(line.number);
        const link = linked && M.verseLink(null, one.canonical[printed]);
        if (link) {
          verse.setAttribute('data-verse', link.key);
          for (let n = link.first; n <= link.last; n += 1) view.nodes.set(n, (view.nodes.get(n) || []).concat(verse));
          verse.appendChild(verseTrigger(link, printed, verse));
        } else verse.appendChild(T.el('sup', 'verse-num', printed));
        verse.appendChild(document.createTextNode(line.text));
        paragraph.appendChild(verse);
        // Outside the verse, so that a chosen verse is filled to its last letter and no further.
        paragraph.appendChild(document.createTextNode(' '));
      }
      view.text.appendChild(body);
      return paragraphNote(read);
    }

    function verseTrigger({ key, first, last }, printed, node) {
      const link = T.el('a', 'verse-num verse-trigger', printed);
      link.setAttribute('tabindex', numbers.length ? '-1' : '0');
      link.addEventListener('click', (event) => {
        if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        page.chooseVerse(page.state.verses === key ? '' : key, first);
      });
      link.addEventListener('focus', () => rove(link));
      link.addEventListener('keydown', (event) => {
        const at = numbers.findIndex((one) => one.link === link);
        const to = { ArrowRight: at + 1, ArrowDown: at + 1, ArrowLeft: at - 1, ArrowUp: at - 1, Home: 0, End: numbers.length - 1 }[event.key];
        if (to === undefined || !numbers[to]) return;
        event.preventDefault();
        numbers[to].link.focus();
      });
      numbers.push({ link, node, key, first, last, printed });
      return link;
    }

    // One Tab stop for the chapter; the arrows move between its verses.
    function rove(link) {
      for (const one of numbers) one.link.setAttribute('tabindex', one.link === link ? '0' : '-1');
    }

    /** Nothing stands here yet: no verse to count, to mark or to go to. */
    view.reset = function () {
      view.nodes = new Map(); view.last = 0; view.linked = false; view.text = null;
      numbers = []; rules = []; ruled = [];
    };

    view.render = function (column, { bible, token, chapter, read, refused, hebrew }) {
      view.reset();
      view.column = column;
      T.clear(column);
      column.appendChild(T.el('h2', 'visually-hidden', 'Scripture: ' + P.chapterName(page.store.book(token), chapter) + ', ' + bible.label));
      if (!read.ok) return false;
      if (refused) column.appendChild(refused);
      if (read.note) column.appendChild(T.el('p', 'column-note', M.humanRecast(read.note)));
      if (hebrew) column.appendChild(T.el('p', 'column-note', hebrew));
      if (read.linkNote) column.appendChild(T.el('p', 'column-note', read.linkNote));
      view.linked = Boolean(read.linked && !refused);
      view.last = view.linked ? read.lastVerse : 0;
      view.text = T.el('div', 'scripture-text');
      column.appendChild(view.text);
      const notes = read.parts.map((one) => part(one, bible, view.linked, read.parts.length > 1));
      const said = new Set(notes);
      column.appendChild(T.el('p', 'paragraph-note', bible.label + '. ' + (said.size < 2 ? notes[0]
        : notes.map((note, n) => note && read.parts[n].label + ': ' + note).filter(Boolean).join(' '))));
      view.choose();
      if (watcher) watcher.disconnect();
      if (typeof ResizeObserver === 'function') {
        watcher = new ResizeObserver(() => view.mark(ruled));
        watcher.observe(view.text);
      }
      return notes.every(Boolean);
    };

    /** Say how much is written on each verse: heard with its number, shown on hover and focus. */
    view.count = function (passages) {
      const direct = passages.filter((one) => one.relation === 'direct');
      for (const { link, first, last, printed } of numbers) {
        const count = P.standingOn(direct, first, last);
        link.setAttribute('aria-label', printed + (count ? ', ' + P.many(count, 'passage') : ''));
        if (count) link.setAttribute('data-passages', P.many(count, 'passage'));
        else link.removeAttribute('data-passages');
      }
    };

    /** Fill the chosen verses, and make each number lead to its verse or back. */
    view.choose = function () {
      const focus = M.parseVerses(page.state.verses);
      for (const { link, node, key, first, last } of numbers) {
        const chosen = Boolean(focus && focus.key && last >= focus.first && first <= focus.last);
        node.className = chosen ? 'verse verse-chosen' : 'verse';
        if (chosen) link.setAttribute('aria-current', 'true'); else link.removeAttribute('aria-current');
        page.lead(link, { verses: page.state.verses === key ? '' : key, at: '' });
      }
    };

    /** The words of the chosen verses, for a screen where Scripture is out of sight. */
    view.words = function (focus) {
      const chosen = new Set();
      for (let n = focus.first; n <= Math.min(focus.last, focus.first + 2); n += 1) {
        for (const node of view.nodes.get(n) || []) chosen.add(node);
      }
      return Array.from(chosen, (node) => node.children[0].nextSibling.textContent.trim()).join(' ') + (focus.last > focus.first + 2 ? ' …' : '');
    };

    /** The verse at this height of the screen. */
    view.at = function (edge) {
      for (const { node, first } of numbers) {
        const box = node.getBoundingClientRect();
        if (box.bottom > edge) return { verse: first, from: box.top };
      }
      return null;
    };

    /** Rule the margin beside these verses. An extent covering the chapter says nothing, so draws nothing. */
    view.mark = function (spans) {
      ruled = spans || [];
      for (const rule of rules) if (rule.parentNode) rule.parentNode.removeChild(rule);
      rules = [];
      if (!view.text || typeof view.text.getBoundingClientRect !== 'function') return;
      const box = view.text.getBoundingClientRect();
      for (const { start, end } of ruled) {
        const last = Math.min(end ?? view.last, view.last);
        if (start <= 1 && last >= view.last) continue;
        let top = null, bottom = 0;
        for (let n = Math.max(1, start); n <= last; n += 1) {
          for (const node of view.nodes.get(n) || []) {
            // A verse that is not on the screen, as when a search has taken its place, has no lines.
            const lines = node.getClientRects();
            if (!lines.length) continue;
            if (top === null) top = lines[0].top;
            bottom = lines[lines.length - 1].bottom;
          }
        }
        if (top === null) continue;
        const rule = T.el('span', 'extent-rule');
        rule.setAttribute('aria-hidden', 'true');
        rule.style.top = (top - box.top) + 'px';
        rule.style.height = (bottom - top) + 'px';
        view.text.appendChild(rule);
        rules.push(rule);
      }
    };

    /** Bring a verse into view: inside the column where it scrolls by itself, else down the page. */
    view.show = function (number, focus) {
      const node = (view.nodes.get(number) || [])[0];
      if (!node || typeof node.scrollIntoView !== 'function') return false;
      const column = view.column;
      if (column.scrollHeight > column.clientHeight + 2) {
        const top = column.scrollTop + node.getBoundingClientRect().top - column.getBoundingClientRect().top - column.clientHeight * 0.3;
        column.scrollTo({ top: Math.max(0, top), behavior: 'instant' });
      } else if (focus) node.scrollIntoView({ block: 'center', behavior: 'instant' });
      if (focus) node.children[0].focus({ preventScroll: true });
      return true;
    };

    return view;
  };
}());
