/* ===========================================================================
 * The Ordinary's seats — the derivation, and nothing else
 * ===========================================================================
 *
 * THIS FILE IS NOT A PAGE. It selects the elements shown for an Ordinary,
 * resolves the Ordinary's declared slots against those elements, and seats a
 * Mass's propers without reordering them, then walks the seated frame as
 * semantic events. It touches no DOM, emits no text, fetches nothing, and knows
 * nothing about either renderer. `day.js` uses it in the browser; `mass-today`
 * runs it under node. One implementation, so the two renderers cannot drift.
 * ======================================================================== */

'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else root.OrdinarySeating = api;
}(typeof self !== 'undefined' ? self : this, function () {

  function variantGroupsOf(file) {
    return file.variants || [];
  }

  function availableVariantGroups(file, results) {
    const groups = variantGroupsOf(file);
    if (!results || !results.length) return groups;
    const elements = (file.sections || []).flatMap(section => section.elements || []);
    const byId = new Map(elements.map(element => ['ordinary-element/' + element.key, element]));
    const appointments = results.map(result => new Set((result?.events || []).flatMap(event =>
      (byId.get(event.id)?.conditions || []).filter(row => row.kind === 'appointed' && !row.or_unappointed)
        .map(row => row.variable))));
    // A rite that leaves out every part of a choice offers no such choice.
    const omitted = results.map(result => {
      const frame = result && result.resolved && specialMassFrame(file, {calendar: file.calendar,
        mass: result.resolved.formulary, formId: result.resolved.form || 'main'});
      return frame ? frame.exclude : [];
    });
    return groups.filter(group => {
      const owners = elements.filter(element => (element.alternatives || []).some(row => row.group === group.group) ||
        (group.options || []).some(row => row.id === element.variant));
      return !owners.length || appointments.some((appointed, index) => owners.some(element =>
        !omitted[index].includes(element.key) &&
        !(element.conditions || []).some(row => row.kind === 'unappointed' && appointed.has(row.variable))));
    });
  }

  function variantGroupOf(file) {
    return variantGroupsOf(file)[0] || null;
  }

  function chosenOption(group, wanted) {
    const found = (group.options || []).find((one) => one.id === wanted);
    return found || (group.options || []).find((one) => one.default) || null;
  }

  /**
   * Resolve every independent choice group. A scalar is retained for the old
   * CLI contract: it selects the one group that owns that option, while every
   * other group takes its declared display default. A map is the canonical
   * form. Invalid values do not create a new branch; they fall back to the
   * source-declared default and are rejected at the reader boundary.
   */
  function selectionMap(file, wanted) {
    const supplied = wanted && typeof wanted === 'object' && !Array.isArray(wanted)
      ? wanted : {};
    const listed = Array.isArray(wanted)
      ? wanted.filter((one) => typeof one === 'string') : [];
    const scalar = typeof wanted === 'string' ? wanted : null;
    const selected = {};
    for (const group of variantGroupsOf(file)) {
      const listedForGroup = listed.filter((wantedOption) =>
        (group.options || []).some((one) => one.id === wantedOption));
      if (new Set(listedForGroup).size > 1) {
        throw new Error(
          'conflicting Ordinary options for group ' + String(group.group || ''));
      }
      const scalarHere = scalar && (group.options || []).some((one) => one.id === scalar);
      const listedHere = listedForGroup[0];
      const choice = chosenOption(
        group, supplied[group.group] || listedHere || (scalarHere ? scalar : null));
      if (choice) selected[group.group] = choice.id;
    }
    return selected;
  }

  function predicateState(predicates, key) {
    if (!predicates) return null;
    if (typeof predicates.has === 'function') {
      return predicates.has(key) ? true : null;
    }
    if (Array.isArray(predicates)) return predicates.includes(key) ? true : null;
    if (!Object.prototype.hasOwnProperty.call(predicates, key)) return null;
    return predicates[key] === true ? true : predicates[key] === false ? false : null;
  }

  function properCitations(proper, selection) {
    const citations = (proper.citations || []).slice();
    const owner = selection && (proper[selection.family] || {})[selection.key];
    for (const citation of owner && owner.citations || []) citations.push(citation);
    return citations;
  }

  function gospelBookFacts(context) {
    const books = {Matthew: 'matthew', Mark: 'mark', Luke: 'luke', John: 'john'};
    const facts = Object.fromEntries(Object.values(books).map((book) => ['gospel-book-' + book, null]));
    const prepared = context && context.properAppointments;
    if (!prepared || !Array.isArray(prepared.rows) ||
        !prepared.selections || typeof prepared.selections !== 'object') return facts;
    const gospel = (proper) => semanticProperId(proper, true) === 'gospel';
    if ((prepared.unresolved || []).some((row) => gospel({name: row.appointment && row.appointment.proper}))) return facts;
    for (const unresolved of prepared.sourcePathUnresolved || []) {
      const source = context.properRows;
      if (!Array.isArray(source)) return facts;
      const members = source.map(properRow).filter((row) =>
        row.proper.source_path_relation === unresolved.relation &&
        formIdOf(row.proper) === unresolved.form_id);
      if (!members.length || members.some((row) => gospel(row.proper))) return facts;
    }
    const byIndex = new Map(prepared.rows.map((row, index) => {
      const normalized = properRow(row, index);
      return [normalized.sourceIndex, row];
    }));
    const sources = Array.isArray(context.properRows)
      ? context.properRows.map(properRow) : prepared.rows.map(properRow);
    const sourceByIndex = new Map(sources.map((row) => [row.sourceIndex, row.proper]));
    if (byIndex.size !== prepared.rows.length || sourceByIndex.size !== sources.length) return facts;
    const appointed = [];
    for (const unit of properUnits(prepared.rows, null, null, prepared.selections)) {
      if (unit.kind === 'proper') {
        if (gospel(unit.proper)) appointed.push(byIndex.get(unit.sourceIndex));
      } else if ((unit.options || []).some((option) => option.rows.some((row) => gospel(row.proper)))) {
        if (!unit.selection || unit.selection.state !== 'selected') return facts;
        const selected = unit.options.find((option) => option.id === unit.selection.option);
        if (!selected || selected.rows.some((row) => !gospel(row.proper))) return facts;
        appointed.push(...selected.rows.map((row) => byIndex.get(row.sourceIndex)));
      }
    }
    if (!appointed.length) return facts;
    const held = new Set();
    for (const row of appointed) {
      const normalized = properRow(row);
      const proper = sourceByIndex.get(normalized.sourceIndex);
      if (!proper || !gospel(proper)) return facts;
      const choices = properCycleSelections(proper);
      const material = row.materialCycle || (prepared.materialSelections || {})[normalized.sourceIndex];
      let owner = proper;
      let citationSelection = null;
      if (material) {
        if (material.family === null) {
          if (material.cycle !== 'all' || choices.length) return facts;
        } else {
          if (!choices.some((one) => one.family === material.family && one.key === material.cycle)) return facts;
          owner = proper[material.family][material.cycle];
          citationSelection = {family: material.family, key: material.cycle};
        }
      } else if (choices.length) {
        if (new Set(choices.map((one) => one.dimension)).size !== 1) return facts;
        const dimension = choices[0].dimension;
        const requested = context.calendarCycles && context.calendarCycles[dimension];
        const selected = requested == null
          ? choices.length === 1 ? choices[0] : null
          : choices.find((one) => one.key === requested);
        if (!selected) return facts;
        owner = proper[selected.family][selected.key];
        citationSelection = selected;
      }
      if ((proper.citations != null && !Array.isArray(proper.citations)) ||
          (owner.citations != null && !Array.isArray(owner.citations))) return facts;
      const citations = properCitations(proper, citationSelection);
      if (!citations.length) return facts;
      for (const citation of citations) {
        if (!citation || (citation.unresolved !== undefined && citation.unresolved !== null) ||
            typeof citation.book !== 'string' || !Object.prototype.hasOwnProperty.call(books, citation.book)) return facts;
        held.add(books[citation.book]);
      }
    }
    if (held.size !== 1) return facts;
    const book = held.values().next().value;
    Object.keys(facts).forEach((key) => { facts[key] = key === 'gospel-book-' + book; });
    return facts;
  }

  /**
   * Prepared readings supply their book; the settled calendar supplies only
   * its own applicability facts. Browser and terminal share this derivation.
   * Local solemnity and proper-Preface facts remain unknown here.
   */
  function predicateFacts(context) {
    const facts = gospelBookFacts(context);
    // The appointment inputs travel with the facts so one call site feeds
    // both: the formulary's printed appointments (null where the day borrows
    // its formulary), the civil date and the owning year's anchors.
    if (context && (context.appointments !== undefined || context.date !== undefined)) {
      facts['appointment-context'] = {
        appointments: context.appointments || null,
        date: typeof context.date === 'string' ? context.date : null,
        anchors: context.anchors || null,
        season: context.season || null,
        office: context.office || null
      };
    }
    if (context && context.occasions) facts.occasions = context.occasions;
    if (context) Object.assign(facts, seasonalOrationFacts(context));
    if (!context || context.settled !== true ||
        typeof context.nature !== 'string' || !context.nature) return facts;
    const weekday = context.weekday;
    const season = context.season;
    const weekdays = [
      'sunday', 'monday', 'tuesday', 'wednesday',
      'thursday', 'friday', 'saturday'
    ];
    const sunday = weekdays.includes(weekday) ? weekday === 'sunday' : null;
    const exactNatures = [
      'additional-mass', 'feast', 'memorial', 'optional-memorial',
      'solemnity', 'sunday', 'triduum', 'weekday'
    ];
    const exactNature = exactNatures.includes(context.nature);

    // IGMR 365 d identifies the Sunday Mass separately from the availability
    // of a proper Preface. A displaced Sunday or a feast on a civil Sunday
    // cannot supply this fact for the selected reading.
    const office = context.office;
    if (office && office.winner && office.formulary && sunday !== null && season && exactNature) {
      facts['principal-sunday-in-ordinary-time'] = sunday && season === 'ordinary-time' &&
        context.nature === 'sunday' && office.standing === 'said' && office.winner.key === office.formulary;
    }
    if (sunday !== null) {
      if (!sunday) {
        facts['sunday-outside-advent-and-lent'] = false;
      } else if (season === 'advent' || season === 'lent') {
        facts['sunday-outside-advent-and-lent'] = false;
      } else if (typeof season === 'string' && season) {
        facts['sunday-outside-advent-and-lent'] = true;
      }
    }
    if (exactNature) {
      facts['solemnity-or-feast'] =
        context.nature === 'solemnity' || context.nature === 'feast';
    }
    if (sunday === true || context.nature === 'solemnity') {
      facts['sunday-or-solemnity'] = true;
    } else if (sunday === false && exactNature) {
      facts['sunday-or-solemnity'] = false;
    }
    return facts;
  }

  const DAY_MS = 86400000;

  function isoDay(value) {
    return typeof value === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(value)
      ? Date.UTC(Number(value.slice(0, 4)), Number(value.slice(5, 7)) - 1,
        Number(value.slice(8, 10)))
      : null;
  }

  function offsetFrom(anchors, name, date) {
    const anchor = isoDay(anchors && anchors[name]);
    const day = isoDay(date);
    return anchor === null || day === null ? null : Math.round((day - anchor) / DAY_MS);
  }

  /**
   * The pre-1955 seasonal orations, established FALSE only outside the dates
   * their rubrics name, and never established true (inside, the rank of the
   * day decides: Doubles take one oration, RG IX n. 1 of the Bonn witness).
   *
   *   a-cunctis-season - the 1861 witness's own rubrics (ordinarium-oblatio-en
   *     seq 1 and 54, ordinarium-conclusio-en seq 6) and the Bonn reimpressio's
   *     Additiones et Variationes tit. VI n. 1, 3) (artifact p. 56*) bound the
   *     second oration A cunctis, with its Secret and Postcommunion, to
   *     Candlemas through the day before Passion Sunday and Trinity Sunday
   *     through the day before Advent. The union of the two books' windows is
   *     used, so no day either book admits is excluded.
   *   concede-season - Bonn tit. VI n. 1 and 6) (pp. 56*-57*): from Passion
   *     Sunday to Saturday in albis and through the octave of Pentecost a
   *     single seasonal oration contra persecutores is said, not Concede; and
   *     the vigil of Pentecost omits them (n. 1; Proprium p. 399).
   *
   * Inputs are the civil date and the owning liturgical year's anchors; with
   * either missing nothing is established.
   */
  function seasonalOrationFacts(context) {
    const facts = {};
    const anchors = context && context.anchors;
    const date = context && context.date;
    // The Mass said on a settled day already has the season's prayers in their
    // own places, so the Order does not print its set again.
    const office = context && context.office;
    if (office && office.settled === true && office.standing === 'said' && Array.isArray(office.commemorated)) {
      return {'a-cunctis-season': false, 'concede-season': false};
    }
    const easter = offsetFrom(anchors, 'easter', date);
    const pentecost = offsetFrom(anchors, 'pentecost', date);
    const trinity = offsetFrom(anchors, 'trinity', date);
    const advent = offsetFrom(anchors, 'next_first_sunday_of_advent', date);
    if (easter === null || pentecost === null || trinity === null || advent === null) {
      return facts;
    }
    const candlemas = isoDay(date.slice(0, 4) + '-02-02');
    const day = isoDay(date);
    const inACunctis = (day >= candlemas && easter < -14) ||
      (trinity >= 0 && advent < 0);
    if (!inACunctis) facts['a-cunctis-season'] = false;
    if ((easter >= -14 && easter <= 6) || (pentecost >= -1 && pentecost <= 6)) {
      facts['concede-season'] = false;
    }
    return facts;
  }

  const WEEKDAYS = [
    'sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday'
  ];

  function spanCovers(span, context) {
    const date = context && context.date;
    if (typeof date !== 'string') return null;
    // A span narrowed to one weekday covers only that weekday of its dates.
    if (span.weekday) {
      const day = isoDay(date);
      if (day === null) return null;
      if (WEEKDAYS[new Date(day).getUTCDay()] !== span.weekday) return false;
    }
    if (span.anchor) {
      const offset = offsetFrom(context.anchors, span.anchor, date);
      if (offset === null) return null;
      return offset >= span.from && offset <= span.to;
    }
    const monthDay = date.slice(5);
    return span.from <= span.to
      ? monthDay >= span.from && monthDay <= span.to
      : monthDay >= span.from || monthDay <= span.to;
  }

  const HYMN_ELEMENTS = {
    'praeparatio/gloria-in-excelsis-heading': 'gloria',
    'praeparatio/gloria-in-excelsis': 'gloria',
    'oblatio/credo-heading': 'creed',
    'oblatio/rubrica-credo': 'creed',
    'oblatio/credo-in-unum-deum': 'creed',
    'oblatio/et-in-unum-dominum': 'creed',
    'oblatio/et-in-spiritum-sanctum': 'creed'
  };

  function spanMembership(spans, context) {
    const states = spans.map(function (span) { return spanCovers(span, context); });
    if (states.includes(true)) return true;
    return states.includes(null) ? null : false;
  }

  // The older book reads another Gospel in St John's place where it commemorates
  // a Sunday, feria or vigil, and in the named Masses. This Order does not hold
  // that Gospel: the place is open (null) and St John is never shown for it.
  // `lastGospelSource` says whose Gospel a dated page may put there.
  function pre1955LastGospelOfJohn(rule, selected, predicates) {
    const named = (rows) => rows.some((row) =>
      row.mass === selected.mass && row.form === selected.formId);
    if (named(rule.another)) return null;
    if (named(rule.saint_john)) return true;
    const context = predicates['appointment-context'];
    const office = context && context.office;
    if (!office) return true;
    if (office.settled !== true || !['said', 'additional'].includes(office.standing)) return null;
    if ((office.commemorated || []).some((day) =>
      day.key !== selected.mass && rule.commemorated.includes(day.nature))) return null;
    const day = isoDay(context.date);
    return day !== null && new Date(day).getUTCDay() === 0 &&
      rule.open_sundays.includes(context.date.slice(5)) ? null : true;
  }

  /**
   * Whose Gospel the book reads in St John's place in this Mass, or null where
   * it names none or its rule leaves doubt. `office.commemorated` is in the order
   * of the prayers, null where that order is not known; `office.sundays` holds
   * the Sundays that fall on the date.
   */
  function lastGospelSource(file, selected, office) {
    const usage = file && file.ordinary_usage;
    const rule = usage && usage.last_gospel;
    if (!rule || !selected || selected.calendar !== file.calendar) return null;
    const at = (row) => row.mass === selected.mass && row.form === selected.formId;
    const named = rule.another.find(at);
    if (named) {
      const sundays = office && office.sundays || [];
      const mass = named.gospel.mass || (sundays.length === 1 ? sundays[0] : null);
      return mass ? {mass, proper: named.gospel.proper, note: named.note, locus: named.locus,
        conditional: named.conditional === true} : null;
    }
    if (!rule.commemorated || rule.saint_john.some(at) || usage.requiem.masses.includes(selected.mass) ||
        !office || office.settled !== true || office.standing !== 'said') return null;
    const first = (office.commemorated || []).find((day) => rule.commemorated.includes(day.nature));
    if (!first || !first.key) return null;
    return {mass: first.key, proper: 'Gospel', note: rule.note, locus: rule.locus, conditional: false};
  }

  // The older book's own rules, not the 1962 lists: nothing but the Psalm is
  // ever left out at the foot of the altar, and a Requiem ends with St John.
  function pre1955UsageFacts(usage, selected, predicates) {
    const requiem = usage.requiem.masses.includes(selected.mass);
    const passiontide = usage.passiontide.masses.includes(selected.mass);
    return {
      'pre-1955-requiem': requiem,
      'pre-1955-outside-requiem': !requiem,
      'pre-1955-psalm-42': !requiem && !passiontide,
      'pre-1955-lavabo-doxology': !requiem && !passiontide,
      'pre-1955-agnus-dei': !requiem && !usage.no_agnus_dei.masses.includes(selected.mass),
      'pre-1955-last-gospel-of-john': requiem ||
        pre1955LastGospelOfJohn(usage.last_gospel, selected, predicates),
      // The Order of Mass shows it; a Mass of the Missal is without it.
      'pre-1955-lay-book-addition': false
    };
  }

  function ordinaryUsageFacts(file, predicates) {
    const usage = file.ordinary_usage;
    const selected = predicates && predicates['proper-rite-context'];
    if (usage && selected && file.calendar === 'roman-pre-1955') {
      return selected.calendar === file.calendar ? pre1955UsageFacts(usage, selected, predicates) : {};
    }
    if (!usage || !selected || !file.hymn_rules) return {};
    const mass = selected.mass;
    const office = file.hymn_rules.primary[mass];
    if (!office) return {};
    const requiem = office.use === 'requiem';
    const passion = usage.passion_temporal.includes(mass);
    const conditionallyPrepared = usage.conditional_preparation.includes(mass);
    const preparation = conditionallyPrepared ? null : !usage.omitted_preparation.includes(mass);
    const omitsJohn = usage.last_gospel_omitted.some((pair) =>
      pair.mass === mass && pair.form === selected.formId);
    const evening = mass === 'mass-of-the-lords-supper';
    const dismissal = selected.properSelections && selected.properSelections['main/maundy-dismissal'];
    const low = dismissal && dismissal.state === 'selected' ? dismissal.option === 'authorized-low-mass' : null;
    return {
      '1962-requiem': requiem,
      '1962-final-blessing': evening ? low : !requiem,
      '1962-ordinary-outside-requiem': !requiem,
      '1962-usual-agnus-and-peace-prayer': !requiem && !(usage.threefold_miserere_nobis || []).includes(mass),
      '1962-prayers-at-foot': preparation,
      '1962-psalm-42': requiem || passion ? false : preparation,
      '1962-lavabo-doxology': !requiem && !passion,
      '1962-last-gospel-of-john': evening ? low : omitsJohn ? false : requiem ? null : true
    };
  }

  function hymnAppointments(file, predicates) {
    const rules = file.hymn_rules;
    if (!rules) return null;
    const rite = predicates && predicates['proper-rite-context'];
    const row = rite && rules.primary[rite.mass];
    if (row && (row.use === 'ritual' || row.use === 'requiem')) return row;
    const unknown = {gloria: null, creed: null};
    const context = predicates && predicates['appointment-context'];
    const office = context && context.office;
    if (row && row.use === 'votive') {
      const creed = office && context.date ? office.weekday === 'sunday' ||
        spanMembership(rules.creed_octave_spans, context) : null;
      return {gloria: row.gloria, creed};
    }
    if (!row || !context || !context.date || !office || office.settled !== true || office.standing !== 'said') return unknown;
    const winner = office.winner;
    if (!winner || (winner.key !== rite.mass && !(winner.formulary && winner.formulary.key === rite.mass))) return unknown;
    // A feria borrowing a feast's text keeps its own Office. Its donor may
    // be a first-class feast even when today has neither Gloria nor Creed.
    const ferial = winner.nature === 'feria' || row.use === 'feria';
    if (!ferial && row.use !== 'office') return unknown;
    const octave = spanMembership(rules.creed_octave_spans, context);
    return {
      gloria: ferial ? spanMembership(rules.ferial_gloria_spans, context) : row.gloria,
      creed: office.weekday === 'sunday' || octave === true || (!ferial && row.creed === true)
        ? true : octave === null ? null : ferial ? false : row.creed
    };
  }

  /**
   * The day's appointment of every Ordinary variable the file declares.
   *
   * In order: what the celebrated formulary itself prints (only when it is the
   * day's own Mass, never when a feria borrows it: RGMR 501 puts the proper
   * Communicantes "suo loco in propriis Missis", and the Epiphany and
   * Ascension forms are said "in festo tantum"); then a dated span the book's
   * own heading states; then the variable's sourced default. Where none
   * applies, or a span could not be evaluated, the variable is UNAPPOINTED
   * (null) and the frame shows the typed stand-in, never the common form.
   */
  function appointmentsFor(file, context) {
    const held = {};
    const formulary = context && context.appointments || {};
    for (const variable of (file && file.appointments) || []) {
      const key = variable.variable;
      if (Object.prototype.hasOwnProperty.call(formulary, key)) {
        held[key] = formulary[key];
        continue;
      }
      let decided = false;
      let unknown = false;
      for (const span of variable.spans || []) {
        const covers = spanCovers(span, context);
        if (covers === null) { unknown = true; break; }
        if (covers) {
          held[key] = span.withheld ? null : span.option;
          decided = true;
          break;
        }
      }
      if (decided) continue;
      held[key] = !unknown && variable.default && context && typeof context.date === 'string'
        ? variable.default : null;
    }
    return held;
  }

  /** Exact source-owned insertions. No date, label, or caller boolean appoints one. */
  function properRitesFor(file, context) {
    const declared = file && Object.prototype.hasOwnProperty.call(file, 'proper_rites') ? file.proper_rites : [];
    if (!Array.isArray(declared)) throw new Error('Proper rites must be a source declaration list');
    const states = {}, bindings = [], seen = new Set(), coordinates = new Set();
    const supplied = context !== undefined && context !== null;
    if (supplied && (!context || context.calendar !== file.calendar ||
        typeof context.mass !== 'string' || !context.mass ||
        typeof context.formId !== 'string' || !context.formId ||
        !Array.isArray(context.properRows))) {
      throw new Error('Proper rite requires exact calendar, principal Mass, form and rows');
    }
    if (supplied && context.properRows.some((row, index) =>
        formIdOf(properRow(row, index).proper) !== context.formId)) {
      throw new Error('Proper rite context contradicts the selected source form');
    }
    function exact(value, keys) {
      return value && typeof value === 'object' && !Array.isArray(value) &&
        Object.keys(value).sort().join(',') === keys.slice().sort().join(',');
    }
    function nonempty(value) { return typeof value === 'string' && Boolean(value.trim()); }
    for (const rite of declared) {
      if (!exact(rite, ['id', 'edition', 'semantic_role', 'own_conclusion', 'locus', 'appointments']) ||
          !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(rite.id || '') || seen.has(rite.id) ||
          rite.edition !== file.calendar || !nonempty(rite.semantic_role) ||
          rite.own_conclusion !== true || !nonempty(rite.locus) ||
          !Array.isArray(rite.appointments) || !rite.appointments.length) {
        throw new Error('Proper rite declaration is malformed or belongs to another edition');
      }
      seen.add(rite.id);
      const elements = (file.sections || []).flatMap(section => section.elements || []);
      const claimed = (file.slots || []).filter(slot => slot.rite === rite.id);
      const cues = elements.filter(element => (element.conditions || []).some(condition =>
        condition.kind === 'include-when-proper-rite' && condition.rite === rite.id));
      if (claimed.length !== 1 || cues.length !== 1 || cues[0].conditions.length !== 1 ||
          claimed[0].where !== 'before' || (claimed[0].propers || []).length ||
          elements.findIndex(element => element.key === claimed[0].anchor) !== elements.indexOf(cues[0]) + 1) {
        throw new Error('Proper rite requires its one adjacent source cue and finite before-seat');
      }
      const own = [];
      for (const appointment of rite.appointments) {
        if (!exact(appointment, ['mass', 'form_id', 'proper', 'occurrence', 'locus']) ||
            !['mass', 'form_id', 'proper', 'locus'].every(key => nonempty(appointment[key])) ||
            !Number.isInteger(appointment.occurrence) || appointment.occurrence < 1) {
          throw new Error('Proper rite appointment lacks exact source coordinates and locus');
        }
        const identity = {mass: appointment.mass, form_id: appointment.form_id,
          proper: appointment.proper, occurrence: appointment.occurrence};
        const coordinate = appointmentCoordinate(identity);
        if (coordinates.has(coordinate)) throw new Error('Proper rite appointment is claimed more than once');
        coordinates.add(coordinate);
        if (supplied && appointment.mass === context.mass && appointment.form_id === context.formId) {
          own.push({appointment, identity});
        }
      }
      if (!supplied) { states[rite.id] = null; continue; }
      if (own.length > 1) throw new Error('Proper rite has more than one principal appointment in this form');
      states[rite.id] = own.length === 1;
      for (const target of own) {
        const occurrences = new Map();
        const matches = [];
        context.properRows.forEach((input, index) => {
          const row = properRow(input, index), proper = row.proper;
          if (!proper || typeof proper.name !== 'string') throw new Error('Proper rite has malformed principal rows');
          const owner = input && input.sourceMass || context.mass;
          if (owner !== context.mass || formIdOf(proper) !== context.formId) return;
          const count = (occurrences.get(proper.name) || 0) + 1;
          occurrences.set(proper.name, count);
          if (proper.name !== target.appointment.proper || count !== target.appointment.occurrence) return;
          if (proper.appointment_applicability) throw new Error('Foreign source applicability cannot appoint a proper rite');
          if (proper.appointment_identity && appointmentCoordinate(proper.appointment_identity) !== appointmentCoordinate(target.identity)) {
            throw new Error('Proper rite row contradicts its source appointment identity');
          }
          matches.push({proper, sourceIndex: row.sourceIndex});
        });
        if (matches.length !== 1) throw new Error('Declared proper rite lacks its exact principal source appointment');
        bindings.push({proper: matches[0].proper, descriptor: {
          id: rite.id, semanticRole: rite.semantic_role, ownConclusion: rite.own_conclusion,
          locus: rite.locus, appointmentLocus: target.appointment.locus,
          appointment: target.identity, sourceIndex: matches[0].sourceIndex
        }});
      }
    }
    return {states, bindings};
  }

  /**
   * Whether a part that only some Masses have stands on this page. No date says
   * that its occasion arises, so an undated reading leaves it out. The day page
   * shows the people's Communion under its statement, and the sprinkling and the
   * prayers after Low Mass when the reader asks. What the date does settle, the
   * condition states: its days, the days without it, and the Masses without it.
   */
  function occasionStands(condition, predicates) {
    const asked = predicates && predicates.occasions;
    const context = predicates && predicates['appointment-context'];
    const day = asked && context && context.date ? isoDay(context.date) : null;
    if (day === null) return false;
    if (/^sunday-sprinkling/.test(condition.occasion)) {
      if (!asked.sprinkling || WEEKDAYS[new Date(day).getUTCDay()] !== 'sunday') return false;
    } else if (condition.occasion === 'prayers-after-low-mass') {
      if (!asked.lowMassPrayers) return false;
    } else if (condition.occasion !== 'communion-of-the-faithful') return false;
    const rite = predicates['proper-rite-context'];
    if ((condition.except_masses || []).includes(rite && rite.mass)) return false;
    const within = (spans) => spans.map((span) => spanCovers(span, context));
    return !within(condition.except_days || []).some((state) => state !== false) &&
      (!condition.days || within(condition.days).includes(true));
  }

  /** The statements over those parts, outermost first, as the undated page puts them. */
  function occasionGroups(file) {
    const parts = new Set();
    for (const section of (file && file.sections) || []) {
      for (const element of section.elements || []) {
        if ((element.conditions || []).some((row) => row.kind === 'occasional')) parts.add(element.key);
      }
    }
    const groups = ((file && file.undated && file.undated.groups) || [])
      .filter((group) => group.elements.every((key) => parts.has(key)));
    // A statement about one season inside another says what the date has settled.
    return groups.filter((group) => !groups.some((other) =>
      other.elements.length > group.elements.length && other.elements.includes(group.elements[0])));
  }

  /** Consecutive parts under one statement, and any statement inside it. Outer groups come first. */
  function nestGroups(events, groups) {
    const tree = [];
    const open = [];
    const inside = () => open.length ? open[open.length - 1].items : tree;
    events.forEach((event) => {
      const found = /^ordinary-element\/(.*)$/.exec(event.id || '');
      const key = event.element ? event.element.key : found && found[1];
      const path = groups.filter((group) => group.elements.indexOf(key) >= 0);
      let depth = 0;
      while (depth < open.length && open[depth].group === path[depth]) depth += 1;
      open.length = depth;
      path.slice(depth).forEach((group) => {
        const node = { kind: 'proper', group: group, items: [] };
        inside().push(node);
        open.push(node);
      });
      inside().push(event);
    });
    return tree;
  }

  function conditionsResolve(element, selected, predicates, appointed) {
    let unresolved = null;
    const appointments = appointed || {};
    for (const condition of element.conditions || []) {
      if (condition.kind === 'appointed' || condition.kind === 'unappointed') {
        const value = Object.prototype.hasOwnProperty.call(appointments, condition.variable)
          ? appointments[condition.variable] : null;
        if (condition.kind === 'unappointed') {
          if (value !== null) return { show: false, unresolved: null };
          continue;
        }
        if (value === null) {
          if (condition.or_unappointed === true) continue;
          // Where the file stands an element in the appointed place for a day
          // that appoints nothing, that element carries the open state once;
          // every option's row is then simply not shown, rather than reported
          // again as a separate unresolved element.
          if (appointments.__standIns && appointments.__standIns.has(condition.variable)) {
            return { show: false, unresolved: null };
          }
          unresolved = unresolved || condition;
          continue;
        }
        if ((condition.options || []).indexOf(value) < 0) {
          return { show: false, unresolved: null };
        }
      } else if (condition.kind === 'include-when-proper-rite') {
        const states = appointments.__properRites && appointments.__properRites.states;
        if (!states || !Object.prototype.hasOwnProperty.call(states, condition.rite)) {
          throw new Error('Ordinary condition names an undeclared proper rite');
        }
        if (states[condition.rite] === false) return {show: false, unresolved: null};
        if (states[condition.rite] !== true) unresolved = unresolved || condition;
      } else if (condition.kind === 'include-when-any') {
        const states = (condition.predicates || []).map((key) =>
          appointed && appointed.__usage && Object.hasOwn(appointed.__usage, key)
            ? predicateState(appointed.__usage, key) : predicateState(predicates, key));
        if (states.some((state) => state === true)) continue;
        if (states.length && states.every((state) => state === false)) {
          return { show: false, unresolved: null };
        }
        unresolved = unresolved || condition;
      } else if (condition.kind === 'omit-when-option') {
        if ((condition.options || []).includes(selected[condition.group])) {
          return { show: false, unresolved: null };
        }
      } else if (condition.kind === 'occasional') {
        if (!occasionStands(condition, predicates)) return { show: false, unresolved: null };
      } else {
        // Unknown applicability is never permission to print the element.
        unresolved = unresolved || condition;
      }
    }
    return unresolved
      ? { show: false, unresolved: unresolved }
      : { show: true, unresolved: null };
  }

  function conditionsShow(element, selected, predicates, appointed) {
    return conditionsResolve(element, selected, predicates, appointed).show;
  }

  function alternativeShows(element, file, selected) {
    const alternatives = element.alternatives || [];
    if (alternatives.length) {
      for (const alternative of alternatives) {
        if (selected[alternative.group] !== alternative.option) return false;
      }
    } else if (element.variant) {
      // Compatibility with the original single-group generated structures.
      const group = variantGroupsOf(file).find((one) =>
        (one.options || []).some((option) => option.id === element.variant));
      if (!group || selected[group.group] !== element.variant) return false;
    }
    return true;
  }

  function elementResolution(element, file, selected, predicates, appointed) {
    const special = appointed.__special;
    if (special && special.exclude.includes(element.key)) return {show: false, unresolved: null};
    if (special && special.include.includes(element.key)) return {show: true, unresolved: null};
    if ((appointed.__passion && !appointed.__passion.substitute && appointed.__passion.omit.includes(element.key)) ||
        !alternativeShows(element, file, selected)) {
      return { show: false, unresolved: null };
    }
    const hymn = HYMN_ELEMENTS[element.key];
    if (hymn && appointed.__hymns && Object.hasOwn(appointed.__hymns, hymn)) {
      const state = appointed.__hymns[hymn];
      if (state !== true) return {show: false, unresolved: state === false ? null : {
        kind: 'include-when-any',
        predicates: [file.hymn_rules ? '1962-office-' + hymn : 'sunday-nativity-vigil'],
        locus: (file.hymn_rules || file.nativity_vigil_ordinary).locus
      }};
    }
    return conditionsResolve(element, selected, predicates, appointed);
  }

  /**
   * The older book's Gloria, Creed and Preface for the Mass said on a settled day, from
   * its rite and the days commemorated in the order of their prayers. Null where
   * the calendar does not say that this Mass is the one said.
   */
  function dayOrdinary(file, predicates) {
    const rule = file.day_ordinary;
    const context = predicates && predicates['appointment-context'];
    const rite = predicates && predicates['proper-rite-context'];
    const office = context && context.office;
    if (!rule || !rite || rite.calendar !== file.calendar || !office || office.settled !== true ||
        !office.winner || !Array.isArray(office.commemorated) || typeof context.date !== 'string') return null;
    const winner = Object.assign({}, office.winner, office.standing === 'said' ? {key: rite.mass} : {});
    // A priest may take the Mass of a commemorated feria or vigil.
    const taken = office.standing === 'option' && office.commemorated.find(day => day.key === rite.mass);
    if (office.standing !== 'said' && !taken) return null;
    const day = taken || winner;
    const others = taken ? [winner].concat(office.commemorated.filter(one => one !== taken)) : office.commemorated;
    const borrowed = !taken && winner.nature === 'feria' && Boolean(winner.formulary) &&
      winner.formulary.kind === 'borrowed' && winner.formulary.key === rite.mass;

    const creed = rule.creed, rubric = rule.preface;
    const hasCreed = one => one.nature === 'sunday' || creed.masses.includes(one.key);
    const said = !creed.simple.includes(day.basis) &&
      (office.weekday === 'sunday' || [day].concat(others).some(hasCreed));

    // A feria that takes a Sunday's Mass has the Gloria in Eastertide only; so has a vigil.
    const hymn = rule.gloria;
    const gloria = !hymn ? null : borrowed || hymn.eastertide_only.includes(day.basis) ? spanCovers(hymn.eastertide, context)
      : hymn.sundays_only.includes(day.key) ? office.weekday === 'sunday'
        : ['sunday', 'feast', 'day-within-an-octave', 'office'].includes(day.nature) ? true : null;

    const prefaceOf = one => one.nature === 'advent-feria' ? null
      : rubric.octaves[one.key] || rubric.masses[one.key] || null;
    const own = borrowed ? null : (context.appointments || {}).preface || prefaceOf(day) || rubric.popes[day.key] || null;
    const nativity = spanCovers(rubric.nativity, context) && !rubric.of_the_lord.includes(own) &&
      [day].concat(others).some(one => rubric.nativity.days.includes(one.key));
    const advent = context.season === 'advent' && day.nature === 'feria' || day.basis === 'advent-feria';
    const admitted = option => option &&
      !(rubric.feasts_of_the_lord.includes(day.basis) && !rubric.of_the_lord.includes(option)) &&
      !(advent && option === rubric.not_in_advent);
    const running = rubric.running.map(span => spanCovers(span, context) ? span.option : null);
    return {
      borrowed: borrowed, creed: said, gloria: gloria,
      preface: nativity ? rubric.nativity.option : own ||
        others.map(prefaceOf).concat(running).find(admitted) ||
        (day.nature === 'sunday' ? rubric.sunday : rubric.default)
    };
  }

  function formularyOrdinary(file, rite) {
    const directions = file.formulary_ordinary;
    if (!directions || !rite || file.calendar !== 'roman-pre-1955' ||
        rite.calendar !== file.calendar || !['main', 'longer'].includes(rite.formId) ||
        !Object.hasOwn(directions, rite.mass)) return null;
    return directions[rite.mass];
  }

  /** What a Mass opened by its name decides of its Gloria and Creed; null where its day does. */
  function hymnsByName(file, rite, hymns) {
    const table = file.hymns_by_name;
    if (!table || rite.calendar !== file.calendar) return hymns;
    const state = (hymn) => hymns && typeof hymns[hymn] === 'boolean' ? hymns[hymn]
      : table[hymn].said.includes(rite.mass) ? true : table[hymn].left_out.includes(rite.mass) ? false : null;
    return {gloria: state('gloria'), creed: state('creed')};
  }

  function appointedIn(file, predicates) {
    const context = predicates && predicates['appointment-context'];
    const held = appointmentsFor(file, context && typeof context === 'object' ? context : null);
    const standIns = new Set();
    for (const section of (file && file.sections) || []) {
      for (const element of section.elements || []) {
        for (const condition of element.conditions || []) {
          if (condition.kind === 'unappointed' || condition.or_unappointed === true) standIns.add(condition.variable);
        }
      }
    }
    Object.defineProperty(held, '__usage', {value: ordinaryUsageFacts(file, predicates), enumerable: false});
    Object.defineProperty(held, '__standIns', { value: standIns, enumerable: false });
    let hymns = hymnAppointments(file, predicates);
    const rule = file.nativity_vigil_ordinary;
    const rite = predicates && predicates['proper-rite-context'];
    if (rite && !(context && context.date)) hymns = hymnsByName(file, rite, hymns);
    if (rule && file.calendar === 'roman-pre-1955' && rite && rite.calendar === file.calendar &&
        rule.mass === rite.mass && rule.form_id === rite.formId) {
      // The calendar's selected Office supplies this usage; an undated or
      // alternative Vigil reading has neither the Sunday nor the weekday rule.
      const use = ['sunday-nativity-vigil', 'weekday-nativity-vigil'].includes(rite.officeUsage)
        ? rule[rite.officeUsage] : null;
      hymns = {gloria: rule.gloria, creed: use ? use.creed : null};
      held.preface = use ? use.preface : null;
    }
    const day = hymns ? null : dayOrdinary(file, predicates);
    if (day) {
      hymns = {creed: day.creed};
      if (day.gloria !== null) hymns.gloria = day.gloria;
      held.preface = day.preface;
    }
    const use = formularyOrdinary(file, rite);
    if (use) {
      // A feria that takes a Sunday's Mass does not take its Creed.
      hymns = Object.assign({}, hymns, {creed: day && day.borrowed ? day.creed : use.creed});
      if (Object.hasOwn(use, 'gloria')) hymns.gloria = use.gloria;
      if (use.preface) held.preface = use.preface;
    }
    // Ritus servandus XIII n. 1 of the older book: no Gloria and no Creed.
    if (held.__usage['pre-1955-requiem'] === true) hymns = {gloria: false, creed: false};
    const lesson = lessonFrameFor(file, predicates && predicates['proper-rite-context']);
    Object.defineProperty(held, '__special', {value: specialMassFrame(file, predicates && predicates['proper-rite-context']), enumerable: false});
    Object.defineProperty(held, '__passion', {value: passionFor(file, predicates && predicates['proper-rite-context']), enumerable: false});
    Object.defineProperty(held, '__hymns', {value: lesson && hymns
      ? Object.assign({}, hymns, {gloria: lesson.gloria}) : hymns, enumerable: false});
    Object.defineProperty(held, '__properRites', {value: properRitesFor(file, predicates && predicates['proper-rite-context']), enumerable: false});
    return held;
  }

  function elementShows(element, file, wanted, predicates) {
    return elementResolution(
      element, file, selectionMap(file, wanted), predicates,
      appointedIn(file, predicates)).show;
  }

  function specialMassFrame(file, context) {
    if (!context || context.calendar !== file.calendar) return null;
    return (file.special_mass_frames || []).find(frame => frame.mass === context.mass &&
      frame.form_id === context.formId) || null;
  }

  /** Every part of the Order as one Mass orders it, said or not: the common
   *  parts, those that this Mass alone has, and the divisions it is read in. */
  function framedElements(file, special) {
    const parts = special && special.parts || [];
    const divisions = special && special.sections || [];
    const rows = [];
    let division = null;
    const add = (section, element, own) => {
      division = divisions.find((one) => one.first === element.key) || division;
      rows.push({section: division || section, element, own});
      if (division && division.last === element.key) division = null;
    };
    for (const section of file.sections || []) {
      for (const element of section.elements || []) {
        const beside = (where) => parts.forEach((part) => {
          if (part.anchor === element.key && part.where === where) add(section, part.element, true);
        });
        beside('before');
        add(section, element, false);
        beside('after');
      }
    }
    return rows;
  }

  /** An element, or a proper with a text of its own, as it is said on this day,
   *  or as far as its Mass alone decides without one. `scripts/_said_words.py`
   *  states what each span means; `without_unsaid_words` is the Python twin. */
  function withoutUnsaidWords(element, day) {
    const cut = (side) => {
      let text = side.text;
      (side.conditional_spans || []).forEach((span) => {
        // The Order of Mass marks words it keeps in place; day.js shows those.
        if (span.said && span.as === undefined) return;
        const days = span.said || span.unsaid;
        const covers = days && day ? spanCovers(days, day) : null;
        if (days && covers === null) return;
        const spoken = !days || covers === Boolean(span.said);
        const put = spoken ? (span.as === undefined ? span.text : span.as) : span.close || '';
        const at = put === span.text ? -1 : text.lastIndexOf(span.text);
        if (at >= 0) text = text.slice(0, at) + put + text.slice(at + span.text.length);
      });
      // On its own day a feast is said, not commemorated.
      const settled = day && (side.said_words || []).some((row) => row.commemorated !== undefined);
      return text === side.text && !settled ? side : {...side, text: text === side.text ? text : text.trimEnd(),
        ...(settled ? {said_words: side.said_words.map(({start, end, said}) => ({start, end, said}))} : {})};
    };
    const held = cut(element);
    const sides = element.translations || [];
    const translations = sides.map(cut);
    return translations.every((side, index) => side === sides[index]) ? held : {...held, translations};
  }

  /** Whether a prayer still has an N. where its Mass gives no name to say. */
  function leavesName(side) {
    const named = side.said_words || [];
    return Array.from((side.text || '').matchAll(/\bN\./g)).some((mark) =>
      !named.some((row) => row.start <= mark.index && mark.index < row.end));
  }

  /** The books name the evangelist before his Gospel, and say Initium where he begins. */
  const EVANGELISTS = {
    Matthew: {la: 'Matthæum', es: 'san Mateo'}, Mark: {la: 'Marcum', es: 'san Marcos'},
    Luke: {la: 'Lucam', es: 'san Lucas'}, John: {la: 'Joannem', es: 'san Juan'}
  };
  const GOSPEL_TITLE = 'oblatio/dominus-vobiscum-ante-evangelium';

  /** The one evangelist of this Mass's Gospel, or null where the choice is open. */
  function gospelOf(rite) {
    const loci = ((rite && rite.properRows) || []).map((row, index) => properRow(row, index).proper)
      .filter(proper => proper && /^Gospel(?: \((?:vel|alterum)|$)/.test(proper.name || ''))
      .map(proper => (proper.citations || [])[0]);
    if (!loci.length || loci.some(one => !one || one.book !== loci[0].book) || !EVANGELISTS[loci[0].book]) return null;
    const begins = loci.map(one => {
      const verse = ((one.loci || {}).vulgate || [])[0] || {};
      return verse.chapter === 1 && verse.first === (one.book === 'Luke' ? 5 : 1);
    });
    return begins.some(one => one !== begins[0]) ? null : {book: loci[0].book, begins: begins[0]};
  }

  /**
   * How this Mass is dismissed: by its own direction, else by the book's rule.
   * The older book follows the Gloria; the 1962 book says Ite except before a
   * procession, which these pages cannot know. Null where that leaves it open.
   */
  function dismissalOf(file, rite, hymns) {
    const own = formularyOrdinary(file, rite);
    const rule = file.dismissal;
    const known = rule && rite && rite.calendar === file.calendar && rite.mass;
    const alleluia = Boolean(known) && rule.alleluia.includes(rite.mass);
    const gloria = hymns ? hymns.gloria : undefined;
    const words = own && own.dismissal ? own.dismissal
      : !known || rule.open.includes(rite.mass) ? null
        : alleluia || rule.rule === 'ite' ? 'ite'
          : gloria === true ? 'ite' : gloria === false ? 'benedicamus' : null;
    if (words && !['ite', 'benedicamus'].includes(words)) throw new Error('Unknown appointed dismissal');
    return words && {words, alleluia};
  }

  /** What this Mass itself decides in words the Order of Mass prints open. */
  function saidIn(element, file, rite, hymns) {
    if (element.key === GOSPEL_TITLE) return gospelOf(rite);
    if (element.key === 'conclusio/dominus-vobiscum-ite-missa-est') return dismissalOf(file, rite, hymns);
    return null;
  }

  /** The heading of a hymn that stands in a Mass opened by its name when its day decides the hymn. */
  function hymnLeftOpen(element, file, predicates, hymns) {
    const context = predicates && predicates['appointment-context'];
    const row = context && context.date || !file.hymns_by_name || !hymns ? null
      : ((file.undated || {}).hymns || []).find((one) => one.element === element.key);
    return row && hymns[row.hymn] === null ? {open: row.hymn} : null;
  }

  function withTurns(element, words) {
    return {...element, translations: element.translations.map(side => {
      const turns = (side.turns || []).map(turn => {
        const text = words(turn, side.lang);
        return text === undefined || text === turn.text ? turn : {...turn, text};
      });
      return turns.reduce((held, turn, index) => {
        const printed = side.turns[index].text;
        if (turn.text === printed) return held;
        const at = held.text.lastIndexOf(printed);
        if (at < 0) throw new Error('A spoken turn is not part of its text');
        return {...held, turns, text: held.text.slice(0, at) + turn.text + held.text.slice(at + printed.length)};
      }, side);
    })};
  }

  function namedGospel(element, gospel) {
    const name = EVANGELISTS[gospel.book];
    return withTurns(element, (turn, lang) => {
      if (turn.key !== 'priest-2') return undefined;
      if (lang === 'la') return (gospel.begins ? 'Initium' : 'Sequentia') + ' sancti Evangelii secundum ' + name.la + '.';
      if (lang === 'es') {
        return turn.text.replace('Continuación (o comienzo)', gospel.begins ? 'Comienzo' : 'Continuación')
          .replace(/según….*$/, 'según ' + name.es + '.');
      }
      return turn.text.replace('The following (or the beginning)', gospel.begins ? 'The beginning' : 'The following')
        .replace('St. N.', 'St. ' + gospel.book + '.');
    });
  }

  function withDismissal(element, dismissal) {
    const separators = {en: ', (or) ', es: ' (o bien) '};
    const tail = lang => lang === 'es' ? ', aleluya, aleluya.' : ', alleluia, alleluia.';
    return withTurns(element, (turn, lang) => {
      if (turn.key === 'server-2') return dismissal.alleluia ? turn.text.replace(/\.$/, tail(lang)) : undefined;
      if (turn.key !== 'priest-2') return undefined;
      const phrases = turn.text.split(separators[lang] || ' (vel) ');
      // A book that prints one dismissal has the words of the Ite.
      if (phrases.length > 2 || phrases.length === 1 && dismissal.words !== 'ite') {
        throw new Error('The appointed dismissal must select one of the two printed alternatives');
      }
      const text = dismissal.words === 'benedicamus' ? phrases[1][0].toUpperCase() + phrases[1].slice(1)
        : phrases[0].replace(/\.$/, '') + '.';
      return dismissal.alleluia ? text.replace(/\.$/, tail(lang)) : text;
    });
  }

  /** One element as this Mass has it on this day; `day` holds the date and the year's
   *  anchors, `said` what `resolveElements` found this Mass to decide. */
  function appointedFormularyElement(element, file, rite, day, said) {
    element = withoutUnsaidWords(element, day);
    const special = specialMassFrame(file, rite);
    if (special && special.directions && Object.hasOwn(special.directions, element.key)) {
      element = {...element, direction: special.directions[element.key]};
    }
    const decided = said === undefined ? saidIn(element, file, rite) : said;
    if (!decided) return element;
    if (decided.open) return {...element, said: decided};
    return {...(decided.words ? withDismissal(element, decided) : namedGospel(element, decided)), said: decided};
  }

  function resolveElements(file, wanted, predicates) {
    const selected = selectionMap(file, wanted);
    const appointed = appointedIn(file, predicates);
    const rite = predicates && predicates['proper-rite-context'];
    const lesson = lessonFrameFor(file, rite);
    const shown = [];
    const unresolved = [];
    for (const {section, element, own} of framedElements(file, appointed.__special)) {
      if (own) {
        if (alternativeShows(element, file, selected)) shown.push({section, element});
        continue;
      }
      if (lesson && !lesson.gloria && (element.key === 'praeparatio/gloria-in-excelsis-heading' ||
          element.key === 'praeparatio/gloria-in-excelsis')) continue;
      const resolution = elementResolution(
        element, file, selected, predicates, appointed);
      if (resolution.show) {
        if (appointed.__passion && appointed.__passion.request && element.key === appointed.__passion.reading_after) {
          shown.push({section, element: appointed.__passion.request});
        }
        shown.push({ section: section, element: appointedFormularyElement(element, file, rite,
          predicates && predicates['appointment-context'], saidIn(element, file, rite, appointed.__hymns)) });
      } else if (hymnLeftOpen(element, file, predicates, appointed.__hymns)) {
        shown.push({section, element: {...element, said: hymnLeftOpen(element, file, predicates, appointed.__hymns)}});
      } else if (resolution.unresolved) {
        unresolved.push({
          section: section.key,
          element: element.key,
          condition: resolution.unresolved
        });
      }
    }
    return {
      selected: selected, shown: shown, unresolved: unresolved, appointed: appointed
    };
  }

  function shownElements(file, wanted, predicates) {
    return resolveElements(file, wanted, predicates).shown;
  }

  function lessonFrameFor(file, context) {
    if (!context || !file.lesson_frames) return null;
    const rows = file.lesson_frames.filter(function (frame) {
      return frame.mass === context.mass && frame.form_id === context.formId;
    });
    if (!rows.length) return null;
    const frame = rows[0];
    if (rows.length !== 1 || !['roman-1962', 'roman-pre-1955'].includes(file.calendar) || context.calendar !== file.calendar ||
        !Array.isArray(frame.preliminary) || !frame.preliminary.length || !Array.isArray(frame.chants) ||
        !['kneel-rise', 'oremus'].includes(frame.preparation) || typeof frame.gloria !== 'boolean' ||
        !frame.locus) throw new Error('Ordinary lesson frame lacks an exact source declaration');
    if (frame.passion && (!frame.passion.locus || !Array.isArray(frame.passion.omit) ||
        !frame.passion.chant_before || !frame.passion.reading_after ||
        !frame.passion.proper || (frame.passion.request && !frame.passion.request.key))) {
      throw new Error('Ordinary Passion frame lacks its appointed reading and preparation');
    }
    return frame;
  }

  function passionFor(file, context) {
    if (!context || context.calendar !== file.calendar) return null;
    // The older book: the Passion begins at once, and its last part is the Gospel.
    const older = file.passion_readings;
    if (older) {
      const own = older.masses.find(one => one.mass === context.mass && one.form_id === context.formId);
      return own ? {first: own.first, proper: own.last, omit: older.omit, reading_after: older.reading_after,
        locus: own.locus, substitute: false} : null;
    }
    if (file.calendar !== 'roman-1962') return null;
    const frame = (file.lesson_frames || []).find(row => row.passion);
    if (!frame) return null;
    const rite = frame.passion;
    if (frame.mass === context.mass && frame.form_id === context.formId) return rite;
    const row = (rite.appointments || []).find(one => one.mass === context.mass && one.form_id === context.formId);
    if (!row) return null;
    const selection = row.group && (context.properSelections || {})[row.form_id + '/' + row.group];
    return Object.assign({}, rite, {proper: row.proper, locus: row.locus,
      substitute: Boolean(selection && selection.state === 'selected' && selection.option === row.gospel_option)});
  }

  function seats(file, shown, context) {
    const rites = properRitesFor(file, context);
    const byProper = new WeakMap();
    const where = new Map();
    shown.forEach((row, index) => where.set(row.element.key, index));
    const lesson = lessonFrameFor(file, context);
    const slots = (file.slots || []).slice();
    const preparation = new WeakMap();
    const frameNotes = new WeakMap();
    const passion = passionFor(file, context);
    if (passion && !passion.substitute) {
      for (const [key, anchor] of [['graduale', passion.chant_before], ['evangelium', passion.reading_after]]) {
        if (!anchor) continue;
        const i = slots.findIndex(slot => slot.key === key);
        if (i < 0 || !where.has(anchor)) throw new Error('Passion reading lost its appointed preparation or seat');
        slots[i] = Object.assign({}, slots[i], {anchor, locus: passion.locus});
      }
    }
    if (lesson) {
      const rows = context.properRows.map((row, index) => properRow(row, index).proper);
      const first = rows.findIndex(row => row.name === 'Introit') + 1;
      const gospel = rows.findIndex(row => row.name === (lesson.passion ? lesson.passion.proper :
        passion && passion.first || 'Gospel'));
      const ordered = lesson.preliminary.concat([lesson.collect, lesson.reading], lesson.chants);
      if (!first || gospel - first !== ordered.length ||
          !ordered.every((name, i) => rows[first + i].name === name)) {
        throw new Error('Proper order disagrees with the source lesson frame');
      }
      const collectSlot = slots.findIndex(slot => slot.key === 'collecta');
      const kyrie = 'praeparatio/kyrie-eleison-repetitio';
      if (collectSlot < 0 || !where.has(kyrie)) throw new Error('Ordinary lesson frame lost its Kyrie or Collect');
      slots.splice(collectSlot, 0, {key: 'preliminary-lessons', anchor: kyrie, where: 'after', locus: lesson.locus});
      const target = key => {
        const i = slots.findIndex(slot => slot.key === key);
        if (i < 0) throw new Error('Ordinary lesson frame is missing its ' + key + ' seat');
        return i;
      };
      ordered.forEach(function (name, index) {
        const row = rows[first + index];
        const n = lesson.preliminary.length;
        const key = index < n ? 'preliminary-lessons' : index === n ? 'collecta'
          : index === n + 1 ? 'epistola' : 'graduale';
        byProper.set(row, target(key));
        if (index === n || index < n && (name === 'Collect' || name === 'Oratio')) {
          const kneeling = index < n && lesson.preparation === 'kneel-rise';
          const cues = file.lesson_frame_cues;
          if (!cues || !file.lesson_frame_cue_locus || !cues.oremus ||
              kneeling && (!cues.kneel || !cues.rise || !file.lesson_frame_note)) {
            throw new Error('Ordinary lesson frame lacks its sourced bilingual prayer cues');
          }
          preparation.set(row, {opening: cues.oremus, kneel: kneeling ? cues.kneel : null,
            silence: kneeling ? file.lesson_frame_note : null, rise: kneeling ? cues.rise : null,
            locus: lesson.locus, cueLocus: file.lesson_frame_cue_locus});
          if (!index && kneeling && file.lesson_frame_solemn_note) {
            frameNotes.set(row, {text: file.lesson_frame_solemn_note, url: null, locus: file.lesson_frame_cue_locus});
          }
        }
      });
    }
    const special = specialMassFrame(file, context);
    const namedSeats = new Map();
    if (context && context.calendar === file.calendar) {
      for (const one of (file.reading_notes || []).filter(row =>
        row.mass === context.mass && row.form_id === context.formId)) {
        const held = context.properRows.map((row, index) => properRow(row, index).proper)
          .filter(proper => proper.name === one.proper)[one.occurrence - 1];
        if (held) frameNotes.set(held, {text: one.note, url: null, locus: one.locus});
      }
    }
    if (special) {
      const sourceRows = context.properRows.map((row, index) => properRow(row, index).proper);
      for (const seat of special.seats) {
        if (!where.has(seat.anchor)) throw new Error('Special Mass frame lost its source anchor ' + seat.anchor);
        const slot = {key: seat.id, anchor: seat.anchor, where: seat.where, locus: special.locus};
        if (seat.before_section) slot.beforeSection = true;
        slots.push(slot);
        const matches = [];
        for (const target of seat.propers) {
          const selected = sourceRows.filter(p => p.name === target.name)[target.occurrence - 1];
          if (selected) matches.push(selected);
        }
        if (seat.note && matches.length) frameNotes.set(matches[0], {text: seat.note, url: seat.source_url || null, locus: special.locus});
        namedSeats.set(slot, matches);
      }
      const position = slot => where.has(slot.anchor)
        ? where.get(slot.anchor) + (slot.where === 'after' ? 1 : 0) : Infinity;
      slots.sort((a, b) => position(a) - position(b));
    }
    const at = [];
    const byName = new Map();
    // The names a slot claims through a qualifier, and only for a slot whose
    // inventory entry asks for them. `Collect (Altera oratio)` is this
    // project's way of writing a further oration of the Collect's kind, and
    // that it stands in the Collect's place is the inventory's claim, made on
    // its own locus. The parenthesis is a naming convention and no rubric
    // authorises it, so nothing here may claim a name the data did not ask
    // for: a calendar whose inventory sets no flag is unaffected.
    const qualified = new Map();
    slots.forEach((slot, ordinal) => {
      const anchor = where.get(slot.anchor);
      // An unresolvable anchor loses the seat, never the proper.
      if (anchor === undefined) return;
      at[ordinal] = anchor + (slot.where === 'after' ? 1 : 0);
      if (namedSeats.has(slot)) {
        for (const proper of namedSeats.get(slot)) byProper.set(proper, ordinal);
        return;
      }
      if (slot.rite) {
        if (!Object.prototype.hasOwnProperty.call(rites.states, slot.rite) || (slot.propers || []).length) {
          throw new Error('Proper rite slot must name one held declaration instead of a generic name');
        }
        rites.bindings.filter(binding => binding.descriptor.id === slot.rite).forEach(binding => {
          if (byProper.has(binding.proper)) throw new Error('Proper rite has more than one usable seat');
          byProper.set(binding.proper, ordinal);
        });
        return;
      }
      for (const name of slot.propers || []) {
        byName.set(name, ordinal);
        if (slot.qualified) qualified.set(name, ordinal);
      }
    });
    return { slots: slots, at: at, byName: byName, qualified: qualified, byProper: byProper, preparation: preparation, frameNotes };
  }

  const QUALIFIER = /^(.+?) \(.+\)$/;

  /** The slot a proper name resolves to, or -1 for a name no slot claims. */
  function slotOf(seating, proper) {
    if (proper && typeof proper === 'object' && seating.byProper && seating.byProper.has(proper)) return seating.byProper.get(proper);
    const name = typeof proper === 'string' ? proper : proper && proper.name;
    if (seating.byName.has(name)) return seating.byName.get(name);
    const held = seating.qualified || new Map();
    const family = QUALIFIER.exec(name);
    if (family && held.has(family[1])) return held.get(family[1]);
    return -1;
  }

  function usableSlotOf(seating, name) {
    const ordinal = slotOf(seating, name);
    return ordinal >= 0 && Number.isInteger(seating.at[ordinal]) ? ordinal : -1;
  }

  function properRow(row, index) {
    if (row && Object.prototype.hasOwnProperty.call(row, 'proper') &&
        Number.isInteger(row.sourceIndex) && row.sourceIndex >= 0) {
      return { proper: row.proper, sourceIndex: row.sourceIndex };
    }
    return { proper: row, sourceIndex: index };
  }

  function dispositionOf(proper) {
    if (!proper || !Object.prototype.hasOwnProperty.call(proper, 'ordinary_disposition')) {
      return null;
    }
    const disposition = proper.ordinary_disposition;
    if (!disposition || typeof disposition !== 'object' || Array.isArray(disposition)) {
      throw new Error('Proper ordinary_disposition must be an exact mapping');
    }
    const keys = Object.keys(disposition).sort();
    const wanted = disposition.kind === 'alternative'
      ? ['basis', 'group', 'kind', 'option']
      : disposition.kind === 'unplaced'
        ? ['basis', 'group', 'kind', 'region']
        : disposition.kind === 'conditional' ? ['basis', 'group', 'kind', 'when'] : [];
    if (disposition.kind === 'alternative') {
      if (Object.prototype.hasOwnProperty.call(disposition, 'anchor')) wanted.push('anchor');
      if (Object.prototype.hasOwnProperty.call(disposition, 'when')) wanted.push('when');
      if (Object.prototype.hasOwnProperty.call(disposition, 'seat')) wanted.push('seat');
      if (Object.prototype.hasOwnProperty.call(disposition, 'omission_option')) wanted.push('omission_option');
      wanted.sort();
    }
    if (!wanted.length || keys.length !== wanted.length ||
        keys.some((key, index) => key !== wanted[index])) {
      throw new Error('Proper ordinary_disposition carries an unsupported shape');
    }
    for (const key of wanted.filter((one) => !['kind', 'anchor', 'when'].includes(one))) {
      if (typeof disposition[key] !== 'string' || !disposition[key].trim()) {
        throw new Error('Proper ordinary_disposition fields must be nonempty strings');
      }
    }
    const stableId = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
    if (!stableId.test(disposition.group) ||
        (disposition.kind === 'alternative' && !stableId.test(disposition.option))) {
      throw new Error('Proper ordinary_disposition group and option must be kebab-case ids');
    }
    if (disposition.omission_option && (!stableId.test(disposition.omission_option) ||
        disposition.omission_option === disposition.option || disposition.when || disposition.anchor || disposition.seat)) {
      throw new Error('optional Proper must have a distinct omission option at a single unqualified seat');
    }
    if (disposition.kind === 'unplaced' &&
        ['before-frame', 'after-frame'].indexOf(disposition.region) < 0) {
      throw new Error('unplaced Proper must name the before-frame or after-frame region');
    }
    if (Object.prototype.hasOwnProperty.call(disposition, 'anchor')) {
      appointmentCoordinate(disposition.anchor);
    }
    if (Object.prototype.hasOwnProperty.call(disposition, 'seat') &&
        (!disposition.anchor || disposition.seat !== 'reading-1')) {
      throw new Error('Proper explicit seat must be reading-1 on an anchored alternative group');
    }
    if (Object.prototype.hasOwnProperty.call(disposition, 'when')) {
      appointmentWhen(disposition.when);
    }
    return disposition;
  }

  function formIdOf(proper) {
    if (proper && Object.prototype.hasOwnProperty.call(proper, 'form_id') &&
        (typeof proper.form_id !== 'string' || !proper.form_id)) {
      throw new Error('Proper form_id must be a nonempty stable identity');
    }
    return proper && proper.form_id || 'main';
  }

  const SEMANTIC_SLOTS = Object.freeze({
    'Introit': 'entrance-antiphon',
    'Entrance Antiphon': 'entrance-antiphon',
    'Collect': 'collect',
    'Epistle': 'reading-1',
    'First Reading': 'reading-1',
    'Gradual': 'gradual',
    'Responsorial Psalm': 'responsorial-psalm',
    'Second Reading': 'reading-2',
    'Alleluia': 'gospel-acclamation',
    'Tract': 'gospel-acclamation',
    'Gospel Acclamation': 'gospel-acclamation',
    'Gospel': 'gospel',
    'Offertory': 'offertory-chant',
    'Secret': 'prayer-over-offerings',
    'Prayer over the Offerings': 'prayer-over-offerings',
    'Communion': 'communion-antiphon',
    'Communion Antiphon': 'communion-antiphon',
    'Postcommunion': 'prayer-after-communion',
    'Prayer after Communion': 'prayer-after-communion'
  });

  /** `scripts/_said_words.py` gives a qualified part its plain name where its
   *  Mass has no other of that kind. */
  function semanticProperId(proper, qualified) {
    const plain = proper && proper.heading && !proper.heading.said && proper.heading.text;
    const name = plain || proper && proper.name || '';
    if (SEMANTIC_SLOTS[name]) return SEMANTIC_SLOTS[name];
    if (!qualified) return null;
    const family = /^(.+?) \(.+\)$/.exec(name);
    return family && SEMANTIC_SLOTS[family[1]] || null;
  }

  function validateAppointmentReplacement(proper) {
    const replacement = proper && proper.appointment_replacement;
    if (replacement === null || replacement === undefined) return;
    const source = replacement && replacement.source_group;
    const anchor = replacement && replacement.anchor;
    if (!replacement || typeof replacement !== 'object' || Array.isArray(replacement) ||
        Object.keys(replacement).sort().join(',') !== 'anchor,basis,source_group' ||
        !source || typeof source !== 'object' || Array.isArray(source) ||
        Object.keys(source).sort().join(',') !== 'form_id,id,mass' ||
        !['mass', 'form_id', 'id'].every((key) => typeof source[key] === 'string' && source[key]) ||
        !anchor || anchor.mass !== source.mass || anchor.form_id !== source.form_id ||
        typeof replacement.basis !== 'string' || !replacement.basis.trim()) {
      throw new Error('Proper replacement must retain its exact derived source group and anchor');
    }
    appointmentCoordinate(anchor);
    appointmentCoordinate(proper.appointment_identity);
    const originalSeat = semanticProperId({name: anchor.proper}, true);
    const replacementSeat = semanticProperId(proper, true);
    if (!originalSeat || !replacementSeat || originalSeat !== replacementSeat) {
      throw new Error('explicit Proper replacement has no matching established semantic seat');
    }
  }

  function appointmentCoordinate(value) {
    const keys = value && typeof value === 'object' && !Array.isArray(value)
      ? Object.keys(value).sort() : [];
    if (keys.join(',') !== 'form_id,mass,occurrence,proper' ||
        !['mass', 'form_id', 'proper'].every((key) =>
          typeof value[key] === 'string' && value[key].trim()) ||
        !Number.isInteger(value.occurrence) || value.occurrence < 1) {
      throw new Error('Proper appointment coordinate must name exact mass, form_id, proper and occurrence');
    }
    return JSON.stringify([value.mass, value.form_id, value.proper, value.occurrence]);
  }

  function appointmentWhen(value) {
    if (!value || typeof value !== 'object' || Array.isArray(value) ||
        Object.keys(value).sort().join(',') !== 'fact,in' ||
        typeof value.fact !== 'string' || !value.fact ||
        !Array.isArray(value.in) || !value.in.length ||
        value.in.some((one) => typeof one !== 'string' || !one) ||
        new Set(value.in).size !== value.in.length) {
      throw new Error('Proper appointment when must name one source fact and unique allowed values');
    }
    return value;
  }

  // Enumerate held source material, without appointing a calendar course.
  function properCycleSelections(proper) {
    const selections = [];
    [['cycles', 'sunday', ['A', 'B', 'C']], ['weekday_cycles', 'weekday', ['I', 'II']]].forEach((definition) => {
      const family = definition[0];
      const owners = proper && proper[family] || {};
      if (typeof owners !== 'object' || Array.isArray(owners)) {
        throw new Error(family + ' must carry a mapping of authored Lectionary cycles');
      }
      const keys = Object.keys(owners);
      const invalid = keys.filter((key) => !definition[2].includes(key));
      if (invalid.length) throw new Error(family + ' carries unsupported Lectionary cycle keys: ' + invalid.join(', '));
      keys.sort().forEach((key) => {
        const owner = owners[key];
        if (!owner || typeof owner !== 'object' || Array.isArray(owner)) {
          throw new Error(family + ' must retain each authored Lectionary cycle owner mapping');
        }
        if ((owner.citations || owner.verses || []).length || owner.text ||
            (owner.translations || []).some((one) => one && one.text) ||
            (owner.unavailable_translations || []).length || (owner.untranslated || []).length ||
            owner.latin && owner.latin.withheld || owner.text_status) {
          selections.push({key, dimension: definition[1], family});
        }
      });
    });
    return selections;
  }

  function sourcePathRelationOf(proper) {
    if (!proper || !Object.prototype.hasOwnProperty.call(proper, 'source_path_relation')) return null;
    const id = proper.source_path_relation;
    if (typeof id !== 'string' || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(id)) {
      throw new Error('source_path_relation must identify one exact producer-derived source relation');
    }
    appointmentCoordinate(proper.appointment_identity);
    return id;
  }

  function prepareSourcePaths(rows, supplied, groups, choices, staticMarkers) {
    const definitions = supplied.sourcePaths === undefined ? [] : supplied.sourcePaths;
    if (!Array.isArray(definitions)) throw new Error('proper_source_paths must be a source-owned relation list');
    if (definitions.length && !['day', 'propers'].includes(supplied.entrance)) {
      throw new Error('source paths require an explicit reader entrance');
    }
    const calendarCycles = supplied.calendarCycles === undefined ? {} : supplied.calendarCycles;
    if (definitions.length && (!calendarCycles || typeof calendarCycles !== 'object' || Array.isArray(calendarCycles) ||
        Object.keys(calendarCycles).some((family) => !['sunday', 'weekday'].includes(family) ||
          calendarCycles[family] !== null && !(family === 'sunday' ? ['A', 'B', 'C'] : ['I', 'II']).includes(calendarCycles[family])))) {
      throw new Error('source path received an unheld owner calendar cycle');
    }
    const result = {owned: new Map(), admitted: new Map(), pathIds: new Set(), ownedGroups: new Map(),
      selections: {}, unresolved: [], availability: {}, plans: []};
    const byCoordinate = new Map();
    rows.forEach((row) => {
      const selections = properCycleSelections(row.proper);
      if (definitions.length && new Set(selections.map((one) => one.family)).size > 1) {
        throw new Error('Proper carries both Sunday and weekday Lectionary cycle families');
      }
      if (row.proper.appointment_identity) byCoordinate.set(appointmentCoordinate(row.proper.appointment_identity), row);
      sourcePathRelationOf(row.proper);
    });
    const stable = (value) => typeof value === 'string' && /^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(value);
    const exact = (value, keys) => value && typeof value === 'object' && !Array.isArray(value) &&
      Object.keys(value).sort().join(',') === keys.slice().sort().join(',');
    const facts = supplied.conditionFacts === undefined ? {} : supplied.conditionFacts;
    if (!facts || typeof facts !== 'object' || Array.isArray(facts) ||
        Object.keys(facts).some((id) => !stable(id) || ![true, false, null].includes(facts[id]))) {
      throw new Error('source path condition facts must be trusted boolean values or explicit unknown');
    }
    const declaredFacts = new Set();
    const relationIds = new Set();
    definitions.forEach((relation) => {
      if (!exact(relation, ['id', 'form_id', 'basis', 'paths', 'source_edition']) ||
          !stable(relation.id) || !stable(relation.form_id) ||
          typeof relation.basis !== 'string' || !relation.basis.trim() ||
          !stable(relation.source_edition) || !Array.isArray(relation.paths) || !relation.paths.length) {
        throw new Error('source path relation must retain its exact source owner, basis and declared paths');
      }
      const foreignRelation = relation.source_edition !== supplied.calendar;
      if (foreignRelation && !staticMarkers) {
        throw foreignApplicabilityError('path', relation.source_edition, supplied.calendar, relation.basis);
      }
      const id = relation.form_id + '/' + relation.id;
      if (relationIds.has(id) || groups.has(id)) throw new Error('source relation id repeats or collides with an actual Proper group');
      relationIds.add(id);
      if (relation.form_id !== supplied.formId) return;
      result.pathIds.add(id);
      const pathIds = new Set();
      const options = new Map();
      const relationExtent = new Set();
      relation.paths.forEach((path) => {
        const fields = ['id', 'standing', 'calendar_cycles', 'choices', 'members'];
        if (path && Object.prototype.hasOwnProperty.call(path, 'when')) fields.push('when');
        if (!exact(path, fields) || !stable(path.id) || pathIds.has(path.id) ||
            !['principal', 'optional'].includes(path.standing) ||
            !exact(path.calendar_cycles, ['family', 'in']) ||
            !['sunday', 'weekday'].includes(path.calendar_cycles.family) ||
            !Array.isArray(path.calendar_cycles.in) || !path.calendar_cycles.in.length ||
            new Set(path.calendar_cycles.in).size !== path.calendar_cycles.in.length ||
            path.calendar_cycles.in.some((cycle) => !(path.calendar_cycles.family === 'sunday'
              ? ['A', 'B', 'C'] : ['I', 'II']).includes(cycle)) ||
            !path.choices || typeof path.choices !== 'object' || Array.isArray(path.choices) ||
            !Array.isArray(path.members) || !path.members.length) {
          throw new Error('source path must be one exact declared tuple with source standing and cycle scope');
        }
        pathIds.add(path.id);
        let condition = true;
        if (path.when) {
          if (!exact(path.when, ['fact', 'is']) || !stable(path.when.fact) || typeof path.when.is !== 'boolean') {
            throw new Error('source path condition must name one source-owned boolean fact');
          }
          declaredFacts.add(path.when.fact);
          const value = Object.prototype.hasOwnProperty.call(facts, path.when.fact) ? facts[path.when.fact] : undefined;
          condition = value === undefined || value === null ? null : value === path.when.is;
        }
        const memberRows = new Map();
        path.members.forEach((member) => {
          if (!exact(member, ['appointment', 'material_cycle'])) throw new Error('source path member must name exact appointment and material cycle');
          const coordinate = appointmentCoordinate(member.appointment);
          if (member.appointment.mass !== supplied.mass || member.appointment.form_id !== relation.form_id ||
              memberRows.has(coordinate) || !byCoordinate.has(coordinate)) {
            throw new Error('source path names a duplicate, foreign or missing appointment');
          }
          const row = byCoordinate.get(coordinate);
          if (sourcePathRelationOf(row.proper) !== relation.id || row.proper.name !== member.appointment.proper ||
              formIdOf(row.proper) !== member.appointment.form_id) {
            throw new Error('source path member guard disagrees with its exact relation or appointment');
          }
          if (foreignRelation) {
            const marker = staticMarkers.get(row.sourceIndex);
            if (!marker || marker.source_edition !== relation.source_edition || marker.target_edition !== supplied.calendar) {
              throw new Error('foreign source path requires every original unsupported applicability marker');
            }
          }
          const selector = member.material_cycle;
          const held = properCycleSelections(row.proper);
          if (!exact(selector, ['family', 'cycle']) ||
              (selector.family === null ? selector.cycle !== 'all' || held.length !== 0 :
                !held.some((one) => one.family === selector.family && one.key === selector.cycle))) {
            throw new Error('source path material cycle is not held on its exact source appointment');
          }
          memberRows.set(coordinate, {row, selector,
            owner: selector.family === null ? null : row.proper[selector.family][selector.cycle]});
          relationExtent.add(coordinate);
          const disposition = dispositionOf(row.proper);
          if (disposition && disposition.kind === 'alternative' && path.choices[disposition.group] !== disposition.option) {
            throw new Error('source path member contradicts its exact actual-group option tuple');
          }
        });
        Object.keys(path.choices).forEach((group) => {
          const scoped = relation.form_id + '/' + group;
          const option = path.choices[group];
          if (!stable(group) || !stable(option) || !groups.has(scoped) || !groups.get(scoped).has(option)) {
            throw new Error('source path tuple names an unheld actual group or option');
          }
          const bundle = rows.filter((row) => {
            const disposition = dispositionOf(row.proper);
            return disposition && disposition.kind === 'alternative' && formIdOf(row.proper) === relation.form_id &&
              disposition.group === group && disposition.option === option;
          });
          if (!bundle.length || bundle.some((row) => !row.proper.appointment_identity ||
              !memberRows.has(appointmentCoordinate(row.proper.appointment_identity)))) {
            throw new Error('source path must conserve the complete selected source option bundle');
          }
          if (result.ownedGroups.has(scoped) && result.ownedGroups.get(scoped) !== id) {
            throw new Error('source path relations cannot share an actual Proper group');
          }
          result.ownedGroups.set(scoped, id);
        });
        const cycles = supplied.calendarCycles || {};
        const course = cycles[path.calendar_cycles.family];
        if (course !== undefined && course !== null && !(path.calendar_cycles.family === 'sunday'
            ? ['A', 'B', 'C'] : ['I', 'II']).includes(course)) {
          throw new Error('source path received an unheld owner calendar cycle');
        }
        const calendar = course === undefined || course === null ? null : path.calendar_cycles.in.includes(course);
        const applicable = calendar === false || condition === false ? false :
          calendar === true && condition === true ? true : null;
        options.set(path.id, {path, members: memberRows, applicable, condition,
          calendar, reason: condition === null ? 'source-condition-unresolved' :
            calendar === null ? 'calendar-cycle-unresolved' : applicable === false ? 'source-path-inapplicable' : null});
      });
      relationExtent.forEach((coordinate) => {
        if (result.owned.has(coordinate)) throw new Error('source path relation extents overlap');
        result.owned.set(coordinate, id);
      });
      result.ownedGroups.forEach((owner, groupId) => {
        if (owner !== id) return;
        rows.forEach((row) => {
          const disposition = dispositionOf(row.proper);
          if (disposition && disposition.kind === 'alternative' &&
              formIdOf(row.proper) + '/' + disposition.group === groupId &&
              (!row.proper.appointment_identity || !relationExtent.has(appointmentCoordinate(row.proper.appointment_identity)))) {
            throw new Error('source path relation must own the complete raw extent of each coupled actual group');
          }
        });
      });
      result.plans.push({relation: relation, paths: Array.from(options.values()).map((option) => ({
        path: option.path, members: new Set(Array.from(option.members.values(), (member) => member.row.sourceIndex))
      }))});
      const requested = choices[id];
      if (requested !== undefined && !options.has(requested)) throw new Error('explicit source relation path is not held');
      const possible = Array.from(options).filter((entry) => entry[1].applicable !== false);
      const selected = requested !== undefined ? options.get(requested) :
        possible.length === 1 && possible[0][1].applicable === true ? possible[0][1] : null;
      if (selected && (selected.applicable === false || selected.condition === null ||
          selected.calendar === null && supplied.entrance === 'day')) {
        throw new Error(selected.reason || 'source path applicability remains unresolved');
      }
      result.selections[id] = {state: selected ? 'selected' : 'required', option: selected ? selected.path.id : null};
      result.availability[id] = Object.fromEntries(Array.from(options, ([key, option]) => [key, {
        state: option.applicable === true ? 'applicable' : option.applicable === false ? 'inapplicable' :
          option.condition === true && supplied.entrance === 'propers' ? 'applicable' : 'unresolved',
        reason: option.reason
      }]));
      if (!selected) result.unresolved.push({kind: 'source-path-required', relation: relation.id,
        form_id: relation.form_id, basis: relation.basis,
        conditions: Array.from(options.values()).filter((one) => one.condition === null).map((one) => one.path.when)});
      result.ownedGroups.forEach((owner, groupId) => {
        if (owner === id && Object.prototype.hasOwnProperty.call(choices, groupId) &&
            (!selected || !Object.prototype.hasOwnProperty.call(selected.path.choices, groupId.slice(relation.form_id.length + 1)))) {
          throw new Error('correlated Proper group choices require their complete selected source path');
        }
      });
      if (selected) {
        Object.keys(selected.path.choices).forEach((group) => {
          const scoped = relation.form_id + '/' + group;
          if (choices[scoped] !== undefined && choices[scoped] !== selected.path.choices[group]) {
            throw new Error('explicit Proper choices mix incompatible correlated source paths');
          }
          choices[scoped] = selected.path.choices[group];
        });
        selected.members.forEach((member) => result.admitted.set(member.row.sourceIndex, member));
      }
    });
    Object.keys(facts).forEach((id) => { if (!declaredFacts.has(id)) throw new Error('source path received an undeclared condition fact'); });
    rows.forEach((row) => {
      const guard = sourcePathRelationOf(row.proper);
      if (guard && (!row.proper.appointment_identity ||
          result.owned.get(appointmentCoordinate(row.proper.appointment_identity)) !== formIdOf(row.proper) + '/' + guard)) {
        throw new Error('source_path_relation has no exact held relation membership');
      }
    });
    if (definitions.length) {
      const shapeRows = rows.map((row) => {
        const proper = Object.assign({}, row.proper);
        delete proper.source_path_relation;
        if (proper.ordinary_disposition && proper.ordinary_disposition.kind === 'conditional') delete proper.ordinary_disposition;
        return {proper, sourceIndex: row.sourceIndex};
      });
      const shapeSelections = Object.fromEntries(Array.from(groups.keys(), (id) => [id, {state: 'required', option: null}]));
      properUnits(shapeRows, null, null, shapeSelections);
    }
    return result;
  }

  // Producer-derived foreign applicability is independent of held body text.
  // Preserve the row for source inspection; refuse execution in this edition.
  function appointmentApplicabilityOf(proper, calendar) {
    if (!proper || !Object.prototype.hasOwnProperty.call(proper, 'appointment_applicability')) return null;
    const marker = proper.appointment_applicability;
    const edition = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
    if (!marker || typeof marker !== 'object' || Array.isArray(marker) ||
        Object.keys(marker).sort().join(',') !== 'basis,reason,source_edition,state,target_edition' ||
        marker.state !== 'unresolved' || marker.reason !== 'foreign-source-applicability' ||
        typeof marker.source_edition !== 'string' || !edition.test(marker.source_edition) ||
        typeof marker.target_edition !== 'string' || !edition.test(marker.target_edition) ||
        marker.source_edition === marker.target_edition ||
        (calendar !== undefined && marker.target_edition !== calendar) ||
        typeof marker.basis !== 'string' || !marker.basis.trim()) {
      throw new Error('Proper appointment_applicability must retain exact unresolved foreign editions and source basis');
    }
    return marker;
  }

  function foreignApplicabilityError(type, source, target, basis) {
    const error = new Error('unsupported foreign-source ' + type + ' applicability from ' + source +
      ' in ' + target + '; source condition remains unresolved: ' + basis);
    error.appointmentApplicability = {source, target, basis};
    return error;
  }

  function assertSupportedAppointmentApplicability(proper, calendar) {
    const marker = appointmentApplicabilityOf(proper, calendar);
    if (!marker) return;
    throw foreignApplicabilityError('Proper', marker.source_edition, marker.target_edition, marker.basis);
  }

  /** Project only positive canonical owner tuples; never resolve a calendar. */
  function projectProperUsage(context, date) {
    const owns = (record, keys) => record && typeof record === 'object' && !Array.isArray(record) &&
      keys.every((key) => Object.prototype.hasOwnProperty.call(record, key));
    if (!owns(context, ['calendar', 'entrance', 'branch', 'readable', 'mass', 'formId']) || !context || typeof context !== 'object' || Array.isArray(context) ||
        typeof context.calendar !== 'string' || !context.calendar || context.entrance !== 'day' ||
        !context.mass || typeof context.mass !== 'object' || Array.isArray(context.mass) ||
        !owns(context.mass, ['key']) || typeof context.mass.key !== 'string' || !context.mass.key ||
        typeof context.formId !== 'string' || !context.formId) return null;
    if ('forms' in context.mass && !Object.prototype.hasOwnProperty.call(context.mass, 'forms')) return null;
    const forms = context.mass.forms;
    if (forms !== undefined && !Array.isArray(forms)) return null;
    if (!forms || !forms.length) {
      if (context.formId !== 'main') return null;
    } else {
      const matchingForms = forms.filter((form) => form && form.id === context.formId);
      if (matchingForms.length !== 1 || !owns(matchingForms[0], ['id'])) return null;
    }
    const branch = context.branch;
    const readable = context.readable;
    if (!owns(branch, ['settled', 'choiceRequired', 'choice', 'massChoices', 'unsettled', 'readable', 'candidates', 'winner']) || branch.settled !== true || branch.choiceRequired !== false || branch.choice !== null ||
        !Array.isArray(branch.massChoices) || branch.massChoices.length ||
        !Array.isArray(branch.unsettled) || branch.unsettled.length ||
        !Array.isArray(branch.readable) || !Array.isArray(branch.candidates) ||
        !owns(readable, ['state', 'id', 'key']) || readable.state !== 'said' || readable.key !== context.mass.key ||
        typeof readable.id !== 'string' || !readable.id) return null;
    const said = branch.readable.filter((one) => one && (one.state === 'said' || one.id === readable.id));
    if (said.length !== 1 || !owns(said[0], ['state', 'id', 'key']) || said[0].state !== 'said' ||
        said[0].id !== readable.id || said[0].key !== readable.key) return null;
    const winner = branch.winner;
    if (!owns(winner, ['id', 'key', 'source', 'nature', 'optional', 'formulary']) || winner.id !== readable.id || winner.optional !== false) return null;
    const candidates = branch.candidates.filter((one) => one && one.id === winner.id);
    if (candidates.length !== 1) return null;
    const candidate = candidates[0];
    if (!owns(candidate, ['id', 'key', 'source', 'nature', 'competes', 'certain', 'formulary', 'rule']) || candidate.competes !== true || candidate.certain !== true ||
        candidate.key !== winner.key || candidate.source !== winner.source || candidate.nature !== winner.nature) return null;
    if (context.calendar === 'roman-pre-1955' && context.mass.key === 'vigil-nativity-lord' &&
        winner.key === context.mass.key && winner.id === winner.key && winner.nature === 'vigil' &&
        winner.source === 'index' && winner.formulary === null && candidate.formulary === null &&
        owns(candidate.rule, ['origin', 'rule']) && candidate.rule.origin === 'fixed-date' &&
        typeof candidate.rule.rule === 'string' && candidate.rule.rule && /^\d{4}-12-24$/.test(date || '')) {
      return new Date(date + 'T00:00:00Z').getUTCDay() === 0 ? 'sunday-nativity-vigil' : 'weekday-nativity-vigil';
    }
    if (winner.nature === 'sunday' && winner.source === 'index' &&
        winner.id === context.mass.key && winner.key === context.mass.key &&
        Object.prototype.hasOwnProperty.call(winner, 'formulary') && winner.formulary === null &&
        Object.prototype.hasOwnProperty.call(candidate, 'formulary') && candidate.formulary === null &&
        owns(candidate.rule, ['origin', 'rule']) && candidate.rule.origin === 'temporal' &&
        typeof candidate.rule.rule === 'string' && candidate.rule.rule) return 'own-sunday';
    if (winner.nature !== 'feria' || winner.source !== 'implied' || winner.key !== null) return null;
    const own = winner.formulary; const held = candidate.formulary;
    if (!owns(own, ['kind', 'key', 'known', 'rule']) || !owns(held, ['kind', 'key', 'known', 'rule']) || own.kind !== 'borrowed' || held.kind !== 'borrowed' ||
        own.key !== context.mass.key || held.key !== own.key || own.known !== true || held.known !== true ||
        !owns(own.rule, ['origin', 'rule']) || !owns(held.rule, ['origin', 'rule']) || own.rule.origin !== 'ferial' || held.rule.origin !== 'ferial' ||
        typeof own.rule.rule !== 'string' || !own.rule.rule || held.rule.rule !== own.rule.rule) return null;
    return 'borrowed-feria';
  }

  /** Source predicates consume an existing owner's season; no date is derived. */
  function prepareProperAppointments(propers, context) {
    const rows = (propers || []).map(properRow);
    const supplied = context || {};
    const requestedChoices = supplied.choices || {};
    if (!requestedChoices || typeof requestedChoices !== 'object' || Array.isArray(requestedChoices)) {
      throw new Error('Proper appointment choices must be a mapping');
    }
    const choices = Object.assign({}, requestedChoices);
    const groups = new Map();
    const coordinates = new Set();
    const conditions = [];
    const conditionalGroups = new Map();
    const domains = new Map();
    const facts = supplied.facts || {};
    let usesUsage = false;
    let usage = null;
    function domainFor(when) {
      appointmentWhen(when);
      if (domains.has(when.fact)) {
        const held = domains.get(when.fact);
        if (when.in.some((value) => !held.values.includes(value))) {
          throw new Error('Proper condition names an unheld source fact value');
        }
        return held;
      }
      const fact = Object.prototype.hasOwnProperty.call(facts, when.fact) ? facts[when.fact] : undefined;
      const selectors = fact && ['season_values', 'mass_values', 'usage_values'].filter((key) =>
        Object.prototype.hasOwnProperty.call(fact, key));
      const selector = selectors && selectors.length === 1 ? selectors[0] : null;
      if (!fact || typeof fact !== 'object' || Array.isArray(fact) || !selector ||
          Object.keys(fact).sort().join(',') !== ['basis', 'edition', selector, 'values'].sort().join(',') ||
          typeof fact.edition !== 'string' || !fact.edition || fact.edition !== supplied.calendar ||
          typeof fact.basis !== 'string' || !fact.basis.trim() ||
          !Array.isArray(fact.values) || !fact.values.length ||
          fact.values.some((value) => typeof value !== 'string' || !value) ||
          new Set(fact.values).size !== fact.values.length ||
          !fact[selector] || typeof fact[selector] !== 'object' || Array.isArray(fact[selector]) ||
          !Object.keys(fact[selector]).length || Object.keys(fact[selector]).some((key) => {
            if (!key || key.trim() !== key) return true;
            const entry = fact[selector][key];
            if (selector === 'season_values') return entry !== null && !fact.values.includes(entry);
            if (selector === 'usage_values') return typeof entry !== 'string' || !fact.values.includes(entry);
            return !entry || typeof entry !== 'object' || Array.isArray(entry) ||
              Object.keys(entry).sort().join(',') !== 'basis,value' ||
              !fact.values.includes(entry.value) || typeof entry.basis !== 'string' || !entry.basis.trim();
          })) {
        throw new Error('Proper appointment fact is unheld, malformed or belongs to another edition');
      }
      if (selector === 'usage_values' && Object.keys(fact.usage_values).sort().join(',') !== 'borrowed-feria,own-sunday' &&
          !(supplied.calendar === 'roman-pre-1955' && Object.keys(fact.usage_values).sort().join(',') ===
            'sunday-nativity-vigil,weekday-nativity-vigil')) {
        throw new Error('Proper usage selector requires exactly own-sunday and borrowed-feria source bindings');
      }
      if (when.in.some((value) => !fact.values.includes(value))) {
        throw new Error('Proper condition names an unheld source fact value');
      }
      if (!['day', 'propers'].includes(supplied.entrance)) {
        throw new Error('Proper applicability requires an explicit reader entrance');
      }
      if ((supplied.date != null && (typeof supplied.date !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(supplied.date))) ||
          (supplied.season != null && (typeof supplied.season !== 'string' || !supplied.season))) {
        throw new Error('Proper applicability requires a held owner date and season or explicit absence');
      }
      if (supplied.entrance === 'propers' && (supplied.date || supplied.season)) {
        throw new Error('date-independent Propers cannot consume a calendar season');
      }
      let value = null;
      if (selector === 'usage_values') {
        usesUsage = true;
        const evidence = Object.prototype.hasOwnProperty.call(supplied, 'usageContext') ? supplied.usageContext : undefined;
        const formIds = new Set(rows.map((row) => formIdOf(row.proper)));
        if (evidence && evidence.calendar === supplied.calendar && evidence.entrance === supplied.entrance &&
            evidence.mass && evidence.mass.key === supplied.mass && formIds.size === 1 && formIds.has(evidence.formId)) {
          usage = projectProperUsage(evidence, supplied.date);
        }
        if (usage !== null && Object.hasOwn(fact.usage_values, usage)) value = fact.usage_values[usage];
      } else if (selector === 'mass_values') {
        if (supplied.mass != null && (typeof supplied.mass !== 'string' || !supplied.mass || supplied.mass.trim() !== supplied.mass)) {
          throw new Error('Proper applicability requires an exact validated source Mass key or explicit unknown');
        }
        if (typeof supplied.mass === 'string' && Object.prototype.hasOwnProperty.call(fact.mass_values, supplied.mass)) value = fact.mass_values[supplied.mass].value;
      } else if (supplied.entrance === 'day' && supplied.date && supplied.season) {
        if (!Object.prototype.hasOwnProperty.call(fact.season_values, supplied.season)) {
          throw new Error('Proper applicability received an unheld owner season');
        }
        value = fact.season_values[supplied.season];
      }
      const held = {values: fact.values, domain: value === null ? fact.values.slice() : [value],
        selector: selector, known: value !== null};
      domains.set(when.fact, held);
      return held;
    }
    rows.forEach((row) => {
      const proper = row.proper;
      assertSupportedAppointmentApplicability(proper, supplied.calendar);
      validateAppointmentReplacement(proper);
      if (proper && Object.prototype.hasOwnProperty.call(proper, 'appointment_identity')) {
        const coordinate = appointmentCoordinate(proper.appointment_identity);
        if (coordinates.has(coordinate)) throw new Error('duplicate Proper appointment coordinate');
        coordinates.add(coordinate);
      }
      const disposition = dispositionOf(proper);
      if (!disposition) return;
      if (disposition.when || disposition.anchor || disposition.kind === 'conditional') {
        appointmentCoordinate(proper.appointment_identity);
      }
      if (disposition.when) domainFor(disposition.when);
      if (disposition.kind === 'conditional') {
        const id = proper.appointment_identity.mass + '/' + proper.appointment_identity.form_id + '/' + disposition.group;
        const definition = JSON.stringify([disposition.basis, disposition.when]);
        if (conditionalGroups.has(id) && conditionalGroups.get(id) !== definition) {
          throw new Error('conditional Proper group must retain one source basis and condition');
        }
        conditionalGroups.set(id, definition);
        conditions.push({row, disposition});
        return;
      }
      if (disposition.kind !== 'alternative') return;
      const id = formIdOf(proper) + '/' + disposition.group;
      if (!groups.has(id)) groups.set(id, new Map());
      const options = groups.get(id);
      const prior = options.get(disposition.option);
      if (options.has(disposition.option) && JSON.stringify(prior || null) !== JSON.stringify(disposition.when || null)) {
        throw new Error('Proper option members disagree about source applicability');
      }
      options.set(disposition.option, disposition.when || null);
      if (disposition.omission_option) options.set(disposition.omission_option, null);
    });
    // Feria V in Cena Domini nn. 34–36 prints the solemn ending for the
    // appointed Mass and delegates permission for Low Masses to the Ordinary.
    const palmGospel = 'main/palm-mass-gospel';
    if (supplied.calendar === 'roman-1962' && supplied.mass === 'palm-sunday' &&
        groups.has(palmGospel) && !Object.prototype.hasOwnProperty.call(choices, palmGospel)) {
      // The book appoints the Passion. Rubric 11 permits a priest who has
      // already celebrated to choose the substitute at his second or third Low Mass.
      choices[palmGospel] = 'passion';
    }
    const eveningDismissal = 'main/maundy-dismissal';
    const isMaundyEvening = supplied.calendar === 'roman-1962' &&
      supplied.mass === 'mass-of-the-lords-supper' && groups.has(eveningDismissal);
    if (isMaundyEvening && !Object.prototype.hasOwnProperty.call(choices, eveningDismissal)) {
      choices[eveningDismissal] = 'solemn';
    }
    const sourcePaths = prepareSourcePaths(rows, supplied, groups, choices);
    Object.keys(choices).forEach((id) => {
      if (sourcePaths.pathIds.has(id)) return;
      const options = groups.get(id);
      if (!options || typeof choices[id] !== 'string' || !options.has(choices[id])) {
        throw new Error('explicit Proper choice is not held by the exact formulary and form');
      }
      const when = options.get(choices[id]);
      if (!when) return;
      const held = domainFor(when);
      const narrowed = held.domain.filter((value) => when.in.includes(value));
      if (!narrowed.length) throw new Error('explicit Proper choice contradicts source applicability');
      if (held.selector !== 'season_values' && !held.known && narrowed.length !== held.domain.length) {
        throw new Error(held.selector === 'mass_values'
          ? 'explicit Proper choice cannot establish unknown source Mass eligibility'
          : 'explicit Proper choice cannot establish unknown source use applicability');
      }
      held.domain = narrowed;
    });
    function stateOf(when) {
      if (!when) return true;
      const domain = domainFor(when).domain;
      const included = domain.filter((value) => when.in.includes(value));
      return included.length === domain.length ? true : included.length === 0 ? false : null;
    }
    const selections = {};
    groups.forEach((options, id) => {
      const conditional = Array.from(options.values()).filter(Boolean).length;
      if (conditional && conditional !== options.size) {
        throw new Error('Proper group must disposition applicability for every option');
      }
      let option = choices[id] || null;
      if (!option && conditional) {
        const applicable = Array.from(options).filter((entry) => stateOf(entry[1]) !== false);
        if (!applicable.length) throw new Error('source applicability appoints no Proper option');
        if (applicable.length === 1 && stateOf(applicable[0][1]) === true) option = applicable[0][0];
      }
      selections[id] = {state: option ? 'selected' : 'required', option};
    });
    const unresolved = [];
    const inactive = [];
    const byIndex = new Map(conditions.map((condition) => [condition.row.sourceIndex, condition]));
    const active = rows.filter((row) => {
      if (row.proper.appointment_identity &&
          sourcePaths.owned.has(appointmentCoordinate(row.proper.appointment_identity)) &&
          !sourcePaths.admitted.has(row.sourceIndex)) return false;
      const dispositionAtEnd = dispositionOf(row.proper);
      if (isMaundyEvening && choices[eveningDismissal] === 'authorized-low-mass' &&
          dispositionAtEnd && dispositionAtEnd.kind === 'unplaced' &&
          dispositionAtEnd.group === 'maundy-procession-after-solemn-mass') {
        inactive.push({reason: 'low-mass-without-procession', group: dispositionAtEnd.group,
          sourceIndex: row.sourceIndex, basis: dispositionAtEnd.basis});
        return false;
      }
      const condition = byIndex.get(row.sourceIndex);
      if (!condition) return true;
      const disposition = condition.disposition;
      const state = stateOf(disposition.when);
      const record = {
        kind: 'conditional-proper-appointment', group: disposition.group,
        appointment: row.proper.appointment_identity, sourceIndex: row.sourceIndex,
        basis: disposition.basis, when: disposition.when
      };
      if (state === null) unresolved.push(record);
      if (state === false) inactive.push(Object.assign({reason: 'predicate-false'}, record));
      return state === true;
    }).map((row) => {
      const material = sourcePaths.admitted.get(row.sourceIndex);
      if (!byIndex.has(row.sourceIndex) && !material) return row;
      const proper = Object.assign({}, row.proper);
      if (byIndex.has(row.sourceIndex) || material && proper.ordinary_disposition &&
          proper.ordinary_disposition.kind === 'alternative') delete proper.ordinary_disposition;
      if (material) delete proper.source_path_relation;
      return Object.assign({proper, sourceIndex: row.sourceIndex}, material
        ? {materialCycle: material.selector, materialOwner: material.owner} : {});
    });
    const materialSelections = {};
    sourcePaths.admitted.forEach((material, index) => {
      if (!active.some((row) => row.sourceIndex === index)) {
        throw new Error('selected source path conflicts with another appointment condition');
      }
      materialSelections[index] = material.selector;
    });
    return Object.assign({rows: active, selections, unresolved, inactive, materialSelections,
      sourcePathSelections: sourcePaths.selections, sourcePathUnresolved: sourcePaths.unresolved,
      sourcePathAvailability: sourcePaths.availability}, usesUsage ? {usage: usage} : {});
  }

  /**
   * Collapse only source-authored alternative annotations.  Every source row
   * survives inside exactly one unit with its original sourceIndex; a group is
   * atomic only after all of its members independently resolve to the same
   * Ordinary slot. An explicit reading-1 qualification belongs only to this
   * anchored source group and cannot override a known native semantic role.
   * No array position selects an option.
   */
  function properUnits(propers, seating, isPlaceholder, selections) {
    const rows = (propers || []).map(properRow).filter(function (row) {
      assertSupportedAppointmentApplicability(row.proper);
      if (sourcePathRelationOf(row.proper)) throw new Error('source path membership must be prepared before Proper seating');
      return !(isPlaceholder && isPlaceholder(row.proper));
    });
    const units = [];
    const alternativeGroups = new Set();
    const unplacedGroups = new Map();
    const anchored = new Map();
    const coordinates = new Map();
    rows.forEach((row) => {
      if (row.proper && row.proper.appointment_identity) {
        const coordinate = appointmentCoordinate(row.proper.appointment_identity);
        if (coordinates.has(coordinate)) throw new Error('duplicate Proper appointment coordinate');
        coordinates.set(coordinate, row);
      }
      const disposition = dispositionOf(row.proper);
      if (!disposition || !disposition.anchor) return;
      const id = formIdOf(row.proper) + '/' + disposition.group;
      if (!anchored.has(id)) anchored.set(id, []);
      anchored.get(id).push({proper: row.proper, sourceIndex: row.sourceIndex, option: disposition.option});
    });
    anchored.forEach((members, id) => {
      const principal = dispositionOf(members[0].proper);
      const anchor = appointmentCoordinate(principal.anchor);
      members.forEach((member) => {
        const disposition = dispositionOf(member.proper);
        const identity = member.proper.appointment_identity;
        appointmentCoordinate(identity);
        if (identity.mass !== principal.anchor.mass || identity.form_id !== principal.anchor.form_id ||
            appointmentCoordinate(disposition.anchor) !== anchor || disposition.basis !== principal.basis ||
            disposition.seat !== principal.seat) {
          throw new Error('anchored Proper group must retain one exact owner, anchor, source basis and seat qualification');
        }
      });
      if (!members.some((member) => appointmentCoordinate(member.proper.appointment_identity) === anchor)) {
        throw new Error('Proper group anchor must be an exact member of the same source group');
      }
      rows.forEach((row) => {
        const disposition = dispositionOf(row.proper);
        if (disposition && disposition.kind === 'alternative' &&
            formIdOf(row.proper) + '/' + disposition.group === id && !disposition.anchor) {
          throw new Error('anchored Proper group cannot mix anchored and contiguous members');
        }
      });
    });

    function appendChoice(members, disposition, sourceIndex) {
      const byOption = new Map();
      const formIds = new Set(members.map((member) => formIdOf(member.proper)));
      if (formIds.size !== 1) throw new Error('alternative Proper group must belong to one stable Mass form');
      members.forEach((member) => {
        if (!byOption.has(member.option)) byOption.set(member.option, []);
        const bundle = byOption.get(member.option);
        if (bundle.length && bundle[bundle.length - 1].sourceIndex >= member.sourceIndex) {
          throw new Error('Proper option bundle must preserve original source order');
        }
        bundle.push({proper: member.proper, sourceIndex: member.sourceIndex});
      });
      if (disposition.omission_option) {
        if (members.length !== 1 || byOption.has(disposition.omission_option)) {
          throw new Error('omission must belong to exactly one independently optional Proper');
        }
        byOption.set(disposition.omission_option, []);
      }
      if (byOption.size < 2) throw new Error('alternative Proper group must carry at least two distinct options');
      if (disposition.anchor) {
        const semanticIds = new Set(members.map((member) => semanticProperId(member.proper, true)));
        const explicitSeat = disposition.seat;
        if (explicitSeat
            ? Array.from(semanticIds).some((id) => id !== null && id !== explicitSeat)
            : semanticIds.size !== 1 || semanticIds.has(null)) {
          throw new Error('anchored Proper group must share one established semantic seat');
        }
      }
      let ordinal = null;
      if (seating) members.forEach((member) => {
        const found = usableSlotOf(seating, member.proper);
        if (found < 0 || (ordinal !== null && found !== ordinal)) {
          throw new Error('alternative Proper group must share one usable semantic Ordinary seat');
        }
        ordinal = found;
      });
      const formId = Array.from(formIds)[0];
      const id = formId + '/' + disposition.group;
      const selection = selections && selections[id];
      if (members.some((member) => dispositionOf(member.proper).when) && !selection) {
        throw new Error('source applicability must be prepared before Proper seating');
      }
      if (selection && (Object.keys(selection).sort().join(',') !== 'option,state' ||
          !['selected', 'required'].includes(selection.state) ||
          (selection.state === 'selected' ? !byOption.has(selection.option) : selection.option !== null))) {
        throw new Error('Proper selection does not name one exact held source option');
      }
      units.push({
        kind: 'proper_choice', group: disposition.group, basis: disposition.basis,
        formId, sourceIndex, ordinal, seat: ordinal === null ? null : seating.slots[ordinal],
        options: Array.from(byOption, ([id, rows]) => id === disposition.omission_option
          ? {id, rows, omission: true} : {id, rows}),
        selection: selection || {state: 'required', option: null}
      });
    }

    for (let index = 0; index < rows.length;) {
      const row = rows[index];
      const disposition = dispositionOf(row.proper);
      if (!disposition) {
        units.push({ kind: 'proper', proper: row.proper, sourceIndex: row.sourceIndex, seat: null });
        index += 1;
        continue;
      }
      if (disposition.kind === 'conditional') {
        throw new Error('conditional Proper applicability must be prepared before seating');
      }
      if (disposition.anchor) {
        if (appointmentCoordinate(row.proper.appointment_identity) === appointmentCoordinate(disposition.anchor)) {
          if (alternativeGroups.has(disposition.group) || unplacedGroups.has(disposition.group)) {
            throw new Error('Proper group cannot repeat or mix alternative and unplaced rows');
          }
          alternativeGroups.add(disposition.group);
          appendChoice(anchored.get(formIdOf(row.proper) + '/' + disposition.group), disposition, row.sourceIndex);
        }
        index += 1;
        continue;
      }
      if (disposition.kind === 'unplaced') {
        if (seating && usableSlotOf(seating, row.proper) >= 0) {
          throw new Error('unplaced Proper annotation is stale because a usable slot now claims it');
        }
        if (alternativeGroups.has(disposition.group)) {
          throw new Error('ordinary_disposition group cannot be both alternative and unplaced');
        }
        const held = unplacedGroups.get(disposition.group);
        if (held && (held.region !== disposition.region || held.basis !== disposition.basis)) {
          throw new Error('unplaced Proper group must retain one region and source basis');
        }
        unplacedGroups.set(disposition.group, disposition);
        units.push({
          kind: 'proper', proper: row.proper, sourceIndex: row.sourceIndex,
          seat: {
            key: 'unplaced/' + disposition.group,
            placement: 'unseated', region: disposition.region,
            basis: disposition.basis, group: disposition.group,
            formId: formIdOf(row.proper)
          }
        });
        index += 1;
        continue;
      }

      if (alternativeGroups.has(disposition.group) || unplacedGroups.has(disposition.group)) {
        throw new Error('alternative Proper group must be one contiguous source unit');
      }
      alternativeGroups.add(disposition.group);
      const members = [];
      while (index < rows.length) {
        const memberDisposition = dispositionOf(rows[index].proper);
        if (!memberDisposition || memberDisposition.kind !== 'alternative' ||
            memberDisposition.group !== disposition.group) break;
        if (memberDisposition.basis !== disposition.basis) {
          throw new Error('alternative Proper group must retain one source basis');
        }
        members.push({
          proper: rows[index].proper,
          sourceIndex: rows[index].sourceIndex,
          option: memberDisposition.option
        });
        index += 1;
      }
      appendChoice(members, disposition, members[0].sourceIndex);
    }

    // "before" and "after" are source prefix/suffix claims, not permission
    // to move a middle row around the frame.
    let phase = 'before';
    units.forEach(function (unit) {
      const region = unit.kind === 'proper' && unit.seat && unit.seat.region;
      if (region === 'before-frame') {
        if (phase !== 'before') throw new Error('before-frame Proper must be a source prefix');
      } else if (region === 'after-frame') {
        phase = 'after';
      } else {
        if (phase === 'after') throw new Error('after-frame Proper must be a source suffix');
        phase = 'frame';
      }
    });
    return units;
  }

  function assertCompleteSeating(placed) {
    const rows = (placed.before || []).concat(placed.after || []);
    for (const bucket of placed.buckets.values()) {
      rows.push.apply(rows, bucket);
    }
    const conserved = rows.reduce(function (count, row) {
      return count + (row && row.kind === 'proper_choice'
        ? (row.options || []).reduce(function (held, option) {
            return held + (option.rows || []).length;
          }, 0) : 1);
    }, 0);
    const unusable = rows.some(function (row) {
      if (!row || !row.seat) return true;
      if (row.seat.placement !== 'unseated') return !row.seat.key;
      return !row.seat.key || !row.seat.group || !row.seat.basis ||
        ['before-frame', 'after-frame'].indexOf(row.seat.region) < 0;
    });
    if (placed.broke || unusable || conserved !== placed.sourceCount) {
      throw new Error('appointed Proper has no usable semantic Ordinary seat');
    }
  }

  function seatPropers(propers, seating, isPlaceholder, selections) {
    const before = [];
    const buckets = new Map();
    const after = [];
    let reached = -1;
    let riding = null;
    let broke = false;
    const units = properUnits(propers, seating, isPlaceholder, selections);
    for (const unit of units) {
      if (unit.kind === 'proper' && unit.seat && unit.seat.region) {
        (unit.seat.region === 'before-frame' ? before : after).push(unit);
        continue;
      }
      if (broke) {
        unit.seat = null;
        after.push(unit);
        continue;
      }
      const ordinal = unit.kind === 'proper_choice'
        ? unit.ordinal : usableSlotOf(seating, unit.proper);
      if (ordinal < 0) {
        unit.seat = null;
        (riding || before).push(unit);
        continue;
      }
      if (ordinal < reached) {
        broke = true;
        unit.seat = null;
        after.push(unit);
        continue;
      }
      reached = ordinal;
      const index = seating.at[ordinal];
      riding = buckets.get(index) || [];
      buckets.set(index, riding);
      unit.seat = seating.slots[ordinal];
      const firstProper = unit.kind === 'proper_choice'
        ? unit.options[0].rows[0].proper : unit.proper;
      const frameNote = firstProper && seating.frameNotes && seating.frameNotes.get(firstProper);
      if (frameNote) unit.seat = Object.assign({}, unit.seat, {frameNote});
      const cue = unit.proper && seating.preparation && seating.preparation.get(unit.proper);
      if (cue) unit.seat = Object.assign({}, unit.seat, {lessonPreparation: cue});
      riding.push(unit);
    }
    return {
      before: before, buckets: buckets, after: after, broke: broke,
      sourceCount: units.reduce(function (count, unit) {
        return count + (unit.kind === 'proper_choice'
          ? unit.options.reduce(function (held, option) { return held + option.rows.length; }, 0)
          : 1);
      }, 0)
    };
  }

  /**
   * Static producer gate, with every source candidate conserved. This never
   * appoints a season, selects an option, or produces reading events. Predicate
   * admission uses the same owner as execution, with an explicitly unknown
   * Propers context; conditional rows then lose only that validated annotation
   * on private copies so even an inactive candidate must have a sound seat.
   * Foreign markers remain a typed limitation, never permission to execute.
   */
  function validateProperSeating(file, propers, context) {
    const supplied = context || {};
    if (!file || supplied.calendar !== file.calendar ||
        typeof supplied.form_id !== 'string' || !supplied.form_id ||
        typeof supplied.mass !== 'string' || !supplied.mass ||
        typeof supplied.full !== 'boolean' || !Array.isArray(propers) ||
        propers.some((proper) => !proper || typeof proper !== 'object' ||
          Array.isArray(proper) || typeof proper.name !== 'string' || !proper.name)) {
      throw new Error('static Proper seating requires exact calendar, Mass, form, frame and candidate rows');
    }
    const foreign = new Set();
    const foreignMarkers = new Map();
    const placeholders = new Set();
    const diagnostics = [];
    const copies = propers.map((proper, sourceIndex) => {
      const copy = Object.assign({}, proper);
      const marker = appointmentApplicabilityOf(proper, supplied.calendar);
      if (marker) {
        foreign.add(sourceIndex);
        foreignMarkers.set(sourceIndex, marker);
        diagnostics.push({kind: 'unsupported-foreign-source-applicability', sourceIndex,
          source_edition: marker.source_edition, target_edition: marker.target_edition});
        delete copy.appointment_applicability;
      }
      if (proper.name === 'Placeholder' && !marker && !proper.ordinary_disposition) placeholders.add(copy);
      return copy;
    });
    // Validate the complete exact relation before structural copies may lose
    // their guard. Calendar and actual-use facts stay explicitly unknown.
    const groups = new Map();
    copies.forEach((proper) => {
      const disposition = dispositionOf(proper);
      if (!disposition || disposition.kind !== 'alternative') return;
      const id = formIdOf(proper) + '/' + disposition.group;
      if (!groups.has(id)) groups.set(id, new Map());
      groups.get(id).set(disposition.option, disposition.when || null);
    });
    const sourcePlans = prepareSourcePaths(copies.map(properRow), {
      calendar: supplied.calendar, mass: supplied.mass, formId: supplied.form_id,
      entrance: 'propers', sourcePaths: supplied.sourcePaths,
      calendarCycles: {}, conditionFacts: {}
    }, groups, {}, foreignMarkers);
    copies.forEach((proper) => {
      if (Object.prototype.hasOwnProperty.call(proper, 'source_path_relation')) delete proper.source_path_relation;
    });
    const prepared = prepareProperAppointments(copies, {
      calendar: supplied.calendar, entrance: 'propers', date: null, season: null,
      mass: supplied.mass,
      facts: supplied.facts || {}, choices: {}
    });
    let conditionalRows = 0;
    copies.forEach((proper) => {
      const disposition = dispositionOf(proper);
      if (disposition && disposition.kind === 'conditional') {
        conditionalRows += 1;
        delete proper.ordinary_disposition;
      }
    });
    const riteContext = {calendar: supplied.calendar, mass: supplied.mass, formId: supplied.form_id, properRows: copies};
    const shown = framedElements(file, specialMassFrame(file, riteContext));
    properRitesFor(file, riteContext);
    const seating = supplied.full ? seats(file, shown, riteContext) : null;
    const units = properUnits(copies, seating, (proper) => placeholders.has(proper), prepared.selections);
    let candidates = 0;
    let choices = 0;
    function membersOf(unit) {
      return unit.kind === 'proper_choice' ? unit.options.flatMap((option) => option.rows) : [unit];
    }
    function ordinalOf(unit) {
      return unit.kind === 'proper_choice' ? unit.ordinal : usableSlotOf(seating, unit.proper);
    }
    function checkOrder(projected) {
      let reached = -1;
      projected.forEach((unit) => {
        if (!supplied.full || (unit.kind === 'proper' && unit.seat && unit.seat.region)) return;
        const ordinal = ordinalOf(unit);
        // Target foreign execution order remains unknown, while each original
        // candidate still has to pass the independent target-seat check.
        if (membersOf(unit).some((member) => foreign.has(member.sourceIndex))) return;
        if (ordinal < reached) throw new Error('static Proper candidate runs backward through Ordinary slots');
        reached = ordinal;
      });
    }
    units.forEach((unit) => {
      const members = unit.kind === 'proper_choice'
        ? unit.options.flatMap((option) => option.rows) : [unit];
      candidates += members.length;
      if (unit.kind === 'proper_choice') choices += 1;
      if (!supplied.full || (unit.kind === 'proper' && unit.seat && unit.seat.region)) return;
      const ordinal = ordinalOf(unit);
      if (ordinal < 0) {
        const name = unit.kind === 'proper' ? unit.proper.name : null;
        const qualifier = name && QUALIFIER.exec(name);
        const declared = name !== null && (file.slots || []).some((slot) =>
          (slot.propers || []).some((claim) => claim === name ||
            (slot.qualified && qualifier && claim === qualifier[1])));
        // Only an undeclared foreign standalone label has an unknown target
        // seat. A declared slot with a broken anchor still fails, and choice
        // groups retain the unchanged framed guard above.
        if (unit.kind === 'proper' && foreign.has(unit.sourceIndex) && !declared) {
          diagnostics.find((one) => one.sourceIndex === unit.sourceIndex).target_seat = {
            state: 'unknown', reason: 'not-declared-in-target-ordinary'
          };
          return;
        }
        throw new Error('static Proper candidate has no usable Ordinary seat');
      }
    });
    if (!sourcePlans.plans.length) checkOrder(units);
    else {
      const owned = (index) => copies[index].appointment_identity &&
        sourcePlans.owned.has(appointmentCoordinate(copies[index].appointment_identity));
      function project(memberIndices) {
        const rows = copies.flatMap((proper, sourceIndex) => {
          if (owned(sourceIndex) && !memberIndices.has(sourceIndex)) return [];
          if (!owned(sourceIndex)) return [{proper, sourceIndex}];
          const copy = Object.assign({}, proper);
          // The copy stands where its Mass seats the original.
          if (seating && seating.byProper.has(proper)) seating.byProper.set(copy, seating.byProper.get(proper));
          if (copy.ordinary_disposition && copy.ordinary_disposition.kind === 'alternative') delete copy.ordinary_disposition;
          if (placeholders.has(proper)) placeholders.add(copy);
          return [{proper: copy, sourceIndex}];
        });
        checkOrder(properUnits(rows, seating, (proper) => placeholders.has(proper), prepared.selections));
      }
      sourcePlans.plans.forEach((relation) => relation.paths.forEach((path) => project(path.members)));
      // Pairwise constraints prove independent relations can coexist in the
      // frame. This emits no new source tuple, selected path or reading event.
      for (let first = 0; first < sourcePlans.plans.length; first += 1) {
        for (let second = first + 1; second < sourcePlans.plans.length; second += 1) {
          sourcePlans.plans[first].paths.forEach((left) => sourcePlans.plans[second].paths.forEach((right) => {
            const a = left.path; const b = right.path;
            if (a.calendar_cycles.family === b.calendar_cycles.family &&
                !a.calendar_cycles.in.some((cycle) => b.calendar_cycles.in.includes(cycle))) return;
            if (a.when && b.when && a.when.fact === b.when.fact && a.when.is !== b.when.is) return;
            project(new Set([...left.members, ...right.members]));
          }));
        }
      }
    }
    return {candidates, conditional_rows: conditionalRows, choice_groups: choices, diagnostics};
  }

  /**
   * How many of the rows waiting where one section ends and another opens
   * belong to the section that ends. A seat stands in its anchor's own
   * section: `after` an element is that element's section, even when it was
   * the last one shown; `before` an element is the section the element opens,
   * unless the source declares the seat to precede the section itself. A row
   * without a seat of its own rides with the row above it. No Proper name is
   * consulted.
   */
  function closingRows(bucket) {
    let count = 0;
    let closes = false;
    bucket.forEach((row, at) => {
      if (row.seat) closes = row.seat.where === 'after' || Boolean(row.seat.beforeSection);
      if (closes) count = at + 1;
    });
    return count;
  }

  /**
   * A section as this Mass names it. Some are called after a part that not every
   * Mass has, the prayers at the foot of the altar or the last Gospel; the source
   * gives the name for the others.
   */
  function namedSection(section, shown) {
    const without = section.name_without;
    return !without || shown.some((one) => one.element.key === without.element)
      ? section : Object.assign({}, section, {name: without.name});
  }

  /** The seated frame in reading order, before either renderer presents it. */
  function massEvents(shown, placed) {
    const events = [];
    const proper = function (row, placement) {
      if (row.kind === 'proper_choice') {
        events.push({
          kind: 'proper_choice', group: row.group, basis: row.basis,
          formId: row.formId,
          sourceIndex: row.sourceIndex, options: row.options,
          selection: row.selection,
          seat: row.seat, placement: placement
        });
        return;
      }
      events.push({
        kind: 'proper', proper: row.proper, sourceIndex: row.sourceIndex,
        seat: row.seat,
        placement: row.seat && row.seat.placement || placement
      });
    };

    for (const row of placed.before) proper(row, 'before');

    let current = null;
    for (let index = 0; index < shown.length; index += 1) {
      const bucket = placed.buckets.get(index) || [];
      if (shown[index].section !== current) {
        // The heading opens after the last row that closes the section before
        // it, so a row is never moved past another to reach its own side.
        const opening = closingRows(bucket);
        for (const row of bucket.slice(0, opening)) proper(row, 'seated');
        current = shown[index].section;
        events.push({ kind: 'begin_section', section: namedSection(current, shown) });
        for (const row of bucket.slice(opening)) proper(row, 'seated');
      } else {
        for (const row of bucket) proper(row, 'seated');
      }
      events.push({ kind: 'ordinary_element', element: shown[index].element });
    }
    for (const row of placed.buckets.get(shown.length) || []) proper(row, 'seated');
    for (const row of placed.after) proper(row, 'after');
    return events;
  }

  /** Source-order Proper events when no Ordinary frame is being rendered. */
  function unframedEvents(propers, isPlaceholder, selections) {
    return properUnits(propers, null, isPlaceholder, selections).map(function (unit) {
      if (unit.kind === 'proper_choice') {
        return {
          kind: 'proper_choice', group: unit.group, basis: unit.basis,
          formId: unit.formId,
          sourceIndex: unit.sourceIndex, options: unit.options,
          selection: unit.selection,
          seat: null, placement: null
        };
      }
      return {
        kind: 'proper', proper: unit.proper, sourceIndex: unit.sourceIndex,
        seat: unit.seat,
        placement: unit.seat && unit.seat.placement || null
      };
    });
  }

  /** The rows of a Mass that its date appoints, or all of them where no fact decides. */
  function appointedRows(owner, context) {
    let prepared;
    try { prepared = prepareProperAppointments(owner.rows, {
      calendar: context.calendar, entrance: 'day', mass: owner.key,
      date: context.date || null, season: context.season || null,
      facts: context.facts || {}, choices: {}, sourcePaths: owner.sourcePaths || []
    }); } catch (_error) { return owner.rows; }
    return prepared.rows.map(function (one) {
      return owner.rows.find(function (row) { return row.sourceIndex === one.sourceIndex; });
    });
  }

  /** The prayer a Mass gives for one slot: the first printed, by its plain name if it has one. */
  function firstPrayer(rows, slot) {
    const held = rows.filter(function (row) {
      return semanticProperId(row.proper, true) === semanticProperId({name: slot}, true);
    });
    return held.find(function (row) { return row.proper.name === slot; }) || held[0] || null;
  }

  /** Which prayer this is, wherever a Mass takes it from. */
  function prayerIdentity(proper) {
    const words = proper.text || ((proper.translations || []).find(function (one) { return one.lang === 'en'; }) || {}).text;
    return words ? words.toLowerCase().replace(/[^\p{L}]+/gu, ' ').trim() : null;
  }

  /**
   * The commemorations of an older Mass, each after the prayers before it. A
   * prayer that is not held, or was already said, is named in its place. Rows
   * of the Mass itself that stand among them are `moved` from their own place.
   */
  function commemorationPlan(rows, context, fail) {
    const execution = context.execution;
    let series = context.series || [];
    if (context.calendar !== 'roman-pre-1955' || execution.scope !== 'dated-mass-of-office' ||
        typeof execution.locus !== 'string' || !execution.locus.trim() ||
        JSON.stringify(execution.slots) !== JSON.stringify(['Collect', 'Secret', 'Postcommunion']) ||
        !series.length || series[0].source_key !== execution.principal ||
        series.some(function (row, index) { return row.position !== index + 1; }) ||
        JSON.stringify(series.slice(1).filter(function (row) { return row.kind !== 'seasonal prayer'; })
          .map(function (row) { return row.source_key; })) !==
          JSON.stringify(execution.commemorated)) {
      fail('unsupported-oration-context', 'the older Mass needs its admitted commemorations in their order');
    }
    // A priest who takes the Mass of a commemorated feria or vigil commemorates
    // the Office of the day in its stead.
    if (context.mainKey !== execution.principal) {
      const chosen = series.find(function (row) {
        return row.source_key === context.mainKey && row.kind !== 'seasonal prayer';
      });
      if (!chosen) return [];
      series = [chosen].concat(series.filter(function (row) { return row !== chosen; }));
    }
    const mass = rows.map(properRow);
    const secret = firstPrayer(mass, 'Secret');
    const beforeOffertory = mass.filter(function (row) { return !secret || row.sourceIndex < secret.sourceIndex; });
    const later = execution.lessons && beforeOffertory.filter(function (row) {
      return row.proper.name === execution.lessons.prayer_name;
    }).pop();
    return execution.slots.map(function (slot) {
      const first = firstPrayer(mass, slot);
      const anchor = slot === 'Collect' && later || first;
      if (!anchor) return null;
      const said = new Set([prayerIdentity(first.proper)]);
      const moved = [];
      const groups = series.slice(1).flatMap(function (unit, index) {
        // Where the priest may take either of two prayers, both stand.
        return [unit].concat(unit.or ? [Object.assign({}, unit, {name_note: null}, unit.or, {alternative: true})] : [])
          .map(function (one) { return place(one, index); });
      });
      function place(unit, index) {
        const owner = (context.owners || []).find(function (one) { return one.key === unit.source_key; });
        const held = owner ? appointedRows(owner, context) : [];
        const name = context.mainKey === execution.principal && execution.printed && execution.printed[unit.source_key];
        const own = name && mass.find(function (one) { return one.proper.name === slot + ' (' + name + ')'; });
        if (own) moved.push(own.sourceIndex);
        const row = own || (unit.prayer ? held.find(function (one) { return one.proper.name === slot + ' (' + unit.prayer + ')'; })
          : firstPrayer(held, slot));
        const identity = row && prayerIdentity(row.proper);
        const absent = unit.free ? 'free' : !row ? 'not-held' : identity && said.has(identity) ? 'said-already' : null;
        said.add(identity);
        const last = index === series.length - 2;
        const seasonal = unit.kind === 'seasonal prayer';
        return {kind: seasonal ? 'seasonal' : 'commemoration', count: 1, position: index + 2, conclusion: 'a second conclusion',
          ...(seasonal ? {alternative: Boolean(unit.alternative), name_note: unit.name_note || null, basis: unit.locus} : {}),
          locus: execution.locus, placement_locus: anchor === later ? execution.lessons.locus : execution.locus,
          slot: slot, conclusion_group: 2, conclusion_final: last, ending: last ? 'said' : 'not-said',
          of_name: unit.of_name, private_only: unit.private_only || null, absent: absent,
          members: absent ? [] : [{key: own ? context.mainKey : unit.source_key, sourceIndex: row.sourceIndex, proper: row.proper,
            of_name: unit.of_name}],
          execution: {state: 'source-wording', unresolved: [], basis: execution.locus}};
      }
      return {sourceIndex: anchor.sourceIndex, slot: slot, groups: groups, ...(moved.length ? {moved: moved} : {})};
    }).filter(Boolean);
  }

  /** The Collects of memorials, each of which may take the place of the day's own. */
  function memorialCollectPlan(rows, context, fail) {
    const execution = context.execution;
    const first = (context.series || [])[0];
    const memorials = first && first.alternatives || [];
    if (execution.scope !== 'dated-mass-of-office' || context.mainKey !== execution.principal || !memorials.length) {
      fail('unsupported-oration-context', 'the Collect of a memorial needs the day whose Collect it replaces');
    }
    const own = firstPrayer(rows.map(properRow), 'Collect');
    return !own ? [] : [{sourceIndex: own.sourceIndex, slot: 'Collect', groups: memorials.map(function (one) {
      const owner = (context.owners || []).find(function (row) { return row.key === one.source_key; });
      const row = owner && firstPrayer(appointedRows(owner, context), 'Collect');
      return {kind: 'commemoration', alternative: true, count: 1, position: 1, slot: 'Collect', locus: one.locus,
        placement_locus: one.locus, ending: 'said', of_name: one.of_name, absent: row ? null : 'not-held',
        members: row ? [{key: one.source_key, sourceIndex: row.sourceIndex, proper: row.proper, of_name: one.of_name}] : [],
        execution: {state: 'source-wording', unresolved: [], basis: one.locus}};
    })}];
  }

  /**
   * Locate source-owned orations in an already admitted Day series. This does
   * not admit a commemoration, select a Mass, alter words, or supply endings.
   * Both the browser adapter and the expanded CLI consume this same plan.
   */
  function orationPlan(rows, context) {
    if (!context || !context.active || !context.execution) return [];
    function fail(reason, message) {
      const error = new Error(message); error.code = reason;
      error.context = {mainKey: context.mainKey, scope: 'oration-assembly'};
      throw error;
    }
    const execution = context.execution;
    if (execution.occasion === 'collect-of-a-memorial') return memorialCollectPlan(rows, context, fail);
    const nativityVigil = execution.occasion === 'nativity-vigil-on-sunday';
    const privateRosary = execution.occasion === 'private-mass-of-the-rosary';
    const ofTheDay = execution.occasion === 'commemorations-of-the-day';
    if (nativityVigil || privateRosary || ofTheDay) {
      if (ofTheDay) return commemorationPlan(rows, context, fail);
      const series = context.series || [];
      const sunday = new Date(context.date + 'T00:00:00Z').getUTCDay() === 0;
      const commemorations = series.slice(1);
      const mark = 'comm-s-marci-papae-confessoris', martyrs = 'comm-ss-sergii-bacchi-marcelli-apuleii';
      if (context.calendar !== 'roman-pre-1955' || execution.scope !== 'dated-mass-of-office' ||
          context.mainKey !== execution.principal || typeof execution.locus !== 'string' || !execution.locus.trim() ||
          JSON.stringify(execution.slots) !== JSON.stringify(['Collect', 'Secret', 'Postcommunion']) ||
          !series.length || series[0].source_key !== execution.principal ||
          series.some(function (row, index) { return row.position !== index + 1; })) {
        fail('unsupported-oration-context', 'the earlier dated Mass needs its admitted and ordered main-form series');
      }
      if (nativityVigil && (!/^\d{4}-12-24$/.test(context.date || '') || !sunday ||
          execution.principal !== 'vigil-nativity-lord' || execution.commemorated !== 'advent-4' ||
          commemorations.length !== 1 || commemorations[0].source_key !== execution.commemorated ||
          commemorations[0].kind !== 'privileged commemoration')) {
        fail('unsupported-oration-context', 'Sunday Nativity Vigil needs the exact admitted Advent IV commemoration');
      }
      if (privateRosary) {
        const saints = commemorations.slice(sunday ? 1 : 0);
        if (!/^\d{4}-10-07$/.test(context.date || '') || execution.principal !== 'beatae-mariae-virginis-a-rosario' ||
            JSON.stringify(execution.commemorated) !== JSON.stringify([mark, martyrs]) ||
            (sunday && (!commemorations.length || commemorations[0].kind !== 'privileged commemoration' ||
              !/^pentecost-\d+$/.test(commemorations[0].source_key))) ||
            saints.length !== 2 || saints[0].source_key !== mark || saints[1].source_key !== martyrs ||
            saints.some(function (row) { return row.kind !== 'ordinary commemoration'; })) {
          fail('unsupported-oration-context', 'the private Rosary Mass needs Mark and the four martyrs in printed order');
        }
      }
      return commemorationPlan(rows, Object.assign({}, context, {execution: Object.assign({}, execution, {
        commemorated: commemorations.map(function (row) { return row.source_key; })
      })}), fail);
    }
    if (context.calendar !== 'roman-1962' || execution.scope !== 'dated-mass-of-office' ||
        !execution.conclusions || execution.conclusions.principal !== 1 ||
        execution.conclusions.commemorations !== 2 ||
        !Array.isArray(execution.slots) || !execution.slots.length) {
      fail('unsupported-oration-context', 'unsupported source oration execution contract');
    }
    const series = context.series || [];
    if (!series.length || series[0].source_key !== context.mainKey) {
      fail('principal-oration-owner-unbound', 'oration series has no matching principal source owner');
    }
    if (series.some(function (unit, index) { return !unit || unit.position !== index + 1; })) {
      fail('invalid-counted-oration-unit', 'oration units lost their exact admitted sequence');
    }
    if (JSON.stringify(execution.slots.map(function (slot) { return slot.slot; })) !==
        JSON.stringify(['Collect', 'Secret', 'Postcommunion'])) {
      fail('unsupported-oration-slot', 'oration execution requires all three exact source slots');
    }
    const units = series.filter(function (unit) { return unit.position > 1 || unit.members; });
    if (!units.length) return [];
    const owners = new Map();
    (context.owners || []).forEach(function (owner) {
      if (!owner || typeof owner.key !== 'string' || owners.has(owner.key) || !Array.isArray(owner.rows)) {
        fail('ambiguous-oration-source-owner', 'oration source owners require unique exact keys and rows');
      }
      owners.set(owner.key, owner);
    });
    const sequence = rows.map(properRow);
    const multiple = execution.multiple_lessons;
    if (!multiple || multiple.insertion !== 'after-last-prayer-before-final-reading' ||
        multiple.commemorated_source !== 'first-prayer' ||
        !Array.isArray(multiple.reading_names) || !Array.isArray(multiple.prayer_names)) {
      fail('unsupported-oration-context', 'unsupported source multiple-lesson oration contract');
    }
    function familyMatches(row, slot) {
      return semanticProperId(row.proper, true) === semanticProperId({name: slot}, true);
    }
    const admittedOwners = new Map();
    function admittedRows(owner) {
      if (admittedOwners.has(owner.key)) return admittedOwners.get(owner.key);
      let prepared;
      try { prepared = prepareProperAppointments(owner.rows, {
        calendar: context.calendar, entrance: 'day', mass: owner.key,
        date: context.date || null, season: context.season || null,
        facts: context.facts || {}, choices: {}, sourcePaths: owner.sourcePaths || []
      }); } catch (error) {
        fail('oration-source-context-unbound', error.message);
      }
      const selected = [];
      unframedEvents(prepared.rows, null, prepared.selections).forEach(function (event) {
        if (event.kind === 'proper') selected.push(event);
        else if (event.kind === 'proper_choice' && event.selection.state === 'selected') {
          selected.push(...event.options.find(function (one) {
            return one.id === event.selection.option;
          }).rows);
        }
      });
      // Keep the literal original owner, not the preparer's annotation-free copy.
      const active = selected.map(function (one) {
        return owner.rows.find(function (row) { return row.sourceIndex === one.sourceIndex; });
      });
      admittedOwners.set(owner.key, active); return active;
    }
    function matchingOwner(member, slot) {
      const key = member.source_key;
      const held = key && owners.get(key);
      if (!held) fail('oration-source-owner-unbound', 'oration member lacks its exact source owner: ' + member.of);
      let matching = admittedRows(held).filter(function (row) { return familyMatches(row, slot); });
      // RGMR 443 appoints the feria's first prayer, also said at Lauds.
      // The three Ember Saturdays print that prayer, its Secret and its
      // Postcommunion in both forms. The reviewed finite relation names one
      // storage owner of each same appointed prayer; it chooses no Mass form
      // and does not erase different literal conclusion abbreviations.
      const representatives = multiple.commemorated_representatives || [];
      if (!Array.isArray(representatives)) {
        fail('unsupported-oration-context', 'invalid commemorated source representatives');
      }
      const named = representatives.filter(function (one) { return one.mass === key; });
      if (named.length > 1) fail('ambiguous-oration-source-owner', 'duplicate commemorated source representative: ' + key);
      if (named.length) {
        const appointment = named[0];
        if (appointment.role !== 'editorial-source-coordinate' || !appointment.locus ||
            !Array.isArray(appointment.slots) ||
            JSON.stringify(appointment.slots.map(function (one) { return one.slot; })) !==
              JSON.stringify(['Collect', 'Secret', 'Postcommunion'])) {
          fail('unsupported-oration-context', 'unsupported commemorated source representative: ' + key);
        }
        const identity = appointment.slots.find(function (one) { return one.slot === slot; });
        const representative = identity.representative, equivalent = identity.equivalent;
        function matchesIdentity(row, expected) {
          const provenance = row.proper.latin && row.proper.latin.provenance;
          return expected && Number.isInteger(expected.source_index) &&
            expected.source_index === row.sourceIndex && expected.form_id === row.proper.form_id &&
            typeof expected.source_id === 'string' && provenance && provenance.source_id === expected.source_id;
        }
        if (!identity.locus || !representative || !equivalent ||
            representative.form_id === equivalent.form_id || matching.length !== 2 ||
            matching.filter(function (row) { return matchesIdentity(row, representative); }).length !== 1 ||
            matching.filter(function (row) { return matchesIdentity(row, equivalent); }).length !== 1) {
          fail('oration-source-slot-unbound', 'commemorated source identity no longer matches both printed occurrences of ' + slot + ': ' + key);
        }
        matching = matching.filter(function (row) { return matchesIdentity(row, representative); });
      }
      if (matching.length !== 1) {
        fail('oration-source-slot-unbound', 'oration member lacks a unique source-qualified ' + slot + ': ' + key);
      }
      const result = {key: key, sourceIndex: matching[0].sourceIndex, proper: matching[0].proper,
        of_name: member.of_name};
      const disposition = result.proper.ordinary_disposition;
      if (disposition && disposition.when) result.applicability = {
        mass: key, sourceIndex: result.sourceIndex, when: disposition.when,
        basis: disposition.basis, date: context.date || null, season: context.season || null
      };
      return result;
    }
    return execution.slots.map(function (slot) {
      if (!slot || typeof slot.slot !== 'string' || !semanticProperId({name: slot.slot}, true)) {
        fail('unsupported-oration-slot', 'oration execution has an unknown semantic slot');
      }
      let anchor = sequence.filter(function (row) { return familyMatches(row, slot.slot); });
      let placementLocus = slot.locus || execution.locus;
      if (slot.slot === 'Collect') {
        const lessons = sequence.filter(function (row) {
          return multiple.reading_names.indexOf(row.proper.name) >= 0;
        });
        if (lessons.length > 1) {
          const final = lessons[lessons.length - 1].sourceIndex;
          const prayers = sequence.filter(function (row) {
            return row.sourceIndex < final && multiple.prayer_names.indexOf(row.proper.name) >= 0;
          });
          anchor = prayers.length ? [prayers[prayers.length - 1]] : [];
          placementLocus = multiple.locus;
        }
      }
      if (anchor.length !== 1) {
        fail('principal-oration-slot-unbound', 'oration series lacks a unique principal source seat for ' + slot.slot);
      }
      const groups = units.map(function (unit) {
        const members = unit.members || [{of: unit.of, source_key: unit.source_key, of_name: unit.of_name}];
        const kind = unit.members ? 'inseparable' : 'commemoration';
        if ((kind === 'inseparable' && (unit.count !== 1 || members.length !== 2)) ||
            (kind === 'commemoration' && members.length !== 1)) {
          fail('invalid-counted-oration-unit', 'oration unit has inconsistent counted members');
        }
        const group = {kind: kind, count: 1, position: unit.position,
          conclusion: unit.conclusion, locus: unit.group_locus || unit.locus || execution.locus,
          placement_locus: placementLocus, slot: slot.slot,
          conclusion_group: unit.position === 1 ? 1 : 2,
          conclusion_final: unit.position === 1 || unit.position === series[series.length - 1].position,
          members: members.map(function (member) { return matchingOwner(member, slot.slot); })};
        // The source bodies remain separately attributable. Where intermediate
        // printed cues would need source-checked spans, do not present a
        // synthesized execution text or silently suppress a received ending.
        const unresolved = [];
        if (unit.position > 1 && series.length > 2) unresolved.push('intermediate-conclusion-spans-unbound');
        if (group.members.some(function (member) { return leavesName(member.proper); })) {
          unresolved.push('source-name-placeholder-unbound');
        }
        group.execution = {state: unresolved.length ? 'unresolved' : 'source-wording',
          unresolved: unresolved, basis: execution.locus};
        return group;
      });
      return {sourceIndex: anchor[0].sourceIndex, slot: slot.slot, groups: groups};
    }).filter(Boolean);
  }

  return {
    variantGroupsOf: variantGroupsOf,
    availableVariantGroups: availableVariantGroups,
    specialMassFrame: specialMassFrame,
    variantGroupOf: variantGroupOf,
    chosenOption: chosenOption,
    selectionMap: selectionMap,
    predicateFacts: predicateFacts,
    lastGospelSource: lastGospelSource,
    properRitesFor: properRitesFor,
    properCitations: properCitations,
    appointmentsFor: appointmentsFor,
    conditionsShow: conditionsShow,
    resolveElements: resolveElements,
    appointedFormularyElement: appointedFormularyElement,
    withoutUnsaidWords: withoutUnsaidWords,
    spanCovers: spanCovers,
    occasionGroups: occasionGroups,
    nestGroups: nestGroups,
    elementShows: elementShows,
    shownElements: shownElements,
    seats: seats,
    slotOf: slotOf,
    usableSlotOf: usableSlotOf,
    dispositionOf: dispositionOf,
    appointmentApplicabilityOf: appointmentApplicabilityOf,
    prepareProperAppointments: prepareProperAppointments,
    projectProperUsage: projectProperUsage,
    validateProperSeating: validateProperSeating,
    properCycleSelections: properCycleSelections,
    semanticProperId: semanticProperId,
    properUnits: properUnits,
    seatPropers: seatPropers,
    assertCompleteSeating: assertCompleteSeating,
    massEvents: massEvents,
    unframedEvents: unframedEvents,
    orationPlan: orationPlan
  };
}));
