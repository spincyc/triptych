/* ===========================================================================
 * How a day's Mass is assembled — the derivation, and nothing else
 * ===========================================================================
 *
 * THIS FILE IS NOT A PAGE. It takes three plain objects — a civil date, the
 * calendar year file that says which masses the arithmetic puts on it, and the
 * rubrics file that says how they are ranked — and returns the argument that
 * gets from one to the other. It touches no DOM, fetches nothing, and knows
 * nothing about the browser. `day.js` renders what it returns; `calendar-rubrics
 * check` runs it under node against the solved cases each rubrics source
 * carries. One implementation, so the page and the check cannot drift.
 *
 * IT ASSERTS NO RULE OF ITS OWN. Every rank, every disposition and every
 * ceiling below is read out of the rubrics file, which carries the rubric
 * number beside it. What lives here is only the order in which the questions
 * are asked — the five decisions of `guidance/liturgy/roman-1962-assembly.md` —
 * and the arithmetic of comparing two numbers. If a result here is wrong, the
 * fix is in `src/sources/calendars/<calendar>/rubrics.yaml`, where it can be
 * argued with.
 *
 * WHAT IT REFUSES TO DO, AND WHY THAT IS THE POINT
 *
 * The standing failure of a tool like this is to resolve successfully and
 * wrongly: to hand back a confident answer that a competent Ordo would not
 * recognise. So every path that cannot be settled from the rules the repository
 * actually holds ends in `settled: false` with a reason, and never in a guess:
 *
 *   - two candidates that land on the same row, where the table orders within
 *     the row by a property no mass key carries;
 *   - a candidate the rubrics source has no assignment rule for;
 *   - a day constituted from its season where this repository cannot exclude a
 *     competing identity for it — the Ember Days it does not date;
 *   - a transfer destination, which is stated as a rule and computed only at
 *     the two seats the rubric itself names.
 *
 * A result carrying `conditions` is one that holds only if those conditions do.
 * A renderer that drops them is misrepresenting it.
 * ======================================================================== */

'use strict';

