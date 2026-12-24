/* The Ordinary of the Mass as page elements: one presenter for Day, Propers
 * and Compare, loaded on demand by reader-optional-runtime.js.
 *
 * WHERE EACH PROPER SITS IS NOT DECIDED HERE. It is declared in the missal's own
 * ordo-missae inventory, carried through `structure/ordinary/<calendar>.json`
 * as `slots`, and each slot cites the rubric that puts it there. This file
 * resolves those declarations against the elements actually on screen and
 * refuses to invent a seat for a proper that has none.
 */

'use strict';

(function () {
  const T = window.Triptych;
  const Seating = window.OrdinarySeating;

  // The celebration is the page's h1. A major division of its Ordinary is h2,
  // and every part said is h3, whether it is an element of the frame or a
  // proper of the day. Those two are the same kind of thing to a reader moving
  // by headings; making a Proper outrank the division it stands in would state
  // a hierarchy the Mass does not have.
  const DIVISION_HEADING = 'h2';
  const PART_HEADING = 'h3';

  // What the caller configured; see configureOrdinaryRenderer.
  const state = {
    // As the reader asked for it; resolved against the file in chosenLanguage.
    ordinaryLang: null,
    // group id -> chosen option id
    variants: {},
    // Whether the reasoning (notes, derivation) stands in the margin.
    why: false,
    // Whether the page is of a day, or of a Mass without one.
    dated: false
  };

  /* ------------------------------------------------------------------------
   * The margin
   *
   * A margin is a `<details>` so that it works with no script at all and so
   * that on a narrow screen it is one line the reader may open, sitting AFTER
   * the text it annotates rather than before it. Stacking it above the text is
   * what the wide layout is there to avoid, and a narrow screen must not undo
   * that by another route.
   *
   * On a wide screen the disclosure is opened and its summary hidden, so it
   * reads as a marginal note and not as a control. That is done here rather
   * than in CSS because `details` hides its own content when it is closed, and
   * no stylesheet can overrule that.
   * --------------------------------------------------------------------- */

  function margin(summaryText) {
    const node = document.createElement('details');
    node.className = 'margin';
    const summary = document.createElement('summary');
    summary.className = 'margin-summary';
    summary.textContent = summaryText;
    node.appendChild(summary);
    return node;
  }

  /** An annotated block: the text, and the margin beside it. */
  function annotated(body, note) {
    const node = T.el('div', 'annotated');
    const text = T.el('div', 'annotated-text');
    text.appendChild(body);
    node.appendChild(text);
    if (note) node.appendChild(note);
    return node;
  }

  /* ------------------------------------------------------------------------
   * The Ordinary
   *
   * The unvarying frame the day's propers are set into — literally so: with the
   * Ordinary on, the propers are rendered inside it, each at the place its
   * missal declares, so the page reads down the Mass in the order it is said.
   *
   * NOTHING ABOUT RIGHTS IS DECIDED HERE. The generator has already dropped
   * every witness it may not publish and has written, on each element, which of
   * its two texts is absent and under which recorded reason. This code prints
   * what it is handed. That matters most where it would be easiest to be
   * careless: one missal's English is freely given and another's is withheld by
   * a licence, and a reader must be able to tell those two apart on sight.
   *
   * NOR IS ANY PLACEMENT DECIDED HERE. `file.slots` is the missal's own
   * statement of where each proper stands, each with the rubric that puts it
   * there. Many postconciliar-frame elements carry no text on this distribution
   * surface, and that changes nothing: an element that names its absence still
   * marks the place, and the day's Collect is seated after the unavailable one
   * rather than in its stead.
   * --------------------------------------------------------------------- */

  const variantGroupsOf = Seating.variantGroupsOf;

  /** The option chosen in each group, defaulting to the one the source marks. */
  function chosenOption(file, group) {
    return Seating.chosenOption(group, state.variants[group.group]);
  }

  /** A witness's acknowledgement, printed where its words are, never in a footer. */
  function witnessNote(file, sourceId, lang) {
    return (file.translations || []).find((one) => one.source_id === sourceId && one.lang === lang) || null;
  }

  /** The languages this Ordinary speaks of, as its own file declares them. */
  function languagesOf(file) {
    return (file && file.languages) || [];
  }

  /** How many elements this frame carries, as its own file counts them. */
  function frameSize(file) {
    const first = languagesOf(file)[0];
    return first ? first.elements : 0;
  }

  /**
   * The language the Ordinary is read in.
   *
   * The reader's choice where the file offers it, and otherwise the first
   * language the file actually holds anything in — never simply the first
   * declared, which for a missal whose English is withheld would open the page
   * on a language it has not one word of.
   */
  function chosenLanguage(file) {
    const offered = languagesOf(file);
    return offered.find((one) => one.lang === state.ordinaryLang) ||
      offered.find((one) => one.held > 0) || offered[0] || null;
  }

  /**
   * How an element names the reason it is silent.
   *
   * The reason itself is stated once, in the preamble, with how many elements
   * it covers; here the element uses its short reader label. Printing the reason in
   * full at every element put a 700-character paragraph on the page 39 times
   * over the postconciliar frame, and would have put a 400-character one there
   * 195 times the moment a reader asked the 1962 Ordinary for its Latin. Each
   * key stays on the source row as a stable identifier, not reading prose.
   */
  // The kinds are the record's own vocabulary. A reader gets a plain clause, or
  // none where the label already says everything the kind would add: that the
  // rite prints nothing here, or that the text stands in the day's formulary.
  const ABSENCE_KIND_PROSE = Object.freeze({
    'witness-gap': 'not in this source edition',
    'model-gap': 'not yet settled here',
    'rights': 'withheld for copyright',
    'rights-withheld': 'withheld for copyright',
    'rights-unresolved': 'its copyright standing is not settled',
    'no-exemplar': '',
    'not-applicable': '',
    'outside-layer': ''
  });
  // Two recorded labels speak of exemplars and payloads. The record keeps them;
  // the page says the same fact in a reader's words.
  const ABSENCE_LABEL_PROSE = Object.freeze({
    'official-exemplar-not-carried': 'The official text of this part is not held here',
    'priest-prayer-said-quietly': 'No printed source of this quiet prayer is held here'
  });

  /** The plain clause for a kind; '' where the reason's own label suffices. */
  function absenceKindWord(kind) {
    return Object.prototype.hasOwnProperty.call(ABSENCE_KIND_PROSE, kind)
      ? ABSENCE_KIND_PROSE[kind] : 'not available here';
  }

  function absenceWord(file, key) {
    if (!key) {
      return 'This Ordinary holds none here and records no reason, which is a ' +
        'defect in its source rather than a silence about the rite.';
    }
    const found = (file.absences || []).find((one) => one.key === key);
    if (!found) return 'The reason for this absence is not recorded.';
    const detail = absenceKindWord(String(found.kind || 'unavailable'));
    return absenceLabel(found).replace(/\.\s*$/, '') + (detail ? ' — ' + detail : '') + '.';
  }

  function absenceLabel(row) {
    // A cached older Ordinary may lack labels while this script is newer.
    // Keep the silence explicit without exposing the storage key or `undefined`.
    if (row && Object.prototype.hasOwnProperty.call(ABSENCE_LABEL_PROSE, row.key)) {
      return ABSENCE_LABEL_PROSE[row.key];
    }
    return row && typeof row.label === 'string' && row.label.trim()
      ? row.label : 'This text is not shown here';
  }

  function ordinaryAbsence(file, lang, key, applicability) {
    if (lang === 'es') {
      const found = (file.absences || []).find(one => one.key === key);
      let reason = key === 'not-a-text' ? 'Este elemento no contiene texto.'
        : key === 'appointment-not-established' ? 'No se ha determinado el texto del Ordinario para este día.'
          : found?.label || 'Texto del Ordinario no disponible en español.';
      if (applicability) reason = applicability.state === 'unresolved'
        ? 'No se ha determinado si este texto corresponde a la misa seleccionada.'
        : 'Este texto no corresponde a la misa seleccionada.';
      const note = T.el('p', 'notice', reason);
      note.lang = 'es';
      return note;
    }
    const words = applicability ? (applicability.state === 'unresolved'
      ? 'Whether the text held here belongs to this Mass is not settled.'
      : 'The text held here belongs to another Mass.')
      : absenceSentence(file, lang, key);
    // The recorded reason stands once in the preamble, and here where asked for.
    return T.el('p', 'notice', words + (state.why && !applicability ? ' ' + absenceWord(file, key) : ''));
  }

  /** What is true of an Ordinary text that is not here, in the words the Propers use. */
  function absenceSentence(file, lang, key) {
    const found = (file.absences || []).find((one) => one.key === key);
    if (!found) return absenceWord(file, key);
    if (key === 'appointment-not-established') {
      return state.dated ? 'Which text is said on this day is not settled here.' : 'The day of the Mass decides which text is said here.';
    }
    if (found.kind === 'outside-layer' || key === 'appointed-text-printed-with-formulary') {
      return 'This text changes with the day and is not given here yet.';
    }
    if (found.kind === 'not-applicable') return absenceLabel(found).replace(/\.\s*$/, '') + '.';
    return T.absenceSentence(lang, /^rights/.test(found.kind) ? 'not-publishable' : 'unresolved');
  }

  /** Whether the record says the Missal itself prints no text at this place. */
  function missalPrintsNothing(element, file) {
    const key = element.absent && element.absent.latin;
    const found = key && (file.absences || []).find((one) => one.key === key);
    return !!found && found.kind === 'not-applicable';
  }

  /**
   * Whether a language is left out here without a word. The Missal prints no
   * Latin for what a hand missal adds, and "About this Order of Mass" says so
   * once, with the number of such parts.
   */
  function saidInPreamble(element, file, lang) {
    return lang === 'la' && !state.why && missalPrintsNothing(element, file) && element.absent.latin !== 'not-a-text';
  }

  function hasNoOrdinaryWords(element, file, lang) {
    // Only the explicit structural absence and its matching coverage may
    // silence a warning. Missing or contradictory metadata remains visible.
    const languages = Array.isArray(file.languages) ? file.languages.filter((one) => one && one.lang === lang) : [];
    if (languages.length !== 1 || !element.absent ||
        element.absent[languages[0].absent] !== 'not-a-text' ||
        (element.translations != null && !Array.isArray(element.translations)) ||
        (element.translations || []).some((one) => one && one.lang === lang)) return false;
    const absences = Array.isArray(file.absences) ? file.absences.filter((one) => one && one.key === 'not-a-text') : [];
    if (absences.length !== 1 || absences[0].kind !== 'not-applicable' || absences[0].state !== 'unavailable') return false;
    if (file.language_absences != null) {
      const scoped = Array.isArray(file.language_absences) ? file.language_absences.filter((one) =>
        one && one.lang === lang && one.key === 'not-a-text') : [];
      if (scoped.length !== 1 || scoped[0].kind !== 'not-applicable' || scoped[0].state !== 'unavailable') return false;
    }
    const coverage = element.coverage;
    const rows = coverage && coverage.schema === 'triptych-missal-unit-coverage/v1' &&
      Array.isArray(coverage.languages) ? coverage.languages.filter((one) => one && one.lang === lang) : [];
    return rows.length === 1 && rows[0].availability === 'inapplicable';
  }

  /**
   * Say which words of a heading are Latin, so they are spoken as Latin.
   *
   * The record is the judge: a name that is the element's own incipit is Latin,
   * and so is the tail of "Eucharistic Prayer I — Te igitur". Any other name is
   * the page's own language and stays so.
   */
  function markLatinName(heading, element) {
    // A record without an incipit may still open its held Latin with its name.
    const latin = (element.translations || []).find((one) => one.lang === 'la' && one.text);
    const incipit = element.latin_incipit ||
      (latin && T.repeatsOpening && T.repeatsOpening(element.name, latin.text, true) ? element.name : null);
    if (!incipit) return;
    if (element.name === incipit) { heading.lang = 'la'; return; }
    const at = element.name.lastIndexOf(' — ');
    const tail = at < 0 ? '' : element.name.slice(at + 3);
    if (!tail || incipit.slice(0, tail.length) !== tail) return;
    heading.textContent = element.name.slice(0, at + 3);
    const words = T.el('span', 'proper-name-latin', tail);
    words.lang = 'la';
    heading.appendChild(words);
  }

  /**
   * The heading an element gets, or none.
   *
   * A rubric and a section head are printed matter and not prayers with names:
   * they carry no `name`, and the page used to fall back to the last segment
   * of the storage key, so `rubrica-sacerdos-ad-pedes-altaris` stood over the
   * priest's words as though the book had printed it. It did not. An element
   * with nothing to be called is set without a title, exactly as the missal
   * sets it, and its page or number rides with the text instead.
   */
  function elementHeading(element, language) {
    if (!element.name) return null;
    const name = T.massPartName(element.name, language);
    const heading = T.el(PART_HEADING, 'proper-name', name);
    if (language === 'es' && name !== element.name) heading.lang = 'es';
    else markLatinName(heading, element);
    // The speaker is deliberately NOT set here any more. It rode in the heading
    // as a small grey span, which meant the 9 elements that carry a speaker and
    // no name showed none at all, and the rest showed it where a reader looking
    // at the words was not looking. It is now set against the words themselves.
    if (element.locus) {
      const ref = T.el('span', 'proper-ref', element.locus);
      if (heading.lang === 'la') ref.lang = 'en';
      heading.appendChild(ref);
    }
    return heading;
  }

  /**
   * Words the book prints as conditional inside a row.
   *
   * The generator declares each span (`conditional_spans`), checks that its
   * text occurs exactly once in the row, and states its window and a rubric
   * sentence. The words stay where the book prints them, in its own brackets;
   * here they are only marked, and the rubric that governs them is set once
   * under the element, so the condition is never separated from its words.
   * Nothing is omitted or added on the strength of the date.
   */
  function markConditionalWords(section, body, held) {
    // Words left out on some days are dropped on those days, and the book's own
    // rubric beside them says so.
    const spans = (Array.isArray(held.conditional_spans) ? held.conditional_spans : [])
      .filter((span) => span && !span.unsaid);
    for (const span of spans) {
      if (!span || typeof span.text !== 'string' || !span.text) continue;
      // SHOW_TEXT is 4; a document without tree walkers (the fake DOM the
      // static tests use) still receives the rubric below, unmarked.
      const walker = typeof document.createTreeWalker === 'function'
        ? document.createTreeWalker(body, 4) : null;
      let node;
      while (walker && (node = walker.nextNode())) {
        const at = node.nodeValue.indexOf(span.text);
        if (at < 0) continue;
        const match = node.splitText(at);
        match.splitText(span.text.length);
        const mark = T.el('span', 'ordinary-conditional');
        mark.lang = held.lang;
        mark.setAttribute('data-conditional', 'true');
        if (span.rubric) mark.title = span.rubric;
        match.parentNode.replaceChild(mark, match);
        mark.appendChild(match);
        break;
      }
      if (span.rubric) {
        const note = T.el('p', 'composed-note ordinary-conditional-note', span.rubric);
        note.lang = held.lang === 'es' ? 'es' : 'en';
        section.appendChild(note);
      }
    }
  }

  function renderPairedElement(element, file, language, context) {
    const section = T.el('section', 'proper ordinary-element is-' + element.kind);
    const heading = elementHeading(element, language.lang);
    if (heading) section.appendChild(heading);
    if (hasNoOrdinaryWords(element, file, 'la') && element.latin_incipit && element.latin_incipit !== element.name) {
      const incipit = T.el('p', 'proper-incipit', element.latin_incipit);
      incipit.lang = 'la';
      section.appendChild(incipit);
    }
    const pair = T.el('div', 'text-pair');
    for (const lang of ['la', language.lang]) {
      if (hasNoOrdinaryWords(element, file, lang)) continue;
      const selected = window.LiturgyReaderStateAdapters.selectOrdinaryTranslation(element, file, lang, null, context);
      const raw = selected.availability === 'held' && (element.translations || []).find(function (row) {
        return row.lang === lang && (row.source_id || row.source || null) === selected.sourceId && row.text === selected.text;
      });
      const witness = raw && witnessNote(file, raw.source_id, raw.lang);
      const side = T.textSide(lang, {
        sourceId: selected.sourceId, rights: selected.rights,
        relationship: raw && (raw.coverage_relationship || raw.relation),
        collation: selected.collation, availability: selected.availability
      });
      const body = renderElement(element, file, { language: lang, held: raw || null,
        selected: selected, suppressHeading: true, suppressIncipit: lang !== 'la' });
      side.appendChild(body);
      if (raw && witness && !raw.reading_note) side.appendChild(T.el('p', 'composed-note ordinary-reading-source',
        (lang === 'es' ? 'Fuente · ' : 'Source: ') + (witness.label || raw.source_id)));
      pair.appendChild(side);
    }
    section.appendChild(pair);
    return section;
  }

  /** In a Mass opened by its name, the place of a text that its day decides. */
  function standInOf(element, file) {
    return !state.dated && ((file.undated || {}).stand_ins || []).find((row) => row.element === element.key) || null;
  }

  /** Which texts may come there, with the one that serves most days and the others by their days. */
  function renderStandIn(element, file, row, context) {
    const section = T.el('section', 'proper ordinary-element is-prayer is-by-name');
    const heading = elementHeading(element, chosenLanguage(file)?.lang);
    if (heading) section.appendChild(heading);
    section.appendChild(T.el('p', 'notice', row.text));
    const parts = new Map((file.sections || []).flatMap((one) => one.elements || []).map((one) => [one.key, one]));
    const draw = (events) => renderSemanticFrame(events, {
      section: () => null,
      element: (event) => renderElement(event.element, file, undefined, context),
      proper: (event) => renderStatement(event.group, draw(event.items),
        'by-name-' + event.group.elements[0].replace(/\W+/g, '-'), standInFolds)
    });
    const drawAll = (keys, groups) => draw(Seating.nestGroups(keys.map((key) =>
      ({ kind: 'ordinary_element', element: parts.get(key) })), groups));
    const common = drawAll(row.common_elements, []);
    section.append(row.common ? renderStatement({ text: row.common, folded: true }, common, null, standInFolds) : common,
      renderStatement({ text: row.others, folded: true }, drawAll(row.other_elements,
        file.undated.groups.filter((group) => !group.folded)), null, standInFolds));
    return section;
  }
  const standInFolds = new Set();

  function renderElement(element, file, options, context) {
    const standIn = !options && standInOf(element, file);
    if (standIn) return renderStandIn(element, file, standIn, context);
    // The kind rides on the class, because how a missal sets an element is
    // decided by what kind of thing it is: a rubric in italic, a head across
    // the measure, a prayer in the reading face. Who says it is on the heading,
    // where the reader is looking when they want to know.
    const explicit = options || {};
    const requested = chosenLanguage(file);
    const translations = element.translations || [];
    const showLatin = !options && requested?.lang === 'es' && translations.some(row => row.lang === 'la') &&
      !translations.some(row => row.lang === 'es') && !hasNoOrdinaryWords(element, file, 'es');
    if (!options && (state.textDisplay === 'latin-and-selected' || showLatin) && requested && requested.lang !== 'la' &&
        !['la', requested.lang].every((lang) => hasNoOrdinaryWords(element, file, lang)) &&
        !(saidInPreamble(element, file, 'la') && translations.some((row) => row.lang === requested.lang))) {
      return renderPairedElement(element, file, requested, context);
    }
    const section = T.el('section', (options ? 'text-side-body is-' : 'proper ordinary-element is-') + element.kind);

    const heading = explicit.suppressHeading ? null : elementHeading(element, requested?.lang);
    if (heading) section.appendChild(heading);

    const language = explicit.language ? { lang: explicit.language } : chosenLanguage(file);
    const guarded = language && translations.some((one) => one.lang === language.lang &&
      Object.prototype.hasOwnProperty.call(one, 'applicability'));
    const selected = explicit.selected || (guarded &&
      window.LiturgyReaderStateAdapters.selectOrdinaryTranslation(element, file, language.lang, null, context));
    const held = selected ? (selected.availability === 'held' && translations.find((one) =>
      one.lang === language.lang && one.text === selected.text &&
      (one.source_id || one.source || null) === selected.sourceId) || null)
      : (options ? explicit.held : (language
        ? translations.find((one) => one.lang === language.lang) || null : null));
    if (held) {
      const noteLanguage = held.lang === 'es' ? 'es' : 'en';
      if (held.reading_note) {
        const note = T.el('p', 'composed-note ordinary-reading-note',
          String(held.reading_note).replace(/Cummiskey,1861\b/g, 'Cummiskey, 1861'));
        note.lang = noteLanguage;
        // What the note is about, for the page to name it by.
        note.setAttribute('data-text-language', held.lang);
        note.setAttribute('data-text-relationship', held.coverage_relationship || held.relation || '');
        if (held.rights) note.setAttribute('data-text-rights', held.rights);
        if (missalPrintsNothing(element, file)) note.setAttribute('data-no-counterpart', '');
        section.appendChild(note);
      }
      // No label above the words. "Composed text — not scripture" is true of
      // every element of an Ordinary, so saying it 195 times said nothing 194
      // of those times; what distinguishes a rubric from a prayer here is how
      // it is set, which is what distinguishes them in the book.
      // A head is one line unless the book prints a rubric under its title
      // (the 1962 Preface titles): the title stays the head and the rubric is
      // set as a rubric, never in the head's capitals and spacing.
      const headBreak = element.kind === 'heading' && typeof held.text === 'string'
        ? held.text.trim().indexOf('\n') : -1;
      const shown = headBreak > 0
        ? Object.assign({}, held, { text: held.text.trim().slice(0, headBreak).trim() })
        : held;
      const body = T.ordinaryText(element, shown, !heading ? element.locus : null);
      section.appendChild(body);
      if (headBreak > 0) {
        const rubric = T.el('p', 'composed ordinary-head-rubric',
          held.text.trim().slice(headBreak + 1).trim());
        rubric.lang = held.lang;
        section.appendChild(rubric);
      }
      markConditionalWords(section, body, held);

      const witness = witnessNote(file, held.source_id, held.lang);
      if (held.reading_note && held.source_id) {
        const source = T.el('p', 'composed-note ordinary-reading-source',
          (held.lang === 'es' ? 'Fuente · ' : 'Source: ') + (witness && witness.label || held.source_id));
        source.lang = noteLanguage;
        section.appendChild(source);
      }
      if (held.reading_note && held.note && state.why) {
        const note = T.el('p', 'composed-note element-apparatus', held.note);
        note.lang = noteLanguage;
        section.appendChild(note);
      }
      if (witness) {
        // The condition the licence attaches travels with the words it
        // licenses. Printing it once at the foot of the page would let the two
        // be separated by any reader who copied a prayer out of it.
        //
        // Which witness supplied the words is different: it is the same answer
        // for every element of an Ordinary served from one printing, and
        // repeating it 195 times said nothing 194 of those times. It is named
        // once, above, where the Ordinary declares what it was taken from.
        if (witness.acknowledgement) {
          const grant = T.el('p', 'composed-note ordinary-grant', witness.acknowledgement);
          if (witness.rights) grant.setAttribute('data-publication-basis', witness.rights);
          section.appendChild(grant);
        }
      }
    }

    // The Latin incipit earns its place only where the words are not shown: it
    // is then the sole thing identifying which prayer this is. And only where
    // it is not already the heading: an element the artifact names by its own
    // incipit carries one string in both fields, and printing it twice says the
    // same thing twice under two settings.
    const noWordsAnywhere = hasNoOrdinaryWords(element, file, 'la') &&
      (!language || hasNoOrdinaryWords(element, file, language.lang));
    if (!held && !explicit.suppressIncipit && !noWordsAnywhere && element.latin_incipit && element.latin_incipit !== element.name) {
      const incipit = T.el('p', 'proper-incipit', element.latin_incipit);
      incipit.lang = 'la';
      section.appendChild(incipit);
    }

    // Which languages this element does not answer, and under what reason.
    //
    // The one the reader asked for is always said, so a chosen language that
    // is empty here can never be silently empty — including the postconciliar
    // English projection, whose distinct rights, witness, model and layer states
    // must stay explicit. The others are said only where the element holds
    // nothing in any language at all; there the reader is looking at an incipit and is owed the entire
    // account of why, and everywhere else the count stands in the preamble
    // rather than under 195 elements that do have their words.
    const choice = selected && selected.availability === 'choice-required';
    if (choice) section.appendChild(T.el('p', 'composed-note unit-absence',
      'Several ' + T.languageName(language.lang) + ' Ordinary witnesses are held; no witness was selected.'));
    if ((options || guarded) && !held && !choice &&
        !(selected && selected.absenceKey === 'not-a-text' && !selected.applicability &&
          hasNoOrdinaryWords(element, file, language.lang))) {
      const note = ordinaryAbsence(file, language.lang, selected.absenceKey, selected.applicability);
      note.setAttribute('data-text-absence', language.lang + ':' + selected.reason);
      const typed = !selected.applicability &&
        (file.absences || []).find((one) => one.key === selected.absenceKey);
      if (typed && typed.kind) note.setAttribute('data-absence-kind', typed.kind);
      section.appendChild(note);
    }
    // The publisher prints the Eucharistic Prayer in one place. Each dismissal
    // owns a source link at its selected formula, including the two link-only texts.
    const dismissal = (element.conditions || []).some(row => row.variable === 'dismissal');
    const prayerOpening = /^prex-eucharistica\/(te-igitur|prex-eucharistica-(ii|iii|iv))$/.test(element.key);
    if (language && (dismissal || prayerOpening && language.lang === 'en')) {
      const links = (element.missal_witness_links || []).filter(link =>
        (link.languages || [link.language]).includes(language.lang));
      const source = links.find(link => link.url.startsWith('https://rmhealey.com/docs/RMU/#')) ||
        (dismissal ? links[0] : null);
      if (source) section.appendChild(T.publishedPrayerLink(source, true));
    }
    const anywhere = translations.length > 0;
    for (const one of languagesOf(file)) {
      if (options || (guarded && one.lang === language.lang)) continue;
      // A gap concerns those who read the language, and Latin concerns them all.
      if (language && one.lang !== language.lang && one.lang !== 'la') continue;
      if (hasNoOrdinaryWords(element, file, one.lang)) continue;
      if (translations.some((row) => row.lang === one.lang)) continue;
      if (anywhere && (!language || one.lang !== language.lang)) continue;
      // In monolingual non-Latin reading, do not repeat a second Latin gap card
      // when the requested language is already explicitly marked absent.
      if (!options && language && one.lang !== language.lang &&
          state.textDisplay !== 'latin-and-selected' &&
          !hasNoOrdinaryWords(element, file, language.lang)) continue;
      if (saidInPreamble(element, file, one.lang)) {
        if (anywhere && !held) section.hidden = true;
        continue;
      }
      const absenceKey = (element.absent || {})[one.absent];
      const foundAbsence = absenceKey && (file.absences || []).find((row) => row.key === absenceKey);
      const notice = ordinaryAbsence(file, one.lang, absenceKey);
      if (foundAbsence && foundAbsence.kind) notice.setAttribute('data-absence-kind', foundAbsence.kind);
      section.appendChild(notice);
    }
    // The note is the transcriber's apparatus — which capital is a drop, where
    // the Latin column prints a cross, which leaf a reading came from. It is
    // 48,000 characters across this Ordinary and none of it is the Mass, so it
    // stays in the record and off the page a reader follows the Mass with.
    // It reappears with the rest of the reasoning when that is asked for.
    if (element.note && state.why) {
      section.appendChild(T.el('p', 'composed-note element-apparatus', element.note));
    }
    return section;
  }

  /**
   * What the Ordinary says about itself, once for the page.
   *
   * It is the same file for every branch on the date, so saying it per branch
   * would say it twice about one thing. It stands above the Masses because it
   * governs all of them.
   *
   * Two kinds of thing were mixed here and are now separated, because a reader
   * opening the page to follow the Mass met about three thousand characters
   * before a word of any prayer. What the reader must see is the standing —
   * what this book is, whose English it is, on what condition, and what is
   * withheld and how much of it. How the file was arrived at is apparatus: it
   * goes in the margin with the rest of the reasoning, where the same toggle
   * governs it as governs everything else of that kind.
   */
  function ordinaryPreamble(file, events) {
    const body = T.el('div', 'mass-head');
    const language = chosenLanguage(file);
    body.appendChild(T.el('p', 'entry-meta', [file.edition,
      language ? 'read in ' + T.languageName(language.lang) : null
    ].filter(Boolean).join(' · ')));
    // What is said of a language is for those who read it; Latin stands beside each.
    const read = (lang) => !lang || !language || lang === 'la' || lang === language.lang;

    body.appendChild(T.el('p', 'row-meta', file.advisory));

    // One line per witness, carrying its label and the caution it travels
    // under. The label used to be printed twice — once as "Translation: …" and
    // again at the head of its own caution — which is one fact in two places
    // and the first step towards two facts.
    for (const witness of file.translations || []) {
      if (!witness.label || !read(witness.lang)) continue;
      body.appendChild(T.el('p', 'row-meta',
        witness.label + (witness.caution ? ' — ' + witness.caution : '')));
    }

    // What this Ordinary withholds, said once, with how many elements each
    // reason covers. Every element that is silent names one of these, so the
    // account is on the page exactly once and every silence points at it.
    const parts = events && new Set(events.map((one) => one.id));
    for (const absence of file.absences || []) {
      // A page of one Mass answers for the parts it has.
      if (parts && !(file.sections || []).some((section) => (section.elements || []).some((one) =>
        parts.has('ordinary-element/' + one.key) && Object.values(one.absent || {}).includes(absence.key)))) continue;
      const rows = (file.language_absences || []).filter((one) => one.key === absence.key);
      const count = rows.length ? Math.max(0, ...rows.filter((one) => read(one.lang)).map((one) => one.count)) : absence.count;
      if (count === 0) continue;
      const line = T.el('p', 'row-meta ordinary-absence');
      line.appendChild(T.el('span', 'ordinary-absence-key', absenceLabel(absence)));
      // The label says why, but for the rights.
      const rights = /^rights/.test(absence.kind) ? ' · ' + absenceKindWord(absence.kind) : '';
      line.appendChild(document.createTextNode(
        ' — in ' + count + ' of its ' + frameSize(file) + ' parts' + rights + '.'));
      body.appendChild(line);
    }

    for (const group of variantGroupsOf(file)) {
      const chosen = chosenOption(file, group);
      if (chosen) {
        body.appendChild(T.el('p', 'row-meta',
          group.name + ': ' + chosen.name + '. ' + group.what));
      }
    }

    const wrapper = T.el('details', 'text-note ordinary-preamble');
    wrapper.append(T.el('summary', null, 'About this Order of Mass and its books'), annotated(body, ordinaryMargin(file)));
    return wrapper;
  }

  /** How this frame was arrived at: apparatus, and behind the same toggle. */
  function ordinaryMargin(file) {
    const node = margin('Ordinary resolution');
    if (file.derived_from || file.slots_derived_from) {
      const notes = T.el('details', 'edition-transcription-notes');
      notes.appendChild(T.el('summary', null, 'Edition & transcription notes'));
      if (file.derived_from) notes.appendChild(T.el('p', 'margin-why', file.derived_from));
      // Where the seats came from. A page that sets one book's propers into
      // another book's frame owes the reader that sentence.
      if (file.slots_derived_from) {
        notes.appendChild(T.el('p', 'margin-why', file.slots_derived_from));
      }
      node.appendChild(notes);
    }
    return node;
  }

  /**
   * The elements this frame is actually showing, in order.
   *
   * Which they are depends on the reader's choice of Eucharistic Prayer, which
   * is why a seat is resolved against this list and not against the file.
   */
  function shownElements(file) {
    return Seating.shownElements(file, state.variants);
  }

  /**
   * The declared seats, resolved to positions among the elements on screen.
   *
   * `at[n]` is the index a proper seated by slot `n` is inserted at: an `after`
   * puts it one place further on than a `before` on the same element, which is
   * how two slots on neighbouring elements land in one position without either
   * being ambiguous about which element it named.
   */
  const seats = Seating.seats;

  /**
   * Which propers go where, without ever reordering the missal.
   *
   * The rule is one sentence and it is worth stating exactly, because the
   * tempting alternatives all quietly rearrange a book. Walk the day's propers
   * in the order the missal prints them. A proper whose name a slot claims is
   * seated there, PROVIDED that seat is not behind the last one used. A proper
   * no slot claims rides with the one before it, which is where the missal put
   * it. And the first proper that would send the reading backwards ends the
   * interleaving: it and everything after it are shown after the frame, in the
   * missal's own order.
   *
   * That last clause is the whole of the honesty here. A day carrying four
   * Masses — Christmas — or a rite that departs from the frame — Good Friday,
   * the paschal Vigil — cannot be poured into one Ordinary, and a page that
   * tried would interleave two formularies into one Mass that was never said.
   * Nothing is dropped, nothing is reordered, and the break is stated.
   */
  function seatPropers(propers, seating) {
    return Seating.seatPropers(propers, seating, T.isPlaceholder);
  }

  const massEvents = Seating.massEvents;

  /**
   * An Ordinary element that only announces the Proper seated at it.
   *
   * "The Collect. Not shown: the appointed text belongs to the day's formulary"
   * is an answer while no Collect stands there and a contradiction when one
   * does. The element keeps its place, its name and its reason in the document;
   * it is marked, and the stylesheet lets the Proper answer for it. An element
   * that withholds words of its own (a response after a reading) is not marked.
   */
  function markSeatedProper(node, event, seated) {
    const key = event.element ? event.element.key
      : String(event.id || '').replace(/^ordinary-element\//, '');
    if (!node || !seated.has(key) || typeof node.querySelector !== 'function') return;
    const own = node.nodeType === 11 ? node.querySelector('.ordinary-element') : node;
    if (!own || own.querySelector('.composed, .text-pair .text-side[data-text-availability="held"]')) return;
    const reasons = Array.from(own.querySelectorAll('.notice'));
    if (reasons.some((one) => !['outside-layer', 'not-applicable']
      .includes(one.getAttribute('data-absence-kind')))) return;
    own.setAttribute('data-seated-proper', '');
  }

  /** Present an already ordered semantic Mass stream in one continuous frame. */
  function renderSemanticFrame(events, presenters) {
    const wrapper = T.el('section', 'ordinary-frame');
    const seated = new Set((events || []).filter((event) => event.kind === 'proper' &&
      event.seat && event.seat.anchor).map((event) => event.seat.anchor));
    for (const event of events || []) {
      let node = null;
      if (event.kind === 'begin_section' || event.kind === 'ordinary-section') {
        node = presenters.section(event);
      } else if (event.kind === 'ordinary_element' || event.kind === 'ordinary-element') {
        node = presenters.element(event);
        markSeatedProper(node, event, seated);
      } else if (event.kind === 'proper') {
        node = presenters.proper(event);
      } else {
        throw new Error('Unsupported production semantic event kind: ' + event.kind);
      }
      if (node) wrapper.appendChild(node);
    }
    return wrapper;
  }

  /**
   * The statement of when some parts are said, over those parts. A `folded`
   * statement is a label that closes them; `folds` holds the labels the reader
   * has opened, so that drawing the page again keeps them open.
   */
  function renderStatement(group, body, id, folds, onToggle) {
    const node = T.el(group.folded ? 'details' : 'div', group.folded ? 'order-fold' : 'order-when');
    const words = T.el(group.folded ? 'summary' : 'p', group.folded ? null : 'order-when-text', group.text);
    node.append(words, body);
    if (group.folded) {
      node.open = folds.has(group.text);
      node.addEventListener('toggle', function () {
        folds[node.open ? 'add' : 'delete'](group.text);
        if (onToggle) onToggle();
      });
    } else {
      words.id = id;
      node.setAttribute('role', 'group');
      node.setAttribute('aria-labelledby', words.id);
    }
    return node;
  }

  /** The frame, with the day's propers set into it. */
  function renderFrame(file, propers, renderMassProper, decorateEvent, context) {
    const shown = shownElements(file);
    const placed = seatPropers(propers, seats(file, shown));
    const announced = { before: false, after: false };
    return renderSemanticFrame(massEvents(shown, placed), {
      section: function (event) {
        const division = T.el(DIVISION_HEADING, 'mass-subheading ordinary-division',
          event.section.name);
        if (decorateEvent) decorateEvent(event, division);
        return division;
      },
      element: function (event) {
        const element = renderElement(event.element, file, undefined, context);
        if (decorateEvent) decorateEvent(event, element);
        return element;
      },
      proper: function (event) {
        const fragment = document.createDocumentFragment();
        if (event.placement === 'before' && !announced.before) {
          announced.before = true;
          fragment.appendChild(T.el('p', 'row-meta ordinary-aside',
            'This Mass opens with propers the Ordinary appoints no place for. They ' +
            'are shown first, in the missal’s own order.'));
        } else if (event.placement === 'after' && !announced.after) {
          announced.after = true;
          fragment.appendChild(T.el('p', 'row-meta ordinary-aside',
            'From here the day’s propers no longer run forward through the Ordinary: ' +
            'this day carries more than one formulary, or its rite departs from the ' +
            'frame. The rest is shown in the missal’s own order, unseated and ' +
            'unreordered.'));
        }
        // Inside the frame a proper is a part of the Mass beside the parts that
        // never change, so both set at the same heading level.
        fragment.appendChild(renderMassProper(event.proper, event.seat, PART_HEADING, event));
        return fragment;
      }
    });
  }

  function configureOrdinaryRenderer(options) {
    const held = options || {};
    if (Object.prototype.hasOwnProperty.call(held, 'ordinaryLang')) {
      state.ordinaryLang = held.ordinaryLang;
    }
    if (Object.prototype.hasOwnProperty.call(held, 'textDisplay')) {
      state.textDisplay = held.textDisplay;
    }
    if (Object.prototype.hasOwnProperty.call(held, 'variants')) {
      state.variants = Object.assign({}, held.variants || {});
    }
    if (Object.prototype.hasOwnProperty.call(held, 'why')) state.why = held.why === true;
    state.dated = held.dated === true;
  }

  window.TriptychOrdinaryRenderer = Object.freeze({
    configure: configureOrdinaryRenderer,
    chosenLanguage: chosenLanguage,
    renderElement: renderElement,
    renderFrame: renderFrame,
    renderSemanticFrame: renderSemanticFrame,
    renderStatement: renderStatement,
    ordinaryPreamble: ordinaryPreamble,
    shownElements: shownElements,
    seats: seats,
    seatPropers: seatPropers,
    massEvents: massEvents,
    nestGroups: Seating.nestGroups
  });
}());
