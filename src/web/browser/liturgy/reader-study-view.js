/* Contextual Study apparatus over one already resolved reader result.
 * It reports selected facts and source identities. It does not resolve a
 * calendar, choose text, quote a held body, or infer a historical change.
 *
 * Each note speaks first in sentences: what is cited and in which numbering,
 * whose words are shown, the printed page, and what is qualified and why. The
 * identifiers and raw states behind those sentences stay in "Record details".
 * The sentences need the loaded edition, structure, Bible and Ordinary; a
 * caller without them still receives every fact and the plainer sentences.
 */
'use strict';

(function (root, factory) {
  const api = factory(root);
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else root.LiturgyReaderStudyView = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function (root) {
  const SCHEMA = 'triptych-liturgy-reader-study-view/v1';

  function fail(message) { throw new Error('reader Study view: ' + message); }
  function nonempty(value) { return typeof value === 'string' && Boolean(value.trim()); }

  function selectedFacts(selected) {
    if (!selected || typeof selected !== 'object' || Array.isArray(selected)) return null;
    const facts = {};
    ['kind', 'availability', 'language', 'sourceId', 'rights', 'reason',
      'unavailableState', 'bible', 'numbering', 'cycle', 'cycleDimension',
      'extent', 'relation', 'collation'].forEach(function (key) {
      if (nonempty(selected[key])) facts[key] = selected[key];
    });
    if (Array.isArray(selected.references)) {
      facts.references = selected.references.filter(nonempty);
    }
    // Text and alternative bodies are intentionally absent from Study's
    // evidence model, including when an unavailable row improperly carries it.
    return facts;
  }

  function seatFacts(seat) {
    if (!seat || typeof seat !== 'object' || Array.isArray(seat)) return null;
    const facts = {};
    ['id', 'placement', 'anchor', 'where', 'region', 'basis', 'locus'].forEach(function (key) {
      if (nonempty(seat[key])) facts[key] = seat[key];
    });
    return facts;
  }

  function sourceFacts(hooks) {
    if (!Array.isArray(hooks)) return [];
    return hooks.filter(function (one) {
      return one && nonempty(one.kind) && nonempty(one.id);
    }).map(function (one) { return { kind: one.kind, id: one.id }; });
  }

  function coverageFacts(rows) {
    return rows.map(function (row) {
      if (!row || !nonempty(row.state) || !nonempty(row.scope)) {
        fail('coverage needs a typed state and scope');
      }
      return {
        state: row.state, scope: row.scope,
        completeness: nonempty(row.completeness) ? row.completeness : null,
        reasons: (row.reasons || []).map(function (reason) {
          return {
            count: reason && Number.isInteger(reason.count) ? reason.count : null,
            kind: reason && nonempty(reason.kind) ? reason.kind : 'unclassified',
            basis: reason && nonempty(reason.basis) ? reason.basis : null,
            applicability: reason && nonempty(reason.applicability)
              ? reason.applicability : null
          };
        })
      };
    });
  }

  function executionFacts(selected) {
    if (!selected || selected.schema !== 'triptych-selected-execution-source/v1' ||
        Object.keys(selected).sort().join('|') !== 'schema|selected_witness|source|state|unresolved' ||
        ['unresolved', 'petition-and-printed-companion-cue'].indexOf(selected.state) < 0 ||
        !Array.isArray(selected.unresolved)) fail('closed execution source selection required');
    const source = selected.source;
    if (!source || source.schema !== 'triptych-oration-execution-source/v1' || source.lang !== 'en' ||
        source.scope !== 'dated-mass-of-office' || source.rule !== 'RG110' ||
        !source.provenance || !source.companion || !Array.isArray(source.source_aliases) ||
        source.source_aliases.indexOf(selected.selected_witness) < 0) fail('execution source facts need the applied finite witness');
    const fields = [source.method_id, source.record_sha256, source.source_sha256, source.source_id,
      source.source_label, source.provenance.publication_passage_id,
      source.provenance.companion_publication_passage_id, source.companion.source_id];
    if (!fields.every(nonempty) || !selected.unresolved.every(nonempty)) fail('execution source facts lack exact identities');
    return {schema: 'triptych-study-execution-facts/v1', disposition: 'petition-only',
      language: 'en', state: selected.state, selectedWitness: selected.selected_witness,
      historicalWitness: source.source_id, historicalLabel: source.source_label,
      method: source.method_id, sourceRecordSha256: source.record_sha256,
      fullHistoricalEnglishSha256: source.source_sha256,
      publicationPassage: source.provenance.publication_passage_id,
      companionPublicationPassage: source.provenance.companion_publication_passage_id,
      companionWitness: source.companion.source_id, companionCueState: source.companion.cue_state,
      unresolved: selected.unresolved.slice()};
  }

  function executionCoverageFacts(coverage) {
    if (!coverage || Object.keys(coverage).sort().join('|') !== 'complete_English_claim|count_basis|petitions|schema|unresolved|whole_body_translations_added' ||
        coverage.schema !== 'triptych-selected-execution-coverage/v1' ||
        coverage.count_basis !== 'distinct-appointed-source-targets' ||
        !Number.isInteger(coverage.petitions) || coverage.petitions < 1 || coverage.petitions > 6 ||
        !Number.isInteger(coverage.unresolved) || coverage.unresolved < 0 || coverage.unresolved > coverage.petitions ||
        coverage.whole_body_translations_added !== 0 || coverage.complete_English_claim !== false) fail('closed execution coverage facts required');
    return {schema: coverage.schema, count_basis: coverage.count_basis, petitions: coverage.petitions,
      unresolved: coverage.unresolved, whole_body_translations_added: 0, complete_English_claim: false};
  }

  function nameExecutionFacts(value) {
    if (!value || Object.keys(value).sort().join('|') !== 'relation|schema|state|unresolved|use' ||
        value.schema !== 'triptych-selected-name-execution/v1' || ['name-bound', 'unresolved'].indexOf(value.state) < 0 ||
        !Array.isArray(value.unresolved)) fail('closed finite name execution facts required');
    const relation = value.relation;
    if (!relation || relation.schema !== 'triptych-finite-name-execution-source/v1' || relation.inference.historically_named_English !== false) fail('finite name inference identity required');
    return {schema: 'triptych-study-name-execution/v1', disposition: 'derived-template-name-inference',
      state: value.state, use: value.use, unresolved: value.unresolved.slice(), historicalNamedEnglish: false,
      method: relation.method_id, templateWitness: relation.source_id,
      rootAdoptionHash: relation.inference.root_adoption_sha256, sourceReviewHash: relation.inference.source_review_sha256,
      sourceRecordHash: relation.record_sha256, templateHash: relation.template.sha256, nameControllerHash: relation.name_controller.sha256,
      templatePublication: relation.template.publication_passage_id,
      namePublication: relation.name_controller.publication_passage_id,
      canonicalLatinHash: relation.canonical_latin_sha256, namedNormativeLatinHash: relation.named_normative_latin_sha256,
      canonicalProofOwner: relation.canonical_proof_owner, separateConclusion: relation.conclusion.state};
  }

  function nameCoverageFacts(value) {
    if (!value || Object.keys(value).sort().join('|') !== 'bound|complete_English_claim|historical_named_translations_added|occurrences|schema|unresolved' ||
        value.schema !== 'triptych-name-execution-coverage/v1' || !Number.isInteger(value.occurrences) || value.occurrences < 1 || value.occurrences > 2 ||
        !Number.isInteger(value.bound) || !Number.isInteger(value.unresolved) || value.bound < 0 || value.unresolved < 0 || value.bound + value.unresolved !== value.occurrences ||
        value.historical_named_translations_added !== 0 || value.complete_English_claim !== false) fail('closed name execution coverage required');
    return {schema: value.schema, occurrences: value.occurrences, bound: value.bound, unresolved: value.unresolved,
      historical_named_translations_added: 0, complete_English_claim: false};
  }

  function project(result) {
    if (!result || ['day', 'propers'].indexOf(result.entrance) < 0 ||
        !result.request || !result.request.edition ||
        !Array.isArray(result.events) || !Array.isArray(result.coverage) ||
        !Array.isArray(result.unresolvedChoices)) {
      fail('a resolved reader adapter result is required');
    }
    if (result.entrance === 'day' && !result.calendarResult) {
      fail('Day Study needs its calendar result');
    }
    if (result.entrance === 'propers' && result.calendarResult !== null) {
      fail('Propers Study is date-independent');
    }
    const ids = new Set();
    const events = result.events.map(function (event) {
      if (!event || !nonempty(event.id) || !nonempty(event.kind) || ids.has(event.id)) {
        fail('events need distinct stable identities');
      }
      ids.add(event.id);
      return {
        id: event.id, location: event.id, kind: event.kind,
        label: event.editionSlotLabel || event.name || event.id,
        semanticSlot: event.semanticSlot && event.semanticSlot.state === 'mapped'
          ? event.semanticSlot.identity.id : null,
        ...(event.kind === 'proper-choice' ? {choice: {
          count: (event.options || []).length,
          state: event.selection && event.selection.state || null,
          option: event.selection && event.selection.option || null,
          basis: nonempty(event.choiceBasis) ? event.choiceBasis : null
        }} : {}),
        seat: seatFacts(event.seat), selected: selectedFacts(event.selected),
        sourceHooks: sourceFacts(event.sourceHooks),
        ...(event.nameExecution ? {nameExecutionFacts: nameExecutionFacts(event.nameExecution)} : {}),
        ...(event.executionSource ? {executionFacts: executionFacts(event.executionSource)} : {}),
        ...(event.orationContext ? {orationContext: event.orationContext} : {}),
        ...(event.orationGroups ? {orationGroups: event.orationGroups.map(function (group) {
          if (group.count !== 1 || !Array.isArray(group.members) ||
              (group.kind === 'inseparable' ? group.members.length !== 2 :
                ['commemoration', 'seasonal'].includes(group.kind) ? group.members.length !== (group.absent ? 0 : 1) : true)) {
            fail('a counted oration needs its exact source owners');
          }
          return {kind: group.kind, count: group.count, conclusion: group.conclusion, locus: group.locus,
            conclusion_group: group.conclusion_group || null,
            execution: group.execution || null,
            ...(group.absent ? {absent: group.absent, label: root.Triptych?.titleOf ? root.Triptych.titleOf(group.of_name).text : group.of_name} : {}),
            members: group.members.map(function (member) {
              return {id: member.id, label: member.of_name && root.Triptych?.titleOf ? root.Triptych.titleOf(member.of_name).text : member.of_name, selected: selectedFacts(member.selected),
                sourceHooks: sourceFacts(member.sourceHooks),
                ...(member.nameExecution ? {nameExecutionFacts: nameExecutionFacts(member.nameExecution)} : {}),
                ...(member.executionSource ? {executionFacts: executionFacts(member.executionSource)} : {})};
            })};
        })} : {})
      };
    });
    const calendar = result.entrance === 'day' ? {
      calendar: result.calendarResult.calendar,
      date: result.calendarResult.date,
      territory: result.calendarResult.territory || 'universal',
      winner: result.calendarResult.winner || null,
      selectedBranch: result.calendarResult.selectedBranch || null,
      settled: result.calendarResult.settled,
      season: result.calendarResult.season || null,
      week: result.calendarResult.week || null,
      lectionary: result.calendarResult.lectionary || null
    } : null;
    return {
      schema: SCHEMA, entrance: result.entrance,
      edition: result.request.edition.id,
      resolved: result.resolved && {
        formulary: result.resolved.formulary || null,
        form: result.resolved.form || null,
        standing: result.resolved.standing || null,
        type: result.resolved.type || null
      },
      calendar: calendar, coverage: coverageFacts(result.coverage),
      ...(result.nameExecutionCoverage ? {nameExecutionCoverage: nameCoverageFacts(result.nameExecutionCoverage)} : {}),
      ...(result.executionSourceCoverage ? {executionCoverage: executionCoverageFacts(result.executionSourceCoverage)} : {}),
      unresolvedChoices: result.unresolvedChoices.map(function (choice) {
        return {
          id: choice.id,
          reason: choice.reason || null,
          options: (choice.options || []).map(function (one) { return one.id; }),
          sourceHooks: sourceFacts(choice.sourceHooks)
        };
      }),
      events: events
    };
  }

  function clean(value) { return typeof value === 'string' ? value.trim() : ''; }
  function sentence(text) { return /[.!?]["”’)]*$/.test(text) ? text : text + '.'; }
  function spoken(value) {
    const text = String(value || '').replace(/[-_]+/g, ' ').trim();
    return text.charAt(0).toUpperCase() + text.slice(1);
  }
  function joined(values) {
    return values.length < 2 ? values.join('') :
      values.slice(0, -1).join(', ') + ' and ' + values[values.length - 1];
  }
  // A printed-page note may name the scanned file; a reader needs its page.
  function pageNote(value) {
    return clean(value).replace(/\bartifact PDF\b/g, 'PDF').replace(/\bartifact (pp?\.)/g, 'PDF $1')
      .replace(/\s*\((?:marginal number )?read on the page image\)/g, '');
  }
  // A bibliographic label carries delivery notes after its first bracket or dot.
  function bookName(label) { return clean(label).split(/\s*[(·]/)[0].replace(/[,;:]\s*$/, ''); }

  /** What a page has loaded for its current selection, read when a note is
   * written so that a later selection is never described by an earlier one. */
  function sourcesOf(runtime) {
    const state = runtime && runtime.normalized && runtime.normalized.state;
    if (!state) return {};
    const named = function (rows, chosen) {
      return (rows || []).find(function (one) { return chosen && one.id === chosen.id; }) || null;
    };
    return { missal: named(runtime.missals, state.edition), bible: named(runtime.bibles, state.bible),
      structure: runtime.structure || null, ordinary: runtime.ordinary || null };
  }

  /** An event's own label, or plain words where the book gives the part no name
   * and the label is only its identifier, which stays in the record. */
  function spokenLabel(event, element) {
    if (event.label && !String(event.label).includes('/')) return event.label;
    const kind = element && element.kind;
    return kind === 'heading' ? 'this heading' : kind === 'rubric' ? 'this rubric' : 'this part of the Mass';
  }

  function longDate(value) {
    const date = new Date(value + 'T00:00:00Z');
    return Number.isNaN(date.getTime()) ? value : date.toLocaleDateString('en-GB', {
      weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
  }

  /** The mass, Proper and cycle text that one projected event was read from. */
  function sourceOf(event, context) {
    const structure = context.structure;
    const hook = event.sourceHooks.find(function (one) { return one.kind === 'proper-structure'; });
    const match = structure && hook && /^([^/]+)\/([^/]+)\/(\d{3})$/.exec(hook.id);
    const mass = match && match[1] === structure.calendar &&
      (structure.masses || []).find(function (one) { return one.key === match[2]; });
    const proper = mass && (mass.propers || [])[Number(match[3]) - 1];
    if (!proper || proper.name !== event.label) return null;
    const cycle = event.selected && event.selected.cycle;
    const owner = cycle && ((proper.cycles || {})[cycle] || (proper.weekday_cycles || {})[cycle]) || proper;
    return { mass: mass, proper: proper, owner: owner, numbering: structure.numbering };
  }

  function passage(book, loci) {
    const named = book === 'Psalms' ? 'Psalm' : book;
    return named + ' ' + (loci || []).map(function (one) {
      if (one.first === null || one.first === undefined) return String(one.chapter);
      return one.chapter + ':' + one.first + (one.last === one.first ? '' : '-' + (one.last === null ? 'end' : one.last));
    }).join('; ');
  }

  function citationSentence(event, source) {
    const held = (source && source.owner.citations && source.owner.citations.length
      ? source.owner.citations : source && source.proper.citations || []).filter(function (one) { return clean(one.ref); });
    if (!held.length) {
      const references = event.selected && event.selected.references || [];
      return references.length ? 'Taken from ' + joined(references) + '.' : null;
    }
    const numbered = held.find(function (one) { return one.numbering === 'vulgate' || one.numbering === 'hebrew'; });
    // A citation that names no numbering is in its Missal's own.
    const own = source && source.numbering;
    const numbering = numbered ? numbered.numbering : own;
    const renumbered = held.filter(function (one) {
      const loci = one.loci || {};
      return !one.unresolved && (one.numbering || own) === numbering && loci.vulgate && loci.hebrew &&
        JSON.stringify(loci.vulgate) !== JSON.stringify(loci.hebrew);
    });
    let text = 'Taken from ' + joined(held.map(function (one) { return one.ref; }));
    if (renumbered.length) {
      const other = numbering === 'vulgate' ? 'hebrew' : 'vulgate';
      const names = { vulgate: 'Vulgate', hebrew: 'Hebrew' };
      text += ', in the ' + names[numbering] + ' numbering. In the ' + names[other] + ' numbering this is ' +
        joined(renumbered.map(function (one) { return passage(one.book, one.loci[other]); }));
    }
    return text + '.';
  }

  const ABSENCE = {
    'not-publishable': function (what) {
      return what + ' is protected by its publisher’s rights, so it cannot be printed here.';
    },
    'not-sourced': function (what) { return 'No source for ' + lower(what) + ' has been found yet.'; },
    'absent-in-witness': function (what) { return 'The chosen source does not contain ' + lower(what) + '.'; },
    'inapplicable': function () { return 'This rite does not use a text here.'; },
    'unresolved': function (what) {
      return what + ' has not yet been confirmed from a source that may be printed here, so none is shown.';
    }
  };
  function lower(text) { return text.charAt(0).toLowerCase() + text.slice(1); }

  function absenceSentence(T, event, source, edition) {
    const selected = event.selected;
    if (selected.reason === 'cycle-not-applicable') {
      return 'This text belongs to another year of the reading cycle.';
    }
    if (selected.reason === 'conflicting-witness') {
      return 'The sources held here disagree about this text, so none is shown.';
    }
    if (selected.reason === 'applicability-unresolved' || selected.reason === 'applicability-inapplicable') {
      return selected.reason === 'applicability-inapplicable'
        ? 'The translation held here belongs to other Masses, so it is not shown for this one.'
        : 'Whether the translation held here belongs to this Mass has not been settled, so it is not shown.';
    }
    const code = selected.language || 'la';
    const name = T.languageName ? T.languageName(code) : code;
    const what = code === 'la' ? 'The Latin wording in ' + edition : 'The ' + name + ' wording';
    const unit = source && (source.owner.coverage || source.proper.coverage);
    const row = unit && (unit.languages || []).find(function (one) { return one.lang === code; });
    const recorded = row && row.availability;
    const known = Object.prototype.hasOwnProperty.call(ABSENCE, recorded) ? recorded :
      [selected.reason, selected.rights].indexOf('rights-restricted') >= 0 ? 'not-publishable' :
        ['translation-missing', 'ledgered-untranslated'].indexOf(selected.reason) >= 0 ? 'not-sourced' : 'unresolved';
    return ABSENCE[known](what);
  }

  function wordingSentences(T, event, source, context) {
    const selected = event.selected;
    if (!selected) return [];
    const edition = context.edition ? 'the ' + context.edition : 'this Missal';
    const out = [];
    if (selected.kind === 'cycle-alternatives') {
      return ['The Missal gives a different text for each year of the reading cycle. All are shown; choose a year to see one.'];
    }
    if (selected.kind === 'scripture') {
      if (selected.availability === 'held') {
        const bible = context.bible && context.bible.id === selected.bible && context.bible.label ||
          spoken(selected.bible);
        out.push('The words shown are those of the ' + bible + (selected.kind === 'scripture' &&
          !(source && source.owner.text) ? '. The Missal’s own wording has not been compared with them and may differ.' : '.'));
      } else out.push('The passage could not be shown from the chosen Bible.');
      return out;
    }
    if (selected.availability !== 'held') {
      if (selected.availability === 'choice-required') {
        return ['Several translations are held for this text. One is shown, and the others are folded below it.'];
      }
      return [absenceSentence(T, event, source, edition)];
    }
    const owner = source && source.owner;
    const unit = owner && owner.coverage;
    const row = unit && (unit.languages || []).find(function (one) { return one.lang === selected.language; });
    const relation = row && row.relationship || selected.relation;
    const collated = (row && row.collation || selected.collation) === 'collated';
    if (selected.language === 'la') {
      const provenance = owner && owner.latin && owner.latin.provenance;
      const page = pageNote(provenance && provenance.verification_locator);
      out.push((relation === 'exact-target' ? 'The Latin is the text of ' + edition :
        'The Latin comes from an earlier or related printing; its agreement with ' + edition + ' has not been settled') +
        (collated ? ', compared with the printed page' + (page ? ' (' + page + ')' : '') : '') + '.');
      return out;
    }
    const translation = owner && (owner.translations || []).find(function (one) {
      return one.source_id === selected.sourceId || one.source === selected.sourceId;
    });
    const language = T.languageName ? T.languageName(selected.language) : selected.language;
    if (selected.sourceId === 'project-created' || selected.rights === 'project-created' ||
        translation && translation.rights === 'project-created') {
      out.push('The ' + language + ' was made by this project for study. It is not an approved liturgical translation.');
      return out;
    }
    const witness = (context.ordinary && context.ordinary.translations || []).find(function (one) {
      return one.source_id === selected.sourceId;
    });
    const book = translation && translation.public_label ||
      bookName(translation && translation.source_label || witness && witness.label);
    if (!book && !relation) return out;
    out.push('The ' + language + ' is taken from ' + (book || 'a published book') +
      (relation === 'exact-target' ? ', and translates this edition’s text.' :
        relation === 'historical-antecedent' || relation === 'historical-same-prayer'
          ? '. It is a historical translation, not the approved ' + language +
            ' of this Missal, and may differ from the Latin of this edition.'
          : '. How closely it follows this edition has not been settled.'));
    return out;
  }

  /** The best printed page: this text's own, in its own language where held. */
  function pageLink(T, event, source, context) {
    if (!source || typeof T.missalWitnessLinks !== 'function') return null;
    const language = event.selected && event.selected.language || 'la';
    const name = event.label;
    const antiphon = /antiphon|introit|communion$/i.test(name);
    const scored = T.missalWitnessLinks(source.mass, source.proper.form_id || context.form).filter(function (one) {
      return one && /^https?:\/\//.test(one.url || '');
    }).map(function (one, index) {
      const locus = clean(one.locus);
      const own = (one.prayer_roles || []).indexOf(name) >= 0 || locus.indexOf(name) === 0 ||
        antiphon && /antiphon/i.test(locus);
      return { one: one, own: own, score: (own ? 4 : 0) + (one.language === language ? 2 : 0) +
        (one.language === 'la' ? 1 : 0) - index / 100 };
    }).sort(function (left, right) { return right.score - left.score; });
    if (!scored.length) return null;
    const best = scored[0];
    return {
      lead: best.own ? 'See it on the printed page: ' : 'See this Mass on the printed page: ',
      label: [clean(best.one.edition_label), pageNote(best.one.locus).replace(/\.$/, '')].filter(Boolean).join(', '),
      href: best.one.url
    };
  }

  function ordinarySentences(T, event, context) {
    const element = context.elements.get(event.id.replace(/^ordinary-element\//, ''));
    return (element && element.conditions || []).map(function (one) { return clean(one.basis); })
      .filter(Boolean).map(function (basis) { return 'When it is said: ' + sentence(basis); });
  }

  /** Every unit's note in words, most useful first. Nothing here is inferred. */
  function explain(T, event, context) {
    const source = sourceOf(event, context);
    const lines = [];
    const add = function (text) { if (text) lines.push({ text: text }); };
    if (event.choice) {
      add('The Missal offers ' + (event.choice.count > 1 ? event.choice.count + ' texts' : 'a choice') +
        ' here' + (event.choice.state === 'selected' ? '; one is shown.' : ', and one is used.'));
    }
    if (event.kind === 'ordinary-element') {
      ordinarySentences(T, event, context).forEach(add);
      wordingSentences(T, event, null, context).forEach(add);
    } else if (event.kind !== 'ordinary-section') {
      add(citationSentence(event, source));
      wordingSentences(T, event, source, context).forEach(add);
      const taken = source && source.proper.taken_from;
      if (taken && taken.mass !== source.mass.key) {
        const lender = (context.structure.masses || []).find(function (one) { return one.key === taken.mass; });
        add('This Mass shares the text with ' + (lender && lender.name ? T.titleText(lender) : spoken(taken.mass)) + '.');
      }
    }
    if (event.orationContext) add(T.orationContextText(event.orationContext));
    (event.orationGroups || []).forEach(function (group) {
      const names = group.members.concat(group.absent ? [group] : []).map(function (one) { return one.label; }).filter(Boolean);
      add(group.kind === 'inseparable'
        ? 'Two prayers are said together here and count as one' + (names.length ? ': ' + joined(names) : '') + '.'
        : 'A commemoration is added' + (names.length ? ': ' + joined(names) : '') + '.');
    });
    if (event.nameExecutionFacts) {
      add(event.nameExecutionFacts.state === 'name-bound'
        ? 'The printed English leaves the saint’s name open; this project has filled it in from the Missal’s own Latin.'
        : 'The printed English leaves the saint’s name open, and it has not been possible to fill it in with certainty.');
    }
    if (event.executionFacts) {
      add('Only the petition of the printed English prayer is used here; its ending is not claimed as a complete English text.');
    }
    if (event.seat && event.seat.placement === 'unseated') {
      add('The source does not say exactly where in the Mass this belongs, so it is shown apart from the Order of Mass.');
    } else if (event.seat && nonempty(event.seat.locus)) {
      add('Its place in the Mass follows ' + sentence(event.seat.locus));
    }
    const page = event.kind.indexOf('ordinary-') === 0 ? null : pageLink(T, event, source, context);
    if (page) lines.push(page);
    return lines;
  }

  const COVERAGE_SENTENCES = {
    'text-withheld': ['cannot be printed here', 'because the wording is protected'],
    'translation-missing': ['cannot be shown', 'because no translation has been found yet'],
    'text-not-held': ['cannot be shown', 'because the wording has not been confirmed'],
    'unresolved-citation': ['cannot be shown', 'because the Scripture reference could not be matched exactly']
  };

  function coverageSentence(T, rows) {
    if (rows.every(function (row) { return row.state === 'supported' && row.completeness !== 'partial'; })) {
      return 'Every text of this Mass is shown in the language you chose.';
    }
    const said = [];
    rows.forEach(function (row) {
      const scope = /^proper-(?:(?:original|translation):([a-z]+)|scripture-text)$/.exec(row.scope);
      if (!scope) return;
      row.reasons.forEach(function (reason) {
        const words = COVERAGE_SENTENCES[reason.kind];
        if (!words) return;
        const language = scope[1] && (T.languageName ? T.languageName(scope[1]) : scope[1]);
        said.push((reason.count === 1 ? '1 text ' : reason.count ? reason.count + ' texts ' : 'Some texts ') +
          words[0] + (language ? ' in ' + language : '') + ' ' + words[1] + '.');
      });
    });
    return said.length ? said.join(' ')
      : 'Part of this Mass is not shown; the record details give each reason.';
  }

  // Attach to the same source-rendered fragment used by Read or Missal. Study may
  // describe a held event, but it must never manufacture or replace its text.
  function attach(input) {
    const T = root.Triptych;
    if (!T || typeof T.el !== 'function' || !root.document ||
        typeof root.document.createDocumentFragment !== 'function') {
      fail('a browser DOM and production element helper are required');
    }
    const study = project(input && input.result);
    const fragment = input && input.fragment;
    const contents = input && input.contents;
    const prefix = input && input.locationPrefix || '';
    if (!fragment || fragment.nodeType !== 11 || typeof fragment.contains !== 'function' ||
        !Array.isArray(contents) ||
        typeof prefix !== 'string') {
      fail('a source-rendered DocumentFragment, Contents, and location prefix are required');
    }
    fragment.querySelectorAll('.witness-readings').forEach(function (note) { note.open = true; });
    const byId = new Map();
    contents.forEach(function (row) {
      if (!row || !nonempty(row.id) || !row.element || byId.has(row.id)) {
        fail('source Contents need distinct identities and elements');
      }
      if (!fragment.contains(row.element)) {
        fail('source Contents elements must belong to the supplied reading');
      }
      byId.set(row.id, row.element);
    });
    // Ordinary elements need not be separate Contents destinations. Attach to
    // every rendered source event while keeping the source navigation intact.
    Array.from(fragment.querySelectorAll('[data-semantic-event-id]')).forEach(function (host) {
      const id = host.dataset.semanticLocation;
      if (!nonempty(id) || byId.has(id) && byId.get(id) !== host) {
        fail('source event DOM needs distinct semantic locations');
      }
      byId.set(id, host);
    });
    // A source placeholder can lack a Read node; its coverage remains in the
    // overview, while only rendered source events receive inline notes.
    const attached = study.events.map(function (event) {
      return { event: event, host: byId.get(prefix + event.id) };
    }).filter(function (row) { return Boolean(row.host); });
    attached.forEach(function (row) {
      if (!row.host.dataset || row.host.dataset.semanticEventId !== row.event.id ||
          row.host.dataset.semanticLocation !== prefix + row.event.id) {
        fail('source Contents and event DOM identities disagree');
      }
    });

    const structure = input.structure && typeof input.structure === 'object' ? input.structure : null;
    const context = {
      structure: structure, bible: input.bible || null, ordinary: input.ordinary || null,
      form: study.resolved && study.resolved.form || null,
      edition: input.missal ? T.missalLabel(input.missal) : structure && nonempty(structure.edition)
        ? structure.edition : null,
      elements: input.ordinary && T.ordinaryElementIndex ? T.ordinaryElementIndex(input.ordinary) : new Map()
    };
    const resolvedMass = structure && study.resolved && (structure.masses || []).find(function (one) {
      return one.key === study.resolved.formulary;
    }) || null;

    function humanSlug(value) {
      if (!value) return '';
      const cleaned = String(value).replace(/[-_]+/g, ' ').trim();
      if (!cleaned) return '';
      return typeof T.titleCase === 'function'
        ? T.titleCase(cleaned)
        : cleaned.charAt(0).toUpperCase() + cleaned.slice(1);
    }

    function section(parent, title, className) {
      const node = T.el('section', className);
      node.appendChild(T.el('h2', null, title));
      parent.appendChild(node);
      return node;
    }

    function sourceHref(value) {
      const text = String(value || '');
      if (/^passage\.[a-z0-9_.-]+$/i.test(text)) {
        return '../sources/#passage=' + encodeURIComponent(text);
      }
      if (/^edition\.[a-z0-9_.-]+$/i.test(text)) {
        return '../sources/#edition=' + encodeURIComponent(text);
      }
      return null;
    }

    function fact(list, label, value) {
      if (value === null || value === undefined || value === '') return;
      const text = T.formatLocator ? T.formatLocator(String(value)) : String(value);
      list.appendChild(T.el('dt', null, label));
      const dd = T.el('dd');
      const href = sourceHref(text);
      if (href) {
        const anchor = T.el('a', 'study-source-link', text);
        anchor.href = href;
        dd.appendChild(anchor);
      } else {
        dd.textContent = text;
      }
      list.appendChild(dd);
    }

    function sentences(parent, lines) {
      lines.forEach(function (line) {
        const row = T.el('p', 'study-sentence', line.href ? null : line.text);
        if (line.href) {
          row.appendChild(T.el('span', null, line.lead));
          const anchor = T.el('a', 'study-page-link', line.label);
          anchor.href = line.href;
          row.appendChild(anchor);
        }
        parent.appendChild(row);
      });
    }

    // The print view opens every `study-event-disclosure`, so paper keeps the
    // record even where the screen leaves it folded.
    function record(parent, facts) {
      const details = T.el('details', 'study-record study-event-disclosure');
      details.appendChild(T.el('summary', 'study-record-summary', 'Record details'));
      details.appendChild(facts);
      parent.appendChild(details);
    }

    const overview = T.el('div', 'study-overview');
    const overviewDetails = T.el('details', 'study-overview-disclosure');
    const summaryText = [
      'Study overview',
      context.edition,
      resolvedMass && resolvedMass.name && T.titleText(resolvedMass) ||
        (study.resolved && study.resolved.formulary ? humanSlug(study.resolved.formulary) : '')
    ].filter(Boolean).join(' · ');
    overviewDetails.appendChild(T.el('summary', null, summaryText));
    const intro = section(overviewDetails, 'Study this selection', 'study-intro');
    intro.appendChild(T.el('p', null,
      'The text of the Mass below is unchanged. The note under each part says where its words come from, ' +
      'where to see them printed, and what is still uncertain.'));
    const identity = T.el('dl', 'study-facts');
    fact(identity, 'Edition', study.edition);
    fact(identity, 'Formulary', study.resolved && study.resolved.formulary);
    fact(identity, 'Form', study.resolved && study.resolved.form);
    fact(identity, 'Standing', study.resolved && study.resolved.standing);
    if (resolvedMass && typeof T.missalWitnessLinks === 'function') {
      sentences(intro, T.missalWitnessLinks(resolvedMass, context.form).filter(function (one) {
        return one && /^https?:\/\//.test(one.url || '');
      }).map(function (one) {
        return { lead: 'Printed source: ', href: one.url,
          label: [clean(one.edition_label), pageNote(one.locus).replace(/\.$/, '')].filter(Boolean).join(', ') };
      }));
    }
    record(intro, identity);
    if (study.calendar) {
      const node = section(overviewDetails, 'Calendar result', 'study-calendar');
      const winner = input.result.calendarResult.winner;
      const named = resolvedMass && resolvedMass.name && T.titleText(resolvedMass);
      sentences(node, [{ text: 'On ' + longDate(study.calendar.date) +
        ' this calendar appoints ' + (named || humanSlug(typeof winner === 'string' ? winner : study.calendar.winner)) +
        (study.calendar.territory === 'universal' ? ', as kept throughout the Church.'
          : ', as kept in ' + humanSlug(study.calendar.territory) + '.') +
        (study.calendar.settled === false ? ' The calendar leaves a choice open on this day.' : '') }]);
      const facts = T.el('dl', 'study-facts');
      fact(facts, 'Civil date', study.calendar.date);
      fact(facts, 'Calendar', study.calendar.calendar);
      fact(facts, 'Territorial branch', study.calendar.territory);
      fact(facts, 'Winner', study.calendar.winner);
      fact(facts, 'Selected branch', study.calendar.selectedBranch);
      fact(facts, 'Settled', study.calendar.settled === true ? 'Yes' :
        (study.calendar.settled === false ? 'No' : null));
      fact(facts, 'Season', study.calendar.season);
      fact(facts, 'Week', study.calendar.week);
      if (study.calendar.lectionary) {
        fact(facts, 'Sunday cycle', study.calendar.lectionary.sunday);
        fact(facts, 'Weekday cycle', study.calendar.lectionary.weekday);
      }
      record(node, facts);
    } else {
      intro.appendChild(T.el('p', 'study-date-absence',
        'This Mass was opened by its name, not by a date, so no day of the calendar is assigned to it here.'));
    }

    if (study.coverage.length) {
      const node = section(overviewDetails, 'What is shown', 'study-coverage');
      sentences(node, [{ text: coverageSentence(T, study.coverage) }]);
      const rows = T.el('div', 'study-coverage-rows');
      study.coverage.forEach(function (row) {
        const item = T.el('div', 'study-coverage-row');
        const facts = T.el('dl', 'study-facts');
        fact(facts, 'Scope', row.scope);
        fact(facts, 'State', row.state);
        fact(facts, 'Completeness', row.completeness);
        const deduped = new Map();
        row.reasons.forEach(function (reason) {
          const key = [reason.kind || '', reason.basis || '', reason.applicability || ''].join('|');
          const held = deduped.get(key);
          if (held) held.count += 1;
          else deduped.set(key, { reason: reason, count: 1 });
        });
        deduped.forEach(function (entry) {
          const reason = entry.reason;
          fact(facts, 'Reason', reason.kind + (entry.count > 1 ? ' (×' + entry.count + ')' : ''));
          fact(facts, 'Source basis', reason.basis);
          fact(facts, 'Applicability', reason.applicability);
          fact(facts, 'Texts affected', reason.count);
        });
        item.appendChild(facts);
        rows.appendChild(item);
      });
      record(node, rows);
    }

    if (study.executionCoverage) {
      const node = section(overviewDetails, 'Execution-scoped historical petitions', 'study-execution-coverage');
      const facts = T.el('dl', 'study-facts');
      fact(facts, 'Source petitions', study.executionCoverage.petitions);
      fact(facts, 'Unresolved executions', study.executionCoverage.unresolved);
      fact(facts, 'Whole-prayer translations added', 0);
      fact(facts, 'Complete English execution claimed', 'No');
      node.appendChild(facts);
    }

    if (study.unresolvedChoices.length) {
      const node = section(overviewDetails, 'Unresolved choices', 'study-choices');
      sentences(node, [{ text: 'The Missal or its calendar leaves these choices open. None has been made for you.' }]);
      study.unresolvedChoices.forEach(function (choice) {
        const item = T.el('div', 'study-choice');
        const facts = T.el('dl', 'study-facts');
        fact(facts, 'Choice', choice.id);
        fact(facts, 'Reason', choice.reason);
        fact(facts, 'Source options', choice.options.join('; '));
        choice.sourceHooks.forEach(function (hook) {
          fact(facts, 'Source record', hook.kind + ': ' + hook.id);
        });
        item.appendChild(facts);
        node.appendChild(item);
      });
    }

    function executionLabels(facts, execution) {
      if (!execution) return;
      fact(facts, 'Execution source disposition', execution.disposition);
      fact(facts, 'Execution source state', execution.state);
      fact(facts, 'Selected execution witness', execution.selectedWitness);
      fact(facts, 'Historical source', execution.historicalLabel);
      fact(facts, 'Execution method', execution.method);
      fact(facts, 'Full historical English hash', execution.fullHistoricalEnglishSha256);
      fact(facts, 'Petition publication passage', execution.publicationPassage);
      fact(facts, 'Companion publication passage', execution.companionPublicationPassage);
      fact(facts, 'Companion execution witness', execution.companionWitness);
      fact(facts, 'Companion English cue', execution.companionCueState);
      fact(facts, 'Execution remains unresolved', execution.unresolved.join('; '));
    }

    function nameLabels(facts, value) {
      if (!value) return;
      fact(facts, 'Name execution disposition', value.disposition);
      fact(facts, 'Name execution state', value.state);
      fact(facts, 'Name inference method', value.method);
      fact(facts, 'Root adoption hash', value.rootAdoptionHash);
      fact(facts, 'Independent source review hash', value.sourceReviewHash);
      fact(facts, 'Whole historical template hash', value.templateHash);
      fact(facts, 'Whole name controller hash', value.nameControllerHash);
      fact(facts, 'Source-qualified use', value.use);
      fact(facts, 'Whole historical template publication', value.templatePublication);
      fact(facts, 'Literal name controller publication', value.namePublication);
      fact(facts, 'Canonical Latin proof owner', value.canonicalProofOwner);
      fact(facts, 'Canonical Latin hash', value.canonicalLatinHash);
      fact(facts, 'Distinct named normative Latin hash', value.namedNormativeLatinHash);
      fact(facts, 'Independent conclusion control', value.separateConclusion);
      fact(facts, 'Name execution hold', value.unresolved.join('; '));
    }

    if (study.nameExecutionCoverage) {
      const node = section(overviewDetails, 'Finite name execution coverage', 'study-name-execution');
      const facts = T.el('dl', 'study-facts');
      fact(facts, 'Bound occurrences', study.nameExecutionCoverage.bound);
      fact(facts, 'Unresolved occurrences', study.nameExecutionCoverage.unresolved);
      fact(facts, 'Recovered historical named English', 0);
      node.appendChild(facts);
    }
    overview.appendChild(overviewDetails);

    const ordinaryDisclosures = [];
    attached.forEach(function (row) {
      const event = row.event;
      const host = row.host;
      const isOrdinary = event.kind === 'ordinary-element' || event.kind === 'ordinary-section';
      const node = T.el('aside', isOrdinary ? 'study-event is-ordinary-study' : 'study-event');
      node.dataset.studyEventId = event.id;
      const element = event.kind === 'ordinary-element' &&
        context.elements.get(event.id.replace(/^ordinary-element\//, ''));
      const heading = T.el('h3', null, 'Study notes for ' +
        (element && (element.name || element.latin_incipit) || spokenLabel(event, element)));
      const facts = T.el('dl', 'study-facts');
      fact(facts, 'Event', event.id);
      fact(facts, 'Kind', event.kind);
      fact(facts, 'Functional slot', event.semanticSlot);
      if (event.choice) {
        fact(facts, 'Choice state', event.choice.state);
        fact(facts, 'Chosen option', event.choice.option);
        fact(facts, 'Texts offered', event.choice.count);
        fact(facts, 'Choice basis', event.choice.basis);
      }
      if (event.seat) {
        fact(facts, 'Seat', event.seat.id);
        fact(facts, 'Placement', event.seat.placement);
        fact(facts, 'Seat region', event.seat.region);
        fact(facts, 'Seat basis', event.seat.basis);
        fact(facts, 'Seat source', event.seat.locus);
      }
      if (event.selected) {
        fact(facts, 'Selected material', event.selected.kind);
        fact(facts, 'Availability', event.selected.availability);
        fact(facts, 'Language', event.selected.language);
        fact(facts, 'Witness', event.selected.sourceId);
        fact(facts, 'Rights', event.selected.rights);
        fact(facts, 'Availability reason', event.selected.reason);
        fact(facts, 'Unavailable state', event.selected.unavailableState);
        fact(facts, 'Bible', event.selected.bible);
        fact(facts, 'Numbering', event.selected.numbering);
        fact(facts, 'Cycle', event.selected.cycle);
        fact(facts, 'Citations', event.selected.references &&
          event.selected.references.join('; '));
        fact(facts, 'Witness relation', event.selected.relation);
        fact(facts, 'Collation', event.selected.collation);
      }
      nameLabels(facts, event.nameExecutionFacts);
      executionLabels(facts, event.executionFacts);
      event.sourceHooks.forEach(function (hook) {
        fact(facts, 'Source record', hook.kind + ': ' + hook.id);
      });
      if (event.orationContext) {
        fact(facts, 'Unresolved prayer assembly', T.orationContextText(event.orationContext));
        fact(facts, 'Group source', event.orationContext.relation.locus);
      }
      (event.orationGroups || []).forEach(function (group) {
        fact(facts, 'Oration group', group.kind === 'inseparable' ? 'two inseparable prayers count as one' : 'one commemorated prayer');
        fact(facts, 'Conclusion', group.conclusion);
        fact(facts, 'Conclusion group', group.conclusion_group);
        fact(facts, 'Execution text', group.execution && group.execution.state);
        fact(facts, 'Group basis', group.locus);
        if (group.absent) fact(facts, 'Prayer owner', group.label + ': ' + group.absent);
        group.members.forEach(function (member) {
          fact(facts, 'Prayer owner', member.label);
          fact(facts, 'Prayer availability', member.selected && member.selected.availability);
          fact(facts, 'Prayer witness', member.selected && member.selected.sourceId);
          nameLabels(facts, member.nameExecutionFacts);
          executionLabels(facts, member.executionFacts);
        });
      });
      const held = sourceOf(event, context);
      const latin = held && held.owner.latin && held.owner.latin.provenance;
      if (latin) {
        fact(facts, 'Latin page checked', latin.verification_locator);
        fact(facts, 'Latin page source', latin.verification_source_id);
        fact(facts, 'Latin source passage', latin.source_id);
        fact(facts, 'Latin confidence', latin.provenance_confidence);
        fact(facts, 'Changes from the printed Latin', Array.isArray(latin.transformations)
          ? latin.transformations.join('; ') : latin.transformations);
      }
      if (held && held.proper.taken_from) fact(facts, 'Shared text source', held.proper.taken_from.citation);
      const lines = explain(T, event, context);
      if (isOrdinary) {
        const disclosure = T.el('details', 'study-event-disclosure');
        const summary = T.el('summary', 'study-event-summary');
        summary.appendChild(heading);
        disclosure.appendChild(summary);
        sentences(disclosure, lines);
        record(disclosure, facts);
        node.appendChild(disclosure);
        ordinaryDisclosures.push(disclosure);
      } else {
        node.appendChild(heading);
        sentences(node, lines);
        record(node, facts);
      }
      // Ordinary divisions are heading events. Keep their apparatus adjacent
      // so a heading never contains an aside or another heading.
      if (/^H[1-6]$/.test(host.tagName || '')) host.after(node);
      else host.appendChild(node);
    });
    if (ordinaryDisclosures.length) {
      const toolbar = T.el('div', 'study-overview-tools');
      const toggle = T.el('button', 'study-toggle-all', 'Expand study notes (' + ordinaryDisclosures.length + ')');
      toggle.type = 'button';
      if (typeof toggle.addEventListener === 'function') {
        toggle.addEventListener('click', function () {
          const expand = ordinaryDisclosures.some(function (one) { return !one.open; });
          ordinaryDisclosures.forEach(function (one) { one.open = expand; });
          toggle.textContent = (expand ? 'Collapse study notes (' : 'Expand study notes (') +
            ordinaryDisclosures.length + ')';
        });
      }
      toolbar.appendChild(toggle);
      overview.appendChild(toolbar);
    }
    fragment.insertBefore(overview, fragment.firstChild);
    return {
      fragment: fragment, contents: contents,
      semanticIds: contents.map(function (one) { return one.id; })
    };
  }

  return Object.freeze({
    SCHEMA: SCHEMA, project: project, attach: attach, sourcesOf: sourcesOf
  });
}));
