/* Native source choice controls shared by both reader entrances. */
'use strict';

(function (root, factory) {
  const node = typeof module === 'object' && module && module.exports;
  const api = factory(root, node ? require('./reader-preferences.js') : root.TriptychReaderPreferences);
  if (node) module.exports = api;
  else root.TriptychSourceChoiceControls = api;
}(typeof globalThis !== 'undefined' ? globalThis : this, function (root, Preferences) {
  // Preserve independent source choices and retire the input-only scalar alias.
  // The owning adapter validates group identities and source applicability.
  function properChoiceRequest(state, group, option) {
    const choices = Object.assign({}, state.properChoices || {});
    if (state.alternative) {
      const id = state.alternative.id;
      const at = id.lastIndexOf('/');
      choices[id.slice(0, at)] = id.slice(at + 1);
    }
    choices[group] = option;
    const request = Object.assign({}, state, { properChoices: choices });
    delete request.alternative;
    return request;
  }

  function adaptProperChoiceRequest(state, group, option, adapt) {
    const request = properChoiceRequest(state, group, option);
    try {
      adapt(request);
    } catch (error) {
      // A witness can belong solely to the prayer the reader just omitted.
      if (!request.languages || !request.languages.translationWitness ||
          error.message !== 'explicit translation witness selected no appointed text') throw error;
      request.languages = Object.assign({}, request.languages);
      delete request.languages.translationWitness;
      adapt(request);
    }
    return request;
  }

  function properChoiceRemovals(state, updates, removals) {
    const held = state || {};
    const identity = {
      date: held.civilDate, missal: held.edition && held.edition.id,
      type: held.formulary && held.formulary.type,
      mass: held.formulary && held.formulary.id ||
        held.selectedReadableFormulary && held.selectedReadableFormulary.id,
      form: held.form, cycle: held.cycle
    };
    const removed = removals || [];
    const changed = Object.keys(identity).some(function (key) {
      return removed.indexOf(key) >= 0 ||
        Object.prototype.hasOwnProperty.call(updates || {}, key) &&
        (updates[key] || null) !== (identity[key] || null);
    });
    return changed ? removed.concat(['proper-choices', 'alternative', '_candidate-alternative']) : removed;
  }

  const CHOICE_SEASONS = {regular: 'Outside Lent and Eastertide', tract: 'After Septuagesima', paschal: 'Eastertide',
    'outside-paschal': 'Outside Eastertide', 'non-paschal': 'Outside Eastertide'};

  /** The place in the Bible of one text, as the book cites it for the year it is read. */
  function citedPlace(member, proper) {
    const cycle = member.selected && member.selected.cycle;
    const owner = cycle && ['cycles', 'weekday_cycles'].map(function (family) {
      return proper[family] && proper[family][cycle];
    }).find(Boolean);
    return ((owner && owner.citations || []).length ? owner.citations : proper.citations || [])
      .map(function (one) { return one.ref; }).filter(Boolean).join('; ');
  }

  /** A text under a name of its own, headed by its part of the Mass alone: "Epistle", not "Epistle (altera …)". */
  function plainlyHeaded(member) {
    const plain = String(member.editionSlotLabel || '').split(' (')[0];
    return plain && plain !== member.editionSlotLabel ? Object.assign({}, member, { heading: plain }) : member;
  }

  const isReading = /Epistle|Lesson|Gospel$|Gospel \(|Reading|Psalm/;

  const LATIN_NAME = /(?:^|-)(?:deus|dei|domine|domini|domino|quaesumus|sancta|exsultet|sperantium|adorna)(?:-|$)/;

  /** A choice named by its first Latin words, written as the book writes them. */
  function latinName(id) {
    const words = id.replace(/-/g, ' ').replace(/\b(?:deus|dei|domin[a-z]+|christ[a-z]+|spiritus)\b/g, function (word) {
      return word.charAt(0).toUpperCase() + word.slice(1);
    });
    return words.charAt(0).toUpperCase() + words.slice(1);
  }

  /** The use, season or saint a text is for; empty where the source only counts its texts. */
  function choiceOwnName(T, event, option) {
    const id = String(option.id);
    if (id === 'regular' && !event.options.some(function (one) { return one.id === 'tract'; })) {
      return CHOICE_SEASONS['non-paschal'];
    }
    if (Object.hasOwn(CHOICE_SEASONS, id)) return CHOICE_SEASONS[id];
    if (LATIN_NAME.test(id)) return latinName(id);
    return /^(?:first|second|source-first|source-second|printed-main|main|native|principal|common|ad-libitum|alternative|supplementum-2008|retained-earlier-option)$|\d/.test(id)
      ? '' : T.titleCase(id.replace(/[-_]+/g, ' ')) + (/^(?:longer|shorter)$/.test(id) ? ' form' : '');
  }

  /** What a reader calls one of several texts: its use or saint, its place in the Bible, its first words. */
  function choiceOptionName(T, event, option, properOf) {
    if (option.omission) return 'Left out';
    const id = String(option.id);
    const own = choiceOwnName(T, event, option);
    if (Object.hasOwn(CHOICE_SEASONS, id) || own === CHOICE_SEASONS['non-paschal']) return own;
    const proper = option.events.length === 1 && properOf && properOf(option.events[0]) || null;
    const cited = proper && (/\d/.test(id) || isReading.test(proper.name)) && citedPlace(option.events[0], proper);
    const words = !own && !cited && proper && String(proper.text || '').trim().split(/\s+/).filter(Boolean) || [];
    return [own, cited, words.length && '“' + words.slice(0, 5).join(' ').replace(/[,;:.]$/, '') + ' …”']
      .filter(Boolean).join(/ form$/.test(own) ? ': ' : ' · ') || T.titleCase(id.replace(/^source-/, '').replace(/[-_]+/g, ' '));
  }

  /** A text that may stand where another is shown: closed, whole, one touch away. */
  function otherText(T, title, fill) {
    const node = T.el('details', 'other-text');
    node.appendChild(T.el('summary', null, title));
    fill(node);
    return node;
  }

  function choiceButton(T, words, press) {
    const button = T.el('button', 'other-text-action', words);
    button.type = 'button';
    button.addEventListener('click', press);
    return button;
  }

  /** The Missal's reason for a choice, folded; null when the record says nothing a reader can use. */
  function choiceNote(T, name, summary, basis, more) {
    const text = [T.plainNote(basis), more].filter(Boolean).join('');
    if (!text) return null;
    const node = T.el('details', 'text-note ' + name);
    node.append(T.el('summary', null, summary), T.el('p', null, text));
    return node;
  }

  /**
   * One place in the Mass with more than one text. The text on the page stands as
   * any other; what may be read instead follows it, closed. Texts the book joins
   * by "or" are all set out, one after the other, and none is taken for the reader.
   */
  function renderProperChoice(input) {
    const T = input.T;
    const event = input.event;
    const selected = input.selected;
    const study = input.state && input.state.requestedMode === 'study';
    const wrapper = input.wrapper;
    wrapper.dataset.properChoice = event.group;
    wrapper.dataset.choiceState = event.selection.state;
    if (selected) wrapper.dataset.choiceSelection = selected;
    function candidate(option) {
      return adaptProperChoiceRequest(input.state, event.id, option.id, input.adapt);
    }
    const names = new Map(event.options.map(function (option) {
      return [option.id, choiceOptionName(T, event, option, input.properOf)];
    }));
    // What the day, its year or its Gospel has decided is not offered again.
    const closed = new Set(event.options.filter(function (option) {
      if (option.id === selected) return false;
      if (event.decided) return true;
      try { candidate(option); return false; } catch (_error) { return true; }
    }).map(function (option) { return option.id; }));
    const live = event.options.filter(function (option) { return !closed.has(option.id); });
    const shown = event.options.find(function (option) { return option.id === selected; }) ||
      (live.length === 1 ? live[0] : null);
    const basis = function (words) { return choiceNote(T, 'proper-choice-basis', words, event.choiceBasis); };
    const reading = isReading.test(input.label);

    function show(option) {
      let request;
      try { request = candidate(option); } catch (_error) { return; }
      const removals = ['alternative', '_candidate-alternative'];
      if (input.state.languages && input.state.languages.translationWitness &&
          !request.languages.translationWitness) removals.push('translation-witness', '_candidate-translation-witness');
      input.navigate({ 'proper-choices': JSON.stringify(request.properChoices) }, removals, {
        location: input.location, focus: input.focus
      });
    }
    const noted = new Set();
    function fill(node, option, heading, plain) {
      node.dataset.properChoiceOption = option.id;
      node.dataset.choiceStatus = selected === option.id ? 'selected' : (selected ? 'not-selected' : 'available');
      (option.events || []).forEach(function (one) {
        // What the book says of the place is said once, not at each of its texts.
        const note = one.seat && one.seat.frameNote;
        const member = note && noted.has(note.text)
          ? Object.assign({}, one, { seat: Object.assign({}, one.seat, { frameNote: null }) }) : one;
        if (note) noted.add(note.text);
        const rendered = input.renderMember(plain ? plainlyHeaded(member) : member, heading);
        rendered.classList.add('proper-choice-member');
        rendered.dataset.properChoiceMemberEvent = member.id;
        node.appendChild(rendered);
      });
      return node;
    }

    // A Mass the reader puts together lists its readings (reading-choices.js).
    const Lists = root.TriptychReadingChoices;
    if (Lists && !study && Lists.fits(live, input.properOf)) {
      return Lists.render(input, { live: live, shown: shown, show: show, fill: fill, basis: basis,
        button: choiceButton, place: function (option) {
          return citedPlace(option.events[0], input.properOf(option.events[0]));
        } });
    }

    if (shown) {
      wrapper.classList.add('is-settled');
      if (shown.omission) {
        const title = T.el(input.heading, 'proper-choice-title', input.label);
        title.id = input.titleId;
        wrapper.setAttribute('aria-labelledby', title.id);
        wrapper.append(title, T.el('p', 'proper-choice-note', 'Left out.'));
      } else wrapper.appendChild(fill(T.el('div', 'proper-choice-option'), shown, input.heading, true));
      const others = live.filter(function (option) { return option !== shown; });
      const named = ['principal', 'common'].indexOf(shown.id) >= 0;
      others.forEach(function (option) {
        if (option.omission) {
          wrapper.appendChild(basis('This may be left out.') || T.el('p', 'text-note', 'This may be left out.'));
          return;
        }
        const name = names.get(option.id);
        wrapper.appendChild(otherText(T, / form(?:$|:)/.test(name) || shown.omission ? name
          : (named ? 'May be ' + (reading ? 'read' : 'used') + ' instead: ' : 'Or: ') + name, function (node) {
          fill(node, option, undefined, true);
          node.append(...[choiceButton(T, 'Show this in its place', function () { show(option); }), basis('About this choice')].filter(Boolean));
        }));
      });
    } else {
      // A long list keeps its texts closed under their names.
      const listed = live.length > 4;
      if (listed) {
        const title = T.el(input.heading, 'proper-choice-title', input.label);
        title.id = input.titleId;
        wrapper.setAttribute('aria-labelledby', title.id);
        wrapper.appendChild(title);
      } else wrapper.setAttribute('aria-label', input.label);
      wrapper.appendChild(T.el('p', 'rite-direction', 'One of these is ' + (reading ? 'read.' : 'used.')));
      const options = T.el('div', 'proper-choice-options');
      // Texts with headings of their own need no second name.
      const heads = live.filter(function (option) { return !option.omission; }).map(function (option) {
        return option.events[0] && plainlyHeaded(option.events[0]);
      }).map(function (member) { return member && (member.heading || member.editionSlotLabel); });
      const headed = new Set(heads).size === heads.length;
      live.forEach(function (option) {
        const only = choiceButton(T, 'Show only this one', function () { show(option); });
        if (option.omission) { options.appendChild(T.el('p', 'rite-direction', 'Or this is left out.')); return; }
        if (listed) {
          options.appendChild(otherText(T, names.get(option.id), function (node) {
            fill(node, option, undefined, true);
            node.appendChild(only);
          }));
          return;
        }
        const node = T.el('section', 'proper-choice-option');
        node.setAttribute('aria-label', names.get(option.id));
        const own = headed ? '' : choiceOwnName(T, event, option);
        if (own) node.appendChild(T.el('p', 'proper-choice-option-title', own));
        const proper = option.events.length === 1 && input.properOf && input.properOf(option.events[0]);
        fill(node, option, input.heading, headed || own || proper && citedPlace(option.events[0], proper));
        node.appendChild(only);
        options.appendChild(node);
      });
      wrapper.append(...[options, basis('About this choice')].filter(Boolean));
    }
    if (study && closed.size) {
      const unused = basis('Not used on this day') || T.el('details', 'text-note proper-choice-basis');
      if (!unused.firstChild) unused.appendChild(T.el('summary', null, 'Not used on this day'));
      event.options.filter(function (option) { return closed.has(option.id); }).forEach(function (option) {
        unused.appendChild(otherText(T, names.get(option.id), function (node) { fill(node, option, undefined, true); }));
      });
      wrapper.appendChild(unused);
    }
    return wrapper;
  }

  /** What a source condition says, for the reader who knows whether it holds. */
  function conditionWords(T, condition) {
    if (condition.fact === 'mass-in-evening') return condition.is ? 'At an evening Mass' : 'Before the evening';
    if (condition.fact === 'ascension-on-following-sunday') {
      return 'Where the Ascension is kept on ' + (condition.is ? 'the following Sunday' : 'Thursday');
    }
    const read = /-sunday-(.+?)-(\d+)-(\d+)-(\d+)-actually-read$/.exec(condition.fact);
    if (!read) return T.titleCase(condition.fact.replace(/-/g, ' ')) + (condition.is ? '' : ': no');
    return 'If ' + T.titleCase(read[1].replace(/-/g, ' ')) + ' ' + read[2] + ':' + read[3] + '-' + read[4] +
      ' was ' + (condition.is ? '' : 'not ') + 'read on Sunday';
  }

  /**
   * The readings a day may have in place of those shown, each at the reading it
   * replaces. Where the book ranks none first, all stand at their place in full.
   */
  function attachOtherReadings(input) {
    const T = input.T;
    const prefix = input.prefix || '';
    const course = function (id) { return String(id || '').replace(/-(?:longer|shorter)$/, ''); };
    const nodeOf = function (id) {
      return id && Array.from(input.root.querySelectorAll('[data-semantic-event-id]')).find(function (node) {
        return node.dataset.semanticEventId === id;
      }) || null;
    };
    const ends = new Map();
    function title(path, chosen) {
      const cited = path.events.filter(function (event) { return isReading.test(event.editionSlotLabel || ''); })
        .map(function (event) { return citedPlace(event, input.properOf(event)); }).filter(Boolean);
      const places = cited.join('; ');
      const form = /-(longer|shorter)$/.exec(path.id);
      if (form && course(path.id) === course(chosen)) return T.titleCase(form[1]) + ' form: ' + places;
      const year = /^(?:optional-material|native|year)-([abc])(?:-|$)/.exec(path.id);
      const said = year ? 'the readings of Year ' + year[1].toUpperCase() + ' may be used instead'
        : (cited.length > 1 ? 'these readings may be used instead: ' : 'may be read instead: ') + places;
      return path.condition ? conditionWords(T, path.condition) + ', ' + said : said.charAt(0).toUpperCase() + said.slice(1);
    }
    function show(relation, path) {
      const request = properChoiceRequest(input.state, relation.id, path.id);
      relation.ownedChoiceIds.forEach(function (id) { delete request.properChoices[id]; });
      const first = path.events[0].id;
      input.navigate({ 'proper-choices': JSON.stringify(request.properChoices) }, ['alternative', '_candidate-alternative'], {
        location: { kind: 'event', id: prefix + first },
        focus: input.focus ? input.focus(prefix + first) : 'event'
      });
    }
    (input.result.otherReadings || []).forEach(function (relation) {
      const basis = function (parent) {
        const node = choiceNote(T, 'source-path-note', 'About this choice', relation.basis);
        if (node) parent.appendChild(node);
      };
      function fill(node, path, heading) {
        path.events.forEach(function (event) { node.appendChild(input.renderMember(plainlyHeaded(event), heading)); });
        if (path.shorter && path.shorter.events.length) {
          node.appendChild(otherText(T, title(path.shorter, path.id), function (inner) {
            path.shorter.events.forEach(function (event) { inner.appendChild(input.renderMember(plainlyHeaded(event), heading)); });
          }));
        }
      }
      if (relation.chosen) {
        relation.paths.forEach(function (path) {
          const at = nodeOf(path.replaces[0]) || nodeOf(path.before);
          if (!at) return;
          const node = otherText(T, title(path, relation.chosen), function (inner) {
            fill(inner, path, 'h3');
            if (path.selectable) inner.appendChild(choiceButton(T, 'Show this in its place', function () { show(relation, path); }));
            basis(inner);
          });
          node.dataset.sourcePathChoice = relation.id;
          node.dataset.sourcePathOption = path.id;
          if (!path.replaces.length) { at.before(node); return; }
          (ends.get(at) || at).after(node);
          ends.set(at, node);
        });
        return;
      }
      const at = nodeOf(relation.paths[0].before);
      const wrapper = T.el('section', 'source-path-choice');
      wrapper.dataset.sourcePathChoice = relation.id;
      wrapper.appendChild(T.el('p', 'rite-direction', 'One of these is read.'));
      relation.paths.forEach(function (path) {
        const option = T.el('section', 'proper-choice-option');
        option.dataset.sourcePathOption = path.id;
        const year = /^(?:optional-material|native|year)-([abc])(?:-|$)/.exec(path.id);
        const name = path.condition ? conditionWords(T, path.condition) : year ? 'Year ' + year[1].toUpperCase() : null;
        if (name) option.appendChild(T.el('p', 'proper-choice-option-title', name));
        fill(option, path, 'h2');
        if (path.selectable) option.appendChild(choiceButton(T, 'Show only this one', function () { show(relation, path); }));
        wrapper.appendChild(option);
      });
      basis(wrapper);
      if (at) at.before(wrapper);
      else input.root.appendChild(wrapper);
    });
    if (root.TriptychReadingChoices) root.TriptychReadingChoices.attachOverview(input);
  }

  /** The source paths as one set of radio buttons. The terminal reader reads this control back. */
  function attachSourcePathChoices(input) {
    const T = input.T;
    const first = input.root.firstChild;
    const prefix = input.prefix || '';
    function label(id) { return T.titleCase(String(id).replace(/[-_]+/g, ' ')); }
    /** One course of readings: whose year it is, or its place in the Bible or the Lectionary. */
    function pathName(id) {
      if (id === 'common') return 'Readings for any year';
      if (id === 'ferial') return 'Readings of the weekday';
      const block = /^(with|without)-parenthesized-block$/.exec(id);
      if (block) return label(block[1]) + ' the verses in brackets';
      const course = /^course-(\d+)$/.exec(id);
      if (course) return 'Lectionary no. ' + course[1];
      const row = /^(.+?)(?:-year)?(?:-([abc]|ab))?(?:-optional)?(?:-(gospel|firstreading))?(?:-(longer|shorter))?$/.exec(id);
      const years = row[2] ? 'Year ' + row[2].toUpperCase().split('').join(' or ') : '';
      const verse = /^([a-z]+)-(\d+)-(\d+)-(\d+)$/.exec(row[1]);
      const own = /^(?:native|optional-material|year)$/.test(row[1]);
      return [own ? years + ' readings' : verse ? label(verse[1]) + ' ' + verse[2] + ':' + verse[3] + '-' + verse[4] : label(row[1]),
        own ? '' : years,
        row[4] ? row[4] + ' ' + ({ gospel: 'Gospel', firstreading: 'first reading' }[row[3]] || 'form') : '']
        .filter(Boolean).join(', ');
    }
    /** The part of the Mass a course decides; the page's title names the day. */
    function pathPart(id) {
      const part = /(first|second)-reading$|(gospel)$|(psalm)/.exec(id);
      return !part ? 'readings' : part[1] ? part[1] + ' reading' : part[2] ? 'Gospel' : 'psalm';
    }
    function condition(path) {
      const when = path && path.condition;
      return when ? ' Condition: ' + label(when.fact) +
        (when.in ? ' in ' + when.in.map(label).join(', ') : '') + '.' : '';
    }
    (input.result.sourcePathChoices || []).forEach(function (relation) {
      const wrapper = T.el('section', 'source-path-choice');
      wrapper.dataset.sourcePathChoice = relation.id;
      const selected = relation.paths.find(function (path) { return path.id === relation.selection.option; });
      const basis = choiceNote(T, 'source-path-note', 'About this choice', relation.basis, condition(selected));
      const controls = T.el('fieldset', 'ordinary-choice source-path-controls');
      controls.dataset.optionGroup = relation.id;
      controls.dataset.optionBranch = prefix;
      controls.appendChild(T.el('legend', null, 'Choose one: ' + pathPart(relation.id.split('/').pop())));
      const options = T.el('div', 'ordinary-choice-options');
      relation.paths.forEach(function (path) {
        const option = T.el('label', 'ordinary-choice-option');
        const radio = root.document.createElement('input');
        radio.type = 'radio';
        radio.name = 'reader-source-path-' + prefix + relation.id;
        radio.value = path.id;
        radio.checked = relation.selection.state === 'selected' && relation.selection.option === path.id;
        function candidate() {
          const request = properChoiceRequest(input.state, relation.id, path.id);
          relation.ownedChoiceIds.forEach(function (id) { delete request.properChoices[id]; });
          Object.assign(request.properChoices, path.choices, { [relation.id]: path.id });
          const result = input.adapt(request);
          const choice = (result.sourcePathChoices || []).find(function (row) { return row.id === relation.id; });
          const actual = choice && choice.paths.find(function (row) { return row.id === path.id; });
          if (!choice || choice.selection.state !== 'selected' || choice.selection.option !== path.id ||
              !actual || actual.applicability.state !== 'applicable') {
            throw new Error('source path is not admitted by the owning adapter');
          }
          if (choice.focusEventId && !(result.events || []).some(function (event) { return event.id === choice.focusEventId; })) {
            throw new Error('source path focus is absent from its admitted semantic events');
          }
          return { request: request, choice: choice };
        }
        radio.disabled = path.applicability.state !== 'applicable';
        if (!radio.disabled) {
          try { candidate(); } catch (_error) { radio.disabled = true; }
        }
        radio.addEventListener('change', function () {
          if (!radio.checked || radio.disabled) return;
          let next;
          try { next = candidate(); } catch (_error) { return; }
          const event = next.choice.focusEventId && prefix + next.choice.focusEventId;
          input.navigate({ 'proper-choices': JSON.stringify(next.request.properChoices) },
            ['alternative', '_candidate-alternative'], {
              location: event ? { kind: 'event', id: event } : null,
              focus: event ? { kind: 'proper-choice-result', event: event } : {
                kind: 'source-path-option', group: relation.id, option: path.id, branch: prefix
              }
            });
        });
        option.appendChild(radio);
        option.appendChild(root.document.createTextNode(pathName(path.id) +
          (path.standing === 'principal' ? '' : ' (' + path.standing + ')') +
          (!radio.disabled ? '' : (path.applicability.state === 'unresolved' ? ' — not settled for this day.' : ' — not on this day.') +
            condition(path))));
        options.appendChild(option);
      });
      controls.appendChild(options);
      wrapper.append(...[controls, basis].filter(Boolean));
      if (relation.beforeEventId) {
        const target = Array.from(input.root.querySelectorAll('[data-semantic-event-id]')).find(
          function (node) { return node.dataset.semanticEventId === relation.beforeEventId; }
        );
        if (!target) throw new Error('source path has no existing rendering placement');
        target.before(wrapper);
      } else input.root.insertBefore(wrapper, first);
    });
  }

  function sourcePrayerWitness(input, rows) {
    const id = input.state.languages.translationWitness;
    if (!id || !rows.length) return null;
    const report = input.T.summarizeCoverage(rows.flatMap(row => input.T.coverageUnitsOf(row.proper)));
    return input.T.coverageWitnesses(report, input.state.languages.orations).some(row =>
      row.id === id || (row.aliases || []).includes(id)) ? id : null;
  }

  function prayerSourceHref(input, mass, formId, index, witness) {
    const url = new URL('index.html', root.location.href);
    url.search = root.location.search;
    const state = input.state;
    const params = new URLSearchParams({missal: input.structure.calendar, type: mass.kind,
      mass: mass.key, bible: state.bible.id, orations: state.languages.orations, mode: 'read'});
    if (formId !== 'main') params.set('form', formId);
    if (state.textDisplay) params.set('text-display', state.textDisplay);
    if (state.scriptureCompanion) params.set('scripture-companion', state.scriptureCompanion.id);
    if (witness) params.set('translation-witness', witness);
    if (index >= 0) {
      const disposition = mass.propers[index].ordinary_disposition;
      const location = disposition && disposition.kind === 'alternative'
        ? ['proper-choice', input.structure.calendar, mass.key, formId, disposition.group].join('/')
        : ['proper', input.structure.calendar, mass.key, String(index + 1).padStart(3, '0')].join('/');
      params.set('location', location);
    }
    url.hash = params.toString();
    return url.href;
  }

  function memorialPrayerControl(input, role, sources, feria) {
    const T = input.T;
    const control = T.el('details', 'reader-inline-control memorial-prayer-source');
    control.dataset.memorialPrayer = role;
    const summary = T.el('summary');
    const summaryLabel = T.el('span', 'inline-control-label', role);
    const summaryAction = T.el('span', 'inline-control-action', 'Choose');
    summary.append(summaryLabel, summaryAction);
    control.appendChild(summary);
    const picker = T.el('select');
    const label = T.el('label', null, 'Prayer source ');
    label.appendChild(picker);
    control.appendChild(label);
    const content = T.el('div', 'memorial-prayer-preview');
    content.setAttribute('aria-live', 'polite');
    control.appendChild(content);
    const source = T.el('a', 'composed-note', 'Memorial in the 2002 Missal');
    T.pointTo(source, sources.url);
    control.appendChild(source);

    const options = new Map();
    function appendOption(parent, text, value) {
      const option = T.el('option', null, text);
      option.value = value;
      parent.appendChild(option);
    }
    function addSource(parent, mass, form, qualification, groupId) {
      const value = [groupId, mass.key, form.id].join('/');
      if (options.has(value)) return;
      options.set(value, {mass: mass.key, form: form.id, label: formName(form), qualification: qualification});
      appendOption(parent, formName(form), value);
    }
    function initialize() {
      if (!control.open || picker.options.length) return;
      appendOption(picker, 'Choose a source', '');
      for (const group of sources.groups) {
        if (group.season && input.season && (group.season === 'outside-easter'
          ? input.season === 'easter' : group.season !== input.season)) continue;
        const mass = input.structure.masses.find(function (one) { return one.key === group.mass; });
        const optgroup = T.el('optgroup');
        optgroup.label = group.label;
        for (const formId of group.form_ids) {
          const form = mass.forms.find(function (one) { return one.id === formId; });
          addSource(optgroup, mass, form, group.qualification, group.id);
        }
        if (optgroup.childElementCount) picker.appendChild(optgroup);
      }
      if (feria) {
        const weekday = input.structure.masses.find(function (one) { return one.key === feria.mass; });
        if (feria.options.length) {
          const weekdays = T.el('optgroup');
          weekdays.label = weekday.name + ' · permitted prayer sources';
          feria.options.forEach(function (owner) {
            addSource(weekdays, {key: owner.id}, {id: 'main', name: owner.label},
              weekday.name + ' · ' + feria.locus, 'feria');
          });
          picker.appendChild(weekdays);
        } else addSource(picker, weekday, {id: 'main', name: weekday.name}, null, 'feria');
      }
      if (!feria && sources.current_feria) {
        const note = T.el('p', 'composed-note', 'For a memorial celebrated on a weekday, GIRM 363 also permits that weekday’s prayer.');
        control.insertBefore(note, source);
      }
    }
    control.addEventListener('toggle', initialize);
    picker.addEventListener('change', async function () {
      const key = picker.value;
      const choice = options.get(key);
      content.replaceChildren();
      summaryLabel.textContent = choice ? role + ' · ' + choice.label : role;
      summaryAction.textContent = choice ? 'Change' : 'Choose';
      if (!choice) return;
      try {
        await root.LiturgyReaderProperPayload.hydrate({
          structure: input.structure, roots: [choice.mass], load: input.load
        });
        if (picker.value !== key) return;
        const mass = input.structure.masses.find(function (one) { return one.key === choice.mass; });
        const rows = mass.propers.map(function (proper, index) { return {proper: proper, index: index}; })
          .filter(function (row) { return row.proper.form_id === choice.form && row.proper.name === role; });
        const january = feria && feria.mass === mass.key && root.MassAssembly.januaryWeekdayPrayers({
          mass: mass, derived: input.derived, branch: input.branch});
        if (january) {
          const prayer = january.prayers.find(one => one.role === role);
          if (prayer) {
            content.appendChild(T.renderJanuaryPrayer(prayer, january, input.state, 'h4'));
            return;
          }
        }
        if (choice.qualification) content.appendChild(T.el('p', 'composed-note', choice.qualification));
        if (!rows.length) content.appendChild(T.el('p', 'composed-note',
          'This weekday has no fixed prayer here. Consult its appointed prayer choices.'));
        const link = T.el('a', null, rows.length ? 'Open this prayer in its Mass' : 'Open the weekday prayers');
        const witness = sourcePrayerWitness(input, rows);
        link.href = prayerSourceHref(input, mass, choice.form, rows.length ? rows[0].index : -1, witness);
        content.appendChild(link);
        const english = T.prayerWitness(mass, choice.form, role);
        if (english && input.state.languages.orations === 'en') content.appendChild(T.publishedPrayerLink(english));
        for (const witness of T.missalWitnessLinks(mass, choice.form)) {
          if (witness.language !== 'la' || witness.scope !== 'form') continue;
          const anchor = T.el('a', null, witness.edition_label + ' · ' + witness.locus);
          T.pointTo(anchor, witness.url);
          content.appendChild(anchor);
        }
        if (!rows.length) return;
        const preview = T.el('div');
        let revision = 0;
        async function show(row) {
          const serial = ++revision;
          preview.replaceChildren();
          if (!row) return;
          const citations = T.citationsOf({propers: [row.proper]});
          let fragments = input.fragments;
          if (citations.length) {
            try { fragments = await T.fetchFragments(input.bible, citations, input.state, input.bibles); }
            catch (_error) {
              if (serial === revision) preview.textContent = 'The selected Scripture text could not be loaded.';
              return;
            }
          }
          if (serial !== revision || picker.value !== key) return;
          preview.replaceChildren(T.renderProper(row.proper, input.bible, fragments, {
            numbering: input.structure.numbering, orations: input.state.languages.orations,
            textDisplay: input.state.textDisplay, translationWitness: witness,
            structure: input.structure, heading: 'h4'
          }));
        }
        if (rows.length === 1) await show(rows[0]);
        else {
          const variants = T.el('select');
          const field = T.el('label', null, 'Prayer variant ');
          field.appendChild(variants);
          appendOption(variants, 'Choose a variant', '');
          rows.forEach(function (row, ordinal) {
            appendOption(variants, 'Option ' + (ordinal + 1), String(ordinal));
          });
          variants.addEventListener('change', function () {
            show(variants.value ? rows[Number(variants.value)] : null);
          });
          content.appendChild(field);
        }
        content.appendChild(preview);
      } catch (_error) {
        if (picker.value === key) content.replaceChildren(T.el('p', 'composed-note',
          'This prayer source could not be loaded. The memorial source is available below.'));
      }
    });
    return control;
  }

  function votiveChantChooser(input) {
    const chants = input.mass.off_date_chants;
    if (!chants || !chants.length) return null;
    const T = input.T;
    const control = T.el('details', 'reader-inline-control memorial-prayer-source votive-chant-chooser');
    control.dataset.votiveMass = input.mass.key;
    const summary = T.el('summary');
    summary.append(
      T.el('span', 'inline-control-label', 'Seasonal and votive chants'),
      T.el('span', 'inline-control-action', 'Choose')
    );
    control.appendChild(summary);
    const select = T.el('select');
    const label = T.el('label', null, 'Off-date provision ');
    label.appendChild(select);
    control.appendChild(label);
    select.appendChild(T.el('option', null, 'Choose a chant'));
    chants.forEach(chant => {
      const option = T.el('option', null, chant.label);
      option.value = chant.id;
      select.appendChild(option);
    });
    const preview = T.el('div', 'votive-chant-preview');
    preview.setAttribute('aria-live', 'polite');
    control.appendChild(preview);
    select.addEventListener('change', async () => {
      const chant = chants.find(one => one.id === select.value);
      preview.replaceChildren();
      if (!chant) return;
      const witness = T.el('a', null, chant.source.edition_label + ' · ' + chant.source.locus);
      T.pointTo(witness, chant.source.url);
      preview.appendChild(witness);
      const common = chant.common;
      if (!common) {
        preview.appendChild(T.el('p', 'composed-note', 'Consult the 1962 facsimile for the chant wording.'));
        return;
      }
      try {
        await root.LiturgyReaderProperPayload.hydrate({
          structure: input.structure, load: input.load, roots: [common.mass]});
        const mass = input.structure.masses.find(one => one.key === common.mass);
        const proper = mass && mass.propers[common.index];
        if (!proper || proper.name !== chant.role) throw new Error('Missing Common chant');
        const fragments = await T.fetchFragments(input.bible, T.citationsOf({propers: [proper]}), input.state, input.bibles);
        if (select.value !== chant.id) return;
        preview.appendChild(T.el('p', 'composed-note', common.label + ' · ' + common.qualification));
        preview.appendChild(T.renderProper(proper, input.bible, fragments, {structure: input.structure,
          numbering: input.structure.numbering, orations: input.state.languages.orations,
          textDisplay: input.state.textDisplay, heading: 'h4'}));
      } catch (_error) {
        if (select.value === chant.id) preview.appendChild(T.el('p', 'composed-note', 'The Common chant could not be loaded.'));
      }
    });
    return control;
  }

  function januaryPrayerChooser(input) {
    const source = input.mass.january_prayer_sources;
    if (!source) return null;
    const T = input.T;
    const chooser = T.el('details', 'reader-inline-control memorial-prayer-source january-prayer-chooser');
    const summary = T.el('summary');
    summary.append(
      T.el('span', 'inline-control-label', 'Prayers for the weekday of Christmas Time'),
      T.el('span', 'inline-control-action', 'Choose')
    );
    chooser.appendChild(summary);
    function select(label, entries) {
      const field = T.el('label', null, label + ' ');
      const picker = T.el('select');
      for (const [value, text] of entries) {
        const opt = T.el('option', null, text);
        opt.value = value;
        picker.appendChild(opt);
      }
      field.appendChild(picker);
      chooser.appendChild(field);
      return picker;
    }
    const weekday = select('Weekday', [['','Choose a weekday']].concat(source.weekdays.map(row => [row.weekday, row.label])));
    const phase = select('Local observance', [['','Choose an observance'],
      ['before-epiphany','Before Epiphany'], ['after-epiphany','After Epiphany']]);
    const preview = T.el('div', 'january-prayer-preview');
    preview.setAttribute('aria-live', 'polite');
    chooser.appendChild(preview);
    chooser.addEventListener('change', async function () {
      preview.replaceChildren();
      if (!weekday.value || !phase.value) return;
      try {
        if (!root.MassAssembly) await import('./assembly-model.js');
        const selection = root.MassAssembly.januaryPrayerSelection(source, Number(weekday.value), phase.value);
        if (!selection) return;
        preview.replaceChildren(...selection.prayers.map(prayer => T.renderJanuaryPrayer(prayer, selection, input.state, 'h3')));
        const antiphons = T.el('a', null, selection.label + ' · English Entrance and Communion antiphons');
        T.pointTo(antiphons, selection.english_url);
        preview.appendChild(antiphons);
      } catch (_error) {
        preview.textContent = 'The weekday prayers could not be loaded.';
      }
    });
    const link = T.el('a', 'composed-note', 'Weekday rubric in the 2002 Missal');
    T.pointTo(link, source.rule_url);
    chooser.appendChild(link);
    return chooser;
  }

  function attachMemorialPrayers(input) {
    const sources = input.mass.memorial_prayer_sources;
    if (!sources) return;
    const feria = input.branch && root.MassAssembly.memorialFeriaPrayerSources(input);
    const slots = {'Prayer over the Offerings': 'praeparatio-donorum/super-oblata',
      'Prayer after Communion': 'ritus-communionis/post-communionem'};
    sources.roles.forEach(function (role) {
      const control = memorialPrayerControl(input, role, sources, feria);
      const seat = input.root.querySelector('[data-semantic-event-id="ordinary-element/' + slots[role] + '"]');
      if (seat) seat.after(control);
      else {
        const communion = role === 'Prayer over the Offerings' &&
          Array.from(input.root.querySelectorAll('[data-reader-locus-unit]')).find(function (one) {
            return one.dataset.readerLocusUnit === 'Communion Antiphon';
          });
        if (communion) communion.before(control);
        else input.root.appendChild(control);
      }
    });
  }

  const formGlosses = new Map([
    ['Ad primam Missam in nocte', 'First Mass at night'],
    ['Ad secundam Missam in aurora', 'Second Mass at dawn'],
    ['Ad tertiam Missam in die', 'Third Mass in the day']
  ]);

  function formDisplayParts(form) {
    if (!form) return { label: '', shortLabel: '', original: null };
    const name = form.name || form.id;
    if (formGlosses.has(name)) {
      const gloss = formGlosses.get(name);
      return { label: gloss, shortLabel: gloss, original: name };
    }
    const full = dayFormLabel(form);
    const shortLabel = name.replace(/\s*\([^)]*\)\s*$/, '').trim() || name;
    return { label: full, shortLabel: shortLabel, original: null };
  }

  /** A form's name as a reader says it: which witness attests it stands with its sources. */
  function formName(form) { return (form.name || form.id).replace(/ \(2002 witness\)$/, ''); }

  function dayFormLabel(form) {
    const name = formName(form);
    if (formGlosses.has(name)) return formGlosses.get(name) + ' · ' + name;
    return form.celebrated && form.celebrated.when === 'evening-before'
      ? name + ' (preceding evening)' : name;
  }

  function dayFormTitle(T, form) {
    const title = T.el('span', 'reader-form-title');
    const gloss = formGlosses.get(form.name);
    if (gloss) {
      title.appendChild(T.el('span', null, gloss));
      const original = T.el('span', 'reader-form-original', ' ' + form.name);
      original.lang = 'la';
      title.appendChild(original);
    } else title.textContent = dayFormLabel(form);
    return title;
  }

  /** The version of the prayers when no one book is chosen: each text from a book that has it. */
  const ANY_VERSION = 'Whichever has the text';

  const DAY_KINDS = {
    sunday: 'Sunday', feast: 'feast', solemnity: 'solemnity', memorial: 'memorial',
    'optional-memorial': 'optional memorial', commemoration: 'commemoration',
    'commemoration-of-the-dead': 'commemoration of the dead', feria: 'weekday', weekday: 'weekday',
    vigil: 'vigil', 'day-within-an-octave': 'day within an octave',
    'sacred-triduum': 'day of the Sacred Triduum', triduum: 'day of the Easter Triduum'
  };
  const CLASS_WORDS = {I: 'First-class', II: 'Second-class', III: 'Third-class', IV: 'Fourth-class'};

  /** The rank of a day in plain words; a rule that covers two kinds of day names the one it is. */
  function dayRank(winner) {
    if (!winner) return '';
    if (winner.rank || winner.grade) return winner.rank || winner.grade;
    const name = String(winner.name || '') + ' ' + String(winner.key || '');
    const kind = winner.nature === 'solemnity-or-sunday' ? (/sunday/i.test(name) ? 'Sunday' : 'solemnity')
      : winner.nature === 'vigil-or-octave-day' ? (/octave/i.test(name) ? 'octave day' : 'vigil')
        : DAY_KINDS[winner.nature] || '';
    const words = CLASS_WORDS[winner.class] ? CLASS_WORDS[winner.class] + ' ' + (kind || 'day') : kind;
    return words.charAt(0).toUpperCase() + words.slice(1);
  }

  const dayStanding = {
    said: 'Mass of the day', option: 'May also be said', additional: 'Additional Mass',
    commemorated: 'Commemorated', displaced: 'Not said on this day', unresolved: 'Order not settled'
  };

  /** The Masses this day offers, with the one shown. A memorial that gives only its Collect is not one of them. */
  function offeredMasses(branch, shown) {
    return (branch && branch.readable || []).filter(function (row) { return !row.collect_only || row.key === shown; });
  }

  function standingLabel(state) { return state ? dayStanding[state] || root.Triptych.titleCase(state) : ''; }

  function readableLabel(row) {
    return root.Triptych.titleText(row.label || row) + (row.state ? ' · ' + standingLabel(row.state) : '');
  }

  /** A day with several Masses, or a Mass with several forms: each by name, none before the others. */
  function dayChoiceSection(T, input) {
    const choice = input.choice;
    const properForm = input.properForm;
    const readingChoice = choice.kind === 'unresolved-reading-choice';
    const count = ['', '', 'two', 'three', 'four', 'five', 'six'][choice.options.length] || String(choice.options.length);
    const titleText = properForm ? 'Forms of this Mass' : 'Masses for this day';
    const section = T.el('section', 'candidate-choice ' +
      (properForm ? 'proper-form-choice' : 'calendar-formulary-choice'));
    section.dataset.unresolvedChoice = choice.id;
    section.tabIndex = -1;
    // The calendar prefers none of them.
    const lead = T.el('p', 'candidate-choice-lead', properForm ? 'This Mass has ' + count + ' forms.'
      : readingChoice ? 'The calendar does not settle which Mass is said on this day.'
        : (count === 'two' ? 'Either' : 'Any one') + ' of ' + count + ' Masses may be said on this day.');
    const baseId = properForm ? 'proper-form-choice' : 'calendar-formulary-choice';
    lead.id = baseId + input.suffix;
    section.setAttribute('aria-labelledby', lead.id);
    section.appendChild(lead);
    if (!properForm) section.appendChild(T.el('p', 'candidate-choice-reason', choice.reason));

    const form = T.el('div', 'candidate-choice-form');
    form.dataset.choice = choice.id;
    const fieldset = T.el('fieldset');
    fieldset.appendChild(T.el('legend', 'visually-hidden', titleText));
    fieldset.appendChild(dayChoiceOptions(T,
      choice.options.map(function (option) { return { id: option.id, row: input.readable.get(option.id) }; }),
      properForm, input.read, input.language));
    form.appendChild(fieldset);
    section.appendChild(form);
    (input.before || []).forEach(function (one) {
      const line = T.el('p', 'candidate-choice-before', 'On the evening before: ');
      line.appendChild(choiceButton(T, one.name || one.id, function () { input.read(one.id); }));
      section.appendChild(line);
    });
    const loci = new Set((choice.sourceHooks || []).filter(function (one) { return one.kind === 'locus'; })
      .map(function (one) { return one.id; }).concat(input.offered.map(function (row) { return row.locus; }))
      .map(T.rulePlace).filter(Boolean));
    if (loci.size) {
      const sources = T.el('details', 'text-note candidate-choice-locus');
      sources.appendChild(T.el('summary', null, 'Sources'));
      loci.forEach(function (words) { sources.appendChild(T.el('p', null, words)); });
      section.appendChild(sources);
    }
    const others = input.others.filter(function (row) { return !row.collect_only; });
    if (others.length) {
      const additional = T.el('details', 'candidate-other-readings');
      additional.appendChild(T.el('summary', null, 'Other Masses of this day'));
      others.forEach(function (row) {
        const button = T.el('button', 'candidate-choice-apply', readableLabel(row));
        button.type = 'button';
        button.addEventListener('click', function () {
          input.readOther(row.key);
        });
        additional.appendChild(button);
      });
      section.appendChild(additional);
    }
    return { node: section, choice: choice, title: titleText, id: lead.id };
  }

  const officeOfMass = /^(?:Private )?Mass of the (?:feast|day|vigil|(?:Lenten )?feria|Office of the day)$/;

  /** One press opens each Mass a day offers; none is preselected. */
  function dayChoiceOptions(T, rows, isForm, choose, language) {
    const options = T.el('div', 'candidate-choice-options');
    rows.forEach(function (one) {
      const button = T.el('button', 'candidate-choice-option');
      button.type = 'button';
      button.dataset.choiceOption = one.id;
      const words = T.el('span', 'candidate-choice-words');
      words.appendChild(isForm ? dayFormTitle(T, one.row) : T.nameNode(one.row.label || one.row.name || one.id, language));
      // "Mass of the feast" says which kind of Mass; the reader also wants its name.
      if (!isForm && one.row.name && officeOfMass.test(one.row.label)) words.lastChild.append(': ', T.nameNode(one.row.name, language));
      // Equal Masses carry their reason, never a rank among themselves.
      if (!isForm && one.row.why) words.appendChild(T.el('small', null, one.row.why));
      button.appendChild(words);
      button.addEventListener('click', function () { choose(one.id); });
      options.appendChild(button);
    });
    return options;
  }

  /** Where a feast is kept on its own day, or moved to the Sunday. */
  function regionWords(T, option) {
    const kept = /^(epiphany|ascension|corpus-christi)-(january-6|thursday|transferred-to-sunday)$/.exec(option || '');
    if (!kept) return !option || option === 'universal' ? 'The whole Church' : T.titleCase(option);
    return 'Where ' + (kept[1] === 'corpus-christi' ? 'Corpus Christi' : 'the ' + T.titleCase(kept[1])) + ' is kept on ' +
      { 'january-6': '6 January', thursday: 'Thursday', 'transferred-to-sunday': 'Sunday' }[kept[2]];
  }

  /** A link to this date with some of its address changed. A Mass or a place on the page stays behind. */
  function sameDay(updates, words) {
    const link = root.document.createElement('a');
    link.href = Preferences.addressWith(root.location, updates,
      ['mass', 'form', 'location', 'proper-choices', 'translation-witness', 'oration-mass', 'oration-territory']);
    link.appendChild(typeof words === 'string' ? root.document.createTextNode(words) : words);
    return link;
  }

  /* "7 January, or the Monday after the Epiphany" names one set of readings by
   * both ways of keeping the feast. A day that keeps it one way has one name. */
  function nameKept(name, option) {
    const both = /^(\d+ January), or the (\w+ after the Epiphany)$/.exec(name || '');
    if (!both || !/^epiphany-/.test(option || '')) return name;
    return option === 'epiphany-january-6' ? both[1] + ', a Weekday of Christmas Time' : both[2];
  }

  /** Which place's calendar the page follows, and the way to the other. */
  function regionNote(T, held) {
    const options = held.derived && held.derived.options || [];
    const at = /^(epiphany|ascension|corpus-christi)-(.+)$/;
    const shown = at.exec(held.branch && held.branch.option || '');
    const other = shown && options.find(function (one) { return one !== held.branch && at.exec(one.option || ''); });
    if (!other) return null;
    const feast = shown[1] === 'corpus-christi' ? 'Corpus Christi' : 'the ' + T.titleCase(shown[1]);
    const day = function (option) { return option === 'transferred-to-sunday' ? 'Sunday' : option === 'thursday' ? 'Thursday' : '6 January'; };
    const saved = Preferences.read(root)[shown[1]];
    const moved = shown[2] === 'transferred-to-sunday';
    const why = saved && (saved === 'sunday') === moved ? ', as in your settings'
      : moved ? '' : ', its day in the general calendar';
    const note = T.el('p', null, 'This page keeps ' + feast + ' on ' + day(shown[2]) + why + '. Where it is kept on ' +
      day(at.exec(other.option)[2]) + ', this day is ');
    const name = other.winner && other.winner.name || (other.choice && other.choice.among.find(function (one) { return one.underlying; }) || {}).name;
    const kept = nameKept(name, other.option);
    note.append(sameDay({ [shown[1]]: moved ? (shown[1] === 'epiphany' ? 'january-6' : 'thursday') : 'sunday' },
      kept !== name ? kept : name ? T.nameNode(name, held.state && held.state.languages.orations) : 'an ordinary weekday'), '.');
    return note;
  }

  /** The memorials a weekday leaves free, or the weekday under the memorial that is shown. */
  function memorialNote(T, held) {
    const among = held.branch && held.branch.choice && held.branch.choice.among || [];
    const day = among.find(function (one) { return one.underlying; });
    const shown = held.result && held.result.resolved && held.result.resolved.formulary;
    if (!day || !among.some(function (one) { return one.key === shown; })) return null;
    const link = function (one) { return sameDay({ mass: one.key }, T.nameNode(one.name, held.state && held.state.languages.orations)); };
    if (shown !== day.key) {
      const note = T.el('p', null, 'An optional memorial. The weekday may be kept instead: ');
      note.append(link(day), '.');
      return note;
    }
    const free = among.filter(function (one) { return one !== day; });
    const note = T.el('p', null, free.length > 1 ? 'One of these may be kept today: ' : '');
    free.forEach(function (one, index) {
      if (index) note.append('; ');
      note.append(link(one));
    });
    note.append(free.length > 1 ? '.' : ' may be kept today.');
    return note;
  }

  /** A memorial that may give this day its Collect, and nothing else (GIRM 355 a). */
  function collectNote(T, held) {
    const branch = held.branch || {};
    const shown = held.result && held.result.resolved && held.result.resolved.formulary;
    const orations = branch.orations && branch.orations.all || [];
    const memorials = orations[0] && orations[0].alternatives || [];
    const named = function (name) { return T.nameNode(name, held.state && held.state.languages.orations); };
    const day = (branch.readable || []).find(function (row) { return row.state === 'said'; });
    if (!memorials.length || !day) return null;
    if (memorials.some(function (one) { return one.source_key === shown; })) {
      const other = T.el('p', null, 'This Mass is not said today. The Mass is that of the day: ');
      other.append(sameDay({ mass: null }, named(day.label)), '. Only the Collect of the memorial may be said in it.');
      return other;
    }
    if (shown !== day.key) return null;
    const note = T.el('p', null, memorials.length > 1 ? 'One of these may be commemorated today: ' : '');
    memorials.forEach(function (one, index) {
      if (index) note.append('; ');
      note.append(named(one.of_name));
    });
    const link = root.document.createElement('a');
    link.href = Preferences.addressWith(root.location, { location: null });
    link.textContent = 'the Collect of the memorial';
    link.addEventListener('click', function (event) {
      const prayer = root.document.querySelector('#reader-document .commemorated-oration');
      if (!prayer) return;
      event.preventDefault();
      prayer.tabIndex = -1;
      prayer.scrollIntoView({ block: 'start', behavior: 'auto' });
      prayer.focus({ preventScroll: true });
    });
    note.append(memorials.length > 1 ? '. Then ' : (/,/.test(note.textContent) ? ',' : '') + ' may be commemorated today: ', link, ' may take the place of the day’s.');
    return note;
  }

  /** The Vigil Mass of tomorrow's feast, which is said on this day's evening. */
  function eveningNote(T, held) {
    const evening = held.evening;
    if (!evening) return null;
    const note = T.el('p', null, 'This evening: ');
    evening.forms.forEach(function (form, index) {
      const words = T.el('span');
      if (!index) words.append(T.nameNode(evening.mass.name, held.state && held.state.languages.orations), ', ');
      words.append(form.name);
      note.append(index ? ' or ' : '', sameDay({ date: evening.date, mass: evening.mass.key, form: form.id }, words));
    });
    note.append('.');
    return note;
  }

  /** Keep each territorial branch’s readable Masses and the current Mass’s forms together. */
  function dayReadingSelector(T, branch, mass, resolved, choose) {
    const readable = offeredMasses(branch, mass.key);
    const forms = T.bookForms(mass, resolved.form);
    const form = forms.find(one => one.id === resolved.form);
    const otherForms = form && forms.length > 1;
    if (!otherForms && readable.length < 2) return null;

    const details = T.el('details', 'reader-inline-control day-reading-selector');
    const summary = T.el('summary');
    const counts = [];
    if (otherForms) counts.push(forms.length + ' Mass forms');
    if (readable.length > 1) counts.push(readable.length + ' Masses');
    const label = T.el('span', 'day-reading-label', counts.join(' · '));
    summary.appendChild(label);
    if (otherForms) {
      const current = T.el('strong', 'day-reading-current');
      current.appendChild(dayFormTitle(T, form));
      summary.appendChild(current);
    }
    summary.appendChild(T.el('span', 'day-reading-action', 'Choose'));
    details.appendChild(summary);

    function optionGroup(name, options, current, kind) {
      const group = T.el('div', 'day-reading-options');
      group.setAttribute('role', 'group');
      group.setAttribute('aria-label', name);
      if (otherForms && readable.length > 1) group.appendChild(T.el('p', 'day-reading-label', name));
      for (const option of options) {
        const isForm = kind === 'form';
        const key = isForm ? option.id : option.key;
        const isCurrent = key === current;
        const row = T.el(isCurrent ? 'span' : 'button', 'day-reading-option');
        row.appendChild(isForm ? dayFormTitle(T, option) : T.el('span', null, option.label || option.key));
        if (!isForm && option.state) row.appendChild(T.el('small', null, standingLabel(option.state)));
        row.dataset[kind] = key;
        if (isCurrent) {
          row.setAttribute('aria-current', 'true');
          row.appendChild(T.el('small', 'day-reading-selected', 'Reading'));
        } else {
          row.type = 'button';
          row.addEventListener('click', () => choose(isForm ? mass.key : key, isForm ? key : null));
        }
        group.appendChild(row);
      }
      details.appendChild(group);
    }

    if (otherForms) optionGroup('Forms of this Mass', forms, resolved.form, 'form');
    if (readable.length > 1) optionGroup('Masses for this day', readable, mass.key, 'mass');
    return details;
  }

  /** An open chant is chosen where it stands; only an open Mass is said beside the date. */
  function dateNote(runtime, primaryDayChoice) {
    return runtime.outcome === 'unresolved' && runtime.result && primaryDayChoice(runtime.result, runtime.branch)
      ? 'On this day a Mass is still to be chosen in the page.'
      : 'This is the calendar of the whole Roman rite. Feasts of a single diocese are not in it.';
  }

  /** Date-surface presentation over the Day controller's validated result. */
  function createDayDateControls(input) {
    const T = input.T;
    const runtime = input.runtime;
    const resultMass = input.resultMass;
    const ordinaryVariantGroups = input.ordinaryVariantGroups;
    const ordinarySelectionMap = input.ordinarySelectionMap;
    const dateForm = root.document.getElementById('date-form');
    const dateInput = root.document.getElementById('reader-date');
    const missalSelect = root.document.getElementById('reader-missal');
    const bibleSelect = root.document.getElementById('reader-bible');
    const orationsSelect = root.document.getElementById('reader-orations');
    const formularyField = root.document.getElementById('reader-formulary-field');
    const formularySelect = root.document.getElementById('reader-formulary');
    const massFormField = root.document.getElementById('reader-mass-form-field');
    const massFormSelect = root.document.getElementById('reader-mass-form');
    const ordinaryLangField = root.document.getElementById('reader-ordinary-lang-field');
    const ordinaryLangSelect = root.document.getElementById('reader-ordinary-lang');
    const ordinaryOptionField = root.document.getElementById('reader-ordinary-option-field');
    const ordinaryOptionSelect = root.document.getElementById('reader-ordinary-option');
    const witnessField = root.document.getElementById('reader-witness-field');
    const witnessSelect = root.document.getElementById('reader-witness');
    const dateSurface = root.document.getElementById('date-surface');
    const dateStatus = dateSurface.querySelector('.surface-note');
    const dateStepButtons = Array.from(dateSurface.querySelectorAll('.date-steps button'));

    function probeDayWitnessState(state, language) {
      if (!state || !runtime.structure || !runtime.result || !runtime.result.resolved ||
          language === T.SOURCE_LANGUAGE || typeof input.resolvableWitnessState !== 'function') {
        return { choices: [], report: null };
      }
      let probe = runtime.result;
      if ((state.languages.translationWitness || state.languages.orations !== language) &&
          runtime.derived && input.Adapters) {
        const langs = Object.assign({}, state.languages, { orations: language });
        delete langs.translationWitness;
        const branch = runtime.branch || (runtime.derived.options || [])[0];
        if (branch) {
          const req = input.Adapters.dayPageRequest(Object.assign({}, state, { languages: langs }),
            branch, runtime.derived.options || [branch]);
          probe = input.Adapters.adaptDayPage({ request: req, derived: runtime.derived,
            rubrics: runtime.rubrics, structure: runtime.structure, ordinary: null });
        }
      }
      const report = T.summarizeCoverage(T.selectedCoverageUnits(probe, runtime.structure));
      const witnessState = input.resolvableWitnessState(probe, runtime.structure,
        Object.assign({}, state, { languages: Object.assign({}, state.languages, { orations: language }) }));
      return { choices: witnessState.choices || [], report: report, probe: probe };
    }

    function fillDayWitnessSelect(choices, activeId) {
      if (!witnessField || !witnessSelect) return;
      witnessSelect.replaceChildren();
      witnessField.hidden = true;
      if (choices.length > 1) {
        witnessSelect.appendChild(new Option(ANY_VERSION, ''));
        choices.forEach(function (row) {
          const option = new Option(compactWitnessOptionLabel(row.label, row.id), row.id);
          option.title = row.label || row.id;
          witnessSelect.appendChild(option);
        });
        const matched = activeId && choices.find(function (row) {
          return row.id === activeId || (row.aliases || []).indexOf(activeId) >= 0;
        });
        witnessSelect.value = matched ? matched.id : '';
        witnessField.hidden = false;
      }
    }

    if (witnessField && witnessSelect) {
      function syncWitnessFieldVisibility() {
        const state = runtime.normalized && runtime.normalized.state;
        const resolved = runtime.result && runtime.result.resolved;
        const currentFormulary = state && state.selectedReadableFormulary
          ? state.selectedReadableFormulary.id
          : (resolved && resolved.formulary) || '';
        const currentForm = (resolved && resolved.form) || '';
        const scopeMatches = Boolean(state) && runtime.mode !== 'compare' &&
          dateInput.value === state.civilDate &&
          missalSelect.value === state.edition.id &&
          orationsSelect.value !== T.SOURCE_LANGUAGE &&
          (formularyField.hidden || formularySelect.value === currentFormulary) &&
          (!massFormField || massFormField.hidden || massFormSelect.value === currentForm);
        if (!scopeMatches) {
          witnessField.hidden = true;
          witnessSelect.value = '';
          return;
        }
        try {
          const probed = probeDayWitnessState(state, orationsSelect.value);
          const active = orationsSelect.value === state.languages.orations
            ? (state.languages && state.languages.translationWitness) : '';
          fillDayWitnessSelect(probed.choices, active);
        } catch (_error) {
          witnessField.hidden = true;
          witnessSelect.value = '';
        }
      }
      [dateInput, missalSelect, orationsSelect, formularySelect, massFormSelect].forEach(function (control) {
        if (control) control.addEventListener('change', syncWitnessFieldVisibility);
      });
    }

    /** The date the address asks for, which is what this field and the steps work from. */
    function requestedDate() {
      const asked = new URLSearchParams(root.location.hash.replace(/^#/, '')).get('date');
      const parsed = asked && /^\d{4}-\d{2}-\d{2}$/.test(asked) && new Date(asked + 'T00:00:00Z');
      return parsed && !Number.isNaN(parsed.getTime()) && parsed.toISOString().slice(0, 10) === asked
        ? asked : '';
    }

    /** Offer only the years the data says it covers, once it says so. */
    function limitYears() {
      const years = root.TriptychReaderPlace && root.TriptychReaderPlace.publishedYears(
        runtime.manifests && runtime.manifests.rubricsIndex, missalSelect.value);
      dateInput.min = years ? years.first + '-01-01' : '';
      dateInput.max = years ? years.last + '-12-31' : '';
    }

    function fillLanguages(select, holder, wanted) {
      const languages = T.orationLanguagesOf(holder);
      T.fillSelect(select, languages.map(function (entry) {
        return {
          value: entry.lang,
          label: T.orationOptionLabel ? T.orationOptionLabel(entry) : T.orationLanguageLabel(entry),
          title: T.orationLanguageLabel(entry)
        };
      }));
      const held = languages.some(function (entry) { return entry.lang === wanted; });
      select.value = held ? wanted : T.SOURCE_LANGUAGE;
      return held;
    }

    // Another date or missal has its own Masses, languages and translations:
    // never leave the outgoing one's in the other fields.
    let draftSerial = 0;
    async function redraft() {
      const state = runtime.normalized && runtime.normalized.state;
      const chosen = { date: dateInput.value, missal: missalSelect.value, bible: bibleSelect.value,
        orations: orationsSelect.value };
      if (state && runtime.structure && chosen.missal === state.edition.id) {
        const wasDrafted = orationsSelect.dataset.draft;
        populateDateSurface();
        dateInput.value = chosen.date;
        bibleSelect.value = chosen.bible;
        if (!wasDrafted) orationsSelect.value = chosen.orations;
        if (chosen.date !== state.civilDate) hideDayChoices();
        return;
      }
      hideDayChoices();
      limitYears();
      ordinaryOptionField.hidden = true;
      if (!chosen.missal || typeof input.load !== 'function') return;
      const serial = ++draftSerial;
      const apply = dateForm.querySelector('.surface-apply');
      const wantsOrdinary = Boolean(state && state.options.ordinary);
      apply.disabled = true;
      dateStatus.textContent = 'Loading the languages of this missal…';
      try {
        const loaded = await Promise.all([input.load(input.structurePath(chosen.missal)),
          wantsOrdinary ? input.load('structure/ordinary/' + chosen.missal + '.json.gz') : null]);
        if (serial !== draftSerial) return;
        const missing = [];
        if (!fillLanguages(orationsSelect, loaded[0], chosen.orations || T.SOURCE_LANGUAGE)) {
          missing.push(T.languageName(chosen.orations) + ' prayers');
        }
        orationsSelect.dataset.draft = 'true';
        if (loaded[1]) {
          const ordinaryWanted = ordinaryLangSelect.value;
          if (!fillLanguages(ordinaryLangSelect, loaded[1], ordinaryWanted)) {
            missing.push('a ' + T.languageName(ordinaryWanted) + ' Order of Mass');
          }
          ordinaryLangField.hidden = ordinaryLangSelect.options.length < 2;
        }
        dateStatus.textContent = missing.length
          ? 'This missal has no ' + missing.join(' or ') + ' here, so Latin is chosen.'
          : 'The choices above are those of this missal.';
      } catch (_error) {
        if (serial !== draftSerial) return;
        T.fillSelect(orationsSelect, [{ value: T.SOURCE_LANGUAGE, label: T.languageName(T.SOURCE_LANGUAGE) }]);
        orationsSelect.dataset.draft = 'true';
        ordinaryLangField.hidden = true;
        dateStatus.textContent = 'The languages of this missal could not be loaded, so Latin is chosen.';
      }
      orationsSelect.disabled = false;
      apply.disabled = false;
    }

    function hideDayChoices() {
      formularyField.hidden = true;
      if (massFormField) massFormField.hidden = true;
      if (witnessField && witnessSelect) {
        witnessField.hidden = true;
        witnessSelect.value = '';
      }
    }
    if (typeof missalSelect.addEventListener === 'function') {
      missalSelect.addEventListener('change', redraft);
      // Each key in the field makes a date of some kind, and writing to the field
      // then would take it from under the reader's hand. The rest of the form
      // follows a typed date once the reader has left the field.
      let typing = false;
      dateForm.noValidate = true; // A year without data gets the reader's own words.
      dateInput.addEventListener('keydown', function (event) {
        if (event.key !== 'Enter') { typing = true; return; }
        event.preventDefault();
        typing = false;
        dateForm.requestSubmit();
      });
      dateInput.addEventListener('change', function () { if (!typing) redraft(); });
      dateInput.addEventListener('blur', function () {
        if (!typing) return;
        typing = false;
        if (wholeDate()) redraft();
      });
    }

    /** Whether the field holds a finished date; when it is `asked` for, say what is wanted. */
    function wholeDate(asked) {
      const whole = Number(dateInput.value.slice(0, 4)) >= 1000;
      if (!whole && asked && typeof dateInput.reportValidity === 'function') {
        dateInput.setCustomValidity('Type the whole date: day, month and a year of four figures.');
        dateInput.reportValidity();
        dateInput.setCustomValidity('');
      }
      return whole;
    }

    // Keep Date, missal, Apply, and Today live after an invalid day.
    function setDateSurfaceEnabled(enabled) {
      [bibleSelect, orationsSelect, formularySelect,
        ordinaryLangSelect, ordinaryOptionSelect].forEach(function (control) {
        control.disabled = !enabled;
      });
      if (massFormSelect) massFormSelect.disabled = !enabled;
      if (witnessSelect) witnessSelect.disabled = !enabled;
      // These escape controls also stay live before manifests finish loading.
      dateInput.disabled = false;
      missalSelect.disabled = false;
      dateForm.querySelector('.surface-apply').disabled = false;
      dateStepButtons.forEach(function (button) {
        button.disabled = button.id === 'today-date' ? false : !enabled && !requestedDate();
      });
    }

    function resetDateSurface() {
      draftSerial += 1;
      // A day that did not open is still the day that was asked for.
      dateInput.value = requestedDate();
      [bibleSelect, orationsSelect, formularySelect,
        ordinaryLangSelect, ordinaryOptionSelect].forEach(function (select) {
        select.replaceChildren();
      });
      // Keep manifest choices and the explicit missal visible after failure.
      T.fillSelect(missalSelect, (runtime.missals || []).map(function (row) {
        return { value: row.id, label: row.label, title: T.missalLabel(row) };
      }));
      const asked = new URLSearchParams(root.location.hash.replace(/^#/, '')).get('missal');
      missalSelect.value = (runtime.missals || []).some(function (row) {
        return row.id === asked;
      }) ? asked : '';
      limitYears();
      formularyField.hidden = true;
      if (massFormField) {
        massFormField.hidden = true;
        massFormSelect.replaceChildren();
      }
      if (witnessField && witnessSelect) {
        witnessField.hidden = true;
        witnessSelect.replaceChildren();
      }
      ordinaryLangField.hidden = true;
      ordinaryOptionField.hidden = true;
      dateStatus.textContent = 'No validated selection is available for the current reader outcome.';
      setDateSurfaceEnabled(false);
    }

    function populateDateSurface() {
      const state = runtime.normalized && runtime.normalized.state;
      if (!state || !runtime.structure) {
        resetDateSurface();
        return;
      }
      T.fillSelect(missalSelect, runtime.missals.map(function (row) {
        return { value: row.id, label: row.label, title: T.missalLabel(row) };
      }));
      T.fillBibleSelect(bibleSelect, runtime.bibles);
      draftSerial += 1;
      dateInput.value = requestedDate() || state.civilDate;
      missalSelect.value = state.edition.id;
      limitYears();
      bibleSelect.value = state.bible.id;
      fillLanguages(orationsSelect, runtime.structure, state.languages.orations);
      delete orationsSelect.dataset.draft;
      const readable = offeredMasses(runtime.branch,
        runtime.result && runtime.result.resolved && runtime.result.resolved.formulary);
      // Do not let a native select preselect a coequal formulary.
      if (readable.length > 1 && runtime.result && runtime.result.resolved &&
          runtime.mode !== 'compare') {
        T.fillSelect(formularySelect, readable.map(function (row) {
          return { value: row.key, label: readableLabel(row) };
        }));
        formularySelect.value = state.selectedReadableFormulary
          ? state.selectedReadableFormulary.id
          : (runtime.result && runtime.result.resolved && runtime.result.resolved.formulary) || '';
        formularyField.hidden = false;
      } else {
        formularyField.hidden = true;
        formularySelect.replaceChildren();
      }
      if (massFormField) {
        const mass = resultMass(runtime.result);
        const selected = runtime.result && runtime.result.resolved && runtime.result.resolved.form;
        const forms = T.bookForms(mass, selected);
        // The first choice stays in the reading, with no native-select default.
        // Only an already selected form exposes its Mass's source-authored peers.
        if (forms.length > 1 && forms.some(function (form) { return form.id === selected; }) &&
            runtime.mode !== 'compare') {
          T.fillSelect(massFormSelect, forms.map(function (form) {
            return { value: form.id, label: dayFormLabel(form) };
          }));
          massFormSelect.value = selected;
          massFormField.hidden = false;
        } else {
          massFormField.hidden = true;
          massFormSelect.replaceChildren();
        }
      }
      let witnessInventory = null;
      let englishWitnesses = null;
      if (witnessField && witnessSelect) {
        witnessSelect.replaceChildren();
        witnessField.hidden = true;
        if (runtime.mode !== 'compare' && runtime.result && runtime.result.resolved) {
          if (state.languages.orations !== T.SOURCE_LANGUAGE) {
            const probed = probeDayWitnessState(state, state.languages.orations);
            fillDayWitnessSelect(probed.choices, state.languages && state.languages.translationWitness);
            witnessInventory = buildWitnessInventory(T, runtime.structure, probed.report,
              state.languages.orations, state.languages && state.languages.translationWitness, probed.choices);
          } else {
            try {
              const probedEn = probeDayWitnessState(state, 'en');
              if (probedEn.report) {
                englishWitnesses = buildWitnessInventory(T, runtime.structure, probedEn.report,
                  'en', null, probedEn.choices);
              }
            } catch (_error) { /* Ignore optional English probe when unavailable. */ }
          }
        }
      }
      if (witnessInventory && witnessInventory.active) {
        const metaNode = root.document.getElementById('celebration-meta');
        if (metaNode && metaNode.textContent &&
            metaNode.textContent.indexOf(witnessInventory.active.shortTitle) < 0) {
          metaNode.textContent = metaNode.textContent + ' · ' + witnessInventory.active.shortTitle;
        }
      }
      const mass = resultMass(runtime.result);
      const missal = (runtime.missals || []).find(function (row) { return row.id === state.edition.id; }) || null;
      const bible = (runtime.bibles || []).find(function (row) { return row.id === state.bible.id; }) || null;
      const branch = runtime.branch || (runtime.branches && runtime.branches[0] && runtime.branches[0].branch) || null;
      const winner = branch && branch.winner || null;
      const orationSeries = branch && branch.orations && (branch.orations.all || branch.orations.low_mass) || [];
      const commemorations = orationSeries.filter(function (one) { return one && one.position > 1 && one.of_name; }).map(function (one) {
        const commMass = one.of && (runtime.structure.masses || []).find(function (m) { return m.key === one.of; });
        return {
          name: T.titleOf(one.of_name).text,
          key: one.of || null,
          kind: one.kind || 'commemoration',
          href: commMass ? propersMassHref(runtime.structure, commMass, state) : null
        };
      });
      const readingOptions = runtime.mode === 'compare' ? null : (function () {
        const rows = (runtime.branches && runtime.branches.length)
          ? runtime.branches
          : (runtime.branch && runtime.result ? [{ branch: runtime.branch, result: runtime.result }] : []);
        const items = [];
        rows.forEach(function (row) {
          if (!row || !row.branch || !row.result || !row.result.resolved) return;
          const bMass = resultMass(row.result);
          const forms = T.bookForms(bMass, row.result.resolved.form);
          const selectedForm = forms.find(function (one) { return one.id === row.result.resolved.form; }) || null;
          const otherForms = Boolean(selectedForm && forms.length > 1);
          const bReadable = offeredMasses(row.branch, row.result.resolved.formulary);
          const canReturn = Boolean(state.selectedReadableFormulary &&
            row.result.resolved.standing !== 'said' &&
            !bReadable.some(function (entry) { return entry.state === 'said'; }));
          if (!otherForms && bReadable.length < 2 && !canReturn) return;
          const selectedParts = formDisplayParts(selectedForm);
          items.push({
            territory: null,
            territoryLabel: null,
            massKey: bMass ? bMass.key : row.result.resolved.formulary,
            massName: bMass ? T.titleText(bMass) : row.result.resolved.formulary,
            formId: selectedForm ? selectedForm.id : null,
            formLabel: selectedForm ? selectedParts.shortLabel : null,
            formOriginal: selectedParts.original,
            forms: otherForms ? forms.map(function (one) {
              const parts = formDisplayParts(one);
              return {
                id: one.id,
                label: parts.label,
                original: parts.original,
                active: one.id === selectedForm.id
              };
            }) : [],
            readable: bReadable.length > 1 ? bReadable.map(function (entry) {
              return {
                key: entry.key,
                label: T.titleText(entry.label || entry),
                standing: standingLabel(entry.state),
                active: Boolean(bMass && entry.key === bMass.key)
              };
            }) : [],
            canReturnToDay: canReturn,
            select: typeof input.selectReading === 'function'
              ? function (key, form) { input.selectReading(row.branch, key, form); }
              : null
          });
        });
        return { multiple: false, hasOptions: items.length > 0, branches: items };
      }());
      const activeFormRow = mass && runtime.result && runtime.result.resolved &&
        T.bookForms(mass, runtime.result.resolved.form).length > 1
        ? mass.forms.find(function (one) { return one.id === runtime.result.resolved.form; }) || null : null;
      const activeFormParts = formDisplayParts(activeFormRow);
      publishWorkspaceSnapshot({
        entrance: 'day',
        mode: runtime.mode,
        outcome: runtime.outcome,
        state: state,
        date: state.civilDate,
        missal: missal,
        bible: bible,
        mass: mass ? { key: mass.key, name: T.titleText(mass), kind: mass.kind } : null,
        form: runtime.result && runtime.result.resolved && runtime.result.resolved.form || null,
        formLabel: activeFormRow ? activeFormParts.label : null,
        readingOptions: readingOptions,
        winner: winner,
        colour: runtime.colour || null,
        season: (branch && branch.season) || (runtime.derived && runtime.derived.season) || null,
        week: (branch && branch.week !== undefined ? branch.week : runtime.derived && runtime.derived.week) || null,
        witnesses: witnessInventory,
        englishWitnesses: englishWitnesses,
        commemorations: commemorations,
        citations: extractMassCitations(T, mass, runtime.structure, bible),
        missalSourceId: extractMissalSourceId(missal, runtime.structure, mass, runtime.result),
        coverageNotice: (root.document.getElementById('coverage-notice') || {}).textContent || ''
      });
      if (state.options.ordinary && runtime.ordinary) {
        fillLanguages(ordinaryLangSelect, runtime.ordinary, state.languages.ordinary || 'en');
        ordinaryLangField.hidden = T.orationLanguagesOf(runtime.ordinary).length < 2;
        const groups = ordinaryVariantGroups(runtime.ordinary);
        if (groups.length === 1) {
          const group = groups[0];
          T.fillSelect(ordinaryOptionSelect, (group.options || []).map(function (option) {
            return { value: option.id, label: option.name };
          }));
          const chosen = ordinarySelectionMap(state, runtime.ordinary)[group.group];
          if (chosen) ordinaryOptionSelect.value = chosen;
          ordinaryOptionField.hidden = false;
        } else {
          ordinaryOptionField.hidden = true;
          ordinaryOptionSelect.replaceChildren();
        }
      } else {
        ordinaryLangField.hidden = true;
        ordinaryOptionField.hidden = true;
      }
      dateStatus.textContent = dateNote(runtime, input.primaryDayChoice);
      setDateSurfaceEnabled(true);
    }

    return Object.freeze({ setEnabled: setDateSurfaceEnabled, whole: function () { return wholeDate(true); },
      reset: resetDateSurface, populate: populateDateSurface });
  }

  function weekdayOrationControl(input) {
    const { T, Model, runtime, result, structure, state, navigate } = input;
    const choices = Model.weekdayOrationChoices({
      derived: runtime.derived, rubrics: runtime.rubrics, structure: structure,
      territory: state.calendar.territory && state.calendar.territory.id || null,
      mass: state.selectedReadableFormulary && state.selectedReadableFormulary.id || null
    });
    if (!choices) return null;
    // The book names no Mass of its own here, so the page only says where to choose one.
    const section = T.el('details', 'other-text weekday-oration-choice');
    section.dataset.weekdayOrationChoice = choices.id;
    section.append(T.el('summary', null, result.orationSelection
      ? 'Prayers from ' + result.orationSelection.label : 'Choose the Mass whose prayers are said today'),
    T.el('p', 'candidate-choice-reason', 'On this weekday the prayers may be taken from another Mass' +
      (T.rulePlace(choices.locus) ? ' (' + T.rulePlace(choices.locus) + ')' : '') + '. The readings stay those of the day.'));
    const form = T.el('form', 'candidate-choice-form');
    const label = T.el('label', null, 'Prayers from');
    const select = T.el('select');
    select.name = 'oration-mass';
    select.appendChild(new Option('Choose a Mass', ''));
    choices.options.forEach(function (option) { select.appendChild(new Option(option.label, option.id)); });
    select.value = state.orationMass || '';
    label.appendChild(select);
    const apply = T.el('button', 'candidate-choice-apply', 'Read with these prayers');
    apply.type = 'submit';
    apply.disabled = !select.value;
    select.addEventListener('change', function () { apply.disabled = !select.value; });
    form.appendChild(label);
    form.appendChild(apply);
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      if (!select.value) return;
      navigate({'oration-mass': select.value, 'oration-territory': choices.territory, location: null}, ['location'], {
        location: {kind: 'top', id: null}, focus: {kind: 'day-choice-result'}
      });
    });
    section.appendChild(form);
    section.appendChild(T.el('p', 'surface-note', 'Not every Mass that is permitted can be chosen here yet.'));
    return section;
  }

  /** Calm liturgical identity strip and inline Prev/Next day buttons for Day. */
  function createDayIdentityBar(input) {
    const T = input.T;
    const doc = root.document;
    const dateLine = doc.getElementById('celebration-date');
    const identity = dateLine && dateLine.parentElement;
    let stepGroup = null;
    let bar = null;
    let notes = null;
    if (dateLine && identity) {
      const row = doc.createElement('div');
      row.className = 'reader-date-row';
      dateLine.before(row);
      row.appendChild(dateLine);
      stepGroup = doc.createElement('span');
      stepGroup.className = 'day-step-controls';
      stepGroup.hidden = true;
      const prev = doc.createElement('button');
      prev.type = 'button';
      prev.className = 'day-step-btn';
      prev.dataset.dayStep = 'prev';
      prev.setAttribute('aria-label', 'Previous day');
      prev.title = 'Previous day (Left arrow)';
      prev.textContent = '‹';
      const next = doc.createElement('button');
      next.type = 'button';
      next.className = 'day-step-btn';
      next.dataset.dayStep = 'next';
      next.setAttribute('aria-label', 'Next day');
      next.title = 'Next day (Right arrow)';
      next.textContent = '›';
      prev.addEventListener('click', function () { input.onStep(-1); });
      next.addEventListener('click', function () { input.onStep(1); });
      stepGroup.append(prev, next);
      row.appendChild(stepGroup);

      bar = doc.createElement('p');
      bar.className = 'reader-identity-bar';
      bar.setAttribute('aria-label', 'Liturgical day identity');
      bar.hidden = true;
      row.after(bar);
      notes = doc.createElement('div');
      notes.className = 'reader-day-notes';
      notes.hidden = true;
      bar.after(notes);
    }

    function update(info) {
      if (!bar || !stepGroup) return;
      const held = info || {};
      stepGroup.hidden = !held.canStep;
      bar.replaceChildren();
      const branch = held.branch;
      const derived = held.derived;
      const result = held.result;
      const winner = branch && branch.winner;
      const chips = [];
      if (held.colour) {
        const chip = T.el('span', 'identity-chip');
        chip.append(root.TriptychReaderPlace.colourNode(T, held.colour));
        chips.push(chip);
      }
      const season = (result && result.calendarResult && result.calendarResult.season) ||
        (branch && branch.season) || (derived && derived.season);
      const week = (result && result.calendarResult && result.calendarResult.week) ||
        (derived && derived.week);
      if (season) {
        const text = T.titleCase(season) + (week ? ' · Week ' + week : '');
        chips.push(T.el('span', 'identity-chip', text));
      }
      if (winner) {
        const rank = dayRank(winner);
        if (rank && T.titleCase(season || '') !== rank) chips.push(T.el('span', 'identity-chip', rank));
      }
      const lectionary = result && result.calendarResult && result.calendarResult.lectionary;
      if (lectionary && (lectionary.sunday || lectionary.weekday)) {
        const parts = [
          lectionary.sunday && T.cycleLabel(lectionary.sunday),
          lectionary.weekday && T.cycleLabel(lectionary.weekday) + ' on weekdays'
        ].filter(Boolean);
        if (parts.length) chips.push(T.el('span', 'identity-chip', parts.join(' · ')));
      }
      const orations = branch && branch.orations && (branch.orations.all || branch.orations.low_mass) || [];
      const comms = orations.filter(function (one) { return one && one.position > 1 && one.of_name; });
      if (comms.length === 1) {
        const commMass = comms[0].of && held.structure && (held.structure.masses || []).find(function (m) {
          return m.key === comms[0].of;
        });
        const named = T.el('span', null, 'Commemoration: ');
        named.appendChild(T.nameNode(comms[0].of_name, held.state && held.state.languages.orations));
        if (commMass && held.state) {
          const link = T.el('a', 'identity-chip is-commemoration is-commemoration-link');
          link.appendChild(named);
          link.href = propersMassHref(held.structure, commMass, held.state);
          chips.push(link);
        } else {
          chips.push(T.el('span', 'identity-chip is-commemoration'));
          chips[chips.length - 1].appendChild(named);
        }
      } else if (comms.length > 1) {
        chips.push(T.el('span', 'identity-chip is-commemoration', comms.length + ' commemorations'));
      }
      if (result && result.resolved && held.structure) {
        const resolvedMass = (held.structure.masses || []).find(function (m) {
          return m.key === result.resolved.formulary;
        });
        const forms = T.bookForms(resolvedMass, result.resolved.form);
        const selectedForm = forms.length > 1 && forms.find(function (one) {
          return one.id === result.resolved.form;
        });
        if (selectedForm) {
          const formChip = T.el('span', 'identity-chip reader-form-subtitle');
          formChip.appendChild(dayFormTitle(T, selectedForm));
          chips.push(formChip);
        }
      }
      chips.forEach(function (chip) { bar.appendChild(chip); });
      bar.hidden = !chips.length;
      notes.replaceChildren();
      [regionNote(T, held), memorialNote(T, held), collectNote(T, held), eveningNote(T, held)].forEach(function (note) { if (note) notes.appendChild(note); });
      notes.hidden = !notes.firstChild;
    }

    return Object.freeze({ update: update });
  }

  /** Ordinary language & option controls for Propers Browse (Missal parity). */
  function createPropersOrdinaryControls(input) {
    const T = input.T;
    const doc = root.document;
    const langField = doc.getElementById('reader-ordinary-lang-field');
    const langSelect = doc.getElementById('reader-ordinary-lang');
    const optField = doc.getElementById('reader-ordinary-option-field');
    const optSelect = doc.getElementById('reader-ordinary-option');

    function variantGroups(ordinary) {
      return (ordinary && ordinary.variants || []).filter(function (group) {
        return group && group.group && Array.isArray(group.options) && group.options.length > 1;
      });
    }

    function reset() {
      if (langField) langField.hidden = true;
      if (langSelect) langSelect.replaceChildren();
      if (optField) optField.hidden = true;
      if (optSelect) optSelect.replaceChildren();
    }

    function setEnabled(enabled) {
      if (langSelect) langSelect.disabled = !enabled;
      if (optSelect) optSelect.disabled = !enabled;
    }

    function populate(state, ordinary, runtime) {
      reset();
      if (runtime && state && runtime.structure) syncPropers(T, runtime);
      if (!langField || !langSelect || !state || state.requestedMode !== 'missal' || !ordinary) return;
      const languages = T.orationLanguagesOf(ordinary);
      if (languages.length > 1) {
        T.fillSelect(langSelect, languages.map(function (row) {
          return {
            value: row.lang,
            label: T.orationOptionLabel ? T.orationOptionLabel(row) : T.orationLanguageLabel(row),
            title: T.orationLanguageLabel(row)
          };
        }));
        langSelect.value = state.languages && state.languages.ordinary || 'en';
        langField.hidden = false;
      }
      const groups = variantGroups(ordinary);
      if (optField && optSelect && groups.length === 1) {
        const group = groups[0];
        T.fillSelect(optSelect, (group.options || []).map(function (option) {
          return { value: option.id, label: option.name };
        }));
        const selected = state.options && state.options.legitimate && state.options.legitimate[group.group];
        const fallback = (group.options || []).find(function (option) { return option.default; });
        if (selected) optSelect.value = selected;
        else if (fallback) optSelect.value = fallback.id;
        optField.hidden = false;
      }
    }

    function collectUpdates(updates, ordinary, sameEdition) {
      if (langField && !langField.hidden && langSelect && langSelect.value) {
        updates['ordinary-lang'] = langSelect.value;
      }
      if (sameEdition && optField && !optField.hidden && optSelect && optSelect.value && ordinary) {
        const groups = variantGroups(ordinary);
        if (groups.length === 1) updates[groups[0].group] = optSelect.value;
      }
    }

    return Object.freeze({ reset: reset, setEnabled: setEnabled,
      populate: populate, collectUpdates: collectUpdates });
  }

  /** Another formulary in Propers, opened with the reader's whole setup. */
  function propersLink(identity, state) {
    const search = root.location && root.location.search || '';
    // The retained prototype pages alone have no saved setup.
    if (!Preferences) return 'index.html' + search + '#' + new URLSearchParams(identity).toString();
    return Preferences.linkTo('propers', { identity: identity, state: state,
      saved: root.document ? Preferences.read(root) : {}, search: search });
  }

  function precedingServiceHref(service, state) {
    return propersLink(Object.assign({ missal: service.calendar, type: service.kind, mass: service.mass },
      service.form ? { form: service.form } : {}), state);
  }

  /**
   * The lines that join a Mass and the blessing or procession printed before it.
   * Each stands where the reader goes on: before the first text, after the last.
   */
  function attachServiceLinks(T, fragment, mass, structure, state, preceding) {
    const line = function (words, label, service) {
      const link = T.el('a', null, label);
      link.href = precedingServiceHref(service, state);
      const node = T.el('p', 'missal-rite-source', words + ' ');
      node.appendChild(link);
      return { line: node, link: link };
    };
    if (preceding) {
      const before = line('Before the Mass:', preceding.label, preceding);
      before.link.dataset.precedingService = preceding.mass;
      fragment.prepend(before.line);
    }
    (structure.masses || []).filter(function (one) {
      return one.preceding_service && one.preceding_service.mass === mass.key;
    }).forEach(function (one) {
      const after = line('The Mass follows:', T.titleText(one.name),
        { calendar: structure.calendar, kind: one.kind, mass: one.key });
      after.link.dataset.followingMass = one.key;
      fragment.appendChild(after.line);
    });
  }

  function partialReadingDescription(reading, editionName) {
    if (reading.kind === 'rite-scripture') {
      return 'These Scripture passages follow the appointments in this rite and use the selected Bible.' +
        (reading.wholeVerseContext ? ' Where the printed reading starts or ends within a verse, the Bible gives the whole verse.' : '') +
        ' The other prayers and ceremonies are not here yet.';
    }
    const referral = reading.referral ? 'This edition takes this Mass from ' + root.Triptych.titleText(reading.referral.name) + '. ' : '';
    return referral + 'The texts are given as in the ' + (reading.sourceLabel || editionName(reading.sourceEdition)) +
      '. Their wording has not been fully compared with this missal. Where it is uncertain whether a part belongs here, a note says so.';
  }

  function withheldPositions(reading) {
    const groups = new Map();
    for (const row of reading.withheld) {
      if (!groups.has(row.beforeEventId)) groups.set(row.beforeEventId, []);
      groups.get(row.beforeEventId).push(row);
    }
    return Array.from(groups, ([beforeEventId, rows]) => ({beforeEventId, rows,
      label: rows.map(row => row.label).join(' · ')}));
  }

  function attachPartialReading(T, fragment, contents, result, mass, editionName, prefix) {
    if (root.TriptychReadingChoices) root.TriptychReadingChoices.attachNotes(T, fragment, mass);
    const reading = result.partialReading;
    if (!reading) return;
    const intro = T.el('section', 'candidate-choice');
    intro.dataset.partialReading = reading.kind;
    intro.appendChild(T.el('h2', null, reading.kind === 'rite-scripture' ? 'Scripture from this rite' : 'Part of this Mass'));
    intro.appendChild(T.el('p', null, partialReadingDescription(reading, editionName)));
    const sources = T.el('details');
    sources.appendChild(T.el('summary', null, 'Sources for these texts'));
    [reading.referral && reading.referral.citation, reading.referral && reading.referral.basis, reading.basis].forEach(function (text) {
      if (T.plainNote(text)) sources.appendChild(T.el('p', null, T.plainNote(text)));
    });
    for (const witness of T.missalWitnessLinks(mass, result.resolved.form)) {
      const link = T.el('a', null, [T.bookLabel(witness.edition_label), T.plainNote(witness.locus)].filter(Boolean).join(' · '));
      T.pointTo(link, witness.url);
      const paragraph = T.el('p');
      paragraph.appendChild(link);
      sources.appendChild(paragraph);
    }
    if (sources.childElementCount !== 1) intro.appendChild(sources);
    fragment.prepend(intro);
    for (const group of withheldPositions(reading)) {
      const note = T.el('aside', 'candidate-choice-reason');
      note.dataset.withheldPropers = group.rows.map(row => row.id).join(' ');
      note.appendChild(T.el('strong', null, group.label));
      note.appendChild(T.el('p', null, 'It is not certain that this missal uses this text here.'));
      for (const row of group.rows) {
        if (row.sourceComparison) {
          const source = row.sourceComparison;
          const link = T.el('a', null, source.proper + ' in ' + source.edition_short + ' · related Latin text');
          link.href = 'index.html' + root.location.search + '#' + T.sourceComparisonHash(source, result.request.bible.id);
          const paragraph = T.el('p'); paragraph.appendChild(link); note.appendChild(paragraph);
        }
        for (const witness of row.historicalSources || []) {
          const passage = T.el('a', null, row.label + ' · ' + T.bookLabel(witness.edition_label));
          passage.href = '../sources/index.html' + root.location.search + '#' + T.historicalPassageHash(witness);
          const scan = T.el('a', null, T.plainNote(witness.locus) || 'See the page'); T.pointTo(scan, witness.url);
          const paragraph = T.el('p'); paragraph.append(passage, ' · ', scan); note.appendChild(paragraph);
        }
      }
      const details = T.el('details');
      details.appendChild(T.el('summary', null, 'Why this is uncertain'));
      const reasons = new Set(group.rows.map(row => T.plainNote(row.basis)).filter(Boolean));
      for (const basis of reasons) details.appendChild(T.el('p', null, basis));
      if (reasons.size) note.appendChild(details);
      const next = group.beforeEventId && contents.find(row => row.id === (prefix || '') + group.beforeEventId);
      fragment.insertBefore(note, next ? next.element : null);
    }
  }

  function formularyGapSection(T, result, mass, id) {
    const gap = result.formularyGap;
    const section = T.el('section', 'candidate-choice');
    section.dataset.formularyGap = gap.kind;
    const heading = T.el('h2', null, gap.title);
    heading.id = id;
    section.appendChild(heading);
    gap.reasons.forEach(function (reason) {
      section.appendChild(T.el('p', 'candidate-choice-reason', reason));
    });
    const sourceLink = mass && T.riteOpeningLink(mass, result.resolved?.form);
    if (sourceLink) section.appendChild(sourceLink);
    const witnesses = T.missalWitnessLinks(mass, result.resolved?.form)
      .filter(link => !link.rite_opening);
    const editions = new Map();
    for (const witness of witnesses) {
      if (!editions.has(witness.edition_label)) {
        const references = T.el('div', 'formulary-gap-sources');
        references.appendChild(T.el('h3', 'entry-meta', T.bookLabel(witness.edition_label)));
        const list = T.el('ul');
        references.appendChild(list);
        section.appendChild(references);
        editions.set(witness.edition_label, list);
      }
      const entry = T.el('li');
      const link = T.el('a', null, T.plainNote(witness.locus) || 'See the page');
      T.pointTo(link, witness.url);
      entry.appendChild(link);
      editions.get(witness.edition_label).appendChild(entry);
    }
    const about = T.plainNote(gap.basis || gap.source && gap.source.basis);
    if (about) {
      const details = T.el('details');
      details.appendChild(T.el('summary', null, gap.source ? 'Where this text comes from' : 'About this rite'));
      details.appendChild(T.el('p', null, about));
      section.appendChild(details);
    }
    return section;
  }

  function formularyGapDocument(T, result, branch, prefix, bible, mass, choose) {
    const fragment = document.createDocumentFragment();
    const id = 'formulary-gap' + (branch.option ? '-' + branch.option : '');
    const section = formularyGapSection(T, result, mass, id);
    function button(label, key) {
      const control = T.el('button', 'candidate-choice-apply', label);
      control.type = 'button';
      control.addEventListener('click', () => choose(branch, key, null));
      section.appendChild(control);
    }
    if (mass && result.resolved) {
      if (result.request.selectedReadableFormulary && result.resolved.standing !== 'said') {
        button('Return to the calendar day', null);
      }
    } else {
      offeredMasses(branch).forEach(row => button('Read ' + readableLabel(row), row.key));
    }
    fragment.appendChild(section);
    return { branch, result, prefix, fragment, bible,
      contents: [{ id: id, label: result.formularyGap.title, element: section, group: 'Day selection' }] };
  }

  /** Compact formulary option label for Propers select dropdowns. */
  function formularyOptionLabel(T, mass, language, mark) {
    const coverage = (mass.coverage && mass.coverage.languages || []).find(function (row) {
      return row.lang === language;
    });
    const base = T.titleText(mass) + (mark ? ' ' + mark : '');
    if (!coverage) return base;
    if (!Number.isInteger(coverage.targets) || coverage.targets === 0) return base + ' (no prayers here)';
    if (coverage.available_targets >= coverage.targets) return base;
    return base + ' (' + coverage.available_targets + ' of ' + coverage.targets + ' texts)';
  }

  /** The printed witnesses behind every text the rendered Day shows. */
  function dayWitnessLinks(T, runtime, sourceProper, resultMass) {
    const links = [];
    for (const row of runtime.branches) {
      const result = row.result;
      if (!result || !result.resolved) continue;
      links.push(...T.missalWitnessLinks(resultMass(result), result.resolved.form));
      links.push(...T.ordinaryWitnessLinks(runtime.ordinary, result.events));
      for (const event of result.events || []) {
        for (const group of event.orationGroups || []) {
          for (const member of group.members) {
            const proper = sourceProper(member, runtime.structure);
            if (proper?.witness_readings) links.push(...proper.witness_readings);
          }
        }
      }
      if (result.januaryPrayers) {
        const source = result.januaryPrayers;
        links.push({language: 'la', edition_label: 'Missale Romanum (2002)', url: source.latin_url, locus: source.label},
          {language: 'en', edition_label: 'ICEL English Antiphonary (2010)', url: source.english_url, locus: source.english_locus});
      }
      if (result.orationSelection) {
        const owner = (runtime.structure.masses || []).find(mass => mass.key === result.orationSelection.owner);
        links.push(...T.missalWitnessLinks(owner, 'main'));
      }
    }
    return links;
  }

  /** A definition list for Details; long values take a full row. */
  function definitionList(T, rows) {
    const list = T.el('dl', 'details-list');
    rows.forEach(function (row) {
      if (row[1] === null || row[1] === undefined || row[1] === '') return;
      const node = row[1].nodeType ? row[1] : null;
      const value = node ? '' : String(row[1]);
      const dt = T.el('dt', null, row[0]);
      const dd = T.el('dd', row[2] || null, value);
      if (node) dd.appendChild(node);
      if (value.length > 72) {
        dt.classList.add('is-wide');
        dd.classList.add('is-wide');
      }
      list.appendChild(dt);
      list.appendChild(dd);
    });
    return list;
  }

  /** One heading over a list of links, for Details. */
  function detailsLinkSection(T, heading, links) {
    const section = T.el('section', 'details-section');
    section.appendChild(T.el('h3', null, heading));
    const list = T.el('ul');
    links.forEach(function (link) {
      const item = T.el('li');
      const anchor = T.el('a', null, link.label);
      T.pointTo(anchor, link.href);
      item.appendChild(anchor);
      list.appendChild(item);
    });
    section.appendChild(list);
    return section;
  }

  /** The rest of the site, with this Missal's own place on its timeline. */
  function detailsElsewhere(T, editionId) {
    const stage = {
      'roman-1962': '#tradition=roman-stages-pian&stage=roman-stages-1962-june',
      postconciliar: '#tradition=roman-stages-postconciliar&stage=roman-stages-2008'
    }[editionId] || '';
    return detailsLinkSection(T, 'Elsewhere in Triptych', [
      { label: 'The Story of Salvation', href: '../scripture/' },
      { label: 'Catena Commentary', href: '../catena/' },
      { label: 'How the Missal Changed', href: '../history/' },
      { label: 'This edition on the Missal Timeline', href: '../history/?view=timeline' + stage },
      { label: 'Every Document', href: '../texts/' },
      { label: 'The Source Library', href: '../sources/' },
      { label: 'The Code, Canon by Canon', href: '../law/' }
    ]);
  }

  /** Shared debug/semantic projection over a resolved adapter result. */
  function projectSemanticResult(result) {
    if (!result) return null;
    return {
      resolved: result.resolved,
      ...(result.formularyGap ? {formularyGap: result.formularyGap} : {}),
      ...(result.partialReading ? {partialReading: result.partialReading} : {}),
      calendarResult: result.calendarResult,
      events: (result.events || []).map(function (event) {
        const projected = {
          id: event.id, kind: event.kind,
          semanticSlot: event.semanticSlot || null,
          editionSlotLabel: event.editionSlotLabel || null,
          selected: event.selected || null,
          seat: event.seat || null,
          speaker: event.speaker || null,
          action: event.action === true,
          locus: event.locus || null,
          sourceHooks: event.sourceHooks || []
        };
        if (event.kind === 'proper-choice') {
          projected.group = event.group;
          projected.selection = event.selection;
          projected.choiceBasis = event.choiceBasis;
          projected.options = (event.options || []).map(function (option) {
            return {
              id: option.id,
              events: (option.events || []).map(function (member) {
                return {
                  id: member.id, kind: member.kind,
                  semanticSlot: member.semanticSlot || null,
                  editionSlotLabel: member.editionSlotLabel || null,
                  selected: member.selected || null,
                  seat: member.seat || null,
                  sourceHooks: member.sourceHooks || []
                };
              })
            };
          });
        }
        return projected;
      }),
      coverage: result.coverage || [],
      explicitAbsences: result.explicitAbsences || [],
      unresolvedChoices: result.unresolvedChoices || [],
      ordinaryUnresolved: result.ordinaryUnresolved || []
    };
  }

  function parseWitnessOptionLabel(label) {
    const text = String(label || '');
    const dash = text.lastIndexOf(' — ');
    const title = dash >= 0 ? text.slice(0, dash).trim() : text;
    const rest = dash >= 0 ? text.slice(dash + 3).trim() : '';
    const match = /^(\d+\s+of\s+\d+\s+texts)(?:;\s*(.*))?$/i.exec(rest);
    if (match) return { title: title, count: match[1], detail: (match[2] || '').trim() };
    return { title: title, count: '', detail: rest };
  }

  function shortWitnessTitle(fullTitle, id) {
    let text = String(fullTitle || id || '').trim()
      .replace(/^(?:Antecedent English\s*\([^)]*\)|Historical antecedent English|Historical English)\s*:\s*/i, '')
      .trim();
    if (/lasance/i.test(text) || /lasance/i.test(String(id || ''))) {
      const year = /1946/.test(text) || /1946/.test(String(id || '')) ? '1946 Benziger' : (/1955/.test(text) ? '1945/55' : '1945');
      const qual = /1931[-–]1975|qualified-public-domain/i.test(text) ? ' · 1931–75 Latin' : '';
      return 'Lasance & Walsh (' + year + ')' + qual;
    }
    if (/cummiskey/i.test(text)) {
      const year = /1843/.test(text) ? '1843' : '1861';
      const qual = /transcription of its temporal/i.test(text) ? ' · temporal' : '';
      return 'Cummiskey (' + year + ')' + qual;
    }
    if (/lefebvre/i.test(text)) return 'Lefebvre Daily Missal (1925)';
    if (/caswall|lyra catholica/i.test(text)) return 'Caswall, Lyra Catholica (1849)';
    if (/w\.\s*j\.\s*irons|dies irae/i.test(text)) return 'Irons, Dies irae (Hymns A&M)';
    if (/mazzinelli/i.test(text)) return 'Mazzinelli, Holy Week (1870)';
    if (/little office/i.test(text)) return 'Little Office (Benziger, 1915)';
    if (/bute.*breviary/i.test(text)) return 'Bute, Roman Breviary (1908)';
    if (/triptych.*study/i.test(text)) return 'Triptych Study English';
    if (/icel/i.test(text)) {
      if (/antiphonary/i.test(text)) return 'ICEL (2010) · Antiphonary';
      if (/2016/i.test(text)) return 'ICEL (2010) · FDLC 2016';
      if (/2012/i.test(text)) return 'ICEL (2010) · FDLC 2012–13';
      if (/chant sheets/i.test(text)) return 'ICEL (2010) · Chant sheets';
      return 'ICEL (2010)';
    }
    if (text.length <= 54) return text;
    const yearMatch = /\b(1[5-9]\d{2}|20\d{2})\b/.exec(text);
    const trimmed = text.replace(/\s*\([^)]*\)/g, '').replace(/[:,].*$/, '').trim();
    const base = trimmed.length >= 12 && trimmed.length <= 48 ? trimmed : text.slice(0, 46).trim() + '…';
    return yearMatch && base.indexOf(yearMatch[1]) < 0 ? base + ' (' + yearMatch[1] + ')' : base;
  }

  function compactWitnessOptionLabel(label, id) {
    const parts = parseWitnessOptionLabel(label);
    const shortTitle = shortWitnessTitle(parts.title, id);
    return parts.count ? shortTitle + ' — ' + parts.count : shortTitle;
  }

  function propersMassHref(structure, mass, state) {
    return propersLink({ missal: structure.calendar, type: mass.kind || 'seasonal', mass: mass.key }, state);
  }

  function extractMassCitations(T, mass, structure, bible) {
    if (!mass || !bible || !T || typeof T.editionLoci !== 'function') return [];
    const seen = new Set();
    const rows = [];
    function visitCitations(properName, citations) {
      (citations || []).forEach(function (citation) {
        if (!citation || citation.unresolved) return;
        // Catena addresses chapters and verses strictly in Clementine Vulgate numbering and recasts internally to `bible`.
        const vulgateLoci = typeof T.lociFor === 'function' ? T.lociFor(citation, 'vulgate', 'clementine-vulgate') : null;
        const loci = (vulgateLoci && Array.isArray(vulgateLoci.loci) && vulgateLoci.loci.length)
          ? vulgateLoci.loci : null;
        if (!loci) return;
        const first = loci[0];
        if (!first || !first.book || !first.chapter) return;
        const sameChapter = loci.filter(function (loc) {
          return loc.book === first.book && loc.chapter === first.chapter;
        });
        const spans = [];
        let openBound = false;
        sameChapter.forEach(function (loc) {
          const rawLo = loc.first != null ? loc.first : loc.start;
          const rawHi = loc.last != null ? loc.last : loc.end;
          if (rawLo == null || rawHi == null) {
            openBound = true;
            return;
          }
          const lo = Number(rawLo);
          const hi = Number(rawHi);
          if (Number.isInteger(lo) && lo >= 1 && Number.isInteger(hi) && hi >= lo) {
            spans.push([lo, hi]);
          } else {
            openBound = true;
          }
        });
        let verses = '';
        if (!openBound && spans.length) {
          spans.sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; });
          const minVerse = spans[0][0];
          let maxVerse = spans[0][1];
          let contiguous = true;
          for (let i = 1; i < spans.length; i += 1) {
            if (spans[i][0] > maxVerse + 1) {
              contiguous = false;
              break;
            }
            if (spans[i][1] > maxVerse) maxVerse = spans[i][1];
          }
          if (contiguous) {
            verses = maxVerse > minVerse ? (minVerse + '-' + maxVerse) : String(minVerse);
          }
        }
        const picked = T.editionLoci(citation, bible);
        const displayLoci = (picked && Array.isArray(picked.loci) && picked.loci.length) ? picked.loci : loci;
        const refText = citation.ref || (T.formatLoci ? T.formatLoci(displayLoci, { book: citation.book || first.book }) : (first.book + ' ' + first.chapter + (verses ? ':' + verses : '')));
        const dedupeKey = [first.book, first.chapter, verses, bible.id].join('|');
        if (seen.has(dedupeKey)) return;
        seen.add(dedupeKey);
        rows.push({
          properName: properName || 'Scripture',
          ref: refText,
          book: first.book,
          chapter: Number(first.chapter),
          verses: verses,
          bibleId: bible.id
        });
      });
    }
    (mass.propers || []).forEach(function (proper) {
      if (!proper) return;
      visitCitations(proper.name, proper.citations);
      ['cycles', 'weekday_cycles'].forEach(function (family) {
        Object.values(proper[family] || {}).forEach(function (entry) {
          if (entry && entry.citations) visitCitations(proper.name, entry.citations);
        });
      });
    });
    return rows;
  }

  function extractMissalSourceId(missal, structure, mass, result) {
    const candidates = [
      missal && missal.edition_id,
      missal && missal.source_id,
      structure && structure.edition_id,
      structure && structure.source_id
    ];
    for (const value of candidates) {
      if (typeof value === 'string' && /^edition\.[a-z0-9_.-]+$/i.test(value)) return value;
    }
    if (result && Array.isArray(result.events)) {
      for (const event of result.events) {
        const sid = event && event.selected && event.selected.sourceId;
        if (typeof sid === 'string' && /^edition\.[a-z0-9_.-]+$/i.test(sid)) return sid;
      }
    }
    return null;
  }

  function buildWitnessInventory(T, structure, report, language, activeId, rawChoices) {
    const langRow = report && (report.languages || []).find(function (entry) { return entry.lang === language; });
    const totalUses = langRow && Number.isInteger(langRow.occurrences) ? langRow.occurrences : 0;
    const baseChoices = (rawChoices && rawChoices.length ? rawChoices : (T.coverageWitnesses(report, language) || []));
    const sources = (structure && structure.translations) || [];
    const items = baseChoices.map(function (row) {
      const parts = parseWitnessOptionLabel(row.label);
      const sourceRec = sources.find(function (s) {
        return s.lang === language && (s.source_id === row.id || (row.aliases || []).indexOf(s.source_id) >= 0);
      }) || null;
      const available = Number.isInteger(row.available) ? row.available : null;
      const isActive = Boolean(activeId && (row.id === activeId || (row.aliases || []).indexOf(activeId) >= 0)) ||
        (!activeId && baseChoices.length === 1);
      const ratioText = (available !== null && totalUses > 0) ? (available + '/' + totalUses) : '';
      const countText = parts.count || (ratioText ? available + ' of ' + totalUses + ' texts' : '');
      const sourceId = [row.id].concat(row.aliases || []).find(function (id) {
        return /^edition\.[a-z0-9_.-]+$/i.test(id);
      }) || null;
      return {
        id: row.id,
        aliases: row.aliases || [],
        fullLabel: row.label,
        title: sourceRec && sourceRec.public_label || parts.title,
        shortTitle: shortWitnessTitle(parts.title, row.id),
        available: available,
        total: totalUses,
        ratioText: ratioText,
        countText: countText,
        detail: parts.detail,
        rights: (sourceRec && sourceRec.rights) || (row.publication_bases && row.publication_bases[0]) || null,
        note: (sourceRec && (sourceRec.public_note || sourceRec.caution)) || null,
        sourceId: sourceId,
        active: isActive
      };
    });
    const active = items.find(function (one) { return one.active; }) || null;
    return {
      language: language,
      totalUses: totalUses,
      unresolved: !active && items.length > 1,
      activeId: active ? active.id : (activeId || null),
      active: active,
      choices: items
    };
  }

  function publishWorkspaceSnapshot(snapshot) {
    root.__triptychWorkspaceSnapshot = snapshot;
    if (typeof root.dispatchEvent === 'function' && typeof root.CustomEvent === 'function') {
      try { root.dispatchEvent(new root.CustomEvent('triptych:workspace-sync', { detail: snapshot })); }
      catch (_error) { /* Ignore event errors in non-browser hosts. */ }
    }
  }

  function renderTranslationWitnessChoice(input) {
    const { T, event, state, placement } = input;
    if (state.languages.translationWitness || state.languages.orations === T.SOURCE_LANGUAGE) return null;
    if (!placement || placement.event !== event) return null;
    const witnessState = placement.witnesses;
    if (!witnessState.choices.length) {
      const explanation = T.el('p', 'composed-note translation-witness-limitation',
        'No ' + T.languageName(state.languages.orations) + ' text of these prayers can be shown here.');
      explanation.dataset.translationWitnessLimitation = event.id;
      return explanation;
    }
    return null;
  }

  function syncPropers(T, runtime) {
    const state = runtime && runtime.normalized && runtime.normalized.state;
    if (!state || !runtime.structure) return;
    const mass = runtime.mass || (state.formulary && (runtime.structure.masses || []).find(function (row) {
      return row.key === state.formulary.id;
    })) || null;
    const missal = (runtime.missals || []).find(function (row) { return row.id === state.edition.id; }) || null;
    const bible = (runtime.bibles || []).find(function (row) { return row.id === state.bible.id; }) || null;
    let witnessInventory = null;
    let englishWitnesses = null;
    if (mass && state.languages) {
      let report = mass.coverage;
      if (runtime.result && runtime.result.events) {
        report = T.summarizeCoverage(T.selectedCoverageUnits(runtime.result, runtime.structure));
      }
      if (state.languages.orations !== T.SOURCE_LANGUAGE) {
        const rawChoices = T.coverageWitnesses(report, state.languages.orations);
        witnessInventory = buildWitnessInventory(T, runtime.structure, report,
          state.languages.orations, state.languages.translationWitness, rawChoices);
      } else {
        const rawEn = T.coverageWitnesses(report, 'en');
        if (rawEn && rawEn.length) {
          englishWitnesses = buildWitnessInventory(T, runtime.structure, report, 'en', null, rawEn);
        }
      }
    }
    const propersFormId = (runtime.result && runtime.result.resolved && runtime.result.resolved.form) || state.form || null;
    const propersForms = T.bookForms(mass, propersFormId);
    const propersFormRow = propersForms.length > 1 && propersForms.find(function (one) { return one.id === propersFormId; }) || null;
    const propersFormParts = formDisplayParts(propersFormRow);
    const propersReadingOptions = propersFormRow && state.requestedMode !== 'compare' ? {
      multiple: false,
      hasOptions: true,
      branches: [{
        territory: null,
        territoryLabel: null,
        massKey: mass.key,
        massName: T.titleText(mass),
        formId: propersFormRow.id,
        formLabel: propersFormParts.shortLabel,
        formOriginal: propersFormParts.original,
        forms: propersForms.map(function (one) {
          const parts = formDisplayParts(one);
          return {
            id: one.id,
            label: parts.label,
            original: parts.original,
            active: one.id === propersFormRow.id
          };
        }),
        readable: [],
        canReturnToDay: false,
        select: null
      }]
    } : null;
    publishWorkspaceSnapshot({
      entrance: 'propers',
      mode: state.requestedMode || 'read',
      outcome: runtime.outcome || 'ready',
      state: state,
      date: null,
      missal: missal,
      bible: bible,
      mass: mass ? { key: mass.key, name: T.titleText(mass), kind: mass.kind } : null,
      form: propersFormId,
      formLabel: propersFormRow ? propersFormParts.label : null,
      readingOptions: propersReadingOptions,
      winner: null,
      season: null,
      week: null,
      witnesses: witnessInventory,
      englishWitnesses: englishWitnesses,
      commemorations: [],
      citations: extractMassCitations(T, mass, runtime.structure, bible),
      missalSourceId: extractMissalSourceId(missal, runtime.structure, mass, runtime.result),
      coverageNotice: (root.document.getElementById('coverage-notice') || {}).textContent || ''
    });
  }

  // One study notice for the whole selection, including both comparison
  // sides and every territorial branch. A dated USCCB page belongs to Day,
  // never to an undated formulary or to an earlier Missal.
  function replaceReading(reading, content, runtime) {
    const state = runtime.normalized && runtime.normalized.state;
    const selections = state ? [state].concat(state.comparison?.sides || []) : [];
    const edition = runtime.bibles.find(row => row.language === 'es' &&
      selections.some(side => side.bible?.id === row.id));
    const spanish = edition || selections.some(side =>
      side.languages?.orations === 'es' || (side.options?.ordinary && side.languages?.ordinary === 'es'));
    if (!spanish) return reading.replaceChildren(content);
    const T = root.Triptych;
    const note = T.el('p', 'unit-claim reader-spanish-notice',
      (edition ? edition.label + '. ' : '') +
      'Textos en español para el estudio. No sustituyen al Misal ni al Leccionario aprobados.');
    note.lang = 'es';
    note.setAttribute('role', 'note');
    if (state.edition.id === 'postconciliar') {
      const date = state.entrance === 'day' && state.civilDate;
      const year = date && Number(date.slice(0, 4));
      // The publisher's MMDDYY links cannot distinguish 2120 from 2020.
      if (year >= 2020 && year <= Math.min(2099, new Date().getFullYear() + 1)) {
        const link = T.el('a', null, 'Lecturas del día en español (USCCB)');
        link.href = 'https://bible.usccb.org/es/bible/lecturas/' +
          date.slice(5, 7) + date.slice(8, 10) + date.slice(2, 4) + '.cfm';
        note.append(' ', link, '. Las lecturas y el salmo pueden variar en su parroquia.');
      }
      if (state.requestedMode === 'missal') {
        const link = T.el('a', null, 'Ordinario y prefacios cantados');
        link.href = 'https://www.usccb.org/es/prayer-and-worship/the-mass/musica-para-el-misal-romano';
        note.append(' ', link, ' (USCCB).');
      }
    }
    reading.replaceChildren(note, content);
  }

  return Object.freeze({ replaceReading, adaptProperChoiceRequest: adaptProperChoiceRequest, renderProperChoice: renderProperChoice,
    attachSourcePathChoices: attachSourcePathChoices, attachOtherReadings: attachOtherReadings, attachMemorialPrayers: attachMemorialPrayers,
    januaryPrayerChooser: januaryPrayerChooser, votiveChantChooser: votiveChantChooser,
    partialReadingDescription, withheldPositions, attachPartialReading, precedingServiceHref, attachServiceLinks,
    formularyGapSection: formularyGapSection, formularyGapDocument: formularyGapDocument, dayReadingSelector: dayReadingSelector, dayFormLabel: dayFormLabel, dayFormTitle: dayFormTitle, readableLabel: readableLabel,
    properChoiceRemovals: properChoiceRemovals, createDayDateControls: createDayDateControls,
    renderTranslationWitnessChoice: renderTranslationWitnessChoice,
    shortWitnessTitle: shortWitnessTitle, compactWitnessOptionLabel: compactWitnessOptionLabel,
    parseWitnessOptionLabel: parseWitnessOptionLabel, syncPropers: syncPropers,
    weekdayOrationControl: weekdayOrationControl,
    createDayIdentityBar: createDayIdentityBar, createPropersOrdinaryControls: createPropersOrdinaryControls,
    formularyOptionLabel: formularyOptionLabel, projectSemanticResult: projectSemanticResult,
    standingLabel: standingLabel, dayRank: dayRank, ANY_VERSION: ANY_VERSION, dayChoiceOptions: dayChoiceOptions, dayChoiceSection: dayChoiceSection, regionWords: regionWords, choiceOptionName: choiceOptionName, nameKept: nameKept, dayWitnessLinks: dayWitnessLinks, definitionList: definitionList,
    detailsLinkSection: detailsLinkSection, detailsElsewhere: detailsElsewhere });
}));