(function (root, factory) {
  const api = factory();
  root.MassAssembly = api;
  if (typeof module === 'object' && module && module.exports) module.exports = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function () {

  /* ------------------------------------------------------------------------
   * Dates
   *
   * Everything is UTC. A civil date here is a label on a calendar, not an
   * instant, and reading "2027-03-17" through a local timezone turns it into
   * the 16th for half the world.
   * --------------------------------------------------------------------- */

  const DAY = 86400000;
  const WEEKDAYS = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday'];

  function stamp(iso) {
    return Date.parse(iso + 'T00:00:00Z');
  }

  function iso(value) {
    return new Date(value).toISOString().slice(0, 10);
  }

  function shift(isoDate, days) {
    return iso(stamp(isoDate) + days * DAY);
  }

  function weekdayOf(isoDate) {
    return WEEKDAYS[new Date(stamp(isoDate)).getUTCDay()];
  }

  function monthDay(isoDate) {
    return isoDate.slice(5);
  }

  /** Is MM-DD inside [from, to], where the window may cross the year end? */
  function inWindow(md, from, to) {
    if (from && to) return from <= to ? (md >= from && md <= to) : (md >= from || md <= to);
    if (from) return md >= from;
    if (to) return md <= to;
    return true;
  }

  /* ------------------------------------------------------------------------
   * Reading the year file
   * --------------------------------------------------------------------- */

  /**
   * The liturgical year that owns a civil date.
   *
   * A civil-year file carries two of them — the one running out in November and
   * the one beginning in Advent — and the anchors differ between them. Picking
   * the wrong one puts Easter in the wrong April.
   */
  function liturgicalYearFor(year, isoDate) {
    const held = year.liturgical_years || [];
    for (const row of held) {
      if (row.begins <= isoDate && isoDate <= row.ends) return row;
    }
    return held[held.length - 1] || null;
  }

  /** Does a year-computation refusal actually reach this civil date? */
  function refusalHolds(row, isoDate) {
    if (!row) return false;
    // A single-date refusal is the natural shape for a computation that stops
    // on one civil day. Keep the inclusive window accepted by older generated
    // files as well; neither shape is allowed to become a year-wide refusal.
    if (typeof row.when === 'string') return row.when === isoDate;
    if (row.when && typeof row.when === 'object') {
      if (row.when.date) return row.when.date === isoDate;
      if (row.when.from || row.when.to) {
        return (!row.when.from || row.when.from <= isoDate) &&
          (!row.when.to || isoDate <= row.when.to);
      }
    }
    if (row.from || row.to) {
      return (!row.from || row.from <= isoDate) && (!row.to || isoDate <= row.to);
    }
    return true;
  }

  /** Year-computation refusals that actually reach this civil date. */
  function unresolvedOn(owner, isoDate) {
    return ((owner && owner.unresolved) || []).filter((row) => refusalHolds(row, isoDate));
  }

  /** Date-scoped computation refusals that can authoritatively block a day. */
  function blockingRefusalsOn(owner, isoDate) {
    return unresolvedOn(owner, isoDate).filter(function (row) {
      // Legacy unscoped rows include year-level coverage notices. They remain
      // visible in the liturgical-year apparatus, but cannot prove that one
      // particular civil date is unresolved. A blocking refusal must carry an
      // explicit single date or an inclusive window.
      return Boolean(row && (row.when || row.from || row.to));
    });
  }

  /**
   * The year file's `seasons` and `ordinary_time_weeks` keep the 6 January
   * reading. Where a territorial option reads a date otherwise (the Monday
   * Baptism of the Lord after an Epiphany kept on 7 or 8 January is still
   * Christmas Time), `seasons_otherwise` states that option's season and week,
   * and a branch derived under that option takes them. With no option, or on
   * any other date, the 6 January reading stands.
   */
  function otherwiseOf(owner, isoDate, option) {
    if (!option) return null;
    for (const span of (owner && owner.seasons_otherwise) || []) {
      if (span.territorial === option && span.from <= isoDate && isoDate <= span.to) return span;
    }
    return null;
  }

  function seasonOf(owner, isoDate, option) {
    const otherwise = otherwiseOf(owner, isoDate, option);
    if (otherwise) return otherwise.season;
    for (const span of (owner && owner.seasons) || []) {
      if (span.from <= isoDate && isoDate <= span.to) return span.season;
    }
    return null;
  }

  function weekOf(owner, isoDate, option) {
    const otherwise = otherwiseOf(owner, isoDate, option);
    if (otherwise) return otherwise.week;
    for (const span of (owner && owner.ordinary_time_weeks) || []) {
      if (span.from <= isoDate && isoDate <= span.to) return span.week;
    }
    return null;
  }

  function anchor(owner, name) {
    return (owner && owner.anchors && owner.anchors[name]) || null;
  }

  /* ------------------------------------------------------------------------
   * Candidates
   * --------------------------------------------------------------------- */

  function basisOf(rubrics, index) {
    return (rubrics.bases || [])[index] || null;
  }

  const UNCLASSIFIED = {
    id: 'not-classified',
    row: null,
    nature: 'unknown',
    commemoration: 'none',
    competes: false,
    certain: false,
    why: 'this key is not in the rubrics file at all, so nothing here classifies it',
    locus: null
  };

  function classify(rubrics, key) {
    const held = (rubrics.keys || {})[key];
    if (!held) return { basis: UNCLASSIFIED, name: null, known: false };
    return { basis: basisOf(rubrics, held.basis) || UNCLASSIFIED, name: held.name, known: true };
  }

  function rowLabel(rubrics, row) {
    for (const entry of (rubrics.precedence && rubrics.precedence.rows) || []) {
      if (entry.row === row) return entry;
    }
    return null;
  }

  /**
   * The celebrations the calendar index puts on this date.
   *
   * Three of the postconciliar celebrations are inscribed twice, once as a
   * temporal key that a territorial decision can move and once as a fixed-date
   * key. They are one celebration; left uncollapsed they would tie with
   * themselves and the day would be reported unsettled.
   */
  function indexCandidates(year, rubrics, isoDate) {
    const rows = (year.days || {})[isoDate] || [];
    const collapsed = [];
    const folded = [];
    const groups = rubrics.same_celebration || [];

    for (const row of rows) {
      const group = groups.find(
        (one) => one.keep === row.key || (one.also || []).indexOf(row.key) >= 0
      );
      if (group && group.keep !== row.key && rows.some((other) => other.key === group.keep)) {
        folded.push({ key: row.key, into: group.keep, what: group.what });
        continue;
      }
      const found = classify(rubrics, row.key);
      collapsed.push({
        id: row.key,
        key: row.key,
        name: found.name || row.key,
        known: found.known,
        basis: found.basis,
        row: found.basis.row,
        source: 'index',
        rule: (year.rules || [])[row.rule] || null,
        territorial: row.territorial || null,
        certain: found.basis.certain !== false,
        alsoInscribedAs: group && group.keep === row.key
          ? (group.also || []).filter((other) => rows.some((one) => one.key === other))
          : []
      });
    }
    return { candidates: collapsed, folded: folded };
  }

  /** Mass-only observances have their own date and never compete for the Office. */
  function dateObservanceCandidates(rubrics, owner, isoDate) {
    return ((rubrics.commemoration || {}).date_observances || []).flatMap(function (rule) {
      const date = anchor(owner, rule.on_anchor);
      if (!date) throw new Error('missing calendar anchor for commemoration: ' + rule.on_anchor);
      if (date !== isoDate) return [];
      const basis = (rubrics.bases || []).find((one) => one.id === rule.basis);
      if (!basis || basis.nature !== 'commemoration' || basis.row != null ||
          basis.competes !== false || basis.commemoration !== 'privileged' ||
          basis.de_tempore !== false || !classify(rubrics, rule.mass).known) {
        throw new Error('unclassified dated commemoration: ' + rule.id);
      }
      return [{
        id: 'commemoration:' + rule.id, key: rule.mass, name: rule.label,
        known: true, basis: basis, row: basis.row, source: 'dated-commemoration',
        rule: {origin: 'rubric', rule: rule.locus}, territorial: null, certain: true
      }];
    });
  }

  /**
   * The Mass a day borrows, where nothing on the date supplies one of its own.
   *
   * RGMR 299 gives most ferias the preceding Sunday's Mass rather than one of
   * their own, and the year file records which under `ferial_formulary`.
   *
   * A BORROWED FORMULARY IS NOT A LITURGICAL DAY. It used to be returned as a
   * candidate carrying the borrowed Mass's own basis, which made 1 August 2026 —
   * a Saturday — compete, and win, as a second-class Sunday at row 15. Two
   * things followed, and both were wrong. `row-15-sunday` declares
   * `constitutes_the_day`, so the implied feria was suppressed and with it the
   * Office of Our Lady on Saturday, which is constituted from that feria: the
   * Office appeared on exactly the Saturdays a feast displaced it and vanished
   * on exactly the Saturdays it is kept. And the day was given a second-class
   * Sunday's commemoration ceiling, RG 111 b, which admits one commemoration
   * and only of a second-class feast — so all 30 commemorations falling on a
   * borrowed-formulary feria in 2026 were omitted, where RG 111 d admits two on
   * a third- or fourth-class day.
   *
   * So the day is constituted by the implied rules as it always was, and this
   * returns only the formulary that day takes. RGMR 270 is what joins them: the
   * Mass agrees with the Office of the day. The day is the feria; the Mass is
   * the Sunday's.
   *
   * This is decided against the index AND the arrivals together. Deciding it
   * against the index alone put the borrowed Mass on All Souls, whose own
   * celebration arrives rather than being inscribed, and it beat the day.
   */
  function borrowedFormularies(year, rubrics, isoDate, present) {
    const indexed = indexedFerialFormularies(year, rubrics, isoDate);
    const holdsAMass = present.some(
      (one) => !one.suppressedBy && !(one.basis && one.basis.nature === 'commemoration') &&
        !(rubrics.calendar === 'roman-pre-1955' && one.basis?.nature === 'additional-mass' &&
          indexed.some(row => row.key === one.key))
    );
    if (holdsAMass) return [];
    return indexed;
  }

  function indexedFerialFormularies(year, rubrics, isoDate) {
    return ((year.ferial_formulary || {})[isoDate] || []).map(function (row) {
      const found = classify(rubrics, row.key);
      return {
        key: row.key,
        name: found.name || row.key,
        known: found.known,
        rule: (year.rules || [])[row.rule] || null,
        territorial: row.territorial || null
      };
    });
  }

  /**
   * Does a rule's window hold on this date?
   *
   * One grammar, used by the implied-day rules and by the seasonal forms of the
   * Saturday Mass of Our Lady. Both are "this rule applies between here and
   * there", stated in the sources with the same six keys, and a second matcher
   * beside this one would be the drift the repository keeps removing: the
   * Missal's own window for the third Saturday formulary ends at a day fixed
   * from Easter, and nothing but this can express that.
   */
  function windowHolds(rule, owner, isoDate, season, weekday) {
    if (rule.season && rule.season !== season) return false;
    if (rule.weekday && rule.weekday !== weekday) return false;
    if (rule.weekday_only && weekday === 'sunday') return false;
    if (rule.on_anchor && anchor(owner, rule.on_anchor) !== isoDate) return false;
    if ((rule.from || rule.to) && !inWindow(monthDay(isoDate), rule.from, rule.to)) return false;
    if (rule.from_anchor) {
      const from = anchor(owner, rule.from_anchor.anchor);
      if (!from || isoDate < shift(from, rule.from_anchor.offset_days || 0)) return false;
    }
    if (rule.to_anchor) {
      const to = anchor(owner, rule.to_anchor.anchor);
      if (!to || isoDate > shift(to, rule.to_anchor.offset_days || 0)) return false;
    }
    if (rule.before_anchor) {
      const before = anchor(owner, rule.before_anchor.anchor);
      if (!before || isoDate >= shift(before, rule.before_anchor.offset_days || 0)) return false;
    }
    return true;
  }

  /**
   * The seasonal formulary the Office of Our Lady on Saturday takes as its Mass.
   *
   * RG 78 makes the Office obligatory on a Saturday that would otherwise carry a
   * fourth-class feria, and RG 91 gives it row 27, its own line distinct from
   * the fourth-class ferias at row 28. RGMR 299 appoints the preceding Sunday's
   * Mass `in reliquis feriis` and so does not reach it; RGMR 270 does, and joins
   * the Mass to the Office. The Missal prints five formularies by season and
   * this picks the one whose window holds — the same window grammar as above.
   */
  function officeMass(rubrics, owner, isoDate, season) {
    const block = (rubrics.saturday_office || {}).mass || null;
    if (!block) return null;
    const weekday = weekdayOf(isoDate);
    for (const form of block.forms || []) {
      if (!windowHolds(form, owner, isoDate, season, weekday)) continue;
      return {
        key: form.mass,
        printed: form.printed || null,
        locus: block.locus || null,
        latin: block.latin || null,
        why: block.why || null,
        note: form.note || null
      };
    }
    return null;
  }

  /**
   * The day the rubrics constitute where the index carries no formulary.
   *
   * RGMR 299 gives most ferias the preceding Sunday's Mass rather than one of
   * their own, so on a great many dates the day that a feast is measured
   * against has no mass key at all. Skipping it would silently hand every such
   * date to the saint. These rules reconstruct it from the season the year file
   * already computed and from the civil date, which is how the rubrics
   * themselves state it; no season boundary is recomputed here.
   *
   * Fires only when the date carries no temporal candidate of its own.
   */
  function impliedCandidate(rubrics, owner, isoDate, season, present) {
    // Suppressed when the day's own temporal identity is already on the date.
    // Testing the rule's origin alone was not enough: this calendar files the
    // fifth, sixth and seventh days within the Christmas octave under a fixed
    // date, so the implied octave day was constituted a second time and the two
    // tied at row 17 on every 29, 30 and 31 December in the span.
    if (present.some((one) => !one.suppressedBy && one.basis && one.basis.constitutes_the_day)) return null;
    // A temporal formulary that competes for nothing is not the day's own
    // identity and must not suppress it. The Rogation Mass is placed temporally
    // on Easter +36, +37 and +38 and on 25 April, and RG 81 and RG 88 confine
    // both Litany observances to the Mass, nothing being done in the Office —
    // so it is a Mass said on a day, not the day. Suppressing on origin alone
    // left those four dates every year with no liturgical day at all.
    if (present.some((one) => !one.suppressedBy && one.rule && one.rule.origin === 'temporal' &&
                              one.basis && one.basis.competes !== false)) return null;

    const weekday = weekdayOf(isoDate);

    for (const rule of rubrics.implied || []) {
      if (!windowHolds(rule, owner, isoDate, season, weekday)) continue;

      let basis = basisOf(rubrics, rule.basis);
      let office = null;
      // RG 78: on a Saturday carrying a fourth-class feria the Office is of Our
      // Lady on Saturday. It is an Office and not a feast, and it sits below
      // every third-class feast, so naming it changes what the day is called
      // without changing what wins.
      const saturday = rubrics.saturday_office;
      let ownMass = null;
      if (
        saturday && !saturday.stated_only && weekday === 'saturday' &&
        basis && saturday.when_implied_basis === basis.id
      ) {
        office = {
          underlying: basis,
          locus: saturday.locus,
          latin: saturday.latin || null,
          why: saturday.why
        };
        basis = basisOf(rubrics, saturday.basis) || basis;
        // The day now stands at row 27 and is no longer a feria, so it takes
        // its own Mass rather than the preceding Sunday's under RGMR 299.
        ownMass = officeMass(rubrics, owner, isoDate, season);
      }
      if (!basis) continue;
      const orationAppointment = impliedOrationAppointment(rubrics, rule);

      return {
        id: 'implied:' + rule.id,
        key: null,
        // The rule's own label where it has one, because "Ash Wednesday" is a
        // better name for the day than "a weekday of Holy Week or Ash Wednesday".
        // Where the Office of Our Lady has been substituted the basis wins
        // instead: the day is no longer the feria the rule names, and calling it
        // "a feria after Pentecost" while ranking it at row 27 named one day and
        // ranked another.
        name: (office && basis.label) || rule.label || basis.label || basis.why,
        known: true,
        basis: basis,
        row: basis.row,
        source: 'implied',
        impliedBy: rule,
        rule: null,
        territorial: null,
        certain: rule.certain !== false,
        caveat: rule.certain === false ? rule.unless : null,
        note: rule.note || null,
        office: office,
        ownMass: ownMass,
        orationAppointment: orationAppointment
      };
    }
    return null;
  }

  /** A prayer-only appointment never supplies the implied day's whole Mass. */
  function impliedOrationAppointment(rubrics, rule) {
    const appointed = rule.appointed_mass || {};
    if (!Object.prototype.hasOwnProperty.call(appointed, 'orations')) return null;
    const one = appointed.orations;
    const held = one && (rubrics.keys || {})[one.source_key];
    if (!one || typeof one !== 'object' || Array.isArray(one) ||
        JSON.stringify(Object.keys(one).sort()) !== JSON.stringify(['locus', 'slots', 'source_key']) ||
        typeof one.source_key !== 'string' || !held || (held.forms || []).length ||
        JSON.stringify(one.slots) !== JSON.stringify(['Collect', 'Secret', 'Postcommunion']) ||
        typeof one.locus !== 'string' || !one.locus.trim()) {
      throw new Error('unbound implied-day oration appointment: ' + rule.id);
    }
    return one;
  }

  /**
   * A celebration that a named rubric moves onto this date from another.
   *
   * Only the seats the rubric itself fixes by name are computed. The general
   * destination rule — the next following day that is not first or second class
   * — depends on the class of every intervening day and on the order in which
   * several transferred feasts are placed, and guessing it would be asserting
   * an Ordo result nobody here has checked. So the page states that rule and
   * computes these two.
   */
  function transferRuleAppliesTo(rule, candidate) {
    const applies = rule && rule.applies_to;
    if (!applies) return false;
    if (Array.isArray(applies)) {
      return applies.indexOf(candidate.basis.id) >= 0 ||
        applies.indexOf(candidate.basis.nature) >= 0;
    }
    return String(applies).indexOf('solemnit') >= 0
      ? candidate.basis.nature === 'solemnity'
      : String(applies) === candidate.basis.id || String(applies) === candidate.basis.nature;
  }

  function sundayTransferRuleHolds(rule, owner, isoDate, winner) {
    if (!rule || rule.computed_here !== true || rule.seat_offset_days == null) return false;
    if (rule.when_weekday &&
        valuesOf(rule.when_weekday).indexOf(weekdayOf(isoDate)) < 0) return false;
    if (rule.when_seasons &&
        valuesOf(rule.when_seasons).indexOf(seasonOf(owner, isoDate)) < 0) return false;
    if (winner && (rule.except_winner_keys || []).indexOf(winner.key) >= 0) return false;
    return true;
  }

  /** Source-derived arrivals under a rule whose destination is a fixed offset. */
  function sundayRuleArrivals(year, rubrics, isoDate) {
    const transfer = (rubrics.impediment && rubrics.impediment.transfer) || {};
    const rule = transfer.sunday_rule || null;
    if (!rule || rule.seat_offset_days == null) return [];
    const sourceDate = shift(isoDate, -rule.seat_offset_days);
    const sourceOwner = liturgicalYearFor(year, sourceDate);
    if (!sundayTransferRuleHolds(rule, sourceOwner, sourceDate, null)) return [];
    if (blockingRefusalsOn(sourceOwner, sourceDate).length) return [];

    const held = indexCandidates(year, rubrics, sourceDate).candidates;
    const season = seasonOf(sourceOwner, sourceDate);
    const implied = impliedCandidate(rubrics, sourceOwner, sourceDate, season, held);
    const candidates = (implied ? [implied] : []).concat(held)
      .map((one) => Object.assign({}, one));
    if (sourceUnsettledOn(rubrics, candidates).length) return [];
    const gaps = [];
    const ranked = rank(rubrics, candidates, gaps, sourceOwner, sourceDate);
    if (gaps.length || !ranked.winner || ranked.choice ||
        !sundayTransferRuleHolds(rule, sourceOwner, sourceDate, ranked.winner)) return [];

    return (ranked.contest || []).filter(function (candidate) {
      return candidate !== ranked.winner && transferRuleAppliesTo(rule, candidate);
    }).map(function (candidate) {
      return Object.assign({}, candidate, {
        source: 'arrived',
        arrivedFrom: sourceDate,
        seat: {
          locus: rule.locus || transfer.locus || null,
          destination: rule.destination || rule.what || null,
          latin: rule.latin || null
        },
        rule: null,
        territorial: candidate.territorial || null,
        certain: true
      });
    });
  }

  function properSeatDestination(seat, owner, sourceDate) {
    if (seat.impeded_when_weekday && weekdayOf(sourceDate) !== seat.impeded_when_weekday) return null;
    const window = seat.impeded_when_easter_offset_between;
    if (window || seat.seat_easter_offset != null) {
      const easter = anchor(owner, 'easter');
      if (!easter) return null;
      if (window) {
        const offset = Math.round((stamp(sourceDate) - stamp(easter)) / DAY);
        if (offset < window[0] || offset > window[1]) return null;
      }
      if (seat.seat_easter_offset != null) return shift(easter, seat.seat_easter_offset);
    }
    if (seat.seat_offset_days != null) return shift(sourceDate, seat.seat_offset_days);
    return null;
  }

  function matchingProperSeat(rubrics, key, owner, sourceDate) {
    const transfer = (rubrics.impediment && rubrics.impediment.transfer) || {};
    for (const seat of transfer.proper_seats || []) {
      if (seat.key !== key) continue;
      if (seat.own_date && monthDay(sourceDate) !== seat.own_date) continue;
      const destination = properSeatDestination(seat, owner, sourceDate);
      if (destination) return { seat: seat, destination: destination };
    }
    return null;
  }

  function isTransferEligible(rubrics, candidate) {
    const transfer = (rubrics.impediment && rubrics.impediment.transfer) || {};
    if ((transfer.applies_to || '').indexOf('solemnit') >= 0) {
      return candidate.basis && candidate.basis.nature === 'solemnity';
    }
    return candidate.basis &&
      (candidate.basis.class || classOfRow(rubrics, candidate.row)) === 'I' &&
      candidate.basis.nature === 'feast';
  }

  function generalTransferConfig(rubrics) {
    const transfer = (rubrics.impediment && rubrics.impediment.transfer) || {};
    const dest = transfer.destination || null;
    if (!dest || dest.computed_here !== true) return null;
    return {
      transfer: transfer,
      destination: dest,
      blockedClasses: Array.isArray(dest.blocked_classes) ? dest.blocked_classes : null,
      blockedRowsMax: dest.blocked_rows_max != null ? dest.blocked_rows_max : null,
      windowDays: dest.max_search_days || 30
    };
  }

  function isDayBlockedForTransfer(rubrics, cfg, candidates) {
    for (const one of candidates) {
      if (!competes(one)) continue;
      if (cfg.blockedClasses) {
        const cls = one.basis.class || classOfRow(rubrics, one.row);
        if (cfg.blockedClasses.indexOf(cls) >= 0) return true;
      }
      if (cfg.blockedRowsMax != null && one.row != null && one.row <= cfg.blockedRowsMax) {
        return true;
      }
    }
    return false;
  }

  function namedArrivals(year, rubrics, owner, isoDate) {
    const transfer = (rubrics.impediment && rubrics.impediment.transfer) || {};
    const found = [];
    const civilYear = isoDate.slice(0, 4);

    for (const seat of transfer.proper_seats || []) {
      const ownDate = civilYear + '-' + seat.own_date;
      const ownOwner = liturgicalYearFor(year, ownDate);
      const seatDate = properSeatDestination(seat, ownOwner, ownDate);
      if (!seatDate || seatDate !== isoDate) continue;
      const held = classify(rubrics, seat.key);
      found.push({
        id: seat.key,
        key: seat.key,
        name: held.name || seat.key,
        known: held.known,
        basis: held.basis,
        row: held.basis.row,
        source: 'arrived',
        arrivedFrom: ownDate,
        seat: seat,
        rule: null,
        territorial: null,
        certain: true
      });
    }
    for (const candidate of sundayRuleArrivals(year, rubrics, isoDate)) {
      if (!found.some((one) => one.key === candidate.key)) found.push(candidate);
    }
    return found;
  }

  /**
   * General transfer computation under RG 96-99 (Roman 1962) or NUALC 60
   * (Postconciliar), gated on `impediment.transfer.destination.computed_here`.
   *
   * Because a general transfer lands only on a day free of blocked classes
   * (Class I/II in 1962; table places 1-8 in Postconciliar), a general arrival
   * never impedes another transferable feast. Evaluating a stateless sliding
   * window around `isoDate` is therefore exact and acyclic.
   */
  function computeGeneralTransfers(year, rubrics, isoDate) {
    const cfg = generalTransferConfig(rubrics);
    if (!cfg) return { arrivals: [], destinations: {} };

    const civilYear = isoDate.slice(0, 4);
    const yearStart = civilYear + '-01-01';
    const yearEnd = civilYear + '-12-31';
    const shiftedStart = shift(isoDate, -cfg.windowDays);
    const shiftedEnd = shift(isoDate, cfg.windowDays);
    const startDate = shiftedStart < yearStart ? yearStart : shiftedStart;
    const endDate = shiftedEnd > yearEnd ? yearEnd : shiftedEnd;

    const transfer = cfg.transfer;
    const events = [];

    for (let d = startDate; d <= endDate; d = shift(d, 1)) {
      const dOwner = liturgicalYearFor(year, d);
      if (blockingRefusalsOn(dOwner, d).length) continue;

      const dHeld = indexCandidates(year, rubrics, d).candidates;
      const dNamed = namedArrivals(year, rubrics, dOwner, d);
      const dBase = dHeld.concat(dNamed);
      if (!dBase.some((one) => isTransferEligible(rubrics, one))) continue;

      const dOpts = optionsToDerive(year, dBase);
      const runOpts = dOpts.length ? dOpts : [null];
      const byKey = {};

      for (const opt of runOpts) {
        const keep = (one) => opt === null || !one.territorial || one.territorial === opt;
        const set = dBase.filter(keep).map((one) => Object.assign({}, one));
        const dSeason = seasonOf(dOwner, d, opt);
        const implied = impliedCandidate(rubrics, dOwner, d, dSeason, set);
        if (implied) set.unshift(implied);
        if (sourceUnsettledOn(rubrics, set).length) continue;
        const gaps = [];
        const ranked = rank(rubrics, set, gaps, dOwner, d);
        if (gaps.length || !ranked.winner || ranked.choice) continue;

        for (const one of ranked.contest || []) {
          if (one === ranked.winner) continue;
          const explicitOmission = one.defeatedBy && one.defeatedBy.override;
          if (explicitOmission && explicitOmission.omitted_when_with) continue;
          if (matchingProperSeat(rubrics, one.key, dOwner, d)) continue;
          if (sundayTransferRuleHolds(transfer.sunday_rule, dOwner, d, ranked.winner) &&
              transferRuleAppliesTo(transfer.sunday_rule, one)) continue;
          if (!isTransferEligible(rubrics, one)) continue;
          if (!byKey[one.key]) byKey[one.key] = { candidate: one, options: [] };
          byKey[one.key].options.push(opt);
        }
      }

      for (const key of Object.keys(byKey)) {
        const rec = byKey[key];
        if (dOpts.length && rec.options.length === dOpts.length) {
          events.push({
            key: key,
            candidate: rec.candidate,
            sourceDate: d,
            row: rec.candidate.row,
            territorial: null
          });
        } else {
          for (const opt of rec.options) {
            events.push({
              key: key,
              candidate: rec.candidate,
              sourceDate: d,
              row: rec.candidate.row,
              territorial: opt
            });
          }
        }
      }
    }

    if (!events.length) return { arrivals: [], destinations: {} };

    const touchedOpts = [];
    for (const ev of events) {
      if (ev.territorial && touchedOpts.indexOf(ev.territorial) < 0) {
        touchedOpts.push(ev.territorial);
      }
    }
    const simOpts = [];
    if (!touchedOpts.length) {
      simOpts.push(null);
    } else {
      for (const family of Object.keys(year.territorial || {})) {
        const options = (year.territorial[family] || {}).options;
        if (!Array.isArray(options)) continue;
        if (!options.some((o) => touchedOpts.indexOf(o) >= 0)) continue;
        for (const o of options) if (simOpts.indexOf(o) < 0) simOpts.push(o);
      }
      for (const o of touchedOpts) if (simOpts.indexOf(o) < 0) simOpts.push(o);
    }

    const placementsByBranch = {};
    const firstSource = events.reduce(
      (min, ev) => (ev.sourceDate < min ? ev.sourceDate : min),
      events[0].sourceDate
    );

    for (const simOpt of simOpts) {
      const branchKey = simOpt === null ? '' : simOpt;
      const simEvents = events.filter(
        (ev) => ev.territorial === null || ev.territorial === simOpt
      );
      const bySource = {};
      for (const ev of simEvents) {
        if (!bySource[ev.sourceDate]) bySource[ev.sourceDate] = [];
        bySource[ev.sourceDate].push(ev);
      }

      const pending = [];
      const placed = [];
      for (let d = firstSource; d <= endDate; d = shift(d, 1)) {
        if (pending.length) {
          const dOwner = liturgicalYearFor(year, d);
          let blocked = blockingRefusalsOn(dOwner, d).length > 0;
          if (!blocked) {
            const keep = (one) => simOpt === null || !one.territorial || one.territorial === simOpt;
            const dBase = indexCandidates(year, rubrics, d).candidates
              .concat(namedArrivals(year, rubrics, dOwner, d))
              .filter(keep);
            const dSeason = seasonOf(dOwner, d, simOpt);
            const implied = impliedCandidate(rubrics, dOwner, d, dSeason, dBase);
            if (implied) dBase.unshift(implied);
            blocked = isDayBlockedForTransfer(rubrics, cfg, dBase);
          }
          if (!blocked) {
            pending.sort(function (a, b) {
              return (a.row - b.row) ||
                (a.sourceDate < b.sourceDate ? -1 : (a.sourceDate > b.sourceDate ? 1 : 0));
            });
            const chosen = pending.shift();
            placed.push({ event: chosen, destDate: d });
          }
        }
        if (bySource[d]) {
          for (const ev of bySource[d]) pending.push(ev);
        }
      }
      placementsByBranch[branchKey] = placed;
    }

    const destMap = {};
    const arrivedOnDate = {};
    const sourceDestCounts = {};

    for (const simOpt of simOpts) {
      const branchKey = simOpt === null ? '' : simOpt;
      destMap[branchKey] = {};
      for (const row of placementsByBranch[branchKey]) {
        if (row.event.sourceDate === isoDate) {
          destMap[branchKey][row.event.key] = row.destDate;
          if (!sourceDestCounts[row.event.key]) sourceDestCounts[row.event.key] = [];
          sourceDestCounts[row.event.key].push(row.destDate);
        }
        if (row.destDate === isoDate) {
          const sig = row.event.sourceDate + '|' + row.event.key;
          if (!arrivedOnDate[sig]) arrivedOnDate[sig] = { event: row.event, options: [] };
          arrivedOnDate[sig].options.push(simOpt);
        }
      }
    }

    // If every simulated territorial branch places a transfer from `isoDate`
    // onto the exact same destination date, expose it on the untagged branch
    // as well so dates without territorial options of their own find it.
    if (!destMap['']) destMap[''] = {};
    for (const key of Object.keys(sourceDestCounts)) {
      const dests = sourceDestCounts[key];
      if (dests.length === simOpts.length && dests.every((d) => d === dests[0])) {
        destMap[''][key] = dests[0];
      }
    }

    const arrivalsList = [];
    for (const sig of Object.keys(arrivedOnDate)) {
      const rec = arrivedOnDate[sig];
      const ev = rec.event;
      const unconditional = rec.options.length === simOpts.length;
      const tags = unconditional ? [null] : rec.options;
      const held = classify(rubrics, ev.key);
      for (const tag of tags) {
        arrivalsList.push({
          id: ev.key,
          key: ev.key,
          name: held.name || ev.key,
          known: held.known,
          basis: held.basis,
          row: held.basis.row,
          source: 'arrived',
          arrivedFrom: ev.sourceDate,
          seat: {
            locus: cfg.destination.locus || cfg.transfer.locus || null,
            destination: cfg.destination.rule || null,
            latin: cfg.destination.latin || null
          },
          rule: null,
          territorial: tag,
          certain: true
        });
      }
    }

    return { arrivals: arrivalsList, destinations: destMap };
  }

  function lookupComputedDestination(destinations, option, key) {
    if (!destinations) return null;
    const branchKey = option || '';
    if (destinations[branchKey] && destinations[branchKey][key]) {
      return destinations[branchKey][key];
    }
    if (destinations[''] && destinations[''][key]) {
      return destinations[''][key];
    }
    return null;
  }

  /**
   * RG 33: a second- or third-class vigil is omitted outright (penitus omittitur)
   * if the feast it precedes is transferred or reduced to a commemoration.
   */
  function applyVigilLookahead(year, rubrics, isoDate, candidates, option) {
    const rule = (rubrics.impediment && rubrics.impediment.vigil_dropped) || null;
    const feasts = rule && rule.feasts;
    if (!feasts || typeof feasts !== 'object') return candidates;

    const nextDate = shift(isoDate, 1);
    if (nextDate.slice(0, 4) !== isoDate.slice(0, 4)) return candidates;

    const relevant = candidates.filter(
      (one) => one.key && Object.prototype.hasOwnProperty.call(feasts, one.key)
    );
    if (!relevant.length) return candidates;

    const nextDerived = deriveWithSelection(
      { year: year, rubrics: rubrics, date: nextDate },
      null,
      { skipVigilLookahead: true }
    );
    const nextBranch = (nextDerived.options || []).find((b) => b.option === option) ||
      (nextDerived.options || [])[0];
    if (!nextBranch || !nextBranch.settled) return candidates;

    return candidates.map(function (one) {
      if (!one.key || !Object.prototype.hasOwnProperty.call(feasts, one.key)) return one;
      const feastKey = feasts[one.key];
      const lost = (nextBranch.losers || []).find(function (l) {
        return l.id === feastKey &&
          (l.disposition === 'transferred' || l.disposition === 'commemorated' || l.disposition === 'omitted');
      });
      if (!lost) return one;
      const reason = lost.disposition === 'transferred'
        ? 'transferred'
        : (lost.disposition === 'commemorated' ? 'reduced to a commemoration' : 'omitted');
      return Object.assign({}, one, {
        suppressedBy: {
          locus: rule.locus || 'RG 33',
          why: 'omitted because ' + lost.name + ' on ' + nextDate + ' is ' + reason +
            (rule.gloss ? ' (' + rule.gloss + ')' : '')
        }
      });
    });
  }

  /**
   * Celebrations the Missal carries that this calendar index does not.
   *
   * A missing formulary is not a neutral gap. On the last Sunday of October the
   * derivation would otherwise announce a numbered Sunday after Pentecost as
   * the day, which Christ the King displaces — a confident, wrong answer of
   * exactly the kind this file exists to refuse. So the absences are dated in
   * the rubrics source and reported at the date they would have occupied.
   */
  function absencesOn(rubrics, isoDate) {
    const md = monthDay(isoDate);
    const weekday = weekdayOf(isoDate);
    return (rubrics.known_absences || []).filter(function (entry) {
      const match = entry.match || {};
      if (match.weekday && match.weekday !== weekday) return false;
      if ((match.from || match.to) && !inWindow(md, match.from, match.to)) return false;
      if (match.on && match.on !== md) return false;
      return true;
    });
  }

  /* ------------------------------------------------------------------------
   * Source-declared limits of the occurrence model
   * --------------------------------------------------------------------- */

  function valuesOf(value) {
    return Array.isArray(value) ? value : [value];
  }

  /** The public part of an unsettled source row; `when` is model apparatus. */
  function publicUnsettled(entry) {
    const out = { what: entry.what, why: entry.why };
    if (entry.locus) out.locus = entry.locus;
    if (entry.scope) out.scope = entry.scope;
    return out;
  }

  /**
   * Match one structured, conjunctive `unsettled[].when` against this branch.
   *
   * The `candidate_` predicates identify one subject candidate. The two `with_`
   * predicates identify one distinct competitor, so a condition cannot be made
   * true by combining the basis of one candidate with the row of another. An
   * unknown selector is a source/model contract error, never permission to
   * continue to a confident result.
   */
  function unsettledConditionHolds(when, candidates, winner) {
    const allowed = [
      'candidate_key', 'candidate_key_matches', 'candidate_basis',
      'candidate_origin', 'candidate_wins', 'with_basis',
      'with_precedence_place', 'unless_ferial_office_prescribed'
    ];
    const fields = Object.keys(when || {});
    const unknown = fields.filter((field) => allowed.indexOf(field) < 0);
    if (unknown.length) {
      throw new Error('unsupported unsettled condition field(s): ' + unknown.join(', '));
    }
    if (!fields.length) throw new Error('an unsettled condition must not be empty');
    if (Object.prototype.hasOwnProperty.call(when, 'candidate_wins') &&
        when.candidate_wins !== true) {
      throw new Error('candidate_wins currently supports only the value true');
    }

    const pattern = when.candidate_key_matches
      ? new RegExp(when.candidate_key_matches) : null;
    const subjects = candidates.filter(function (candidate) {
      if (when.candidate_key && candidate.key !== when.candidate_key) return false;
      if (pattern && (!candidate.key || !pattern.test(candidate.key))) return false;
      if (when.candidate_basis &&
          valuesOf(when.candidate_basis).indexOf(candidate.basis.id) < 0) return false;
      if (when.candidate_origin &&
          (!candidate.rule || candidate.rule.origin !== when.candidate_origin)) return false;
      if (when.candidate_wins && candidate !== winner) return false;
      return true;
    });
    if (!subjects.length) return false;

    const hasCompanionPredicate = when.with_basis || when.with_precedence_place;
    if (!hasCompanionPredicate) return true;
    return subjects.some(function (subject) {
      return candidates.some(function (other) {
        if (other === subject) return false;
        if (when.with_basis &&
            valuesOf(when.with_basis).indexOf(other.basis.id) < 0) return false;
        if (when.with_precedence_place) {
          const range = when.with_precedence_place;
          if (other.row == null) return false;
          if (range.min != null && other.row < range.min) return false;
          if (range.max != null && other.row > range.max) return false;
        }
        return true;
      });
    });
  }

  function sourceUnsettledOn(rubrics, candidates, winner, winnerScoped) {
    return (rubrics.unsettled || [])
      .filter(function (entry) {
        if (!entry.when || Boolean(entry.when.candidate_wins) !== Boolean(winnerScoped)) {
          return false;
        }
        if (entry.when.unless_ferial_office_prescribed) {
          const privilege = privilegedObservance(rubrics, candidates);
          if (privilege && privilege.rule.feast_occurrence) return false;
        }
        return unsettledConditionHolds(entry.when, candidates, winner);
      })
      .map(publicUnsettled);
  }

  /**
   * RG 110 is not an ordinary, independently disposable commemoration.
   *
   * Until the counted group and its consumers are implemented, refuse only
   * where a source-identified member would actually enter either oration
   * series. An occurrence where both members are omitted needs no group and
   * remains settled. These exact pairs belong to the source, never to an
   * inference from a saint's name or a formulary key fragment.
   */
  function inseparableUnsettledOn(rubrics, winner, low, sung) {
    const rule = (rubrics.commemoration || {}).inseparable;
    if (!rule || !Object.prototype.hasOwnProperty.call(rule, 'unapplied')) return [];
    const limit = rule.unapplied;
    if (!limit || typeof limit !== 'object' || Array.isArray(limit) ||
        rule.applied !== false || Object.keys(limit).sort().join(',') !== 'pairs,scope,what,why' ||
        !Array.isArray(limit.pairs) || !limit.pairs.length ||
        typeof limit.what !== 'string' || !limit.what ||
        typeof limit.why !== 'string' || !limit.why || limit.scope !== 'oration-owner') {
      throw new Error('malformed unapplied inseparable-oration source rule');
    }
    const admitted = (low.commemorations || []).concat(sung ? sung.commemorations || [] : []);
    const used = new Set();
    return limit.pairs.filter(function (pair) {
      if (!pair || Object.keys(pair).sort().join(',') !== 'companion,host,locus' ||
          typeof pair.host !== 'string' || !pair.host ||
          typeof pair.companion !== 'string' || !pair.companion ||
          pair.host === pair.companion || typeof pair.locus !== 'string' || !pair.locus) {
        throw new Error('malformed unapplied inseparable-oration pair');
      }
      if (!(rubrics.keys || {})[pair.host] || !(rubrics.keys || {})[pair.companion] ||
          used.has(pair.host) || used.has(pair.companion)) {
        throw new Error('unknown or repeated unapplied inseparable-oration member');
      }
      used.add(pair.host);
      used.add(pair.companion);
      return (winner && (winner.key === pair.host || winner.key === pair.companion)) ||
        admitted.some(function (one) { return one.key === pair.host || one.key === pair.companion; });
    }).map(function (pair) {
      return { what: limit.what, why: limit.why, scope: limit.scope, locus: pair.locus };
    });
  }

  /** The source's closed, dated RG 110 relationships, when execution is enabled. */
  function inseparablePairs(rubrics) {
    const rule = (rubrics.commemoration || {}).inseparable;
    if (!rule) return [];
    if (rule.applied !== true) {
      if (Object.prototype.hasOwnProperty.call(rule, 'pairs') ||
          Object.prototype.hasOwnProperty.call(rule, 'execution')) {
        throw new Error('inseparable execution fields require applied: true');
      }
      return [];
    }
    if (Object.prototype.hasOwnProperty.call(rule, 'unapplied') ||
        !Array.isArray(rule.pairs) || !rule.pairs.length ||
        !rule.execution || Object.keys(rule.execution).sort().join(',') !==
          'commemorated_order,conclusion,count,scope,slots' ||
        rule.execution.count !== 1 || rule.execution.conclusion !== 'single' ||
        rule.execution.commemorated_order !== 'before-other-commemorations' ||
        rule.execution.scope !== 'dated-mass-of-office' ||
        JSON.stringify(rule.execution.slots) !== JSON.stringify(['Collect', 'Secret', 'Postcommunion'])) {
      throw new Error('malformed applied inseparable-oration source rule');
    }
    const used = new Set();
    rule.pairs.forEach(function (pair) {
      if (!pair || Object.keys(pair).sort().join(',') !== 'companion,host,locus' ||
          typeof pair.host !== 'string' || !pair.host ||
          typeof pair.companion !== 'string' || !pair.companion ||
          pair.host === pair.companion || typeof pair.locus !== 'string' || !pair.locus ||
          !(rubrics.keys || {})[pair.host] || !(rubrics.keys || {})[pair.companion] ||
          used.has(pair.host) || used.has(pair.companion)) {
        throw new Error('malformed applied inseparable-oration pair');
      }
      const host = classify(rubrics, pair.host).basis;
      const companion = classify(rubrics, pair.companion).basis;
      if (host.nature !== 'feast' || companion.nature !== 'commemoration') {
        throw new Error('inseparable orations require a feast host and commemoration companion');
      }
      used.add(pair.host); used.add(pair.companion);
    });
    return rule.pairs;
  }

  /**
   * A companion has no independent ceiling admission. Admit the host first;
   * attach the pair only if that host survives, in either Low or sung use.
   * A missing calendar member cannot be supplied from a name or a Common.
   */
  function disposeWithInseparable(rubrics, winner, losers, owner, isoDate, sung, remarks, pairs,
                                  option, generalDestinations) {
    if (!pairs.length) {
      return dispose(rubrics, winner, losers, owner, isoDate, sung, remarks, option, generalDestinations);
    }
    const companions = new Set(pairs.map(function (pair) { return pair.companion; }));
    const candidates = [winner].concat(losers).filter(Boolean);
    const held = dispose(rubrics, winner, losers.filter(function (one) {
      return !companions.has(one.key);
    }), owner, isoDate, sung, remarks, option, generalDestinations);
    const groups = [];
    const unresolved = [];
    pairs.forEach(function (pair) {
      const host = candidates.find(function (one) { return one.key === pair.host; });
      const companion = candidates.find(function (one) { return one.key === pair.companion; });
      const admitted = host && (host === winner || held.commemorations.indexOf(host) >= 0);
      if (admitted && companion) {
        groups.push({ host: host, companion: companion, locus: pair.locus });
        held.losers.push({candidate: companion, id: companion.id, disposition: 'attached',
          locus: pair.locus, why: 'inseparably joined to ' + host.name + ' under one conclusion; counted with it as one prayer'});
      } else if (admitted || (companion && !host &&
          dispose(rubrics, winner, losers, owner, isoDate, sung, [], option, generalDestinations).commemorations
            .indexOf(companion) >= 0)) {
        unresolved.push({what: 'the inseparable Peter-Paul prayer group', scope: 'oration-owner',
          locus: pair.locus, why: 'an admitted inseparable group lacks its source-identified host or companion in this calendar result; no missing member is manufactured'});
      } else if (companion) {
        held.losers.push({candidate: companion, id: companion.id, disposition: 'omitted',
          locus: pair.locus, why: 'the inseparable host is not admitted; its companion is not independently commemorated'});
      }
    });
    // RG 110 c is the specific exception to the ordinary RG 113 ordering.
    held.commemorations.sort(function (a, b) {
      const aGroup = groups.some(function (one) { return one.host === a; });
      const bGroup = groups.some(function (one) { return one.host === b; });
      return Number(bGroup) - Number(aGroup);
    });
    held.groups = groups;
    held.unsettled = unresolved;
    return held;
  }

  /* ------------------------------------------------------------------------
   * The territorial split
   *
   * A candidate tagged with an option holds only where the competent authority
   * has taken that option. The derivation is therefore run once per option
   * present, and the page shows both. Choosing one here would be inventing a
   * territorial decision out of arithmetic, which is exactly what the calendar
   * layer refuses to do.
   * --------------------------------------------------------------------- */

  /**
   * Every option the day must be derived under, not merely the ones tagged here.
   *
   * The trap: on 14 May 2026 the Ascension is tagged `ascension-thursday` and
   * Saint Matthias is tagged with nothing. Branching only over the tags present
   * would derive the Thursday form alone — and the whole point of the other
   * branch is that the Ascension is *absent* from that date, which leaves the
   * feast standing. So the families are read from the year file, and every
   * option of an involved family gets a branch, including the ones under which
   * a candidate simply does not hold.
   */
  function optionsToDerive(year, candidates) {
    const present = [];
    for (const one of candidates) {
      if (one.territorial && present.indexOf(one.territorial) < 0) present.push(one.territorial);
    }
    if (!present.length) return [];

    const held = [];
    for (const family of Object.keys(year.territorial || {})) {
      const options = (year.territorial[family] || {}).options;
      if (!Array.isArray(options)) continue;
      if (!options.some((option) => present.indexOf(option) >= 0)) continue;
      for (const option of options) if (held.indexOf(option) < 0) held.push(option);
    }
    // A tag whose family the year file does not describe still gets its branch,
    // rather than being quietly dropped into the untagged case.
    for (const option of present) if (held.indexOf(option) < 0) held.push(option);
    return held;
  }

  /* ------------------------------------------------------------------------
   * Decision two: which day takes the day
   * --------------------------------------------------------------------- */

  function competes(one) {
    return one.basis && one.basis.competes !== false && one.row != null;
  }

  function privilegedObservance(rubrics, candidates) {
    for (const rule of (rubrics.precedence || {}).privileged_observances || []) {
      const holder = candidates.find(one => one.source === 'index' && rule.keys.includes(one.key));
      if (holder) return {holder, rule};
    }
    return null;
  }

  function rank(rubrics, candidates, unsettled, owner, isoDate) {
    const contest = [];
    const defeated = [];
    // An entry the calendar inscribes as a commemoration occupies no row of the
    // table, so it can never take the day — but it is still due its collect.
    // Dropping it here for not competing is how a third collect goes missing.
    const standingAside = [];
    const privileged = privilegedObservance(rubrics, candidates);
    const feria = privileged && privileged.rule.feast_occurrence;
    if (feria) privileged.holder.ferialOccurrence = feria;

    for (const one of candidates) {
      if (feria && one.rule && one.rule.origin === 'fixed-date' && (!one.known || one.basis.nature === 'unknown')) {
        standingAside.push(one);
        continue;
      }
      if (!one.known) {
        unsettled.push({
          what: one.id,
          why: 'the rubrics source carries no assignment rule for this mass, so it cannot be ranked'
        });
        continue;
      }
      // A named transfer moves the celebration on its inscribed date. Keep it
      // among the candidates so its disposition and destination remain visible.
      const transferred = one.source === 'index' && matchingProperSeat(rubrics, one.key, owner, isoDate);
      if (one.suppressedBy || transferred) {
        contest.push(one);
        defeated.push(one);
        continue;
      }
      if (!competes(one)) {
        if (one.basis.commemoration && one.basis.commemoration !== 'none') standingAside.push(one);
        continue;
      }
      contest.push(one);
    }

    // Overrides run before the comparison. Some change the basis on which an
    // occurrence is compared; the older shapes below defeat a candidate that
    // the row numbers alone would have made the winner.
    for (const override of rubrics.overrides || []) {
      if (override.stated_only || !override.key) continue;
      const target = contest.find((one) => one.key === override.key);
      if (!target) continue;

      // Prot. n. 2671/98/L does not decide which memorial wins. It changes the
      // status of the Immaculate Heart and every obligatory memorial occurring
      // with it to optional for that year. Re-basing both candidates before
      // comparison preserves that distinction: the source states a reduction,
      // and the ordinary optional-memorial rule below leaves the choice open.
      if (override.when_with_basis && override.reduce_with_to_basis) {
        const companions = contest.filter(
          (one) => one !== target && one.basis.id === override.when_with_basis
        );
        const reducedBasis = (rubrics.bases || []).find(
          (one) => one.id === override.reduce_with_to_basis
        );
        if (!companions.length || !reducedBasis) continue;
        for (const one of [target].concat(companions)) {
          one.reducedBy = {
            override: override,
            fromBasis: one.basis
          };
          one.basis = reducedBasis;
          one.row = reducedBasis.row;
        }
        continue;
      }

      // A printed disposition may omit one named celebration entirely when
      // another named celebration occurs. It resolves the contest and the
      // commemoration separately; no generic same-Person identity is inferred.
      if (override.omitted_when_with) {
        const companion = contest.find((one) => one !== target && one.key === override.omitted_when_with);
        if (!companion) continue;
        target.defeatedBy = { override: override, by: companion.id };
        defeated.push(target);
        continue;
      }

      if (override.yields_to) {
        const beats = contest.find((one) => one !== target && one.basis.nature === override.yields_to);
        if (!beats) continue;
        target.defeatedBy = { override: override, by: beats.id };
        defeated.push(target);
        continue;
      }
      // The other direction: a named celebration that takes a slot from
      // whatever else the arithmetic put in it.
      if (override.over_key_matches) {
        const pattern = new RegExp(override.over_key_matches);
        for (const one of contest) {
          if (one === target || !one.key || !pattern.test(one.key)) continue;
          if (override.when_same_row && one.row !== target.row) continue;
          one.defeatedBy = { override: override, by: target.id };
          defeated.push(one);
        }
      }
    }

    // Some named days take precedence over every competing feast. Their
    // claim comes from the printed rule, independently of the numeric table.
    const privilege = privilegedObservance(rubrics, contest);
    if (privilege) {
      for (const one of contest) {
        if (one === privilege.holder || defeated.includes(one)) continue;
        one.defeatedBy = {override: privilege.rule, by: privilege.holder.id};
        defeated.push(one);
      }
    }
    const standing = contest.filter((one) => defeated.indexOf(one) < 0);
    if (!standing.length) return { winner: null, contest: contest, defeated: defeated, aside: standingAside };

    let best = standing[0];
    for (const one of standing) if (one.row < best.row) best = one;
    const tied = standing.filter((one) => one.row === best.row);

    // Optional does not mean "the highest optional memorial must be kept". It
    // means one may be kept, or all may be omitted and the underlying day kept.
    // This is an answered choice even when there is only one optional memorial.
    // The old tied-only condition handled several optional memorials but made a
    // single one a compulsory winner and reported its weekday as displaced.
    if (tied.every((one) => one.basis.optional)) {
      const underlying = standing.filter(
        (one) => one.row > best.row && one.basis.constitutes_the_day
      );
      return {
        winner: null,
        contest: contest,
        defeated: defeated,
        aside: standingAside,
        choice: tied.concat(underlying)
      };
    }

    if (tied.length > 1) {
      // A non-optional tie is a gap in the rules, and the derivation stops.
      // Naming the rule that would settle it is the useful part. Several of
      // the real ties turn on the identity of a divine Person or of a saint,
      // which the source declares and deliberately never applies.
      const stated = (rubrics.overrides || []).filter((one) => one.stated_only);
      unsettled.push({
        // The NAME, not the id. A mass key is `ss-septem-fratrum-martyrum-ac-ss`,
        // and this is the one place the model put one into a sentence the page
        // prints — so a tied day rendered what read as corrupted text in the
        // margin. Every other candidate here is named; this was the outlier.
        what: tied.map((one) => one.name || one.id).join(' and '),
        why:
          'both stand at ' + placeWord(rubrics) + ' ' + best.row +
          ((rubrics.precedence || {}).unresolved_tie
            ? '. ' + rubrics.precedence.unresolved_tie
            : ', and the table orders within a row by a property — movable before fixed, ' +
          'proper before indulted — that a mass key does not carry. This repository ' +
          'does not choose between them.'),
        seeAlso: stated.map((one) => ({ locus: one.locus, why: one.why }))
      });
      return { winner: null, contest: contest, defeated: defeated, aside: standingAside, tied: tied };
    }
    return { winner: best, contest: contest, defeated: defeated, aside: standingAside };
  }

  function placeWord(rubrics) {
    return rubrics.calendar === 'roman-1962' ? 'row' : 'place';
  }

  /* ------------------------------------------------------------------------
   * Decision three: what becomes of the day that lost
   * --------------------------------------------------------------------- */

  /** Is this loser carried away by a transfer rather than left on the day? */
  function transferOf(rubrics, loser, winner, owner, isoDate, option, generalDestinations) {
    const transfer = (rubrics.impediment && rubrics.impediment.transfer) || {};
    const matchedSeat = matchingProperSeat(rubrics, loser.key, owner, isoDate);
    if (matchedSeat) {
      const seat = matchedSeat.seat;
      return {
        disposition: 'transferred',
        locus: seat.locus,
        why: (seat.anticipated ? 'anticipated' : 'transferred') +
          ' as to its own proper seat: ' + seat.destination,
        destination: matchedSeat.destination,
        latin: seat.latin || null
      };
    }

    // NUALC 5 is different from the general "nearest free day" rule: its own
    // source fixes the following Monday by an exact offset. Once the source
    // declares the weekday, seasons, exceptions and eligible class, both ends
    // of that movement can be derived without guessing at an Ordo.
    const sundayRule = transfer.sunday_rule || null;
    if (winner && sundayTransferRuleHolds(sundayRule, owner, isoDate, winner) &&
        transferRuleAppliesTo(sundayRule, loser)) {
      return {
        disposition: 'transferred',
        locus: sundayRule.locus || transfer.locus || null,
        why: sundayRule.what || 'transferred to the following day',
        destination: shift(isoDate, sundayRule.seat_offset_days),
        latin: sundayRule.latin || null
      };
    }

    if (!isTransferEligible(rubrics, loser)) return null;
    const computedDest = lookupComputedDestination(generalDestinations, option, loser.key);
    return {
      disposition: 'transferred',
      locus: (computedDest && transfer.destination && transfer.destination.locus) || transfer.locus,
      why: transfer.destination && transfer.destination.rule
        ? 'transferred to ' + transfer.destination.rule
        : 'transferred',
      destination: computedDest,
      destinationNotComputed: computedDest ? null : (transfer.destination ? transfer.destination.why_not || null : null)
    };
  }

  function classOfRow(rubrics, row) {
    const found = rowLabel(rubrics, row);
    return found ? found.class || null : null;
  }

  function ceilingFor(rubrics, winner, sung, isoDate) {
    const block = (rubrics.commemoration && rubrics.commemoration.ceilings) || null;
    if (!block) return null;
    if (sung && block.sung_non_conventual) return block.sung_non_conventual;
    const winnerClass = winner ? (winner.basis.class || classOfRow(rubrics, winner.row)) : null;
    // RG 16 a is carried by the source basis: an eligible feast of the Lord
    // takes the occurring Sunday's rights, including its commemoration limit.
    const winnerNature = winner && winner.basis.sunday_privileges && weekdayOf(isoDate) === 'sunday'
      ? 'sunday' : winner && winner.basis.nature;
    for (const rule of block.rules || []) {
      const wanted = Array.isArray(rule.when_class) ? rule.when_class : [rule.when_class];
      if (wanted.indexOf(winnerClass) < 0) continue;
      if (rule.when_nature && rule.when_nature !== winnerNature) continue;
      return rule;
    }
    return null;
  }

  /**
   * Every exclusion the rubrics say to apply, with the clause that applies it.
   *
   * The clauses the source marks `applied: false` are the ones that turn on the
   * identity of a divine Person or of a saint, which cannot be read off a mass
   * key. They are returned as remarks so the page can name them at the step and
   * are never used to drop anything.
   */
  function excluded(rubrics, winner, loser) {
    const block = (rubrics.commemoration && rubrics.commemoration.exclusions) || null;
    if (!block || !winner) return null;
    for (const clause of block.list || []) {
      if (!clause.applied) continue;
      if (clause.clause === 'b') {
        const sundayThenLord = winner.basis.nature === 'sunday' && loser.basis.of_the_lord;
        const lordThenSunday = winner.basis.of_the_lord && loser.basis.nature === 'sunday';
        if (sundayThenLord || lordThenSunday) {
          return { locus: block.locus + ' ' + clause.clause, what: clause.what };
        }
      }
      if (clause.clause === 'c') {
        if (winner.basis.de_tempore && loser.basis.de_tempore) {
          return { locus: block.locus + ' ' + clause.clause, what: clause.what };
        }
      }
    }
    return null;
  }

  /** What the day's Mass leaves out, or keeps for a private Mass alone. */
  function restricted(rubrics, winner, loser) {
    const block = (rubrics.commemoration || {}).restricted;
    const rule = block && winner && block.rules.find((one) =>
      (one.keys || []).includes(winner.key) || (one.rows || []).includes(winner.row));
    const kind = !rule ? null
      : rule.omitted === 'all' || rule.omitted.includes(loser.basis.id) ? 'omitted'
        : rule.private.includes(loser.basis.id) ? 'private' : null;
    return kind && {kind, locus: rule.locus || block.locus, why: rule.why};
  }

  /**
   * Where a commemoration stands: by the calendar's own list of rows, else by
   * the table. An entry with no row of its own goes last.
   */
  function commemorationPlace(rubrics, eligible) {
    const LAST = Number.MAX_SAFE_INTEGER;
    const order = (rubrics.commemoration || {}).order || {};
    if (!order.rows) return (one) => one.afterRow != null ? one.afterRow + 0.5 : one.row == null ? LAST : one.row;
    const at = (row) => order.rows.includes(row) ? order.rows.indexOf(row) : LAST;
    const own = (one) => one.basis.nature === 'sunday' ? -1
      : one.afterRow != null ? at(one.afterRow) + 0.5 : at(one.row);
    return (one) => {
      const pair = ((order.companions || {}).pairs || []).find((row) => row.companion === one.key);
      if (!pair) return own(one);
      const host = eligible.find((other) => other.key === pair.host);
      return host ? own(host) + 0.25 : -2;
    };
  }

  function nativityVigilCommemoration(rubrics, winner, loser, isoDate) {
    const rule = (rubrics.commemoration || {}).nativity_vigil_on_sunday;
    if (!rule || rubrics.calendar !== 'roman-pre-1955' || !winner || !loser ||
        winner.key !== rule.principal || loser.key !== rule.commemorated ||
        winner.source !== 'index' || loser.source !== 'index' || loser.basis.nature !== 'sunday' ||
        monthDay(isoDate) !== rule.month_day || weekdayOf(isoDate) !== rule.weekday) return null;
    return rule;
  }

  /**
   * The older book commemorates the Litanies in every Mass of their days. Their
   * own Mass is a further Mass, never a competitor, so it is added here. A day
   * that has the Mass, or the feria with its prayers, already has them.
   */
  function litanyCommemoration(rubrics, winner, candidates) {
    const rule = (rubrics.commemoration || {}).litanies;
    if (!rule || !winner || candidateFormularyKey(winner) === rule.mass ||
        candidates.some((one) => one.impliedBy && one.impliedBy.id === rule.feria)) return [];
    return candidates.filter((one) => one.key === rule.mass && one.source === 'index').map((one) =>
      Object.assign({}, one, {properAdmission: true, afterRow: rule.after_row,
        basis: Object.assign({}, one.basis, {why: rule.what, commemoration_locus: rule.locus})}));
  }

  // The older Office table gives these four ferias the whole Office. Its
  // secondary rulings depend on the earlier feast grade and, for simple
  // feasts at solemn Mass, on the commemoration at first Vespers.
  function disposeFerialFeasts(rubrics, winner, losers, owner, isoDate, sung, remarks, option, generalDestinations) {
    const rule = winner.ferialOccurrence;
    const isFeast = one => ['feast', 'commemoration', 'unknown'].includes(one.basis.nature);
    const other = losers.filter(one => !isFeast(one));
    const held = other.length ? dispose(rubrics, Object.assign({}, winner, {ferialOccurrence: null}),
      other, owner, isoDate, sung, remarks, option, generalDestinations) : {losers: [], commemorations: []};
    const out = held.losers;
    const admitted = held.commemorations;
    for (const loser of losers.filter(isFeast)) {
      const result = {candidate: loser, id: loser.id, locus: rule.locus};
      const native = (rubrics.keys[loser.key] || {}).native_grade;
      const seat = matchingProperSeat(rubrics, loser.key, owner, isoDate);
      const simple = native && rule.simple_rows.includes(loser.row);
      if (seat || (native && rule.transfer_rows.includes(loser.row))) {
        const move = transferOf(rubrics, loser, winner, owner, isoDate, option, generalDestinations);
        Object.assign(result, move || {disposition: 'transferred', locus: rule.locus,
          why: 'The occurring first- or second-class double transfers. Its destination is unverified.'});
      } else if (native && (rule.commemorate_rows.includes(loser.row) || (simple && !sung))) {
        result.disposition = 'commemorated';
        result.kind = 'ordinary';
        result.why = simple ? 'The simple feast is commemorated at private Mass.' :
          'The Breviary commemorates this feast at the ferial Office. The Missal admits its commemoration at Mass.';
        admitted.push(Object.assign({}, loser, {privateOnly: Boolean(simple), basis: Object.assign({}, loser.basis,
          {commemoration_locus: rule.locus, why: result.why})}));
        if (simple) remarks.push({what: loser.name + ' is commemorated at private Mass. At solemn Mass this requires a commemoration at first Vespers, which is unverified here.', locus: rule.locus});
      } else {
        result.disposition = 'unresolved';
        result.why = simple ? 'Commemoration at solemn Mass depends on first Vespers, which is unverified.' :
          'The earlier feast grade is unverified, so its commemoration or transfer is unresolved.';
        if (rule.dependent && loser.key === rule.dependent.companion && losers.some(one => one.key === rule.dependent.host)) {
          result.locus = rule.dependent.locus;
          result.why = 'The named companion belongs to the Mass of its host. Its independent commemoration at the ferial Mass is unverified.';
        }
        if (!sung) remarks.push({what: loser.name + ' — ' + result.why, locus: result.locus});
      }
      out.push(result);
    }
    const place = commemorationPlace(rubrics, admitted);
    return {losers: out, commemorations: admitted.sort((a, b) => place(a) - place(b)), ceiling: null};
  }

  /** The rule by which a memorial gives this day its Collect and nothing else, or null. */
  function collectOnly(rubrics, winner, loser) {
    const rule = (rubrics.commemoration || {}).surviving_qualification;
    return rule && winner && (rule.applies_when_winner_basis || []).includes(winner.basis.id) &&
      (rule.applies_when_loser_basis || []).includes(loser.basis.id) ? rule : null;
  }

  function dispose(rubrics, winner, losers, owner, isoDate, sung, remarks, option, generalDestinations) {
    if (winner && winner.ferialOccurrence) {
      return disposeFerialFeasts(rubrics, winner, losers, owner, isoDate, sung, remarks, option, generalDestinations);
    }
    const out = [];
    const admitted = [];
    const ceiling = ceilingFor(rubrics, winner, sung, isoDate);
    const ceilingLocus = (rubrics.commemoration && rubrics.commemoration.ceilings || {}).locus || null;
    const impediment = rubrics.impediment || {};
    const reduction = impediment.reduction || null;
    const season = seasonOf(owner, isoDate, option);
    const commemorates = !(rubrics.commemoration && rubrics.commemoration.exists === false);

    // First pass: everything that leaves the day entirely.
    const remaining = [];
    for (const loser of losers) {
      if (loser.suppressedBy) {
        out.push({
          candidate: loser,
          id: loser.id,
          disposition: 'omitted',
          locus: loser.suppressedBy.locus,
          why: loser.suppressedBy.why
        });
        continue;
      }
      const explicitOmission = loser.defeatedBy && loser.defeatedBy.override;
      if (explicitOmission && explicitOmission.omitted_when_with) {
        out.push({candidate: loser, id: loser.id, disposition: 'omitted',
          locus: explicitOmission.locus, why: explicitOmission.why});
        continue;
      }
      const moved = transferOf(rubrics, loser, winner, owner, isoDate, option, generalDestinations);
      if (moved) { out.push(Object.assign({ candidate: loser, id: loser.id }, moved)); continue; }

      if (loser.defeatedBy) {
        remaining.push(loser);
        continue;
      }

      if (
        reduction && winner &&
        (reduction.applies_when_loser_basis || []).indexOf(loser.basis.id) >= 0 &&
        (reduction.applies_when_winner_basis || []).indexOf(winner.basis.id) >= 0 &&
        (!reduction.only_in_season || reduction.only_in_season.indexOf(season) >= 0)
      ) {
        out.push({
          candidate: loser,
          id: loser.id,
          disposition: 'reduced',
          locus: reduction.locus,
          why: reduction.what,
          latin: reduction.latin || null
        });
        continue;
      }
      const collect = collectOnly(rubrics, winner, loser);
      if (collect) {
        out.push({candidate: loser, id: loser.id, disposition: 'reduced', locus: collect.locus, why: collect.what});
        continue;
      }
      remaining.push(loser);
    }

    if (!commemorates) {
      const omission = impediment.omission || {};
      for (const loser of remaining) {
        out.push({
          candidate: loser,
          id: loser.id,
          disposition: 'omitted',
          locus: omission.locus || null,
          why: omission.gloss || 'omitted for the year',
          latin: omission.latin || null
        });
      }
      return { losers: out, commemorations: [], ceiling: null };
    }

    // Second pass: which of the rest may be commemorated, in the order RG 113
    // gives — the season first, then the table.
    const eligible = [];
    const vigilRule = (rubrics.commemoration || {}).matthias_vigil;
    const withVigil = vigilRule && winner && winner.source === 'index' &&
      remaining.some(one => one.key === vigilRule.vigil && one.source === 'index') &&
      (vigilRule.feast_hosts.includes(winner.key) || winner.basis.nature === 'feria');
    const rosary = (rubrics.commemoration || {}).rosary_private_mass;
    const privateRosary = rosary && winner && winner.source === 'index' &&
      winner.key === rosary.principal && monthDay(isoDate) === rosary.month_day;
    for (const loser of remaining) {
      if (loser.afterRow != null) { eligible.push(loser); continue; }
      if (privateRosary && loser.source === 'implied' && loser.basis.nature === 'office') {
        out.push({candidate: loser, id: loser.id, disposition: 'omitted', locus: rosary.locus, why: rosary.why});
        continue;
      }
      if (privateRosary && loser.source === 'index' && rosary.ordered.includes(loser.key)) {
        if (sung) {
          out.push({candidate: loser, id: loser.id, disposition: 'omitted', locus: rosary.locus, why: rosary.why});
        } else {
          eligible.push(Object.assign({}, loser, {properAdmission: true, privateOnly: true, properOrder: rosary.ordered.indexOf(loser.key),
            basis: Object.assign({}, loser.basis, {why: rosary.why, commemoration_locus: rosary.locus})}));
        }
        continue;
      }
      if (withVigil && (loser.key === vigilRule.vigil ||
          (winner.key === vigilRule.chair && loser.key === vigilRule.companion))) {
        const first = loser.key === vigilRule.companion;
        const why = first ? vigilRule.companion_why : vigilRule.vigil_why;
        eligible.push(Object.assign({}, loser, {properAdmission: true, beforeOthers: first,
          basis: Object.assign({}, loser.basis, {why, commemoration_locus: vigilRule.locus})}));
        continue;
      }
      if (loser.basis.commemoration === 'none') {
        out.push({
          candidate: loser,
          id: loser.id,
          disposition: 'omitted',
          locus: loser.basis.commemoration_locus || null,
          why: 'a day of this kind is never commemorated'
        });
        continue;
      }
      const vigilDropped = dropVigil(rubrics, winner, loser);
      if (vigilDropped) { out.push(Object.assign({ candidate: loser, id: loser.id }, vigilDropped)); continue; }

      const proper = nativityVigilCommemoration(rubrics, winner, loser, isoDate);
      if (proper) {
        eligible.push(Object.assign({}, loser, {basis: Object.assign({}, loser.basis,
          {why: proper.what, commemoration_locus: proper.locus}), properCommemoration: proper, properAdmission: true}));
        continue;
      }
      const bar = excluded(rubrics, winner, loser);
      if (bar) {
        out.push({
          candidate: loser,
          id: loser.id,
          disposition: 'omitted',
          locus: bar.locus,
          why: bar.what
        });
        continue;
      }
      const limit = restricted(rubrics, winner, loser);
      if (limit && (sung || limit.kind === 'omitted')) {
        out.push({candidate: loser, id: loser.id, disposition: 'omitted', locus: limit.locus, why: limit.why});
        continue;
      }
      eligible.push(limit ? Object.assign({}, loser, {privateOnly: true}) : loser);
    }

    // RG 113: the season first, then the order of the table.
    const place = commemorationPlace(rubrics, eligible);
    eligible.sort(function (a, b) {
      if (Boolean(a.beforeOthers) !== Boolean(b.beforeOthers)) return a.beforeOthers ? -1 : 1;
      const seasonal = (b.basis.de_tempore ? 1 : 0) - (a.basis.de_tempore ? 1 : 0);
      if (seasonal) return seasonal;
      if (a.properOrder != null && b.properOrder != null) return a.properOrder - b.properOrder;
      return place(a) - place(b);
    });

    const order = (rubrics.commemoration && rubrics.commemoration.order) || {};
    const surplus = (rubrics.commemoration && rubrics.commemoration.surplus) || {};
    const privilegedDisplacesOrdinary = ceiling && ceiling.displaced_by_privileged &&
      eligible.some((one) => one.basis.commemoration === 'privileged');
    let seasonalTaken = false;

    for (const loser of eligible) {
      const privileged = loser.basis.commemoration === 'privileged';
      if (loser.properAdmission) {
        admitted.push(loser);
        out.push({candidate: loser, id: loser.id, disposition: 'commemorated', kind: privileged ? 'privileged' : 'ordinary',
          locus: loser.basis.commemoration_locus, why: loser.basis.why});
        continue;
      }
      let refusal = null;

      if (!ceiling) {
        refusal = { locus: null, why: 'no ceiling in the rubrics source matches this day' };
      } else if (privilegedDisplacesOrdinary && !privileged) {
        refusal = {
          locus: ceilingLocus + ' ' + (ceiling.clause || ''),
          why: 'the privileged commemoration required on this Sunday displaces the ordinary commemoration of the second-class feast'
        };
      } else if (admitted.length >= (ceiling.max || 0)) {
        refusal = { locus: surplus.locus || ceiling.clause, why: surplus.latin
          ? 'beyond the number this day admits, and so omitted (' + surplus.latin + ')'
          : 'beyond the number this day admits, and so omitted' };
      } else if (ceiling.privileged_only && !privileged) {
        refusal = {
          locus: (rubrics.commemoration.ceilings.locus || '') + (ceiling.clause ? ' ' + ceiling.clause : ''),
          why: sung
            ? 'an ordinary commemoration is made only at Lauds, at the conventual Mass and at Low Masses, so a sung Mass that is not conventual drops it'
            : 'this day admits one privileged commemoration only, and this one is ordinary'
        };
      } else if (ceiling.second_class_feasts_only && !(loser.basis.nature === 'feast' && (loser.basis.class || classOfRow(rubrics, loser.row)) === 'II') && !privileged) {
        refusal = {
          locus: (rubrics.commemoration.ceilings.locus || '') + ' ' + (ceiling.clause || ''),
          why: 'a second-class Sunday admits a commemoration of a second-class feast and of nothing else'
        };
      } else if (loser.basis.de_tempore && seasonalTaken) {
        refusal = { locus: 'exclusion c', why: 'a commemoration de Tempore excludes another de Tempore' };
      }

      if (refusal) {
        out.push({ candidate: loser, id: loser.id, disposition: 'omitted', locus: refusal.locus, why: refusal.why });
        continue;
      }

      if (loser.basis.de_tempore) seasonalTaken = true;
      admitted.push(loser);
      out.push({
        candidate: loser,
        id: loser.id,
        disposition: 'commemorated',
        kind: privileged ? 'privileged' : 'ordinary',
        locus: loser.basis.commemoration_locus || (rubrics.commemoration.privileged || {}).locus || null,
        why: loser.privateOnly ? restricted(rubrics, winner, loser).why
          : ((rubrics.commemoration || {}).kinds || {}).admitted_why || (privileged
            ? 'a privileged commemoration, made in every Mass'
            : 'an ordinary commemoration, made at Lauds, at the conventual Mass and at every Low Mass')
      });
    }

    if (privateRosary) {
      remarks.push({locus: rosary.locus, what: rosary.why});
    } else if (withVigil) {
      remarks.push({locus: vigilRule.locus, what: vigilRule.vigil_why});
    } else if (order.gloss && admitted.length > 1) {
      remarks.push({ locus: order.locus, what: order.gloss });
    }
    return {
      losers: out,
      commemorations: admitted,
      // The ceiling that applied, whether or not it refused anything: "how many
      // collects, and why" is the question this page exists to answer, and the
      // answer is this rule even on a day where nothing was turned away.
      ceiling: ceiling && !withVigil && !privateRosary && !(ceiling.max === 0 && admitted.length)
        ? {
            clause: ceiling.clause || null,
            max: ceiling.max,
            privileged_only: Boolean(ceiling.privileged_only),
            what: ceiling.what || null,
            locus: ceilingLocus + (ceiling.clause ? ' ' + ceiling.clause : '')
          }
        : null
    };
  }

  /** RG 33: a second- or third-class vigil is dropped outright, not commemorated. */
  function dropVigil(rubrics, winner, loser) {
    const rule = (rubrics.impediment && rubrics.impediment.vigil_dropped) || null;
    if (!rule || !winner || loser.basis.nature !== 'vigil') return null;
    const loserClass = loser.basis.class || classOfRow(rubrics, loser.row);
    if (loserClass !== 'II' && loserClass !== 'III') return null;
    const winnerClass = winner.basis.class || classOfRow(rubrics, winner.row);
    const beaten = winner.basis.nature === 'sunday' || (winnerClass === 'I' && winner.basis.nature === 'feast');
    if (!beaten) return null;
    return { disposition: 'omitted', locus: rule.locus, why: rule.gloss };
  }

  /* ------------------------------------------------------------------------
   * Decision five, as far as the orations
   * --------------------------------------------------------------------- */

  const ORDINALS = ['Collect', 'Second collect', 'Third collect', 'Fourth collect'];

  /**
   * The prayers the older Missal adds on semidouble and simple days: up to two
   * for the season, fewer by each commemoration, and one for the dead on free
   * Mondays and the first free feria of a month. The Mass that holds the words
   * is only named here.
   */
  function withSeasonalPrayers(input, owner, branch) {
    const rubrics = input.rubrics, isoDate = input.date;
    const rule = (rubrics.orations || {}).seasonal;
    const placed = (rubrics.orations || {}).placed_commemorations;
    if (!rule || !placed || !branch.winner || !((branch.orations || {}).low_mass || []).length) return branch;
    const days = branch.orations.low_mass.map(function (row) {
      return branch.candidates.find(function (one) { return one.id === row.of; }) || {};
    });
    days[0] = branch.winner;
    if (!rule.rites.includes(branch.winner.basis) ||
        days.some(function (one) { return one.basis && !rule.rites.includes(one.basis); })) return branch;
    const among = function (list) {
      return days.some(function (one) { return list.includes(one.basis); });
    };
    const commemorated = days.length - 1;
    const easter = anchor(owner, 'easter');
    const period = rule.periods.find(function (one) {
      return one.dates ? inWindow(monthDay(isoDate), one.dates[0], one.dates[1])
        : one.easter_days ? Boolean(easter) && isoDate >= shift(easter, one.easter_days[0]) && isoDate <= shift(easter, one.easter_days[1])
          : one.seasons.includes(branch.season);
    });
    const units = [];
    if (period && !(days.some(function (one) { return one.nature === 'sunday'; }) && among(rule.octaves))) {
      const special = rule.our_lady_and_all_saints;
      const single = period.prayers.length === 1;
      const ours = !single && (among(special.bases) || days.some(function (one) { return special.masses.includes(one.key); }));
      const own = period.in_octaves_and_vigils && (among(rule.octaves) || among(rule.vigils));
      const list = ours ? special.prayers : own ? period.in_octaves_and_vigils : period.prayers;
      const locus = [rule.locus, ours ? special.locus : period.locus].join('; ');
      list.slice(0, Math.max(0, list.length - commemorated)).forEach(function (id) {
        units.push(Object.assign({kind: 'seasonal prayer', why: rule.why, locus: locus}, rule.prayers[id]));
      });
    }
    const dead = rule.dead;
    if (freeForTheDead(input, branch, dead, rule.vigils)) {
      const last = units.length ? units.length - 1 : 0;
      units.splice(last, 0, {kind: 'seasonal prayer', why: dead.why, locus: dead.locus, source_key: dead.source_key,
        prayer: dead.prayer, of_name: dead.of_name, private_only: dead.note});
    }
    if (!units.length) return branch;
    ['low_mass', 'sung_non_conventual'].forEach(function (form) {
      const series = branch.orations[form];
      if (!series || !series.length) return;
      units.forEach(function (unit) {
        series.push(Object.assign({position: series.length + 1, label: ORDINALS[series.length] || 'Further collect',
          of: null, conclusion: 'a second conclusion'}, unit));
      });
    });
    if (!branch.oration_execution) branch.oration_execution = {
      scope: 'dated-mass-of-office', occasion: 'commemorations-of-the-day',
      principal: branch.orations.low_mass[0].source_key, commemorated: [], slots: placed.slots, locus: placed.locus,
      lessons: placed.multiple_lessons, ...printedPrayers(placed, branch.orations.low_mass[0].source_key)
    };
    return branch;
  }

  /** The names under which a Mass itself prints the prayers of its commemorations. */
  function printedPrayers(placed, mass) {
    const printed = placed.printed && placed.printed.masses[mass];
    return printed ? {printed: printed} : {};
  }

  /** Whether the prayer for the dead is added: see `dead` in the rules. */
  function freeForTheDead(input, branch, dead, vigils) {
    const bare = {};
    const branchOn = function (date) {
      if (date === input.date) return branch;
      if (!bare[date]) {
        const derived = deriveWithSelection({date: date, year: input.year, rubrics: input.rubrics}, null, {bare: true});
        bare[date] = derived.options.find(function (one) { return one.option === branch.option; }) || derived.options[0];
      }
      return bare[date];
    };
    const feria = function (date) {
      const one = branchOn(date);
      return Boolean(one.winner) && dead.offices.includes(one.winner.basis);
    };
    // The first feria after an impeded Sunday takes the Sunday's Mass.
    const free = function (date) {
      if (!feria(date) || branchOn(date).candidates.some(function (one) { return vigils.includes(one.basis); })) return false;
      const sunday = shift(date, -WEEKDAYS.indexOf(weekdayOf(date)));
      if (sunday.slice(0, 4) !== date.slice(0, 4)) return true;
      const office = branchOn(sunday).winner;
      if (office && office.nature === 'sunday') return true;
      for (let day = shift(sunday, 1); day < date; day = shift(day, 1)) if (feria(day)) return true;
      return false;
    };
    const date = input.date;
    if (!feria(date)) return false;
    if (weekdayOf(date) === WEEKDAYS[1] && !dead.monday_not_in.includes(branch.season) && free(date)) return true;
    if (dead.months_without.includes(date.slice(5, 7)) || dead.month_not_in.includes(branch.season) || !free(date)) return false;
    for (let day = date.slice(0, 8) + '01'; day < date; day = shift(day, 1)) {
      if (!dead.month_not_in.includes(branchOn(day).season) && free(day)) return false;
    }
    return true;
  }

  function orationsFrom(rubrics, winner, commemorations, groups) {
    if (!winner) return [];
    const cap = ((rubrics.orations || {}).absolute_cap || {}).value || null;
    const series = [{
      position: 1,
      label: ORDINALS[0],
      of: winner.id,
      source_key: candidateOrationKey(winner),
      of_name: winner.name,
      kind: 'of the Mass',
      why: 'the oration of the Mass being celebrated',
      locus: (rubrics.orations || {}).what_counts ? rubrics.orations.what_counts.locus : null,
      conclusion: 'its own'
    }];
    commemorations.forEach(function (one, index) {
      series.push({
        position: index + 2,
        label: ORDINALS[index + 1] || 'Further collect',
        of: one.id,
        source_key: candidateOrationKey(one),
        of_name: one.name,
        kind: one.basis.commemoration === 'privileged' ? 'privileged commemoration' : 'ordinary commemoration',
        why: one.basis.why,
        locus: one.basis.commemoration_locus || null,
        conclusion: 'a second conclusion',
        ...(one.privateOnly ? {private_only: ((rubrics.commemoration || {}).restricted || {}).private_note} : {})
      });
    });
    (groups || []).forEach(function (group) {
      const unit = series.find(function (one) { return one.of === group.host.id; });
      if (!unit) return;
      unit.members = [group.host, group.companion].map(function (one) {
        return {of: one.id, source_key: candidateOrationKey(one), of_name: one.name};
      });
      unit.group = 'inseparable';
      unit.group_locus = group.locus;
      unit.slots = rubrics.commemoration.inseparable.execution.slots.slice();
      unit.count = 1;
      unit.conclusion = unit.position === 1 ? 'one conclusion shared by both prayers' :
        'a second conclusion shared by both prayers';
    });
    return cap ? series.slice(0, cap) : series;
  }

  /**
   * The choices the rubrics themselves create, as against the ones they leave.
   *
   * THESE ARE NOT THE SAME THING AS `unsettled`, and the page must never render
   * them as though they were. An unsettled day is a question about which Mass
   * occurs that this repository cannot answer. A choice here is the opposite:
   * the book HAS answered, and its answer is that the celebrant may take either.
   * So a choice never clears `settled`, and it never appears as a warning.
   *
   * Nor is it `branch.choice`, which is a tie between two candidates standing at
   * a row the rubrics mark optional. That is a fact about the precedence table.
   * This is a fact about the Mass: one liturgical day, two formularies the book
   * permits for it.
   *
   * Each arm must resolve to a formulary that actually exists, and an entry
   * whose arms do not both resolve is dropped rather than shown half-open — a
   * selector with one option in it is a selector that has lost an option.
   */
  function massChoicesFor(rubrics, winner, candidates, isoDate) {
    if (!winner) return [];
    const weekday = weekdayOf(isoDate);
    const out = [];

    for (const entry of rubrics.mass_choices || []) {
      const when = entry.when || {};
      if (when.weekday && when.weekday !== weekday) continue;
      if (when.season && when.season !== entry.season) continue;
      if (when.winner_basis && when.winner_basis !== winner.basis.id) continue;
      if ((when.except_winners || []).includes(winner.key)) continue;
      if (when.with_candidate &&
          !candidates.some((one) => one.key === when.with_candidate)) continue;

      const own = winner.formulary && winner.formulary.kind === 'own'
        ? winner.formulary.key : null;
      const among = [];
      for (const option of entry.among || []) {
        let key = option.mass || null;
        if (option.takes === 'office_mass') key = own;
        if (option.takes === 'principal_mass') key = candidateFormularyKey(winner);
        if (option.takes === 'occurring_feria') {
          const feria = candidates.find(one => one.source === 'index' && one.basis.nature === 'feria');
          key = feria ? candidateFormularyKey(feria) : null;
        }
        if (!key || among.some(one => one.key === key)) continue;
        among.push({
          id: option.id, label: option.label, key: key,
          locus: option.locus || null, why: option.why || null
        });
      }
      if (among.length < 2) continue;

      out.push({
        id: entry.id,
        what: entry.what || null,
        locus: entry.locus || null,
        latin: entry.latin || null,
        why: entry.why || null,
        // The option ordinarily said, where the rubric states one. Null is not
        // "no preference recorded"; it is the rubric declining to order them,
        // and `openBecause` says so in the source's own words.
        preferred: entry.default || null,
        openBecause: entry.default ? null : (entry.open_because || null),
        among: among
      });
    }
    return out;
  }

  /**
   * Every formulary a reader may ask to see on this date, and its STANDING.
   *
   * A reader may legitimately want to read a Mass that is certainly not said —
   * to see what St Vincent Ferrer's Mass says on an Easter Sunday that displaces
   * it. That is a good thing to allow and a dangerous thing to allow carelessly,
   * because the failure it invites is the worst one this site has: a reference
   * that resolves successfully and wrongly, a reader arriving at a Mass and
   * believing it is today's.
   *
   * So standing is carried explicitly on every entry and is never inferred from
   * position in a list. Five states, and the page must keep them apart:
   *
   *   said         the Mass the rubrics settle for this day
   *   option       a genuine choice the rubrics leave (Our Lady on Saturday)
   *   additional   another Mass of the SAME day at another hour (the Chrism
   *                Mass), which competes for nothing and displaces nothing
   *   commemorated not said, but its collect is said within the day's Mass
   *   displaced    not said at all; the rule that displaces it travels with it
   *   unresolved   the day itself is not settled, so nothing here is "said"
   *
   * `unresolved` is the one that must not be quietly converted into a choice.
   * On a date the rubrics do not resolve, this repository reports that it does
   * not know which Mass occurs; offering the candidates as though the celebrant
   * might pick one would turn an honest refusal into a false permission.
   */
  function candidateLocus(one) {
    return (one.reducedBy && one.reducedBy.override.locus) || one.basis.locus || null;
  }

  function candidateWhy(one) {
    return (one.reducedBy && one.reducedBy.override.why) || one.basis.why;
  }

  function candidateFormularyKey(one) {
    return (one.formulary && one.formulary.key) || one.key || null;
  }

  /** An explicit prayer owner is narrower than a Mass formulary appointment. */
  function candidateOrationKey(one) {
    return one.orationAppointment ? one.orationAppointment.source_key : candidateFormularyKey(one);
  }

  /** Every norm used to authorize a calendar choice, in derivation order. */
  function choiceLocus(candidates) {
    const held = [];
    function add(locus) {
      if (locus && held.indexOf(locus) < 0) held.push(locus);
    }
    for (const one of candidates || []) {
      // An occurrence-only reduction proves why this celebration is optional;
      // the reduced basis separately proves what choices optional status allows.
      if (one.reducedBy) add(one.reducedBy.override.locus);
      add(one.basis && one.basis.locus);
    }
    return held.length ? held.join('; ') : null;
  }

  function readableOn(winner, candidates, losers, choices, settled) {
    const out = [];
    const seen = {};

    function add(row) {
      if (!row.key || seen[row.key]) return;
      seen[row.key] = true;
      out.push(row);
    }

    if (!settled) {
      for (const one of candidates) {
        add({
          id: one.id, key: one.key, label: one.name, state: 'unresolved',
          locus: candidateLocus(one),
          why: 'this date is not settled here, so nothing on it is stated to be the Mass'
        });
      }
      return out;
    }

    if (winner) {
      const held = winner.formulary;
      add({
        id: winner.id,
        key: held && held.key ? held.key : winner.key,
        label: held && held.kind === 'borrowed' ? held.name : winner.name,
        state: 'said',
        locus: candidateLocus(winner),
        why: candidateWhy(winner)
      });
    } else {
      // A rubrically authorized choice is settled precisely because it is not
      // an unresolved collision. Every arm is readable as an option; none is
      // falsely labelled the Mass that must be said.
      const dayChoices = candidates.filter((candidate) => candidate.dayChoice)
        .sort((left, right) => left.dayChoiceOrder - right.dayChoiceOrder);
      for (const one of dayChoices) {
        add({
          id: one.id,
          key: candidateFormularyKey(one),
          label: one.name,
          state: 'option',
          locus: candidateLocus(one),
          why: candidateWhy(one),
          choice: 'calendar-formulary'
        });
      }
    }

    for (const choice of choices || []) {
      for (const option of choice.among || []) {
        add({
          id: choice.id + ':' + option.id, key: option.key, label: option.label,
          state: 'option', locus: option.locus, why: option.why, choice: choice.id
        });
      }
    }

    for (const one of candidates) {
      if (one.basis.nature !== 'additional-mass') continue;
      add({
        id: one.id, key: one.key, label: one.name, state: 'additional',
        locus: one.basis.locus || null, why: one.basis.why
      });
    }

    for (const one of losers) {
      const candidate = one.candidate;
      if (!candidate || !candidateFormularyKey(candidate)) continue;
      add({
        id: one.id,
        key: candidateFormularyKey(candidate),
        label: candidate.name,
        state: one.disposition === 'unresolved' ? 'unresolved' :
          (one.disposition === 'commemorated' || one.disposition === 'attached' ? 'commemorated' : 'displaced'),
        // Its Collect may be taken; the rest of its Mass is not said today.
        ...(one.disposition === 'reduced' ? {collect_only: true} : {}),
        disposition: one.disposition,
        locus: one.locus || null,
        why: one.why
      });
    }
    return out;
  }

  /* ------------------------------------------------------------------------
   * One branch of the derivation
   * --------------------------------------------------------------------- */

  function orationExecution(rubrics) {
    const execution = rubrics.orations && rubrics.orations.execution;
    if (execution === undefined) return null;
    const expected = {
      "scope": "dated-mass-of-office",
      "locus": "RGMR 436-437; 442-443; 480; 505",
      "conclusions": {
        "principal": 1,
        "commemorations": 2
      },
      "multiple_lessons": {
        "locus": "RGMR 442-443",
        "reading_names": [
          "Lesson",
          "First Lesson",
          "Second Lesson",
          "Third Lesson",
          "Fourth Lesson",
          "Fifth Lesson",
          "Epistle"
        ],
        "prayer_names": [
          "Collect",
          "Oratio"
        ],
        "insertion": "after-last-prayer-before-final-reading",
        "commemorated_source": "first-prayer",
        "commemorated_representatives": [
          {
            "mass": "advent-ember-saturday",
            "role": "editorial-source-coordinate",
            "locus": "RGMR 443; 468; 480; 505; RG 115-116",
            "slots": [
              {
                "slot": "Collect",
                "representative": {
                  "form_id": "longer",
                  "source_index": 1,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.advent-ember-saturday-longer-collect"
                },
                "equivalent": {
                  "form_id": "shorter",
                  "source_index": 25,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.advent-ember-saturday-shorter-collect"
                },
                "locus": "advent-ember-saturday longer, printed8/PDF89,unit53; literal Oratio head.; advent-ember-saturday shorter, printed12/PDF93,unit77; literal Oratio head."
              },
              {
                "slot": "Secret",
                "representative": {
                  "form_id": "longer",
                  "source_index": 21,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.advent-ember-saturday-longer-secret"
                },
                "equivalent": {
                  "form_id": "shorter",
                  "source_index": 33,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.advent-ember-saturday-shorter-secret"
                },
                "locus": "advent-ember-saturday longer, printed12/PDF93,unit73; literal Secreta head.; advent-ember-saturday shorter, printed13/PDF94,unit85; literal Secreta head."
              },
              {
                "slot": "Postcommunion",
                "representative": {
                  "form_id": "longer",
                  "source_index": 23,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.advent-ember-saturday-longer-postcommunion"
                },
                "equivalent": {
                  "form_id": "shorter",
                  "source_index": 35,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.advent-ember-saturday-shorter-postcommunion"
                },
                "locus": "advent-ember-saturday longer, printed12/PDF93,unit75; literal Postcommunio head.; advent-ember-saturday shorter, printed13/PDF94,unit87; literal Postcommunio head."
              }
            ]
          },
          {
            "mass": "lent-1-ember-saturday",
            "role": "editorial-source-coordinate",
            "locus": "RGMR 443; 468; 480; 505; RG 115-116",
            "slots": [
              {
                "slot": "Collect",
                "representative": {
                  "form_id": "longer",
                  "source_index": 1,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.lent-1-ember-saturday-longer-collect"
                },
                "equivalent": {
                  "form_id": "shorter",
                  "source_index": 26,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.lent-1-ember-saturday-shorter-collect"
                },
                "locus": "lent-1-ember-saturday longer, printed73/PDF154,unit494; literal Oratio head.; lent-1-ember-saturday shorter, printed77/PDF158,unit519; literal Oratio head."
              },
              {
                "slot": "Secret",
                "representative": {
                  "form_id": "longer",
                  "source_index": 21,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.lent-1-ember-saturday-longer-secret"
                },
                "equivalent": {
                  "form_id": "shorter",
                  "source_index": 34,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.lent-1-ember-saturday-shorter-secret"
                },
                "locus": "lent-1-ember-saturday longer, printed77/PDF158,unit514; literal Secreta head.; lent-1-ember-saturday shorter, printed78/PDF159,unit527; literal Secreta head."
              },
              {
                "slot": "Postcommunion",
                "representative": {
                  "form_id": "longer",
                  "source_index": 23,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.lent-1-ember-saturday-longer-postcommunion"
                },
                "equivalent": {
                  "form_id": "shorter",
                  "source_index": 36,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.lent-1-ember-saturday-shorter-postcommunion"
                },
                "locus": "lent-1-ember-saturday longer, printed77/PDF158,unit516; literal Postcommunio head.; lent-1-ember-saturday shorter, printed79/PDF160,unit529; literal Postcommunio head."
              }
            ]
          },
          {
            "mass": "september-ember-saturday",
            "role": "editorial-source-coordinate",
            "locus": "RGMR 443; 468; 480; 505; RG 115-116",
            "slots": [
              {
                "slot": "Collect",
                "representative": {
                  "form_id": "longer",
                  "source_index": 1,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.september-ember-saturday-longer-collect"
                },
                "equivalent": {
                  "form_id": "shorter",
                  "source_index": 25,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.september-ember-saturday-shorter-collect"
                },
                "locus": "1962 control printed p.404, no.1634; artifact PDF p.485.; 1962 control printed p.408, no.1658; artifact PDF p.489."
              },
              {
                "slot": "Secret",
                "representative": {
                  "form_id": "longer",
                  "source_index": 21,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.september-ember-saturday-longer-secret"
                },
                "equivalent": {
                  "form_id": "shorter",
                  "source_index": 33,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.september-ember-saturday-shorter-secret"
                },
                "locus": "1962 control printed p.407, no.1654; artifact PDF p.488.; 1962 control printed p.410, no.1666; artifact PDF p.491."
              },
              {
                "slot": "Postcommunion",
                "representative": {
                  "form_id": "longer",
                  "source_index": 23,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.september-ember-saturday-longer-postcommunion"
                },
                "equivalent": {
                  "form_id": "shorter",
                  "source_index": 35,
                  "source_id": "passage.triptych.roman-1962-latin-proper-editorial-projection.editorial-projection-2026-10-20.september-ember-saturday-shorter-postcommunion"
                },
                "locus": "1962 control printed p.408, no.1656; artifact PDF p.489.; 1962 control printed p.410, no.1668; artifact PDF p.491."
              }
            ]
          }
        ]
      }
    };
    function canonical(value) {
      if (Array.isArray(value)) return value.map(canonical);
      if (value && typeof value === 'object') return Object.keys(value).sort().reduce(function (out, key) {
        out[key] = canonical(value[key]); return out;
      }, {});
      return value;
    }
    if (rubrics.calendar !== 'roman-1962' || JSON.stringify(canonical(execution)) !== JSON.stringify(canonical(expected))) {
      throw new Error('unsupported source oration execution contract');
    }
    return execution;
  }

  function deriveBranch(rubrics, owner, isoDate, candidates, option, folded, orphanBorrow,
                        calendarRefusals, orationSelection, generalDestinations) {
    // Calendar computation owns whether it has enough evidence to appoint a
    // day at all. An active refusal therefore precedes every occurrence rule:
    // a rubrical override cannot turn a computation-layer "neither is chosen"
    // into a winner by continuing the derivation underneath it.
    const unsettled = (calendarRefusals || []).map((row) => Object.assign({}, row));
    const remarks = [];
    const season = seasonOf(owner, isoDate, option);
    const absent = absencesOn(rubrics, isoDate);

    // A territorial branch may share the objects that came from the year file
    // with another branch. Occurrence-only reductions must not leak from one
    // branch to another, so ranking works on branch-local shallow copies.
    const effectiveCandidates = candidates.map((one) => Object.assign({}, one))
      .concat(dateObservanceCandidates(rubrics, owner, isoDate));
    // Conditional limits live in the rubrics source beside the proposition the
    // repository has not established. They are evaluated before ranking: a
    // known limitation cannot be replaced by whichever row comparison the
    // incomplete model happens to make.
    if (!unsettled.length) {
      unsettled.push.apply(unsettled, sourceUnsettledOn(rubrics, effectiveCandidates));
    }
    let ranked = unsettled.length
      ? { winner: null, contest: [], defeated: [], aside: [] }
      : rank(rubrics, effectiveCandidates, unsettled, owner, isoDate);
    if (!unsettled.length && ranked.winner) {
      const winnerScoped = sourceUnsettledOn(
        rubrics, effectiveCandidates, ranked.winner, true
      ).filter(function (limit) {
        return !(orationSelection && ranked.winner.key === orationSelection.mass &&
          limit.scope === orationSelection.resolves_scope);
      });
      if (winnerScoped.length) {
        unsettled.push.apply(unsettled, winnerScoped);
        // The provisional rank existed only to test the source condition. Once
        // that condition holds, none of its winner/disposition/oration claims
        // is public: the source has said this branch cannot be completed.
        ranked = { winner: null, contest: [], defeated: [], aside: [] };
      }
    }
    (ranked.choice || []).forEach(function (one, index) {
      one.dayChoice = true;
      one.dayChoiceOrder = index;
    });
    // A formulary with no day to be the Mass of. The year file appoints one
    // here under RGMR 299 and no rule in this source constitutes the day it
    // would be said on, so the Mass is named and the day is not claimed —
    // handing the day to the borrowed formulary is what this file now refuses.
    if (!ranked.winner && orphanBorrow) {
      unsettled.push({
        what: orphanBorrow.name,
        why:
          'this date borrows a formulary under RGMR 299, and no rule in this source ' +
          'constitutes the liturgical day it would be the Mass of. A borrowed ' +
          'formulary is a Mass, never a day, so nothing here names the day.'
      });
    }
    // A date can carry entries and still constitute no day: a commemoration the
    // calendar inscribes occupies no row, and three formularies this calendar
    // index is known to be missing leave some Sundays with nothing at all. That
    // must be said, not rendered as an empty argument.
    if (!ranked.winner && !ranked.choice && !unsettled.length) {
      unsettled.push({
        what: isoDate,
        why: effectiveCandidates.length
          ? 'nothing on this date competes for the day: what the index carries here ' +
            'occupies no row of the table, and no rule in this source constitutes a ' +
            'day for it. The calendar index, not the rubrics, is what is missing.'
          : 'this calendar index carries no mass for this date, and no rule in this ' +
            'source constitutes a day for it.'
      });
    }
    let winner = ranked.winner;
    const losers = (ranked.contest || []).filter((one) => one !== winner)
      .concat(ranked.aside || [], litanyCommemoration(rubrics, winner, effectiveCandidates));

    const pairs = inseparablePairs(rubrics);
    let low = winner ? disposeWithInseparable(rubrics, winner, losers, owner, isoDate, false, remarks, pairs,
                                              option, generalDestinations)
                       : { losers: [], commemorations: [] };
    const commemorates = !(rubrics.commemoration && rubrics.commemoration.exists === false);
    let sung = winner && commemorates
      ? disposeWithInseparable(rubrics, winner, losers, owner, isoDate, true, [], pairs,
                               option, generalDestinations)
      : null;

    const inseparableRefusals = inseparableUnsettledOn(rubrics, winner, low, sung)
      .concat(low.unsettled || [], sung && sung.unsettled || [])
      .filter(function (one, index, all) {
        return all.findIndex(function (other) { return other.locus === one.locus; }) === index;
      });
    if (inseparableRefusals.length) {
      unsettled.push.apply(unsettled, inseparableRefusals);
      // These were provisional admission results, used only to detect whether
      // the unimplemented group matters. Reuse the existing refusal result:
      // no public winner, omission or conclusion claim survives underneath it.
      ranked = { winner: null, contest: [], defeated: [], aside: [] };
      winner = null;
      low = { losers: [], commemorations: [], ceiling: null };
      sung = null;
      remarks.length = 0;
    }

    const conditions = effectiveCandidates
      .filter((one) => one.certain === false && one.caveat)
      .map((one) => ({
        id: one.impliedBy ? one.impliedBy.id : one.id,
        what: one.name,
        unless: one.caveat
      }));

    const orations = commemorates
      ? {
          low_mass: orationsFrom(rubrics, winner, low.commemorations, low.groups),
          sung_non_conventual: orationsFrom(rubrics, winner, sung ? sung.commemorations : [], sung && sung.groups)
        }
      : { all: orationsFrom(rubrics, winner, []) };
    if (orationSelection && orations.all && winner && winner.key === orationSelection.mass) {
      orations.all.forEach(function (row) {
        row.source_key = orationSelection.owner;
        row.of_name = orationSelection.label;
        row.why = 'orations explicitly selected under ' + orationSelection.locus;
        row.locus = orationSelection.locus;
      });
    }
    const commemoratedSunday = low.commemorations.find(function (one) { return one.properCommemoration; });
    const vigilRule = commemoratedSunday && commemoratedSunday.properCommemoration;
    const rosaryRule = (rubrics.commemoration || {}).rosary_private_mass;
    const rosaryOffice = rosaryRule && winner && winner.source === 'index' &&
      winner.key === rosaryRule.principal && monthDay(isoDate) === rosaryRule.month_day;
    const placed = winner && (rubrics.orations || {}).placed_commemorations;
    const ceilings = commemorates
      ? { low_mass: low.ceiling, sung_non_conventual: sung ? sung.ceiling : null }
      : null;

    // The postconciliar rite adds nothing to its one collect, but on a
    // privileged weekday a memorial may supply it. That is a substitution and
    // must never be rendered as a second oration.
    const collects = commemorates || !orations.all.length ? [] :
      low.losers.filter((one) => one.disposition === 'reduced' && collectOnly(rubrics, winner, one.candidate));
    if (collects.length) {
      const rule = rubrics.commemoration.surviving_qualification;
      orations.all[0].alternatives = collects.map((one) => ({
        of: one.id, source_key: candidateFormularyKey(one.candidate), of_name: one.candidate.name,
        locus: rule.locus, what: rule.what
      }));
    }

    const overOfThePeople = (rubrics.orations || {}).prayer_over_the_people || null;
    const extras = [];
    if (
      overOfThePeople && winner &&
      (overOfThePeople.applies_when_winner_basis || []).indexOf(winner.basis.id) >= 0
    ) {
      extras.push({
        slot: 'Prayer over the people',
        locus: overOfThePeople.locus,
        what: overOfThePeople.what
      });
    }

    const choices = massChoicesFor(rubrics, winner, effectiveCandidates, isoDate);
    const settled =
      unsettled.length === 0 &&
      conditions.length === 0 &&
      !absent.some((one) => one.blocks_result) &&
      (Boolean(winner) || Boolean(ranked.choice));

    return {
      option: option,
      season: season,
      week: weekOf(owner, isoDate, option),
      candidates: effectiveCandidates.map(function (one) {
        return {
          id: one.id,
          key: one.key,
          name: one.name,
          source: one.source,
          row: one.row,
          rowLabel: one.row != null ? (rowLabel(rubrics, one.row) || {}).label || null : null,
          class: one.basis.class || classOfRow(rubrics, one.row),
          ...(one.basis.grade ? {grade: one.basis.grade} : {}),
          nature: one.basis.nature,
          basis: one.basis.id,
          basisLabel: one.basis.label || null,
          why: candidateWhy(one),
          locus: candidateLocus(one),
          competes: competes(one),
          certain: one.certain !== false,
          caveat: one.caveat || null,
          note: one.note || null,
          rule: one.rule,
          territorial: one.territorial,
          arrivedFrom: one.arrivedFrom || null,
          seat: one.seat ? { locus: one.seat.locus, destination: one.seat.destination, latin: one.seat.latin } : null,
          office: one.office
            ? {
                locus: one.office.locus,
                latin: one.office.latin || null,
                why: one.office.why,
                underlying: one.office.underlying.why
              }
            : null,
          formulary: one.formulary || null,
          alsoInscribedAs: one.alsoInscribedAs || []
        };
      }),
      folded: folded,
      winner: winner
        ? {
            id: winner.id,
            key: winner.key,
            name: winner.name,
            row: winner.row,
            rowLabel: (rowLabel(rubrics, winner.row) || {}).label || null,
            class: winner.basis.class || classOfRow(rubrics, winner.row),
            ...(winner.basis.grade ? {grade: winner.basis.grade} : {}),
            nature: winner.basis.nature,
            basis: winner.basis.id,
            basisLabel: winner.basis.label || null,
            // Standing highest is not the same as being kept. An optional
            // memorial outranks the weekday it is joined to and is still
            // optional, and a page that says it "takes the day" has quietly
            // turned a permission into an obligation.
            optional: Boolean(winner.basis.optional),
            source: winner.source,
            why: candidateWhy(winner),
            locus: candidateLocus(winner),
            // The Mass said on this day. `kind: 'own'` is a day with a
            // formulary of its own — the Office of Our Lady on Saturday, which
            // RGMR 270 joins to its Office; `kind: 'borrowed'` is RGMR 299's
            // Mass of the preceding Sunday. The day is the winner; this is only
            // the Mass said on it.
            formulary: winner.formulary || null
          }
        : null,
      winnerRule: {
        locus: (rubrics.precedence || {}).locus || null,
        latin: (rubrics.precedence || {}).latin || null,
        what: 'precedence among liturgical days is governed by this table and by nothing else'
      },
      choiceRequired: Boolean(ranked.choice),
      choice: ranked.choice
        ? {
            id: 'calendar-formulary',
            required: true,
            among: ranked.choice.map((one) => {
              const key = candidateFormularyKey(one);
              return { id: key, key: key, candidateId: one.id, name: one.name,
                ...(one.basis.constitutes_the_day ? {underlying: true} : {}) };
            }),
            locus: choiceLocus(ranked.choice),
            what: 'one optional memorial may be kept, or all may be omitted in favor of the underlying day'
          }
        : null,
      losers: low.losers.map(function (one) {
        return {
          id: one.id,
          name: one.candidate.name,
          row: one.candidate.row,
          disposition: one.disposition,
          kind: one.kind || null,
          locus: one.locus,
          why: one.why,
          latin: one.latin || null,
          destination: one.destination || null,
          destinationNotComputed: one.destinationNotComputed || null,
          defeatedBy: one.candidate.defeatedBy
            ? { locus: one.candidate.defeatedBy.override.locus, why: one.candidate.defeatedBy.override.why }
            : null
        };
      }),
      sungDiffers: Boolean(
        sung && low.commemorations.length !== sung.commemorations.length
      ),
      orations: orations,
      ...(orationSelection ? {orationSelection: orationSelection} : {}),
      ...(orationExecution(rubrics) ? {oration_execution: {
        ...rubrics.orations.execution,
        slots: [{slot: 'Collect', locus: rubrics.orations.what_counts.locus}]
          .concat(rubrics.orations.tracked_by || [])
      }} : vigilRule ? {oration_execution: {
        scope: 'dated-mass-of-office', occasion: 'nativity-vigil-on-sunday', principal: vigilRule.principal,
        commemorated: vigilRule.commemorated, slots: vigilRule.slots, locus: vigilRule.prayer_locus
      }} : rosaryOffice ? {oration_execution: {
        scope: 'dated-mass-of-office', occasion: 'private-mass-of-the-rosary', principal: rosaryRule.principal,
        commemorated: rosaryRule.ordered, slots: ['Collect', 'Secret', 'Postcommunion'], locus: rosaryRule.locus
      }} : placed && low.commemorations.length ? {oration_execution: {
        scope: 'dated-mass-of-office', occasion: 'commemorations-of-the-day', principal: candidateOrationKey(winner),
        commemorated: low.commemorations.map(candidateOrationKey), slots: placed.slots, locus: placed.locus,
        lessons: placed.multiple_lessons, ...printedPrayers(placed, candidateOrationKey(winner))
      }} : collects.length ? {oration_execution: {
        scope: 'dated-mass-of-office', occasion: 'collect-of-a-memorial', principal: candidateOrationKey(winner),
        slots: ['Collect'], locus: rubrics.commemoration.surviving_qualification.locus
      }} : {}),
      ceilings: ceilings,
      extras: extras,
      remarks: remarks,
      // Deliberately absent from `settled`: a choice the rubrics create is an
      // answer, not a gap.
      massChoices: choices,
      // Every formulary a reader may ask to see, each carrying its standing.
      // Also absent from `settled`: being able to READ a displaced Mass says
      // nothing about which Mass is said.
      readable: readableOn(winner, effectiveCandidates, low.losers, choices, settled),
      conditions: conditions,
      absent: absent,
      unsettled: unsettled,
      settled: settled
    };
  }

  /* ------------------------------------------------------------------------
   * The entry point
   * --------------------------------------------------------------------- */

  function deriveWithSelection(input, selection, internalOpts) {
    const year = input.year;
    const rubrics = input.rubrics;
    const isoDate = input.date;
    const skipVigil = Boolean(internalOpts && internalOpts.skipVigilLookahead);

    if (!year || !rubrics) throw new Error('derive needs both a year file and a rubrics file');
    if (!/^\d{4}-\d{2}-\d{2}$/.test(isoDate || '')) throw new Error('derive needs a YYYY-MM-DD date');

    const owner = liturgicalYearFor(year, isoDate);
    const calendarRefusals = unresolvedOn(owner, isoDate);
    const blockingRefusals = blockingRefusalsOn(owner, isoDate);
    const season = seasonOf(owner, isoDate);
    const held = indexCandidates(year, rubrics, isoDate);
    const named = namedArrivals(year, rubrics, owner, isoDate);
    const general = computeGeneralTransfers(year, rubrics, isoDate);
    const arrived = named.concat(
      general.arrivals.filter(function (one) {
        return !named.some((n) => n.key === one.key && n.territorial === one.territorial);
      })
    );
    const inscribed = held.candidates.concat(arrived);
    const effectiveInscribed = skipVigil
      ? inscribed
      : applyVigilLookahead(year, rubrics, isoDate, inscribed, null);
    // Decided against the inscribed candidates alone. The implied day this
    // borrowing exists to serve must not be what suppresses it.
    const borrowed = borrowedFormularies(year, rubrics, isoDate, effectiveInscribed);

    // The implied day is computed per branch, not once. Under the branch where
    // the Ascension has moved to the Sunday it is absent from its Thursday, and
    // that Thursday is then an ordinary weekday that has to be constituted —
    // computing the implied day before the split would have suppressed it.
  function branchOf(option) {
      const keep = (one) => option === null || !one.territorial || one.territorial === option;
      const baseSet = option === null
        ? effectiveInscribed.filter(keep)
        : (skipVigil
            ? inscribed.filter(keep)
            : applyVigilLookahead(year, rubrics, isoDate, inscribed.filter(keep), option));
      const set = baseSet;
      const takes = borrowed.filter(keep);
      const implied = impliedCandidate(rubrics, owner, isoDate, seasonOf(owner, isoDate, option), set);
      if (implied) {
        // RGMR 270: the Mass agrees with the Office of the day. A day with a
        // Mass of its own — the Office of Our Lady on Saturday — takes that
        // one; every other implied day keeps its row and borrows a formulary.
        // The 1920 book takes a commemorated feria's prayers from the same Mass
        // ("similiter sumuntur Orationes de Dominica", Bonn PDF 108).
        const ferial = rubrics.calendar === 'roman-1962' ||
          (rubrics.calendar === 'roman-pre-1955' && implied.basis.commemoration !== 'none')
          ? indexedFerialFormularies(year, rubrics, isoDate).filter(keep) : takes;
        if (ferial.length > 1) {
          throw new Error('an implied day has more than one source-appointed ferial formulary');
        }
        implied.formulary = implied.ownMass
          ? Object.assign({ kind: 'own' }, implied.ownMass)
          : (ferial.length ? Object.assign({ kind: 'borrowed' }, ferial[0]) : null);
        set.unshift(implied);
      }
      return deriveBranch(rubrics, owner, isoDate, set, option, held.folded,
                          implied ? null : (takes[0] || null), blockingRefusals,
                          selection && selection.territory === option ? selection : null,
                          general.destinations);
    }

    // The borrowed rows carry territorial tags of their own — on the ferias
    // after the Ascension the tag is only ever on the borrowing — so they are
    // read for the branch split even though they are no longer candidates.
    const options = optionsToDerive(year, inscribed.concat(borrowed));
    const seasonal = function (branch) {
      return internalOpts && internalOpts.bare || skipVigil ? branch : withSeasonalPrayers(input, owner, branch);
    };
    const branches = (options.length ? options.map(branchOf) : [branchOf(null)]).map(seasonal);
    const epiphanyDates = januaryEpiphanyDates(year, isoDate);

    return {
      date: isoDate,
      weekday: weekdayOf(isoDate),
      ...(epiphanyDates ? {epiphanyDates: epiphanyDates} : {}),
      calendar: rubrics.calendar,
      edition: rubrics.edition,
      advisory: rubrics.advisory,
      sourceAdvisory: rubrics.source_advisory || null,
      dayAdvisory: year.advisory || null,
      season: season,
      week: weekOf(owner, isoDate),
      liturgicalYear: owner
        ? {
            label: owner.label,
            begins: owner.begins,
            ends: owner.ends,
            lectionary: owner.lectionary || null,
            unresolved: calendarRefusals,
            // The year file's own movable anchors, passed through unchanged so
            // the Ordinary seating can evaluate a dated span the book states
            // (a proper Communicantes "a vigilia Pentecostes usque ad sequens
            // sabbatum") without a second calendar derivation.
            anchors: owner.anchors || null
          }
        : null,
      territorial: year.territorial || null,
      options: branches
    };
  }

  function derive(input) {
    return deriveWithSelection(input, null);
  }

  function januaryEpiphanyDates(year, date) {
    const territories = year.territorial && year.territorial.epiphany;
    if (year.calendar !== 'postconciliar' || date.slice(5, 7) !== '01' || !territories) return null;
    const dates = {};
    for (const territory of territories.options) {
      const placements = Object.keys(year.days || {}).filter(function (key) {
        return key.slice(0, 7) === date.slice(0, 7) && year.days[key].some(function (row) {
          return row.key === 'epiphany' && (!row.territorial || row.territorial === territory);
        });
      });
      if (placements.length !== 1) return null;
      dates[territory] = placements[0];
    }
    return Object.keys(dates).length ? dates : null;
  }

  function januaryWeekdayPrayers(input) {
    const {mass, derived, branch} = input;
    const source = mass && mass.january_prayer_sources;
    if (!source || !derived || derived.calendar !== 'postconciliar' || !derived.epiphanyDates || !branch) return null;
    const dates = branch.option ? [derived.epiphanyDates[branch.option]] : Object.values(derived.epiphanyDates);
    if (!dates.length || dates.some(date => !date || date === derived.date)) return null;
    const phases = new Set(dates.map(date => derived.date < date ? 'before-epiphany' : 'after-epiphany'));
    if (phases.size !== 1) return null;
    const phase = phases.values().next().value;
    const weekday = ['sunday','monday','tuesday','wednesday','thursday','friday','saturday'].indexOf(derived.weekday);
    return januaryPrayerSelection(source, weekday, phase);
  }

  function januaryPrayerSelection(source, weekday, phase) {
    if (!source || !['before-epiphany', 'after-epiphany'].includes(phase)) return null;
    const row = source.weekdays.find(one => one.weekday === weekday);
    if (!row) return null;
    const english = row.english_prayer_sources && row.english_prayer_sources[phase];
    return Object.assign({}, row, english ? {english_prayer_url: english.url, english_prayer_locus: english.locus,
      english_prayer_roles: english.prayer_roles, english_prayer_source_id: english.source_id,
      english_prayer_rights_status: english.rights_status} : {}, {
      phase: phase, rule_locus: source.rule_locus, rule_url: source.rule_url,
      prayers: row.prayers.filter(prayer => prayer.phase === phase || prayer.phase === 'either')});
  }

  function seatJanuaryPrayers(events, selection) {
    if (!selection) return events;
    const seats = {'Collect': 'ritus-initiales/collecta', 'Prayer over the Offerings': 'praeparatio-donorum/super-oblata',
      'Prayer after Communion': 'ritus-communionis/post-communionem'};
    const source = Object.assign({}, selection);
    delete source.prayers;
    const additions = selection.prayers.map(function (prayer) {
      const slot = seats[prayer.role].split('/').pop();
      return {id: ['january-prayer', 'postconciliar', selection.weekday, selection.phase, slot].join('/'),
        kind: 'january-prayer', editionSlotLabel: prayer.role, prayer: prayer, januarySource: source};
    });
    if (events.some(event => event.kind === 'ordinary-element')) {
      const anchors = new Map(additions.map(event => ['ordinary-element/' + seats[event.editionSlotLabel], event]));
      const rows = events.flatMap(event => anchors.has(event.id) ? [event, anchors.get(event.id)] : [event]);
      if (rows.length !== events.length + additions.length) throw new Error('January prayers have no matching Ordinary seat');
      return rows;
    }
    const rows = events.slice();
    const firstReading = rows.findIndex(event => event.editionSlotLabel === 'First Reading');
    if (firstReading < 0) throw new Error('January prayer source has no corresponding weekday lectionary');
    rows.splice(firstReading, 0, additions[0]);
    const communion = rows.findIndex(event => event.editionSlotLabel === 'Communion Antiphon');
    rows.splice(communion < 0 ? rows.length : communion, 0, additions[1]);
    rows.push(additions[2]);
    return rows;
  }

  function weekdayOrationScope(rubrics) {
    const rules = (rubrics.implied || []).filter(function (row) {
      return row.appointed_mass && row.appointed_mass.oration_scope &&
        row.appointed_mass.oration_scope.selection;
    });
    if (!rules.length) return null;
    if (rules.length !== 1) throw new Error('ambiguous weekday oration selection rules');
    return rules[0].appointed_mass.oration_scope;
  }

  function weekdayOrationOwners(scope, rubrics, structure) {
    const rule = scope.selection;
    const owner = new RegExp(rule.owner_key_matches);
    return (structure.masses || []).filter(function (mass) {
      const classified = (rubrics.keys || {})[mass.key];
      const basis = classified && basisOf(rubrics, classified.basis);
      const supplementary = (rule.weekday_formularies || []).includes(mass.key) &&
        mass.kind === 'weekday-orations' && !classified;
      if (!owner.test(mass.key) || (!supplementary && (!basis || basis.id !== rule.owner_basis)) ||
          mass.season !== rule.season || (mass.forms || []).length) return false;
      // calendar-rubrics checks the exact slot count for every held key matching
      // the owner rule before publishing it. A verified thin index can therefore
      // list those owners before reading their bodies. The chosen body is checked
      // below on selection, as it is for a complete structure.
      if (!Array.isArray(mass.propers)) return structure.reader_index === true &&
        mass.payload === 'structure/propers/mass/' + structure.calendar + '/' + mass.key + '.json';
      return scope.slots.every(function (slot) {
        return mass.propers.filter(function (proper) { return proper.name === slot; }).length === 1;
      });
    }).map(function (mass) { return {id: mass.key, label: mass.name}; })
      .sort(function (left, right) { return left.id.localeCompare(right.id, 'en', {numeric: true}); });
  }

  function memorialFeriaPrayerSources(input) {
    const {mass, branch, rubrics, structure} = input;
    if (!branch || !mass || !mass.memorial_prayer_sources || !mass.memorial_prayer_sources.current_feria ||
        !rubrics || !structure || structure.calendar !== 'postconciliar' || rubrics.calendar !== structure.calendar) return null;
    const weekdays = (branch.candidates || []).filter(function (candidate) {
      return candidate.certain && candidate.nature === 'weekday' &&
        (branch.readable || []).some(function (row) { return row.key === candidate.key; });
    });
    if (weekdays.length !== 1) return null;
    const feria = structure.masses.find(function (one) { return one.key === weekdays[0].key && one.kind === 'seasonal'; });
    if (!feria) return null;
    const scope = weekdayOrationScope(rubrics);
    const applicable = scope && branch.season === scope.selection.season &&
      new RegExp(scope.selection.weekday_key_matches).test(feria.key);
    return {mass: feria.key, options: applicable ? weekdayOrationOwners(scope, rubrics, structure) : [],
      locus: applicable ? scope.locus : null};
  }

  // Permissions remain source-owned. The reader supplies an explicit choice;
  // neither calendar proximity nor the order of held formularies selects one.
  function weekdayOrationChoices(input) {
    const derived = input.derived;
    const rubrics = input.rubrics;
    const structure = input.structure;
    if (!derived || !rubrics || !structure || derived.calendar !== rubrics.calendar ||
        structure.calendar !== rubrics.calendar) return null;
    const scope = weekdayOrationScope(rubrics);
    if (!scope) return null;
    const rule = scope.selection;
    const branches = derived.options || [];
    const territory = input.territory || null;
    const branch = territory ? branches.find(function (row) { return row.option === territory; }) :
      (branches.length === 1 ? branches[0] : null);
    if (!branch || derived.season !== rule.season || branch.season !== rule.season) return null;
    const selected = input.mass || (branch.orationSelection || {}).mass;
    const readable = branch.readable || [];
    const weekday = new RegExp(rule.weekday_key_matches);
    let target = selected ? readable.find(function (row) {
      return row.key === selected && (row.state === 'option' || row.state === 'said' || row.state === 'unresolved');
    }) : readable.find(function (row) { return row.state === 'said'; });
    if (!target && !selected && readable.length === 1 && readable[0].state === 'unresolved') target = readable[0];
    if (!target || !weekday.test(target.key)) return null;
    if ((branch.unsettled || []).some(function (row) { return row.scope !== rule.resolves_scope; }) ||
        (branch.conditions || []).length || (branch.absent || []).some(function (row) { return row.blocks_result; })) return null;
    const options = weekdayOrationOwners(scope, rubrics, structure);
    return {id: rule.id, mass: target.key, slots: scope.slots.slice(), locus: scope.locus,
      evidence: scope.evidence, options: options, unavailable: rule.unavailable,
      complete: rule.complete, territory: branch.option, resolves_scope: rule.resolves_scope};
  }

  function selectWeekdayOrations(input) {
    const choices = weekdayOrationChoices(input);
    const owner = choices && choices.options.find(function (row) { return row.id === input.owner; });
    if (!owner || !input.structure.masses.some(function (mass) {
      return mass.key === owner.id && Array.isArray(mass.propers);
    })) throw new Error('the requested weekday oration source is not available for this selection');
    if (!input.year) throw new Error('selectWeekdayOrations needs the original calendar year');
    const selection = {id: choices.id, mass: choices.mass, owner: owner.id, label: owner.label,
      slots: choices.slots, locus: choices.locus, evidence: choices.evidence,
      complete: choices.complete, unavailable: choices.unavailable,
      territory: choices.territory, resolves_scope: choices.resolves_scope};
    const derived = deriveWithSelection({date: input.derived.date, rubrics: input.rubrics, year: input.year}, selection);
    const branch = derived.options.find(function (row) { return row.option === choices.territory; });
    if (!branch || !branch.settled || !(branch.readable || []).some(function (row) {
      return row.key === selection.mass && (row.state === 'said' || row.state === 'option');
    })) throw new Error('the selected orations do not resolve this calendar branch');
    return {derived: derived, selection: selection};
  }

  // An annual Dedication has one conditional Secret. Its location is a fact
  // supplied for this celebration, never a calendar default or prayer preference.
  function dedicationAnniversaryChoices(input) {
    const derived = input.derived, rubrics = input.rubrics, structure = input.structure;
    if (!derived || !rubrics || !structure || rubrics.calendar !== 'roman-1962' ||
        derived.calendar !== rubrics.calendar || structure.calendar !== rubrics.calendar) return null;
    const rule = rubrics.dedication_anniversary_context;
    if (!rule) return null;
    if (rule.scope !== 'annual-feast' || rule.fact !== 'celebration-location-relative-to-dedicated-church' ||
        rule.unknown !== 'unresolved' || Object.prototype.hasOwnProperty.call(rule, 'default') ||
        !Array.isArray(rule.keys) || !rule.target || !rule.required_selection || !rule.conditions) {
      throw new Error('unsupported Dedication location source rule');
    }
    const branches = derived.options || [], territory = input.territory || null;
    const branch = territory ? branches.find(function (row) { return row.option === territory; }) :
      (branches.length === 1 ? branches[0] : null);
    if (!branch || !branch.settled || (branch.unsettled || []).length ||
        (branch.conditions || []).length || (branch.absent || []).some(function (row) { return row.blocks_result; })) return null;
    const readable = branch.readable || [];
    const candidates = input.mass ? readable.filter(function (row) {
      return row.key === input.mass && (row.state === 'said' || row.state === 'option');
    }) : readable.filter(function (row) { return row.state === 'said'; });
    if ((!input.mass && branch.choiceRequired) || candidates.length !== 1 ||
        !rule.keys.includes(candidates[0].key) || (input.formId || 'main') !== rule.form_id) return null;
    const mass = (structure.masses || []).find(function (row) { return row.key === candidates[0].key; });
    const common = (structure.masses || []).find(function (row) { return row.key === rule.target.mass; });
    const reference = mass && mass.takes_from, selections = reference && reference.common_sets;
    const definitions = common && common.common_sets;
    if (!mass || !common || (mass.forms || []).length || (common.forms || []).length ||
        !reference || reference.mass !== common.key || !selections || !definitions) {
      throw new Error('Dedication location requires its exact annual Common reference');
    }
    const fixed = selections[rule.required_selection.group], unresolved = selections[rule.target.group];
    const group = definitions[rule.target.group];
    if (!fixed || fixed.state !== 'selected' || fixed.option !== rule.required_selection.option ||
        !unresolved || unresolved.state !== 'unresolved' || !Array.isArray(unresolved.candidates) ||
        !group || !group.options || Object.keys(selections).length !== Object.keys(definitions).length) {
      throw new Error('Dedication location cannot replace another Common disposition');
    }
    const options = Object.keys(rule.conditions).map(function (relation) {
      const condition = rule.conditions[relation], members = condition && group.options[condition.option];
      const sourceRows = (common.propers || []).filter(function (proper) { return proper.name === condition.proper; });
      if (!condition || !Array.isArray(members) || members.length !== 1 || members[0] !== condition.proper ||
          sourceRows.length !== 1 || !unresolved.candidates.includes(condition.option) ||
          typeof condition.label !== 'string' || !condition.label) {
        throw new Error('Dedication location condition has no exact available Common member');
      }
      return {id: relation, option: condition.option, proper: condition.proper, label: condition.label};
    });
    if (options.length !== 2 || unresolved.candidates.length !== options.length ||
        new Set(options.map(function (row) { return row.option; })).size !== options.length) {
      throw new Error('Dedication location conditions do not cover exactly the unresolved candidates');
    }
    return {id: rule.id, calendar: rubrics.calendar, mass: mass.key, formId: rule.form_id,
      civilDate: derived.date, territory: branch.option, target: Object.assign({}, rule.target),
      options: options, locus: rule.locus, why: rule.why};
  }

  function selectDedicationAnniversary(input) {
    const choices = dedicationAnniversaryChoices(input), attestation = input.attestation;
    const fields = ['calendar', 'civilDate', 'formId', 'mass', 'relation', 'schema', 'territory'];
    if (!choices || !attestation || typeof attestation !== 'object' || Array.isArray(attestation) ||
        JSON.stringify(Object.keys(attestation).sort()) !== JSON.stringify(fields) ||
        attestation.schema !== 'triptych-dedication-location/v1' ||
        ['calendar', 'civilDate', 'formId', 'mass', 'territory'].some(function (field) {
          return attestation[field] !== choices[field];
        })) throw new Error('Dedication location needs an explicit attestation for this date, Mass, form and branch');
    const condition = choices.options.find(function (row) { return row.id === attestation.relation; });
    if (!condition) throw new Error('the stated location is not a source-defined Dedication condition');
    const selection = {id: choices.id, calendar: choices.calendar, mass: choices.mass, formId: choices.formId,
      civilDate: choices.civilDate, territory: choices.territory, relation: condition.id,
      target: choices.target, option: condition.option, proper: condition.proper, label: condition.label,
      locus: choices.locus, why: choices.why, attestation: Object.assign({}, attestation)};
    const derived = Object.assign({}, input.derived, {options: input.derived.options.map(function (branch) {
      return branch.option === choices.territory ? Object.assign({}, branch, {dedicationSelection: selection}) : branch;
    })});
    return {derived: derived, selection: selection};
  }

  function projectDedicationAnniversary(input) {
    const mass = input.mass, rows = input.properRows, selection = input.selection;
    if (!selection) return {mass: mass, rows: rows};
    const admitted = selectDedicationAnniversary(Object.assign({}, input, {
      mass: mass.key, formId: selection.formId, territory: selection.territory,
      attestation: selection.attestation
    })).selection;
    function same(left, right) {
      if (left === right) return true;
      if (!left || !right || typeof left !== 'object' || typeof right !== 'object') return false;
      if (Array.isArray(left) !== Array.isArray(right)) return false;
      const keys = Object.keys(left).sort(), other = Object.keys(right).sort();
      return JSON.stringify(keys) === JSON.stringify(other) && keys.every(function (key) { return same(left[key], right[key]); });
    }
    if (!same(selection, admitted)) throw new Error('Dedication projection does not match the admitted location');
    const common = input.structure.masses.find(function (row) { return row.key === selection.target.mass; });
    const reference = JSON.parse(JSON.stringify(mass.takes_from));
    reference.common_sets[selection.target.group] = {state: 'selected', option: selection.option};
    const grouped = new Set(), included = new Set();
    Object.keys(common.common_sets).forEach(function (group) {
      const options = common.common_sets[group].options, disposition = reference.common_sets[group];
      Object.values(options).forEach(function (members) { members.forEach(function (name) { grouped.add(name); }); });
      if (!disposition || disposition.state !== 'selected' || !Array.isArray(options[disposition.option])) {
        throw new Error('Dedication projection retains an unresolved Common group');
      }
      options[disposition.option].forEach(function (name) { included.add(name); });
    });
    const appointed = common.propers.map(function (proper, index) { return {proper: proper, index: index}; })
      .filter(function (row) { return !grouped.has(row.proper.name) || included.has(row.proper.name); });
    const existing = appointed.filter(function (row) { return row.proper.name !== selection.proper; });
    // The Mass has the prayer with the words of the place in brackets. The one
    // for the stated place takes its seat.
    const place = Object.values(common.common_sets[selection.target.group].options).flat();
    const held = Array.isArray(rows) ? rows.filter(function (row) { return !place.includes(row.proper.name); }) : [];
    if (held.length !== existing.length || rows.length !== mass.propers.length ||
        rows.some(function (row) {
          return !Number.isInteger(row.sourceIndex) || row.sourceIndex < 0 ||
            !same(row.proper, mass.propers[row.sourceIndex]);
        }) || held.some(function (row, index) {
          return row.proper.name !== existing[index].proper.name ||
            (row.sourceMass && row.sourceMass !== mass.key) ||
            (row.sourceProperIndex !== undefined && row.sourceProperIndex !== row.sourceIndex);
        })) throw new Error('Dedication projection must preserve the exact source-ordered annual formulary');
    let current = 0;
    const projected = appointed.map(function (row, index) {
      if (row.proper.name === selection.proper) return {
        proper: row.proper, sourceIndex: index, sourceMass: common.key, sourceProperIndex: row.index
      };
      const own = held[current++];
      return {proper: own.proper, sourceIndex: index, sourceMass: own.sourceMass || mass.key,
        sourceProperIndex: own.sourceProperIndex === undefined ? own.sourceIndex : own.sourceProperIndex};
    });
    return {mass: Object.assign({}, mass, {takes_from: reference,
      propers: projected.map(function (row) { return row.proper; })}), rows: projected};
  }

  return {
    derive: derive,
    weekdayOrationChoices: weekdayOrationChoices,
    memorialFeriaPrayerSources: memorialFeriaPrayerSources,
    januaryWeekdayPrayers: januaryWeekdayPrayers, januaryPrayerSelection: januaryPrayerSelection,
    seatJanuaryPrayers: seatJanuaryPrayers,
    selectWeekdayOrations: selectWeekdayOrations,
    dedicationAnniversaryChoices: dedicationAnniversaryChoices,
    selectDedicationAnniversary: selectDedicationAnniversary,
    projectDedicationAnniversary: projectDedicationAnniversary,
    // Exposed for the page's own labelling; not part of the derivation.
    weekdayOf: weekdayOf,
    shift: shift,
    placeWord: placeWord
  };
}));
