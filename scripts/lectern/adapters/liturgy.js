'use strict';
/*
 * Today's Missal and the Propers, as the liturgy reader assembles them.
 *
 * The derivations are the browser's: `MassAssembly.derive` decides the day,
 * `LiturgyReaderStateAdapters.adaptDay` / `adaptPropers` decide what is read
 * and in what order, and `Triptych.renderProper` writes every proper with its
 * own sentences about what is absent, which witness speaks, and what a
 * passage of scripture is and is not. Nothing here ranks, seats, converts a
 * numbering or chooses among coequal options; a choice the adapter leaves
 * open is handed back open.
 */
const path = require('path');
const pages = require('./page-slice.js');

module.exports = function liturgy(realm) {
  realm.script('shared/browser-core.js');
  const T = globalThis.Triptych;
  const liturgyModel = (name) => require(path.join(realm.ROOT, 'src', 'web', 'browser', 'liturgy', name));
  const M = liturgyModel('assembly-model.js');
  const A = liturgyModel('reader-state-adapters.js');
  const S = liturgyModel('proper-search.js');
  const C = liturgyModel('reader-state.js');
  const Seating = liturgyModel('ordinary-seating.js');
  const PropersCompare = liturgyModel('propers-compare.js');
  const ChoiceControls = liturgyModel('source-choice-controls.js');
  const Study = liturgyModel('reader-study-view.js');
  const Payload = liturgyModel('reader-proper-payload.js');
  const Memorials = liturgyModel('memorial-readings.js');

  /* The readers' own words, sliced out of the pages (page-slice.js): the Day
   * page's title, its coverage notice and its "Why this Mass", and the
   * Propers page's notice. `runtime` stands for the page state they read. */
  const runtime = { structure: null, ordinary: null, mode: 'read' };
  let dayPage = null;
  function dayReader() {
    if (!dayPage) {
      dayPage = pages.slicePage(realm, 'liturgy/day-reader.js', [
        ['  const MONTHS = [', '\n  ];'],
        ['  const WEEKDAY_NAMES = {', '\n  };'],
        ['  function longDate(iso, weekday) {', pages.FN],
        ['  function todayISO() {', pages.FN],
        ['  function modeLabel(mode) {', pages.FN],
        ['  function materialCoverageMessage(result) {', pages.FN],
        ['  function coverageMessage(result, detail) {', pages.FN],
        ['  function reasoningParagraph(lead, text, locus) {', pages.FN],
        ['  function reasoningSentence(text) {', pages.FN],
        ['  function reasoningRank(day) {', pages.FN],
        ['  function reasoningWinner(winner, rubrics) {', pages.FN],
        ['  function reasoningOther(candidate, lost, branch) {', pages.FN],
        ['  function reasoningOmitted(days) {', pages.FN],
        ['  function reasoningApparatus(branch, rubrics) {', pages.FN],
        ['  function resultHeading(row, structure) {', pages.FN],
        ['  function locationPrefix(branch, multiple) {', pages.FN],
        ['  function sourceDayChoice(branch, id) {', pages.FN],
        ['  function primaryDayChoice(result, branch) {', pages.FN],
        ['  function nearestProperLocation(location, events) {', pages.FN],
      ], {
        params: ['T', 'Model', 'runtime', 'window'],
        args: [T, M, runtime, { TriptychSourceChoiceControls: ChoiceControls }],
        returns: ['longDate', 'todayISO', 'coverageMessage', 'reasoningApparatus', 'resultHeading', 'locationPrefix', 'primaryDayChoice', 'nearestProperLocation'],
      });
    }
    return dayPage;
  }
  let propersPage = null;
  function propersReader(editionName) {
    if (!propersPage) {
      propersPage = pages.slicePage(realm, 'liturgy/propers-reader.js', [
        ['  function recensionContext(structure, mass) {', pages.FN],
        ['  function materialCoverageMessage(result) {', pages.FN],
        ['  function coverageMessage(result, mass, structure, detail) {', pages.FN],
      ], {
        params: ['T', 'runtime', 'editionName'],
        args: [T, runtime, editionName],
        returns: ['coverageMessage'],
      });
    }
    return propersPage;
  }

  const held = new Map();
  function data(relative) {
    if (!held.has(relative)) {
      const value = realm.read(relative);
      if (value === undefined) throw new Error(relative + ' is not published here');
      held.set(relative, value);
    }
    return held.get(relative);
  }
  const optional = (relative) => { try { return data(relative); } catch (error) { return null; } };

  function bibles() { return data('bibles.json').bibles; }
  function bibleFor(id) {
    const all = bibles();
    // The declared default, never manifest order (reader-state.js:1157-1165).
    const found = all.find((one) => one.id === (id || C.DEFAULT_BIBLE_ID));
    if (!found) throw new Error('the Bible ' + id + ' is not offered by bibles.json');
    return found;
  }
  function structure(calendar, roots) {
    const row = data('structure/propers/index.json').missals.find((one) => one.id === calendar);
    const path = row && row.reader_index ? Payload.indexPath(calendar, row)
      : Payload.structurePath(calendar, row);
    return Payload.hydrateSync({ structure: data(path), roots, load: data });
  }
  const ordinaryOf = (calendar) => optional('structure/ordinary/' + calendar + '.json');
  function properRitesOf(calendar) {
    const index = optional('structure/ordinary/index.json');
    const row = index && (index.calendars || []).find((one) => one.calendar === calendar);
    return (row && row.proper_rites_file && optional(row.proper_rites_file)) || ordinaryOf(calendar);
  }
  const ordinaryFor = (calendar, state) => (
    state.ordinary ? ordinaryOf(calendar) : (calendar === 'roman-1962' ? properRitesOf(calendar) : null)
  );

  function opening() {
    const rubrics = data('structure/rubrics/index.json');
    const calendar = data('structure/calendar/index.json');
    const propers = data('structure/propers/index.json');
    // Offered missals are the Propers manifest's: it lists only a missal that
    // contributes text of its own, as the page's Day control does.
    const offered = new Map((propers.missals || []).map((one) => [one.id, one]));
    const ordinaries = (optional('structure/ordinary/index.json') || {}).calendars || [];
    return {
      calendars: (rubrics.calendars || []).filter((one) => offered.has(one.id || one.calendar)).map((one) => ({
        id: one.id || one.calendar, edition: T.missalLabel(one), short: T.missalLabel(one, true), code: one.code,
        qualification: offered.get(one.id || one.calendar).edition_qualification || null,
        occasions: (ordinaries.find((row) => row.calendar === (one.id || one.calendar)) || {}).occasions || [],
      })),
      propersCalendars: (propers.missals || []).map((one) => ({
        id: one.id, edition: T.missalLabel(one), short: T.missalLabel(one, true),
        qualification: one.edition_qualification || null,
      })),
      advisory: rubrics.advisory || null,
      calendarAdvisory: calendar.advisory || null,
      span: calendar.span || null,
      territorial: Object.fromEntries((calendar.calendars || []).map((one) =>
        [one.calendar, one.territorial && one.territorial.note || null])),
      default: propers.default || null,
      defaultBible: C.DEFAULT_BIBLE_ID,
      defaultOrations: T.SOURCE_LANGUAGE,
      defaultOrdinaryLanguage: 'en', // page: day-reader.js:2441; propers-reader.js:485
      bibles: bibles().map((one) => ({ id: one.id, label: one.label, language: one.language,
        numbering: one.numbering, loci: one.loci, rights: one.rights })),
    };
  }

  function year(calendar, iso) { return data('structure/calendar/' + calendar + '/' + iso.slice(0, 4) + '.json'); }
  function rubricsOf(calendar) { return data('structure/rubrics/' + calendar + '.json'); }

  function derive(calendar, iso) {
    return M.derive({ date: iso, year: year(calendar, iso), rubrics: rubricsOf(calendar) });
  }

  // A confirmed dedication location uses the complete set of Common relations.
  function completeStructure(calendar) {
    const row = data('structure/propers/index.json').missals.find((one) => one.id === calendar);
    if (!row || !row.reader_index) return structure(calendar);
    return structure(calendar, data(Payload.indexPath(calendar, row)).masses.map((one) => one.key));
  }

  // A selected weekday-oration owner is read beside the day's own Masses.
  function dayRootsFor(derived, state) {
    return Payload.dayRoots(derived, state.mass, state.orationMass, state.ordinary ? ordinaryOf(derived.calendar) : null);
  }

  // Join the weekday readings only for a dated Mass. Like the Day reader,
  // keep the unmodified formulary available to date-independent Propers.
  function dayStructure(calendar, derived, roots = Payload.dayRoots(derived)) {
    return Memorials.prepare({
      structure: structure(calendar, roots), derived, hydrate: Payload.hydrate, load: data,
    });
  }

  function selectedDay(calendar, iso, state) {
    let derived = derive(calendar, iso);
    if (state.orationMass) derived = M.selectWeekdayOrations({
      derived, rubrics: rubricsOf(calendar), year: year(calendar, iso), structure: structure(calendar, dayRootsFor(derived, state)),
      territory: state.orationTerritory || state.territory || null, mass: state.mass || null, owner: state.orationMass,
    }).derived;
    if (state.dedicationAttestation) derived = M.selectDedicationAnniversary({
      derived, rubrics: rubricsOf(calendar), structure: completeStructure(calendar),
      territory: state.territory || state.dedicationAttestation.territory || null,
      mass: state.mass || null, formId: state.form || 'main', attestation: state.dedicationAttestation,
    }).derived;
    return derived;
  }

  function branchSummary(option) {
    const winner = option.winner;
    return {
      option: option.option || null,
      settled: option.settled,
      choiceRequired: Boolean(option.choiceRequired),
      choice: option.choice || null,
      conditions: option.conditions || [],
      winner: winner ? {
        key: winner.key || null, name: winner.name, nature: winner.nature, class: winner.class || null, grade: winner.grade || null,
        row: winner.row, rowLabel: winner.rowLabel, basisLabel: winner.basisLabel, locus: winner.locus,
        why: winner.why, optional: Boolean(winner.optional),
        formulary: winner.formulary ? { key: winner.formulary.key, kind: winner.formulary.kind,
          name: winner.formulary.name || null } : null,
      } : null,
      readable: (option.readable || []).map((one) => ({ key: one.key, label: one.label, state: one.state,
        why: one.why || null, locus: one.locus || null, disposition: one.disposition || null,
        ...(one.collect_only ? { collect_only: true } : {}) })),
      unsettled: (option.unsettled || []).map((one) => ({ what: one.what, why: one.why })),
      orations: option.orations || null,
      remarks: option.remarks || [],
    };
  }

  /* The month, one derive() a date: the same call the Day page makes. */
  function month(calendar, yearMonth) {
    if (!/^\d{4}-\d{2}$/.test(yearMonth)) throw new Error('a month is YYYY-MM');
    const days = [];
    for (let iso = yearMonth + '-01'; iso.slice(0, 7) === yearMonth; iso = M.shift(iso, 1)) {
      let result;
      try {
        result = derive(calendar, iso);
      } catch (error) {
        days.push({ date: iso, refused: String(error.message || error) });
        continue;
      }
      days.push({
        date: iso, season: result.season, week: result.week,
        branches: result.options.map((option) => {
          const unsettled = option.unsettled || [];
          const weekdayOrationOpen = Boolean(
            !option.settled && !option.winner && unsettled.length > 0 &&
            unsettled.every((item) => item.scope === 'oration-owner')
          );
          const readable = option.readable || [];
          const preview = option.winner ? option.winner.name
            : (readable.length === 1 ? readable[0].label
              : (readable.length > 1 ? readable.map((r) => r.label).join(' / ') : null));
          return {
            option: option.option || null, settled: option.settled, choiceRequired: Boolean(option.choiceRequired),
            weekdayOrationOpen,
            preview,
            winner: option.winner ? { name: option.winner.name, nature: option.winner.nature,
              class: option.winner.class || null, grade: option.winner.grade || null, rowLabel: option.winner.rowLabel } : null,
          };
        }),
      });
    }
    return { calendar, month: yearMonth, days };
  }

  /* --- rendering one proper, as the reader renders it -------------------- */

  function sourceIndex(event) {
    const hook = (event.sourceHooks || []).find((one) => one.kind === 'proper-structure');
    const match = hook && /\/(\d{3})$/.exec(hook.id);
    return match ? Number(match[1]) - 1 : null;
  }

  function sourceProper(event, owner) {
    const hook = (event.sourceHooks || []).find((one) => one.kind === 'proper-structure');
    const match = hook && /^([^/]+)\/([^/]+)\/(\d{3})$/.exec(hook.id);
    const mass = match && match[1] === owner.calendar && (owner.masses || []).find((row) => row.key === match[2]);
    return mass && (mass.propers || [])[Number(match[3]) - 1] || null;
  }

  function relatedReadings(label, comparison, historical, bibleId) {
    const targets = [];
    if (comparison) targets.push({label: label + ' · ' + comparison.edition_short + ' · related Latin text',
      readerUrl: 'index.html#' + T.sourceComparisonHash(comparison, bibleId)});
    for (const witness of historical || []) {
      targets.push({label: label + ' · ' + witness.edition_label + ' · historical text',
        passage: witness.passage_id, edition: witness.edition_id});
    }
    return targets;
  }

  function renderedProper(event, mass, owner, bible, fragments, state) { // day-reader.js:1834
    const proper = sourceProper(event, owner);
    if (!proper) return { blocks: [], problem: 'no published proper stands at ' + event.id };
    if (T.isPlaceholder(proper)) return { blocks: [], placeholder: true };
    const section = T.renderProper(proper, bible, fragments, {
      numbering: owner.numbering || null,
      orations: state.orations,
      sourceLocalActorScope: state.sourceLocal1970 && state.sourceLocalActorTarget === event.id ? 'source-local-1970' : null,
      textDisplay: state.textDisplay || 'selected',
      translationWitness: state.witness || null,
      heading: 'h3',
      cycle: event.selected && event.selected.cycle || null,
      frameNote: event.seat && event.seat.frameNote,
      partName: event.of_name && event.editionSlotLabel, partOf: event.of_name || null,
      lessonPreparation: event.seat && event.seat.lessonPreparation,
      unsaid: event.unsaid || null,
      orationGroups: event.orationGroups || null, executionSource: event.executionSource || null, nameExecution: event.nameExecution || null,
      conclusionExecution: event.conclusionExecution || null, sourceLocalActorOffer: event.sourceLocalActorOffer || null, orationContext: event.orationContext || null, eventId: event.id, structure: owner,
    });
    const offer = event.sourceLocalActorOffer;
    const languages = state.textDisplay === 'latin-and-selected' ? [...new Set(['la', state.orations])] : [state.orations];
    const available = offer && offer.scope === 'source-local-1970' && offer.state === 'available' &&
      languages.every(language => offer.languages[language] && offer.languages[language].state === 'source-derived-complete');
    const consultedRows = [proper, ...(event.orationGroups || []).flatMap(group => (group.members || [])
      .filter(member => member.id !== event.id).map(member => sourceProper(member, owner)).filter(Boolean))];
    const related = consultedRows.flatMap(row => relatedReadings(row.name, row.source_comparison, row.historical_sources, bible.id));
    const consultations = [...consultedRows.flatMap(row => [...(row.witness_readings || []), ...(row.historical_sources || [])]),
      proper.source_consultation, proper.published_english_source, proper.published_latin_source]
      .filter((source, i, all) => source && !all.slice(0, i).some(other => other && other.url === source.url));
    const seenRefs = new Set();
    const citations = [];
    for (const cite of T.citationsOf({ propers: [proper] })) {
      const ref = (cite && (cite.ref || (cite.book && cite.chapter ? `${cite.book} ${cite.chapter}` : ''))) || '';
      if (ref && !seenRefs.has(ref)) {
        seenRefs.add(ref);
        citations.push({ ref, book: cite.book || null, chapter: cite.chapter || null });
      }
    }
    return { blocks: realm.dom.read(section), ...(consultations.length ? {sourceConsultations: consultations} : {}),
      ...(related.length ? {relatedReadings: related} : {}),
      ...(citations.length ? {citations} : {}),
      sourceLocalActorChoice: offer ? {
      scope: offer.scope, target: offer.target, available: Boolean(available),
      selected: Boolean(state.sourceLocal1970 && state.sourceLocalActorTarget === event.id),
    } : null };
  }

  function seat(event) {
    const one = event.seat;
    return one ? { id: one.id || null, anchor: one.anchor || null, where: one.where || null,
      locus: one.locus || null, placement: one.placement || null, region: one.region || null,
      basis: one.basis || null } : null;
  }

  /* The very selected Ordinary witness, set by the same owner as the page. */
  function januaryBlocks(prayer, selected, state) {
    return realm.dom.read(T.renderJanuaryPrayer(prayer, selected, {
      languages: {orations: state.orations}, textDisplay: state.textDisplay
    }));
  }

  function renderedOrdinary(element, selected, ordinary, state, context, dated) {
    if (!element) return [];
    realm.script('liturgy/ordinary-seating.js');
    globalThis.LiturgyReaderStateAdapters = A;
    // day.js is the production Ordinary presenter.
    realm.script('liturgy/day.js');
    const renderer = globalThis.TriptychOrdinaryRenderer;
    renderer.configure({ ordinaryLang: selected.language || state.ordinaryLang || state.orations,
      textDisplay: state.textDisplay || 'selected', variants: state.variants || {}, why: false,
      dated: dated });
    if (state.textDisplay === 'latin-and-selected') {
      return realm.dom.read(renderer.renderElement(element, ordinary, undefined, context));
    }
    const held = selected.availability === 'held' && (element.translations || []).find((row) =>
      row.lang === selected.language && row.text === selected.text &&
      (row.source_id || row.source || null) === (selected.sourceId || null));
    return realm.dom.read(renderer.renderElement(element, ordinary, {
      language: selected.language, held: held || null, selected: selected,
    }));
  }

  /* A proper choice as source-choice-controls.js presents it: its title, its
   * note, and each option by name, marked where adapting it fails. */
  function choiceProbe(state, adapt) {
    return (id, option) => {
      const request = ChoiceControls.adaptProperChoiceRequest(state, id, option, adapt);
      return {properChoices: request.properChoices,
        dropWitness: Boolean(state.languages.translationWitness && !request.languages.translationWitness)};
    };
  }

  function properChoice(event, probe) {
    const selected = event.selection && event.selection.option || null;
    return {
      title: T.properChoiceLabel(event),
      note: selected ? null // source-choice-controls.js renderProperChoice
        : (event.options || []).some((option) => option.omission) ? 'This may be said or left out.' : 'One of these is used.',
      options: (event.options || []).map((option) => {
        const row = {id: option.id, label: T.titleCase(String(option.id).replace(/[-_]+/g, ' '))};
        try { return Object.assign(row, {unavailable: false}, probe(event.id, option.id)); }
        catch (_error) { return Object.assign(row, {unavailable: true}); }
      }),
    };
  }

  async function events(result, calendar, mass, bible, state, ordinary, probe, day, owner = structure(calendar)) {
    if (state.sourceLocal1970) {
      const offered = [];
      function visit(event) {
        if (event.kind === 'proper-choice') {
          const selected = event.options.find(option => event.selection.state === 'selected' && option.id === event.selection.option);
          if (selected) selected.events.forEach(visit);
        } else if (event.kind === 'proper' && event.sourceLocalActorOffer) offered.push(event);
      }
      result.events.forEach(visit);
      const languages = state.textDisplay === 'latin-and-selected' ? [...new Set(['la', state.orations])] : [state.orations];
      const offer = offered.length === 1 && offered[0].sourceLocalActorOffer;
      if (calendar !== 'postconciliar' || !offer || offer.scope !== 'source-local-1970' || offer.state !== 'available' ||
          !languages.every(language => offer.languages[language] && offer.languages[language].state === 'source-derived-complete')) {
        throw new Error('No unique available source-local 1970 reading is offered for this selected material.');
      }
      state = Object.assign({}, state, {sourceLocalActorTarget: offered[0].id});
    }
    const lastGospel = (result.events || []).filter((event) => /^last-gospel\//.test(event.id))
      .map((event) => sourceProper(event, owner));
    const fragments = mass ? await T.fetchFragments(bible,
      T.citationsOf({ propers: (mass.propers || []).concat(lastGospel) }), state, bibles()) : null;
    const elements = T.ordinaryElementIndex(ordinary || {});
    const rite = {calendar, mass: mass && mass.key, formId: result.resolved?.form || 'main'};
    const sections = T.ordinarySectionIndex(ordinary);
    const groups = Seating.occasionGroups(ordinary);
    const out = [];
    for (const event of result.events || []) {
      const base = { id: event.id, kind: event.kind, slot: event.editionSlotLabel || null, seat: seat(event),
        selected: event.selected ? { kind: event.selected.kind, availability: event.selected.availability || null,
          cycle: event.selected.cycle || null,
          cycles: (event.selected.alternatives || []).map((one) => one.cycle).filter(Boolean) } : null };
      if (event.kind === 'january-prayer') {
        out.push(Object.assign(base, {blocks: januaryBlocks(event.prayer, event.januarySource, state)}));
      } else if (event.kind === 'proper') {
        out.push(Object.assign(base, renderedProper(event, mass, owner, bible, fragments, state)));
      } else if (event.kind === 'proper-choice') {
        const presented = properChoice(event, probe);
        out.push(Object.assign(base, {
          group: event.group, basis: event.choiceBasis || null,
          selection: event.selection || null, title: presented.title, note: presented.note,
          options: (event.options || []).map((option, index) => Object.assign({}, presented.options[index], {
            members: (option.events || []).map((member) =>
              Object.assign({ id: member.id, slot: member.editionSlotLabel || null }, renderedProper(member, mass, owner, bible, fragments, state))),
          })),
        }));
      } else if (event.kind === 'ordinary-section') {
        const key = String(event.id).replace(/^ordinary-section\//, '');
        const section = sections.get(key);
        out.push(Object.assign(base, { name: section ? section.name : key }));
      } else if (event.kind === 'ordinary-element') {
        const key = String(event.id).replace(/^ordinary-element\//, '');
        const source = elements.get(key);
        const element = source ? Seating.appointedFormularyElement(source, ordinary, rite, day) : null;
        const selected = event.selected || {};
        const statements = groups.filter((group) => group.elements.includes(key)).map((group) => group.text);
        out.push(Object.assign(base, {
          ...(statements.length ? {statements} : {}),
          blocks: renderedOrdinary(element, selected, ordinary, state, { calendar: calendar, formulary: mass && mass.key },
            Boolean(result.calendarResult)),
          ...(element && element.missal_witness_links ? {sourceLinks: element.missal_witness_links} : {}),
          element: element ? { key: element.key, kind: element.kind, name: element.name || null,
            speaker: element.speaker || null, latin_incipit: element.latin_incipit || null,
            locus: element.locus || null, variant: element.variant || null,
            absent: element.absent || null } : null,
          text: {
            language: selected.language || null, sourceId: selected.sourceId === undefined ? null : selected.sourceId,
            rights: selected.rights || null, relation: selected.relation || null,
            availability: selected.availability || null, absenceKey: selected.absenceKey || null,
            text: selected.text || null,
            turns: turnsOf(element, selected),
          },
        }));
      } else {
        out.push(base);
      }
    }
    return out;
  }

  /* The turns of the very translation the adapter selected, never another's. */
  function turnsOf(element, selected) {
    if (!element || !selected || !selected.language || selected.availability !== 'held') return [];
    const match = (element.translations || []).find((one) => one.lang === selected.language &&
      one.text === selected.text && (one.source_id || one.source || null) === selected.sourceId);
    return match && Array.isArray(match.turns) ? match.turns : [];
  }

  function variantApplicability(ordinary, probeFn) {
    const out = {};
    if (!ordinary || !probeFn) return out;
    for (const group of Seating.variantGroupsOf(ordinary)) {
      const byOption = {};
      for (const option of group.options || []) {
        const semanticKeys = [];
        let guarded = false;
        for (const section of ordinary.sections || []) {
          for (const element of section.elements || []) {
            const owns = (element.alternatives || []).some((alt) => alt.group === group.group && alt.option === option.id);
            if (owns || element.variant === option.id) {
              semanticKeys.push(element.key);
              if ((element.conditions && element.conditions.length) || element.applicability ||
                  (element.translations || []).some((t) => Object.prototype.hasOwnProperty.call(t, 'applicability') ||
                    (t.conditions && t.conditions.length))) {
                guarded = true;
              }
            }
          }
        }
        if (!guarded || !semanticKeys.length) continue;
        try {
          const candidate = probeFn(group.group, option.id);
          if ((candidate.ordinaryUnresolved || []).some((row) => semanticKeys.includes(row.element))) {
            byOption[option.id] = 'unresolved';
          } else if (!(candidate.events || []).some((row) => row.kind === 'ordinary-element' && semanticKeys.includes(row.id.replace(/^ordinary-element\//, '')))) {
            byOption[option.id] = 'inapplicable';
          } else {
            byOption[option.id] = 'applicable';
          }
        } catch (_error) {
          byOption[option.id] = 'unresolved';
        }
      }
      if (Object.keys(byOption).length) out[group.group] = byOption;
    }
    return out;
  }

  function ordinaryContext(ordinary, state, applicability, results) {
    if (!ordinary) return null;
    const missalMode = Boolean(state && state.ordinary);
    const appMap = applicability || {};
    return {
      title: ordinary.title || null, edition: ordinary.edition || null,
      advisory: missalMode ? (ordinary.advisory || null) : null,
      languages: ordinary.languages || [],
      variants: Seating.availableVariantGroups(ordinary, results).map((group) => {
        const groupApp = appMap[group.group] || {};
        return Object.assign({}, group, {
          options: (group.options || []).map((option) => (
            groupApp[option.id] ? Object.assign({}, option, { applicability: groupApp[option.id] }) : option
          )),
        });
      }),
      selection: Seating.selectionMap(ordinary, state && state.variants || {}),
      absences: (ordinary.absences || []).concat(ordinary.language_absences || []).map((one) => ({
        key: one.key, kind: one.kind || null, label: one.label || null, state: one.state || null,
        lang: one.lang || null })),
    };
  }

  function januaryPrayerReading(calendar, key, weekday, phase, options) {
    const mass = structure(calendar, key).masses.find((one) => one.key === key);
    const selected = mass && M.januaryPrayerSelection(mass.january_prayer_sources, weekday, phase);
    if (!selected) throw new Error('The January weekday and Epiphany phase are not available for this formulary');
    return {weekday: selected.weekday, label: selected.label, phase: selected.phase, rule_locus: selected.rule_locus,
      rule_url: selected.rule_url, latin_url: selected.latin_url, english_url: selected.english_url,
      latin_source_id: selected.latin_source_id, english_source_id: selected.english_source_id,
      english_locus: selected.english_locus, english_prayer_url: selected.english_prayer_url,
      english_prayer_locus: selected.english_prayer_locus, english_prayer_source_id: selected.english_prayer_source_id,
      english_prayer_rights_status: selected.english_prayer_rights_status, english_prayer_roles: selected.english_prayer_roles,
      prayers: selected.prayers.map((prayer) => ({
        role: prayer.role, blocks: januaryBlocks(prayer, selected, normal(options))
      }))};
  }

  function memorialPrayerForms(calendar, memorialId, role, groupId) {
    const memorial = structure(calendar, memorialId).masses.find((mass) => mass.key === memorialId);
    const source = memorial && memorial.memorial_prayer_sources;
    const group = source && source.roles.includes(role) && source.groups.find((one) => one.id === groupId);
    if (!group) throw new Error('The memorial does not authorize this prayer source');
    const common = structure(calendar, group.mass).masses.find((mass) => mass.key === group.mass);
    return group.form_ids.map((id) => {
      const form = common && common.forms && common.forms.find((one) => one.id === id);
      if (!form) throw new Error('The memorial prayer source names an unlisted Common form');
      return {id, name: form.name};
    });
  }

  function massContext(calendar, key, owner = structure(calendar, key)) {
    const mass = (owner.masses || []).find((one) => one.key === key) || null;
    if (!mass) return { mass: null, context: null };
    const recension = T.recensionContext(owner, mass, editionName);
    return {
      mass,
      context: {
        key: mass.key, name: mass.name, kind: mass.kind || null, season: mass.season || null,
        rank: mass.rank || null, registry: mass.registry || null,
        memorialPrayerSources: mass.memorial_prayer_sources || null,
        januaryWeekdays: mass.january_prayer_sources && mass.january_prayer_sources.weekdays
          .map((one) => ({weekday: one.weekday, label: one.label})) || null,
        forms: (mass.forms || []).map((one) => ({
          id: one.id, name: one.name, label: ChoiceControls.dayFormLabel(one), ordinal: one.ordinal
        })),
        textStatus: mass.text_status || null,
        uncompiled: T.massIsUncompiled ? Boolean(T.massIsUncompiled(mass)) : false,
        recension: recension && recension.notice || null,
        // Only a resolved form can supply selectable, event-scoped witnesses.
        witnesses: [],
        edition: owner.edition || null, editionShort: owner.edition_short || null,
        numbering: owner.numbering || null,
      },
    };
  }

  function request(entrance, calendar, state, bible) {
    const wantsOrdinary = Boolean(state.ordinary);
    const base = {
      schema: 'triptych-liturgy-reader-state/v1',
      entrance,
      edition: { id: calendar },
      bible: { id: bible.id, numbering: bible.numbering },
      languages: { orations: state.orations },
      requestedMode: wantsOrdinary ? 'missal' : 'read',
      textDisplay: state.textDisplay || 'selected',
      options: { ordinary: wantsOrdinary, legitimate: state.variants || {} },
      coverage: [], unresolvedChoices: [], sourceHooks: [],
    };
    if (wantsOrdinary) base.languages.ordinary = state.ordinaryLang || state.orations;
    if (state.witness) base.languages.translationWitness = state.witness;
    if (state.scriptureCompanion) base.scriptureCompanion = state.scriptureCompanion;
    if (state.alternative) base.alternative = { id: state.alternative };
    if (state.properChoices && Object.keys(state.properChoices).length) base.properChoices = state.properChoices;
    if (entrance === 'day' && state.orationMass) base.orationMass = state.orationMass;
    if (entrance === 'day' && state.orationTerritory) base.orationTerritory = state.orationTerritory;
    return base;
  }

  function normal(options) {
    const state = Object.assign({ orations: T.SOURCE_LANGUAGE }, options || {});
    if (state.sourceLocal1970 !== undefined && typeof state.sourceLocal1970 !== 'boolean') throw new Error('sourceLocal1970 must be an explicit boolean selection');
    if (!['la', 'en', 'es'].includes(state.orations)) throw new Error('orations are la, en or es');
    if (state.textDisplay && !['selected', 'latin-and-selected'].includes(state.textDisplay)) {
      throw new Error('text display is selected or latin-and-selected');
    }
    if (state.companion) {
      const companion = bibleFor(state.companion);
      if (companion.language !== T.SOURCE_LANGUAGE) throw new Error('the Scripture companion must be a held Latin Bible');
      state.scriptureCompanion = { id: companion.id, numbering: companion.numbering };
    }
    return state;
  }

  /* The same selected-Mass union the browser offers, including partial and
   * project-created witnesses. Corpus-wide manifests cannot answer this. */
  function witnessesFor(result, owner, state) {
    return T.executionWitnesses(result, T.coverageWitnesses(T.summarizeCoverage(T.selectedCoverageUnits(result, owner)), state.orations), state.orations);
  }

  /* Ask Study's production presenter to write its apparatus against semantic
   * event hosts. The terminal keeps this source-adjacent detail in a dialog;
   * no prose, coverage classification or source inference is recreated here. */
  function study(result, ordinary) {
    const fragment = document.createDocumentFragment();
    // dom.js intentionally has no browser layout; these are only the event
    // identities the production Study presenter attaches its own notes to.
    const container = T.el('div');
    (result.events || []).forEach((event) => {
      const host = T.el('section');
      host.dataset.semanticEventId = event.id;
      host.dataset.semanticLocation = event.id;
      container.appendChild(host);
    });
    fragment.appendChild(container);
    const attached = Study.attach({ result, fragment, contents: [] }).fragment;
    const elements = T.ordinaryElementIndex(ordinary || {});
    attached.querySelectorAll('.study-event').forEach((node) => {
      const id = node.dataset && node.dataset.studyEventId || '';
      const heading = node.querySelector('h3');
      if (heading && /^Study notes for ordinary-element\//.test(heading.textContent || '')) {
        const key = id.replace(/^ordinary-element\//, '');
        const elem = elements.get(key);
        const human = (elem && (elem.name || elem.latin_incipit)) ||
          key.split('/').pop().replace(/-/g, ' ').replace(/^\w/, (c) => c.toUpperCase());
        heading.textContent = 'Study notes for ' + human;
      }
    });
    return realm.dom.read(attached);
  }

  /* Read the very source disclosure printed beside each selected Proper.
   * Study expands it; normal reading preserves the browser's closed state. */
  function translationApparatus(result, owner, state) {
    const mass = (owner.masses || []).find((one) => one.key === resolvedKey(result));
    if (!mass) return [];
    const fragment = document.createDocumentFragment();
    function append(event, parentId) {
      const proper = sourceProper(event, owner);
      if (!proper) return;
      const host = T.el('aside', 'study-translation-event');
      host.dataset.studyEventId = parentId || event.id;
      let added = false;
      // Study opens the exact quotation disclosure produced by the shared
      // renderer. It does not copy an execution result or reconstruct a source.
      if (state.sourceLocal1970 && event.sourceLocalActorOffer) {
        const rendered = T.renderProper(proper, {}, null, {
          orations: state.orations, textDisplay: state.textDisplay || 'selected',
          translationWitness: state.witness || null,
          sourceLocalActorOffer: event.sourceLocalActorOffer,
          sourceLocalActorScope: 'source-local-1970',
        });
        const quotations = rendered.querySelectorAll('.source-local-actor-quotation');
        if (!quotations.length) throw new Error('The selected historical source quotation is unavailable in Study.');
        host.appendChild(T.el('h3', 'proper-name', proper.name || 'Proper'));
        quotations.forEach((quotation) => {
          quotation.setAttribute('open', '');
          host.appendChild(quotation);
        });
        added = true;
      }
      const cycle = event.selected && event.selected.cycle;
      const owners = [proper].concat((cycle ? [cycle] : T.cycleKeysOf(proper)).map((key) => T.cycleOf(proper, key)));
      owners.forEach((textOwner) => {
        const selected = T.orationFor(textOwner, state.orations, state.witness || null);
        if (!selected.source && !selected.caution && !selected.notice) return;
        host.appendChild(T.el('h3', 'proper-name', proper.name || 'Proper'));
        host.appendChild(T.translationCredits(selected));
        added = true;
      });
      if (added) fragment.appendChild(host);
    }
    (result.events || []).forEach((event) => {
      if (event.kind === 'proper') append(event, event.id);
      if (event.kind === 'proper-choice') (event.options || []).forEach((option) =>
        (option.events || []).forEach((member) => append(member, event.id)));
    });
    return realm.dom.read(fragment);
  }

  /* The parts only some Masses have, as asked for here or in a pasted address. */
  function occasions(state) {
    return Object.fromEntries(['sprinkling', 'lowMassPrayers'].filter((key) => state[key] === true).map((key) => [key, true]));
  }

  function branchRequest(calendar, iso, state, bible, branch, branches) {
    const asked = Object.assign(request('day', calendar, state, bible), {
      civilDate: iso, calendar: { id: calendar }, apparatus: { why: false, rubrics: true, ...occasions(state) },
    });
    if (state.mass) asked.selectedReadableFormulary = { id: state.mass };
    if (state.form) asked.form = state.form;
    if (state.territory) asked.calendar.territory = { id: branch.option };
    return A.dayBranchRequest(asked, branch, branches);
  }

  function gapStudy(gap) {
    const fragment = document.createDocumentFragment();
    for (const reason of gap.reasons) fragment.appendChild(T.el('p', null, reason));
    if (gap.basis) fragment.appendChild(T.el('p', null, gap.basis));
    if (gap.source) fragment.appendChild(T.el('p', null, gap.source.basis));
    return realm.dom.read(fragment);
  }

  function partialStudy(result) {
    if (!result.partialReading) return [];
    const reading = result.partialReading;
    const fragment = document.createDocumentFragment();
    if (reading.referral) fragment.appendChild(T.el('p', null, reading.referral.citation + ' · ' + reading.referral.basis));
    fragment.appendChild(T.el('p', null, reading.basis));
    for (const group of ChoiceControls.withheldPositions(reading)) {
      fragment.appendChild(T.el('h3', null, group.label));
      for (const basis of new Set(group.rows.map(row => row.basis))) fragment.appendChild(T.el('p', null, basis));
    }
    return realm.dom.read(fragment);
  }

  async function studyDay(calendar, iso, options) {
    const state = normal(options);
    const bible = bibleFor(state.bible);
    const derived = selectedDay(calendar, iso, state);
    const owner = await dayStructure(calendar, derived, dayRootsFor(derived, state));
    const ordinary = ordinaryFor(calendar, state);
    const branches = state.territory ? derived.options.filter((one) => one.option === state.territory) : derived.options;
    if (!branches.length) throw new Error('the requested territorial branch is not held');
    return branches.map((branch) => {
      const asked = branchRequest(calendar, iso, state, bible, branch, branches);
      const adapted = A.adaptDayReading({ request: asked, derived, structure: owner, rubrics: rubricsOf(calendar),
        ordinary, nameExecutionUse: options && options.nameExecutionUse || null });
      if (adapted.formularyGap) {
        return {option: branch.option || null, blocks: gapStudy(adapted.formularyGap)};
      }
      const choice = dayReader().primaryDayChoice(adapted, branch);
      if (choice) return {option: branch.option || null,
        blocks: realm.dom.read(T.el('p', 'candidate-choice-reason', choice.reason))};
      return { option: branch.option || null,
        blocks: partialStudy(adapted).concat(study(adapted, ordinary), translationApparatus(adapted, owner, Object.assign({}, state, {witness: asked.languages.translationWitness}))) };
    });
  }

  function studyPropers(calendar, key, options) {
    const state = normal(options);
    const bible = bibleFor(state.bible);
    const asked = Object.assign(request('propers', calendar, state, bible), {
      civilDate: null, formulary: { id: key },
    });
    if (state.form) asked.form = state.form;
    if (state.cycle) asked.cycle = state.cycle;
    const owner = structure(calendar, key);
    const ordinary = ordinaryFor(calendar, state);
    const result = A.adaptPropersReading({ request: asked, structure: owner, ordinary });
    if (result.formularyGap) return gapStudy(result.formularyGap);
    return partialStudy(result).concat(study(result, ordinary), translationApparatus(result, owner, state));
  }

  function common(result, adapted) {
    return Object.assign(result, {
      navigation: navigationFor(adapted),
      resolved: adapted.resolved || null,
      calendarResult: adapted.calendarResult || null,
      ...(adapted.precedingService ? {precedingService: Object.assign({}, adapted.precedingService,
        {readerUrl: ChoiceControls.precedingServiceHref(adapted.precedingService, adapted.request)})} : {}),
      ...(adapted.partialReading ? {partialReading: Object.assign({}, adapted.partialReading, {
        description: ChoiceControls.partialReadingDescription(adapted.partialReading, editionName),
        positions: ChoiceControls.withheldPositions(adapted.partialReading).map(group => Object.assign({}, group, {
          relatedReadings: group.rows.flatMap(row => relatedReadings(row.label, row.sourceComparison,
            row.historicalSources, adapted.request.bible.id)),
        })),
      })} : {}),
      coverage: adapted.coverage || [],
      ...(adapted.executionSourceCoverage ? {executionSourceCoverage: adapted.executionSourceCoverage} : {}),
      ...(adapted.nameExecutionCoverage ? {nameExecutionCoverage: adapted.nameExecutionCoverage} : {}),
      explicitAbsences: adapted.explicitAbsences || [],
      unresolvedChoices: (adapted.unresolvedChoices || []).map((one) => ({ id: one.id, reason: one.reason,
        options: (one.options || []).map((option) => ({ id: option.id, identity: option.identity || null })) })),
      januarySelection: adapted.januaryPrayers && {weekday: adapted.januaryPrayers.weekday,
        label: adapted.januaryPrayers.label, phase: adapted.januaryPrayers.phase,
        ruleLocus: adapted.januaryPrayers.rule_locus, ruleUrl: adapted.januaryPrayers.rule_url} || null,
      ordinaryUnresolved: adapted.ordinaryUnresolved || [],
    });
  }

  function navigationFor(result) {
    realm.script('liturgy/ordinary-seating.js');
    realm.script('liturgy/propers-events.js');
    realm.script('liturgy/day-compare.js');
    const events = globalThis.TriptychPropersEvents.create({
      getStructure: () => null, getOrdinary: () => null, navigate: () => {},
      sourceIndex, publicKeys: {}, legacyKeys: {},
    });
    const dayEntrance = result.entrance === 'day';
    const compare = dayEntrance ? globalThis.TriptychDayCompare : PropersCompare;
    const nearest = {};
    const maps = {};
    const backwards = {};
    const dimensions = dayEntrance ? ['recension'] : ['oration-language', 'lectionary-cycle',
      'reading-alternative', 'translation-witness', 'bible-edition'];
    for (const dimension of dimensions) {
      maps[dimension] = {};
      backwards[dimension] = {};
    }
    for (const event of result.events || []) {
      const location = { kind: 'event', id: event.id };
      nearest[event.id] = (dayEntrance ? dayReader().nearestProperLocation(location, result.events)
        : events.nearestProperLocation(location, result)).id || null;
      for (const dimension of dimensions) {
        const target = compare.compareLocation(location, result, dimension);
        maps[dimension][event.id] = target && target.id || null;
        if (target && target.id) backwards[dimension][target.id] = compare.fromCompareLocation(target, result).id || null;
      }
    }
    return { nearest, compare: maps, fromCompare: backwards };
  }

  /* The source-path control itself constructs and probes each candidate. Read
   * back its enabled choices and exact requests, rather than recreating the
   * relation's owned-choice tuple in a second consumer. */
  function sourcePathsFor(result, adapt) {
    if (!(result.sourcePathChoices || []).length) return [];
    realm.script('liturgy/source-choice-controls.js');
    const root = T.el('div');
    for (const event of result.events || []) {
      const host = T.el('section');
      host.dataset.semanticEventId = event.id;
      root.appendChild(host);
    }
    const candidates = new Map();
    globalThis.TriptychSourceChoiceControls.attachSourcePathChoices({
      T, root, result, state: result.request, prefix: '', navigate: () => {},
      adapt: (request) => {
        const next = adapt(request);
        for (const relation of result.sourcePathChoices) {
          const option = request.properChoices && request.properChoices[relation.id];
          if (option) candidates.set(relation.id + '/' + option, request.properChoices);
        }
        return next;
      },
    });
    return (result.sourcePathChoices || []).map((relation) => {
      const wrapper = root.querySelectorAll('.source-path-choice').find((node) => node.dataset.sourcePathChoice === relation.id);
      if (!wrapper) throw new Error('source reading path has no production control');
      return { id: relation.id, beforeEventId: relation.beforeEventId || null,
        selection: relation.selection, focusEventId: relation.focusEventId || null,
        blocks: realm.dom.read(wrapper), options: wrapper.querySelectorAll('input').map((radio) => ({
          id: radio.value, label: radio.parentNode.textContent, unavailable: Boolean(radio.disabled),
          properChoices: candidates.get(relation.id + '/' + radio.value) || null,
        })) };
    });
  }

  function editionName(id) {
    const row = (data('structure/rubrics/index.json').calendars || []).find((one) => (one.id || one.calendar) === id);
    return T.missalLabel(row);
  }

  function resolvedKey(adapted) {
    const formulary = adapted.resolved && adapted.resolved.formulary;
    return formulary && typeof formulary === 'object' ? formulary.id : formulary || null;
  }

  /* Where the feast is kept, in the page's words, over the day kept there. */
  function headingOf(branch) {
    return { label: ChoiceControls.regionWords(T, branch.option),
      title: T.titleText(branch.winner && branch.winner.name || 'No Mass is settled here') };
  }

  async function day(calendar, iso, options) {
    const state = normal(options);
    const bible = bibleFor(state.bible);
    const derived = selectedDay(calendar, iso, state);
    const owner = await dayStructure(calendar, derived, dayRootsFor(derived, state));
    const ordinary = ordinaryFor(calendar, state);
    const rubrics = rubricsOf(calendar);
    const page = dayReader();
    Object.assign(runtime, { structure: owner, ordinary, mode: state.ordinary ? 'missal' : 'read' });
    // Every held territorial branch, each read under its own territory, as the
    // page reads them (day-reader.js:1236-1243). A branch the reader names
    // narrows the reading to it.
    const named = state.territory
      ? derived.options.filter((one) => one.option === state.territory) : derived.options;
    if (state.territory && !named.length) throw new Error('no territorial branch ' + state.territory + ' holds on ' + iso);
    const multiple = named.length > 1;
    const rows = [];
    let applicability = null;
    for (const branch of named) {
      const asked = branchRequest(calendar, iso, state, bible, branch, named);
      const heading = multiple ? headingOf(branch) : null;
      let adapted;
      try {
        adapted = A.adaptDayReading({ request: asked, derived, structure: owner, rubrics: rubricsOf(calendar), ordinary, nameExecutionUse: options && options.nameExecutionUse || null });
      } catch (error) {
        // page: day-reader.js:1251-1262
        rows.push({ option: branch.option || null, heading, branch: branchSummary(branch),
          failed: 'This territorial result cannot be rendered. ' + String(error && error.message || error) +
            ' No locality, formulary, or liturgical text was substituted.' });
        continue;
      }
      const choice = page.primaryDayChoice(adapted, branch);
      if (choice && state.sourceLocal1970) throw new Error('Choose an exact formulary and form before selecting a historical source-local reading.');
      const properFormChoice = choice && /^proper-form:/.test(choice.id);
      const key = choice && !properFormChoice ? null : resolvedKey(adapted);
      const { mass, context } = key ? massContext(calendar, key, owner) : { mass: null, context: null };
      const row = {
        option: branch.option || null,
        prefix: page.locationPrefix(branch, multiple),
        heading,
        title: adapted.formularyGap && !branch.winner ? adapted.formularyGap.title
          : T.titleText(page.resultHeading({ branch, result: adapted }, owner)),
        branch: branchSummary(branch),
        mass: context,
        // withRecensionNotice, day-reader.js:195-198
        notice: adapted.formularyGap ? '' :
          [context && context.recension, page.coverageMessage(adapted)].filter(Boolean).join(' '),
        // day-reader.js:1712-1716
        unsettled: adapted.resolved && adapted.resolved.standing === 'unresolved'
          ? (branch.unsettled || []).map((one) => [one.what, one.why].filter(Boolean).join(': ')) : [],
        reasoning: realm.dom.read(page.reasoningApparatus(branch, rubrics)),
      };
      common(row, adapted);
      row.missalWitnessLinks = T.missalWitnessLinks(mass, adapted.resolved && adapted.resolved.form);
      if (adapted.formularyGap) {
        row.formularyGap = adapted.formularyGap;
        if (context) row.title = context.name;
        if (row.heading) row.heading.title = row.title;
        row.events = [];
        row.sourcePaths = [];
        rows.push(row);
        continue;
      }
      if (row.heading && adapted.resolved) row.heading.title = row.title;
      if (choice) {
        // The page presents a reading or celebration choice before its body.
        // Retain its source ID so the terminal's chooser selects the same Mass.
        row.primaryDayChoice = choice.id;
        row.title = properFormChoice ? context.name
          : choice.id === 'calendar-reading' ? 'Choose a formulary to read' : 'Choose a formulary';
        row.resolved = properFormChoice ? adapted.resolved : null;
        row.events = [];
        row.sourcePaths = [];
        row.navigation = navigationFor(Object.assign({}, adapted, {events: []}));
        rows.push(row);
        continue;
      }
      if (context && context.memorialPrayerSources) {
        if (branch.season) context.memorialPrayerSources = Object.assign({}, context.memorialPrayerSources, {
          groups: context.memorialPrayerSources.groups.filter((group) => !group.season ||
            (group.season === 'outside-easter' ? branch.season !== 'easter' : group.season === branch.season))
        });
        const source = M.memorialFeriaPrayerSources({mass, branch, structure: owner, rubrics});
        const feria = source && owner.masses.find((one) => one.key === source.mass);
        if (feria) {
          row.memorialFeria = {mass: feria.key, name: feria.name, locus: source.locus, owners: source.options,
            roles: (feria.propers || []).map((proper) => proper.name)
              .filter((name) => context.memorialPrayerSources.roles.includes(name))};
          const prayers = M.januaryWeekdayPrayers({mass: feria, derived, branch});
          if (prayers) row.memorialFeria.january = {weekday: prayers.weekday, phase: prayers.phase};
        }
      }
      row.orationChoices = M.weekdayOrationChoices({derived, rubrics, structure: owner,
        territory: branch.option, mass: asked.selectedReadableFormulary && asked.selectedReadableFormulary.id || null});
      row.dedicationChoices = M.dedicationAnniversaryChoices({derived, rubrics, structure: owner,
        territory: branch.option, mass: asked.selectedReadableFormulary && asked.selectedReadableFormulary.id || null, formId: asked.form || 'main'});
      row.dedicationSelection = adapted.dedicationSelection || null;
      if (row.dedicationSelection) row.notice += ' Celebration location stated: ' + row.dedicationSelection.label +
        ' · ' + row.dedicationSelection.locus + '.';
      row.orationSelection = adapted.orationSelection || null;
      if (row.orationSelection) {
        const prayerMass = owner.masses.find((one) => one.key === row.orationSelection.owner);
        row.orationWitnessLinks = T.missalWitnessLinks(prayerMass, 'main');
      }
      if (row.orationSelection) row.notice += ' Prayers from ' + row.orationSelection.label +
        ' · ' + row.orationSelection.locus + '. Other permitted choices are not yet available here; missing texts remain marked.';
      const branchState = Object.assign({}, state, {witness: asked.languages.translationWitness || null});
      if (context) context.witnesses = witnessesFor(adapted, owner, branchState);
      row.sourcePaths = sourcePathsFor(adapted, (next) => A.adaptDay({
        request: next, derived, structure: owner, ordinary, rubrics,
      }));
      const probe = choiceProbe(asked, request => A.adaptDayReading({request, derived, structure: owner, ordinary, rubrics}));
      row.events = await events(adapted, calendar, mass, bible, branchState, ordinary, probe,
        { date: derived.date, anchors: derived.liturgicalYear && derived.liturgicalYear.anchors || null }, owner);
      row.ordinaryWitnessLinks = T.ordinaryWitnessLinks(ordinary, adapted.events);
      const framed = adapted.events.some(event => event.kind === 'ordinary-section' || event.kind === 'ordinary-element');
      if (state.ordinary && ordinary && framed) {
        const branchApplicability = variantApplicability(ordinary, (group, optionId) => {
          const options = Object.assign({}, asked.options, {
            legitimate: Object.assign({}, asked.options.legitimate, {[group]: optionId})
          });
          return A.adaptDay({request: Object.assign({}, asked, {options}), derived, structure: owner, rubrics, ordinary});
        });
        if (multiple) row.ordinaryVariants = ordinaryContext(ordinary, state, branchApplicability, [adapted]).variants;
        else applicability = branchApplicability;
      }
      rows.push(row);
    }
    return {
      entrance: 'day', calendar, date: iso, multiple,
      longDate: page.longDate(derived.date, derived.weekday),
      // day-reader.js:1679-1681
      title: multiple ? 'Held territorial branches' : (rows[0] && rows[0].title) || 'No day is settled here',
      day: {
        weekday: derived.weekday, season: derived.season, week: derived.week,
        edition: derived.edition, advisory: derived.advisory || null,
        dayAdvisory: derived.dayAdvisory || null, sourceAdvisory: derived.sourceAdvisory || null,
        year: derived.liturgicalYear ? { label: derived.liturgicalYear.label,
          lectionary: derived.liturgicalYear.lectionary || null,
          unresolved: derived.liturgicalYear.unresolved || [] } : null,
        branches: derived.options.map(branchSummary),
      },
      bible: { id: bible.id, label: bible.label, language: bible.language, numbering: bible.numbering },
      state, ordinary: ordinaryContext(ordinary, state, applicability, rows), rows,
    };
  }

  async function votiveChant(calendar, key, id, options) {
    const {mass} = massContext(calendar, key);
    const chant = (mass && mass.off_date_chants || []).find(one => one.id === id);
    if (!chant) throw new Error('No source-qualified votive chant at this position');
    if (!chant.common) return {chant, blocks: []};
    const state = normal(options);
    const bible = bibleFor(state.bible);
    const owner = structure(calendar, chant.common.mass);
    const donor = owner.masses.find(one => one.key === chant.common.mass);
    const proper = donor && donor.propers[chant.common.index];
    if (!proper || proper.name !== chant.role) throw new Error('The registered Common chant is unavailable');
    const fragments = await T.fetchFragments(bible, T.citationsOf({propers: [proper]}), state, bibles());
    const section = T.renderProper(proper, bible, fragments, {
      numbering: owner.numbering, orations: state.orations, textDisplay: state.textDisplay, heading: 'h3'
    });
    return {chant, blocks: realm.dom.read(section)};
  }

  async function propers(calendar, key, options) {
    const state = normal(options);
    const bible = bibleFor(state.bible);
    const owner = structure(calendar, key);
    const found = (owner.masses || []).find((one) => one.key === key);
    if (!found) throw new Error('no Mass ' + key + ' in ' + calendar);
    const ordinary = ordinaryFor(calendar, state);
    const asked = Object.assign(request('propers', calendar, state, bible), {
      civilDate: null, formulary: { id: key, type: found.kind || null },
    });
    if (state.form) asked.form = state.form;
    if (state.cycle) asked.cycle = state.cycle;
    const adapted = A.adaptPropersReading({ request: asked, structure: owner, ordinary });
    const { mass, context } = massContext(calendar, key);
    Object.assign(runtime, { structure: owner, ordinary, mode: state.ordinary ? 'missal' : 'read' });
    let applicability = null;
    if (state.ordinary && ordinary && !adapted.formularyGap && !adapted.partialReading) {
      applicability = variantApplicability(ordinary, (group, optionId) => {
        const nextAsked = Object.assign({}, asked, {
          options: Object.assign({}, asked.options, {
            legitimate: Object.assign({}, asked.options.legitimate, { [group]: optionId }),
          }),
        });
        return A.adaptPropers({ request: nextAsked, structure: owner, ordinary });
      });
    }
    const result = {
      entrance: 'propers', calendar, key,
      votiveChants: mass.off_date_chants || [],
      bible: { id: bible.id, label: bible.label, language: bible.language, numbering: bible.numbering },
      state, mass: context, ordinary: ordinaryContext(ordinary, state, applicability, [adapted]),
      // the page's own notice, recension first (propers-reader.js:783-795)
      notice: adapted.formularyGap ? context.recension || '' : propersReader(editionName).coverageMessage(adapted, mass, owner) || '',
    };
    common(result, adapted);
    result.missalWitnessLinks = T.missalWitnessLinks(mass, adapted.resolved && adapted.resolved.form);
    if (adapted.formularyGap) {
      result.formularyGap = adapted.formularyGap;
      result.events = [];
      result.sourcePaths = [];
      return result;
    }
    result.sourcePaths = sourcePathsFor(adapted, (next) => A.adaptPropers({ request: next, structure: owner, ordinary }));
    context.witnesses = witnessesFor(adapted, owner, state);
    result.cycles = PropersCompare.heldCycles(owner, asked);
    result.comparisonOffers = adapted.partialReading ? [] : comparisonOffers(owner, asked, adapted);
    const probe = choiceProbe(asked, request => A.adaptPropersReading({request, structure: owner, ordinary}));
    result.events = await events(adapted, calendar, mass, bible, state, ordinary, probe);
    result.ordinaryWitnessLinks = T.ordinaryWitnessLinks(ordinary, adapted.events);
    return result;
  }

  function comparisonOffers(owner, asked, adapted) {
    const languages = ['la'].concat((owner.coverage && owner.coverage.languages || []).map((row) => row.lang));
    return [
      { dimension: 'oration-language', label: 'Oration languages',
        options: [...new Set(languages)].map((id) => ({ id, label: T.languageName(id) })) },
      { dimension: 'lectionary-cycle', label: 'Lectionary cycles',
        options: PropersCompare.heldCycles(owner, asked).map((id) => ({ id, label: 'Cycle ' + id })) },
      { dimension: 'reading-alternative', label: 'Source reading alternatives',
        options: PropersCompare.heldAlternatives(adapted) },
      { dimension: 'translation-witness', label: 'Translation witnesses',
        options: PropersCompare.heldWitnesses(owner, asked, A, T) },
      { dimension: 'bible-edition', label: 'Bible editions',
        options: bibles().map((one) => ({ id: one.id, label: one.label })) },
    ].filter((one) => one.options.length > 1);
  }

  /* All five production Propers comparison dimensions, with both peers
   * explicitly supplied. The production builder owns selection and pairing. */
  async function comparePropers(calendar, key, options, selection) {
    const state = normal(options);
    if (state.sourceLocal1970) throw new Error('This historical source-local reading has no equivalent comparison or reader URL. Return to the unchanged quotation first.');
    const bible = bibleFor(state.bible);
    const owner = structure(calendar, key);
    const wanted = selection || {};
    const asked = Object.assign(request('propers', calendar, state, bible), {
      civilDate: null, formulary: { id: key, type: ((owner.masses || []).find((one) => one.key === key) || {}).kind || null }, requestedMode: 'compare',
      options: { ordinary: false, legitimate: {} },
    });
    delete asked.languages.ordinary;
    if (state.form) asked.form = state.form;
    if (state.cycle) asked.cycle = state.cycle;
    const initial = A.adaptPropers({ request: Object.assign({}, asked, { requestedMode: 'read' }), structure: owner });
    const offer = comparisonOffers(owner, asked, initial).find((one) => one.dimension === wanted.dimension);
    if (!offer || wanted.primary === wanted.peer ||
        ![wanted.primary, wanted.peer].every((id) => offer.options.some((one) => one.id === id))) {
      throw new Error('choose two distinct held peers for a supported Propers comparison');
    }
    const sides = [wanted.primary, wanted.peer].map((id) => ({ id, edition: { id: calendar }, formulary: { id: key } }));
    if (wanted.dimension === 'oration-language') {
      asked.languages.orations = wanted.primary;
      delete asked.languages.translationWitness;
      sides.forEach((side) => { side.languages = { orations: side.id }; });
    } else if (wanted.dimension === 'translation-witness') {
      asked.languages.translationWitness = wanted.primary;
      sides.forEach((side) => { side.languages = { orations: state.orations, translationWitness: side.id }; });
    } else if (wanted.dimension === 'lectionary-cycle') {
      asked.cycle = wanted.primary;
      delete asked.languages.translationWitness;
      sides.forEach((side) => { side.cycle = side.id; });
    } else if (wanted.dimension === 'reading-alternative') {
      asked.alternative = { id: wanted.primary };
      delete asked.languages.translationWitness;
      sides.forEach((side) => { side.alternative = { id: side.id }; });
    } else {
      asked.bible = { id: bibleFor(wanted.primary).id, numbering: bibleFor(wanted.primary).numbering };
      sides.forEach((side) => { const one = bibleFor(side.id); side.bible = { id: one.id, numbering: one.numbering }; });
    }
    asked.comparison = { dimension: wanted.dimension, anchor: { correspondingFormulary: key }, sides };
    ['liturgy/reader-state.js', 'liturgy/reader-comparison.js', 'liturgy/reader-compare-view.js'].forEach(realm.script);
    const built = await PropersCompare.build({ state: asked, structure: owner, Adapters: A,
      Comparison: globalThis.LiturgyReaderComparison, View: globalThis.LiturgyReaderCompareView,
      T, bibles: bibles(), isCurrent: () => true });
    return { title: offer.label, dimension: wanted.dimension, calendarResult: null, request: asked,
      lead: realm.dom.read(built.rendered.fragment.firstChild),
      sections: built.rendered.contents.map((one) => ({ id: one.id, label: one.label, blocks: realm.dom.read(one.element) })),
      selection: wanted, blocks: realm.dom.read(built.rendered.fragment), semantic: PropersCompare.summary(built.view) };
  }

  /* Day Compare, as day-compare.js builds it: each missal resolves the date
   * on its own calendar, and the page's comparison pairs their slots and its
   * view sets them; the terminal reads back what that view writes. */
  async function compare(primary, peer, iso, options) {
    const state = normal(options);
    if (state.sourceLocal1970) throw new Error('This historical source-local reading has no equivalent comparison or reader URL. Return to the unchanged quotation first.');
    if (state.dedicationAttestation) {
      return {refused: 'Clear the stated celebration location before comparing calendars; confirm it again when returning to this Mass.', territories: []};
    }
    ['liturgy/reader-state.js', 'liturgy/reader-comparison.js', 'liturgy/reader-compare-view.js',
      'liturgy/source-choice-controls.js', 'liturgy/day-compare.js'].forEach(realm.script);
    const D = globalThis.TriptychDayCompare;
    const bible = bibleFor(state.bible);
    const offered = new Set((data('structure/propers/index.json').missals || []).map((one) => one.id));
    const missals = (data('structure/rubrics/index.json').calendars || [])
      .filter((one) => offered.has(one.id || one.calendar))
      .map((one) => ({ id: one.id || one.calendar, edition: one.edition, label: one.edition_short }));
    const derived = derive(primary, iso);
    const peerDerived = derive(peer, iso);
    const territories = D.territoryCodes(derived, peerDerived);
    const places = Object.fromEntries(territories.map((id) => [id, D.placeWords(T, id)]));
    if (territories.length && territories.indexOf(state.territory || 'universal') < 0) {
      return { refused: 'On this day a feast is kept on one date in some places and on another in others. '
        + 'Choose a place first.', territories, places };
    }
    const asked = Object.assign(request('day', primary, state, bible), {
      civilDate: iso, calendar: { id: primary }, requestedMode: 'compare',
      apparatus: { why: false, rubrics: true },
      options: { ordinary: false, legitimate: {} },
      comparison: {
        dimension: 'recension',
        anchor: { civilDate: iso, territorialContext: state.territory || 'universal' },
        sides: [primary, peer].map((id) => ({ id, edition: { id }, calendar: { id } })),
      },
    });
    let built;
    try {
      built = await D.build({
        // Reuse both resolved days as the page does. Reopening the peer here
        // would request the site's packed year from the logical JSON reader.
        state: asked, derived, peerDerived, rubrics: rubricsOf(primary), offerChoices: true,
        structures: {
          [primary]: await dayStructure(primary, derived),
          [peer]: await dayStructure(peer, peerDerived),
        },
        load: (where) => Promise.resolve(data(where)), Model: M, Adapters: A, T,
        bibles: bibles(), missals, isCurrent: () => true,
      });
    } catch (error) {
      return { refused: String(error && error.message || error), territories, places };
    }
    // The page asks which Mass; here each missal is read on its own instead.
    if (built.open) {
      const named = built.open.map((id) => T.missalLabel(missals.find((one) => one.id === id), true));
      return { refused: (named.length > 1 ? 'Both missals have' : 'The ' + named[0] + ' has')
        + ' more than one Mass on this day, and Compare cannot ask here which one you mean. '
        + 'Read the day in each missal on its own to choose, or compare it on the website.', territories, places };
    }
    const view = built.view;
    const editions = view.sides.map((side) => {
      const row = missals.find((one) => one.id === side.result.resolved.edition);
      return T.missalLabel(row);
    });
    const unavailable = view.units.some((unit) => unit.sides.some((cell) => cell.status === 'text-unavailable'));
    return {
      title: 'Two missals, side by side', // day-compare.js, showTitle
      longDate: dayReader().longDate(built.derived[0].date, built.derived[0].weekday),
      // day-compare.js:219-222
      metadata: editions.join(' · ') + ' · ' + places[view.anchor.territorialContext] + ' · ' +
        T.languageName(state.orations) + ' orations',
      // day-compare.js:224-226
      notice: unavailable
        ? 'Some texts are not here in one of the two missals. Each is named below.' : '',
      blocks: realm.dom.read(built.rendered.fragment),
      request: asked,
      lead: realm.dom.read(built.rendered.fragment.firstChild),
      sections: built.rendered.contents.map((one) => ({ id: one.id, label: one.label, blocks: realm.dom.read(one.element) })),
      territories, places,
    };
  }

  /* Canonical links use the same validator, URL vocabulary and serializer as
   * the website. No terminal-only query grammar is introduced. */
  async function readerUrl(entrance, calendar, anchor, options, comparison) {
    const state = normal(options);
    if (state.sourceLocal1970) throw new Error('This historical source-local reading has no equivalent comparison or reader URL. Return to the unchanged quotation first.');
    if (state.dedicationAttestation) {
      throw new Error('The stated celebration location is not carried in a reader link. Clear it before sharing; the location must be confirmed again when opening the link.');
    }
    const bible = bibleFor(state.bible);
    let asked;
    if (comparison) {
      const built = entrance === 'day'
        ? await compare(calendar, comparison.peer, anchor, state)
        : await comparePropers(calendar, anchor, state, comparison);
      if (built.refused) throw new Error(built.refused);
      asked = built.request;
    } else {
      asked = request(entrance, calendar, state, bible);
      if (entrance === 'day') {
        if (state.territory) throw new Error('the browser Read route shows all territorial branches; this narrowed view has no equivalent URL');
        asked.civilDate = anchor;
        asked.calendar = { id: calendar };
        asked.apparatus = { why: false, rubrics: state.rubrics !== false, ...occasions(state) };
        if (state.mass) asked.selectedReadableFormulary = { id: state.mass };
        if (state.form) asked.form = state.form;
        // Validation follows the same independent territorial adaptations as Day.
        const derived = selectedDay(calendar, anchor, state);
        const owner = await dayStructure(calendar, derived, dayRootsFor(derived, state));
        for (const branch of derived.options) {
          const branchRequest = A.dayBranchRequest(asked, branch, derived.options);
          A.adaptDayReading({ request: branchRequest, derived, structure: owner, rubrics: rubricsOf(calendar),
            ordinary: ordinaryFor(calendar, state) });
        }
      } else {
        const owner = structure(calendar, anchor);
        const mass = (owner.masses || []).find((one) => one.key === anchor);
        if (!mass) throw new Error('the requested formulary is not held');
        asked.civilDate = null;
        asked.formulary = { id: anchor, type: mass.kind || null };
        if (state.form) asked.form = state.form;
        if (state.cycle) asked.cycle = state.cycle;
        A.adaptPropersReading({ request: asked, structure: owner, ordinary: ordinaryFor(calendar, state) });
      }
    }
    if (state.location) asked.semanticLocation = { eventId: state.location };
    const checked = C.validateReaderState(asked);
    if (!checked.ok) throw new Error(checked.errors.map((one) => one.message).join('; '));
    const hash = C.serializeLegacy({ ok: true, state: asked,
      legacy: { variants: comparison ? {} : state.variants || {},
        unknown: state.urlLegacy && state.urlLegacy.unknown || [], inert: state.urlLegacy && state.urlLegacy.inert || [] } });
    return 'liturgy/' + C.CANONICAL_ROUTES[entrance].canonical + hash;
  }

  async function openReaderLink(value, currentEntrance) {
    const url = new URL(value, 'https://lectern.invalid/liturgy/' + C.CANONICAL_ROUTES[currentEntrance].canonical);
    if (url.searchParams.has('data') || url.searchParams.has('missals')) {
      throw new Error('this terminal reads the published checkout data; a custom browser data root cannot be substituted');
    }
    const basename = url.pathname.slice(url.pathname.lastIndexOf('/') + 1);
    const entrance = basename === '' && /\/liturgy\/$/.test(url.pathname) ? 'propers' : Object.keys(C.CANONICAL_ROUTES).find((key) =>
      [C.CANONICAL_ROUTES[key].canonical].concat(C.CANONICAL_ROUTES[key].legacy).includes(basename));
    if (!entrance) throw new Error('this is not a supported Day or Propers reader URL');
    const parsed = C.parseLegacy(entrance, url.hash, { variantKeys: C.URL_INVENTORY[entrance].dynamicHash });
    const calendar = parsed.recognized.missal || opening().default;
    const ordinary = ordinaryOf(calendar);
    const derived = entrance === 'day' ? selectedDay(calendar, parsed.recognized.date || dayReader().todayISO(), {
      orationMass: parsed.recognized['oration-mass'], mass: parsed.recognized.mass,
      orationTerritory: parsed.recognized['oration-territory'], territory: parsed.recognized.territory,
    }) : null;
    const owner = derived
      ? await dayStructure(calendar, derived, dayRootsFor(derived, {
        mass: parsed.recognized.mass, orationMass: parsed.recognized['oration-mass'],
      }))
      : structure(calendar, parsed.recognized.mass);
    const structures = { [calendar]: owner };
    const peer = parsed.recognized['peer-missal'];
    if (peer && data('structure/propers/index.json').missals.some((one) => one.id === peer)) {
      structures[peer] = structure(peer);
    }
    const context = A.validationContext({ entrance, bibles: data('bibles.json'),
      properIndex: data('structure/propers/index.json'), rubricsIndex: data('structure/rubrics/index.json'),
      ordinaryIndex: data('structure/ordinary/index.json'), structures,
      ordinaries: ordinary ? { [calendar]: ordinary } : {}, derived });
    if (entrance === 'propers' && !parsed.present.includes('mass') && !parsed.present.includes('type')) {
      if (parsed.duplicates.length || ['form', 'cycle', 'alternative', 'translation-witness', 'location']
        .some((key) => parsed.present.includes(key))) throw new Error('this explicit selection requires an exact formulary');
      const bible = bibleFor(parsed.recognized.bible);
      const orations = parsed.recognized.orations || T.SOURCE_LANGUAGE;
      if (!T.orationLanguagesOf(owner).some((one) => one.lang === orations)) throw new Error('this oration language is not held');
      const browsed = A.browseState({ parsed, missal: calendar, bible: bible.id, orations }, context);
      if (!browsed.ok) throw new Error(browsed.errors.map((one) => one.message).join('; '));
      return { entrance, intent: { calendar, bible: bible.id, orations, browse: true, replace: true,
        ordinary: browsed.state.options.ordinary, ordinaryLang: browsed.state.languages.ordinary || opening().defaultOrdinaryLanguage,
        textDisplay: browsed.state.textDisplay || 'selected', companion: browsed.state.scriptureCompanion && browsed.state.scriptureCompanion.id || '',
        urlLegacy: { unknown: browsed.legacy.unknown || [], inert: browsed.legacy.inert || [] } } };
    }
    const normalized = C.normalizeLegacy(parsed, { context, defaults: {
      missal: opening().default, bible: C.DEFAULT_BIBLE_ID, orations: T.SOURCE_LANGUAGE,
      date: derived && derived.date || null, 'ordinary-lang': opening().defaultOrdinaryLanguage,
    } });
    if (!normalized.ok) throw new Error(normalized.errors.map((one) => one.message).join('; '));
    const state = normalized.state;
    if (state.requestedMode === 'compare') {
      const preflight = entrance === 'propers' ? PropersCompare.preflight(parsed) : (function () {
        realm.script('liturgy/day-compare.js');
        return globalThis.TriptychDayCompare.preflight(parsed, opening().calendars);
      }());
      if (preflight.length) throw new Error(preflight.map((one) => one.message).join('; '));
    }
    const intent = {
      calendar: state.edition.id, bible: state.bible.id, orations: state.languages.orations,
      ordinary: state.options.ordinary, ordinaryLang: state.languages.ordinary || state.languages.orations,
      textDisplay: state.textDisplay || 'selected', companion: state.scriptureCompanion && state.scriptureCompanion.id || '',
      witness: state.languages.translationWitness || null, form: state.form || null,
      properChoices: state.properChoices || {}, variants: state.options.legitimate || {},
      cycle: state.cycle || null, alternative: state.alternative && state.alternative.id || null,
      location: state.semanticLocation && state.semanticLocation.eventId || null,
      study: state.requestedMode === 'study', replace: true,
      urlLegacy: { unknown: normalized.legacy.unknown || [], inert: normalized.legacy.inert || [] },
    };
    let locations = [];
    if (entrance === 'day') {
      intent.date = state.civilDate;
      intent.mass = state.selectedReadableFormulary && state.selectedReadableFormulary.id || null;
      intent.orationMass = state.orationMass || null;
      intent.orationTerritory = state.orationTerritory || null;
      intent.rubrics = state.apparatus.rubrics;
      for (const key of ['sprinkling', 'lowMassPrayers']) intent[key] = state.apparatus[key] === true;
      if (state.comparison) {
        intent.comparing = true;
        intent.peer = state.comparison.sides[1].edition.id;
        intent.compare_territory = state.comparison.anchor.territorialContext;
        const compared = await compare(calendar, intent.peer, intent.date, {
          orations: intent.orations, bible: intent.bible, territory: intent.compare_territory === 'universal' ? '' : intent.compare_territory,
        });
        if (compared.refused) throw new Error(compared.refused);
        locations = compared.sections.map((one) => one.id);
      } else {
        intent.comparing = false;
        for (const branch of derived.options) {
          const branchRequest = A.dayBranchRequest(state, branch, derived.options);
          const result = A.adaptDayReading({ request: branchRequest, derived, structure: owner, ordinary, rubrics: rubricsOf(calendar) });
          const prefix = dayReader().locationPrefix(branch, derived.options.length > 1);
          locations.push(...result.events.map((one) => prefix + one.id));
        }
      }
    } else {
      intent.mass = state.formulary.id;
      if (state.comparison) {
        const dim = state.comparison.dimension;
        const idOf = (side) => dim === 'oration-language' ? side.languages.orations : dim === 'translation-witness'
          ? side.languages.translationWitness : dim === 'bible-edition' ? side.bible.id
            : dim === 'lectionary-cycle' ? side.cycle : side.alternative.id;
        intent.comparison = { dimension: dim, primary: idOf(state.comparison.sides[0]), peer: idOf(state.comparison.sides[1]) };
        const compared = await comparePropers(calendar, intent.mass, intent, intent.comparison);
        locations = compared.sections.map((one) => one.id);
      } else locations = A.adaptPropersReading({ request: state, structure: owner, ordinary }).events.map((one) => one.id);
    }
    if (intent.location && !locations.includes(intent.location)) throw new Error('the explicit semantic location is absent from this reading');
    return { entrance, intent };
  }

  /* Discovery: the published index, found and scored by the page's own search. */
  function searchIndex(calendar) {
    const row = (data('structure/propers/index.json').missals || []).find((one) => one.id === calendar);
    return data(Payload.searchPath(calendar, row));
  }

  function catalogue(calendar) {
    const index = searchIndex(calendar);
    // The page's own list presentation: the stated list season, marks and notes.
    const notes = S.listNotes(index.rows);
    return {
      calendar, edition: index.edition || null, short: index.edition_short || null, notes,
      rows: index.rows.map((row, ordinal) => ({
        ordinal, key: row.key, form_id: row.form_id,
        form_name: row.form_name ? ChoiceControls.dayFormLabel({id: row.form_id, name: row.form_name}) : null,
        name: row.name,
        kind: row.kind, season: row.season || null, fixed_date: row.fixed_date || null,
        listSeason: S.listSeason(row), mark: S.listMark(row, notes),
        coverage: S.coverage(row),
        coverageCounts: (row.coverage && row.coverage.languages || []).map((one) => ({
          lang: one.lang, available: one.available, occurrences: one.occurrences,
          availability: one.availability || {},
        })),
      })),
    };
  }

  function search(calendar, query) {
    const index = searchIndex(calendar);
    return S.find(index, query).map((hit) => hit.ordinal);
  }

  /* Known civil dates in a year where a formulary is appointed or readable. */
  function formularyDates(calendar, key, yearNum) {
    const yr = String(yearNum || new Date().getFullYear());
    const found = [];
    let yearData;
    let rubrics;
    try {
      yearData = year(calendar, yr + '-01-01');
      rubrics = rubricsOf(calendar);
    } catch (_error) {
      return [];
    }
    for (let iso = yr + '-01-01'; iso.slice(0, 4) === yr; iso = M.shift(iso, 1)) {
      let derived;
      try {
        derived = M.derive({ date: iso, year: yearData, rubrics });
      } catch (_error) {
        continue;
      }
      for (const option of derived.options || []) {
        const winnerKey = option.winner && ((option.winner.formulary && option.winner.formulary.key) || option.winner.key);
        const matchReadable = (option.readable || []).find((r) => r.key === key);
        if (winnerKey === key || matchReadable) {
          const standing = winnerKey === key ? 'appointed' : (matchReadable && matchReadable.state) || 'readable';
          found.push({
            date: iso,
            longDate: dayReader().longDate(derived.date, derived.weekday),
            branch: option.option || null,
            standing,
          });
          break;
        }
      }
      if (found.length >= 24) break;
    }
    return found;
  }

  return { opening, month, day, propers, compare, comparePropers, studyDay, studyPropers,
    readerUrl, openReaderLink, catalogue, search, memorialPrayerForms, januaryPrayerReading, votiveChant,
    formularyDates };
};
