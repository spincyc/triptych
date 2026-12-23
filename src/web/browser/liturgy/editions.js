/* Rites and editions: the missal registry as a reader's list.
 *
 * Every name, order and reason comes from the generated editions file. This
 * file holds only the plain words for each code, and links an edition to an
 * entrance only where that entrance's own index offers it.
 */
'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else { root.TriptychEditions = api; api.start(root); }
}(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  const EDITIONS = 'structure/ordinary/editions.json';
  const PROPERS = 'structure/propers/index.json';

  const NOT_OFFERED = Object.freeze({
    'rights-restricted': 'Still in copyright, so the text cannot be shown.',
    'rights-unresolved': 'Whether the text may be shown has not been settled.',
    'no-copy': 'No copy of this book is held here.',
    'not-prepared': 'A copy is held, but no text has been prepared for reading.'
  });
  const LEADS = Object.freeze({
    'unestablished': 'The records deny or doubt that this edition exists.',
    'reported-unverified': 'Only reported. Not checked against a copy.',
    'authority-locus-unconfirmed': 'A copy is held, but the page that says who authorised the book has not been found.',
    'copy-not-registered': 'Described in the records, but no copy is held here.'
  });
  const LANGUAGES = Object.freeze({ la: 'Latin', en: 'English', es: 'Spanish' });
  const UNKNOWN = 'The reason is not recorded.';

  function reasonFor(row) { return NOT_OFFERED[row.not_offered] || UNKNOWN; }
  function leadReason(row) { return LEADS[row.status] || UNKNOWN; }

  /**
   * Where one edition can be read. `offered` holds the ids the Propers index
   * lists; a file named here can be read as an Order of Mass by itself.
   */
  function waysToRead(row, offered) {
    const missal = '#missal=' + encodeURIComponent(row.id);
    const ways = [];
    if (['dated', 'formulary'].indexOf(row.capability) >= 0 && offered.indexOf(row.id) >= 0) {
      if (row.capability === 'dated') ways.push({ label: 'Mass by date', href: 'day.html' + missal });
      ways.push({ label: 'Propers of the Mass', href: 'index.html' + missal });
    }
    if (row.file) {
      ways.push({ label: ways.length ? 'Order of Mass' : row.title || 'Order of Mass', href: 'order-of-mass.html' + missal });
    }
    return ways;
  }

  function start(window) {
    const document = window.document;
    const T = window.Triptych;
    const list = document.getElementById('reader-document');
    if (!T || !list) return;

    function editionRow(row, offered) {
      const item = T.el('li', 'edition-row');
      item.dataset.edition = row.id;
      item.appendChild(T.el('p', 'edition-name', row.edition));
      const ways = waysToRead(row, offered);
      if (!ways.length) {
        item.appendChild(T.el('p', 'edition-reason', row.capability ? UNKNOWN : reasonFor(row)));
        return item;
      }
      item.classList.add('is-readable');
      const links = T.el('p', 'edition-ways');
      ways.forEach(function (way) {
        const link = T.el('a', null, way.label);
        link.href = way.href;
        link.setAttribute('aria-label', way.label + ', ' + row.edition);
        links.appendChild(link);
      });
      item.appendChild(links);
      const languages = (row.languages || []).map(function (code) {
        return LANGUAGES[code] || T.languageName(code);
      }).join(', ');
      item.appendChild(T.el('p', 'edition-reason', [row.extent, languages].filter(Boolean).join(' · ')));
      return item;
    }

    function rowsOf(rows, draw) {
      const node = T.el('ul', 'edition-rows');
      rows.forEach(function (row) { node.appendChild(draw(row)); });
      return node;
    }

    function section(id, name) {
      const node = T.el('section', 'rite');
      const heading = T.el('h2', null, name);
      heading.id = id;
      node.setAttribute('aria-labelledby', id);
      node.appendChild(heading);
      list.appendChild(node);
      return node;
    }

    function noteRow(subject, reason) {
      const item = T.el('li', 'edition-row');
      item.append(T.el('p', 'edition-name', subject), T.el('p', 'edition-reason', reason));
      return item;
    }

    function draw(data, offered) {
      T.clear(list);
      data.rites.forEach(function (rite) {
        const node = section('rite-' + rite.key, rite.name);
        const readable = rite.editions.filter(function (row) { return waysToRead(row, offered).length; });
        const others = rite.editions.filter(function (row) { return readable.indexOf(row) < 0; });
        const one = function (row) { return editionRow(row, offered); };
        node.appendChild(T.el('h3', null, readable.length ? 'Can be read here' : 'Nothing from this rite can be read here'));
        if (readable.length) node.appendChild(rowsOf(readable, one));
        if (!others.length) return;
        if (readable.length) node.appendChild(T.el('h3', null, 'Cannot be read here'));
        node.appendChild(rowsOf(others, one));
      });
      if (data.leads.length) {
        const node = section('leads', 'Mentioned, but not confirmed');
        node.appendChild(T.el('p', 'editions-note', 'Editions the records mention but have not established. None can be read here.'));
        node.appendChild(rowsOf(data.leads, function (row) { return noteRow(row.subject, leadReason(row)); }));
      }
      if (data.not_listed.length) {
        const node = section('not-listed', 'Not in this list');
        node.appendChild(rowsOf(data.not_listed, function (row) { return noteRow(row.subject, row.reason); }));
      }
      list.setAttribute('aria-busy', 'false');
      const wanted = window.location.hash && document.getElementById(window.location.hash.slice(1));
      if (wanted) wanted.scrollIntoView();
    }

    T.setInlineNotice('No data root could be reached, so the list has nothing to show.');
    Promise.all([T.loadJSON(EDITIONS), T.loadJSON(PROPERS)]).then(function (loaded) {
      draw(loaded[0], (loaded[1].missals || []).map(function (row) { return row.id; }));
    }).catch(function (error) {
      T.fail('The list of editions could not be loaded. ' + (error.message || error), list);
    });
  }

  return Object.freeze({ reasonFor: reasonFor, leadReason: leadReason, waysToRead: waysToRead,
    NOT_OFFERED: NOT_OFFERED, LEADS: LEADS, start: start });
}));
