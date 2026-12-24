/* ===========================================================================
 * Shared semantic state for the liturgy readers
 * ===========================================================================
 *
 * This module is a contract, not a page. It has no DOM, storage, network,
 * calendar, or rendering dependency. Day and Propers adapters give it already
 * resolved repository data; it validates identity, coverage, choices, Compare
 * anchors, and legacy URL state without deriving a second liturgical answer.
 *
 * Both production readers load this contract. Their controllers remain
 * responsible for rendering and navigation, while this module supplies the
 * shared fail-closed state and canonical URL vocabulary they enforce.
 * ======================================================================== */

'use strict';

(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  else root.LiturgyReaderState = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  const STATE_SCHEMA = 'triptych-liturgy-reader-state/v1';
  const FIXTURE_SCHEMA = 'triptych-liturgy-reader-fixture/v1';
  const URL_SCHEMA = 'triptych-liturgy-url-state/v1';
  const ENTRANCES = Object.freeze(['day', 'propers']);
  const MODES = Object.freeze(['read', 'missal', 'study', 'compare']);
  const DEFAULT_BIBLE_ID = 'douay-rheims';
  const STATE_FIELDS = Object.freeze([
    'schema', 'entrance', 'civilDate', 'edition', 'calendar', 'formulary', 'browse',
    'bible', 'languages', 'selectedReadableFormulary', 'requestedMode', 'options',
    'apparatus', 'form', 'cycle', 'alternative', 'properChoices', 'orationMass', 'orationTerritory', 'semanticLocation', 'sourceHooks', 'observance',
    'coverage', 'unresolvedChoices', 'explicitAbsences', 'comparison', 'textDisplay', 'scriptureCompanion'
  ]);

  const COVERAGE_STATES = Object.freeze(['supported', 'unsupported', 'unavailable', 'absent']);
  const COVERAGE_COMPLETENESS = Object.freeze(['complete', 'partial']);
  const COVERAGE_REASONS = Object.freeze([
    'partial-recension',
    'unsupported-date',
    'unsupported-object',
    'text-not-held',
    'text-withheld',
    'ordinary-missing',
    'translation-missing',
    'language-missing',
    'unresolved-choice',
    'unresolved-citation',
    'ordinary-placement-unavailable',
    'semantic-absence'
  ]);
  const COVERAGE_REASON_STATES = Object.freeze({
    supported: Object.freeze([
      'partial-recension', 'text-not-held', 'text-withheld', 'translation-missing',
      'language-missing', 'unresolved-choice', 'unresolved-citation'
    ]),
    unsupported: Object.freeze([
      'unsupported-date', 'unsupported-object', 'ordinary-missing',
      'ordinary-placement-unavailable'
    ]),
    unavailable: Object.freeze([
      'text-not-held', 'text-withheld', 'translation-missing',
      'language-missing', 'unresolved-citation'
    ]),
    absent: Object.freeze(['semantic-absence'])
  });

  const DAY_KEYS = Object.freeze([
    'date', 'missal', 'bible', 'orations', 'why', 'ordinary',
    'ordinary-lang', 'rubrics', 'mass', 'form', 'translation-witness', 'mode', 'location', 'text-display', 'scripture-companion',
    'compare', 'peer-missal', 'territory', 'proper-choices', 'oration-mass', 'oration-territory',
    'source-notes', 'sprinkling', 'low-mass-prayers', 'epiphany', 'ascension', 'corpus-christi', 'memorials',
    'peer-mass', 'peer-form'
  ]);
  // What the reader keeps where the calendar leaves it to the place or to the
  // celebrant. The first value is the calendar's own.
  const OBSERVANCES = Object.freeze({
    epiphany: Object.freeze(['january-6', 'sunday']), ascension: Object.freeze(['thursday', 'sunday']),
    'corpus-christi': Object.freeze(['thursday', 'sunday']), memorials: Object.freeze(['weekday', 'memorial', 'ask'])
  });
  // Two parts that only some Masses have, shown when the reader asks.
  const OCCASIONS = Object.freeze([['sprinkling', 'sprinkling'], ['low-mass-prayers', 'lowMassPrayers']]);
  const PROPERS_KEYS = Object.freeze([
    'missal', 'type', 'mass', 'bible', 'orations',
    'form', 'cycle', 'alternative', 'translation-witness', 'mode', 'location', 'text-display', 'scripture-companion',
    'ordinary-lang', 'compare', 'peer-orations', 'peer-cycle', 'peer-alternative', 'peer-witness', 'peer-bible', 'proper-choices',
    'rubrics', 'source-notes'
  ]);
  const URL_INVENTORY = Object.freeze({
    day: Object.freeze({
      hash: Object.freeze(DAY_KEYS.concat(['eucharistic-prayer'])),
      dynamicHash: Object.freeze(['eucharistic-prayer']),
      query: Object.freeze(['data'])
    }),
    propers: Object.freeze({
      hash: Object.freeze(PROPERS_KEYS.concat([
        'penitential-act', 'creed', 'eucharistic-prayer'
      ])),
      dynamicHash: Object.freeze(['penitential-act', 'creed', 'eucharistic-prayer']),
      query: Object.freeze(['data', 'missals'])
    })
  });
  const CANONICAL_ROUTES = Object.freeze({
    day: Object.freeze({ canonical: 'day.html', legacy: Object.freeze(['day-reader.html']) }),
    propers: Object.freeze({ canonical: 'index.html', legacy: Object.freeze(['propers-reader.html']) })
  });

  function has(object, key) {
    return Object.prototype.hasOwnProperty.call(object || {}, key);
  }

  function object(value) {
    return value && typeof value === 'object' && !Array.isArray(value);
  }

  function nonempty(value) {
    return typeof value === 'string' && value.length > 0;
  }

  function strictDate(value) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(value || '')) return false;
    const stamp = Date.parse(value + 'T00:00:00Z');
    return !Number.isNaN(stamp) && new Date(stamp).toISOString().slice(0, 10) === value;
  }

  /** Replace only a known retained reader basename; preserve its directory. */
  function canonicalRoute(entrance, pathname) {
    if (ENTRANCES.indexOf(entrance) < 0) throw new Error('entrance must be day or propers');
    const route = CANONICAL_ROUTES[entrance];
    const path = String(pathname || '');
    const slash = path.lastIndexOf('/');
    const directory = slash >= 0 ? path.slice(0, slash + 1) : '';
    const basename = slash >= 0 ? path.slice(slash + 1) : path;
    if (basename === route.canonical || route.legacy.indexOf(basename) >= 0) {
      return directory + route.canonical;
    }
    return path;
  }

  function issue(code, path, message, source) {
    return { code: code, path: path, message: message, source: source || null };
  }

  function assertIdentity(errors, value, path) {
    if (!object(value) || !nonempty(value.id)) {
      errors.push(issue('required-identity', path, path + ' must carry a stable id'));
    }
    if (object(value) && (has(value, 'label') || has(value, 'name'))) {
      errors.push(issue(
        'display-label-is-not-identity', path,
        path + ' may not encode a translated display label as identity'
      ));
    }
  }

  function validateSourceHook(value, path) {
    if (!object(value) || !nonempty(value.kind) || !nonempty(value.id)) {
      return [issue(
        'source-hook', path,
        'source and provenance hooks need stable kind and id fields'
      )];
    }
    return [];
  }

  function validateSourceHooks(value, path, required) {
    if (!Array.isArray(value)) {
      return required || value !== undefined
        ? [issue('source-hooks-array', path, 'source hooks must be an array')]
        : [];
    }
    const errors = [];
    value.forEach(function (hook, index) {
      errors.push.apply(errors, validateSourceHook(hook, path + '[' + index + ']'));
    });
    return errors;
  }

  function validateExplicitAbsence(value, path) {
    const at = path || 'explicitAbsence';
    const errors = [];
    if (!object(value) || value.kind !== 'explicit-semantic-absence') {
      return [issue(
        'explicit-absence-kind', at,
        'an explicit absence must use the explicit-semantic-absence discriminant'
      )];
    }
    if (!nonempty(value.scope)) {
      errors.push(issue('explicit-absence-scope', at + '.scope', 'explicit absence needs a scope'));
    }
    if (!nonempty(value.repositoryTerm)) {
      errors.push(issue(
        'explicit-absence-term', at + '.repositoryTerm',
        'explicit absence must retain the repository-owned absence term'
      ));
    }
    if (!nonempty(value.reason) && !nonempty(value.value)) {
      errors.push(issue(
        'explicit-absence-reason', at,
        'explicit absence must retain a stable reason or source value'
      ));
    }
    return errors;
  }

  function validateSemanticSlot(value, path) {
    const at = path || 'semanticSlot';
    if (!object(value) || (value.state !== 'mapped' && value.state !== 'edition-local-unmapped')) {
      return [issue(
        'semantic-slot-state', at,
        'semantic slot must be mapped or explicitly edition-local and unmapped'
      )];
    }
    const errors = [];
    if (value.state === 'mapped') {
      assertIdentity(errors, value.identity, at + '.identity');
    } else if (!nonempty(value.reason)) {
      errors.push(issue(
        'semantic-slot-unmapped-reason', at + '.reason',
        'an unmapped edition-local slot must state why it has no cross-edition identity'
      ));
    }
    if (has(value, 'label') || has(value, 'name')) {
      errors.push(issue(
        'semantic-slot-label', at,
        'translated or display labels may not be semantic slot identity'
      ));
    }
    return errors;
  }

  function validateSelectedMaterial(value, path) {
    const at = path || 'selected';
    const errors = [];
    if (!object(value) || !nonempty(value.kind)) {
      return [issue('selected-material', at, 'selected material needs a typed kind')];
    }
    if (['held', 'unavailable', 'absent', 'choice-required'].indexOf(value.availability) < 0) {
      errors.push(issue(
        'selected-availability', at + '.availability',
        'selected material needs typed availability'
      ));
    }
    if (value.availability === 'unavailable') {
      if (has(value, 'text') && value.text !== null) {
        errors.push(issue(
          'selected-unavailable-text', at + '.text',
          'unavailable selected material may not carry text'
        ));
      }
      if (has(value, 'sourceId') && value.sourceId !== null) {
        errors.push(issue(
          'selected-unavailable-source', at + '.sourceId',
          'unavailable selected material may not claim a held source identity'
        ));
      }
      if (has(value, 'source') && value.source !== null) {
        errors.push(issue(
          'selected-unavailable-source', at + '.source',
          'unavailable selected material may not claim a held source identity'
        ));
      }
      if (value.held === true) {
        errors.push(issue(
          'selected-unavailable-held', at + '.held',
          'unavailable selected material may not be marked held'
        ));
      }
    }
    if (value.availability === 'choice-required' &&
        ((has(value, 'text') && value.text !== null) ||
         (has(value, 'sourceId') && value.sourceId !== null) ||
         (has(value, 'source') && value.source !== null))) {
      errors.push(issue(
        'selected-choice-material', at,
        'choice-required material may not expose text or a selected source identity'
      ));
    }
    if (!has(value, 'rights')) {
      errors.push(issue(
        'selected-rights', at + '.rights',
        'selected material must assert rights identity or explicit null'
      ));
    } else if (value.rights !== null && !nonempty(value.rights)) {
      errors.push(issue('selected-rights-id', at + '.rights', 'rights identity must be stable'));
    }
    if (has(value, 'scriptureComponents')) {
      const components = value.scriptureComponents;
      if (['composed', 'incipit-only', 'absent'].indexOf(value.kind) < 0 ||
          !object(components) ||
          Object.keys(components).sort().join('|') !== 'bible|numbering|references|unresolved' ||
          (components.bible !== null && !nonempty(components.bible)) ||
          (components.numbering !== null && !nonempty(components.numbering)) ||
          !Array.isArray(components.references) ||
          components.references.some(function (one) { return !nonempty(one); }) ||
          !Array.isArray(components.unresolved) ||
          components.unresolved.some(function (one) {
            return !object(one) || Object.keys(one).sort().join('|') !== 'reason|reference' ||
              !nonempty(one.reference) || !nonempty(one.reason) ||
              components.references.indexOf(one.reference) < 0;
          })) {
        errors.push(issue(
          'selected-scripture-components', at + '.scriptureComponents',
          'mixed-body scripture components must be text-free references separate from body availability'
        ));
      }
    }
    if (value.kind === 'cycle-alternatives') {
      if (value.availability !== 'choice-required' || value.cycle !== null) {
        errors.push(issue(
          'selected-cycle-choice', at,
          'cycle alternatives must remain an unselected choice-required result'
        ));
      }
      if (has(value, 'selected') || has(value, 'default')) {
        errors.push(issue(
          'selected-cycle-order-default', at,
          'cycle alternatives may not carry an incidental selection or default'
        ));
      }
      if (!Array.isArray(value.alternatives) || value.alternatives.length < 2) {
        errors.push(issue(
          'selected-cycle-alternatives', at + '.alternatives',
          'multiple held cycles require at least two structured alternatives'
        ));
      } else {
        const ids = [];
        value.alternatives.forEach(function (alternative, index) {
          const alternativePath = at + '.alternatives[' + index + ']';
          if (!object(alternative) || !nonempty(alternative.id) ||
              !nonempty(alternative.cycle) || alternative.id !== alternative.cycle) {
            errors.push(issue(
              'selected-cycle-alternative-id', alternativePath,
              'each cycle alternative needs one matching stable id and cycle code'
            ));
          } else ids.push(alternative.id);
          if (object(alternative) &&
              (has(alternative, 'selected') || has(alternative, 'default'))) {
            errors.push(issue(
              'selected-cycle-alternative-default', alternativePath,
              'a cycle alternative may not carry an incidental selection or default'
            ));
          }
          if (!object(alternative) || !object(alternative.material) ||
              alternative.material.kind === 'cycle-alternatives') {
            errors.push(issue(
              'selected-cycle-alternative-material', alternativePath + '.material',
              'each cycle alternative must retain one concrete selected material result'
            ));
          } else {
            errors.push.apply(
              errors,
              validateSelectedMaterial(alternative.material, alternativePath + '.material')
            );
            if (alternative.material.cycle !== alternative.cycle) {
              errors.push(issue(
                'selected-cycle-alternative-cycle', alternativePath + '.material.cycle',
                'the concrete material must retain its alternative cycle code'
              ));
            }
          }
          if (object(alternative)) {
            errors.push.apply(errors, validateSourceHooks(
              alternative.sourceHooks, alternativePath + '.sourceHooks', true
            ));
          }
        });
        if (new Set(ids).size !== ids.length) {
          errors.push(issue(
            'selected-cycle-alternative-duplicate', at + '.alternatives',
            'cycle alternative ids must be unique'
          ));
        }
      }
    } else if (value.kind === 'scripture') {
      if (!nonempty(value.bible)) {
        errors.push(issue('selected-bible', at + '.bible', 'scripture selection needs a Bible id'));
      }
      if (!Array.isArray(value.references) || !value.references.length ||
          value.references.some(function (one) { return !nonempty(one); })) {
        errors.push(issue(
          'selected-references', at + '.references',
          'scripture selection needs stable references'
        ));
      }
    } else if (value.kind === 'composed') {
      if (!nonempty(value.language) || typeof value.missing !== 'boolean') {
        errors.push(issue(
          'selected-composed', at,
          'composed selection needs a language and explicit missing flag'
        ));
      }
      if (value.availability === 'unavailable' &&
          (value.missing !== true || value.held !== false || !nonempty(value.reason))) {
        errors.push(issue(
          'selected-composed-unavailable', at,
          'unavailable composed material must be unheld, missing, and state a stable reason'
        ));
      }
      if ((value.availability === 'held' || value.availability === 'choice-required') &&
          value.missing !== false) {
        errors.push(issue(
          'selected-composed-missing', at + '.missing',
          'held or choice-required composed material is not a missing-text result'
        ));
      }
      if (value.availability === 'choice-required' &&
          (!Array.isArray(value.unresolvedWitnesses) || value.unresolvedWitnesses.length < 2)) {
        errors.push(issue(
          'selected-witness-choice', at + '.unresolvedWitnesses',
          'choice-required translation needs at least two stable witnesses'
        ));
      }
    } else if (value.kind === 'incipit-only') {
      if (!nonempty(value.language)) {
        errors.push(issue('selected-incipit-language', at + '.language', 'incipit needs a language'));
      }
    } else if (value.kind === 'absent') {
      if (!nonempty(value.reason) || value.availability !== 'absent') {
        errors.push(issue('selected-absence', at, 'absent material needs an absence reason'));
      }
    } else if (value.kind === 'ordinary-text') {
      if (!nonempty(value.language)) {
        errors.push(issue('selected-ordinary-language', at + '.language', 'Ordinary text needs a language'));
      }
      if (value.availability === 'choice-required' &&
          (!Array.isArray(value.unresolvedWitnesses) || value.unresolvedWitnesses.length < 2)) {
        errors.push(issue(
          'selected-ordinary-witness-choice', at + '.unresolvedWitnesses',
          'choice-required Ordinary text needs at least two stable witnesses'
        ));
      }
    } else {
      errors.push(issue('selected-kind', at + '.kind', 'unknown selected material kind'));
    }
    return errors;
  }

  function validateCoverage(value, path) {
    const errors = [];
    const at = path || 'coverage';
    if (!object(value)) return [issue('coverage-object', at, at + ' must be an object')];
    if (COVERAGE_STATES.indexOf(value.state) < 0) {
      errors.push(issue('coverage-state', at + '.state', 'unknown coverage state'));
    }
    if (!nonempty(value.scope)) {
      errors.push(issue('coverage-scope', at + '.scope', 'coverage must name its scope'));
    }
    if (value.state === 'supported') {
      if (COVERAGE_COMPLETENESS.indexOf(value.completeness) < 0) {
        errors.push(issue(
          'coverage-completeness', at + '.completeness',
          'supported coverage must be complete or partial'
        ));
      }
    } else if (has(value, 'completeness')) {
      errors.push(issue(
        'coverage-completeness-state', at + '.completeness',
        'only supported coverage has a completeness measure'
      ));
    }
    if (!Array.isArray(value.reasons)) {
      errors.push(issue('coverage-reasons', at + '.reasons', 'coverage reasons must be an array'));
    } else {
      value.reasons.forEach(function (reason, index) {
        if (!object(reason) || COVERAGE_REASONS.indexOf(reason.kind) < 0) {
          errors.push(issue(
            'coverage-reason', at + '.reasons[' + index + ']',
            'coverage reason must use the closed repository-facing vocabulary'
          ));
        }
      });
      if ((value.state !== 'supported' || value.completeness === 'partial') &&
          value.reasons.length === 0) {
        errors.push(issue(
          'coverage-reason-required', at + '.reasons',
          'partial, unsupported, unavailable, and absent coverage must state why'
        ));
      }
      const reasonKinds = value.reasons.map(function (one) { return one && one.kind; });
      if (value.state === 'supported' && value.completeness === 'complete' && reasonKinds.length) {
        errors.push(issue(
          'coverage-complete-reasons', at + '.reasons',
          'complete supported coverage may not carry an incompleteness reason'
        ));
      }
      const allowed = COVERAGE_REASON_STATES[value.state] || [];
      if (reasonKinds.some(function (kind) { return allowed.indexOf(kind) < 0; })) {
        errors.push(issue(
          'coverage-reason-state', at + '.reasons',
          'coverage reasons must agree with the coverage state'
        ));
      }
    }
    return errors;
  }

  function coverage(state, scope, completeness, reasons, details) {
    const value = Object.assign({
      state: state,
      scope: scope,
      reasons: reasons || []
    }, details || {});
    if (completeness) value.completeness = completeness;
    const errors = validateCoverage(value);
    if (errors.length) throw new Error(errors.map((one) => one.message).join('; '));
    return value;
  }

  function validateUnresolvedChoice(value, path) {
    const errors = [];
    const at = path || 'unresolvedChoice';
    if (!object(value) || value.kind !== (value.id === 'calendar-reading'
      ? 'unresolved-reading-choice' : 'unresolved-authorized-choice')) {
      return [issue('choice-kind', at, 'choice kind must match its purpose')];
    }
    if (!nonempty(value.id)) errors.push(issue('choice-id', at + '.id', 'choice needs an id'));
    if (!nonempty(value.reason)) {
      errors.push(issue('choice-reason', at + '.reason', 'open choice must state why it is open'));
    }
    if (!Array.isArray(value.options) || value.options.length < 2) {
      errors.push(issue('choice-options', at + '.options', 'open choice needs at least two options'));
    } else {
      const ids = [];
      value.options.forEach(function (option, index) {
        const optionPath = at + '.options[' + index + ']';
        if (!object(option) || !nonempty(option.id)) {
          errors.push(issue('choice-option-id', optionPath, 'choice option needs a stable id'));
        } else ids.push(option.id);
        if (object(option)) {
          assertIdentity(errors, option.identity, optionPath + '.identity');
          errors.push.apply(errors, validateSourceHooks(
            option.sourceHooks, optionPath + '.sourceHooks', true
          ));
        }
        if (object(option) && (has(option, 'default') || has(option, 'selected'))) {
          errors.push(issue(
            'choice-order-default', optionPath,
            'a coequal unresolved option may not carry an incidental default or selection'
          ));
        }
      });
      if (new Set(ids).size !== ids.length) {
        errors.push(issue('choice-option-duplicate', at + '.options', 'choice option ids must be unique'));
      }
    }
    if (has(value, 'selected') || has(value, 'default')) {
      errors.push(issue(
        'choice-selected', at,
        'an unresolved choice may not be selected by array, manifest, DOM, or source order'
      ));
    }
    errors.push.apply(errors, validateSourceHooks(value.sourceHooks, at + '.sourceHooks', true));
    return errors;
  }

  function unresolvedChoice(id, reason, options, hooks) {
    const value = {
      kind: id === 'calendar-reading' ? 'unresolved-reading-choice' : 'unresolved-authorized-choice',
      id: id,
      reason: reason,
      options: (options || []).map(function (one) {
        return Object.assign({}, one, {
          identity: one.identity || null,
          sourceHooks: one.sourceHooks || []
        });
      }),
      sourceHooks: hooks || []
    };
    const errors = validateUnresolvedChoice(value);
    if (errors.length) throw new Error(errors.map((one) => one.message).join('; '));
    return value;
  }

  /* Resolve only an explicit answer or a source-declared deterministic one.
   * There is deliberately no options[0] path in this function. */
  function resolveAuthorizedChoice(value, requestedId, deterministicId) {
    const errors = validateUnresolvedChoice(value);
    if (errors.length) return { ok: false, errors: errors };
    const requestedWasSupplied = arguments.length >= 2 && requestedId !== undefined && requestedId !== null;
    const deterministicWasSupplied = arguments.length >= 3 &&
      deterministicId !== undefined && deterministicId !== null;
    if (value.kind === 'unresolved-reading-choice' && deterministicWasSupplied) {
      return { ok: false, errors: [issue('choice-reading-only', 'choice', 'an unsettled calendar requires an explicit reading selection')] };
    }
    const wanted = requestedWasSupplied ? requestedId : (deterministicWasSupplied ? deterministicId : null);
    if (!requestedWasSupplied && !deterministicWasSupplied) {
      return { ok: true, unresolved: value, selected: null };
    }
    const found = value.options.find(function (one) { return one.id === wanted; });
    if (!found) {
      return {
        ok: false,
        errors: [issue('choice-option-invalid', 'choice', 'the requested authorized option is not held')]
      };
    }
    return { ok: true, unresolved: null, selected: found };
  }

  function validateComparison(value, entrance, path) {
    const errors = [];
    const at = path || 'comparison';
    if (!object(value)) return [issue('comparison-object', at, 'comparison must be an object')];
    if (ENTRANCES.indexOf(entrance) < 0) {
      return [issue('comparison-entrance', at, 'comparison entrance must be day or propers')];
    }
    if (!nonempty(value.dimension)) {
      errors.push(issue('comparison-dimension', at + '.dimension', 'comparison needs a dimension'));
    }
    if (!Array.isArray(value.sides) || value.sides.length < 2) {
      errors.push(issue('comparison-sides', at + '.sides', 'comparison needs at least two sides'));
    } else {
      const sideIds = [];
      value.sides.forEach(function (side, index) {
        const sidePath = at + '.sides[' + index + ']';
        if (!object(side) || !nonempty(side.id)) {
          errors.push(issue(
            'comparison-side-id', sidePath + '.id',
            'each comparison side needs a stable id'
          ));
        } else sideIds.push(side.id);
        assertIdentity(errors, side && side.edition, sidePath + '.edition');
        if (value.dimension === 'bible-edition') {
          assertIdentity(errors, side && side.bible, sidePath + '.bible');
          if (!side || !object(side.bible) || !has(side.bible, 'numbering') ||
              side.bible.numbering !== null && !nonempty(side.bible.numbering)) {
            errors.push(issue('comparison-bible-numbering', sidePath + '.bible',
              'each Bible rendering needs its declared numbering identity or null'));
          }
        }
        if (entrance === 'day') {
          assertIdentity(errors, side && side.calendar, sidePath + '.calendar');
        } else {
          assertIdentity(errors, side && side.formulary, sidePath + '.formulary');
        }
      });
      if (new Set(sideIds).size !== sideIds.length) {
        errors.push(issue(
          'comparison-side-id-duplicate', at + '.sides',
          'comparison side ids must be unique'
        ));
      }
    }
    const anchor = value.anchor;
    if (!object(anchor)) {
      errors.push(issue('comparison-anchor', at + '.anchor', 'comparison needs an anchor'));
    } else if (entrance === 'day') {
      if (!strictDate(anchor.civilDate)) {
        errors.push(issue('day-compare-date', at + '.anchor.civilDate', 'Day Compare fixes a civil date'));
      }
      if (!nonempty(anchor.territorialContext)) {
        errors.push(issue(
          'day-compare-territory', at + '.anchor.territorialContext',
          'Day Compare fixes an explicitly selected territorial context'
        ));
      }
    } else {
      if (!nonempty(anchor.correspondingFormulary)) {
        errors.push(issue(
          'propers-compare-formulary', at + '.anchor.correspondingFormulary',
          'Propers Compare fixes a corresponding formulary identity'
        ));
      }
      if (has(anchor, 'civilDate')) {
        errors.push(issue(
          'propers-compare-date', at + '.anchor.civilDate',
          'Propers Compare is independent of a civil date'
        ));
      }
    }
    return errors;
  }

  function validateReaderState(value) {
    const errors = [];
    if (!object(value)) return { ok: false, errors: [issue('state-object', '', 'state must be an object')] };
    Object.keys(value).forEach(function (key) {
      if (STATE_FIELDS.indexOf(key) < 0) {
        errors.push(issue(
          'state-field', key,
          'unknown v1 reader-state fields are not an extension mechanism'
        ));
      }
    });
    if (value.schema !== STATE_SCHEMA) {
      errors.push(issue('state-schema', 'schema', 'reader state must use ' + STATE_SCHEMA));
    }
    if (ENTRANCES.indexOf(value.entrance) < 0) {
      errors.push(issue('entrance', 'entrance', 'entrance must be explicit: day or propers'));
      return { ok: false, errors: errors };
    }
    assertIdentity(errors, value.edition, 'edition');
    if (has(value, 'requestedMode') && value.requestedMode !== null &&
        MODES.indexOf(value.requestedMode) < 0) {
      errors.push(issue('mode', 'requestedMode', 'unknown reader mode'));
    }
    if (has(value, 'textDisplay') && !['selected', 'latin-and-selected'].includes(value.textDisplay)) {
      errors.push(issue('text-display', 'textDisplay', 'unknown prayer text presentation'));
    }
    if (has(value, 'scriptureCompanion')) {
      assertIdentity(errors, value.scriptureCompanion, 'scriptureCompanion');
      if (object(value.scriptureCompanion) &&
          Object.keys(value.scriptureCompanion).some(function (key) {
            return ['id', 'numbering'].indexOf(key) < 0;
          })) errors.push(issue('scripture-companion', 'scriptureCompanion', 'unknown companion field'));
      if (object(value.scriptureCompanion) && !has(value.scriptureCompanion, 'numbering')) {
        errors.push(issue('scripture-companion-numbering', 'scriptureCompanion.numbering',
          'a companion states its edition numbering explicitly'));
      }
      if (object(value.scriptureCompanion) && has(value.scriptureCompanion, 'numbering') &&
          value.scriptureCompanion.numbering !== null && !nonempty(value.scriptureCompanion.numbering)) {
        errors.push(issue('scripture-companion-numbering', 'scriptureCompanion.numbering',
          'Bible numbering must be a stable code or explicit null'));
      }
    }
    if (has(value, 'bible')) assertIdentity(errors, value.bible, 'bible');
    if (object(value.bible) && has(value.bible, 'numbering') &&
        value.bible.numbering !== null && !nonempty(value.bible.numbering)) {
      errors.push(issue(
        'bible-numbering', 'bible.numbering',
        'Bible numbering must be a stable code or explicit null'
      ));
    }
    if (has(value, 'languages') && !object(value.languages)) {
      errors.push(issue('languages-object', 'languages', 'language selections must be an object'));
    } else if (object(value.languages)) {
      const languageKeys = [
        'original', 'translation', 'translationWitness', 'orations',
        'ordinary', 'ordinaryWitness'
      ];
      Object.keys(value.languages).forEach(function (key) {
        if (languageKeys.indexOf(key) < 0) {
          errors.push(issue(
            'language-field', 'languages.' + key,
            'unknown language or witness selection field'
          ));
        }
        if (!nonempty(value.languages[key])) {
          errors.push(issue(
            'language-selection', 'languages.' + key,
            'language and witness selections must be stable nonempty codes'
          ));
        }
      });
    }
    if (has(value, 'options') && !object(value.options)) {
      errors.push(issue('options-object', 'options', 'legitimate options must be an object'));
    } else if (object(value.options)) {
      if (has(value.options, 'ordinary') && typeof value.options.ordinary !== 'boolean') {
        errors.push(issue('ordinary-option', 'options.ordinary', 'Ordinary selection must be boolean'));
      }
      if (has(value.options, 'legitimate') && !object(value.options.legitimate)) {
        errors.push(issue(
          'legitimate-options-object', 'options.legitimate',
          'edition-qualified legitimate options must be keyed data'
        ));
      } else if (object(value.options.legitimate)) {
        Object.keys(value.options.legitimate).forEach(function (key) {
          if (!nonempty(key) || !nonempty(value.options.legitimate[key])) {
            errors.push(issue(
              'legitimate-option-id', 'options.legitimate.' + key,
              'legitimate option groups and selections need stable ids'
            ));
          }
        });
      }
    }
    if (has(value, 'cycle') && value.cycle !== null && !nonempty(value.cycle)) {
      errors.push(issue('cycle-id', 'cycle', 'cycle must be a stable code or explicit null'));
    }
    if (has(value, 'form') && !nonempty(value.form)) {
      errors.push(issue('form-id', 'form', 'form must be a stable nonempty id when supplied'));
    }
    if (has(value, 'orationMass') && (value.entrance !== 'day' ||
        typeof value.orationMass !== 'string' || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(value.orationMass))) {
      errors.push(issue('oration-mass', 'orationMass',
        'a prayer selection must name one exact Mass on the Day entrance'));
    }
    if (has(value, 'orationTerritory') && (!value.orationMass ||
        typeof value.orationTerritory !== 'string' || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(value.orationTerritory))) {
      errors.push(issue('oration-territory', 'orationTerritory',
        'a territorial prayer selection requires its explicit Mass and exact branch'));
    }
    if (has(value, 'alternative') && value.alternative !== null) {
      assertIdentity(errors, value.alternative, 'alternative');
    } else if (has(value, 'alternative')) {
      errors.push(issue(
        'alternative-identity', 'alternative',
        'an explicitly present alternative must carry a stable identity'
      ));
    }
    if (has(value, 'properChoices') && (!object(value.properChoices) ||
        !Object.keys(value.properChoices).length ||
        Object.keys(value.properChoices).some(function (key) {
          return !/^proper-choice\/[^/]+\/[^/]+\/[^/]+\/[^/]+$/.test(key) ||
            typeof value.properChoices[key] !== 'string' ||
            !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(value.properChoices[key]);
        }))) {
      errors.push(issue('proper-choices', 'properChoices',
        'Proper choices require exact edition-qualified group ids and stable option ids'));
    }
    if (has(value, 'properChoices') && value.entrance === 'propers' && !value.formulary) {
      errors.push(issue('proper-choices-formulary', 'properChoices',
        'explicit Proper choices require an exact formulary'));
    }
    if (has(value, 'selectedReadableFormulary')) {
      assertIdentity(errors, value.selectedReadableFormulary, 'selectedReadableFormulary');
    }
    if (has(value, 'semanticLocation') &&
        (!object(value.semanticLocation) || !nonempty(value.semanticLocation.eventId))) {
      errors.push(issue(
        'semantic-location', 'semanticLocation',
        'semantic location must name a stable event id'
      ));
    }
    if (has(value, 'apparatus')) {
      if (!object(value.apparatus)) {
        errors.push(issue('apparatus-object', 'apparatus', 'apparatus must be an object'));
      } else {
        Object.keys(value.apparatus).forEach(function (key) {
          if (['why', 'rubrics', 'sourceNotes', 'sprinkling', 'lowMassPrayers'].indexOf(key) < 0) {
            errors.push(issue(
              'apparatus-field', 'apparatus.' + key,
              'unknown v1 apparatus field'
            ));
          } else if (typeof value.apparatus[key] !== 'boolean') {
            errors.push(issue(
              'apparatus-boolean', 'apparatus.' + key,
              'apparatus disclosure selections must be booleans'
            ));
          }
        });
      }
    }
    if (has(value, 'observance')) {
      if (value.entrance !== 'day' || !object(value.observance)) {
        errors.push(issue('observance-object', 'observance', 'observances belong to the Day entrance'));
      } else Object.keys(value.observance).forEach(function (key) {
        if (!has(OBSERVANCES, key) || OBSERVANCES[key].indexOf(value.observance[key]) < 0) {
          errors.push(issue('observance-field', 'observance.' + key, 'unknown observance or value'));
        }
      });
    }
    if (has(value, 'sourceHooks')) {
      errors.push.apply(errors, validateSourceHooks(value.sourceHooks, 'sourceHooks', true));
    }
    if (value.entrance === 'day') {
      if (!strictDate(value.civilDate)) {
        errors.push(issue('day-date', 'civilDate', 'Day state requires a real civil date'));
      }
      assertIdentity(errors, value.calendar, 'calendar');
      if (object(value.calendar) && has(value.calendar, 'territory') &&
          value.calendar.territory !== null) {
        assertIdentity(errors, value.calendar.territory, 'calendar.territory');
      }
      if (object(value.calendar) && has(value.calendar, 'locality') &&
          value.calendar.locality !== null) {
        assertIdentity(errors, value.calendar.locality, 'calendar.locality');
      }
      if (has(value, 'browse')) {
        errors.push(issue('day-browse', 'browse', 'Day state is date-resolved, not a browse entry'));
      }
      if (has(value, 'formulary')) {
        errors.push(issue(
          'day-formulary', 'formulary',
          'Day may select only a resolved readable formulary, not a Propers formulary identity'
        ));
      }
      if (has(value, 'form') && !has(value, 'selectedReadableFormulary')) {
        errors.push(issue(
          'day-form-mass', 'form',
          'a Day form requires an exact selected readable formulary'
        ));
      }
    } else {
      if (has(value, 'civilDate') && value.civilDate !== null) {
        errors.push(issue('propers-date', 'civilDate', 'Propers state is calendar-independent'));
      }
      if (has(value, 'browse') &&
          (!object(value.browse) || value.browse.kind !== 'browse-entry')) {
        errors.push(issue(
          'propers-browse', 'browse',
          'Propers browse state must be the explicit browse-entry sentinel'
        ));
      }
      if (has(value, 'browse') && has(value, 'formulary')) {
        errors.push(issue(
          'propers-entry-exclusive', 'browse',
          'Propers browse and formulary entries are mutually exclusive'
        ));
      }
      if (has(value, 'calendar')) {
        errors.push(issue(
          'propers-calendar', 'calendar',
          'Propers state is independent of a calendar result'
        ));
      }
      if (has(value, 'selectedReadableFormulary')) {
        errors.push(issue(
          'propers-readable-formulary', 'selectedReadableFormulary',
          'a selected readable Day formulary is not Propers entrance state'
        ));
      }
      if (has(value, 'form') && (!has(value, 'formulary') || has(value, 'browse'))) {
        errors.push(issue(
          'propers-form-mass', 'form',
          'a Propers form requires an exact selected formulary and is invalid at browse entry'
        ));
      }
      if (!has(value, 'browse') && (!object(value.formulary) || !nonempty(value.formulary.id))) {
        errors.push(issue(
          'propers-formulary', 'formulary',
          'Propers requires an edition-qualified formulary or an explicit browse entry'
        ));
      } else if (!has(value, 'browse')) {
        assertIdentity(errors, value.formulary, 'formulary');
        if (has(value.formulary, 'type') && !nonempty(value.formulary.type)) {
          errors.push(issue(
            'formulary-type', 'formulary.type',
            'formulary type must be a stable code when supplied'
          ));
        }
      }
    }
    if (has(value, 'coverage') && !Array.isArray(value.coverage)) {
      errors.push(issue('coverage-array', 'coverage', 'coverage must be an array'));
    } else {
      (value.coverage || []).forEach(function (one, index) {
        errors.push.apply(errors, validateCoverage(one, 'coverage[' + index + ']'));
      });
    }
    if (has(value, 'unresolvedChoices') && !Array.isArray(value.unresolvedChoices)) {
      errors.push(issue(
        'unresolved-choices-array', 'unresolvedChoices',
        'unresolved choices must be an array'
      ));
    } else {
      (value.unresolvedChoices || []).forEach(function (one, index) {
        errors.push.apply(errors, validateUnresolvedChoice(one, 'unresolvedChoices[' + index + ']'));
      });
    }
    if (has(value, 'explicitAbsences') && !Array.isArray(value.explicitAbsences)) {
      errors.push(issue(
        'explicit-absences-array', 'explicitAbsences',
        'explicit absences must be a typed array'
      ));
    } else {
      (value.explicitAbsences || []).forEach(function (one, index) {
        errors.push.apply(
          errors, validateExplicitAbsence(one, 'explicitAbsences[' + index + ']')
        );
      });
    }
    if (has(value, 'comparison') && value.comparison !== null) {
      errors.push.apply(errors, validateComparison(value.comparison, value.entrance));
      if (value.entrance === 'day' && object(value.comparison.anchor) &&
          value.comparison.anchor.civilDate !== value.civilDate) {
        errors.push(issue(
          'day-compare-state-date', 'comparison.anchor.civilDate',
          'Day Compare anchor must equal the reader state civil date'
        ));
      }
      const sides = value.comparison.sides;
      if (object(value.comparison.anchor) && Array.isArray(sides) && sides.length === 2 &&
          value.comparison.dimension === 'recension' && value.entrance === 'day') {
        const left = sides[0];
        const right = sides[1];
        const territory = value.calendar && value.calendar.territory &&
          value.calendar.territory.id || 'universal';
        if (!object(left) || !object(right) || !object(left.edition) ||
            !object(left.calendar) || !object(right.edition) ||
            left.edition.id !== (value.edition && value.edition.id) ||
            left.calendar.id !== (value.calendar && value.calendar.id) ||
            right.edition.id === left.edition.id ||
            value.comparison.anchor.territorialContext !== territory) {
          errors.push(issue(
            'day-compare-primary-state', 'comparison.sides',
            'Day Compare left identity and territorial anchor must match the reader state'
          ));
        }
      }
      if (object(value.comparison.anchor) && Array.isArray(sides) && sides.length === 2 &&
          value.comparison.dimension === 'oration-language' &&
          value.entrance === 'propers') {
        const left = sides[0];
        const right = sides[1];
        if (!object(left) || !object(right) || !object(left.edition) ||
            !object(right.edition) || !object(left.formulary) ||
            !object(right.formulary) || !object(left.languages) ||
            !object(right.languages) ||
            left.edition.id !== (value.edition && value.edition.id) ||
            right.edition.id !== left.edition.id ||
            left.formulary.id !== (value.formulary && value.formulary.id) ||
            right.formulary.id !== left.formulary.id ||
            left.languages.orations !== (value.languages && value.languages.orations) ||
            right.languages.orations === left.languages.orations ||
            value.comparison.anchor.correspondingFormulary !== left.formulary.id) {
          errors.push(issue(
            'propers-compare-primary-state', 'comparison.sides',
            'oration-language Compare must hold one date-independent formulary across distinct languages'
          ));
        }
      }
    }
    if (value.comparison && value.comparison.dimension === 'lectionary-cycle' &&
        value.entrance === 'propers') {
      const sides = value.comparison.sides;
      const left = Array.isArray(sides) && sides[0];
      const right = Array.isArray(sides) && sides[1];
      if (!Array.isArray(sides) || sides.length !== 2 || !left || !right || !left.edition || !right.edition ||
          !left.formulary || !right.formulary ||
          left.edition.id !== (value.edition && value.edition.id) ||
          right.edition.id !== left.edition.id ||
          left.formulary.id !== (value.formulary && value.formulary.id) ||
          right.formulary.id !== left.formulary.id ||
          !nonempty(value.cycle) || left.cycle !== value.cycle ||
          !nonempty(right.cycle) || right.cycle === left.cycle ||
          !value.comparison.anchor ||
          value.comparison.anchor.correspondingFormulary !== left.formulary.id) {
        errors.push(issue(
          'propers-compare-cycle-state', 'comparison.sides',
          'lectionary-cycle Compare needs explicit distinct cycles of one edition-qualified formulary'
        ));
      }
    }
    if (value.comparison && value.comparison.dimension === 'reading-alternative' && value.entrance === 'propers') {
      const sides = value.comparison.sides;
      const left = Array.isArray(sides) && sides[0];
      const right = Array.isArray(sides) && sides[1];
      const primary = left && left.alternative && left.alternative.id;
      const peer = right && right.alternative && right.alternative.id;
      if (!Array.isArray(sides) || sides.length !== 2 || !left || !right || !left.edition || !right.edition ||
          !left.formulary || !right.formulary ||
          left.edition.id !== (value.edition && value.edition.id) || right.edition.id !== left.edition.id ||
          left.formulary.id !== (value.formulary && value.formulary.id) || right.formulary.id !== left.formulary.id ||
          !nonempty(primary) || !nonempty(peer) || primary === peer ||
          primary.slice(0, primary.lastIndexOf('/')) !== peer.slice(0, peer.lastIndexOf('/')) ||
          primary !== (value.alternative && value.alternative.id) || !value.comparison.anchor ||
          value.comparison.anchor.correspondingFormulary !== left.formulary.id) {
        errors.push(issue('propers-compare-alternative-state', 'comparison.sides',
          'reading-alternative Compare needs explicit distinct options of one edition-qualified source group'));
      }
    }
    if (value.comparison && value.comparison.dimension === 'translation-witness' && value.entrance === 'propers') {
      const sides = value.comparison.sides;
      const left = Array.isArray(sides) && sides[0], right = Array.isArray(sides) && sides[1];
      if (!Array.isArray(sides) || sides.length !== 2 || !left || !right || !left.edition || !right.edition ||
          !left.formulary || !right.formulary || !left.languages || !right.languages ||
          left.edition.id !== (value.edition && value.edition.id) || right.edition.id !== left.edition.id ||
          left.formulary.id !== (value.formulary && value.formulary.id) || right.formulary.id !== left.formulary.id ||
          left.languages.orations !== (value.languages && value.languages.orations) ||
          right.languages.orations !== left.languages.orations || left.languages.orations === 'la' ||
          !nonempty(left.languages.translationWitness) || !nonempty(right.languages.translationWitness) ||
          left.languages.translationWitness === right.languages.translationWitness ||
          left.languages.translationWitness !== (value.languages && value.languages.translationWitness) ||
          !value.comparison.anchor || value.comparison.anchor.correspondingFormulary !== left.formulary.id) {
        errors.push(issue('propers-compare-witness-state', 'comparison.sides',
          'translation-witness Compare needs explicit distinct witnesses in one language and edition-qualified formulary'));
      }
    }
    if (value.comparison && value.comparison.dimension === 'bible-edition' && value.entrance === 'propers') {
      const sides = value.comparison.sides;
      const left = Array.isArray(sides) && sides[0], right = Array.isArray(sides) && sides[1];
      if (!Array.isArray(sides) || sides.length !== 2 || !left || !right || !left.edition || !right.edition ||
          !left.formulary || !right.formulary || !left.bible || !right.bible ||
          left.edition.id !== (value.edition && value.edition.id) || right.edition.id !== left.edition.id ||
          left.formulary.id !== (value.formulary && value.formulary.id) || right.formulary.id !== left.formulary.id ||
          left.id !== left.bible.id || right.id !== right.bible.id || left.bible.id === right.bible.id ||
          left.bible.id !== (value.bible && value.bible.id) ||
          left.bible.numbering !== (value.bible && value.bible.numbering) ||
          !value.comparison.anchor || value.comparison.anchor.correspondingFormulary !== left.formulary.id) {
        errors.push(issue('propers-compare-bible-state', 'comparison.sides',
          'Bible-edition Compare needs distinct explicit Bibles of one edition-qualified formulary'));
      }
    }
    if (value.requestedMode === 'compare' &&
        (!has(value, 'comparison') || value.comparison === null)) {
      errors.push(issue(
        'compare-mode-state', 'comparison',
        'Compare mode requires a valid comparison request'
      ));
    }
    if (has(value, 'comparison') && value.comparison !== null &&
        value.requestedMode !== 'compare') {
      errors.push(issue(
        'comparison-mode-state', 'requestedMode',
        'a comparison request requires Compare mode'
      ));
    }
    if (value.requestedMode === 'compare' && object(value.options) &&
        value.options.ordinary === true) {
      errors.push(issue(
        'compare-ordinary-unsupported', 'options.ordinary',
        'this Proper comparison does not include the Ordinary'
      ));
    }
    if (object(value.options) && value.options.ordinary === true &&
        (!object(value.languages) || !nonempty(value.languages.ordinary))) {
      errors.push(issue(
        'ordinary-language-required', 'languages.ordinary',
        'a selected Ordinary requires an explicit language identity'
      ));
    }
    if (value.requestedMode === 'read' && object(value.options) &&
        value.options.ordinary === true) {
      errors.push(issue(
        'read-mode-ordinary', 'options.ordinary',
        'Read mode does not present the Ordinary'
      ));
    }
    if (value.requestedMode === 'missal' &&
        (!object(value.options) || value.options.ordinary !== true)) {
      errors.push(issue(
        'missal-mode-ordinary', 'options.ordinary',
        'Missal mode requires the Ordinary selection'
      ));
    }
    return { ok: errors.length === 0, errors: errors };
  }

  function parseLegacy(entrance, rawHash, options) {
    if (ENTRANCES.indexOf(entrance) < 0) throw new Error('entrance must be day or propers');
    const opts = options || {};
    const base = entrance === 'day' ? DAY_KEYS : PROPERS_KEYS;
    const variants = opts.variantKeys || [];
    if (!Array.isArray(variants) || variants.some(function (key) {
      return !nonempty(key) || DAY_KEYS.indexOf(key) >= 0;
    }) || new Set(variants).size !== variants.length) {
      throw new Error('variant keys must be unique nonempty keys disjoint from Day legacy keys');
    }
    const known = new Set(base.concat(variants));
    const params = new URLSearchParams(String(rawHash || '').replace(/^#/, ''));
    const recognized = {};
    const present = [];
    const unknown = [];
    const duplicates = [];
    for (const pair of params.entries()) {
      const key = pair[0];
      const value = pair[1];
      if (!known.has(key)) {
        unknown.push({ key: key, value: value });
      } else if (has(recognized, key)) {
        duplicates.push({ key: key, value: value });
      } else {
        recognized[key] = value;
        present.push(key);
      }
    }
    return {
      schema: URL_SCHEMA,
      entrance: entrance,
      recognized: recognized,
      present: present,
      unknown: unknown,
      duplicates: duplicates,
      variantKeys: variants.slice()
    };
  }

  function safeRemembered(storage, entrance) {
    if (!storage || typeof storage.getItem !== 'function') return {};
    try {
      const raw = storage.getItem('triptych:liturgy:' + entrance);
      const value = raw ? JSON.parse(raw) : {};
      return object(value) ? value : {};
    } catch (error) {
      return {};
    }
  }

  /**
   * Fill the presentation keys an address leaves unsaid from this browser's
   * saved settings. The result is a new parse: the values it fills are listed
   * in `remembered`, so normalization reports their true source and falls back
   * to the declared default when the selected edition cannot honour one.
   *
   * An address that states a language states it whole. `orations` without
   * `text-display`, or `bible` without `scripture-companion`, therefore keeps
   * meaning that text alone; a saved companion never enters someone's link.
   * Values equal to the declared default are not filled, so a canonical
   * address grows only by what the reader has actually changed.
   */
  function withRemembered(parsed, remembered, held) {
    const saved = object(remembered) ? remembered : {};
    const opts = held || {};
    const filled = Object.assign({}, parsed, {
      recognized: Object.assign({}, parsed.recognized),
      present: parsed.present.slice(),
      remembered: (parsed.remembered || []).slice()
    });
    function fill(key, value) {
      if (has(filled.recognized, key)) return;
      filled.recognized[key] = value;
      filled.remembered.push(key);
    }
    if (saved.mode === 'missal' && !has(parsed.recognized, 'mode') &&
        !has(parsed.recognized, 'ordinary') && !has(parsed.recognized, 'compare')) {
      fill('mode', 'missal');
      // Mode decides which resources load, and that decision reads `present`.
      if (filled.present.indexOf('mode') < 0) filled.present.push('mode');
    }
    const ordinaryShown = filled.recognized.mode === 'missal' || filled.recognized.ordinary === '1';
    if (ordinaryShown && nonempty(saved['ordinary-lang']) && (!opts.ordinaryLanguages ||
        opts.ordinaryLanguages.indexOf(saved['ordinary-lang']) >= 0)) {
      fill('ordinary-lang', saved['ordinary-lang']);
    }
    if (saved['text-display'] === 'latin-and-selected' && !has(parsed.recognized, 'orations')) {
      fill('text-display', 'latin-and-selected');
    }
    if (nonempty(saved['scripture-companion']) && !has(parsed.recognized, 'bible') &&
        (!opts.companions || opts.companions.indexOf(saved['scripture-companion']) >= 0)) {
      fill('scripture-companion', saved['scripture-companion']);
    }
    if (saved.rubrics === '0') fill('rubrics', '0');
    if (saved['source-notes'] === '1') fill('source-notes', '1');
    if (parsed.entrance === 'day' && saved.why === '1') fill('why', '1');
    if (parsed.entrance === 'day') OCCASIONS.forEach(function (pair) {
      if (saved[pair[0]] === '1') fill(pair[0], '1');
    });
    return filled;
  }

  // An address with one of these was made for one Mass, and a saved observance
  // may not open another under it.
  const MASS_KEYS = Object.freeze(['mass', 'form', 'location', 'territory', 'proper-choices',
    'translation-witness', 'oration-mass', 'oration-territory']);

  /**
   * The observance under which the Mass or place an address names is the day's,
   * or null. `sole` says that no other observance has it at all.
   */
  function namedObservance(key, asked, options) {
    const at = /^(?:territory\/([^/]+)\/)?(?:proper(?:-choice|-condition)?\/[^/]+\/([^/]+)\/)?/.exec(asked.location || '');
    const mass = asked.mass || at[2];
    if (key === 'memorials') {
      const among = options.map(function (one) { return one.choice && one.choice.among || []; }).find(function (rows) {
        return rows.some(function (row) { return row.underlying; }) && rows.some(function (row) { return row.key === mass; });
      });
      if (!among) return null;
      const free = among.filter(function (row) { return !row.underlying; });
      if (!free.some(function (row) { return row.key === mass; })) return { value: 'weekday' };
      return free.length === 1 ? { value: 'memorial' } : null;
    }
    const kept = options.filter(function (one) { return String(one.option || '').indexOf(key + '-') === 0; });
    function only(test) {
      const found = kept.filter(test);
      return found.length === 1 ? found[0] : null;
    }
    const region = asked.territory || asked['oration-territory'] || at[1];
    const sole = only(function (one) { return one.option === region; }) || only(function (one) {
      return (one.readable || []).some(function (row) { return row.key === mass; });
    });
    const named = sole || only(function (one) { return Boolean(mass) && Boolean(one.winner) && one.winner.key === mass; });
    return named ? { sole: Boolean(sole),
      value: /-transferred-to-sunday$/.test(named.option) ? 'sunday' : OBSERVANCES[key][0] } : null;
  }

  /**
   * The observances in force on this day, once it is derived. `keys` are those it
   * turns on: its address carries each of them, and no other day's carries any.
   * An address without one that names a Mass, a form or a place means that Mass.
   * One that names only the day means the day as this reader keeps it.
   */
  function withObservances(parsed, remembered, keys, options) {
    const asked = parsed.recognized;
    const filled = Object.assign({}, parsed, {
      recognized: Object.assign({}, asked), remembered: (parsed.remembered || []).slice(), defaulted: []
    });
    const saved = object(remembered) && !MASS_KEYS.some(function (key) { return nonempty(asked[key]); }) ? remembered : {};
    Object.keys(OBSERVANCES).forEach(function (key) {
      const valid = function (value) { return OBSERVANCES[key].indexOf(value) >= 0; };
      if ((keys || []).indexOf(key) < 0) {
        if (valid(asked[key])) delete filled.recognized[key];
        return;
      }
      const named = namedObservance(key, asked, options || []);
      if (has(asked, key)) {
        // The Mass outranks a word beside it that would not open it.
        if (valid(asked[key]) && named && named.sole) filled.recognized[key] = named.value;
        return;
      }
      filled.recognized[key] = named ? named.value : valid(saved[key]) ? saved[key] : OBSERVANCES[key][0];
      if (!named) (valid(saved[key]) ? filled.remembered : filled.defaulted).push(key);
    });
    return filled;
  }

  function sourceValue(parsed, remembered, defaults, key) {
    if (valuesOf(parsed.defaulted).indexOf(key) >= 0) {
      return { value: parsed.recognized[key], source: 'repository-default', explicit: false };
    }
    if (has(parsed.recognized, key)) {
      return valuesOf(parsed.remembered).indexOf(key) >= 0
        ? { value: parsed.recognized[key], source: 'remembered', explicit: false }
        : { value: parsed.recognized[key], source: 'url', explicit: true };
    }
    if (has(remembered, key)) {
      return { value: remembered[key], source: 'remembered', explicit: false };
    }
    if (has(defaults, key)) {
      return { value: defaults[key], source: 'repository-default', explicit: false };
    }
    return { value: null, source: 'absent', explicit: false };
  }

  function valuesOf(rows) {
    return Array.isArray(rows) ? rows : [];
  }

  function knownId(table, id) {
    return object(table) && has(table, id);
  }

  /** Repository preference first, then stable identity order; never manifest order. */
  function defaultBibleId(rows, preferred) {
    const held = valuesOf(rows).filter(function (row) {
      return object(row) && nonempty(row.id);
    }).map(function (row) { return row.id; });
    const declared = preferred || DEFAULT_BIBLE_ID;
    if (held.indexOf(declared) >= 0) return declared;
    return held.slice().sort()[0] || null;
  }

  function normalizeLegacy(parsed, options) {
    const opts = options || {};
    const context = opts.context || {};
    const remembered = opts.remembered || {};
    const defaults = Object.assign({}, opts.defaults);
    const errors = [];
    const sources = {};

    if (!object(parsed) || parsed.schema !== URL_SCHEMA || ENTRANCES.indexOf(parsed.entrance) < 0) {
      return { ok: false, errors: [issue('url-state', '', 'invalid parsed URL state')] };
    }
    for (const duplicate of parsed.duplicates || []) {
      errors.push(issue(
        'duplicate-explicit-key', duplicate.key,
        'a semantic URL key may not occur more than once', 'url'
      ));
    }

    function choose(key) {
      let choice = sourceValue(parsed, remembered, defaults, key);
      sources[key] = choice.source;
      return choice;
    }

    function validOrDefault(key, valid, required) {
      let choice = choose(key);
      if (choice.value !== null && choice.value !== '' && valid(choice.value)) return choice.value;
      if (choice.explicit) {
        errors.push(issue(
          'invalid-explicit-value', key,
          'explicit ' + key + ' is invalid for the selected semantic context', 'url'
        ));
        return null;
      }
      if (choice.source === 'remembered') {
        choice = has(defaults, key)
          ? { value: defaults[key], source: 'repository-default', explicit: false }
          : { value: null, source: 'absent', explicit: false };
        sources[key] = choice.source;
        if (choice.value !== null && choice.value !== '' && valid(choice.value)) return choice.value;
      }
      if (required) errors.push(issue('required-url-value', key, key + ' has no valid declared default'));
      return null;
    }

    const missal = validOrDefault('missal', function (id) {
      return knownId(context.missals, id);
    }, true);
    const missalContext = missal && context.missals[missal] || {};
    const bible = validOrDefault('bible', function (id) {
      return knownId(context.bibles, id);
    }, true);
    // A Spanish Bible starts a new reader in Spanish where the edition
    // supports it. URL choices and independent saved preferences still win.
    if (bible && context.bibles[bible]?.language === 'es' &&
        valuesOf(missalContext.orationLanguages).includes('es')) defaults.orations = 'es';
    const orations = validOrDefault('orations', function (lang) {
      return valuesOf(missalContext.orationLanguages).indexOf(lang) >= 0;
    }, true);
    if (orations === 'es' && has(defaults, 'ordinary-lang') &&
        valuesOf(missalContext.ordinaryLanguages).includes('es')) defaults['ordinary-lang'] = 'es';

    const state = {
      schema: STATE_SCHEMA,
      entrance: parsed.entrance,
      edition: missal ? { id: missal } : null,
      bible: bible ? {
        id: bible,
        numbering: context.bibles[bible] && context.bibles[bible].numbering || null
      } : null,
      languages: { orations: orations },
      requestedMode: null,
      coverage: [],
      unresolvedChoices: [],
      sourceHooks: []
    };

    const textDisplay = validOrDefault('text-display', function (value) {
      return ['selected', 'latin-and-selected'].includes(value);
    }, false);
    if (textDisplay !== null) state.textDisplay = textDisplay;
    const scriptureCompanion = validOrDefault('scripture-companion', function (id) {
      return knownId(context.bibles, id) && context.bibles[id].language === 'la';
    }, false);
    if (scriptureCompanion !== null) state.scriptureCompanion = {
      id: scriptureCompanion, numbering: context.bibles[scriptureCompanion].numbering || null
    };

    const legacy = {
      sources: sources,
      unknown: (parsed.unknown || []).slice(),
      inert: [],
      variants: {}
    };
    const mode = validOrDefault('mode', function (value) {
      return MODES.indexOf(value) >= 0;
    }, false);
    const location = validOrDefault('location', nonempty, false);
    if (location !== null) state.semanticLocation = { eventId: location };
    function binary(value) { return value === '0' || value === '1'; }
    const sourceNotes = validOrDefault('source-notes', binary, false);

    if (parsed.entrance === 'day') {
      state.civilDate = validOrDefault('date', strictDate, true);
      state.calendar = missal ? { id: missalContext.calendar || missal } : null;
      const why = validOrDefault('why', function (value) {
        return value === '0' || value === '1';
      }, false);
      const ordinary = validOrDefault('ordinary', function (value) {
        return value === '0' || value === '1';
      }, false);
      const rubrics = validOrDefault('rubrics', binary, false);
      state.apparatus = { why: why === '1', rubrics: rubrics !== '0' };
      if (sourceNotes !== null) state.apparatus.sourceNotes = sourceNotes === '1';
      OCCASIONS.forEach(function (pair) {
        const asked = validOrDefault(pair[0], binary, false);
        if (asked !== null) state.apparatus[pair[1]] = asked === '1';
      });
      Object.keys(OBSERVANCES).forEach(function (key) {
        const kept = validOrDefault(key, function (one) { return OBSERVANCES[key].indexOf(one) >= 0; }, false);
        if (kept !== null) state.observance = Object.assign(state.observance || {}, { [key]: kept });
      });
      const legacyMode = ordinary === '1' ? 'missal' : 'read';
      if (mode !== null && (mode === 'read' || mode === 'missal') &&
          has(parsed.recognized, 'ordinary') && mode !== legacyMode) {
        errors.push(issue(
          'conflicting-explicit-mode', 'mode',
          'explicit mode and legacy ordinary state select different reader modes', 'url'
        ));
      }
      state.requestedMode = mode === null ? legacyMode : mode;
      state.options = {
        ordinary: mode === 'read' ? false : (mode === 'missal' ? true : ordinary === '1'),
        legitimate: {}
      };
      const ordinaryLanguage = validOrDefault('ordinary-lang', function (lang) {
        return valuesOf(missalContext.ordinaryLanguages).indexOf(lang) >= 0;
      }, state.options.ordinary === true);
      if (ordinaryLanguage !== null) state.languages.ordinary = ordinaryLanguage;
      const dayRows = valuesOf(context.dayReadableFormularies);
      const mass = validOrDefault('mass', function (id) {
        return dayRows.some(function (one) { return one.id === id; });
      }, false);
      if (mass) state.selectedReadableFormulary = { id: mass };
      const form = validOrDefault('form', function (id) {
        return mass && valuesOf((missalContext.formsByMass || {})[mass]).indexOf(id) >= 0;
      }, false);
      if (has(parsed.recognized, 'form') && !has(parsed.recognized, 'mass')) {
        errors.push(issue(
          'form-requires-explicit-mass', 'form',
          'an explicit Day form requires an explicit Mass identity', 'url'
        ));
      }
      if (form !== null) state.form = form;
      const translationWitness = validOrDefault('translation-witness', nonempty, false);
      if (translationWitness !== null) {
        state.languages.translationWitness = translationWitness;
      }

      const groups = missalContext.variantGroups || {};
      for (const key of parsed.variantKeys || []) {
        if (!has(parsed.recognized, key)) continue;
        const raw = parsed.recognized[key];
        if (!has(groups, key)) {
          legacy.inert.push({ key: key, value: raw, reason: 'not-applicable-to-selected-edition' });
          continue;
        }
        if (valuesOf(groups[key]).indexOf(raw) < 0) {
          errors.push(issue(
            'invalid-explicit-variant', key,
            'explicit option is not held by the selected edition', 'url'
          ));
          continue;
        }
        state.options.legitimate[key] = raw;
        legacy.variants[key] = raw;
      }
    } else {
      const types = missalContext.types || {};
      const type = validOrDefault('type', function (id) { return has(types, id); }, true);
      const mass = validOrDefault('mass', function (id) {
        return type && valuesOf(types[type]).indexOf(id) >= 0;
      }, true);
      state.formulary = mass ? { id: mass, type: type } : null;
      state.civilDate = null;
      const form = validOrDefault('form', function (id) {
        return mass && valuesOf((missalContext.formsByMass || {})[mass]).indexOf(id) >= 0;
      }, false);
      const cycle = validOrDefault('cycle', nonempty, false);
      const alternative = validOrDefault('alternative', nonempty, false);
      const translationWitness = validOrDefault('translation-witness', nonempty, false);
      if (has(parsed.recognized, 'form') &&
          (!has(parsed.recognized, 'type') || !has(parsed.recognized, 'mass'))) {
        errors.push(issue(
          'form-requires-explicit-formulary', 'form',
          'an explicit Propers form requires explicit type and Mass identities', 'url'
        ));
      }
      if (form !== null) state.form = form;
      if (cycle !== null) state.cycle = cycle;
      if (alternative !== null) state.alternative = { id: alternative };
      if (translationWitness !== null) {
        state.languages.translationWitness = translationWitness;
      }
      state.requestedMode = mode === null ? 'read' : mode;
      state.options = { ordinary: state.requestedMode === 'missal', legitimate: {} };
      const ordinaryLanguage = validOrDefault('ordinary-lang', function (lang) {
        return valuesOf(missalContext.ordinaryLanguages).indexOf(lang) >= 0;
      }, state.options.ordinary);
      if (ordinaryLanguage !== null) state.languages.ordinary = ordinaryLanguage;
      // Propers spells these only once chosen, so its older addresses hold.
      const rubrics = validOrDefault('rubrics', binary, false);
      if (rubrics !== null || sourceNotes !== null) state.apparatus = {};
      if (rubrics !== null) state.apparatus.rubrics = rubrics === '1';
      if (sourceNotes !== null) state.apparatus.sourceNotes = sourceNotes === '1';
      const groups = missalContext.variantGroups || {};
      for (const key of parsed.variantKeys || []) {
        if (!has(parsed.recognized, key)) continue;
        const raw = parsed.recognized[key];
        if (!has(groups, key) || valuesOf(groups[key]).indexOf(raw) < 0) {
          errors.push(issue(
            'invalid-explicit-variant', key,
            'explicit Ordinary option is not held by the selected edition', 'url'
          ));
          continue;
        }
        state.options.legitimate[key] = raw;
        legacy.variants[key] = raw;
      }
    }

    if (has(parsed.recognized, 'proper-choices')) {
      try {
        state.properChoices = JSON.parse(parsed.recognized['proper-choices']);
      } catch (error) {
        errors.push(issue('proper-choices-json', 'proper-choices',
          'explicit Proper choices must be one JSON mapping', 'url'));
      }
    }
    if (parsed.entrance === 'day' && has(parsed.recognized, 'oration-mass')) {
      state.orationMass = parsed.recognized['oration-mass'];
    }
    if (parsed.entrance === 'day' && parsed.present.indexOf('oration-territory') >= 0) {
      state.orationTerritory = parsed.recognized['oration-territory'];
    }

    // Compare peers are never taken from preferences or manifest order. A
    // shared URL identifies the left side with the existing entrance keys and
    // names the second side and comparison anchor with these additive keys.
    const comparisonKeys = parsed.entrance === 'day'
      ? ['compare', 'peer-missal', 'territory'] : ['compare', 'peer-orations', 'peer-cycle', 'peer-alternative', 'peer-witness', 'peer-bible'];
    // Where the second book has several Masses on the day, these name the one read.
    const peerReading = parsed.entrance === 'day' ? ['peer-mass', 'peer-form'] : [];
    const compared = comparisonKeys.concat(peerReading).filter(function (key) {
      return has(parsed.recognized, key);
    });
    if (state.requestedMode === 'compare' && (parsed.unknown || []).some(function (row) {
      return row.key === (parsed.entrance === 'day' ? 'peer-orations' : 'peer-missal') ||
        ['peer-cycle', 'peer-alternative', 'peer-witness', 'peer-bible'].includes(row.key) && parsed.entrance === 'day' ||
        row.key === 'territory' && parsed.entrance === 'propers';
    })) {
      errors.push(issue(
        'comparison-key-entrance', 'compare',
        'a comparison key belongs to the other entrance', 'url'
      ));
    }
    if (state.requestedMode !== 'compare' && compared.length) {
      errors.push(issue(
        'comparison-mode-state', compared[0],
        'comparison URL keys require Compare mode', 'url'
      ));
    }
    if (state.requestedMode === 'compare') {
      const requiredKeys = parsed.entrance === 'propers'
        ? ['compare', parsed.recognized.compare === 'bible-edition' ? 'peer-bible' :
          parsed.recognized.compare === 'translation-witness' ? 'peer-witness' :
          parsed.recognized.compare === 'reading-alternative' ? 'peer-alternative' :
          parsed.recognized.compare === 'lectionary-cycle' ? 'peer-cycle' : 'peer-orations']
        : comparisonKeys;
      if (parsed.entrance === 'propers' && parsed.recognized.compare === 'bible-edition') requiredKeys.push('bible');
      requiredKeys.forEach(function (key) {
        if (!has(parsed.recognized, key) || !nonempty(parsed.recognized[key])) {
          errors.push(issue(
            'required-comparison-value', key,
            'Compare requires an explicit ' + key + ' URL value', 'url'
          ));
        }
      });
      peerReading.forEach(function (key) {
        if (has(parsed.recognized, key) && (!nonempty(parsed.recognized[key]) || !has(parsed.recognized, 'peer-mass'))) {
          errors.push(issue('invalid-comparison-peer', key,
            'the peer Mass and its form need stable identities, and a form needs its Mass', 'url'));
        }
      });
      if (errors.length === 0 && parsed.entrance === 'day') {
        const peer = parsed.recognized['peer-missal'];
        const territory = parsed.recognized.territory;
        if (parsed.recognized.compare !== 'recension') {
          errors.push(issue(
            'comparison-dimension', 'compare',
            'Day Compare currently supports recension only', 'url'
          ));
        } else if (!knownId(context.missals, peer) || peer === missal) {
          errors.push(issue(
            'invalid-comparison-peer', 'peer-missal',
            'the peer must be a distinct held edition', 'url'
          ));
        } else {
          if (territory !== 'universal') {
            state.calendar.territory = { id: territory };
          }
          state.comparison = {
            dimension: 'recension',
            anchor: { civilDate: state.civilDate, territorialContext: territory },
            sides: [
              { id: missal, edition: { id: missal }, calendar: { id: state.calendar.id } },
              { id: peer, edition: { id: peer }, calendar: {
                id: context.missals[peer].calendar || peer
              } }
            ]
          };
          if (has(parsed.recognized, 'peer-mass')) {
            state.comparison.sides[1].selectedReadableFormulary = { id: parsed.recognized['peer-mass'] };
          }
          if (has(parsed.recognized, 'peer-form')) state.comparison.sides[1].form = parsed.recognized['peer-form'];
        }
      } else if (errors.length === 0) {
        const peer = parsed.recognized['peer-orations'];
        if (parsed.recognized.compare === 'bible-edition') {
          const peerBible = parsed.recognized['peer-bible'];
          if (['peer-orations', 'peer-cycle', 'peer-alternative', 'peer-witness'].some(function (key) { return has(parsed.recognized, key); })) {
            errors.push(issue('comparison-peer-dimension', 'compare', 'Bible-edition comparison accepts only its Bible peer', 'url'));
          } else if (!knownId(context.bibles, peerBible) || peerBible === bible) {
            errors.push(issue('invalid-comparison-peer', 'peer-bible', 'choose a distinct published Bible edition', 'url'));
          } else if (!state.formulary || !state.formulary.id) {
            errors.push(issue('comparison-formulary-required', 'mass', 'Propers Compare needs an exact formulary', 'url'));
          } else {
            state.comparison = {
              dimension: 'bible-edition', anchor: { correspondingFormulary: state.formulary.id },
              sides: [bible, peerBible].map(function (id) {
                return { id: id, edition: { id: missal }, formulary: { id: state.formulary.id },
                  bible: { id: id, numbering: context.bibles[id].numbering || null } };
              })
            };
          }
        } else if (has(parsed.recognized, 'peer-bible')) {
          errors.push(issue('comparison-peer-dimension', 'peer-bible', 'this comparison dimension accepts no Bible peer', 'url'));
        } else if (parsed.recognized.compare === 'translation-witness') {
          const primary = state.languages.translationWitness, peerWitness = parsed.recognized['peer-witness'];
          if (['peer-orations', 'peer-cycle', 'peer-alternative'].some(function (key) { return has(parsed.recognized, key); })) {
            errors.push(issue('comparison-peer-dimension', 'compare', 'translation-witness comparison accepts only its witness peer', 'url'));
          } else if (!has(parsed.recognized, 'translation-witness') || !nonempty(primary) ||
              !nonempty(peerWitness) || primary === peerWitness || state.languages.orations === 'la') {
            errors.push(issue('invalid-comparison-peer', 'peer-witness', 'choose explicit distinct translated witnesses in one language', 'url'));
          } else if (!state.formulary || !state.formulary.id) {
            errors.push(issue('comparison-formulary-required', 'mass', 'Propers Compare needs an exact formulary', 'url'));
          } else {
            state.comparison = {
              dimension: 'translation-witness', anchor: { correspondingFormulary: state.formulary.id },
              sides: [primary, peerWitness].map(function (witness) {
                return { id: witness, edition: { id: missal }, formulary: { id: state.formulary.id },
                  languages: { orations: state.languages.orations, translationWitness: witness } };
              })
            };
          }
        } else if (has(parsed.recognized, 'peer-witness')) {
          errors.push(issue('comparison-peer-dimension', 'peer-witness', 'this comparison dimension accepts no witness peer', 'url'));
        } else if (parsed.recognized.compare === 'reading-alternative') {
          const primary = state.alternative && state.alternative.id;
          const peerAlternative = parsed.recognized['peer-alternative'];
          if (has(parsed.recognized, 'peer-orations') || has(parsed.recognized, 'peer-cycle')) {
            errors.push(issue('comparison-peer-dimension', 'compare',
              'a reading-alternative comparison accepts only its explicit alternative peer', 'url'));
          } else if (!has(parsed.recognized, 'alternative') || !nonempty(primary) ||
              !/^proper-choice\/[^/]+\/[^/]+\/[^/]+\/[^/]+\/[^/]+$/.test(primary) ||
              !nonempty(peerAlternative) || primary === peerAlternative ||
              primary.slice(0, primary.lastIndexOf('/')) !== peerAlternative.slice(0, peerAlternative.lastIndexOf('/'))) {
            errors.push(issue('invalid-comparison-peer', 'peer-alternative',
              'choose explicit distinct alternatives from one held source group', 'url'));
          } else if (!state.formulary || !state.formulary.id) {
            errors.push(issue('comparison-formulary-required', 'mass', 'Propers Compare needs an exact formulary', 'url'));
          } else {
            state.comparison = {
              dimension: 'reading-alternative', anchor: { correspondingFormulary: state.formulary.id },
              sides: [primary, peerAlternative].map(function (id) {
                return { id: id.slice(id.lastIndexOf('/') + 1), edition: { id: missal },
                  formulary: { id: state.formulary.id }, alternative: { id: id } };
              })
            };
          }
        } else if (has(parsed.recognized, 'peer-alternative')) {
          errors.push(issue('comparison-peer-dimension', 'peer-alternative',
            'this comparison dimension accepts no alternative peer', 'url'));
        } else if (parsed.recognized.compare === 'lectionary-cycle') {
          const peerCycle = parsed.recognized['peer-cycle'];
          if (has(parsed.recognized, 'peer-orations')) {
            errors.push(issue('comparison-peer-dimension', 'peer-orations',
              'oration peers do not belong to a lectionary-cycle comparison', 'url'));
          } else if (!has(parsed.recognized, 'cycle') || !nonempty(state.cycle) ||
                     !nonempty(peerCycle) || peerCycle === state.cycle) {
            errors.push(issue('invalid-comparison-peer', 'peer-cycle',
              'choose explicit distinct primary and peer cycles', 'url'));
          } else if (!state.formulary || !state.formulary.id) {
            errors.push(issue('comparison-formulary-required', 'mass',
              'Propers Compare needs an exact formulary', 'url'));
          } else {
            state.comparison = {
              dimension: 'lectionary-cycle',
              anchor: { correspondingFormulary: state.formulary.id },
              sides: [state.cycle, peerCycle].map(function (cycle) {
                return { id: cycle, edition: { id: missal },
                  formulary: { id: state.formulary.id }, cycle: cycle };
              })
            };
          }
        } else if (has(parsed.recognized, 'peer-cycle')) {
          errors.push(issue('comparison-peer-dimension', 'peer-cycle',
            'cycle peers do not belong to an oration-language comparison', 'url'));
        } else if (parsed.recognized.compare !== 'oration-language') {
          errors.push(issue(
            'comparison-dimension', 'compare',
            'Propers Compare supports oration language, held cycles, or reading alternatives', 'url'
          ));
        } else if (!valuesOf(missalContext.orationLanguages).includes(peer) ||
                   peer === state.languages.orations) {
          errors.push(issue(
            'invalid-comparison-peer', 'peer-orations',
            'the peer must be a distinct held oration language', 'url'
          ));
        } else if (!state.formulary || !state.formulary.id) {
          errors.push(issue(
            'comparison-formulary-required', 'mass',
            'Propers Compare needs an exact formulary', 'url'
          ));
        } else {
          const formulary = { id: state.formulary.id };
          state.comparison = {
            dimension: 'oration-language',
            anchor: { correspondingFormulary: formulary.id },
            sides: [
              { id: state.languages.orations, edition: { id: missal },
                formulary: formulary, languages: { orations: state.languages.orations } },
              { id: peer, edition: { id: missal },
                formulary: { id: formulary.id }, languages: { orations: peer } }
            ]
          };
        }
      }
    }

    const validated = validateReaderState(state);
    errors.push.apply(errors, validated.errors);
    return { ok: errors.length === 0, state: state, legacy: legacy, errors: errors };
  }

  /**
   * The Propers entry without a formulary has no legacy normalization of its
   * own. Its address still carries the reader's two disclosure choices, so the
   * formulary chosen next opens with them.
   */
  function withDisclosures(normalized, parsed) {
    if (!normalized || !normalized.ok) return normalized;
    const errors = [];
    const apparatus = Object.assign({}, normalized.state.apparatus);
    [['rubrics', 'rubrics'], ['source-notes', 'sourceNotes']].forEach(function (pair) {
      if (!has(parsed.recognized, pair[0])) return;
      const value = parsed.recognized[pair[0]];
      if (value === '0' || value === '1') apparatus[pair[1]] = value === '1';
      else errors.push(issue('invalid-explicit-value', pair[0],
        'explicit ' + pair[0] + ' must be 0 or 1', 'url'));
    });
    if (errors.length) return { ok: false, errors: errors };
    if (Object.keys(apparatus).length) normalized.state.apparatus = apparatus;
    return normalized;
  }

  function encodePair(key, value) {
    return encodeURIComponent(key) + '=' + encodeURIComponent(value);
  }

  function serializeLegacy(normalized) {
    if (!normalized || !normalized.ok) throw new Error('only validated URL state can be serialized');
    const state = normalized.state;
    const pairs = [];
    if (state.entrance === 'day') {
      pairs.push(['date', state.civilDate]);
      pairs.push(['missal', state.edition.id]);
      pairs.push(['bible', state.bible.id]);
      pairs.push(['orations', state.languages.orations]);
      pairs.push(['mode', state.requestedMode || (state.options.ordinary ? 'missal' : 'read')]);
      if (state.comparison) {
        pairs.push(['compare', state.comparison.dimension]);
        pairs.push(['peer-missal', state.comparison.sides[1].edition.id]);
        pairs.push(['territory', state.comparison.anchor.territorialContext]);
        const second = state.comparison.sides[1];
        if (second.selectedReadableFormulary) pairs.push(['peer-mass', second.selectedReadableFormulary.id]);
        if (second.form) pairs.push(['peer-form', second.form]);
      }
      if (state.requestedMode && ['read', 'missal'].indexOf(state.requestedMode) < 0) {
        pairs.push(['ordinary', state.options.ordinary ? '1' : '0']);
      }
      if (state.semanticLocation) pairs.push(['location', state.semanticLocation.eventId]);
      pairs.push(['why', state.apparatus.why ? '1' : '0']);
      if (state.languages.ordinary) pairs.push(['ordinary-lang', state.languages.ordinary]);
      pairs.push(['rubrics', state.apparatus.rubrics ? '1' : '0']);
      if (state.selectedReadableFormulary) pairs.push(['mass', state.selectedReadableFormulary.id]);
      if (state.form) pairs.push(['form', state.form]);
      if (state.orationMass) pairs.push(['oration-mass', state.orationMass]);
      if (state.orationTerritory) pairs.push(['oration-territory', state.orationTerritory]);
      if (state.languages.translationWitness) {
        pairs.push(['translation-witness', state.languages.translationWitness]);
      }
      Object.keys(normalized.legacy.variants || {}).sort().forEach(function (key) {
        pairs.push([key, normalized.legacy.variants[key]]);
      });
      for (const row of normalized.legacy.inert || []) pairs.push([row.key, row.value]);
    } else {
      pairs.push(['missal', state.edition.id]);
      if (state.formulary) {
        pairs.push(['type', state.formulary.type]);
        pairs.push(['mass', state.formulary.id]);
      }
      pairs.push(['bible', state.bible.id]);
      pairs.push(['orations', state.languages.orations]);
      pairs.push(['mode', state.requestedMode || 'read']);
      if (state.comparison) {
        pairs.push(['compare', state.comparison.dimension]);
        if (state.comparison.dimension === 'bible-edition') {
          pairs.push(['peer-bible', state.comparison.sides[1].bible.id]);
        } else if (state.comparison.dimension === 'translation-witness') {
          pairs.push(['peer-witness', state.comparison.sides[1].languages.translationWitness]);
        } else if (state.comparison.dimension === 'reading-alternative') {
          pairs.push(['peer-alternative', state.comparison.sides[1].alternative.id]);
        } else if (state.comparison.dimension === 'lectionary-cycle') {
          pairs.push(['peer-cycle', state.comparison.sides[1].cycle]);
        } else pairs.push(['peer-orations', state.comparison.sides[1].languages.orations]);
      }
      if (state.languages.ordinary) pairs.push(['ordinary-lang', state.languages.ordinary]);
      if (state.apparatus && has(state.apparatus, 'rubrics')) {
        pairs.push(['rubrics', state.apparatus.rubrics ? '1' : '0']);
      }
      if (state.semanticLocation) pairs.push(['location', state.semanticLocation.eventId]);
      if (state.form) pairs.push(['form', state.form]);
      if (has(state, 'cycle') && state.cycle !== null) pairs.push(['cycle', state.cycle]);
      if (state.alternative) pairs.push(['alternative', state.alternative.id]);
      if (state.languages.translationWitness) {
        pairs.push(['translation-witness', state.languages.translationWitness]);
      }
      Object.keys(normalized.legacy.variants || {}).sort().forEach(function (key) {
        pairs.push([key, normalized.legacy.variants[key]]);
      });
    }
    if (has(state, 'textDisplay')) pairs.push(['text-display', state.textDisplay]);
    if (state.properChoices) {
      const ordered = {};
      Object.keys(state.properChoices).sort().forEach(function (key) {
        ordered[key] = state.properChoices[key];
      });
      pairs.push(['proper-choices', JSON.stringify(ordered)]);
    }
    if (has(state, 'scriptureCompanion')) pairs.push(['scripture-companion', state.scriptureCompanion.id]);
    if (state.apparatus && has(state.apparatus, 'sourceNotes')) {
      pairs.push(['source-notes', state.apparatus.sourceNotes ? '1' : '0']);
    }
    if (state.entrance === 'day') OCCASIONS.forEach(function (pair) {
      if (has(state.apparatus, pair[1])) pairs.push([pair[0], state.apparatus[pair[1]] ? '1' : '0']);
    });
    Object.keys(OBSERVANCES).forEach(function (key) {
      if (has(state.observance, key)) pairs.push([key, state.observance[key]]);
    });
    for (const row of normalized.legacy.unknown || []) pairs.push([row.key, row.value]);
    return '#' + pairs.filter(function (one) {
      return one[1] !== null && one[1] !== undefined;
    }).map(function (one) { return encodePair(one[0], one[1]); }).join('&');
  }

  function validateFixture(value) {
    const errors = [];
    if (!object(value) || value.schema !== FIXTURE_SCHEMA) {
      return { ok: false, errors: [issue('fixture-schema', 'schema', 'fixture must use ' + FIXTURE_SCHEMA)] };
    }
    if (!nonempty(value.id)) errors.push(issue('fixture-id', 'id', 'fixture needs a stable id'));
    if (value.visibility !== 'public-data' && value.visibility !== 'synthetic-non-public') {
      errors.push(issue('fixture-visibility', 'visibility', 'fixture visibility must be explicit'));
    }
    if (value.visibility === 'synthetic-non-public') {
      const mark = value.synthetic;
      if (!object(mark) || mark.contractOnly !== true || mark.liturgicalText !== false ||
          mark.historicalClaims !== false) {
        errors.push(issue(
          'synthetic-boundary', 'synthetic',
          'synthetic fixtures must be contract-only and disclaim text and historical claims'
        ));
      }
      if (!object(value.basis) || value.basis.kind !== 'synthetic-contract' ||
          value.basis.nonPublic !== true) {
        errors.push(issue(
          'synthetic-basis', 'basis',
          'synthetic fixtures need an explicit non-public synthetic-contract basis'
        ));
      }
    } else if (value.visibility === 'public-data') {
      if (has(value, 'synthetic') || !object(value.basis) ||
          value.basis.kind !== 'tracked-production-data' ||
          !Array.isArray(value.basis.paths) || value.basis.paths.length < 1 ||
          value.basis.paths.some(function (one) { return !nonempty(one); })) {
        errors.push(issue(
          'public-fixture-basis', 'basis',
          'public-data fixtures must name tracked production basis paths and cannot be synthetic'
        ));
      }
    }
    const state = validateReaderState(value.requested);
    errors.push.apply(errors, state.errors.map(function (one) {
      return issue(one.code, 'requested.' + one.path, one.message, one.source);
    }));
    if (!object(value.expected)) {
      errors.push(issue('fixture-expected', 'expected', 'fixture needs semantic assertions'));
    } else {
      const expected = value.expected;
      if (!has(expected, 'resolved') ||
          (expected.resolved !== null && !object(expected.resolved))) {
        errors.push(issue(
          'fixture-resolved', 'expected.resolved',
          'fixture must assert a resolved identity or explicit null'
        ));
      } else if (object(expected.resolved)) {
        if (value.requested.comparison && value.requested.entrance === 'propers') {
          if (!nonempty(expected.resolved.correspondence) ||
              expected.resolved.dateIndependent !== true) {
            errors.push(issue(
              'fixture-propers-comparison-result', 'expected.resolved',
              'Propers comparison must assert correspondence and date independence'
            ));
          }
        } else if (value.requested.comparison && value.requested.entrance === 'day') {
          if (!nonempty(expected.resolved.dimension) ||
              !Array.isArray(expected.resolved.sides) || expected.resolved.sides.length < 2) {
            errors.push(issue(
              'fixture-day-comparison-result', 'expected.resolved',
              'Day comparison must assert its dimension and independently resolved sides'
            ));
          } else {
            const requestedComparison = value.requested.comparison;
            if (expected.resolved.dimension !== requestedComparison.dimension ||
                expected.resolved.sides.length !== requestedComparison.sides.length) {
              errors.push(issue(
                'fixture-day-comparison-shape', 'expected.resolved',
                'Day comparison results must match the requested dimension and side count'
              ));
            }
            requestedComparison.sides.forEach(function (requestedSide, index) {
              const resultSide = expected.resolved.sides[index];
              if (!object(resultSide) || resultSide.id !== requestedSide.id ||
                  resultSide.edition !== requestedSide.edition.id ||
                  resultSide.calendar !== requestedSide.calendar.id ||
                  !nonempty(resultSide.calendarResult) || !nonempty(resultSide.formulary)) {
                errors.push(issue(
                  'fixture-day-comparison-side', 'expected.resolved.sides[' + index + ']',
                  'each result side must bind to its requested side and assert calendar and formulary results'
                ));
              }
            });
          }
        } else if (!nonempty(expected.resolved.edition) ||
                   !nonempty(expected.resolved.formulary)) {
          errors.push(issue(
            'fixture-resolved-identity', 'expected.resolved',
            'resolved fixture result needs edition and formulary identities'
          ));
        }
      }
      if (!has(expected, 'calendarResult') ||
          (expected.calendarResult !== null && !object(expected.calendarResult))) {
        errors.push(issue(
          'fixture-calendar-result', 'expected.calendarResult',
          'fixture must assert a calendar result or explicit date-independent null'
        ));
      } else if (value.requested.entrance === 'propers' && expected.calendarResult !== null) {
        errors.push(issue(
          'fixture-propers-calendar-result', 'expected.calendarResult',
          'Propers fixtures must assert explicit date-independent null'
        ));
      } else if (value.requested.entrance === 'day' && object(expected.calendarResult)) {
        if (!strictDate(expected.calendarResult.date) ||
            expected.calendarResult.date !== value.requested.civilDate) {
          errors.push(issue(
            'fixture-day-calendar-date', 'expected.calendarResult.date',
            'Day fixture calendar result must match the fixed civil date'
          ));
        }
        if (value.requested.comparison) {
          const anchor = value.requested.comparison.anchor;
          if (expected.calendarResult.territorialContext !== anchor.territorialContext ||
              expected.calendarResult.resolveEachSideIndependently !== true ||
              expected.calendarResult.showCalendarDifferencesFirst !== true) {
            errors.push(issue(
              'fixture-day-comparison-calendar', 'expected.calendarResult',
              'Day comparison calendar assertions must bind the fixed context and independent resolution'
            ));
          }
        }
      }
      if (!Array.isArray(expected.events)) {
        errors.push(issue('fixture-events', 'expected.events', 'fixture events must be an array'));
      } else {
        const ids = [];
        const stableId = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
        function validateEventSeat(event, at) {
          if (!has(event, 'seat') || event.seat === null) return;
          if (!object(event.seat) || !nonempty(event.seat.id) ||
              !nonempty(event.seat.placement) ||
              ['seated', 'unseated'].indexOf(event.seat.placement) < 0) {
            errors.push(issue(
              'fixture-event-seat', at + '.seat',
              'event seat must carry a stable id and seated or unseated placement'
            ));
            return;
          }
          if (event.seat.placement === 'unseated' &&
              (['before-frame', 'after-frame'].indexOf(event.seat.region) < 0 ||
               !nonempty(event.seat.basis))) {
            errors.push(issue(
              'fixture-event-unseated', at + '.seat',
              'an unseated Proper must retain its before/after region and source basis'
            ));
          }
          if (event.seat.placement === 'seated' &&
              (has(event.seat, 'region') || has(event.seat, 'basis'))) {
            errors.push(issue(
              'fixture-event-seated-region', at + '.seat',
              'a seated Proper may not carry an unseated region or basis'
            ));
          }
        }
        function validateEvent(event, at, nested) {
          if (!object(event) || !nonempty(event.id) || !nonempty(event.kind)) {
            errors.push(issue('fixture-event', at, 'semantic event needs a stable id and kind'));
          } else ids.push(event.id);
          if (object(event) && event.kind === 'proper') {
            errors.push.apply(errors, validateSemanticSlot(event.semanticSlot, at + '.semanticSlot'));
            if (!nonempty(event.editionSlotLabel)) {
              errors.push(issue(
                'fixture-edition-slot-label', at + '.editionSlotLabel',
                'a Proper event retains its edition-local label outside identity'
              ));
            }
          }
          if (object(event)) validateEventSeat(event, at);
          if (object(event) && event.kind === 'proper-choice') {
            const keys = Object.keys(event).sort();
            const exact = [
              'choiceBasis', 'group', 'id', 'kind', 'options',
              'seat', 'selection', 'sourceHooks'
            ];
            if (keys.length !== exact.length || keys.some(function (key, index) {
              return key !== exact[index];
            })) {
              errors.push(issue(
                'fixture-proper-choice-shape', at,
                'a Proper choice must carry only its exact atomic contract fields'
              ));
            }
            if (!stableId.test(event.group || '') || !object(event.selection) ||
                !['required', 'selected'].includes(event.selection.state) ||
                (event.selection.state === 'required' ? event.selection.option !== null :
                  !stableId.test(event.selection.option || '')) ||
                Object.keys(event.selection || {}).sort().join(',') !== 'option,state' ||
                !nonempty(event.choiceBasis)) {
              errors.push(issue(
                'fixture-proper-choice-selection', at + '.selection',
                'a Proper choice needs its source basis, group and exact selected or required state'
              ));
            }
            if (!Array.isArray(event.options) || event.options.length < 2) {
              errors.push(issue(
                'fixture-proper-choice-options', at + '.options',
                'an atomic Proper choice needs at least two options'
              ));
            } else {
              const optionIds = [];
              event.options.forEach(function (option, optionIndex) {
                const optionAt = at + '.options[' + optionIndex + ']';
                const optionKeys = object(option) ? Object.keys(option).sort() : [];
                const omission = option && option.omission === true;
                if (!object(option) || optionKeys.join(',') !== (omission ? 'events,id,omission' : 'events,id') ||
                    !stableId.test(option.id || '') || !Array.isArray(option.events) ||
                    (omission ? option.events.length !== 0 : option.events.length === 0)) {
                  errors.push(issue(
                    'fixture-proper-choice-option', optionAt,
                    'each Proper choice option needs a kebab-case id and a source bundle or an explicit omission'
                  ));
                  return;
                }
                optionIds.push(option.id);
                option.events.forEach(function (member, memberIndex) {
                  const memberAt = optionAt + '.events[' + memberIndex + ']';
                  if (!object(member) || member.kind !== 'proper') {
                    errors.push(issue(
                      'fixture-proper-choice-member', memberAt,
                      'a Proper choice option may contain only Proper source events'
                    ));
                  }
                  validateEvent(member, memberAt, true);
                  if (object(member) && JSON.stringify(member.seat || null) !==
                      JSON.stringify(event.seat || null)) {
                    errors.push(issue(
                      'fixture-proper-choice-seat', memberAt + '.seat',
                      'every Proper choice member must retain the atomic choice seat'
                    ));
                  }
                });
              });
              if (new Set(optionIds).size !== optionIds.length) {
                errors.push(issue(
                  'fixture-proper-choice-option-ids', at + '.options',
                  'Proper choice option ids must be distinct'
                ));
              }
              if (event.selection && event.selection.state === 'selected' &&
                  !optionIds.includes(event.selection.option)) {
                errors.push(issue('fixture-proper-choice-selection', at + '.selection',
                  'a selected Proper option must belong to the exact source group'));
              }
            }
          }
          if (object(event) && (event.kind === 'proper' || event.kind === 'ordinary-element') &&
              !object(event.selected)) {
            errors.push(issue(
              'fixture-event-selected', at + '.selected',
              'semantic event must assert selected material and availability'
            ));
          } else if (object(event) && object(event.selected)) {
            errors.push.apply(
              errors, validateSelectedMaterial(event.selected, at + '.selected')
            );
          }
          if (object(event)) errors.push.apply(
            errors, validateSourceHooks(event.sourceHooks, at + '.sourceHooks', true)
          );
          if (nested && object(event) && event.kind === 'proper-choice') {
            errors.push(issue(
              'fixture-proper-choice-nested', at,
              'Proper choices may not be nested inside options'
            ));
          }
        }
        expected.events.forEach(function (event, index) {
          validateEvent(event, 'expected.events[' + index + ']', false);
        });
        if (new Set(ids).size !== ids.length) {
          errors.push(issue('fixture-event-ids', 'expected.events', 'semantic event ids must be unique'));
        }
      }
      if (!Array.isArray(expected.coverage)) {
        errors.push(issue('fixture-coverage', 'expected.coverage', 'fixture coverage must be an array'));
      } else {
        expected.coverage.forEach(function (one, index) {
          errors.push.apply(errors, validateCoverage(one, 'expected.coverage[' + index + ']'));
        });
      }
      if (!Array.isArray(expected.explicitAbsences)) {
        errors.push(issue(
          'fixture-absences', 'expected.explicitAbsences',
          'fixture explicit absences must be an array'
        ));
      } else expected.explicitAbsences.forEach(function (one, index) {
        errors.push.apply(
          errors, validateExplicitAbsence(one, 'expected.explicitAbsences[' + index + ']')
        );
      });
      if (!Array.isArray(expected.unresolvedChoices)) {
        errors.push(issue(
          'fixture-unresolved-choices', 'expected.unresolvedChoices',
          'fixture unresolved choices must be an array'
        ));
      } else {
        expected.unresolvedChoices.forEach(function (one, index) {
          errors.push.apply(
            errors, validateUnresolvedChoice(one, 'expected.unresolvedChoices[' + index + ']')
          );
        });
      }
      if (expected.url !== null && (!object(expected.url) ||
          !nonempty(expected.url.legacy) || !nonempty(expected.url.canonical) ||
          expected.url.legacy.charAt(0) !== '#' || expected.url.canonical.charAt(0) !== '#')) {
        errors.push(issue(
          'fixture-url', 'expected.url',
          'fixture URL assertion must carry legacy and canonical hash strings or explicit null'
        ));
      }
      if (!/^[0-9a-f]{64}$/.test(expected.semanticHash || '')) {
        errors.push(issue(
          'fixture-semantic-hash', 'expected.semanticHash',
          'fixture must carry a SHA-256 hash of its canonical semantic projection'
        ));
      }
    }
    return { ok: errors.length === 0, errors: errors };
  }

  return Object.freeze({
    STATE_SCHEMA: STATE_SCHEMA,
    FIXTURE_SCHEMA: FIXTURE_SCHEMA,
    URL_SCHEMA: URL_SCHEMA,
    ENTRANCES: ENTRANCES,
    MODES: MODES,
    DEFAULT_BIBLE_ID: DEFAULT_BIBLE_ID,
    STATE_FIELDS: STATE_FIELDS,
    COVERAGE_STATES: COVERAGE_STATES,
    COVERAGE_COMPLETENESS: COVERAGE_COMPLETENESS,
    COVERAGE_REASONS: COVERAGE_REASONS,
    URL_INVENTORY: URL_INVENTORY,
    CANONICAL_ROUTES: CANONICAL_ROUTES,
    strictDate: strictDate,
    canonicalRoute: canonicalRoute,
    coverage: coverage,
    unresolvedChoice: unresolvedChoice,
    resolveAuthorizedChoice: resolveAuthorizedChoice,
    validateCoverage: validateCoverage,
    validateExplicitAbsence: validateExplicitAbsence,
    validateSemanticSlot: validateSemanticSlot,
    validateSelectedMaterial: validateSelectedMaterial,
    validateUnresolvedChoice: validateUnresolvedChoice,
    validateComparison: validateComparison,
    validateReaderState: validateReaderState,
    parseLegacy: parseLegacy,
    safeRemembered: safeRemembered,
    withRemembered: withRemembered,
    withObservances: withObservances,
    OBSERVANCES: OBSERVANCES,
    withDisclosures: withDisclosures,
    defaultBibleId: defaultBibleId,
    normalizeLegacy: normalizeLegacy,
    serializeLegacy: serializeLegacy,
    validateFixture: validateFixture
  });
}));
