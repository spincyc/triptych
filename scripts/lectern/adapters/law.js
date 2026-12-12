'use strict';
/*
 * The Code, Canon by Canon (`src/web/browser/law/`), powered directly by the
 * shared DOM-free `code-model.js` and `law-model.js` modules — ZERO source-text
 * regex slicing and ZERO drifted `PORT:` blocks.
 */

module.exports = function law(realm) {
  realm.script('shared/browser-core.js');
  realm.script('law/code-model.js');
  realm.script('law/law-model.js');

  const T = globalThis.Triptych;
  const C = globalThis.TriptychCode;
  const M = globalThis.TriptychLawModel;
  const SLICE = 'code-of-canon-law';
  const ROOT = 'structure/act-history/';
  const PACK_CACHE_LIMIT = 16;

  const files = new Map();
  function file(relative) {
    if (!files.has(relative)) {
      const value = realm.read(ROOT + relative);
      if (value === undefined) throw new Error(ROOT + relative + ' could not be read');
      files.set(relative, value);
    }
    return files.get(relative);
  }

  function tryFile(relative) {
    try { return file(relative); } catch (_) { return null; }
  }

  const unitPacks = new Map();
  function readPack(packPath) {
    if (unitPacks.has(packPath)) {
      const hit = unitPacks.get(packPath);
      unitPacks.delete(packPath);
      unitPacks.set(packPath, hit);
      return hit;
    }
    const value = realm.read(ROOT + packPath);
    if (value === undefined) throw new Error(ROOT + packPath + ' could not be read');
    unitPacks.set(packPath, value);
    while (unitPacks.size > PACK_CACHE_LIMIT) {
      unitPacks.delete(unitPacks.keys().next().value);
    }
    return value;
  }

  function unitsPath() {
    const sp = spine();
    return (sp.data && typeof sp.data.units_path === 'string' && sp.data.units_path) || (SLICE + '/units.json');
  }

  function readUnit(row, idx) {
    const packs = idx && idx.payload && idx.payload.unit_packs;
    if (packs && packs.schema === 'triptych-hash-packs/v1' &&
        Number.isInteger(packs.buckets) && packs.buckets > 0) {
      const packPath = packs.prefix + T.bucketName(row.unit, packs.buckets) + packs.suffix;
      const pack = readPack(packPath);
      if (!pack || !Object.prototype.hasOwnProperty.call(pack, row.unit)) {
        throw new Error(row.unit + ' was not found in ' + ROOT + packPath);
      }
      return pack[row.unit];
    }
    const where = row.path || (SLICE + '/unit/' + row.unit + '.json');
    return file(where);
  }

  let held = null;
  function spine() {
    if (held) return held;
    const data = file(SLICE + '.json');
    const shape = C.readVocabulary(data);
    const stations = data.stations || [];
    held = {
      data,
      shape,
      stations,
      kindsStated: C.KIND.stated(stations),
      byId: new Map(stations.map((s) => [s.id, s])),
    };
    return held;
  }

  let indexed = null;
  function index() {
    spine();
    if (indexed) return indexed;
    const payload = file(unitsPath());
    C.learnGroups(payload);
    const rows = payload.units || [];
    indexed = { payload, rows, byUnit: new Map(rows.map((row) => [row.unit, row])) };
    return indexed;
  }

  let searchLoaded = null;
  function searchShards() {
    if (searchLoaded) return searchLoaded;
    const sp = spine();
    const manifestPath = sp.data.search_index || (SLICE + '/search.json');
    const manifest = tryFile(manifestPath);
    if (!manifest || !Array.isArray(manifest.shards)) {
      searchLoaded = { manifest: null, shards: [] };
      return searchLoaded;
    }
    const shards = manifest.shards.map((sh) => tryFile(sh.path)).filter(Boolean);
    searchLoaded = { manifest, shards };
    return searchLoaded;
  }

  const many = (n, word) => n + ' ' + word + (n === 1 ? '' : 's');
  const CITATION_WORDS = {
    'cited-in-corpus': 'instrument read from a witness held in this corpus',
    'cited-externally': 'instrument read outside this repository',
    'not-found': 'instrument believed to exist and not found in the corpus searched',
    'none-claimed': 'no promulgating instrument claimed (printed edition / compilation)',
  };
  const EDGE_WORDS = {
    root_basis: 'Why this line begins here',
    parent_basis: 'Why this act descends from its parent',
    distinct_edition_basis: 'Why this is a distinct edition',
    reception_basis: 'Why these parents converge',
    via_unrepresented_basis: 'Stations passed through unrepresented',
    act_citation_note: 'On the missing instrument',
    act_citation_scope: 'What was searched',
  };

  function extentWords(station) {
    const ch = (station && station.changed) || {};
    const parts = [];
    if (ch.units_entered) parts.push(many(ch.units_entered, C.words().unit_word) + ' entered');
    if (ch.units_changed) parts.push(many(ch.units_changed, C.words().unit_word) + ' changed');
    if (ch.units_gone) parts.push(many(ch.units_gone, C.words().unit_word) + ' removed');
    if (ch.interpretations) parts.push(many(ch.interpretations, 'authentic interpretation'));
    if (station.total_canons_touched) parts.push(station.total_canons_touched + ' canons in full act');
    return parts.length ? parts.join(' · ') : 'no carried canon moved';
  }

  function formatBody(body, langMode) {
    const mode = langMode || 'bilingual';
    if (!body) return { state: 'unread', text: 'Not read.', translation: '', translation_status: '' };
    if (body.state === C.WITHHELD) {
      return {
        state: 'withheld',
        lead: 'Text withheld here. ',
        reason: body.reason,
        established: body.established ? { act: body.established, sentence: 'Text established by ' + body.established } : null,
      };
    }
    const hasLatin = body.state === C.PRESENT && Boolean(body.text);
    const hasEnglish = Boolean(body.translation);
    if (!hasLatin && !hasEnglish) {
      return {
        state: 'unread',
        text: 'Text not yet ingested in this slice (authorized official Latin; pending Phase 3 ingestion).',
        established: body.established ? { act: body.established, sentence: 'Text established by ' + body.established } : null,
      };
    }
    const lines = [];
    if ((mode !== 'english' || !hasEnglish) && hasLatin) {
      lines.push(body.text);
    }
    if (mode !== 'latin' && hasEnglish) {
      const badge = '[' + M.WORKING_TRANSLATION_BADGE + (body.translation_status ? ' · ' + body.translation_status : '') + ']';
      lines.push((lines.length ? '\n' : '') + badge + '\n' + body.translation);
    }
    return {
      state: 'present',
      text: lines.join('\n'),
      established: body.established ? { act: body.established, sentence: 'Text established by ' + body.established } : null,
    };
  }

  function formatSide(rawSide, langMode) {
    if (!rawSide) return { nothing: 'Nothing stood here.' };
    return { body: formatBody(C.bodyOf(rawSide), langMode) };
  }

  function formatInterpretation(it) {
    const card = { force: it.forceWords || C.forceWords(it.force) };
    if (it.papal_act) card.papal = it.papalActWords || C.papalActWords(it.papal_act);
    if (it.withheld) card.withheld = 'The words of this responsum are not printed here: ' + it.withheld;
    if (it.dubium) card.question = { label: 'Dubium (Latin)', text: it.dubium };
    else if (it.question) card.question = { label: 'Question asked', text: it.question };
    if (it.responsum) card.answer = { label: 'Responsum (Latin)', text: it.responsum };
    else if (it.answer) card.answer = { label: 'Answer given', text: it.answer };
    card.notes = [it.citation, it.basis, it.note, it.read_from ? 'read from: ' + it.read_from : ''].filter(Boolean);
    return card;
  }

  function formatCanonView(entry, langMode) {
    const sp = spine();
    const idx = index();
    const fragMap = new Map();
    const errors = new Map();
    entry.rows.forEach((row) => {
      try { fragMap.set(row.unit, readUnit(row, idx)); } catch (err) { errors.set(row.unit, String(err.message || err)); }
    });
    const vm = M.canonView(entry, fragMap, sp.data, idx.payload, { langMode: langMode || 'bilingual' });

    return {
      view: 'canon',
      key: vm.key,
      canon: vm.canon,
      citation: vm.citation,
      line: vm.line,
      line_label: vm.lineLabel,
      lang_mode: vm.langMode,
      place: vm.trail.map((step) => ({
        kind: step.kind,
        label: step.label + (step.latin_title && step.latin_title !== step.label ? ' (' + step.latin_title + ')' : ''),
      })),
      place_none: vm.trail.length ? '' : 'This record does not place this canon in the Code’s structure.',
      count: vm.paragraphs.length === 1
        ? 'One base unit in this record.'
        : vm.paragraphs.length + ' paragraphs, each a base unit of this record with its own history.',
      standing_summary: vm.standingSummary,
      asked: vm.asked,
      asked_item: vm.askedItem,
      asked_missing: vm.askedMissing,
      links: vm.links,
      paragraphs: vm.paragraphs.map((p) => {
        if (errors.has(p.unit)) {
          return { citation: p.name, unit: p.unit, error: 'Its history could not be read: ' + errors.get(p.unit) };
        }
        return {
          citation: p.name,
          unit: p.unit,
          asked: p.askedMatch,
          asked_mark: p.askedMatch ? 'the paragraph you cited' : '',
          state: (p.standing ? 'Standing in force' : 'Abrogated / replaced') + ' · ' + p.history.length + ' station(s) on this canon',
          standing: p.standing,
          now_heading: p.standing ? 'As it stands' : 'As it last stood',
          now: { body: formatBody(p.body, vm.langMode) },
          subject_note: p.subject_note,
          moved_from: p.moved_from,
          replaced_by: p.replaced_by,
          fontes: p.fontes,
          cited_in_fontes: p.citedInFontes,
          cites: p.cites,
          cited_by: p.citedBy,
          triptych_articles: p.triptychArticles,
          through: p.history.map((stop) => {
            const meta = [stop.date, stop.effective_date ? 'eff. ' + stop.effective_date : '', stop.instrument || 'instrument not carried'].filter(Boolean).join(' · ');
            const card = {
              act: stop.act,
              title: stop.title,
              what: stop.isInterpretation ? 'authentic interpretation' : (stop.kinds.length ? stop.kinds.join(', ') : stop.state),
              meta,
              state: stop.isInterpretation ? 'interpreted' : stop.state,
              basis: (stop.cited || []).filter((c) => c.basis || c.note).map((c) => ({ kind: c.kind || 'basis', text: c.basis || c.note })),
              marker: stop.marker || '',
            };
            if (stop.isInterpretation) {
              card.note = 'The canon text did not change. An authentic interpretation settles its meaning without altering a syllable.';
              if (stop.interpretation) card.interpretation = formatInterpretation(stop.interpretation);
            } else if (stop.state === 'changed') {
              card.before = { body: formatBody(stop.before, vm.langMode) };
              card.after = { body: formatBody(stop.after, vm.langMode) };
              card.fields = stop.subject_note || 'Text or metadata updated at this act.';
            } else {
              card.standing = { body: formatBody(stop.state === 'gone' ? stop.before : stop.after, vm.langMode) };
            }
            return card;
          }),
          through_none: p.history.length ? '' : 'No act in this record touches it.',
        };
      }),
      status: vm.citation + ' (' + vm.lineLabel + ')',
    };
  }

  /* ------------------------------------------------------------------------
   * Public bridge verbs
   * --------------------------------------------------------------------- */

  function opening() {
    const sp = spine();
    const idx = tryFile(unitsPath());
    if (idx) C.learnGroups(idx);
    const { manifest } = searchShards();
    const summary = M.scopeSummary(sp.data, idx, manifest);
    const tl = M.timelineView(sp.data, {});

    return {
      slice: SLICE,
      heading: 'The Code, Canon by Canon',
      recorded_on: summary.recordedOn || null,
      disclaimer: summary.disclaimer,
      tally: summary.totalActs + ' acts · ' + summary.totalCanons + ' catalogued canons (' + summary.totalUnits + ' units) · ' + summary.totalInterpretations + ' authentic interpretations across ' + summary.lines.length + ' bodies of law',
      lines: summary.lines,
      banner: sp.shape.vocabulary !== 'law' ? 'This slice does not declare law vocabulary.' : '',
      invite: 'Press g for exact citation lookup (c. 1095, CIC 1983 c. 750 §2, CIC 1917 c. 1081 §1, CCEO c. 1, D. 1 c. 1, X 1.2.1), / for bilingual Latin & English text search, j to jump cross-references, or L to toggle Latin / Bilingual / Working English.',
      rights_heading: 'Official Latin statutory texts & project working English translations',
      rights: 'Official Latin statutory texts of the Holy See (1917 CIC, 1983 CIC, 1990 CCEO, amending acts, authentic interpretations, and Corpus Iuris Canonici) are treated as uncopyrightable official legislative edicts under U.S. law. Commercial/third-party English translations remain withheld; any English shown is an original project-authored working translation explicitly labeled non-authoritative.',
      acts: tl.stations.map((st) => ({
        id: st.id,
        title: st.title,
        kind: st.stationKind,
        act_class: st.actClass,
        act_class_label: st.actClassLabel,
        line: st.line,
        meta: [st.date, st.effectiveDate ? 'eff. ' + st.effectiveDate : '', st.authority, st.lineLabel].filter(Boolean).join(' · '),
        extent: extentWords(sp.byId.get(st.id)),
      })),
      extent: summary.extent,
    };
  }

  function lookup(text, line, langMode) {
    const sp = spine();
    const idx = index();
    const resolved = M.resolveLookup(text, {
      mode: 'cite',
      line: line || '',
      units: idx.rows,
    });
    if (resolved.kind === 'empty') return { view: 'none', heading: '', message: '' };
    if (resolved.kind === 'citation-single') {
      return { ...formatCanonView(resolved.entry, langMode), query: resolved.query };
    }
    if (resolved.kind === 'citation-multiple') {
      return {
        view: 'choices',
        heading: resolved.query,
        note: 'More than one canon matches this citation across independent bodies of law. Select one below:',
        choices: resolved.entries.map((entry) => ({
          key: entry.key,
          asked: entry.asked || null,
          asked_item: entry.asked_item || null,
          citation: C.canonCitation(entry.canon),
          line: entry.line,
          line_label: M.lineLabel(sp.data, entry.line),
          place: entry.group ? C.groupLabel(entry.group) : '',
          size: entry.rows.length === 1 ? '1 base unit' : entry.rows.length + ' paragraphs',
        })),
        status: resolved.entries.length + ' canons match ' + resolved.query,
      };
    }
    // Never silently fall back to substring matching on a citation!
    return {
      view: 'none',
      heading: resolved.query,
      message: resolved.reason + ' Press / to run a bilingual full-text search instead.',
      status: 'No exact citation match for ' + resolved.query,
    };
  }

  function search(query, line, lang) {
    const sp = spine();
    const idx = index();
    const { shards } = searchShards();
    const resolved = M.resolveLookup(query, {
      mode: 'search',
      line: line || '',
      lang: lang || 'all',
      units: idx.rows,
      shards,
      stations: sp.stations,
      divisions: C.groupsIn(idx.payload),
      limit: 60,
    });
    const hits = resolved.hits || { canons: [], acts: [], divisions: [], totalCanons: 0, totalActs: 0, totalDivisions: 0 };
    const links = [];
    hits.canons.forEach((h) => links.push({ kind: 'unit', id: h.unit, label: h.name + ' (' + M.lineLabel(sp.data, h.line) + ')', meta: h.matchedIn.join(', ') }));
    hits.acts.forEach((a) => links.push({ kind: 'act', id: a.id, label: a.date + ' — ' + a.title, meta: M.lineLabel(sp.data, a.line) }));
    return {
      view: 'search',
      query: String(query || '').trim(),
      canons: hits.canons.map((h) => ({ ...h, line_label: M.lineLabel(sp.data, h.line) })),
      total_canons: hits.totalCanons,
      acts: hits.acts.map((a) => ({ ...a, line_label: M.lineLabel(sp.data, a.line) })),
      total_acts: hits.totalActs,
      divisions: hits.divisions,
      total_divisions: hits.totalDivisions,
      links,
      status: (hits.totalCanons + hits.totalActs + hits.totalDivisions) + ' search results',
    };
  }

  function canon(key, asked, langMode) {
    const entry = C.canons(index().rows).find((candidate) => candidate.key === key);
    if (!entry) return { view: 'none', heading: key, message: 'This record carries no canon under ' + key + '.' };
    const copy = Object.assign({}, entry);
    if (asked) copy.asked = String(asked);
    return formatCanonView(copy, langMode);
  }

  function unit(id, langMode) {
    const { rows, byUnit } = index();
    const row = byUnit.get(id);
    if (!row) return { view: 'none', heading: id, message: 'This record carries no unit called ' + id + '.' };
    const entry = C.canons(rows).find((c) => c.rows.some((r) => r.unit === id));
    if (!entry) return { view: 'none', heading: id, message: 'This record carries no canon for unit ' + id + '.' };
    const copy = Object.assign({}, entry);
    const par = C.paragraphOf(row);
    const itm = C.itemOf(row);
    if (par) copy.asked = par;
    if (itm) copy.asked_item = itm;
    return formatCanonView(copy, langMode);
  }

  function act(id, langMode) {
    const sp = spine();
    const { byUnit } = index();
    const station = sp.byId.get(id);
    if (!station) return { missing: 'This record carries no act called ' + id + '.' };
    let diff = null;
    let changeError = '';
    if (station.station_path) {
      try { diff = file(station.station_path); } catch (err) { changeError = String(err.message || err); }
    }
    const vm = M.actView(station, diff, sp.data);
    const facts = [
      ['Date', vm.date + (vm.effectiveDate ? ' (effective ' + vm.effectiveDate + ')' : '')],
      ['Act class', vm.actClassLabel],
      ['Station', vm.stationKind],
      ['Authority', vm.authority],
      ['Instrument', vm.instrument],
      ['Body of law', vm.lineLabel],
      ['Instrument read', vm.actCitation ? vm.actCitation + ' — ' + (CITATION_WORDS[vm.actCitation] || '') : ''],
      ['Citation', vm.citation],
      ['Full scope', vm.totalCanonsTouched ? vm.totalCanonsTouched + ' canons in full act' : ''],
      ['Effect', vm.effect ? vm.effect + (vm.effectEstablished ? '' : ' (effect not established)') : ''],
    ].filter((pair) => pair[1]);

    const groupsMap = new Map();
    vm.units.forEach((row) => {
      const where = C.groupOf(byUnit.get(row.unit) || row.after || row.before || {}) || '';
      if (!groupsMap.has(where)) groupsMap.set(where, []);
      groupsMap.get(where).push(row);
    });
    const groups = Array.from(groupsMap.entries()).map(([where, rows]) => ({
      heading: (where ? C.groupLabel(where) : 'Unplaced') + ' — ' + many(rows.length, C.words().unit_word),
      canons: rows.map((row) => {
        const card = {
          unit: row.unit,
          citation: C.citationOf(byUnit.get(row.unit) || row.after || row.before || { unit: row.unit }),
          what: (row.kinds && row.kinds.length) ? row.kinds.join(', ') : row.state,
          state: row.state,
          marker: row.marker || '',
          basis: (row.cited || []).filter((c) => c.basis || c.note).map((c) => ({ kind: c.kind || 'basis', text: c.basis || c.note })),
        };
        if (row.state === 'changed') {
          card.before = formatSide(row.before, langMode);
          card.after = formatSide(row.after, langMode);
        } else {
          card.standing = formatSide(row.state === 'gone' ? row.before : row.after, langMode);
        }
        return card;
      }),
    }));

    return {
      id: vm.id,
      title: vm.title,
      kind: vm.stationKind,
      act_class: vm.actClass,
      line: vm.line,
      line_label: vm.lineLabel,
      facts,
      extent: extentWords(station) + '.',
      change_error: changeError,
      twin: vm.twin,
      companions: vm.companions,
      witnesses: vm.witnesses,
      links: vm.links,
      rests_on: Object.keys(EDGE_WORDS).filter((k) => vm.edges[k]).map((k) => [EDGE_WORDS[k], String(vm.edges[k])]),
      divisions_heading: 'Divisions touched',
      divisions: vm.divisions.map((d) => ({
        title: (d.after && d.after.title) || (d.before && d.before.title) || C.groupOf(d),
        meta: [(d.kinds && d.kinds.join(', ')) || d.state, (d.after && d.after.designation) || (d.before && d.before.designation)].filter(Boolean).join(' · '),
        note: (d.after && d.after.note) || (d.before && d.before.note) || '',
        basis: (d.cited || []).filter((c) => c.basis || c.note).map((c) => ({ kind: c.kind || 'basis', text: c.basis || c.note })),
      })),
      units_heading: vm.units.length ? many(vm.units.length, C.words().unit_word) + ' touched' : '',
      groups,
      interpretations_heading: vm.interpretations.length ? many(vm.interpretations.length, 'authentic interpretation') : '',
      interpretations_note: 'Authentic interpretations settle meaning without altering canon text.',
      interpretations: vm.interpretations.map((it) => ({
        unit: it.unit,
        citation: C.citationOf(byUnit.get(it.unit) || { unit: it.unit }),
        card: formatInterpretation(it),
      })),
      unestablished_note: 'Left unestablished at this act.',
      unestablished: vm.unestablished.map((u) => ({ unit: u.unit, marker: u.marker || '' })),
      empty: (!vm.divisions.length && !vm.units.length && !vm.interpretations.length && !vm.unestablished.length)
        ? 'No carried canon moved at this act.' : '',
      state_label: vm.statePath ? 'Read the law as it stood after this act' : '',
    };
  }

  function state(id) {
    const sp = spine();
    const { byUnit } = index();
    const station = sp.byId.get(id);
    if (!station || !station.state_path) return { error: 'This record names no recorded state after that act.' };
    let payload;
    try { payload = file(station.state_path); } catch (err) {
      return { error: ROOT + station.state_path + ' could not be read: ' + String(err.message || err) };
    }
    const vm = M.stateView(station, payload, sp.data, { includeEmpty: false });
    return {
      title: vm.title,
      state_mode: vm.stateMode,
      summary: many(vm.totals.units || 0, C.words().unit_word) + ' across ' +
        many(vm.divisions.length, 'populated division') + ' after ' + vm.title +
        (vm.stateMode === 'pointers' ? ' (pointer index; open any canon for full Latin/English text).' : '.'),
      divisions: vm.divisions.map((dv) => ({
        title: dv.title + (dv.latin_title && dv.latin_title !== dv.title ? ' (' + dv.latin_title + ')' : ''),
        designation: dv.designation,
        empty: '',
        units: dv.units.map((u) => ({
          citation: C.citationOf(u),
          unit: u.unit,
          side: { body: formatBody(C.bodyOf(u), 'latin') },
        })),
      })),
      unestablished: vm.unestablished.map((r) => r.marker),
      interpretations: vm.interpretations.map((r) => ({
        citation: C.citationOf(byUnit.get(r.unit) || { unit: r.unit }),
        record: r.record,
      })),
    };
  }

  function structure() {
    const sp = spine();
    const { rows } = index();
    const lines = (sp.data.lines || []).map((l) => l.id);
    const node = (n) => n.unplaced
      ? { unplaced: 'Placed nowhere by this record: ', canons: n.canons.map((e) => ({ key: e.key, citation: C.canonCitation(e.canon) })) }
      : {
        kind: n.kind,
        label: (n.label || n.id) + (n.latin_title && n.latin_title !== n.label ? ' (' + n.latin_title + ')' : ''),
        count: many(C.countIn(n), 'canon'),
        children: n.children.map(node),
        canons: n.canons.map((e) => ({
          key: e.key,
          citation: C.canonCitation(e.canon),
          size: e.rows.length > 1 ? e.rows.length + ' §§' : '',
          gone: e.rows.every((r) => r.standing === false) ? 'no longer stands' : '',
        })),
      };
    return {
      view: 'structure',
      bodies: lines.map((line) => {
        const heldRows = rows.filter((r) => r.line === line);
        if (!heldRows.length) return null;
        const roots = C.tree(heldRows);
        return { line, label: M.lineLabel(sp.data, line), none: roots.length ? '' : 'No canons carried.', tree: roots.map(node) };
      }).filter(Boolean),
    };
  }

  function bodies() {
    const sp = spine();
    const idx = tryFile(unitsPath());
    const { manifest } = searchShards();
    const vm = M.bodiesView(sp.data, idx, manifest);
    const links = [];
    vm.commonality.forEach((row) => {
      row.sharedBase.forEach((base) => {
        links.push({ kind: 'act', id: base.id, label: 'Shared base (' + row.aLabel + ' / ' + row.bLabel + '): ' + base.title, meta: base.date });
      });
    });
    vm.witnesses.forEach((w) => {
      if (w.sources_url) {
        links.push({ kind: 'source', id: w.sources_url, label: w.label, meta: '/sources/' });
      }
    });
    return {
      view: 'bodies',
      lines: vm.summary.lines.map((l) => ({
        heading: l.label,
        meta: l.acts + ' acts · ' + l.canons + (l.canonicalTotal ? ' / ' + l.canonicalTotal : '') + ' canons',
        note: l.note,
      })),
      pairs: vm.commonality.map((p) => ({
        heading: p.aLabel + ' and ' + p.bLabel,
        text: p.sharedBase.length
          ? 'Shared legislative base: ' + p.sharedBase.map((b) => b.title + ' (' + b.date + ')').join(', ') + '.'
          : 'No shared promulgating act in this graph; cross-Code parallels are traced with provenance in fontes.',
        parted: p.divergedAt,
      })),
      witnesses: vm.witnesses,
      links,
    };
  }

  return { opening, lookup, search, canon, unit, act, state, structure, bodies };
};
