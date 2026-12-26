/*
 * A Mass the reader puts together: one text chosen of many, for each place.
 *
 * Where a Mass that no day appoints offers several readings for one place, the
 * page lists them: the reference, a few plain words, the text one touch away.
 * None is taken for the reader. A chosen text stands in its place in the Mass and
 * the others fold away behind it. The choices live in the address, as every other
 * choice of a text does (source-choice-controls.js), and only they are printed.
 */
'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else root.TriptychReadingChoices = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  const NEW_TESTAMENT = new RegExp('^(?:Matthew|Mark|Luke|John|Acts|Romans|[12] Corinthians|Galatians|Ephesians|' +
    'Philippians|Colossians|[12] Thessalonians|[12] Timothy|Titus|Philemon|Hebrews|James|[12] Peter|[123] John|Jude|Revelation) ');

  function hintOf(option, properOf) {
    const proper = option.events && option.events.length === 1 && properOf ? properOf(option.events[0]) : null;
    return proper && proper.hint || null;
  }

  /** A place is listed only where every text offered has its plain words. */
  function fits(options, properOf) {
    return options.length > 1 && options.every(function (option) { return hintOf(option, properOf); });
  }

  /** The choices already made, without those of the groups named. */
  function without(state, groups) {
    const kept = Object.assign({}, state.properChoices || {});
    groups.forEach(function (group) { delete kept[group]; });
    const removed = ['alternative', '_candidate-alternative'];
    return Object.keys(kept).length
      ? { updates: { 'proper-choices': JSON.stringify(kept) }, removals: removed }
      : { updates: {}, removals: removed.concat('proper-choices') };
  }

  /** A long reference breaks between its verses, never inside a span of them. */
  function reference(T, words) {
    const node = T.el('span', 'offer-ref');
    words.replace(/([,;]) /g, '$1\n').split('\n').forEach(function (part, index) {
      if (index) node.append(' ');
      node.appendChild(T.el('span', null, part));
    });
    return node;
  }

  /** The readings of one place, each closed under its reference and its hint. */
  function offerList(input, held, options) {
    const T = input.T;
    const list = T.el('div', 'offer-list');
    const testament = function (option) { return NEW_TESTAMENT.test(held.place(option)) ? 'New' : 'Old'; };
    const both = /^First Reading/.test(input.label) && new Set(options.map(testament)).size > 1;
    let said = null;
    options.forEach(function (option) {
      const from = testament(option);
      if (both && from !== said) list.appendChild(T.el('p', 'offer-from', 'From the ' + from + ' Testament'));
      said = from;
      const row = T.el('div', 'offer');
      const text = T.el('details', 'offer-text');
      const summary = T.el('summary');
      summary.append(reference(T, held.place(option)), T.el('span', 'offer-hint', hintOf(option, input.properOf)));
      text.appendChild(summary);
      held.fill(text, option, undefined, true);
      const choose = held.button(T, 'Choose', function () { held.show(option); });
      choose.classList.add('offer-choose');
      choose.setAttribute('aria-label', 'Choose ' + held.place(option));
      row.append(text, choose);
      list.appendChild(row);
    });
    return list;
  }

  /** One place: its list, or the chosen text with the others folded behind it. */
  function render(input, held) {
    const T = input.T;
    const wrapper = input.wrapper;
    const word = input.label.toLowerCase();
    wrapper.classList.add('reading-offer');
    wrapper.dataset.readingOffer = input.event.id;
    wrapper.dataset.offerLabel = input.label;
    if (held.shown) {
      const others = held.live.filter(function (option) { return option !== held.shown; });
      wrapper.classList.add('is-settled');
      wrapper.dataset.offerChosen = held.place(held.shown);
      wrapper.appendChild(held.fill(T.el('div', 'proper-choice-option'), held.shown, input.heading, true));
      const more = T.el('details', 'other-text offer-others');
      more.append(T.el('summary', null, 'Choose another ' + word + ' (' + others.length + ' more)'),
        offerList(input, held, others),
        held.button(T, 'Take this choice back', function () {
          const next = without(input.state, [input.event.id]);
          input.navigate(next.updates, next.removals, { location: input.location, focus: input.focus });
        }), held.basis('About this choice'));
      wrapper.appendChild(more);
      return wrapper;
    }
    const title = T.el(input.heading, 'proper-name', input.label);
    title.id = input.titleId;
    title.appendChild(T.el('span', 'proper-ref', held.live.length + ' to choose from'));
    wrapper.setAttribute('aria-labelledby', title.id);
    wrapper.append(title, T.el('p', 'offer-unchosen', 'Not chosen yet.'), offerList(input, held, held.live), held.basis('About this choice'));
    return wrapper;
  }

  /** What a reader must know first: when such a Mass may be said, or that the book offers more. */
  function attachNotes(T, fragment, mass) {
    const notes = mass && mass.reader_notes || [];
    if (!notes.length) return null;
    const node = T.el('div', 'reader-notes');
    notes.forEach(function (note) {
      const line = T.el('p', null, note.words + ' ');
      line.appendChild(T.el('span', 'reader-note-locus', '(' + note.locus + ')'));
      node.appendChild(line);
    });
    fragment.prepend(node);
    return node;
  }

  /** The whole Mass at a glance: each place, and what has been chosen for it. */
  function attachOverview(input) {
    const T = input.T;
    const offers = Array.from(input.root.querySelectorAll('[data-reading-offer]'));
    if (offers.length < 2) return null;
    const chosen = offers.filter(function (offer) { return offer.dataset.offerChosen; });
    const node = T.el('section', 'offer-overview');
    node.setAttribute('aria-label', 'Your readings');
    node.appendChild(T.el('h2', 'offer-overview-title', 'Your readings'));
    const list = T.el('ul');
    offers.forEach(function (offer) {
      const row = T.el('li');
      const go = T.el('button', 'offer-place');
      go.type = 'button';
      go.append(T.el('span', 'offer-place-name', offer.dataset.offerLabel),
        T.el('span', offer.dataset.offerChosen ? 'offer-place-ref' : 'offer-place-open', offer.dataset.offerChosen || 'choose'));
      go.addEventListener('click', function () {
        offer.scrollIntoView({ block: 'start' });
        offer.focus({ preventScroll: true });
      });
      row.appendChild(go);
      list.appendChild(row);
    });
    node.append(list, T.el('p', 'offer-overview-note', chosen.length
      ? 'Your choices are in the address of this page. Send the link, or print the page: only the chosen texts are printed.'
      : 'Choose a text for each place. Your choices stay in the address of this page, so you can send or print them.'));
    if (chosen.length) {
      const clear = T.el('button', 'other-text-action', 'Clear my choices');
      clear.type = 'button';
      clear.addEventListener('click', function () {
        const next = without(input.state, offers.map(function (offer) { return offer.dataset.readingOffer; }));
        input.navigate(next.updates, next.removals, { location: null, focus: 'title' });
      });
      node.appendChild(clear);
    }
    const notes = input.root.querySelector('.reader-notes');
    if (notes) notes.after(node); else input.root.prepend(node);
    return node;
  }

  return { attachNotes: attachNotes, attachOverview: attachOverview, fits: fits, render: render, without: without };
}));
