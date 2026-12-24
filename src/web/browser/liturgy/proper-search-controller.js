/* Production Propers search binding, kept off the reader controller's hot path. */
'use strict';

(function (root) {
  function mount(input) {
    const Search = root.TriptychProperSearch;
    const form = root.document.getElementById('proper-search-form');
    if (!Search || !form) return null;
    const T = root.Triptych;
    const runtime = input.runtime;
    const bible = root.document.getElementById('reader-bible');
    const orations = root.document.getElementById('reader-orations');
    const missal = root.document.getElementById('reader-missal');
    const aliases = input.legacyKeys;

    function structure(id) {
      return [runtime.draftStructure, runtime.structure].find(function (value) {
        return value && value.calendar === id;
      }) || null;
    }

    function target(edition, row) {
      const held = structure(edition);
      const mass = held && (held.masses || []).find(function (one) {
        return one.key === row.key && one.kind === row.kind;
      });
      if (held && !mass) throw new Error('the search result is absent from this missal');
      // Another missal's list is not loaded here; its index names the form.
      const form = (held ? (mass.forms || []).some(function (one) {
        return one.id === row.form_id;
      }) : row.form_id !== 'main') ? row.form_id : null;
      const updates = {
        missal: edition, type: row.kind, mass: row.key, form: form,
        bible: bible.value, orations: orations.value,
        mode: 'read', location: null, 'ordinary-lang': null
      };
      const removals = [
        'cycle', 'alternative', 'translation-witness', 'compare', 'peer-orations', 'peer-cycle', 'peer-alternative', 'peer-witness', 'peer-bible',
        aliases.cycle, aliases.alternative, aliases.translationWitness
      ];
      ((runtime.manifests && runtime.manifests.ordinaryIndex.calendars) || [])
        .forEach(function (one) { removals.push.apply(removals, one.variants || []); });
      return { updates: updates, removals: removals };
    }

    const shared = {
      edition: function () { return missal.value; },
      editionLabel: function (id) {
        const row = input.missalRow(id); return root.Triptych.missalLabel(row, true);
      },
      structure: structure,
      others: function (id) {
        const raw = runtime.manifests && runtime.manifests.properIndexRaw;
        return (raw && raw.missals || []).map(function (one) { return one.id; }).filter(function (one) { return one !== id; });
      },
      recension: function (id) {
        const context = T.recensionContext(structure(id), null, input.editionName);
        return context && context.notice || null;
      },
      loadIndex: function (id) {
        const raw = runtime.manifests && runtime.manifests.properIndexRaw;
        const row = raw && (raw.missals || []).find(function (one) { return one.id === id; });
        const reader = root.LiturgyReaderProperPayload;
        const path = reader && typeof reader.searchPath === 'function'
          ? reader.searchPath(id, row)
          : (row && row.search_file) || ('structure/propers/search/' + id + '.json');
        return input.load(path);
      },
      href: function (id, row) {
        const selected = target(id, row);
        return input.Contract.canonicalRoute('propers', root.location.pathname) +
          root.location.search + input.internalHash(selected.updates, selected.removals);
      },
      select: function (id, row) {
        const selected = target(id, row);
        input.readerShell.close({ restoreFocus: false });
        input.navigate(selected.updates, selected.removals, {
          location: null, focus: 'title'
        });
      }
    };
    const mounted = Search.mount(Object.assign({}, shared, {
      form: form,
      input: root.document.getElementById('proper-search-input'),
      status: root.document.getElementById('proper-search-status'),
      caveat: root.document.getElementById('proper-search-caveat'),
      results: root.document.getElementById('proper-search-results')
    }));
    return Object.freeze({
      clear: mounted.clear,
      /** The search box and seasonal index of one edition's loaded catalogue. */
      landing: function (edition) {
        const held = structure(edition);
        return Search.landing(Object.assign({}, shared, {
          edition: function () { return edition; }, masses: held && held.masses || []
        }));
      }
    });
  }

  root.TriptychProperSearchController = Object.freeze({ mount: mount });
}(typeof globalThis !== 'undefined' ? globalThis : this));
