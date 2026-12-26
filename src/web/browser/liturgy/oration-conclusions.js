/* Source-controlled conclusion groups. Formula bodies stay in generated data.
 * Every descriptor and prayer body is held to its reviewed hash before it is
 * published (scripts/_oration_endings.py, scripts/_oration_display_readings.py
 * and tools/public-alpha); here only the use of that data is checked. */
(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.TriptychOrationConclusions = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';
  const METHOD_ID = 'roman-1962-rg115-conclusion-execution-20261112';
  const V2_METHOD_ID = 'missal-finite-oration-conclusion-execution-20261112-v2';
  const GROUP_RULE = 'RGMR 436-437; 442-443; 480; 505';
  // BEGIN GENERATED DISPLAY READINGS
  const DISPLAY_AUTHORITY_SHA256 = "04d8b0b39c2d586328525bc8ffd829601c1ab016a6c3b1f9bf3982083b81f9ca";
  const DISPLAY_METHOD_ID = "roman-1962-finite-english-editorial-readings-20261112";
  const DISPLAY_SOURCE_REVIEW_SHA256 = "5afefdfd76d2a96c61448f4d7c733a3205a06eba457325acbe5419438f2bfa40";
  const DISPLAY_READINGS = {
  "[\"commune-unius-martyris-3\",\"main\",\"Postcommunion\",\"all\",1]": {
    "source_id": "edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945",
    "cue_start": 177,
    "start": 10,
    "end": 16,
    "old": "bseech",
    "new": "beseech",
    "annotation": "The printed source reads “bseech”; the reading text supplies the missing e."
  },
  "[\"comm-s-mennae-martyris\",\"main\",\"Postcommunion\",\"all\",1]": {
    "source_id": "edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945",
    "cue_start": 177,
    "start": 10,
    "end": 16,
    "old": "bseech",
    "new": "beseech",
    "annotation": "The printed source reads “bseech”; the reading text supplies the missing e."
  },
  "[\"s-matthiae-apostoli\",\"main\",\"Secret\",\"all\",1]": {
    "source_id": "edition.francis-xavier-lasance.the-new-roman-missal.benziger-revised-1945",
    "cue_start": 182,
    "start": 181,
    "end": 181,
    "old": "",
    "new": ".",
    "annotation": "The printed source has no punctuation between “defended” and “Through”; the reading text supplies a period after “defended”."
  }
};
  // END GENERATED DISPLAY READINGS

  function canonical(value) {
    if (Array.isArray(value)) return '[' + value.map(canonical).join(',') + ']';
    if (value && typeof value === 'object') return '{' + Object.keys(value).sort().map(key => JSON.stringify(key) + ':' + canonical(value[key])).join(',') + '}';
    return JSON.stringify(value);
  }
  function requireValue(condition, reason) { if (!condition) throw new Error(reason); }
  function isV2(source) { return source && source.schema === 'triptych-oration-conclusion-source/v2'; }
  function equal(left, right) { return canonical(left) === canonical(right); }
  function validate(source) {
    const v2 = isV2(source);
    requireValue(source && (v2 ? source.method_id === V2_METHOD_ID : source.schema === 'triptych-oration-conclusion-source/v1' && source.method_id === METHOD_ID), 'unknown conclusion descriptor');
    requireValue(Array.isArray(source.target) && source.target.length === 5, 'missing conclusion target');
    return source;
  }
  function wordingProjection(member, source, part, context, petition) {
    const choice = source.context.constraints && source.context.constraints.wording_choice;
    if (!choice) {
      requireValue((context.massCategory === undefined ? 'mass-of-office' : context.massCategory) === source.context.mass_category, 'different execution context');
      return petition;
    }
    const use = context.prayerUse, groups = context.groups;
    requireValue(use && equal(use.sourceTarget, source.target) && use.choiceId === choice.id, 'unbound prayer use');
    requireValue(Array.isArray(groups) && groups.length === 1 && groups[0].conclusion_group === 1 && groups[0].kind === 'principal' && Array.isArray(groups[0].members) && groups[0].members.length === 1 && groups[0].members[0].id === member.id, 'wording requires one principal prayer');
    const branches = choice.branches.filter(branch => branch.id === use.branch && branch.required_use === use.kind);
    requireValue(branches.length === 1, 'unreviewed prayer-use branch');
    const branch = branches[0], selected = branch.languages[member.language];
    requireValue(['principal-office-mass', 'principal-votive-mass'].includes(branch.required_use), 'unsupported prayer use');
    const category = branch.required_use === 'principal-votive-mass' ? 'votive' : 'mass-of-office';
    requireValue((context.massCategory === undefined ? 'mass-of-office' : context.massCategory) === category, 'prayer use and Mass category differ');
    requireValue(selected && selected.offset_units === 'utf16' && selected.body_sha256 === part.body_sha256, 'wording source owner differs');
    requireValue(Number.isInteger(selected.start) && Number.isInteger(selected.end) && 0 <= selected.start && selected.start < selected.end && selected.end <= part.cue_start, 'wording leaves petition');
    requireValue(member.text.slice(selected.start, selected.end) === selected.source && typeof selected.selected_literal === 'string' && selected.selected_literal, 'wording source partition differs');
    return petition.slice(0, selected.start) + selected.selected_literal + petition.slice(selected.end);
  }
  function memberProjection(member, context, slot, executionKind = 'grouped-mass-orations') {
    const source = validate(member.source), language = member.language;
    requireValue(JSON.stringify(member.target) === JSON.stringify(source.target) && member.target[2] === slot, 'different source owner');
    requireValue(source.calendar === context.calendar, 'different execution calendar');
    const v2 = isV2(source);
    if (v2) requireValue(source.context.execution_kind === executionKind && source.context.required_slot === slot, 'different execution context');
    else requireValue(executionKind === 'grouped-mass-orations' && (context.massCategory === undefined ? 'mass-of-office' : context.massCategory) === source.context.mass_category, 'different execution context');
    requireValue(language === 'la' || language === 'en', 'unknown language');
    requireValue(language !== 'en' || member.witness === source.source_id || v2 && source.source_id === '' && member.witness === null, 'different selected witness');
    const part = source.languages[language], text = member.text;
    requireValue(part && typeof text === 'string', 'different source text');
    requireValue(part.offset_units === 'utf16' && Number.isInteger(part.cue_start) && Number.isInteger(part.cue_end) && part.cue_start > 0 && part.cue_start < part.cue_end && part.cue_end === text.length && text.slice(part.cue_start) === part.cue, 'source partition differs');
    requireValue(typeof member.id === 'string' && member.id, 'unbound member');
    let petition = text.slice(0, part.cue_start);
    if (v2) {
      requireValue(typeof part.full_conclusion === 'string' && part.full_conclusion && Array.isArray(part.source_hooks) && part.source_hooks.length > 0, 'unbound conclusion source');
      requireValue(part.response && typeof part.response.speaker === 'string' && typeof part.response.text === 'string' && part.response.text, 'unbound conclusion response');
      if (part.conclusion_mode === 'source-complete') requireValue(text.slice(part.cue_start, part.cue_start + part.full_conclusion.length) === part.full_conclusion, 'complete source conclusion differs');
      if (executionKind === 'grouped-mass-orations') petition = wordingProjection(member, source, part, context, petition);
      else requireValue((context.massCategory === undefined ? 'mass-of-office' : context.massCategory) === source.context.mass_category, 'different execution context');
    }
    const result = {id: member.id, language, source_text: text, petition, conclusion: part.full_conclusion,
      source_hooks: v2 ? part.source_hooks : [source.rule_passage_id, source.formula_passage_id, source.source_publication_passage_id],
      response: v2 ? part.response : source.response, source_method: source.method_id, v2};
    if (v2) {
      requireValue(source.qualification && typeof source.qualification[language] === 'string' && source.body_fidelity && source.body_fidelity[language] && typeof source.body_fidelity[language] === 'object', 'missing execution qualification');
      result.qualification = source.qualification[language];
      result.body_fidelity = source.body_fidelity[language];
    }
    return result;
  }
  function projectedMember(member, final, method) {
    const result = {id: member.id, source_text: member.source_text,
      priest_text: member.petition + (final ? member.conclusion : ''),
      role: final ? 'conclusion-provider' : 'petition', source_hooks: member.source_hooks};
    if (method === V2_METHOD_ID) result.source_method = member.source_method;
    if (member.v2) {
      result.qualification = member.qualification;
      result.body_fidelity = member.body_fidelity;
    }
    return result;
  }
  function unresolved(method, reason) {
    return {schema: 'triptych-oration-conclusion-group/v1', state: 'unresolved',
      execution_extent: {state: 'unresolved', method_id: method}, reasons: [reason], members: []};
  }
  function groupMethod(context) {
    return context && Array.isArray(context.groups) && context.groups.some(group => group && Array.isArray(group.members) && group.members.some(member => member && isV2(member.source))) ? V2_METHOD_ID : METHOD_ID;
  }
  function executeGroup(context) {
    const method = groupMethod(context);
    try {
      requireValue(context && context.calendar === 'roman-1962' && context.rule === GROUP_RULE, 'unproved grouping rule');
      const groups = context.groups;
      requireValue(Array.isArray(groups) && groups.length > 0 && groups.length <= 2, 'missing conclusion group');
      const number = groups[0].conclusion_group, slot = groups[0].slot;
      requireValue(number === 1 || number === 2, 'unknown conclusion group');
      requireValue(number !== 1 || groups.length === 1, 'principal conclusion split');
      const members = [];
      groups.forEach((group, index) => {
        requireValue(group.conclusion_group === number && group.slot === slot && group.position === (number === 1 ? 1 : index + 2), 'mixed or unordered groups');
        requireValue(group.conclusion_final === (index === groups.length - 1), 'wrong conclusion provider unit');
        requireValue((number === 1 ? ['principal', 'inseparable'] : ['commemoration', 'inseparable']).includes(group.kind), 'wrong group kind');
        requireValue(Array.isArray(group.members) && group.members.length === (group.kind === 'inseparable' ? 2 : 1), 'unbound member order');
        group.members.forEach(member => members.push(memberProjection(member, context, slot)));
      });
      requireValue(new Set(members.map(member => member.id)).size === members.length && new Set(members.map(member => member.language)).size === 1, 'duplicate or mixed-language members');
      return {schema: 'triptych-oration-conclusion-group/v1', state: 'source-derived-complete',
        execution_extent: {state: 'source-derived-complete', method_id: method}, conclusion_group: number, slot,
        members: members.map((member, index) => projectedMember(member, index === members.length - 1, method)),
        response: {...members[members.length - 1].response, provider_id: members[members.length - 1].id}};
    } catch (error) {
      return unresolved(method, 'conclusion-group-source-or-context-unbound');
    }
  }
  function executeStudy(context) {
    try {
      requireValue(context && context.calendar === 'postconciliar' && context.executionScope === 'source-local-study', 'unproved study scope');
      const member = context.member, source = validate(member.source), selected = context.selection;
      requireValue(isV2(source) && source.context.execution_kind === 'source-local-study' && member.language === 'en' && source.target[2] === 'Collect', 'unreviewed study recipient');
      const constraints = source.context.constraints && source.context.constraints.source_local_study;
      requireValue(constraints && constraints.requires_explicit_selection === true && constraints.only_one_collect === true && constraints.current_2008_admitted === false && constraints.latin_body_available === false, 'unbound study constraints');
      requireValue(constraints.source_selection && typeof constraints.source_selection === 'object' && !Array.isArray(constraints.source_selection), 'unbound bibliographic study selection');
      requireValue(equal(context.sourceRule, source.context.source_rule), 'different study source rule');
      requireValue(selected && equal(selected.target, constraints.target) && equal(selected.target, source.target) && equal(selected.source_selection, constraints.source_selection) && selected.rule_id === constraints.rule_id && selected.only_one_collect === true && equal(selected.alternative, constraints.alternative), 'different study selection');
      const projected = memberProjection(member, context, source.target[2], 'source-local-study');
      return {schema: 'triptych-oration-conclusion-group/v1', state: 'source-derived-complete',
        execution_extent: {state: 'source-derived-complete', method_id: V2_METHOD_ID},
        execution_scope: 'source-local-study', source_rule: source.context.source_rule,
        current_2008_admitted: false, latin_body_available: false,
        conclusion_group: 1, slot: source.target[2], members: [projectedMember(projected, true, V2_METHOD_ID)],
        response: {...projected.response, provider_id: projected.id}};
    } catch (error) {
      return unresolved(V2_METHOD_ID, 'conclusion-study-source-or-context-unbound');
    }
  }
  function executeProperRite(context) {
    try {
      requireValue(context && context.calendar === 'roman-1962', 'unreviewed proper rite calendar');
      const rite = context.rite, member = context.member, source = validate(member.source);
      requireValue(isV2(source) && source.context.execution_kind === 'proper-rite', 'missing proper rite conclusion source');
      const expected = source.context, target = source.target;
      requireValue(rite && equal(Object.keys(rite).sort(), ['appointment', 'appointmentLocus', 'id', 'locus', 'ownConclusion', 'semanticRole', 'sourceIndex']), 'unknown proper rite fields');
      requireValue(rite && rite.id === 'oratio-super-populum' && rite.id === expected.rite_id && rite.semanticRole === 'prayer-over-people' && rite.semanticRole === expected.semantic_role && rite.ownConclusion === true && rite.locus === expected.rite_locus, 'different proper rite');
      requireValue(rite.appointment && equal(rite.appointment, {mass: target[0], form_id: target[1], proper: target[2], occurrence: target[4]}), 'different rite appointment');
      requireValue(Number.isInteger(rite.sourceIndex) && rite.sourceIndex >= 0 && rite.sourceIndex === expected.source_index && typeof rite.appointmentLocus === 'string' && rite.appointmentLocus && rite.appointmentLocus === expected.appointment_locus, 'unbound rite source row');
      requireValue(member.id === 'proper/' + context.calendar + '/' + target[0] + '/' + String(rite.sourceIndex + 1).padStart(3, '0'), 'different rite event owner');
      const projected = memberProjection(member, context, target[2], 'proper-rite');
      return {schema: 'triptych-oration-conclusion-group/v1', state: 'source-derived-complete',
        execution_extent: {state: 'source-derived-complete', method_id: V2_METHOD_ID},
        execution_kind: 'proper-rite', rite, conclusion_group: 1, slot: target[2],
        members: [projectedMember(projected, true, V2_METHOD_ID)], response: {...projected.response, provider_id: projected.id}};
    } catch (error) {
      return unresolved(V2_METHOD_ID, 'conclusion-rite-source-or-context-unbound');
    }
  }
  function applyDisplayCorrections(context, projected) {
    // executeGroup owns all source admission and actual member roles. This
    // additive presentation stage neither repairs its inputs nor changes its result.
    if (projected.state !== 'source-derived-complete') return projected;
    const inputs = context.groups.flatMap(group => group.members);
    const members = projected.members.map(function (member) {
      const input = inputs.find(one => one.id === member.id);
      const row = input && DISPLAY_READINGS[JSON.stringify(input.target)];
      if (!row || input.language !== 'en') return member;
      try {
        const source = input.source, text = member.priest_text;
        requireValue(input.witness === row.source_id && source.source_id === row.source_id && !isV2(source) &&
          source.languages.en.cue_start === row.cue_start && row.end < row.cue_start &&
          text.slice(row.start, row.end) === row.old, 'editorial source differs');
        return Object.assign({}, member, {
          display_text: text.slice(0, row.start) + row.new + text.slice(row.end), display_correction: {
            state: 'applied', method_id: DISPLAY_METHOD_ID, authority_sha256: DISPLAY_AUTHORITY_SHA256,
            source_review_sha256: DISPLAY_SOURCE_REVIEW_SHA256, target: input.target.slice(), annotation: row.annotation
          }});
      } catch (error) {
        return Object.assign({}, member, {display_correction: {state: 'unavailable',
          reasons: ['finite-editorial-reading-unbound']}});
      }
    });
    return Object.assign({}, projected, {members});
  }
  function executeDisplayGroup(context) {
    return applyDisplayCorrections(context, executeGroup(context));
  }

  return Object.freeze({METHOD_ID, V2_METHOD_ID, GROUP_RULE, canonical, executeDisplayGroup, executeGroup, executeStudy, executeProperRite});
});
